"""Reconcile recorded raw outputs without advancing the simulation."""
from pathlib import Path
import csv, gzip, json, sys, hashlib
from collections import Counter, defaultdict
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
H=Path(__file__).resolve().parent
cfg=json.loads((H/'local_demand_settings.json').read_text())
G=cfg['growth']
def write(path,data):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]))
        w.writeheader()
        w.writerows(data)
def load(d,f):
    path=d/f
    op=open
    if not path.exists():
        path=Path(str(path)+'.gz')
        op=gzip.open
    with op(path,'rt') as h:
        return list(csv.DictReader(h)) if f.endswith('.csv') else json.load(h)
def show(n):
    with localcontext() as ctx:
        ctx.prec=len(str(abs(n.numerator)))+len(str(n.denominator))*4+2
        val=D(n.numerator)/D(n.denominator)
        if F(val)==n:return str(val)
    return str(n)
def analyze(name):
    d=H/'runs'/name
    def data(f):return load(d,f)
    ident=data('input_identity.json')
    spec=ident['settings']
    assert {k:v for k,v in spec.items() if k!='earth_output'}==next(x for x in cfg['step6']['runs'] if x['name']==name)
    assert ident['settings_sha256']==hashlib.sha256((H/'local_demand_settings.json').read_bytes()).hexdigest()
    assert ident['recorded_control_hash']==cfg['step6']['recorded_control_sha256']
    report=data(next(d.glob('*_report.json*')).name.removesuffix('.gz'))
    inv=data('inventory.json')
    years=range(inv['year_range'][0],inv['year_range'][1]+1)
    bodies=set(inv['body_catalog'])
    assert len(bodies)==len(cfg['step6']['starting_deposit_units_by_run'][spec['source']])
    entries=data('demand_records.json')['entries'] if spec.get('demand_bundle') else []
    assert set(inv['sponsor_catalog'])==set(cfg['sponsor_owner_types'])|{r['sponsor'] for r in entries}
    life={x['project_id']:x for x in data('site_lifecycle.json')}
    start={x['project_id']:ref for ref,x in inv['start_decisions'].items()}
    local=data('local_capacity_projects.json')
    if any(d.glob("start_references.json*")):
        refs={x["project_id"]:x["decision_reference"] for x in data("start_references.json")}
        assert all(refs[p]==v for p,v in start.items())
        start=refs
    else:
        for x in data("expansion_decisions.json"):
            start.setdefault(x["project_id"],x["decision_reference"])
    assert set(start)==set(life) and all(start.values())
    assert all(x['decision_reference'] for x in local)
    assert len(life)==report['projects_started']
    added=data('additions.json') if spec['C'] else []
    if spec['C']:
        assert {x['decision_reference'] for x in added}=={x['decision_reference'] for x in data('choices.json') if x['result']=='EXPANDED'}
    byyear=defaultdict(list)
    for item in added:
        assert F(item['new'])-F(item['old'])==F(G['capacity_step'])
        assert sum(F(z['amount']) for z in item['debits'])==F(item['cost'])
        assert item['project_id'] in life and item['decision_reference']
        byyear[item['year']].append(item)
    if spec.get('trade_bundle',{}).get('SI'):
        si=data('trade_records.json')
        for item in si['investments']:
            if item['kind']=='MINE' and item.get('installed'):
                assert F(item['new'])-F(item['old'])==F(G['capacity_step'])
                assert sum(F(z['amount']) for z in item['contributors'])==F(item['total_cost'])
                byyear[item['commission_year']].insert(0,dict(item,project_id=item['project']))
    # Validate actual outputs and cash transfers independently of the payback forecast.
    market_prices={(int(x["year"]),x["family"]):F(x["price"]) for x in data("market_yearly.csv")} if spec["shared_demand"] else {}
    physical=defaultdict(Counter)
    unsold=defaultdict(F)
    for project in report["non_ceres_chain"]:
        pid=project["project_id"]
        for e in project["physical"]:
            if e["stage"]=="EXTRACTED":
                unsold[pid]+=F(e["actual"])
                physical[e["year"]]["extracted"]+=F(e["actual"])/F(ident["family_price_table"][project["material_family"]]["quantity_per_operation"])
            if e["stage"]=="TRADED":
                assert unsold[pid]==F(e["inventory_before"]);unsold[pid]-=F(e["quantity"]);assert unsold[pid]==F(e["inventory_after"])>=0
            if e["stage"]=="SOLD":
                unsold[pid]-=F(e["quantity"])
                assert unsold[pid]>=0
                fam=project["material_family"]
                expected=F(ident["family_price_table"][fam]["unit_sale_price"])*F(G["index_paths"][spec["price_index"]][fam][str(e["year"])])
                if market_prices:expected=market_prices[e["year"],fam]
                assert F(e["revenue"])==F(e["quantity"])*expected
    diagnostics={x['year']:x.get('unrounded_money_residual_after_inflow','') for x in report['annual_diagnostics']}
    money=defaultdict(F)
    cash=data('owner_body_conservation.csv')
    assert len(cash)==len(bodies)*len(years)==len({(x['body'],x['year']) for x in cash})
    prior=defaultdict(F)
    for x in cash:
        assert F(x['opening'])==prior[x['body']]
        prior[x['body']]=F(x['closing'])
        diff=F(x['opening'])+F(x['inflow'])-F(x['outflow'])-F(x['closing'])
        assert diff==F(x['residual'])==0
        money[int(x['year'])]+=diff
    assert all(money[y]==0 for y in years)
    states=defaultdict(list)
    live=spec['A'] or spec['C'] or spec['shared_demand']
    if live:
        for x in data('changes.json'):
            states[x['year']].append(x)
        counts={x['year']:x for x in data('annual.json')}
    table=ident['family_price_table']
    yearly={int(r['year']):r for r in data('yearly.csv')}
    local_year={int(r['year']):r for r in data('local_yearly.csv')}
    events=defaultdict(list)
    for x in data('deposit_events.json'):events[x['year']].append(x)
    history=defaultdict(dict)
    for x in data('deposits_yearly.csv'):history[int(x['year'])][x['body'],x['family']]=x
    pools=defaultdict(Counter)
    transitions=[];current={};capacities={};output=[];triggers=set();identity=[]
    for y in years:
        v=yearly[y];ly=local_year[y]
        assert F(v['residents'])==F(ly['residents'])
        assert physical[y]['extracted']==sum((F(x['units']) for x in events[y] if x['action']=='EXTRACTION'),F())
        for x in events[y]:
            key=x['body'],x['family']
            k=x['action']
            pools[key][k]+=F(x['units'])
            if k=='PRICE_TRANCHE':
                token=(key,x['level'])
                assert token not in triggers
                triggers.add(token)
                assert F(x['index'])>=F(x['level'])
        assert set(history[y])==set(pools)
        annual=Counter()
        for key,p in pools.items():
            h=history[y][key]
            residual=F(h['known_deposit_units'])-p['STUDY_FOUND']-p['DISCOVERY']-p['PRICE_TRANCHE']+p['EXTRACTION']
            assert residual==0 and F(h['known_deposit_units'])>=0
            assert F(h['extracted_units'])==p['EXTRACTION'] and F(h['discovered_units'])==p['DISCOVERY']
            annual.update(p)
            identity.append(dict(year=y,body=key[0],family=key[1],start=str(p['STUDY_FOUND']),discovered=str(p['DISCOVERY']),
                                 tranches=str(p['PRICE_TRANCHE']),extracted=str(p['EXTRACTION']),known=h['known_deposit_units'],residual=str(residual)))
        assert F(v['known_deposit_units'])==annual['STUDY_FOUND']+annual['DISCOVERY']+annual['PRICE_TRANCHE']-annual['EXTRACTION']
        for pid,x in life.items():
            if x['commission_year']==y:capacities[pid]=F(table[x['family']]['productive_capacity'])
            if not live and pid in capacities:
                state='ACTIVE' if y==x['commission_year'] or y in x['sale_years'] else 'IDLE'
                if current.get(pid)!=state:
                    states[y].append(dict(year=y,body=x['body'],project_id=pid,previous=current.get(pid),state=state,reason='COMMISSION_OR_SALE' if state=='ACTIVE' else 'NO_OPERATION',reference=pid+'@'+str(y)))
        for item in byyear[y]:
            assert capacities[item['project_id']]==F(item['old'])
            capacities[item['project_id']]=F(item['new'])
        for e in states[y]:
            pid=e['project_id']
            assert current.get(pid)==e['previous'] and e['state']!=e['previous'] and e['reference']
            current[pid]=e['state']
            transitions.append(dict(year=y,project_id=pid,body=e['body'],start_decision=start[pid],reference=e['reference'],
                                    previous=e['previous'],state=e['state'],reason=e['reason']))
        assert set(current)==set(capacities)
        active=sum(x=='ACTIVE' for x in current.values())
        idle=len(current)-active
        cap=sum(capacities.values(),F())
        if live:
            a=counts.get(y,{})
            assert (active,idle,cap)==(a.get('ACTIVE',0),a.get('IDLE',0),F(a.get('capacity',0))),y
            assert all(current[p]=='ACTIVE' for p,x in life.items() if y in x['sale_years'])
        present={life[pid]['body'] for pid in current}|{x['body'] for x in local if x.get('installed_year') is not None and x['installed_year']<=y}
        starts=sum(x['start_year']==y for x in life.values())
        assert starts==int(v['projects_started'])
        assert starts+sum(x['start_year']==y for x in local)==int(ly['projects_started'])
        output.append(dict(year=y,residents=v['residents'],bodies_with_anything=len(present),active=active,idle=idle,
            capacity_units=show(cap),projects_started=ly['projects_started'],mine_starts=starts,local_starts=ly['local_projects_started'],
            start_deposit=show(annual['STUDY_FOUND']),known=show(F(v['known_deposit_units'])),extracted=show(annual['EXTRACTION']),
            discovered=show(annual['DISCOVERY']),tranches=show(annual['PRICE_TRANCHE']),deposit_residual='0',expansions=len(byyear[y]),
            blocked=v['blocked_sites'],operating=v['sites_operating'],peak_rss_kib=v['peak_rss_kib'],current_rss_kib=v['current_rss_kib'],
            body_total_money_residual=str(money[y]),kernel_callback_residual=diagnostics[y]))
    assert len({(x['project_id'],x['year']) for x in transitions})==len(transitions)
    assert len(current)==len(inv['assets'])
    write(d/'growth_yearly.csv',output)
    write(d/'state_transitions.csv',transitions)
    write(d/'deposit_identity.csv',identity)
    nonzero={y:s for y,s in diagnostics.items() if s and F(s)}
    rr=dict(run=name,years=len(years),body_years=len(cash),bodies=len(bodies),sponsors=len(inv['sponsor_catalog']),
            mining_starts=len(life),local_starts=len(local),expansions=len(added),state_changes=len(transitions),
            resumptions=sum(x['previous']=='IDLE' and x['state']=='ACTIVE' for x in transitions),
            deposit_checks=len(identity),deposit_nonzero=0,body_money_nonzero=0,total_body_money_nonzero=0,
            unsold_sites=sum(v>0 for v in unsold.values()),missing_decisions=0,nonzero_kernel_callbacks=len(nonzero),kernel_net=show(sum(map(F,nonzero.values()),F())),
            peak_rss_kib=data('summary.json')['peak_rss_kib'],blocked_site_years=sum(int(x['blocked']) for x in output),
            report_years=[x for x in output if x['year'] in G['report_years']])
    (d/'growth_checks.json').write_text(json.dumps(rr,indent=2)+'\n')
    print(name,rr['mining_starts'],rr['expansions'],rr['nonzero_kernel_callbacks'],rr['kernel_net'],[(x['bodies_with_anything'],x['residents'],x['active'],x['idle']) for x in rr['report_years']])
if __name__=='__main__':
    for n in sys.argv[1:]:analyze(n)
