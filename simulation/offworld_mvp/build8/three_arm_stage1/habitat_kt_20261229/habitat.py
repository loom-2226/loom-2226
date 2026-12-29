"""PLACEHOLDER habitat cost and public-study-only settlement programs."""
import csv,json,sqlite3
from pathlib import Path
from decimal import Decimal as D,localcontext,ROUND_CEILING
from fractions import Fraction as F
from collections import defaultdict
H=Path(__file__).resolve().parent
SET=json.loads((H/'habitat_settings.json').read_text())
FACTORS={}
def enabled(spec,k):return spec.get('habitat',{}).get(k,SET['switches_default'][k])
def housing_base(spec,base):return D(spec.get('habitat',{}).get('housing_base',base))
def cost(spec,b):return D(FACTORS[b]['C_b']) if enabled(spec,'HK') else D(1)
def capacity(spec,b,money,base,quantum):
    if not enabled(spec,'HK') and 'habitat' not in spec:return money*D(base)
    if not enabled(spec,'HK'):return money*housing_base(spec,base)
    with localcontext() as ctx:
        ctx.prec=80
        return (money*housing_base(spec,base)/cost(spec,b)).quantize(quantum)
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
        gm=rad=None;src=None
        if len(ids)==1:
            gm,rad=db.execute('SELECT coalesce(p.gm_km3_s2,d.gm_km3_s2),coalesce(p.mean_radius_km,d.mean_radius_km) FROM entities e LEFT JOIN celestial_properties p USING(entity_id) LEFT JOIN celestial_dynamics d USING(entity_id) WHERE e.entity_id=?',(next(iter(ids)),)).fetchone()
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
            rows[b]=dict(body=b,body_class=body['class'],environment=o.get('habitat',base['habitat']),**values,G=str(G),T=str(T),P=str(P),C_b=str(C),**{k+'_source':v for k,v in sources.items()},defaults=','.join(k for k,v in sources.items() if v.startswith('CLASS_DEFAULT')))
    db.close();science.close();baseline.close()
    return rows

def program_pay(e,k,c,year):
    """Only public paid A1 study views; the same paid wage and levy rule as X."""
    e.program_jobs={}
    e.program_decisions=[]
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
