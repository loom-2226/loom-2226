"""Bundle 11 rules. No runtime side effects. Integrate into a copy of the
selected Bundle 10 engine; never execute this module as a simulation."""
from dataclasses import dataclass
from decimal import Decimal as D, ROUND_DOWN, localcontext
from fractions import Fraction
from pathlib import Path
import hashlib, json

HERE = Path(__file__).resolve().parent
SET = json.loads((HERE/'workfamily_settings.json').read_text())
ENV = json.loads((HERE/'body_environments.json').read_text())
ZERO, ONE = D(0), D(1)

def cfg(case):
    return {**SET,**SET['switches'],**SET['grid'][case]}

def spec_cfg(spec):return {**SET,**SET['switches'],**spec.get('workfamily',{})}
def active(spec,key):return bool(spec.get('workfamily',{}).get(key,False))
def milestone(s,effect,year,default):
    return next((D(m['value']) for m in s['milestones'] if m['effect']==effect and s.get(m['switch']) and year>=m['year']),D(default))

def identity(case, baseline_identity):
    return hashlib.sha256(json.dumps({
        'baseline': baseline_identity, 'case':case,'settings':cfg(case),
        'environment_sha256':hashlib.sha256((HERE/'body_environments.json').read_bytes()).hexdigest()
    },sort_keys=True).encode()).hexdigest()

def require_run_authorization():
    if not SET['execution_authorized'] or not SET['baseline']:
        raise RuntimeError('N0 not selected or execution not authorized by KT')

def on(s,key): return bool(s.get(key,False))
def v(s,key): return D(s[key])
def enabled_at(s,key,year,date): return on(s,key) and year>=s[date]
def q(x,quantum): return D(x).quantize(quantum,rounding=ROUND_DOWN)
def nonnegative(x): return max(ZERO,D(x))

def env(body,field):return D(ENV[body][field]['value'])

@dataclass
class Population:
    workers: D = ZERO
    native_families: D = ZERO
    spin_families: D = ZERO

    @property
    def total(self):
        return self.workers+self.native_families+self.spin_families

    def employed_supply(self,s):
        return self.workers+v(s,'family_workforce_fraction')*(self.native_families+self.spin_families)

def birth_factor(s,body,year,spin=False):
    if not on(s,'GRAVITY'):return ONE
    target=v(s,'full_birth_gravity_g')
    if s.get('QUALIFIED'):target=milestone(s,'qualified_birth_gravity',year,target)
    gravity=v(s,'spin_gravity_g') if spin else env(body,'gravity_g')
    return min(ONE,gravity/target)

def pressures(s,body,spin=False):
    pressure=v(s,'spin_pressure_bar') if spin else env(body,'pressure_bar')
    temp=v(s,'spin_temperature_K') if spin else env(body,'temperature_K')
    radiation=env(body,'radiation')*(v(s,'spin_radiation_multiplier') if spin else ONE)
    return abs(pressure/v(s,'pressure_target_bar')-ONE),abs(temp-v(s,'temperature_target_K'))/v(s,'temperature_target_K'),radiation

def native_capex_multiplier(s,body,year):
    p,t,r=pressures(s,body)
    # Shielding and pressure shell are capital; thermal and energy service recur.
    return (ONE+v(s,'native_housing_pressure_cost')*p+v(s,'native_housing_radiation_cost')*r)*milestone(s,'housing_cost_multiplier',year,ONE)

def annual_cost(s,body,year,spin=False):
    if not on(s,'LIVING'):return ZERO,ZERO
    p,t,r=pressures(s,body,spin)
    access=env(body,'water_access')
    energy=env(body,'r_AU')*v(s,'energy_cost_per_person')
    local=p*v(s,'cost_pressure_per_person')+t*v(s,'cost_temperature_per_person')+energy+access*v(s,'cost_water_import_surcharge_per_person')
    local+=r*v(s,'cost_radiation_per_person')*milestone(s,'radiation_maintenance_multiplier',year,ONE)
    imports=(ONE-access)*v(s,'cost_water_import_surcharge_per_person')*milestone(s,'water_import_multiplier',year,ONE)
    imports*=milestone(s,'food_import_multiplier',year,ONE)
    return local,imports

def living_invoice(s,body,year,pop,available,quantum):
    n,i=annual_cost(s,body,year)
    sn,si=annual_cost(s,body,year,True)
    local=(pop.workers+pop.native_families)*n+pop.spin_families*sn
    imported=(pop.workers+pop.native_families)*i+pop.spin_families*si
    total=local+imported
    ratio=min(ONE,available/total) if total else ZERO
    return {'local_due':local,'import_due':imported,'local_payable':q(local*ratio,quantum),'import_payable':q(imported*ratio,quantum)}

def spin_offer(s,body,year,native_cost_per_home,investment_cash,required_room,quantum):
    """Offer only; the ledger must settle before capacity is credited.
    Local and external settlement investors may take a funded ownership share."""
    if not on(s,'SPIN') or required_room<=0:return ZERO,ZERO
    cost=native_cost_per_home*v(s,'spin_cost_multiple')
    if cost<=0:raise ValueError('non-positive spin cost')
    room=q(min(required_room,investment_cash*v(s,'spin_investment_share')/cost),quantum)
    return room,room*cost

def advance(s,body,year,opening,native_capacity,spin_capacity,paid_jobs,
            wage_per_job,base_cost_per_person,native_home_cost,spin_home_cost,
            available_family_savings,arrival_response,travel_pull,
            base_birth_rate,base_death_rate,birth_crowding_slope,
            death_crowding_slope,leaving_share,quantum,founders=ZERO):
    """One year of group bookkeeping. paid_jobs is payroll-backed capacity,
    not a forecast or unfunded job bonus. Family housing financing is an
    affordability test; the caller must allocate actual homes before entry.
    All stock/flow values are expected people, and the exact identity holds."""
    if not on(s,'WF'):raise ValueError('OFF must call the original baseline, not this function')
    with localcontext() as ctx:
        ctx.prec=80
        p=Population(opening.workers,opening.native_families,opening.spin_families)
        if not on(s,'SPIN') and p.spin_families:
            raise ValueError('spin stock present in no-spin case')
        lc,ic=annual_cost(s,body,year)
        sc,sic=annual_cost(s,body,year,True)
        native_living=base_cost_per_person+lc+ic
        spin_living=base_cost_per_person+sc+sic
        vacancies=nonnegative(paid_jobs-p.employed_supply(s))
        opening_room=nonnegative(native_capacity-p.workers-p.native_families)
        diagnostic=dict(wage_per_job=wage_per_job,family_earnings_per_person=wage_per_job*v(s,'family_workforce_fraction'),
          base_living_cost=base_cost_per_person,native_incremental_living=lc+ic,spin_incremental_living=sc+sic,
          family_savings_open=available_family_savings,arrival_response=arrival_response,travel_pull=travel_pull,
          founders_requested=founders,founder_jobs_room=vacancies,founder_housing_room=opening_room)
        founders=q(min(founders,vacancies,opening_room),quantum) if wage_per_job>native_living else ZERO
        p.workers+=founders
        vacancies=nonnegative(paid_jobs-p.employed_supply(s))
        room=nonnegative(native_capacity-p.workers-p.native_families)
        diagnostic.update(worker_vacancies_pre=vacancies,worker_room_pre=room,
          worker_opportunity_pre_pull=min(vacancies,room)*arrival_response,
          worker_blocked_wage=q(min(vacancies,room)*arrival_response*travel_pull,quantum) if wage_per_job<=native_living else ZERO)
        worker_arrivals=q(min(vacancies,room)*arrival_response*travel_pull,quantum) if wage_per_job>native_living else ZERO
        p.workers+=worker_arrivals

        # A one-person expected stock is not a literal household; this dial
        # converts resident types without creating or losing people.
        transfer_budget=q(p.workers*v(s,'worker_to_family'),quantum)
        family_earnings=wage_per_job*v(s,'family_workforce_fraction')
        native_disposable=family_earnings-native_living
        spin_disposable=family_earnings-spin_living
        spin_room=nonnegative(spin_capacity-p.spin_families) if on(s,'SPIN') else ZERO
        savings=nonnegative(available_family_savings)
        def affordable(cost,room,disposable):
            return min(room,savings/cost) if cost>0 and disposable>=0 else (room if cost==0 and disposable>=0 else ZERO)

        # Prefer a full-gravity home when it is affordable; otherwise use
        # native housing. No minimum gravity ban, no composite score.
        diagnostic.update(transition_budget=transfer_budget,transition_spin_room=spin_room,transition_spin_savings=savings,
          transition_native_disposable=native_disposable,transition_spin_disposable=spin_disposable)
        moved_spin=q(min(transfer_budget,affordable(spin_home_cost,spin_room,spin_disposable)),quantum)
        p.workers-=moved_spin;p.spin_families+=moved_spin
        savings-=moved_spin*spin_home_cost
        # A worker already occupies a native bed, so changing resident
        # category does not consume a second native bed.
        diagnostic.update(transition_native_room=p.workers,transition_native_savings=savings)
        moved_native=q(min(transfer_budget-moved_spin,affordable(native_home_cost,p.workers,native_disposable)),quantum)
        p.workers-=moved_native;p.native_families+=moved_native
        savings-=moved_native*native_home_cost

        vacancies=nonnegative(paid_jobs-p.employed_supply(s))
        family_job_room=vacancies/v(s,'family_workforce_fraction')
        spin_room=nonnegative(spin_capacity-p.spin_families) if on(s,'SPIN') else ZERO
        diagnostic.update(family_spin_job_room_pre=family_job_room,family_spin_room_pre=spin_room,family_spin_savings_pre=savings)
        spin_arrivals=q(min(family_job_room,affordable(spin_home_cost,spin_room,spin_disposable))*arrival_response*travel_pull,quantum)
        p.spin_families+=spin_arrivals;savings-=spin_arrivals*spin_home_cost
        vacancies=nonnegative(paid_jobs-p.employed_supply(s))
        native_room=nonnegative(native_capacity-p.workers-p.native_families)
        diagnostic.update(family_native_job_room_pre=vacancies/v(s,'family_workforce_fraction'),family_native_room_pre=native_room,family_native_savings_pre=savings)
        native_arrivals=q(min(vacancies/v(s,'family_workforce_fraction'),affordable(native_home_cost,native_room,native_disposable))*arrival_response*travel_pull,quantum)
        p.native_families+=native_arrivals;savings-=native_arrivals*native_home_cost

        native_density=(p.workers+p.native_families)/native_capacity if native_capacity else ZERO
        spin_density=p.spin_families/spin_capacity if spin_capacity else ZERO
        def natural(n,density,rate):
            births=q(n*base_birth_rate*rate,quantum)
            deaths=q(n*(base_death_rate+death_crowding_slope*density/(ONE+density)),quantum)
            return births,min(n,deaths)
        bw,dw=natural(p.workers,native_density,ZERO)
        bn,dn=natural(p.native_families,native_density,birth_factor(s,body,year))
        bs,ds=natural(p.spin_families,spin_density,birth_factor(s,body,year,True))
        p.workers-=dw;p.native_families+=bn-dn;p.spin_families+=bs-ds
        excess=nonnegative(p.employed_supply(s)-paid_jobs)
        dep_w=q(min(p.workers,excess)*leaving_share,quantum)
        p.workers-=dep_w
        remaining=nonnegative(p.employed_supply(s)-paid_jobs)/v(s,'family_workforce_fraction')
        family_total=p.native_families+p.spin_families
        family_depart=q(min(family_total,remaining)*leaving_share,quantum)
        dep_n=q(family_depart*p.native_families/family_total,quantum) if family_total else ZERO
        dep_s=family_depart-dep_n
        p.native_families-=dep_n;p.spin_families-=dep_s
        births=bn+bs;deaths=dw+dn+ds;arrivals=worker_arrivals+native_arrivals+spin_arrivals;departures=dep_w+dep_n+dep_s
        assert min(p.workers,p.native_families,p.spin_families)>=0
        assert Fraction(p.total)==Fraction(opening.total)+Fraction(founders)+Fraction(arrivals)+Fraction(births)-Fraction(deaths)-Fraction(departures)
        return p,dict(body=body,year=year,workers=p.workers,native_families=p.native_families,spin_families=p.spin_families,residents=p.total,
          native_housing=native_capacity,spin_housing=spin_capacity,founders=founders,arrivals=arrivals,worker_arrivals=worker_arrivals,native_family_arrivals=native_arrivals,spin_family_arrivals=spin_arrivals,
          worker_to_native_family=moved_native,worker_to_spin_family=moved_spin,births=births,native_births=bn,spin_births=bs,deaths=deaths,departures=departures,
          paid_jobs=paid_jobs,workforce=p.employed_supply(s),native_living_cost=native_living,spin_living_cost=spin_living,
          family_savings_used=nonnegative(available_family_savings)-savings,
          job_room=nonnegative(paid_jobs-p.employed_supply(s)),native_room=nonnegative(native_capacity-p.workers-p.native_families),
          spin_room=nonnegative(spin_capacity-p.spin_families),worker_pay_covers_living=wage_per_job>native_living,family_pay_covers_native=native_disposable>=0,
          family_pay_covers_spin=spin_disposable>=0,**diagnostic)

def input_hashes():
    return {n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in ('workfamily_settings.json','body_environments.json','workfamily.py','local_demand.py','settlement_trade.py','habitat.py','history.py')}

def correct_factors(rows,settings):
    from copy import deepcopy
    r=deepcopy(rows)
    with localcontext() as ctx:
        ctx.prec=80
        quantum=D(1).scaleb(-settings['factor_decimal_places'])
        for b,row in r.items():
            for target,key in [('g','gravity_g'),('R','radiation'),('Text','temperature_K'),('pext','pressure_bar')]:
                row[target]=str(env(b,key));row[target+'_source']=ENV[b][key]['label']+': '+ENV[b][key]['source']
            row['G']=str(abs(ONE-D(row['g'])))
            row['T']=str((abs(D(row['Text'])-D(settings['habitat_target_temperature_K']))/D(settings['habitat_target_temperature_K'])).quantize(quantum))
            row['P']=str(abs(D(row['pext'])/D(row['phab'])-ONE).quantize(quantum))
            row['C_b']=str(ONE+sum(D(settings[k])*D(row[x]) for k,x in zip(('kg','kr','kt','kp'),('G','R','T','P'))))
    return r

def direct_freight(source,destination,year,pp):
    import demand
    with localcontext() as c:
        c.prec=80
        a,b=(D(demand.FLUX[x]['r_AU']) for x in (source,destination))
        # Circular coplanar transfer-energy proxy: two Hohmann impulses.
        # 29.78 km/s circular speed at 1 AU is an authored input.
        v0=D(SET['orbital_speed_reference_km_s'])
        dv=v0*(abs((2*b/(a+b)).sqrt()-ONE)/a.sqrt()+abs(ONE-(2*a/(a+b)).sqrt())/b.sqrt())
        ve=min(D(pp.QUOTES[str(year)][x]['exhaust_velocity']) for x in (source,destination))
        burden=D(SET['transfer_scale'])*dv/ve
        return (D(pp.SET['freight_coefficient'])*(burden.exp()-ONE)).quantize(D(1).scaleb(-pp.SET['freight_decimal_places']))

def migration_pull(spec,body,year,pp):
    if not pp.enabled(spec,"PULL"):return ONE
    # An absent route cannot carry migrants; existing residents and local
    # births remain unaffected. The inherited quote catalog is unchanged.
    if body not in pp.QUOTES.get(str(year),{}):return ZERO
    return pp.pull(body,year)
