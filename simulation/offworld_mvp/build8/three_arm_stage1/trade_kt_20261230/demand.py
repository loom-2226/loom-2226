"""PLACEHOLDER demand feedback, with explicit ledger counterparties."""
from pathlib import Path
import csv,json,hashlib,sqlite3
from decimal import Decimal as D,localcontext,ROUND_DOWN
from fractions import Fraction as F
from collections import defaultdict
from offworld_kernel.model import AccountKind,TxPurpose,NodeKind
from offworld_kernel.mvp_state import ActionKind,AgentState,AgentKind,Observation
import habitat as hb
import physical_place as pp
H=Path(__file__).resolve().parent
SET=json.loads((H/'demand_settings.json').read_text())
FLUX={};OUTPUT={};SOURCES={}
def on(spec,key):return spec.get('demand_bundle',{}).get(key,False)
def val(spec,key):return D(spec.get('demand_bundle',{}).get(key,SET[key]))
def sha(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def load_inputs(root,clock):
    from simulation.offworld_mvp.build8.country_capital_input import SOURCES as src,SUCCESSOR_SOURCE
    for i,r in enumerate((*src,SUCCESSOR_SOURCE)):
        p=Path(root)/r.replace('countries_','country_sectors_')
        SOURCES[str(p.relative_to(root))]=sha(p)
        lo,hi=((clock['start_year'],2031),(2032,2060),(2061,clock['end_year']))[i]
        counts=defaultdict(set)
        with p.open() as f:
            for line in f:
                a=json.loads(line);y=a['year']
                if lo<=y<=hi and a['sector']==SET['compute_sector']:
                    OUTPUT[y]=OUTPUT.get(y,D(0))+D(str(a['gross_output']))
                    counts[y].add(a['iso3'])
        assert all(len(counts[y])==80 for y in range(lo,hi+1))
    cat=H.parent/'sizeaware_kt_20261229'/'explorer'/'F4'/'body_catalog.csv'
    SOURCES['body_catalog']=sha(cat)
    rows={r['body_id']:r for r in csv.DictReader(cat.open())}
    db=sqlite3.connect('file:'+str(H.parents[4]/'data/LOOM_2226.sqlite3')+'?mode=ro&immutable=1',uri=True)
    def orbit(b,seen):
        if b in seen:return None
        row=rows.get(b)
        if row and row['parent_body_id']:return orbit(row['parent_body_id'],seen|{b})
        if row and row['orbit_unit']=='AU' and row['orbit_semimajor_axis'] and D(row['orbit_semimajor_axis'])>0:
            return D(row['orbit_semimajor_axis']),'PUBLIC_CATALOG'
        label=b.removesuffix('_SYSTEM_BARYCENTER').replace('_',' ')
        ids={r[0] for r in db.execute('SELECT entity_id FROM entities WHERE upper(name)=? OR upper(display_name_short)=?',(label,label))}
        if len(ids)==1:
            ident=next(iter(ids))
            if row and row['class']=='NATURAL_SATELLITE':
                parent=db.execute('SELECT parent_entity_id FROM entities WHERE entity_id=?',(ident,)).fetchone()
                if parent and parent[0]:
                    parent_orbit=db.execute('SELECT semimajor_axis_au FROM orbit_snapshots WHERE entity_id=? AND semimajor_axis_au>0 ORDER BY navigation_grade DESC,epoch_utc DESC LIMIT 1',(parent[0],)).fetchone()
                    if parent_orbit:return D(str(parent_orbit[0])),'PUBLIC_PARENT_ORBIT'
            o=db.execute('SELECT semimajor_axis_au FROM orbit_snapshots WHERE entity_id=? AND semimajor_axis_au>0 ORDER BY navigation_grade DESC,epoch_utc DESC LIMIT 1',(next(iter(ids)),)).fetchone()
            if o:return D(str(o[0])),'PUBLIC_PARENT_ORBIT'
        return None
    for b,r in rows.items():
        match=orbit(b,set())
        if not match:
            parent=rows.get(r['parent_body_id'])
            match=(D(SET['distance_defaults_AU'][(parent or r)['class']]),'CLASS_DEFAULT_PLACEHOLDER')
        distance,source=match
        with localcontext() as c:
            c.prec=80
            flux=(1/distance**2).quantize(D('1e-18'))
        FLUX[b]=dict(body=b,r_AU=str(distance),S_b=str(flux),source=source,parent=r['parent_body_id'])
    db.close()
    assert set(OUTPUT)==set(range(clock['start_year'],clock['end_year']+1))
    (H/'flux.json').write_text(json.dumps(FLUX,indent=2)+'\n')
    (H/'compute_earth.json').write_text(json.dumps({y:str(v) for y,v in OUTPUT.items()},indent=2)+'\n')
    SOURCES.update(flux=sha(H/'flux.json'),compute=sha(H/'compute_earth.json'))
    print('DEMAND_INPUTS',json.dumps(SET),json.dumps(SOURCES),flush=True)

def split(e,total,weights):
    """Exact currency remainder to final recipient, no money creation."""
    if not weights or not total:return []
    total=e.money(total);remaining=total;den=sum((F(w) for _,w in weights),F())
    out=[]
    for i,(obj,w) in enumerate(weights):
        a=remaining if i==len(weights)-1 else e.money(total*D(w)/D(den.numerator)*D(den.denominator))
        remaining-=a;out.append((obj,a))
    assert F(sum((v for _,v in out),D(0)))==F(total)
    return out

def ledger(c):
    if not hasattr(c,'new_demand'):
        c.new_demand=dict(plants=[],plant_years=[],compute_years=[],purchases=[],country=[],entries=[],plant_decisions=[],multipliers={},presence={},country_funding=[])
    return c.new_demand

def income(e,k,c,p,year,source,amount,kind,parents):
    if not amount:return
    ev=k.event(year,p.sponsor,ActionKind.SELL,kind,(p.project,p.body,str(amount)),parents)
    tx=k.transfer(year,source,p.cash,amount,TxPurpose.REVENUE,parent_ids=(ev.id,*parents))
    paid=e.pay_wage(k,year,p.body,p.cash,amount*e.site_share,'site',(ev.id,tx.id))
    # New demand reaches existing operating cash; the remaining receipt is
    # available for operations, investment and the ordinary mine distribution.
    ledger(c)['purchases'].append(dict(year=year,body=p.body,sponsor=p.sponsor,project_id=p.project,kind=kind,amount=str(amount),wages=str(paid),source=source,destination=p.cash,transaction=tx.id,decision_reference=ev.id,parents=list(parents)))

def active_output(c,year):
    active=defaultdict(list)
    for p in c.project_states.values():
        for v in reversed(p.physical):
            if v['year']<year:break
            if v['year']==year and v['stage']=='EXTRACTED' and D(v['actual'])>0:
                active[p.definition['material_family']].append((p,D(v['actual'])));break
    return active

def propellant(e,k,c,year):
    if not on(e.spec,'PR') or pp.ACCOUNT not in k.state.accounts:return
    flows=[t for t in k.state.transactions[e.tx_start:] if t.destination_account==pp.ACCOUNT]
    amount=e.money(sum((D(t.amount) for t in flows),D(0))*val(e.spec,'phi'))
    for p,a in split(e,amount,active_output(c,year)[SET['propellant_family']]):
        income(e,k,c,p,year,pp.ACCOUNT,a,'PROPELLANT',tuple(t.id for t in flows))

def local_purchase(e,k,c,year,b,amount,txid):
    import moneyloop as ml
    if amount:ml.construction(e,k,year,b,e.external[b],amount,txid)
    if not amount:return
    import settlement_trade as trade
    before=e.cash(k,e.external[b])
    if not on(e.spec,'LC'):
        trade.construction(e,k,c,year,b,e.external[b],amount,txid,e.money(amount*ml.val(e,"construction_wage_share")) if ml.on(e,"C") else D(0))
        return
    # Reallocate a fraction of the *actual paid housing* receipt, not an extra debit.
    active=active_output(c,year)
    weights=[(p,q) for family in SET['construction_families'] for p,q in active[family] if p.body==b]
    for p,a in split(e,amount*val(e.spec,'lam'),weights):
        income(e,k,c,p,year,e.external[b],a,'LOCAL_CONSTRUCTION',(txid,))
    trade.construction(e,k,c,year,b,e.external[b],amount,txid,(before-e.cash(k,e.external[b]))+(e.money(amount*ml.val(e,'construction_wage_share')) if ml.on(e,'C') else D(0)))

def housing_purchases(e,k,c,year):
    import moneyloop as ml
    import settlement_trade as trade
    if not on(e.spec,'LC') and not ml.on(e,'C') and not trade.on(e.spec,'TR'):return
    for r in e.program_decisions:
        if D(r['housing_spending']):local_purchase(e,k,c,year,r['body'],D(r['housing_spending']),r['housing_transaction'])
    # Both actual physical construction stages fund the same housing stock.
    txs={t.id:t for t in k.state.transactions[e.tx_start:]}
    active=active_output(c,year)
    for p in c.project_states.values():
        for r in reversed(p.physical):
            if r['year']<year:break
            if r['year']!=year or r['stage']!='CONSTRUCTION':continue
            t=txs[r['tx']]
            ml.construction(e,k,year,p.body,t.destination_account,D(t.amount),t.id)
            before=e.cash(k,t.destination_account)
            if not on(e.spec,'LC'):
                trade.construction(e,k,c,year,p.body,t.destination_account,D(t.amount),t.id,e.money(D(t.amount)*ml.val(e,'construction_wage_share')) if ml.on(e,'C') else D(0))
                continue
            weights=[(m,q) for f,xs in active.items() if f in SET['construction_families'] for m,q in xs if m.body==p.body]
            for m,a in split(e,D(t.amount)*val(e.spec,'lam'),weights):
                income(e,k,c,m,year,t.destination_account,a,'LOCAL_CONSTRUCTION',(t.id,))
            trade.construction(e,k,c,year,p.body,t.destination_account,D(t.amount),t.id,(before-e.cash(k,t.destination_account))+(e.money(D(t.amount)*ml.val(e,'construction_wage_share')) if ml.on(e,'C') else D(0)))

def compute(e,k,c,year):
    e.compute_jobs=defaultdict(D)
    if not on(e.spec,'CX'):return
    L=ledger(c);spec=e.spec
    price=D(L['compute_years'][-1]['price']) if L['compute_years'] else D(SET['reference_compute_price'])
    with localcontext() as ctx:
        ctx.prec=e.demo['flow_decimal_places'];ctx.rounding=e.demo['rounding']
        if L['compute_years'] and D(L['compute_years'][-1]['output']):
            prev=L['compute_years'][-1];price*= (D(prev['demand'])/D(prev['output']))**D(SET['k'])
        demand=val(spec,'x')*OUTPUT[year]*(D(SET['reference_compute_price'])/price)**D(SET['e'])
    qty=D(0);sold=D(0);rev=D(0);buyer=c.market.buyer
    import capital
    wage=D(e.program_wage);due=val(spec,'n_c')*wage
    for p in L['plants']:
        b=p['body'];s=p['sponsor'];aid=p['account'];wage=capital.wage(e,b);due=val(spec,'n_c')*wage
        if year<p['commission_year']:continue
        if year==p['commission_year']:
            tx=k.spend_capex(year,p['project_id'],e.external[b],D(p['capital']),p['project_id']+':asset',k.state.projects[p['project_id']].node_id,financing_origin_nodes=(k.state.projects[p['project_id']].node_id,))
            k.capitalize(p['project_id']+':asset',val(spec,'q')*D(FLUX[b]['S_b']))
            e.housing[b]+=hb.capacity(spec,b,D(p['capital']),e.demo['values']['housing_capacity_per_capital'],D(1).scaleb(-e.demo['flow_decimal_places']),e.population[b])
            local_purchase(e,k,c,year,b,D(p['capital']),tx.id)
            k.state.projects[p['project_id']].status='OPERATING'
            p['commission_transaction']=tx.id
        output=val(spec,'q')*D(FLUX[b]['S_b']);qty+=output
        q=min(output,max(D(0),demand-sold),(e.cash(k,buyer)/price).quantize(D('1e-18'),rounding=ROUND_DOWN)).quantize(D('1e-18'),rounding=ROUND_DOWN)
        payment=q*price
        ev=k.event(year,s,ActionKind.SELL,'COMPUTE_SALE',(p['project_id'],str(output),str(q),str(price)),(p['decision_reference'],))
        tx=k.transfer(year,buyer,aid,payment,TxPurpose.REVENUE,parent_ids=(ev.id,)) if payment else None
        paid=e.pay_wage(k,year,b,aid,min(due,payment*e.site_share),'site',(ev.id,tx.id)) if tx else D(0)
        e.compute_jobs[b]+=capital.paid_jobs(e,paid,wage)
        remaining=payment-paid
        debt_service=capital.service(c,k,year,p["project_id"],aid,remaining) if capital.on(spec,"LN") else D(0)
        remaining-=debt_service
        # Same inherited owner/reinvestment/reserve shares; no independent
        # financier claim, so its share goes to the sponsor owner.
        project=c.scenario['project']
        reinvest=e.money(remaining*D(project['local_reinvest_share']))
        owner_return=e.money(remaining*(D(project['owner_return_share'])+D(project['financier_return_share'])))
        if reinvest:k.transfer(year,aid,e.accounts[b]['investment'],reinvest,TxPurpose.LOCAL_REINVESTMENT,parent_ids=(ev.id,tx.id))
        owner=p['owner_account']
        ret=k.transfer(year,aid,owner,owner_return,TxPurpose.OWNER_DISTRIBUTION,parent_ids=(ev.id,tx.id)) if owner_return else None
        if ret and p['owner_type']==SET['template']['type']:
            L.setdefault('compute_refills',[]).append(dict(year=year+3,sponsor=s,account=owner,amount=str(e.money(owner_return*D(c.scenario['sponsor_refill_sweep']['treasury_return_appropriation_share']))),parent=ret.id))
        sold+=q;rev+=payment
        L['plant_years'].append(dict(year=year,body=b,sponsor=s,project_id=p['project_id'],output=str(output),sold=str(q),price=str(price),revenue=str(payment),wages=str(paid),jobs=str(capital.paid_jobs(e,paid,wage)),owner_return=str(owner_return),local_reinvestment=str(reinvest),reserve=str(remaining-reinvest-owner_return),debt_service=str(debt_service),decision_reference=ev.id,transaction=tx.id if tx else '',owner_transaction=ret.id if ret else ''))
    L['compute_years'].append(dict(year=year,demand=str(demand),output=str(qty),sold=str(sold),price=str(price),revenue=str(rev),earth_compute_sector_output=str(OUTPUT[year])))
    for r in L.get('compute_refills',[]):
        if r['year']==year and D(r['amount']):
            k.transfer(year,r['account'],e.sponsor_accounts[r['sponsor']],D(r['amount']),TxPurpose.PUBLIC_SUBSIDY,parent_ids=(r['parent'],))
    # Positive study provenance and opening settled bodies. No count cap;
    # new capacity only competes for the remaining demand and sponsor cash.
    approved={r['observation_id'] for r in c.studies if r['stage']=='A1' and r['result']=='SUPPORTS_ADVANCE'}
    candidates=[]
    for (b,s),(v,f) in c.study_views.items():
        quote=pp.QUOTES[str(year)].get(b)
        if e.population[b]<=0 or not quote or v['observation_id'] not in approved:continue
        mission=e.money(D(quote['price_usd'])/D(c.scenario['price_inputs']['usd_per_model_currency']))
        cap=val(spec,'k_c');cost=mission+cap
        output=val(spec,'q')*D(FLUX[b]['S_b']);due=val(spec,'n_c')*capital.wage(e,b)
        if output and output*price*e.site_share>=due:candidates.append((cost/output,b,s,v,mission,cap,output))
    remaining=max(D(0),demand-qty-sum((val(spec,'q')*D(FLUX[p['body']]['S_b']) for p in L['plants'] if p['commission_year']>year),D(0)))
    for _,b,s,v,mission,cap,output in sorted(candidates,key=lambda z:(z[0],z[1],z[2])):
        aid=e.sponsor_accounts[s];cost=mission+cap
        due=val(spec,'n_c')*capital.wage(e,b)
        while remaining>0 and min(output,remaining)*price*e.site_share>=due:
            loan=None;pid='compute:'+str(len(L['plants']))+':'+b
            if e.cash(k,aid)<cost:
                loan=capital.quote(c,k,year,pid,b,cost-e.cash(k,aid),min(output,remaining)*price-due,v['observation_id'],v['study_receipt'])
                if not loan:break
                capital.issue(c,k,year,loan,aid,year+1)
            pid='compute:'+str(len(L['plants']))+':'+b
            cash=e.account(k,b,'compute',pid,AccountKind.PROJECT_CASH)
            typ=__import__('run_multi_project').CONFIG['sponsor_owner_types'][s];country=k.agents[s].node_id.removeprefix('EARTH:')
            owner='STATE:'+country if typ==SET['template']['type'] else s
            destination='treasury:'+country if typ==SET['template']['type'] else aid
            if destination not in k.state.accounts:k.add_account(destination,owner,k.agents[s].node_id,AccountKind.FUNDS)
            k.add_project(pid,k.state.accounts[cash].node_id,cash,{owner:D(1)})
            ev=k.event(year,s,ActionKind.AUTHORIZE_ACTIVITY,'COMPUTE_PLANT_START',(pid,b,str(cost)),(v['observation_id'],v['study_receipt']))
            k.add_commitment(pid+':commit',s,pid,cost)
            tx=k.disburse(year,pid+':commit',aid,cost)
            mt=k.transfer(year,cash,e.external[b],mission,TxPurpose.TRANSPORT_PAYMENT,parent_ids=(ev.id,tx.id)) if mission else None
            k.state.projects[pid].status='BUILDING'
            r=dict(project_id=pid,body=b,sponsor=s,owner=owner,owner_account=destination,owner_type=typ,account=cash,start_year=year,commission_year=year+1,capital=str(cap),mission=str(mission),study_reference=v['observation_id'],study_receipt=v['study_receipt'],decision_reference=ev.id,funding_transaction=tx.id,mission_transaction=mt.id if mt else '')
            L['plants'].append(r);remaining-=output
        L['plant_decisions'].append(dict(year=year,body=b,sponsor=s,study_reference=v['observation_id'],study_receipt=v['study_receipt'],cost=str(cost),funds=str(e.cash(k,aid)),remaining_demand=str(max(D(0),remaining))))

def install_roster(c):
    # Restore run-local public sponsor registrations after a checkpoint. Frozen
    # sources are never edited; the copied gate uses this authored roster row.
    import run_multi_project as m,run_sweep as s
    from simulation.offworld_mvp.build8 import route1_body_campaign as body,route1_all_body_campaign_pr3b as allbody
    for r in ledger(c)['entries']:
        name,iso=r['sponsor'],r['economy']
        body.PUBLIC[name]=(iso,);body.CEILING[name]=SET['template']['study_ceiling'];body.PREFERRED[name]=None
        m.CONFIG['sponsor_owner_types'][name]=s.CONFIG['sponsor_owner_types'][name]=SET['template']['type']
    allbody.ORDER=body.ORDER+tuple(r['sponsor'] for r in ledger(c)['entries'])

def enter(c,k,year,capacities,all_sponsors,countries):
    if not on(getattr(c,'spec',{}),'SE'):return
    assert D(SET['template']['wage_per_job'])==D(c.local.program_wage) and D(SET['template']['founding_ratio'])==D(c.local.demo['values']['founding_residents_per_base_job'])
    L=ledger(c);total=sum((F(v) for (iso,y),v in capacities.items() if y==year),F())
    total_population=sum((F(v) for v in c.local.population.values()),F())
    rival=sum((F(v) for v in L['presence'].values()),F())/total_population if total_population else F()
    for iso,y in sorted(capacities):
        if y!=year or iso in countries:continue
        index=F(capacities[iso,year])/total*rival if total else F()
        if index<=F(val(c.spec,'theta')):continue
        s=SET['template']['prefix']+iso
        assert s not in all_sponsors
        aid='route1:budget:'+s;node='EARTH:'+iso
        k.add_account(aid,s,node,AccountKind.FUNDS)
        k.add_node('OFF:ROUTE1:'+s,NodeKind.OFFWORLD)
        k.add_agent(AgentState(s,AgentKind.PRIVATE_SPONSOR,node,aid,{'REQUEST_FINANCE'},('RETURN',),priors={'resource_exists':D('.5')}))
        oid='route1:authored:observation:'+s
        k.observations[oid]=Observation(oid,year,s,'ROUTE1_AUTHORED_NEUTRAL','AUTHORED_TEST_ONLY','NEUTRAL',False)
        k.agents[s].information.add(oid)
        ev=k.event(year,s,ActionKind.AUTHORIZE_ACTIVITY,'SPONSOR_ENTRY',(iso,str(index)),())
        L['entries'].append(dict(sponsor=s,economy=iso,year=year,index=str(index),decision_reference=ev.id))
        L['multipliers'][s]='1';c.requesters=(*c.requesters,s)
        all_sponsors[s]=(iso,);countries[iso]=[(s,D(SET['template']['preference_weight']))]
    install_roster(c)

def restore_entries(c,all_sponsors,countries):
    if not on(getattr(c,'spec',{}),'SE'):return
    for r in ledger(c)['entries']:
        s,iso=r['sponsor'],r['economy'];all_sponsors[s]=(iso,);countries[iso]=[(s,D(SET['template']['preference_weight']))]
    install_roster(c)

def multiplier(c,s):
    return D(ledger(c)['multipliers'].get(s,'1')) if on(c.spec,'CP') else D(1)

def country_year(c,year):
    if not getattr(c,'spec',{}).get('demand_bundle'):return
    L=ledger(c);e=c.local
    by=defaultdict(set)
    for b,r in e.programs.items():
        if e.program_jobs.get(b,D(0))>0:by[b].add(r['sponsor'])
    for p in c.project_states.values():
        if p.start_year<=year and (p.offset_year('construction_year_2')>=year or year in p.sales):
            by[p.body].add(p.sponsor)
    for p in L['plants']:
        if p['start_year']<=year:by[p['body']].add(p['sponsor'])
    pres={s:F(0) for s in c.requesters}
    for b,ss in by.items():
        for s in ss:pres[s]+=F(e.population[b])/len(ss)
    total=sum(pres.values(),F());N=len(pres)
    assert total<=sum((F(q) for q in e.population.values()),F())
    for s,p in pres.items():
        rival=(max((v for other,v in pres.items() if other!=s),default=F(0)) if __import__("capital").on(c.spec,"CP2") else (total-p)/(N-1) if N>1 else F(0))
        z=(rival-p)/(rival+p) if rival+p else F(0)
        m=multiplier(c,s)
        with localcontext() as ctx:
            ctx.prec=80
            nxt=(m*(1+val(c.spec,'rho')*D(z.numerator)/D(z.denominator))).quantize(D('1e-18')) if on(c.spec,'CP') else D(1)
        assert -1<=z<=1 and nxt>0
        L['country'].append(dict(year=year,sponsor=s,presence=str(p),rival_mean=str(rival),pressure=str(z),multiplier=str(m),next_multiplier=str(nxt)))
        L['multipliers'][s]=str(nxt)
    L['presence']={s:str(v) for s,v in pres.items()}
