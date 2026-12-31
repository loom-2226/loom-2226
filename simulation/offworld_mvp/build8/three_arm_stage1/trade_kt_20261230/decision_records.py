"""Reporting only: actual sponsor-visible candidates and observed outcomes."""
import csv,json
from decimal import Decimal as D
from collections import defaultdict
from pathlib import Path
import expansion as ex
def candidate_records(campaign,k,candidates,year):
    rows=[]
    for c in candidates:
        aid,available=campaign.funds(k,c)
        rows.append(dict(year=year,body=c['body'],sponsor=c['sponsor'],project=c['state'].project,kind=ex.kind(c),study_reference=c['review']['observation_id'],study_receipt=c['receipt']['disbursement_id'],funds=str(available),funding_account=aid,commitment=c['commitment'],quote=c['mission_model_currency'],quote_source=c['source']['source']))
    return rows
def record_year(c,k,year):
    import checkpoint_gate as gate
    if gate.RUN_DIRECTORY is None or getattr(c,'spec',{}).get('growth3') is None:return
    d=gate.RUN_DIRECTORY/'decision_years';d.mkdir(exist_ok=True)
    started={x['project_id'] for x in c.started if x['year']==year}
    selected=getattr(c,'growth3_selected',set());candidates=getattr(c,'growth3_candidates',[])
    bybody=defaultdict(list);bysp=defaultdict(list)
    for r in candidates:
        r['outcome']='STARTED' if r['project'] in started else 'SELECTED_NOT_STARTED' if r['project'] in selected else 'UNAFFORDABLE' if D(r['funds'])<D(r['commitment']) else 'NOT_SELECTED'
        assert r['study_reference'] and r['study_receipt']
        bybody[r['body']].append(r);bysp[r['sponsor']].append(r)
    views=defaultdict(list)
    for (b,s),(v,f) in c.study_views.items():views[b].append((v,f))
    studies=defaultdict(list)
    for r in c.studies:
        if r['stage']=='A1':studies[r['body']].append(r)
    body=[]
    for b in c.bodies:
        rr=bybody[b];vv=views[b]
        if any(r['outcome']=='STARTED' for r in rr):why='STARTED'
        elif rr:
            why='OTHER' if any(r['outcome']=='SELECTED_NOT_STARTED' for r in rr) else 'NOT_SELECTED' if any(r['outcome']=='NOT_SELECTED' for r in rr) else 'UNAFFORDABLE'
        elif vv and all(f is None for v,f in vv):why='NO_FAMILY'
        elif b not in c.main_quotes:why='NO_QUOTE'
        else:why='OTHER'
        body.append(dict(year=year,body=b,first_blocker=why,candidate_count=len(rr),candidate_projects=[r['project'] for r in rr],study_references=[v['observation_id'] for v,f in vv],study_results=[{k:r.get(k) for k in ('year','sponsor','result','observation_id')} for r in studies[b]],quote_present=b in c.main_quotes))
    sponsors=[]
    for s in c.requesters:
        rr=bysp[s]; chosen=[r for r in rr if r['project'] in selected];target=min(rr,key=lambda r:(D(r['commitment']),r['project'])) if rr else None
        sponsors.append(dict(year=year,sponsor=s,funds=target['funds'] if target else str(k.state.accounts['route1:budget:'+s].balance),target=target['body'] if target else None,commitment=target['commitment'] if target else None,outcome='STARTED' if any(r['project'] in started for r in rr) else 'SELECTED_NOT_STARTED' if chosen else target['outcome'] if target else 'NO_CANDIDATE',selected=[r['project'] for r in chosen]))
    programs=getattr(getattr(c,'local',None),'program_decisions',[])
    if programs:
        for r in programs:
            assert r['study_reference'] and r['study_receipt']
            br=next(x for x in body if x['body']==r['body']);sr=next(x for x in sponsors if x['sponsor']==r['sponsor'])
            br.setdefault('program_decisions',[]).append(r);sr.setdefault('program_decisions',[]).append(r)
            if r['outcome']=='STARTED':br['first_blocker']='STARTED'
    for label,rows in [('body',body),('sponsor',sponsors),('candidate',candidates)]:
        with (d/(str(year)+'_'+label+'.json')).open('w') as f:json.dump(rows,f,indent=2,sort_keys=True)
