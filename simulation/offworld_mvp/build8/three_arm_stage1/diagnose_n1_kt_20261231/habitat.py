"""PLACEHOLDER habitat cost and public-study-only settlement programs."""
import csv,json,sqlite3
from pathlib import Path
from decimal import Decimal as D,localcontext,ROUND_CEILING
from fractions import Fraction as F
from collections import defaultdict
H=Path(__file__).resolve().parent
SET=json.loads((H/'habitat_settings.json').read_text())
FACTORS={}
ACTIVE_YEAR=None
def enabled(spec,k):return spec.get('habitat',{}).get(k,SET['switches_default'][k])
def housing_base(spec,base):return D(spec.get('habitat',{}).get('housing_base',base))
def crowding(spec,b,pop=0):
    if not enabled(spec,'CR'):return D(1)
    with localcontext() as ctx:
        ctx.prec=80
        return (1+D(str(pop))/(D(spec['habitat']['rho'])*D(FACTORS[b]['area_km2']))).quantize(D(1).scaleb(-SET['factor_decimal_places']))
def cost(spec,b,pop=0):
    import workfamily as wf
    base=wf.native_capex_multiplier(wf.spec_cfg(spec),b,ACTIVE_YEAR) if wf.active(spec,'WF') else D(FACTORS[b]['C_b']) if enabled(spec,'HK') else D(1)
    if not enabled(spec,'CR'):return base
    with localcontext() as ctx:
        ctx.prec=80
        value=(base*crowding(spec,b,pop)).quantize(D(1).scaleb(-SET['factor_decimal_places']))
        import capital
        if capital.on(spec,'AG') or capital.on(spec,'LR'):value=(value*capital.housing_factor(spec,pop)).quantize(D(1).scaleb(-SET['factor_decimal_places']))
        return value
def rank_score(spec,b,quote,j,pop=0):
    if not enabled(spec,'VF'):return D(quote)*cost(spec,b,pop)/j
    with localcontext() as ctx:
        ctx.prec=80
        return D(FACTORS[b]['radius_km'])**D(spec['habitat']['er'])/(D(quote)*cost(spec,b,pop))
def capacity(spec,b,money,base,quantum,pop=0):
    if not enabled(spec,'HK') and 'habitat' not in spec:return money*D(base)
    if not enabled(spec,'HK'):return money*housing_base(spec,base)
    with localcontext() as ctx:
        ctx.prec=80
        return (money*housing_base(spec,base)/cost(spec,b,pop)).quantize(quantum)
def read_factors():
    # Only named public catalog and scientific evidence fields. Never access realization tables.
    root=H.parents[4]
    catalog=list(csv.DictReader((H.parent/'explorer_data_kt_20261228'/'body_catalog.csv').open()))
    db=sqlite3.connect('file:'+str(root/'data/LOOM_2226.sqlite3')+'?mode=ro&immutable=1',uri=True)
    science=sqlite3.connect('file:'+str(root/'simulation/offworld_mvp/build7/qualification/reference_snapshot/LOOM_SOLAR_WORLD_SCIENCE_LAB_v0_1.sqlite3')+'?mode=ro&immutable=1',uri=True)
    baseline=sqlite3.connect('file:'+str(root/'dev/solar_baseline_02_wgccre/LOOM_SOLAR_BASELINE_02_WGCCRE_CANDIDATE_V10.sqlite3')+'?mode=ro&immutable=1',uri=True)
    rows={}
    for body in catalog:
        b=body['body_id'];base=SET['class_defaults'][body['class']];o=SET['overrides'].get(b,{})
        values={k:base[k] for k in ('g','R','Text','pext','phab')};sources={k:'CLASS_DEFAULT_PLACEHOLDER' for k in values}
        ids={r[0] for r in db.execute('SELECT entity_id FROM entities WHERE name=? OR display_name_short=?',(body['name'],body['name']))}
        if not ids:ids={r[0] for r in db.execute('SELECT entity_id FROM entities WHERE upper(name)=? OR upper(display_name_short)=?',(b,b))}
        gm=rad=None;src=None;radius_candidates=[]
        if len(ids)==1:
            gm,rad=db.execute('SELECT coalesce(p.gm_km3_s2,d.gm_km3_s2),coalesce(p.mean_radius_km,d.mean_radius_km) FROM entities e LEFT JOIN celestial_properties p USING(entity_id) LEFT JOIN celestial_dynamics d USING(entity_id) WHERE e.entity_id=?',(next(iter(ids)),)).fetchone()
            if rad and D(str(rad))>0:radius_candidates.append((rad,'PUBLIC_DB_RADIUS'))
            if gm and rad:src='PUBLIC_DB_GM_RADIUS'
        if not src:
            q=defaultdict(list)
            for prop,val,unit in science.execute("SELECT property_code,value_numeric,unit FROM scientific_assertion WHERE body_id=? AND ontology IN ('REAL_EVIDENCE','MODEL_INFERENCE','DERIVED') AND value_numeric IS NOT NULL AND property_code IN ('GM','MEAN_RADIUS','EFFECTIVE_DIAMETER')",(b,)):
                q[prop].append((val,unit))
            def single(k,unit):
                z={D(str(v)) for v,u in q[k] if u==unit and v>0}
                return next(iter(z)) if len(z)==1 else None
            gm=single('GM','km^3/s^2') or single('GM','km3/s2')
            rad=single('MEAN_RADIUS','km') or ((single('EFFECTIVE_DIAMETER','km') or D(0))/2)
            if rad and D(str(rad))>0:radius_candidates.append((rad,'PUBLIC_SCIENCE_CANDIDATE_RADIUS'))
            if gm and rad:src='PUBLIC_SCIENCE_CANDIDATE_GM_RADIUS'
        if not src:
            # Reconciled public candidate sources, excluding held and bounded records.
            q=defaultdict(set)
            for prop,val,unit in baseline.execute("SELECT property_code,normalized_value,normalized_unit FROM candidate_assertion WHERE body_id=? AND disposition='CANDIDATE' AND property_code IN ('GM','MEAN_RADIUS','EFFECTIVE_DIAMETER')",(b,)):
                try:
                    z=D(val)
                    if z>0:q[prop,unit].add(z)
                except (ArithmeticError,TypeError,ValueError):pass
            def one(prop,unit):
                a=q[prop,unit];return next(iter(a)) if len(a)==1 else None
            gm=one('GM','km^3/s^2')
            rad=one('MEAN_RADIUS','km') or ((one('EFFECTIVE_DIAMETER','km') or D(0))/2)
            if rad and D(str(rad))>0:radius_candidates.append((rad,'PUBLIC_RECONCILED_CANDIDATE_RADIUS'))
            if gm and rad:src='PUBLIC_RECONCILED_CANDIDATE_GM_RADIUS'
        with localcontext() as ctx:
            ctx.prec=80
            quantum=D(1).scaleb(-SET['factor_decimal_places'])
            if src:
                values['g']=str((D(str(gm))*1000/D(str(rad))**2/D(SET['standard_gravity_m_s2'])).quantize(quantum));sources['g']=src
            for k in values:
                if k in o:values[k]=o[k];sources[k]='HABITAT_OVERRIDE_PLACEHOLDER: '+o.get('source','')
            v={k:D(x) for k,x in values.items()}
            G=abs(1-v['g']);R=v['R'];T=(abs(v['Text']-D(SET['habitat_target_temperature_K']))/D(SET['habitat_target_temperature_K'])).quantize(quantum);P=(abs(v['pext']/v['phab']-1)).quantize(quantum)
            C=1+sum(D(SET[k])*z for k,z in zip(('kg','kr','kt','kp'),(G,R,T,P)))
            radius,rsource=(rad,src) if src else radius_candidates[0] if radius_candidates else (SET['radius_defaults_km'][body['class']],'CLASS_DEFAULT_PLACEHOLDER')
            radius=D(str(radius));assert radius>0
            area=(4*D(SET['pi'])*radius**2).quantize(quantum)
            rows[b]=dict(radius_km=str(radius),radius_source=rsource,area_km2=str(area),body=b,body_class=body['class'],environment=o.get('habitat',base['habitat']),**values,G=str(G),T=str(T),P=str(P),C_b=str(C),**{k+'_source':v for k,v in sources.items()},defaults=','.join(k for k,v in sources.items() if v.startswith('CLASS_DEFAULT')))
    db.close();science.close();baseline.close()
    return rows

def program_pay(e,k,c,year):
    """Only public paid A1 study views; the same paid wage and levy rule as X."""
    e.program_jobs={}
    e.program_decisions=[]
    if enabled(e.spec,'NM2'):return program_pay_anywhere(e,k,c,year)
    if not enabled(e.spec,'NM'):return
    from offworld_kernel.model import TxPurpose
    from offworld_kernel.mvp_state import ActionKind
    candidates=defaultdict(list)
    for (b,s),(v,f) in c.study_views.items():
        if f is not None or v['families_found']:continue
        matches=[r for r in c.studies if r['stage']=='A1' and r['result']=='SUPPORTS_ADVANCE' and r.get('observation_id')==v['observation_id']]
        if matches:candidates[b].append((v['year'],s,v))
    for b in sorted(set(candidates)|set(e.programs)):
        old=e.programs.get(b)
        if old: s=old['sponsor'];v=old
        else:_,s,v=min(candidates[b],key=lambda x:(x[0],x[1]))
        aid=e.sponsor_accounts[s];funds=e.cash(k,aid);envelope=e.money(funds*D(SET['p']))
        wage=D(e.program_wage);due=e.money(D(SET['j0'])*wage);paid=e.money(min(due,envelope))
        pid='settlement-program:'+b
        study=v.get('study_reference',v.get('observation_id'));receipt=v['study_receipt']
        row=dict(year=year,body=b,sponsor=s,project_id=pid,study_reference=study,study_receipt=receipt,funds=str(funds),envelope=str(envelope),wages=str(paid),jobs=str(paid/wage),housing_spending='0',housing_added='0',decision_reference='',wage_transaction='',housing_transaction='',outcome='UNFUNDED')
        if paid:
            ev=k.event(year,s,ActionKind.AUTHORIZE_ACTIVITY,'SETTLEMENT_PROGRAM_PAYROLL',(pid,b,str(due),str(paid)),(study,receipt))
            first=len(k.state.transactions)
            # Count as paid base jobs, not mining output; no imputed mining service jobs.
            assert e.pay_wage(k,year,b,aid,paid,'site',(ev.id,))==paid
            tx=k.state.transactions[first];assert F(tx.amount)==F(paid) and tx.source_account==aid
            e.program_jobs[b]=paid/wage
            row.update(decision_reference=ev.id,wage_transaction=tx.id,outcome='FUNDED' if old else 'STARTED')
            if not old:
                capex=envelope-paid
                if capex:
                    htx=k.transfer(year,aid,e.external[b],capex,TxPurpose.CAPEX,parent_ids=(ev.id,))
                    quantum=D(1).scaleb(-e.demo['flow_decimal_places'])
                    added=capacity(e.spec,b,capex,e.demo['values']['housing_capacity_per_capital'],quantum)
                    e.housing[b]+=added
                    row.update(housing_spending=str(capex),housing_added=str(added),housing_transaction=htx.id)
                e.programs[b]=dict(sponsor=s,body=b,project_id=pid,first_year=year,study_reference=study,study_receipt=receipt,decision_reference=ev.id,funding_transaction=tx.id)
        e.program_rows.append(row);e.program_decisions.append(row)

def program_pay_anywhere(e,k,c,year):
    """Shared budget; rank only public sponsor-observed positive study candidates."""
    import physical_place as pp
    from offworld_kernel.model import TxPurpose
    from offworld_kernel.mvp_state import ActionKind
    spec=e.spec['habitat']; j=D(spec['j0']); p=D(spec['p']); wage=D(e.program_wage)
    import capital
    due=e.money(j*wage)
    # Same founding multiplier as the inherited demographic rule. A new paid job
    # needs its founder housing funded as physical capital, not merely payroll.
    founding=F(e.demo['values']['founding_residents_per_base_job'])
    quantum=F(e.quantum)
    def first_year_pay(left,b):
        wage=capital.wage(e,b);due=e.money(j*wage)
        ratio=founding*F(cost(e.spec,b,e.population[b]))/F(housing_base(e.spec,e.demo['values']['housing_capacity_per_capital']))/F(wage)
        units=min(int(F(due)/quantum),int((F(left)/quantum)/(1+ratio)))
        reserve=-(-units*ratio.numerator//ratio.denominator)
        return e.money(D(units)*e.quantum),e.money(D(reserve)*e.quantum)
    approved={r['observation_id'] for r in c.studies if r['stage']=='A1' and r['result']=='SUPPORTS_ADVANCE' and r.get('observation_id')}
    quotes=pp.QUOTES[str(year)]
    bysp=defaultdict(list)
    for (b,s),(v,f) in c.study_views.items():
        if v['observation_id'] in approved and b not in e.programs:
            bysp[s].append((b,v))
    existing=defaultdict(list)
    for b,v in e.programs.items():existing[v['sponsor']].append((b,v))
    for s in c.requesters:
        aid=e.sponsor_accounts[s];funds=e.cash(k,aid);envelope=e.money(funds*p);left=envelope
        rows=[];new=[]
        def row(b,v,old=False):
            q=quotes.get(b);score=rank_score(e.spec,b,q['price_usd'],j,e.population[b]) if q else None
            return dict(year=year,body=b,sponsor=s,project_id='settlement-program:'+b,study_reference=v.get('study_reference',v.get('observation_id')),study_receipt=v['study_receipt'],funds=str(funds),envelope=str(envelope),budget_before=str(left),wages='0',jobs='0',housing_spending='0',housing_added='0',housing_reserved='0',decision_reference='',wage_transaction='',housing_transaction='',outcome='UNFUNDED',quote_usd=q['price_usd'] if q else '',housing_cost=str(cost(e.spec,b,e.population[b])),rank_score=str(score) if score is not None else '',existing=old)
        def pay(r):
            nonlocal left
            b=r['body'];wage=capital.wage(e,b);due=e.money(j*wage);paid,reserved=(e.money(min(due,left)),D(0)) if r['existing'] else first_year_pay(left,b)
            if not paid:return
            ev=k.event(year,s,ActionKind.AUTHORIZE_ACTIVITY,'SETTLEMENT_PROGRAM_PAYROLL',(r['project_id'],b,str(due),str(paid)),(r['study_reference'],r['study_receipt']))
            first=len(k.state.transactions)
            assert e.pay_wage(k,year,b,aid,paid,'site',(ev.id,))==paid
            tx=k.state.transactions[first];assert F(tx.amount)==F(paid) and tx.source_account==aid
            left-=paid+reserved;e.program_jobs[b]=capital.paid_jobs(e,paid,wage)
            r.update(wages=str(paid),jobs=str(capital.paid_jobs(e,paid,wage)),housing_reserved=str(reserved),decision_reference=ev.id,wage_transaction=tx.id,outcome='FUNDED' if r['existing'] else 'STARTED')
            if not r['existing']:
                e.programs[b]=dict(sponsor=s,body=b,project_id=r['project_id'],first_year=year,study_reference=r['study_reference'],study_receipt=r['study_receipt'],decision_reference=ev.id,funding_transaction=tx.id)
                new.append(r)
        import demand
        order=sorted(existing[s],key=lambda bv:(-e.population[bv[0]],bv[0])) if demand.on(e.spec,"KP") else sorted(existing[s])
        for b,v in order:
            r=row(b,v,True);pay(r);rows.append(r)
        candidates=sorted(((b,v) for b,v in bysp[s]),key=lambda bv:((-1 if enabled(e.spec,'VF') else 1)*rank_score(e.spec,bv[0],quotes[bv[0]]['price_usd'],j,e.population[bv[0]]) if bv[0] in quotes else D('Infinity'),bv[0]))
        for b,v in candidates:
            r=row(b,v)
            if b in e.programs:r['outcome']='ALREADY_PROGRAMMED'
            elif b not in quotes:r['outcome']='NO_QUOTE'
            else:pay(r)
            rows.append(r)
        if new:
            housing=left;weight=sum(D(r['wages']) for r in new)
            for i,r in enumerate(new):
                extra=left if i==len(new)-1 else e.money(housing*D(r['wages'])/weight)
                capex=D(r['housing_reserved'])+extra
                if capex:
                    b=r['body'];tx=k.transfer(year,aid,e.external[b],capex,TxPurpose.CAPEX,parent_ids=(r['decision_reference'],))
                    added=capacity(e.spec,b,capex,e.demo['values']['housing_capacity_per_capital'],D(1).scaleb(-e.demo['flow_decimal_places']),e.population[b])
                    e.housing[b]+=added;left-=extra
                    r.update(housing_spending=str(capex),housing_added=str(added),housing_transaction=tx.id)
        assert F(envelope)-F(left)==sum((F(r['wages'])+F(r['housing_spending']) for r in rows),F()) and left>=0
        for r in rows:
            r['budget_closing']=str(left)
            e.program_decisions.append(r)
            if r['existing'] or r['outcome']=='STARTED':e.program_rows.append(r)
