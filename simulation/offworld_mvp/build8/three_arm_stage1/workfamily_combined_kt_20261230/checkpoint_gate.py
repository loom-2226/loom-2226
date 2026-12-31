"""Route 1 Gate 2: 2027-2029 Scenario B continuation on one conserved ledger."""
__package__ = "simulation.offworld_mvp.build8"
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
import csv, pickle, time, resource, os
from pathlib import Path
import chunk_checkpoint as chunks
import growth3
import demand
import capital
from opening_gate import run_gate1 as growth3_gate1
PLUMBING = None
CLOCK = None
MODE = None

RUN_DIRECTORY = None
RUN_IDENTITY = None
RESUME_FILE = None
PROFILE = None

def checkpoint_year(year, k, rows, campaign, trial, purchased, followon_funded, claims, spent, started, tick, previous_elapsed):
    if RUN_DIRECTORY is None:
        return
    import habitat as hb
    hb.ACTIVE_YEAR=year+1
    if year==CLOCK["start_year"]:
        if hasattr(campaign,"initial_frontier"):campaign.initial_frontier(year,k)
        campaign.market_opening_balance=str(k.state.accounts[campaign.scenario["project"]["buyer"]["account"]].balance)
        demand.country_year(campaign,year)
    elapsed = previous_elapsed + time.monotonic() - started
    count = len(campaign.started)
    from history import spill
    # Archive only output rows after each completed annual callback.
    if getattr(campaign,"spec",{}).get("growth3") is not None:spill(campaign,RUN_DIRECTORY,year)
    duration = time.monotonic()-tick
    with (RUN_DIRECTORY/"progress_yearly.csv").open("a", newline="") as f:
        csv.writer(f).writerow([year,count,format(duration,".9f"),format(elapsed,".9f"),*chunks.memory()])
    if (year-CLOCK["start_year"]+1)%PLUMBING["log_interval_years"] == 0 or year==CLOCK["end_year"]:
        with (RUN_DIRECTORY/"progress.log").open("a") as f:
            print(year,count,format(elapsed,".3f"),*chunks.memory(),file=f,flush=True)
    if (year-CLOCK["start_year"]+1)%PLUMBING["checkpoint_interval_years"] == 0:
        path=RUN_DIRECTORY/("checkpoint_%d.pkl"%year)
        tmp=path.with_suffix(".tmp")
        factory=campaign.supplier_spend.default_factory
        campaign.supplier_spend.default_factory=D
        try:
            pre,post=chunks.dump(dict(identity=RUN_IDENTITY,year=year,k=k,rows=rows,campaign=campaign,trial=trial,purchased=purchased,followon_funded=followon_funded,claims=claims,spent=spent,elapsed=elapsed,decimal_context=__import__("decimal").getcontext()),path,PLUMBING["checkpoint_chunk_rows"],MODE)
        finally:
            campaign.supplier_spend.default_factory=factory
        with (RUN_DIRECTORY/"checkpoint_memory.csv").open("a",newline="") as f:
            csv.writer(f).writerow([year,MODE,*pre,*post,path.stat().st_size])

from time import perf_counter
from .route1_gate1 import (run_gate1, _resolve_run_setting, CEILINGS, DEFAULT_PRICE, EVIDENCE,
    EVIDENCE_TAG, PUBLIC, PRIVATE, PREFERENCES, PROJECTS, EARTH_V4_ROOT)
from .country_capital_input import load_investment_capacity
from simulation.offworld_mvp.build7.generated_campaign import load_prospecting_scenario
from offworld_kernel.prospecting import derive_mobilization
from offworld_kernel.model import AccountKind, TxPurpose
from offworld_kernel.policy import DecisionSnapshot, SnapshotFact, FactState
from offworld_kernel.policy_runner import run_financier_policy
from offworld_kernel.financing_protocol import build_financing_request
from offworld_kernel.policies.manifest import test_only_manifest

def run_gate2(share=D('.10'),root=EARTH_V4_ROOT,carry_cap=None,end_year=2029,
              scenario='B',run_setting='pilot'):
    """Returns rows for 2026-2029, including original Gate 1 2026 B results."""
    share=D(share)
    run_name, options = _resolve_run_setting(run_setting)
    followon_trial = options.get('payload') if run_name == 'follow_on' else None
    cast_trial = (options.get('payments') if run_name in ('two_body_campaign', 'all_body_campaign', 'ceres_downstream', 'general_project_campaign')
                  else options.get('payload') if run_name == 'cast_payments' else None)
    campaign_trial = options.get('campaign')
    nasa_a2_evidence = options.get('payload') if run_name == 'nasa_a2' else None
    if scenario not in ('A','B') or (scenario!='B' and run_name != 'follow_on'):
        raise ValueError('Scenario A requires the opt-in trial')
    trial_rules={} if followon_trial is None else followon_trial['rules']
    trial_order=() if followon_trial is None else tuple(followon_trial['order'])
    if len(set(trial_order))!=len(trial_order) or set(trial_order)!=set(trial_rules):
        raise ValueError('trial order must list each assigned sponsor once')
    ordering={s:i for i,s in enumerate(trial_order)}
    expanded=bool(followon_trial and followon_trial.get('expanded'))
    if type(end_year) is not int or not 2029 <= end_year <= (2226 if cast_trial else 2035):
        raise ValueError('end_year must be 2029..2035 (opt-in cast trial: ..2226)')
    if campaign_trial is not None and (end_year != 2226 or carry_cap is not None):
        raise ValueError('body campaign requires opt-in full 2226 cast, with no carry cap')
    if carry_cap not in (None,0,1,2):
        raise ValueError('carry cap must be unlimited, 0, 1, or 2')
    started=time.monotonic()
    previous_elapsed=0
    tick=started
    resume=None
    if RESUME_FILE is not None:
        resume=chunks.load(RESUME_FILE)
        assert resume["identity"]==RUN_IDENTITY
        __import__("decimal").setcontext(resume["decimal_context"])
        rows,k=resume["rows"],resume["k"]
        campaign_trial.__dict__.clear()
        campaign_trial.__dict__.update(resume["campaign"].__dict__)
        if hasattr(campaign_trial,"book"):
            campaign_trial.book.campaign=campaign_trial
        cast_trial.__dict__.clear()
        cast_trial.__dict__.update(resume["trial"].__dict__)
        previous_elapsed=resume["elapsed"]
    else:
        if campaign_trial is not None and hasattr(campaign_trial, 'timing_begin'):
            campaign_trial.timing_begin(2026)
        rows,k=(growth3_gate1 if growth3.active("Q") else run_gate1)(share,root=root,scenario=scenario,
            run_setting=run_setting,
            earth_end_year=end_year if end_year > 2035 else 2035)
        for row in rows:
            row['year']=2026
    extras={} if followon_trial is None else followon_trial.get('participants',{})
    sink='route1:earth:carry_lapse'
    if carry_cap is not None and resume is None:
        k.add_account(sink,'ROUTE1_EARTH_LAPSE','EARTH:USA',
                      AccountKind.EARTH_BOUNDARY)
    def lapse(year,annual_rows):
        if carry_cap is None:
            return
        for row in annual_rows:
            sponsor=row['sponsor']
            account='route1:budget:'+sponsor
            balance=k.state.accounts[account].balance
            category=(extras[sponsor]['category'] if sponsor in extras else PROJECTS[sponsor][1])
            price=(cast_trial.choose_quote(sponsor,category)['price'] if cast_trial
                   else DEFAULT_PRICE[category])
            if sponsor in trial_rules and sponsor not in followon_funded:
                next_stage='a2' if sponsor in purchased else 'a1'
                price=D(trial_rules[sponsor][next_stage+'_price'])
            amount=max(D(0),balance-D(carry_cap)*price)
            if amount:
                tx=k.transfer(year,account,sink,amount,TxPurpose.OTHER_INVESTMENT)
                k.audit('ROUTE1_CARRY_CAP_LAPSE',year,sponsor=sponsor,
                        amount=amount,cap=carry_cap,price=price,
                        destination=sink,transaction=tx.id)
            row['cash_before_lapse']=str(balance)
            row['lapsed_amount']=str(amount)
            row['cash_after_lapse']=str(k.state.accounts[account].balance)
            if abs(k.state.accounts[account].balance+amount-balance)>D('1e-24'):
                raise AssertionError('lapse cash not conserved: '+sponsor)
        k.assert_invariants()
    if resume is not None:
        purchased=resume["purchased"]
        followon_funded=resume["followon_funded"]
        claims=resume["claims"]
        spent=resume["spent"]
        first_year=resume["year"]+1
        del resume
    else:
        first_year=2027
        purchased={r['sponsor'] for r in rows if r['disbursement']}
        followon_funded=set()
        claims={trial_rules[r['sponsor']]['body']:r['sponsor'] for r in rows
                if r['disbursement'] and r['sponsor'] in trial_rules}
        spent={s:sum((D(r['authored_price']) for r in rows
                      if r['sponsor']==s and r['disbursement']),D(0)) for s in trial_rules}
        if expanded and followon_trial.get('on_year'):
            followon_trial['on_year'](2026,tuple(rows),k)
        lapse(2026,rows)
        if campaign_trial is not None and hasattr(campaign_trial, 'timing_end'):
            campaign_trial.timing_end(2026)
        checkpoint_year(2026,k,rows,campaign_trial,cast_trial,purchased,followon_funded,claims,spent,started,tick,previous_elapsed)
    capacities,_=load_investment_capacity(root,end_year=end_year if end_year>2035 else 2035)
    all_sponsors={**PUBLIC,**PRIVATE,
                  **{s:(row['country'],) for s,row in extras.items()}}
    trial_ceilings={} if followon_trial is None else followon_trial.get('ceilings',{})
    financed_sponsors={**CEILINGS,**trial_ceilings,**(cast_trial.ceilings if cast_trial else {})}
    countries={}
    for sponsor,participation in all_sponsors.items():
        for country in participation:
            if (country,2026) in capacities:
                countries.setdefault(country,[]).append(
                    (sponsor,D(PREFERENCES.get(country,{}).get(sponsor,1))))
    if campaign_trial is not None:demand.restore_entries(campaign_trial,all_sponsors,countries)
    prospecting=growth3.prospecting(load_prospecting_scenario())
    manifest=test_only_manifest()
    if campaign_trial is not None and capital.on(getattr(campaign_trial,'spec',{}),'LN') and first_year==CLOCK['start_year']+1:
        capital.seed(campaign_trial,k,CLOCK['start_year'],sum(v for (iso,y),v in capacities.items() if y==CLOCK['start_year']),prospecting.investment_proxy_units_per_model_currency)
    required={country for country,entries in countries.items() if entries}
    for country in required:
        for year in range(2026,end_year+1):
            if (country,year) not in capacities:
                raise ValueError(f'missing Earth investment: {country} {year}')
    for year in range(first_year,end_year+1):
        import habitat as hb
        hb.ACTIVE_YEAR=year
        tick=time.monotonic()
        if campaign_trial is not None and hasattr(campaign_trial, 'timing_begin'):
            campaign_trial.timing_begin(year)
        if campaign_trial is not None:demand.enter(campaign_trial,k,year,capacities,all_sponsors,countries)
        precise=campaign_trial is not None and any(demand.on(getattr(campaign_trial,'spec',{}),key) for key in demand.SET['switches_default'])
        if campaign_trial is not None and capital.on(getattr(campaign_trial,'spec',{}),'LN'):
            capital.seed(campaign_trial,k,year,sum(v for (iso,y),v in capacities.items() if y==year),prospecting.investment_proxy_units_per_model_currency)
        before={s:k.state.accounts['route1:budget:'+s].balance for s in all_sponsors}
        allocated={s:D(0) for s in all_sponsors}
        for country,entries in sorted(countries.items()):
            _,_,_,mobilized=derive_mobilization(
                investment_proxy=capacities[country,year],
                commercial_opportunity=D(1),scenario=prospecting)
            amount=mobilized*share
            origin=f'route1:origin:{country}:{year}'
            total=sum((w for _,w in entries),D(0))
            pressure=campaign_trial is not None and demand.on(getattr(campaign_trial,'spec',{}),'CP')
            if pressure:
                # Apply multiplier to each sponsor's original share, not
                # renormalized shares. Boundary endowment equals the scaled sum.
                base_amount=amount
                with __import__('decimal').localcontext() as ctx:
                    ctx.prec=80
                    scaled=[(s,(amount*w/total*demand.multiplier(campaign_trial,s)).quantize(D('1e-18'))) for s,w in entries]
                    amount=sum((a for _,a in scaled),D(0))
            k.add_account(origin,'COUNTRY:'+country,'EARTH:'+country,
                          AccountKind.EARTH_BOUNDARY,amount)
            for i,(sponsor,weight) in enumerate(entries):
                allocation=(k.state.accounts[origin].balance if i==len(entries)-1
                            else amount*weight/total)
                if pressure:allocation=scaled[i][1]
                with localcontext() as ctx:
                    if precise:ctx.prec=80
                    tx=k.transfer(year,origin,'route1:budget:'+sponsor,
                               allocation,TxPurpose.OTHER_INVESTMENT)
                    allocated[sponsor]+=allocation
                if pressure:demand.ledger(campaign_trial)['country_funding'].append(dict(year=year,country=country,sponsor=sponsor,base=str(F(base_amount)*F(weight)/F(total)),multiplier=str(demand.multiplier(campaign_trial,sponsor)),allocation=str(allocation),transaction=tx.id))
            if k.state.accounts[origin].balance!=0:
                raise AssertionError(f'country allocation not conserved: {country} {year}')
        for sponsor in sorted(financed_sponsors,key=lambda s:(ordering.get(s,len(ordering)),s)):
            budget='route1:budget:'+sponsor
            opening=before[sponsor]
            available=k.state.accounts[budget].balance
            category=(extras[sponsor]['category'] if sponsor in extras
                      else PROJECTS[sponsor][1])
            quote=cast_trial.choose_quote(sponsor,category) if cast_trial else None
            price=quote['price'] if quote is not None else DEFAULT_PRICE[category]
            rule=trial_rules.get(sponsor)
            if rule and sponsor not in purchased:
                price=D(rule['a1_price'])
            evidence=(followon_trial.get('evidence',{}).get(sponsor) if rule else None)
            evidence_ready=(bool(evidence) and evidence.get('activity_id')==rule['a1']
                and evidence.get('standing')=='SUPPORTS_ADVANCE'
                and evidence.get('review_outcome')=='ADVANCE'
                and evidence.get('result_ref')
                and D(evidence.get('admitted_at','9999'))<D(evidence.get('review_at','0'))
                and D(evidence.get('review_at','9999'))<D(year+1)) if rule else False
            ceiling=D(financed_sponsors[sponsor])
            commitment=disbursement=None
            # Off by default. Evaluate the admitted A1 result after the 2029
            # country allocation, before this year's carry-cap lapse.
            followon=(sponsor=='NASA' and year==2029 and nasa_a2_evidence is not None)
            if rule and sponsor in purchased and sponsor not in followon_funded and evidence_ready:
                followon=True
                price=D(rule['a2_price'])
            # Expanded trial terminal gates prevent pointless repeat financing requests.
            stage='a2' if sponsor in purchased else 'a1'
            expired=(expanded and rule and sponsor not in followon_funded
                     and (sponsor not in purchased or followon)
                     and rule[stage+'_window_close'] is not None
                     and D(year)>D(rule[stage+'_window_close']))
            rival=(expanded and rule and rule['body'] in claims
                   and claims[rule['body']]!=sponsor)
            exhausted=(expanded and rule and sponsor in purchased and evidence
                       and evidence['standing']!='SUPPORTS_ADVANCE')
            if rival or expired or exhausted:
                decision='NOT_EVALUATED'
                reason=('CLAIMED_BY_OTHER' if rival else
                        'WINDOW_EXPIRED' if expired else 'RESULT_INSUFFICIENT')
                status='WAIT_'+reason
            elif sponsor in purchased and not followon:
                decision='NOT_EVALUATED'
                reason=('WAIT_RESULT' if rule and sponsor not in followon_funded else 'ALREADY_PURCHASED')
                status='COMPLETE' if reason=='ALREADY_PURCHASED' else 'WAIT_RESULT'
            else:
                if cast_trial:
                    cast_trial.audit_quote(k,year,sponsor,category,quote)
                oid='route1:authored:observation:'+sponsor
                if followon:
                    if rule:
                        oid=f'route1:6c:{rule["a1"]}:admitted:{sponsor}:{year}'
                        from offworld_kernel.mvp_state import Observation
                        k.observations[oid]=Observation(oid,int(D(evidence['admitted_at'])),
                            sponsor,rule['a1'],evidence['result_ref'],
                            'SUPPORTS_ADVANCE',False)
                        k.agents[sponsor].information.add(oid)
                    else:
                        oid='route1:6c:a1:admitted:NASA'
                        if nasa_a2_evidence['standing']!='SUPPORTS_ADVANCE' or not nasa_a2_evidence['reviewed']:
                            raise ValueError('A1 result/review not eligible for A2')
                        from offworld_kernel.mvp_state import Observation
                        k.observations[oid]=Observation(oid,2029,sponsor,
                            'MOON-A1-SURFACE',nasa_a2_evidence['result_ref'],
                            'SUPPORTS_ADVANCE',False)
                        k.agents[sponsor].information.add(oid)
                        price=D('.300')
                disclosed=(oid,) if oid in k.agents[sponsor].information else ()
                request=build_financing_request(
                    f'route1:request:{sponsor}:{year}',year-2025,sponsor,
                    'route1:project:'+sponsor,price,'DEVELOPMENT',
                    disclosed_observation_ids=disclosed)
                k.submit_financing_request(request)
                facts=tuple(SnapshotFact(key,FactState.KNOWN,value,EVIDENCE_TAG)
                            for key,value in EVIDENCE)
                snapshot=DecisionSnapshot(
                    'ROUTE1_FINANCIER','PRIVATE_FINANCIER',
                    'EARTH:'+all_sponsors[sponsor][0],
                    f'route1:financier:snapshot:{sponsor}:{year}',str(year-2025),
                    available,('FINANCE',),('RETURN',),disclosed,
                    (('resource_exists',D('.5')),),(('resource_exists',D('.5')),),
                    (),(),(),facts)
                decision_obj=run_financier_policy(
                    snapshot,request,manifest,
                    f'route1:financier:decision:{sponsor}:{year}',
                    allow_test_fixture=True).decision
                decision=decision_obj.outcome.value
                reason=decision_obj.reason_code.value
                k.audit('ROUTE1_AUTHORED_EVIDENCE',year,sponsor=sponsor,
                        scenario=scenario,label=EVIDENCE_TAG,inputs=EVIDENCE,
                        belief=D('.5'),prior=D('.5'),manifest='TEST_ONLY',
                        observation=oid,classification='AUTHORED TEST_ONLY NON-CANON',
                        a1_provenance=(evidence if rule and followon else
                                       nasa_a2_evidence if followon else None),
                        experiment='result-triggered, not result-priced' if followon else None)
                k.audit('ROUTE1_FINANCIER_DECISION',year,sponsor=sponsor,
                        scenario='B',decision=decision_obj.id,
                        outcome=decision,reason=reason,requested=price,
                        ceiling=ceiling,available=available)
                if ceiling<price:
                    status='WAIT_CEILING_BELOW_PRICE'
                elif available<price:
                    status='WAIT_CASH_BELOW_PRICE'
                elif rule and spent[sponsor]+price>D(rule['lifetime_limit']):
                    status='WAIT_CUMULATIVE_LIMIT'
                elif decision!='APPROVE':
                    status='WAIT_POLICY'
                elif rule and rule['body'] in claims and claims[rule['body']]!=sponsor:
                    status='WAIT_CLAIMED_BY_OTHER'
                else:
                    if rule:
                        claims[rule['body']]=sponsor
                        spent[sponsor]+=price
                        if followon:
                            followon_funded.add(sponsor)
                    commitment=f'route1:commit:{sponsor}:{year}'
                    k.add_commitment(commitment,'ROUTE1_FINANCIER',
                                     'route1:project:'+sponsor,price)
                    k.audit('ROUTE1_COMMITMENT',year,sponsor=sponsor,
                            commitment=commitment,decision=decision_obj.id,amount=price)
                    with localcontext() as ctx:
                        if precise:ctx.prec=80
                        disbursement=k.disburse(year,commitment,budget,price).id
                    k.audit('ROUTE1_DISBURSEMENT',year,sponsor=sponsor,
                            commitment=commitment,transaction=disbursement,amount=price)
                    purchased.add(sponsor)
                    status='FUNDED_PENDING_EXECUTOR'
                    if cast_trial:
                        status=cast_trial.settle(k,year,sponsor,category,quote,disbursement)
            closing=k.state.accounts[budget].balance
            expected=opening+allocated[sponsor]-(price if disbursement else D(0))
            if (F(closing)!=F(opening)+F(allocated[sponsor])-(F(price) if disbursement else 0)) if precise else abs(closing-expected)>D('1e-24'):
                raise AssertionError(f'sponsor cash not conserved: {sponsor} {year}')
            rows.append(dict(year=year,sponsor=sponsor,scenario=scenario,
                category=category,authored_ceiling=str(ceiling),
                authored_price=str(price),opening=str(opening),
                allocated=str(allocated[sponsor]),available=str(available),
                closing=str(closing),policy=decision,reason=reason,
                status=status,commitment=commitment,disbursement=disbursement,
                **({'executor':quote['executor'],
                    'delivery':cast_trial.delivery_for(sponsor,year)} if cast_trial else {})))
        for sponsor in all_sponsors:
            if sponsor not in financed_sponsors:
                if (F(k.state.accounts['route1:budget:'+sponsor].balance)!=F(before[sponsor])+F(allocated[sponsor])) if precise else abs(k.state.accounts['route1:budget:'+sponsor].balance-before[sponsor]-allocated[sponsor])>D('1e-24'):
                    raise AssertionError(f'other sponsor cash not conserved: {sponsor} {year}: {k.state.accounts["route1:budget:"+sponsor].balance} vs {before[sponsor]+allocated[sponsor]}')
        k.audit('ROUTE1_YEAR_SETTLEMENT',year,share=share,
                decisions=sum(r['year']==year and r['policy']!='NOT_EVALUATED' for r in rows),
                concentration_rejections=sum(r['year']==year and r['reason']=='CONCENTRATION' for r in rows),
                commitments=sum(r['year']==year and bool(r['commitment']) for r in rows),
                disbursements=sum(r['year']==year and bool(r['disbursement']) for r in rows))
        current=tuple(r for r in rows if r['year']==year)
        if expanded and followon_trial.get('on_year'):
            followon_trial['on_year'](year,current,k)
        if campaign_trial is not None:
            campaign_trial.on_year(year,k,current)
        lapse(year,current)
        k.assert_invariants()
        if campaign_trial is not None and hasattr(campaign_trial, 'timing_end'):
            campaign_trial.timing_end(year)
        checkpoint_year(year,k,rows,campaign_trial,cast_trial,purchased,followon_funded,claims,spent,started,tick,previous_elapsed)
    return rows,k
