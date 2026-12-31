# Bundle 12 — N1 forensic diagnosis: prior-source read-only findings

Scope: all 90 bodies, 20 sponsors, 2026–2226. Accepted baseline remains M7. Source references below are to the frozen Bundle 11 folder `workfamily_combined_kt_20261230` at 6b9fed67. All coefficients are PLACEHOLDER.

## Switches

| Switch | Actual implemented operation | Prior-source evidence |
|---|---|---|
| WF | Replaces the original population step with three resident stocks, founders and worker arrivals requiring paid vacancies, native beds and wage > living cost. Converts at most 5% of workers/year, families supply 0.40 workers/person; family arrivals require nonnegative disposable income and savings/home cost. Replaces the native housing multiplier with pressure + radiation; changes household outflow and clips site/service jobs to payroll. | workfamily.py:40–52,66–69,100–189; local_demand.py:325–376,416–440; habitat.py:19–20 |
| SPIN | Enables separate spin family stock and 1g fertility, with price 3x native housing; SI builds for workers seeking family homes when birth advantage exists, from available investor budgets; separate stock credited on paid installation. | workfamily.py:53–58,134–157; settlement_trade.py:160–174,252–265; local_demand.py:425–429 |
| LIVING | Adds pressure deviation × .00012, relative temperature deviation × .00012, radiation × .00010, heliocentric AU × .00005, and water access × .00015 as local costs. Imported water proxy = (1–access) × .00015 × active milestone multipliers. Per person-year. Local costs add services demand; actual funded stock purchases may pay imports. | workfamily.py:60–89; local_demand.py:325–370 |
| GRAVITY | Family birth multiplier min(1,g/.9), spin 1g; OFF multiplier 1. No worker births. | workfamily.py:53–58,162–169 |
| OUTPOST | From 2040, water import surcharge × .5, not base basket. | workfamily.py:19–20,78; workfamily_settings.json milestones |
| FOOD | From 2070, also multiplies the same water import proxy × .5; does not reduce base food basket. | workfamily.py:78–79; workfamily_settings.json milestones |
| RADIATION | From 2070, radiation maintenance × .5; construction shielding unchanged. | workfamily.py:69,77; workfamily_settings.json milestones |
| LOCAL_BUILD | From 2090, native housing capex multiplier × .75 (spin inherits the price). | workfamily.py:66–69; habitat.py:19–31; workfamily_settings.json milestones |
| GENERATIONS | From 2120 the table offers .35 threshold, but birth_factor only applies it when QUALIFIED is also true. N1 has QUALIFIED false: GENERATIONS alone is inert. | workfamily.py:53–58; workfamily_settings.json grid |
| CORRECT (held fixed) | Corrects public physical inputs; non-WF path uses corrected inherited factors. | workfamily.py:194–207; run_fast.py:176 |
 
## Affordability, units, and worked evidence

At local_demand.py:416–429, site and service jobs are reduced to no more than site payroll / .004 model currency per job-year. J = paid site + service + local + institutional jobs. W = actual site + local + institutional gross payroll / J (zero if J=0), in model currency per job-year, **not the offered wage for the specific vacant job**. Gross, not take-home (a 20% levy moves to local investment). The base basket is .001125 model currency per resident-year (food .0004 + water .0002 + services .0004 + .25 repair units × .0005). Worker gate strictly W > base + hazards. Family gate .40 W >= base + hazards; equivalently gross W must reach 2.5× annual resident cost. Family also requires housing savings: .10 of the settlement's pooled household balance at that point / per-resident housing price, measured in resident places, not a personal down payment; earlier transitions consume that shared budget. Housing price is hb.cost / housing_base; spin 3×. No household-level savings records. Worker arrivals use vacancies as workers, rather than original residents/job fraction; founding requests can be lost because the founded flag is set before the affordability gate (local_demand.py:405–407, workfamily.py:121). Original migrant pull and response still apply, missing quote gives zero. WF does not apply the original birth crowding slope (the argument is unused); deaths retain density rule.

| Year | Body | Residents | W | Native home | Spin home | Native annual living | .40W |
|---|---|---:|---:|---:|---:|---:|---:|
|2040|VENUS|4403|.003741903|.000350940|.001052820|.001362417|.001496761|
|2040|MOON|715|.002879005|.000526410|.001579231|.001528686|.001151602|
|2040|DIONE|430|.003638886|.000526411|.001579232|.002009550|.001455554|
|2060|VENUS|9108|.001544661|.000311937|.000935812|.001362417|.000617864|
|2060|MOON|1391|.001495541|.000467906|.001403718|.001528686|.000598217|
|2060|DEIMOS|754|.001539981|.000475275|.001425826|.001557687|.000615993|

Worked values derived from archived N1 payroll, J, housing/living rows. These are the three largest in each snapshot, not a fixed set; P0 export will include a consistent selection across both years.

## Observed early growth

2030: zero residents. 2040: 14,058 residents, 13,775 workers, 283 native family residents; 2,700 founders, 43 arrivals, 5 births, 128 deaths, 26 departures, 221 transitions, 5,740 vacancies and 98,155 native places spare; one body passes family native income gate. 2050: 21,641, 21,304 workers, 337 native family residents; 722 arrivals, 6 births, 189 deaths, zero transitions, 26,715 vacancies and 171,003 spare native places; zero bodies pass family income gate. 2060: 27,357, 706 arrivals, 7 births, 242 deaths, zero transitions, 36,138 vacancies and 181,342 spare places; zero bodies pass family gate. At 2226: 62,003 residents with 59,040 workers, 2,549 native family residents and 414 spin family residents; 428 arrivals versus 556 deaths and 45 births; 53,874 vacancies and 427,923 vacant native places. This is a slowly growing workforce colony, not a housing-constrained civilisation. Births cannot compound while conversion and family arrival are blocked. It does not literally cease growth in 2050.

## Economic sinks and rules

- Local hazard demand is added to existing services demand, competing for real cash and capacity before payroll return (local_demand.py:325–366). It generates jobs only for delivered, paid services. The affordability test charges the *full notional* cost even if shortages prevent the payment or delivery.
- The extra LIVING trade order pays actual stocked volatiles plus freight; cost quoted as a proxy annual currency budget, not guaranteed delivered life support (local_demand.py:369–376; settlement_trade.py buy). Remaining household balance no longer automatically exits to Earth under WF, unlike M7. Actual household trade and freight can leave a body. Cross-body rent and claims remain inherited SI.
- Family home payments move actual household cash into the SAME body's investment account (local_demand.py:432–435). No money disappears, but it ceases to be household spending cash. Native transitions charge a home price despite occupying an existing bed; migrants also pay a price for existing capacity, not necessarily a new home. This creates a potential liquidity constraint without physical housing shortage. Spin construction genuinely debits funded investment and commissions capacity; a spin transfer frees the worker's native place. No explicit housing destruction in the new WF step. Construction CAPEX exits to external account on installation, with local purchase/payroll recycling as inherited.
- The explicit payroll clipping at local_demand.py:416–422 removes site/service slots not supported at .004. It can reduce employment relative to M7; it is not an unpaid job or a money loss. The blended wage mixes lower-paying service/retail jobs and other payroll. With more local/institutional work it can cross the affordability threshold for *all* migrants even if some actual paid vacancies pay more. No job-specific wage distribution is represented.
- Housing investment uses inherited 0.50 workforce ratio, while WF workers occupy one job/person and families .40; this can produce excess vacant places (settlement_trade.py:245–251). No cap added.
- Spin settings describe exterior-like pressure/temperature costs even though occupants live at 1g; speculative and not corrected in diagnosis.
- P0 observational fields will quantify actual entry gates at the stage evaluated. No unique prospective applicant pool exists, so blocked opportunities are conditional, not real rejected persons; no demand is fabricated.

