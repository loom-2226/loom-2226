"""Public experimental capital and demographic levers; all authored values in capital_settings.json."""
from pathlib import Path
from decimal import Decimal as D,localcontext,ROUND_DOWN
from fractions import Fraction as F
from collections import defaultdict
import json,copy
H=Path(__file__).resolve().parent
SET=json.loads((H/'capital_settings.json').read_text())
SPEC={}; BASE_QUOTES={}; HOUSING_FACTOR=D(1); QUANT=D('1e-18')
def on(spec,key):return spec.get('capital_bundle',{}).get(key,False)
def val(spec,key):return D(str(spec.get('capital_bundle',{}).get(key,SET[key])))
def active(spec):return any(on(spec,k) for k in SET['switches_default'])
def ledger(c):
    if not hasattr(c,'capital_records'):
        c.capital_records={'loans':{},'decisions':[],'payments':[],'funding':[],'loan_years':[],'learning':[],'wages':[],'mass':'0','housing':'0','wage_state':{},'quote_history':{},'lender_failures':[]}
    return c.capital_records
def powd(x,y):
    with localcontext() as ctx:
        ctx.prec=80
        return (D(x)**D(y)).quantize(QUANT)
def job_factor(spec,p):
    return powd(max(D(p),D(SET['population_reference']))/D(SET['population_reference']),val(spec,'beta')-1) if on(spec,'AG') else D(1)
def housing_factor(spec,p):
    f=powd(max(D(p),D(SET['population_reference']))/D(SET['population_reference']),-val(spec,'sigma')) if on(spec,'AG') else D(1)
    return f*HOUSING_FACTOR if on(spec,'LR') else f
def wage(e,b):
    return D(e.wage_by_body.get(b,e.program_wage)) if on(e.spec,'WP') else D(e.program_wage)
def paid_jobs(e,amount,w):
    v=amount/w
    return v.quantize(QUANT,rounding=ROUND_DOWN) if on(e.spec,'WP') else v
def pull(e,b):
    return 1+val(e.spec,'kappa')*(wage(e,b)/D(e.program_wage)-1) if on(e.spec,'WP') else D(1)
def begin(e,c,year):
    global HOUSING_FACTOR
    L=ledger(c)
    if on(e.spec,'WP'):e.wage_by_body=L['wage_state']
    if not on(e.spec,'LR'):return
    import physical_place as pp
    with localcontext() as ctx:
        ctx.prec=80
        def factor(cum,ref):return powd(1-val(e.spec,'ell'),(1+(D(F(cum).numerator)/D(F(cum).denominator))/D(SET[ref])).ln()/D(2).ln())
        mf=factor(L['mass'],'learning_mass_reference');HOUSING_FACTOR=factor(L['housing'],'learning_housing_reference')
        initial=BASE_QUOTES[str(year)]
        rows={b:dict(r,year=year,source_year=year,price_usd=str(D(r['price_usd'])*mf),source='growth3_propulsion_scaled') for b,r in initial.items()}
        pp.QUOTES[str(year)]=rows;L['quote_history'][str(year)]=rows
        L['learning'].append(dict(year=year,opening_shipped_mass=L['mass'],opening_housing=L['housing'],mission_factor=str(mf),housing_factor=str(HOUSING_FACTOR)))
def wage_end(e,c,b,year,V,J):
    if not on(e.spec,'WP'):return
    L=ledger(c);w=wage(e,b)
    with localcontext() as ctx:
        ctx.prec=80
        vr=V/J if J else D(0);n=(w*(1+val(e.spec,'omega')*vr)).quantize(QUANT)
    L['wages'].append(dict(year=year,body=b,wage=str(w),vacancy_rate=str(vr),next_wage=str(n),pull=str(pull(e,b))))
    L['wage_state'][b]=str(n)
def end(e,c,k,year):
    L=ledger(c)
    if on(e.spec,'LR'):
        # Sold quantity is the inherited goods-unit mass proxy; compute has no shipping.
        mass=sum((F(r['sold']) for r in c.market.offers if r['year']==year),F())
        import settlement_trade as trade
        if trade.on(e.spec,'TR'):mass+=sum((F(r['quantity']) for r in trade.state(c)['sales'] if r['year']==year),F())
        capacity=sum((F(v) for v in e.housing.values()),F())
        L['mass']=str(F(L['mass'])+mass);L['housing']=str(capacity)
        L['learning'][-1].update(closing_shipped_mass=L['mass'],closing_housing=L['housing'])
    if not on(e.spec,'LN'):return
    for pid,r in L['loans'].items():
        if r['status']!='OPEN' or year<r['due_year']:continue
        if r.get('last_payment_year')!=year:service(c,k,year,pid,None,D(0))
    for lender in lenders(c.spec):
        aid=account(lender)
        if aid not in k.state.accounts:continue
        debt=sum((F(r['principal'])+F(r['arrears']) for r in L['loans'].values() if r['lender']==lender['id'] and r['status']=='OPEN'),F())
        L['loan_years'].append(dict(year=year,lender=lender['id'],cash=str(k.state.accounts[aid].balance),outstanding=str(debt)))
        if on(c.spec,'LA') and not debt and not k.state.accounts[aid].balance and lender['id'] not in {r['lender'] for r in L['lender_failures']}:
            L['lender_failures'].append(dict(year=year,lender=lender['id'],reason='ZERO_CAPITAL'))
def lenders(spec):
    if on(spec,'LA'):return SET['lenders']
    return [{'id':'pool','share':'1','i':str(val(spec,'i')),'N':int(val(spec,'N')),'r':'0'}]
def account(l):return 'capital:lender:'+l['id']
def seed(c,k,year,capacity,unit):
    from offworld_kernel.model import AccountKind,TxPurpose
    if not on(c.spec,'LN'):return
    L=ledger(c)
    with localcontext() as ctx:
        ctx.prec=80
        amount=(D(capacity)*val(c.spec,'lam')/D(unit)).quantize(QUANT)
        node=k.state.accounts['earth_market'].node_id
        src='capital:earth:'+str(year);k.add_account(src,src,node,AccountKind.EARTH_BOUNDARY,amount)
        for j,l in enumerate(lenders(c.spec)):
            aid=account(l)
            if aid not in k.state.accounts:k.add_account(aid,l['id'],node,AccountKind.FUNDS)
            a=(amount*D(l['share'])).quantize(QUANT,rounding=ROUND_DOWN)
            if l['id'] in {r['lender'] for r in L['lender_failures']}:continue
            tx=k.transfer(year,src,aid,a,TxPurpose.OTHER_INVESTMENT) if a else None
            L['funding'].append(dict(year=year,lender=l['id'],amount=str(a),transaction=tx.id if tx else None))
def quote(c,k,year,pid,b,shortfall,margin,study,receipt,record=True):
    if not on(c.spec,'LN') or shortfall<=0:return None
    L=ledger(c);out=[]
    import physical_place as pp
    with localcontext() as ctx:
        ctx.prec=80
        for l in lenders(c.spec):
            aid=account(l)
            if aid not in k.state.accounts or l['id'] in {r['lender'] for r in L['lender_failures']}:continue
            hist=[r for r in L['loans'].values() if r['lender']==l['id'] and r['body']==b and r['status'] in ('WRITTEN_OFF','REPAID')]
            d=D(sum(r['status']=='WRITTEN_OFF' for r in hist))/len(hist) if hist else D(0)
            burden=pp.burden(b,year) if on(c.spec,'LA') else D(0)
            rate=(D(l['i'])+D(l['r'])*(burden+d)).quantize(QUANT)
            N=int(l['N']);interest=shortfall*rate*N
            # Straight-line conservative underwriting: full original principal charged interest for N years.
            loss=shortfall*d
            cash=k.state.accounts[aid].balance
            reason='APPROVED' if cash>=shortfall and margin*N>=shortfall+interest and loss<=interest*D(SET['loss_margin']) else 'POOL_CASH' if cash<shortfall else 'EXPECTED_LOSS' if loss>interest*D(SET['loss_margin']) else 'REVENUE_COVERAGE'
            row=dict(year=year,project=pid,body=b,lender=l['id'],shortfall=str(shortfall),expected_net_annual_revenue=str(margin),rate=str(rate),horizon=N,default_rate=str(d),expected_loss=str(loss),pool_cash=str(cash),result=reason,study_reference=study,study_receipt=receipt)
            if record:
                row['decision_reference']='loan-decision:'+str(year)+':'+str(len(L['decisions']));L['decisions'].append(row)
            if reason=='APPROVED':out.append((rate,l['id'],row))
    return min(out)[2] if out else None
def issue(c,k,year,row,destination,due_year):
    from offworld_kernel.model import TxPurpose
    from offworld_kernel.mvp_state import ActionKind
    L=ledger(c);pid=row['project'];assert pid not in L['loans']
    ev=k.event(year,row['lender'],ActionKind.AUTHORIZE_ACTIVITY,'PROJECT_LOAN',(pid,row['body'],row['shortfall'],row['rate']),(row['study_reference'],row['study_receipt']))
    a=D(row['shortfall'])
    with localcontext() as ctx:
        ctx.prec=80
        tx=k.transfer(year,'capital:lender:'+row['lender'],destination,a,TxPurpose.OTHER_INVESTMENT,parent_ids=(ev.id,))
    r=dict(row,year=year,principal=str(a),original=str(a),arrears='0',status='OPEN',missed=0,due_year=due_year,decision_reference=ev.id,transaction=tx.id)
    L['loans'][pid]=r
def service(c,k,year,pid,source,available):
    from offworld_kernel.model import TxPurpose
    if not on(c.spec,'LN'):return D(0)
    L=ledger(c);r=L['loans'].get(pid)
    if not r or r['status']!='OPEN' or year<r['due_year']:return D(0)
    assert r.get('last_payment_year')!=year
    with localcontext() as ctx:
        ctx.prec=80
        principal=D(r['principal']);old_arrears=D(r['arrears'])
        interest=(principal*D(r['rate'])).quantize(QUANT)+old_arrears
        due=min(principal,(D(r['original'])/r['horizon']).quantize(QUANT))
        cash=min(max(D(0),available),k.state.accounts[source].balance) if source else D(0)
        ip=min(cash,interest);pp=min(cash-ip,due);pay=ip+pp
        tx=k.transfer(year,source,'capital:lender:'+r['lender'],pay,TxPurpose.FINANCIER_RETURN,parent_ids=(r['decision_reference'],)) if pay else None
        r['principal']=str(principal-pp);r['arrears']=str(interest-ip);r['last_payment_year']=year
        r['missed']=r['missed']+1 if ip<interest or pp<due else 0
        writeoff=D(0)
        if D(r['principal'])==D(r['arrears'])==0:r['status']='REPAID'
        elif r['missed']>=int(val(c.spec,'D')):
            writeoff=D(r['principal'])+D(r['arrears']);r['status']='WRITTEN_OFF';r['principal']=r['arrears']='0'
        L['payments'].append(dict(year=year,project=pid,body=r['body'],lender=r['lender'],interest_due=str(interest),interest_paid=str(ip),principal_due=str(due),principal_paid=str(pp),writeoff=str(writeoff),principal_remaining=r['principal'],arrears=r['arrears'],status=r['status'],transaction=tx.id if tx else None,decision_reference=r['decision_reference']))
        return pay
def mine_quote(c,k,year,candidate,available):
    p=candidate['state'];short=D(candidate['commitment'])-available
    if short<=0 or not on(c.spec,'LN'):return None
    import physical_place as pp
    with localcontext() as ctx:
        ctx.prec=80
        qty=p.family_value('quantity_per_operation')
        obs=c.market.observation(p.definition['material_family'],qty)
        q=F(obs['expected_extra_sales']);sales=D(q.numerator)/D(q.denominator);price=D(str(obs['market_price']))
        margin=sales*(price-pp.freight(p.body,year))*(1-c.local.site_share)-qty*p.family_value('unit_opex')-D(candidate['commitment'])*D(c.spec['maintenance_rate'])
        return quote(c,k,year,p.project,p.body,short,margin,candidate['review']['observation_id'],candidate['receipt']['disbursement_id'])
