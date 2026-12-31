"""Experimental five-switch inputs and read-only source projections."""
from pathlib import Path
from decimal import Decimal as D,localcontext
from collections import defaultdict
import csv,json,hashlib,math
from dataclasses import replace
from rendezvous_decimal_fallback_test_only import stack
H=Path(__file__).resolve().parent
SET=json.loads((H/'growth3_settings.json').read_text())
SPEC={}
SOURCES={}
def active(key):return SPEC.get('growth3',{}).get(key,False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prospecting(s):
    return replace(s,m_max=D(SET['mobilization'])*D(SPEC.get("capital_bundle",{}).get("mobilization_multiplier","1"))) if active('Q') else s
def load_earth(root,clock):
    from simulation.offworld_mvp.build8.country_capital_input import SOURCES as src,SUCCESSOR_SOURCE
    first,last=clock['start_year'],clock['end_year']
    totals=defaultdict(D); counts=defaultdict(int)
    for i,relative in enumerate((*src,SUCCESSOR_SOURCE)):
        path=Path(root)/relative;SOURCES['earth/'+relative]=sha(path)
        lo,hi=((first,2031),(2032,2060),(2061,last))[i]
        with path.open() as f:
            for line in f:
                r=json.loads(line); y=r['year']
                if lo<=y<=hi:
                    totals[y]+=D(str(r['gross_output']));counts[y]+=1
    assert set(totals)==set(range(first,last+1)) and set(counts.values())=={80}
    return {str(y):str(v) for y,v in totals.items()}
def read_input(name):
    p=H.parent/name;SOURCES[name]=sha(p)
    return json.loads(p.read_text())
def geometry(audit):
    a=read_input('VEHICLE_FLYBY_AUTHORED_TEST_ONLY.json')
    r=read_input('RENDEZVOUS_KT_AUTHORED_TEST_ONLY.json')
    giant=read_input('PR427_COMPLETE_MOON_GIANT_RENDEZVOUS_REPORT_TEST_ONLY.json')
    p=H.parent/'RENDEZVOUS_V2_PRICES_TEST_ONLY.csv';SOURCES[p.name]=sha(p)
    first=int(a['launch_cost_year_base'])
    geo={}
    for x in csv.DictReader(p.open()):
        if int(x['year'])==first and x['status']=='PRICED_TEST_ONLY':
            geo[x['body']]=(float(x['departure_delta_v_km_s']),float(x['arrival_braking_delta_v_km_s']),float(x['flight_days']),x['run_identity'])
    mu=float(a['earth_mu_km3_s2']);radius=float(a['earth_mean_radius_km'])+float(a['parking_orbit_altitude_km'])
    for x in giant['giant_rendezvous']:
        if x['year']==first:
            dep=float(x['departure_vinf_km_s'])
            geo[x['body']]=(math.sqrt(dep*dep+2*mu/radius)-math.sqrt(mu/radius),float(x['arrival_braking_delta_v_km_s']),float(x['flight_days']),SOURCES['PR427_COMPLETE_MOON_GIANT_RENDEZVOUS_REPORT_TEST_ONLY.json'])
    # The local lunar calculation in the original report has its own explicit delta-v pair.
    for row in audit['matrix']:
        if row['calendar_year']!=first or row['mission_type']!='rendezvous':continue
        if row['body'] not in geo and row['selected_source']=='pr427_complete_moon_giant' and row['selected_model_units']==giant['moon']['rendezvous_model_units']:
            x=giant['moon'];geo[row['body']]=(x['departure_delta_v_km_s'],x['arrival_braking_delta_v_km_s'],0.,SOURCES['PR427_COMPLETE_MOON_GIANT_RENDEZVOUS_REPORT_TEST_ONLY.json'])
    return a,r,geo
def quote_table(audit,clock):
    a,r,geo=geometry(audit); first=clock['start_year'];out={}
    for y in range(first,clock['end_year']+1):
        v=dict(a,hydrolox_exhaust_velocity_km_s=str(D(a['hydrolox_exhaust_velocity_km_s'])*(1+D(SET['propulsion_growth']))**(y-first)))
        rows={}
        for b,(dep,arr,days,source) in geo.items():
            (nb,brake),_=stack(arr,float(a['payload_kg']),v)
            (nd,mass),_=stack(dep,brake,v)
            if isinstance(mass,D):
                with localcontext() as ctx:
                    ctx.prec=60
                    total=mass*D(a['launch_cost_usd_per_kg_leo'])+D(r['rendezvous_fixed_mission_cost_usd'])+D(r['operating_cost_usd_per_year_of_flight'])*D(str(days))/D('365.25')
            else:total=mass*float(a['launch_cost_usd_per_kg_leo'])+float(r['rendezvous_fixed_mission_cost_usd'])+float(r['operating_cost_usd_per_year_of_flight'])*days/365.25
            rows[b]={'body':b,'year':y,'classification':'PLACEHOLDER','source':'growth3_propulsion_scaled','source_year':y,'geometry_source':source,'departure_delta_v':str(dep),'arrival_delta_v':str(arr),'flight_days':str(days),'exhaust_velocity':v['hydrolox_exhaust_velocity_km_s'],'departure_stages':nd,'braking_stages':nb,'price_usd':str(total)}
        out[str(y)]=rows
    return out
def earth_growth(spec,y,first):
    if spec.get('growth3',{}).get('E'):
        o=spec['earth_output'];return D(o[str(y)])/D(o[str(first)])
    return None
