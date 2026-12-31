# Capital + growth levers — EXPERIMENTAL NONCANON

## Opening questions

1. Natural increase already exists: settlements.py:200–216; settings.json:44–47. P = opening residents + founders + arrivals, density = P/housing. Birth rate = .02/(1+density); death rate = .008+.004*density/(1+density). Departures follow jobs. Exact annual population identity in local_demand.py. Rates are inherited PLACEHOLDER.
2. Institutional/program/compute wage per job was fixed at .004 (engine_settings.json:36, local_demand.py:72,191); mining and local supplier payroll paid from shares of revenue, .15 and .5, rather than a body-specific posted wage. WP adjusts paid job equivalents within those revenue envelopes and posted institutional/program wages.
3. G7/G8: see G7_G8_incumbent_decades.csv and G7_G8_top10_pressure.csv. Mean rival presence declined for all ten largest G7 incumbents at 2226; individual pressure need not decline because own presence changed.

|Incumbent|G7 presence|G8 presence|G7 rival mean|G8 rival mean|G7 Z|G8 Z|
|---|---:|---:|---:|---:|---:|---:|
|ESA|82690|69914|12415|1066|-0.7389|-0.9700|
|Blue Origin|20393|2104|15694|1970|-0.1302|-0.0327|
|NASA|16366|1640|15906|1977|-0.0143|0.0929|
|Axiom|15322|2614|15960|1964|0.0204|-0.1420|
|CSA|15071|1879|15974|1973|0.0291|0.0245|
|Australian Space Agency|15071|710|15974|1989|0.0291|0.4740|
|UAE Space Agency|13773|3708|16042|1949|0.0761|-0.3109|
|Interlune|13634|2117|16049|1970|0.0814|-0.0358|
|Isar Aerospace|13311|1452|16066|1979|0.0938|0.1538|
|SpaceX|13186|2959|16073|1959|0.0987|-0.2033|

## Baseline and authored settings

H0 = committed G7, all six new switches off, SE off. Mobilization .01, sponsor share .25, propulsion progress .01, migration .25, workforce .50, housing growth .15, threshold .70, housing base 1000, HK/NM/NM2/CR/VF on, j0 300, p .10, rho crowding 100, er 1.0, CX x 1e-10, q 10, n_c 30, k_c .1, PR phi .25, LC lam .25, KP and CP on, country rho .05, SE off. Full resolved values in runs/H0/input_identity.json. All new dials in capital_settings.json labelled PLACEHOLDER.
AG normalisation uses one resident as the scale and zero-resident cost factor one. Learning uses shipped goods quantity as the inherited mass proxy and cumulative capacity built, with one unit as initial learning reference. Loans use existing expected net revenue, conservative simple interest underwriting and straight-line principal repayment. Revenue-free programs cannot borrow. Write-offs cancel receivables, not cash.

## Attribution

|Run|Residents|Occupied|Sponsors|Added vs H0|
|---|---:|---:|---:|---:|
|H0|325756|85|20|0|
|J1|6986927|79|20|6661171|
|J2|194331|83|20|-131425|
|J3|323826|83|20|-1930|
|J4|1033719|78|20|707963|
|K1|431861|87|20|106105|
|H1|311705|86|20|-14051|
|H3|509338|87|20|183582|
|H5|486629|87|20|160873|
|J5|922773|78|20|597017|
|K2|425557|87|76|99802|
|H2|311705|86|20|-14051|
|H4|783932|87|20|458176|
|H6|310671|86|20|-15085|
|H7|485548|87|20|159792|
|J6|6609850|71|20|6284094|

Interactions: H5 interaction: -8658, J4 interaction: -5819853

## Top 15 comparison

|Rank|Canon|H0|J4|K1|H5|H7|J6|
|---|---|---|---|---|---|---|---|
|1|MARS (56448308)|MERCURY (36275)|VENUS (166728)|MERCURY (35906)|MERCURY (38737)|MERCURY (39317)|ASTEROID_6178 (1159009)|
|2|VENUS (26278265)|VENUS (27648)|PHOBOS (136985)|VENUS (28133)|VENUS (26171)|VENUS (26171)|DINKINESH (1018460)|
|3|TITAN (18172855)|TITAN (9602)|DIDYMOS (88066)|MOON (10327)|INTERAMNIA (9672)|INTERAMNIA (10155)|VENUS (737821)|
|4|MOON (14960262)|STEINS (9080)|ASTEROID_6178 (76133)|INTERAMNIA (8988)|CALLISTO (9340)|CALLISTO (9352)|CALLISTO (608799)|
|5|CALLISTO (12555305)|LUTETIA (8699)|EROS (74733)|TITAN (8619)|LUTETIA (8961)|LUTETIA (9072)|GASPRA (572139)|
|6|MERCURY (9238494)|ORUS (7923)|DINKINESH (54059)|STEINS (8603)|TEMPEL1 (8849)|EURYBATES (8950)|LUTETIA (349700)|
|7|GANYMEDE (7869114)|EURYBATES (7774)|CALLISTO (46204)|TEMPEL1 (8335)|ORUS (8808)|PHOEBE (8653)|COMET_67P (339043)|
|8|CERES (7729119)|DONALDJOHANSON (7766)|LUTETIA (42792)|IDA (8318)|STEINS (8705)|STEINS (8653)|ORUS (222658)|
|9|TRITON (4368585)|MOON (7716)|GASPRA (33297)|GANYMEDE (8190)|PHOEBE (8668)|TITAN (8446)|DIDYMOS (195954)|
|10|PHOBOS (2413019)|DEIMOS (7342)|DONALDJOHANSON (27904)|LUTETIA (7973)|DONALDJOHANSON (8022)|ORUS (8400)|STEINS (166308)|
|11|EUROPA (1894102)|MARS (7187)|DEIMOS (24807)|DIONE (7843)|DEIMOS (7803)|TEMPEL1 (8124)|MERCURY (151191)|
|12|RHEA (1740643)|LEUCUS (6776)|TOUTATIS (23924)|MARS (7502)|ENCELADUS (7769)|DEIMOS (7762)|APOPHIS (134733)|
|13|DEIMOS (1428938)|IAPETUS (6775)|MARS (21836)|ORUS (7501)|GANYMEDE (7744)|OBERON (7746)|DONALDJOHANSON (116205)|
|14|TITANIA (1357282)|CERES (6547)|COMET_67P (21012)|DEIMOS (7447)|MARS (7675)|DONALDJOHANSON (7726)|DEIMOS (100820)|
|15|DIONE (1203209)|JUNO (6511)|MERCURY (19763)|DONALDJOHANSON (7394)|EURYBATES (7625)|DINKINESH (7447)|EROS (94261)|

Top-15 overlaps: H0: 7, J1: 5, J2: 7, J3: 6, J4: 6, K1: 8, H1: 7, H3: 5, H5: 6, J5: 5, K2: 8, H2: 7, H4: 5, H6: 8, H7: 5, J6: 4

Binding constraint shares use observed eligible mine proposals as denominator, not all body-years. Deposit/housing/job constraints are not eligibility filters on a mine proposal; zero therefore does not imply that these constraints never affected settlement. See body-year and owner choice records.

## Controls

Highest population: J1. Explorer: H0 and J1.
- S0_A0: step 4 PASS; global money FAIL - inherited; 3 callbacks, residual -4E-28.
- S0_C: step 4 PASS; global money FAIL - inherited; 9 callbacks, residual 6.2E-27.

Killed runs: none.
