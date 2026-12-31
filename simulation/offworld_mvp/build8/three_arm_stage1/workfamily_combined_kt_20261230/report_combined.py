from pathlib import Path
from collections import defaultdict,Counter
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from audit_growth import load,show,H
import csv,json,gc,hashlib
from s0_controls import start as run_s0_controls
run_s0_controls()
S=json.loads((H/'workfamily_settings.json').read_text());names=list(S['grid'])
C=json.loads((H/'local_demand_settings.json').read_text())
first,end=S['clock'].values()
legacy=H.parent/'explorer_data_kt_20261228'
catalog=load(legacy,'body_catalog.csv')
canon={r['body_id']:F(r['canon_population']) for r in load(legacy,'canon_comparison.csv') if r['canon_population']}
canon_top=sorted(canon,key=lambda b:(-canon[b],b))[:15]
def save(name,rows,fields=None):
    if not rows: return
    path=H/name
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def write(path,rows):save(str(path.relative_to(H)),rows)
def dec(x):return show(F(x))
summary=[];top=[];decades=[];limits=[];routes=[];counts=[];corrections=[];annual=[];learning=[];finalpop={}
chart_path=H/'chart_ready.csv'
with chart_path.open('w',newline='') as chart:
    writer=csv.DictWriter(chart,fieldnames=['run','year','body','residents','workers','native_families','spin_families','jobs','housing','births','deaths','arrivals','departures'])
    writer.writeheader()
    for n in names:
        d=H/'runs'/n;chk=load(d,'bundle_checks.json');trade=load(d,'trade_checks.json')
        assert chk['global_money_zero'] and chk['body_money_zero'] and chk['population_nonzero']==chk['missing_decisions']==0
        assert all(trade[k] for k in ('local_payroll_exact','money_exact','inventory_exact','funded_orders_exact'))
        body=load(d,'local_body_year.csv');ledger=load(d,'bundle_ledger.csv');group={(r['year'],r['body']):r for r in load(d,'workfamily_body_year.csv')} if S['grid'][n].get('WF') else {}
        led={(r['year'],r['body']):r for r in ledger};by=defaultdict(list);last={}
        for r in body:
            y=int(r['year']);b=r['body'];a=led[r['year'],b];g=group.get((r['year'],b),{})
            if g:assert sum(F(g[k]) for k in ('workers','native_families','spin_families'))==F(r['residents'])
            by[y].append((r,g));writer.writerow(dict(run=n,year=y,body=b,residents=round(F(r['residents'])),workers=round(F(g['workers'])) if g else '',native_families=round(F(g['native_families'])) if g else '',spin_families=round(F(g['spin_families'])) if g else '',jobs=round(F(a['jobs'])),housing=round(F(r['housing_capacity'])),births=round(F(r['births'])),deaths=round(F(r['deaths'])),arrivals=round(F(a['arrivals'])),departures=round(F(r['departures']))))
            if y==end:last[b]=(r,g,a)
        assert len(body)==90*(end-first+1) and all(len(v)==90 for v in by.values())
        counts.append(dict(run=n,data_lines=len(body),switches=json.dumps({**S['switches'],**S['grid'][n]},sort_keys=True)))
        p=sum(F(r['residents']) for r,g,a in last.values());finalpop[n]=p
        modeled=sorted(last,key=lambda b:(-F(last[b][0]['residents']),b))[:15]
        peak=max(int(r['peak_rss_kib']) for r in load(d,'progress_yearly.csv'))
        summary.append(dict(run=n,residents=round(p),occupied=sum(F(r['residents'])>=1 for r,g,a in last.values()),top15_match=len(set(modeled)&set(canon_top)),peak_rss_kib=peak,**S['grid'][n]))
        for y,v in sorted(by.items()):
            total=sum(F(r['residents']) for r,g in v);spin=sum(F(g.get('spin_families','0')) for r,g in v)
            if y%10==0 or y in (first,end):
                decades.append(dict(run=n,year=y,residents=round(total),spin=round(spin) if group else '',spin_share=float(spin/total) if total and group else '',living_local_due=show(sum(F(g.get('living_local_due','0')) for r,g in v)),living_import_paid=show(sum(F(g.get('living_import_paid','0')) for r,g in v))))
        if n in ('N0','N1','N4','N8'):
            for b in dict.fromkeys(modeled+canon_top):
                if b not in last:continue
                r,g,a=last[b];reasons=[]
                if g:
                    if not F(g['job_room']):reasons.append('paid jobs')
                    if not F(g['native_room']) and not F(g['spin_room']):reasons.append('housing')
                    if g['worker_pay_covers_living']=='False' and g['family_pay_covers_native']=='False' and g['family_pay_covers_spin']=='False':reasons.append('affordability')
                elif a['housing_limited']=='True':reasons.append('housing')
                if int(r['blocked_sites']) or int(r['local_projects_blocked']):reasons.append('funding')
                top.append(dict(run=n,body=b,model_rank=modeled.index(b)+1 if b in modeled else '',canon_rank=canon_top.index(b)+1 if b in canon_top else '',residents=round(F(r['residents'])),canon_residents=round(canon[b]) if b in canon else '',workers=round(F(g['workers'])) if g else '',native_families=round(F(g['native_families'])) if g else '',spin_families=round(F(g['spin_families'])) if g else '',native_housing_cost=g.get('native_home_cost',''),spin_housing_cost=g.get('spin_home_cost',''),net_natural_growth=round(F(r['births'])-F(r['deaths'])),binding=';'.join(reasons) or 'no listed blocker'))
        if n in ('N0','N11','N1','N8'):
            t=load(d,'trade_records.json');f=defaultdict(Counter)
            for r in t['sales']:
                for k in ('quantity','value','freight','total'):f[r['seller'],r['buyer'],r['family']][k]+=F(r[k])
            for i,(key,v) in enumerate(sorted(f.items(),key=lambda x:(-x[1]['total'],x[0]))[:20],1):routes.append(dict(run=n,rank=i,seller=key[0],buyer=key[1],family=key[2],**{k:show(v[k]) for k in ('quantity','value','freight','total')}))
            del t,f
        del body,ledger,led,group,by,last
        gc.collect()
assert all(load(H/'runs'/'N0','bundle_exact_gate_M7.json').values())
for n in summary:
    r=n['run'];n['delta_vs_N0']=round(finalpop[r]-finalpop['N0']);n['delta_vs_N1']=round(finalpop[r]-finalpop['N1'])
save('summary.csv',summary);save('top15_canon_union.csv',top);save('spin_decades.csv',decades);save('freight_routes.csv',routes);save('line_counts.csv',counts)
save('canon_reference_top15.csv',[dict(rank=i,body=b,residents=round(canon[b]),label='COMPARISON ONLY') for i,b in enumerate(canon_top,1)])
for n in ('N9','N0','N10'):learning.append(dict(run=n,ell=S['grid'][n].get('ell','0.10'),residents=round(finalpop[n])))
save('learning_sensitivity.csv',learning)
base=load(H/'runs'/'N0','habitat_factors_used.json');correct=load(H/'runs'/'N5','habitat_factors_used.json')
for b in base:
    for k in ('g','R','Text','pext','phab'):
        if base[b][k]!=correct[b][k]:corrections.append(dict(body=b,field=k,previous=base[b][k],corrected=correct[b][k],source=correct[b][k+'_source']))
save('corrected_inputs.csv',corrections)
# Marginal effects, not additive; factorial interaction of FG and combined family model.
effects=[dict(effect='corrected inputs',residents=round(finalpop['N5']-finalpop['N0'])),dict(effect='work family conditional on correction',residents=round(finalpop['N1']-finalpop['N5'])),dict(effect='gravity rule',residents=round(finalpop['N1']-finalpop['N6'])),dict(effect='spin',residents=round(finalpop['N1']-finalpop['N2'])),dict(effect='living costs',residents=round(finalpop['N1']-finalpop['N3'])),dict(effect='milestones',residents=round(finalpop['N1']-finalpop['N7'])),dict(effect='freight alone',residents=round(finalpop['N11']-finalpop['N0'])),dict(effect='freight with WF',residents=round(finalpop['N8']-finalpop['N1'])),dict(effect='FG x WF interaction',residents=round(finalpop['N8']-finalpop['N1']-finalpop['N11']+finalpop['N0']))]
save('attribution.csv',effects)
# Observational mining diagnosis from already audited M7. No alternate model.
d=H.parent/'trade_kt_20261230'/'runs'/'M7';t=load(d,'trade_records.json')
induced=[x for x in t['investments'] if x['kind']=='MINE' and x.get('installed') and x.get('settlement_enabled_payback')]
byproject=defaultdict(list)
for x in induced:byproject[x['project']].append(x)
report=load(d,next(d.glob('*_report.json*')).name.removesuffix('.gz'));life={r['project_id']:r for r in load(d,'site_lifecycle.json')}
deposit=load(d,'deposit_identity.csv');known={(r['body'],r['family']):F(r['known']) for r in deposit}
mines=[]
for p in report['non_ceres_chain']:
    pid=p['project_id'];recs=byproject.get(pid)
    if not recs:continue
    y=min(x['commission_year'] for x in recs);ev=[x for x in p['physical'] if x['year']>=y];active={e['year'] for e in ev if e['stage']=='EXTRACTED'}
    trades=[x for x in t['sales'] if x['project']==pid and x['year']>=y]
    mines.append(dict(project=pid,host=recs[0]['host'],family=p['material_family'],expansions=len(recs),commissioned_capacity=show(sum(F(x['new'])-F(x['old']) for x in recs)),first_commission=y,produced_after_first=show(sum(F(x['actual']) for x in ev if x['stage']=='EXTRACTED')),settlement_sold=show(sum(F(x['quantity']) for x in trades)),settlement_freight=show(sum(F(x['freight']) for x in trades)),settlement_value=show(sum(F(x['value']) for x in trades)),years_producing=len(active),nonproducing_years=end-y+1-len(active),known_deposit_final=show(known.get((recs[0]['host'],p['material_family']),F()))))
save('M7_mine_diagnosis.csv',mines);assert sum(x['expansions'] for x in mines)==len(induced)
del report,t,deposit;gc.collect()
lines=['# Bundle 11 — work and family habitation','', 'M7 exact N0 control; full catalog, all sponsors, full clock. Speculative gravity fertility. Canon comparison only; no calibration. Legacy controls have no resident-type partition, so those fields are blank, not invented.','', '|Run|Residents|Occupied|Peak RSS KiB|Top-15 match|','|---|---:|---:|---:|---:|']
for r in summary:lines.append(f"|{r['run']}|{r['residents']:,}|{r['occupied']}|{r['peak_rss_kib']:,}|{r['top15_match']}|")
lines+=['','Conditional effects are nonadditive; see attribution.csv.','', 'M7 mine diagnosis: '+str(len(induced))+' commissioned increments across '+str(len(mines))+' projects, '+show(sum(F(x['commissioned_capacity']) for x in mines))+' capacity units. Post-first-expansion output and sales are project-level observations, not attributed incremental output. Nonproducing years include idle/exhausted/suspended intervals; inspect state_transitions and deposit balances. See M7_mine_diagnosis.csv.','M7 settlement trade takes leftover physical stock after Earth clearing. The amount built is not supply delivered. Freight and remaining funded orders are separately measured.','', 'All completed controls passed recorded exact audits. Prior S0 exact inherited residuals retain their FAIL designation; they are not a tolerance. Interrupted runs are retained locally; see supervisor log.','', 'Reports: summary.csv, attribution.csv, top15_canon_union.csv, spin_decades.csv, corrected_inputs.csv, freight_routes.csv, learning_sensitivity.csv, chart_ready.csv, line_counts.csv, M7_mine_diagnosis.csv.']
# Explicitly retain worker kills and inherited S0 dispositions in the report.
kill_lines=[x for x in (H/'combined-supervisor.log').read_text().splitlines() if x.startswith('WORKER ')]
save('killed_runs.csv',[dict(event=x) for x in kill_lines] or [dict(event='NONE RECORDED')])
lines+=['','## Mine supply diagnosis','Post-expansion project output: '+show(sum(F(x['produced_after_first']) for x in mines))+'; settlement-traded quantity: '+show(sum(F(x['settlement_sold']) for x in mines))+'.','Settlement freight paid: '+show(sum(F(x['settlement_freight']) for x in mines))+'; commodity revenue: '+show(sum(F(x['settlement_value']) for x in mines))+'.','Producing project-years: '+str(sum(x['years_producing'] for x in mines))+'; nonproducing project-years: '+str(sum(x['nonproducing_years'] for x in mines))+'.','Known remaining deposits are reported by project host and family (not summed across projects sharing the same deposit).','', '## Killed runs']+(kill_lines or ['None recorded.'])+['','## Inherited S0 controls']
for x in load(H,'s0_control_summary.csv'):lines.append(x['run']+': fresh final-source step 4 '+x['step4_exact']+'; global money '+x['global_money']+'; '+x['nonzero_callbacks']+' residual callbacks, net '+x['kernel_net']+'.')
lines.append('Exact per-year residuals: s0_global_money_residuals.csv. Final-source hashes: s0_final_source_sha256.csv.')
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
print('Combined report', len(summary),'runs; strongest',max(finalpop,key=finalpop.get),flush=True)
# Explorer builder uses the existing schema, one case at a time.
from explorer_combined import export
for n in dict.fromkeys(('N0',max(finalpop,key=finalpop.get))):export(n)
