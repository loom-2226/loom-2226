# Bundle 10 — settlement trade and investment

All 90 bodies, 20 sponsors, 2026–2226. M0 exactly matches L9; the six runs use audited ledgers. Leave-one-out effects are conditional on the remaining switches; this is not a full factorial design.

| Run | Residents | Occupied | Mercury share |
|---|---:|---:|---:|
|M0|2,669,968|85|33.47%|
|M7|33,074,093|81|7.84%|
|M4|17,597,837|83|15.56%|
|M5|28,610,021|83|10.47%|
|M6|2,669,455|86|36.00%|
|M8|14,478,813|80|0.01%|

M7 less M0: 30404125
Conditional LR: 30404639
Conditional trade: 4464072
Conditional investment: 15476257
Conditional compute: 18595280

|Rank|M0|M7|M4|M5|M6|M8|
|---:|---|---|---|---|---|---|
|1|MERCURY 893,766|MARS 6,487,351|MERCURY 2,738,015|MERCURY 2,996,720|MERCURY 961,075|MARS 6,500,164|
|2|VENUS 259,206|LUTETIA 2,792,499|LUTETIA 2,644,236|LUTETIA 2,805,335|VENUS 805,100|MOON 1,393,289|
|3|MARS 102,210|MERCURY 2,593,949|CERES 1,126,691|CALLISTO 2,130,174|PALLAS 129,841|EROS 920,340|
|4|CALLISTO 90,210|EROS 2,470,250|THEMIS 1,118,391|EROS 2,061,666|POLYMELE 80,686|CERES 740,414|
|5|LUTETIA 74,922|IDA 2,269,060|IAPETUS 959,083|DIONE 1,801,798|ARIEL 70,815|RHEA 724,113|
|6|THEMIS 71,311|DIONE 1,992,540|JUNO 926,021|VENUS 1,687,000|OBERON 69,346|IAPETUS 618,663|
|7|DAVIDA 70,808|VENUS 1,582,997|DAVIDA 819,291|IAPETUS 1,504,888|MIRANDA 51,389|EURYBATES 571,268|
|8|JUNO 63,452|CERES 1,374,549|CALLISTO 762,425|CERES 1,457,627|GANYMEDE 47,025|DEIMOS 457,029|
|9|MOON 59,839|IAPETUS 1,336,758|PHOBOS 761,054|EURYBATES 1,337,245|LEUCUS 46,692|BRAILLE 415,213|
|10|CERES 53,363|EURYBATES 1,323,880|DIONE 593,107|HYGIEA 1,294,730|CERES 37,069|IO 259,598|
|11|DEIMOS 52,893|DEIMOS 1,178,699|EURYBATES 547,981|ENCELADUS 1,080,209|PHOBOS 34,726|ENCELADUS 245,587|
|12|PHOBOS 49,879|BRAILLE 1,090,832|RHEA 485,234|ORUS 1,056,201|PSYCHE 27,374|DAVIDA 237,815|
|13|MATHILDE 49,600|ORUS 1,086,341|ENCELADUS 484,727|BRAILLE 1,012,414|TITAN 22,257|CALLISTO 170,954|
|14|IAPETUS 49,123|IO 781,999|ORUS 434,342|THEMIS 971,879|TOUTATIS 20,885|DIONE 156,100|
|15|DIONE 48,152|ENCELADUS 743,805|IDA 381,385|GASPRA 934,104|VESTA 19,882|IDA 150,920|

## Settlement orders and output
Wanted is the funded quantity at delivered prices (initial target is also preserved); filled + funded unfilled = wanted. Cash not spent is the ceiling on the forecast, not a binding purchase contract. The forecast counts only the unfilled portion. FIFO stock history distinguishes current output from previous-year inventory.
Actual funded/commissioned mines whose same payback test failed without settlement orders: M0: 0, M7: 6717, M4: 6517, M5: 0, M6: 5650, M8: 5191. This is a marginal payback check, not proof a different candidate could not have been selected.
CSV: settlement_orders_yearly.csv, trade_stock_origin_yearly.csv, settlement_enabled_mines.csv.

## Model choices
Trade buys remaining physical inventory after Earth clearing, at Earth posted price plus two Earth-leg freight quotes. Buyers consume the unit; there is no resale. Household baskets use equal budget shares across existing goods families; construction uses metals/silicates only, after local construction wages and existing material payments.
Settlement investments use a share of opening idle balance, after local housing and local capacity. Mine investments finance capacity increments, not new sponsor agents. Housing investment adds homes next year and earns 2% paid rent; no debt. Mine and housing investor returns are actual ledger transfers split 50/50.
Housing/mine effects by host are comparisons with the no-investment run (M4), not individually identified causal effects. The grid cannot separately identify the population effects of housing and mine financing.
Evidence: summary CSVs and exact per-run checks. All authored values PLACEHOLDER.
