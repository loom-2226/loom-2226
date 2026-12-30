"""Exact lookup optimizations, copied from the named existing methods.
No policy, economic input, amount, record order or invariant changes.
Indexes are transient; on resume they rebuild from the ordered persisted records.
"""
from collections import defaultdict
from weakref import WeakKeyDictionary
from offworld_kernel.methodology import *
from lifecycle import *
import lifecycle as lc
import run_multi_project as m
import expansion as ex
RETENTION_YEARS = None
LOCAL_ECONOMY = None

_record_indexes=WeakKeyDictionary()
_schedules=WeakKeyDictionary()
_project_groups=WeakKeyDictionary()

def _records(k, collection, group_field=None):
    rows=getattr(k,collection)
    tables=_record_indexes.setdefault(k,{})
    entry=tables.get(collection)
    if entry is None or entry[0] is not rows or entry[1]>len(rows):
        entry=(rows,0,set(),defaultdict(list))
    old,n,ids,groups=entry
    for row in rows[n:]:
        ids.add(row.decision_id)
        if group_field is not None:groups[getattr(row,group_field)].append(row)
    tables[collection]=(rows,len(rows),ids,groups)
    return ids,groups

def _operation_years(p,cap):
    cache=_schedules.setdefault(p,{})
    if cap not in cache:cache[cap]=frozenset(p.offset_year("operation_year_"+str(i)) for i in range(1,cap+1))
    return cache[cap]

def _matching_projects(book,key):
    states=book.campaign.project_states
    n,groups=_project_groups.get(book,(-1,None))
    if n!=len(states):
        groups=defaultdict(list)
        for other in states.values():groups[book.key(other)].append(other)
        _project_groups[book]=(len(states),groups)
    return groups[key]

def resolve_operating_extraction(self,year,actor_id,request,decision,cost_record):
    year=int(year)
    request.validate_protocol(); decision.validate_protocol(request)
    if decision.outcome!=OperatingCycleDecisionOutcome.OPERATE:
        raise InvariantError('extraction resolution requires OPERATE decision')
    if cost_record.decision_id!=decision.id or cost_record.actor_id!=actor_id:
        raise InvariantError('operating cost/extraction decision lineage mismatch')
    if decision.id in _records(self,"extraction_resolution_records",None)[0]:
        raise InvariantError('operating extraction already resolved')
    project=self.state.projects[request.project_id]
    if project.status!='OPERATING':
        raise InvariantError('extraction requires OPERATING project')
    asset=self.state.assets.get(request.asset_id)
    if asset is None or asset.kind!=AssetKind.PRODUCTIVE or asset.project_id!=project.id:
        raise InvariantError('extraction productive asset invalid')
    if request.resource_id not in self.resources:
        raise InvariantError('extraction resource missing')
    resource=self.resources[request.resource_id]
    if resource.node_id!=project.node_id:
        raise InvariantError('extraction resource/project location mismatch')
    planned=D(decision.planned_quantity)
    if planned>D(asset.capacity):
        raise InvariantError('extraction plan exceeds productive capacity')
    if resource.remaining is None:
        raise InvariantError('BLOCKED_UNKNOWN_RECOVERY')
    before_resource=D(resource.remaining)
    colony=self.colonies.setdefault(resource.node_id,ColonyState(resource.node_id))
    before_inventory=D(colony.resource_inventory)
    actual=min(planned,before_resource)
    if actual<0:
        raise InvariantError('negative realized extraction')
    resource.remaining-=actual
    colony.resource_inventory+=actual
    result='FULL_OUTPUT' if actual==planned else ('ZERO_OUTPUT' if actual==0 else 'PARTIAL_OUTPUT')
    evt=self.event(
        year,actor_id,ActionKind.EXTRACT,result,
        (request.resource_id,str(actual),str(planned),request.project_id,request.asset_id),
        (decision.id,cost_record.event_id))
    rec=ExtractionResolutionRecord(
        year,actor_id,decision.id,request.project_id,request.asset_id,request.resource_id,
        planned,actual,before_resource,D(resource.remaining),before_inventory,
        D(colony.resource_inventory),evt.id)
    self.extraction_resolution_records.append(rec)
    return rec

def financing_return_remaining(self,claim_id):
    if claim_id not in self.financing_return_claims:
        raise InvariantError('financing return claim missing')
    claim=self.financing_return_claims[claim_id]
    settled=sum((D(r.financier_return) for r in _records(self,'surplus_distribution_records','financing_return_claim_id')[1].get(claim_id,())),D('0'))
    remaining=D(claim.maximum_return_amount)-settled
    if remaining<0:
        raise InvariantError('financing return claim over-settled')
    return remaining

def execute_surplus_distribution(self,year,actor_id,request,decision,
                                 local_reinvestment_account_id):
    year=int(year)
    request.validate_protocol(); decision.validate_protocol(request)
    if decision.outcome!=SurplusDistributionDecisionOutcome.DISTRIBUTE:
        raise InvariantError('surplus execution requires DISTRIBUTE decision')
    if decision.id in _records(self,"surplus_distribution_records",'financing_return_claim_id')[0]:
        raise InvariantError('surplus distribution decision already executed')
    if actor_id!=decision.actor_id or actor_id not in self.agents:
        raise InvariantError('surplus actor/decision mismatch')
    actor=self.agents[actor_id]
    if actor.kind.value!='PRIVATE_SPONSOR' or 'DISTRIBUTE_SURPLUS' not in actor.capabilities:
        raise InvariantError('surplus actor lacks sponsor distribution authority')
    if request.project_id not in self.state.projects:
        raise InvariantError('surplus project missing')
    project=self.state.projects[request.project_id]
    if project.status!='OPERATING':
        raise InvariantError('surplus distribution requires OPERATING project')
    if request.financing_return_claim_id not in self.financing_return_claims:
        raise InvariantError('surplus financing-return claim missing')
    claim=self.financing_return_claims[request.financing_return_claim_id]
    if claim.project_id!=project.id:
        raise InvariantError('financing-return claim/project mismatch')
    destination=self.state.accounts.get(claim.destination_account_id)
    if destination is None or destination.owner_id!=claim.financier_id:
        raise InvariantError('financing-return destination mismatch')
    for cid in claim.source_commitment_ids:
        c=self.state.commitments.get(cid)
        if c is None:
            raise InvariantError('financing-return source commitment missing')
        if c.project_id!=project.id or c.financier_id!=claim.financier_id:
            raise InvariantError('financing-return source commitment mismatch')
        if D(c.disbursed)<=0:
            raise InvariantError('financing-return source commitment has no disbursed capital')
    remaining_claim=self.financing_return_remaining(claim.id)
    if D(decision.financier_return)>remaining_claim:
        raise InvariantError('financing return exceeds remaining claim')
    if local_reinvestment_account_id not in self.state.accounts:
        raise InvariantError('local reinvestment account missing')
    local_account=self.state.accounts[local_reinvestment_account_id]
    if local_account.node_id!=project.node_id:
        raise InvariantError('local reinvestment account location mismatch')

    opening=D(self.state.accounts[project.cash_account_id].balance)
    reserve=D(decision.reserve)
    financier_return=D(decision.financier_return)
    local_reinvestment=D(decision.local_reinvestment)
    owner_distribution=D(decision.owner_distribution)
    allocated=reserve+financier_return+local_reinvestment+owner_distribution
    if opening!=allocated:
        raise InvariantError('surplus decision no longer matches current project cash')
    if not project.owners or sum((D(v) for v in project.owners.values()),D('0'))!=D('1'):
        raise InvariantError('surplus project ownership invalid')

    txids=[]
    if financier_return>0:
        tx=self.transfer(
            year,project.cash_account_id,claim.destination_account_id,
            financier_return,TxPurpose.FINANCIER_RETURN,
            parent_ids=(decision.id,request.id,claim.id))
        txids.append(tx.id)

    if local_reinvestment>0:
        tx=self.transfer(
            year,project.cash_account_id,local_reinvestment_account_id,
            local_reinvestment,TxPurpose.LOCAL_REINVESTMENT,
            parent_ids=(decision.id,request.id,project.id))
        txids.append(tx.id)

    owner_allocations=[]
    owners=tuple(sorted(project.owners.items()))
    remaining_owner=owner_distribution
    for i,(owner_id,share) in enumerate(owners):
        share=D(share)
        amount=remaining_owner if i==len(owners)-1 else owner_distribution*share
        remaining_owner-=amount
        if amount<0:
            raise InvariantError('negative owner distribution')
        if amount==0:
            continue
        account_id=self._distribution_owner_account(owner_id)
        tx=self.transfer(
            year,project.cash_account_id,account_id,amount,
            TxPurpose.OWNER_DISTRIBUTION,
            parent_ids=(decision.id,request.id,project.id,owner_id))
        txids.append(tx.id)
        owner_allocations.append(
            OwnerDistributionAllocation(owner_id,account_id,share,amount,tx.id))

    closing=D(self.state.accounts[project.cash_account_id].balance)
    if closing!=reserve:
        raise InvariantError('surplus reserve/cash reconciliation failed')
    evt=self.event(
        year,actor_id,ActionKind.DISTRIBUTE,'SURPLUS_ALLOCATED',
        (project.id,str(opening),str(reserve),str(financier_return),
         str(local_reinvestment),str(owner_distribution),claim.id),
        (decision.id,))
    rec=SurplusDistributionRecord(
        year,project.id,actor_id,decision.id,claim.id,opening,reserve,
        financier_return,local_reinvestment,local_reinvestment_account_id,
        owner_distribution,tuple(owner_allocations),closing,tuple(txids),evt.id)
    try:
        rec.validate()
    except ValueError as e:
        raise InvariantError(str(e)) from e
    self.surplus_distribution_records.append(rec)
    return rec

def market_remaining_demand(self,market_state_id):
    if market_state_id not in self.market_envelopes:
        raise InvariantError('market envelope missing')
    envelope=self.market_envelopes[market_state_id]
    cleared=sum((D(r.cleared_quantity) for r in _records(self,'market_clearing_records','market_state_id')[1].get(market_state_id,())),D('0'))
    remaining=D(envelope.demand_quantity)-cleared
    if remaining<0:
        raise InvariantError('market demand over-cleared')
    return remaining

def clear_market_sale(self,year,actor_id,request,decision):
    year=int(year)
    request.validate_protocol(); decision.validate_protocol(request)
    if decision.outcome!=SaleDecisionOutcome.OFFER:
        raise InvariantError('market clearing requires OFFER decision')
    if decision.id in _records(self,"market_clearing_records",'market_state_id')[0]:
        raise InvariantError('sale decision already cleared')
    if actor_id!=decision.actor_id or actor_id not in self.agents:
        raise InvariantError('market actor/decision mismatch')
    actor=self.agents[actor_id]
    if actor.kind.value!='PRIVATE_SPONSOR' or 'SELL' not in actor.capabilities:
        raise InvariantError('market actor lacks sponsor SELL authority')
    if request.observation_id not in self.observations or request.observation_id not in actor.information:
        raise InvariantError('sale information prerequisite unavailable')
    if request.market_state_id not in self.market_envelopes:
        raise InvariantError('sale market envelope missing')
    envelope=self.market_envelopes[request.market_state_id]
    envelope.validate()
    if envelope.year!=year or request.year!=year:
        raise InvariantError('sale year/market envelope mismatch')
    if envelope.resource_id!=request.resource_id:
        raise InvariantError('sale resource/market envelope mismatch')
    if request.project_id not in self.state.projects:
        raise InvariantError('sale project missing')
    project=self.state.projects[request.project_id]
    if project.status!='OPERATING':
        raise InvariantError('sale requires OPERATING project')
    if request.resource_id not in self.resources:
        raise InvariantError('sale resource missing')
    resource=self.resources[request.resource_id]
    if resource.node_id!=project.node_id:
        raise InvariantError('sale resource/project location mismatch')
    buyer=self.state.accounts.get(envelope.buyer_account_id)
    if buyer is None or buyer.kind!=AccountKind.EARTH_BOUNDARY:
        raise InvariantError('sale buyer must be EARTH_BOUNDARY')
    if D(envelope.unit_price)<=0:
        raise InvariantError('market clearing requires positive price')

    colony=self.colonies.setdefault(resource.node_id,ColonyState(resource.node_id))
    local_before=D(colony.resource_inventory)
    demand_before=self.market_remaining_demand(envelope.id)
    offered=D(decision.offered_quantity)
    if offered<=0:
        raise InvariantError('sale offer must be positive')
    cleared=min(offered,local_before,demand_before)
    if cleared<=0:
        raise InvariantError('no market-clearing quantity available')

    market_key=(buyer.node_id,request.resource_id)
    market_before=D(self.market_resource_inventory.get(market_key,D('0')))
    value=cleared*D(envelope.unit_price)
    tx=self.boundary_purchase(
        year,envelope.buyer_account_id,project.cash_account_id,value,
        request.resource_id,cleared,
        parent_ids=(decision.id,request.id,envelope.id))
    colony.resource_inventory-=cleared
    local_after=D(colony.resource_inventory)
    market_after=D(self.market_resource_inventory.get(market_key,D('0')))
    demand_after=demand_before-cleared
    evt=self.event(
        year,actor_id,ActionKind.SELL,'CLEARED',
        (request.resource_id,str(cleared),str(envelope.unit_price),str(value),
         tx.id,envelope.id,request.project_id),
        (decision.id,))
    rec=MarketClearingRecord(
        year,envelope.id,actor_id,decision.id,request.project_id,request.resource_id,
        offered,demand_before,cleared,demand_after,D(envelope.unit_price),value,
        local_before,local_after,market_before,market_after,tx.id,evt.id)
    self.market_clearing_records.append(rec)
    return rec

def _distribute(self, kernel, year):
    p = self.p
    sale = p.sales[year]
    paid = D(sale.transaction_value) - getattr(p,"freight_paid_current",D(0))
    if LOCAL_ECONOMY is not None:
        paid -= LOCAL_ECONOMY.site_payroll(kernel,year,p,paid)
    paid -= getattr(p,"maintenance",D(0))
    if LOCAL_ECONOMY is not None:
        import capital
        if capital.on(LOCAL_ECONOMY.spec,'LN'):paid-=capital.service(LOCAL_ECONOMY.capital_campaign,kernel,year,p.project,p.cash,paid)
    opening = kernel.state.accounts[p.cash].balance
    claim_remaining = kernel.financing_return_remaining(p.return_claim)
    financier_target = paid * p.value('financier_return_share')
    financier_paid = min(financier_target, claim_remaining)
    owner_paid = paid * p.value('owner_return_share') + financier_target - financier_paid
    local_paid = paid * p.value('local_reinvest_share')
    reserve = opening - financier_paid - owner_paid - local_paid
    assert reserve == opening - paid + paid * p.value('reserve_share')
    # Preserve the inherited zero-retention distribution exactly.
    if RETENTION_YEARS:
        target = D(RETENTION_YEARS) * (p.family_value('quantity_per_operation') * p.family_value('unit_opex') + getattr(p,'maintenance',D(0)))
        if reserve < target:
            shortage = target - reserve
            # Withhold only actual distributable receipts, in the authored order.
            withheld = min(shortage, owner_paid)
            owner_paid -= withheld
            shortage -= withheld
            withheld = min(shortage, financier_paid)
            financier_paid -= withheld
            shortage -= withheld
            withheld = min(shortage, local_paid)
            local_paid -= withheld
            reserve = opening - financier_paid - owner_paid - local_paid
    if LOCAL_ECONOMY is not None:
        import settlement_trade as trade
        if trade.on(LOCAL_ECONOMY.spec,'SI'):
            paid_external=trade.distribute_return(LOCAL_ECONOMY,kernel,LOCAL_ECONOMY.capital_campaign,year,p,owner_paid,(p.project,sale.transaction_id))
            owner_paid-=paid_external
            opening-=paid_external
    request = build_surplus_distribution_request(p.ids['distribution_request_prefix'] + str(year),
                                                   year, p.project, p.return_claim)
    decision = SurplusDistributionDecision(p.ids['distribution_decision_prefix'] + str(year),
        request.id, self.sponsor, SurplusDistributionDecisionOutcome.DISTRIBUTE, reserve,
        financier_paid, local_paid, owner_paid, p.ids['distribution_decision_reason'],
        SurplusDistributionReasonCode.DISTRIBUTION_AUTHORIZED, (),
        p.ids['distribution_decision_evidence_prefix'] + str(year), p.policy).validate_protocol(request)
    before=len(kernel.state.transactions)
    record = kernel.execute_surplus_distribution(year, self.sponsor, request, decision,
                                                  p.reinvestment)
    assert kernel.state.accounts[p.cash].balance == record.reserve
    txmap = {tx.id: tx for tx in kernel.state.transactions[before:]}
    for txid in record.transaction_ids:
        origin = txmap[txid]
        if origin.purpose == TxPurpose.OWNER_DISTRIBUTION:
            assert origin.destination_account == p.owner_destination['account']
            kind, owner_type = 'owner', p.owner_destination['owner_type']
        elif origin.purpose == TxPurpose.FINANCIER_RETURN:
            destination = resolve_destination(kernel, p.definition['return_revenue_source'],
                'financier', self.financier, self.sponsor,
                financing_claim=kernel.financing_return_claims[p.return_claim])
            assert origin.destination_account == destination['account']
            kind, owner_type = 'financier', 'financier'
        else:
            continue
        p.return_receipts.append(dict(year=year, kind=kind, owner_type=owner_type,
            source=p.definition['return_revenue_source'], owner=origin.destination_account,
            sale_tx=sale.transaction_id, return_tx=origin.id, amount=str(origin.amount)))
    p.physical.append(dict(year=year, stage='DISTRIBUTED', sale_tx=sale.transaction_id,
        financier_return=str(record.financier_return), reinvestment=str(record.local_reinvestment),
        owner_return=str(record.owner_distribution), project_reserve=str(record.reserve),
        txs=record.transaction_ids))

def on_year(self,year,k,rows):
    self.initial_total=m._total_money(k)
    AllBodyCampaign.on_year(self,year,k,rows)
    if getattr(self,"spec",{}).get("growth3",{}).get("P"):
        LOCAL_ECONOMY.prepay_existing(k,self,year)
    if LOCAL_ECONOMY is not None:
        import habitat as hb
        hb.program_pay(LOCAL_ECONOMY,k,self,year)
    if self.initial_total is None: self.initial_total=m._total_money(k)
    fresh=self._positive_a1_candidates(year)
    for c in fresh: self.pending_candidates[c.get('candidate_key',(c['body'],c['sponsor']))]=c
    candidates=list(self.pending_candidates.values())
    tie_groups=defaultdict(list)
    for c in candidates: tie_groups[D(c['commitment'])].append(c)
    for cost,group in tie_groups.items():
        by_sponsor=defaultdict(list)
        for c in group: by_sponsor[c['sponsor']].append(c)
        for sponsor,same_cost in by_sponsor.items():
            if len(same_cost)>1:self.ties.append(dict(year=year,sponsor=sponsor,commitment=str(cost),projects=[{'body':x['body'],'eligibility_year':x['eligibility_year'],'roster_index':x['roster_index']} for x in same_cost]))
    candidates=self._policy_filter(k,candidates,year)
    dominant=(dict(body=candidates[0]['body'],sponsor=candidates[0]['sponsor'],
        commitment=candidates[0]['commitment'],eligibility_year=candidates[0]['eligibility_year'],
        roster_index=candidates[0]['roster_index']) if candidates else None)
    started_before=len(self.started)
    for c in candidates:
        # Deferred candidates are reconsidered by policy at later annual callbacks.
        if self._start_proposal(k,c,year): self.pending_candidates.pop(c.get('candidate_key',(c['body'],c['sponsor'])),None)
    starts_now=[x for x in self.started if x['year']==year]
    for key,p in list(self.project_states.items()):
        flow=self.lifecycles[key]
        if p.start_year==year: continue
        if year==p.offset_year('construction_year_2'):
            flow._construction(k,year)
        if hasattr(self,'cycle'):
            self.cycle(k,p,flow,year,year==p.offset_year('construction_year_2'))
        elif year in _operation_years(p,self.sale_cap):
            remaining=D(k.resources[p.resource].remaining)
            if remaining>0:
                amount=p.family_value('quantity_per_operation')*p.family_value('unit_opex')
                cash=k.state.accounts[p.cash].balance
                one_time_reinvestment=year==p.offset_year('operation_year_2')
                funded=(cash>=amount if not one_time_reinvestment else
                    k.state.accounts[p.reinvestment].balance>=amount)
                if funded:
                    flow._operate(k,year,getattr(p,'observation_id',None),False)
                    flow._sell(k,year,getattr(p,'observation_id',None)); flow._distribute(k,year)
                else:
                    self.cash_blocks.append(dict(body=p.body,project_id=p.project,year=year,
                        cash=str(cash),required=str(amount),
                        reinvestment=str(k.state.accounts[p.reinvestment].balance),
                        profitable=p.family_value('unit_sale_price')>p.family_value('unit_opex')))
            if year==p.offset_year('operation_year_'+str(self.sale_cap)):
                self.project_completed.append(dict(year=year,project_id=p.project,body=p.body,sponsor=p.sponsor))
    start_bodies={x['body'] for x in starts_now}; start_sponsors={x['sponsor'] for x in starts_now}
    self.year_rows.append(dict(year=year,projects_started=len(starts_now),projects_completed=sum(x['year']==year for x in self.project_completed),
        sales=sum(len(p.sales) and any(y==year for y in p.sales) for p in self.project_states.values()),
        returns=sum(sum(r['year']==year for r in p.return_receipts) for p in self.project_states.values()),
        sponsors_exhausted=tuple(sorted(s for s in self.requesters if k.state.accounts['route1:budget:'+s].balance==0)),
        body_count_started=len(start_bodies),sponsor_count_started=len(start_sponsors),
        placeholder_outputs=sum(len(p.realized_outputs) for p in self.project_states.values()),
        kernel_total_money=str(m._total_money(k)),lowest_commitment_candidate=dominant,
        dominant_started=(self.started[started_before:] or None)))
    k.assert_invariants()
    total=m._total_money(k)
    if total!=self.initial_total: raise AssertionError(f'global money conservation failed in {year}: {total} != {self.initial_total}')

def sync(self,p,k):
    key=self.key(p);f=self.table[key[1]]
    added=ex.material(f,self.discovered[key])
    remaining=ex.material(f,self.balance[key])
    for other in _matching_projects(self,key):
        res=k.resources.get(other.resource)
        if res is None or res.remaining is None:continue
        # These are project-local mirrors of a SINGLE authored pool, not independent deposits.
        res.in_situ=D(f["in_situ"])+added
        res.accessible=D(f["accessible"])+added
        res.recoverable=D(f["recoverable"])+added
        res.remaining=remaining

def enable():
    for name in ("resolve_operating_extraction","financing_return_remaining","execute_surplus_distribution","market_remaining_demand","clear_market_sale"):
        setattr(MethodologyHardenedBuild4Kernel,name,globals()[name])
    lc.EconomicLifecycle._distribute=_distribute
    m.PortfolioCampaign.on_year=on_year
    ex.DepositBook.sync=sync
