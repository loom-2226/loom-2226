# Demand + country pressure — EXPERIMENTAL NONCANON

LC preflight: inherited housing CAPEX pays the external construction/vendor account (local_demand.py grow_housing and habitat.py program_pay_anywhere); there was no local materials payment. New PR/LC are financial purchase allocations based on contemporaneous extracted output; they are not a second physical extraction or separately modeled commodity tonnage.

|Run|Residents 2226|Bodies occupied|Sponsors|Added vs G0|
|---|---:|---:|---:|---:|
|G0|134200|77|20|0|
|G1|213190|77|20|78990|
|G2|146328|75|20|12129|
|G3|134653|77|20|453|
|G4|225746|77|20|91547|
|G5|227814|80|20|93615|
|G6|225585|77|20|91385|
|G7|325756|85|20|191556|
|G8|175262|74|76|41062|
|G9|162032|75|76|27832|

|Effect|From|To|Residents added|
|---|---|---|---:|
|CX|G0|G1|78990|
|PR|G0|G2|12129|
|LC|G0|G3|453|
|CX+PR+LC|G0|G4|91547|
|x and q doubled|G4|G5|2068|
|KP|G4|G6|-161|
|CP|G6|G7|100171|
|SE|G7|G8|-150494|
|rho doubled, theta halved|G8|G9|-13230|
|Net three-switch interaction|factorial|G4|-25|

CX×PR×LC individual pair interactions are not identified by this grid; the net interaction is measured.

|Run|Canon top-15 matches|Programs founded|Paid 2226|Lapsed 2226|Compute plants|Entries|
|---|---:|---:|---:|---:|---:|---:|
|G0|6|50|22|28|0|0|
|G1|7|50|26|24|168|0|
|G2|5|50|20|30|0|0|
|G3|6|50|22|28|0|0|
|G4|6|50|24|26|168|0|
|G5|6|53|25|28|169|0|
|G6|6|50|24|26|168|0|
|G7|7|76|55|21|168|0|
|G8|4|55|19|36|240|56|
|G9|5|55|24|31|206|56|

## Top 15 comparison

|Rank|Canon|G0|G4|G6|G8|G9|
|---:|---|---|---|---|---|---|
|1|MARS (56448308)|STEINS (8877)|MERCURY (36262)|MERCURY (36264)|VENUS (52648)|VENUS (40684)|
|2|VENUS (26278265)|ENCELADUS (6616)|VENUS (28138)|VENUS (28133)|MERCURY (20605)|MERCURY (28305)|
|3|TITAN (18172855)|DAVIDA (6245)|INTERAMNIA (9528)|INTERAMNIA (9678)|EURYBATES (7998)|TOUTATIS (8644)|
|4|MOON (14960262)|CERES (6139)|STEINS (9453)|STEINS (9454)|MOON (7294)|EURYBATES (8354)|
|5|CALLISTO (12555305)|CALLISTO (5828)|LUTETIA (9081)|LUTETIA (9082)|LUTETIA (6974)|MOON (7278)|
|6|MERCURY (9238494)|DONALDJOHANSON (5625)|EURYBATES (7276)|EURYBATES (7452)|MIMAS (5612)|LUTETIA (6673)|
|7|GANYMEDE (7869114)|INTERAMNIA (5422)|CERES (6618)|CERES (6613)|TOUTATIS (5323)|MIMAS (5705)|
|8|CERES (7729119)|IAPETUS (5269)|ENCELADUS (6459)|JUNO (6533)|CERES (5274)|TETHYS (5382)|
|9|TRITON (4368585)|EUROPA (5075)|DAVIDA (6106)|ENCELADUS (6458)|TETHYS (4359)|KLEOPATRA (2973)|
|10|PHOBOS (2413019)|DEIMOS (4792)|CALLISTO (6056)|DAVIDA (6098)|IO (3904)|RYUGU (2755)|
|11|EUROPA (1894102)|ARIEL (4767)|IAPETUS (5503)|MOON (5923)|ORUS (3567)|ORUS (2689)|
|12|RHEA (1740643)|DIONE (4049)|PHOEBE (5383)|CALLISTO (5904)|KLEOPATRA (2905)|IO (2595)|
|13|DEIMOS (1428938)|IO (3906)|EUROPA (5364)|TITAN (5850)|RYUGU (2683)|PROTEUS (2294)|
|14|TITANIA (1357282)|AMUN (3853)|DONALDJOHANSON (5025)|DONALDJOHANSON (5615)|PROTEUS (2294)|CERES (2287)|
|15|DIONE (1203209)|MARS (3768)|MOON (5022)|IAPETUS (5502)|IAPETUS (2266)|RHEA (1898)|

## Population by class and region in final year

|Group|Name|G0|G1|G2|G3|G4|G5|G6|G7|G8|G9|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|class|ASTEROID|47275|52034|51733|47590|56030|53767|61606|88471|22689|18596|
|class|BINARY_ASTEROID_PRIMARY|951|979|1011|951|1028|1055|1033|4246|3121|3338|
|class|CENTAUR|765|642|555|765|598|3456|247|304|512|516|
|class|COMET|6367|6338|6331|6413|6606|6745|6538|14271|3758|3721|
|class|DWARF_PLANET|6365|6356|6741|6365|6817|6846|6808|8132|5468|2510|
|class|INTERSTELLAR_OBJECT|622|568|700|616|742|796|448|655|354|267|
|class|NATURAL_SATELLITE|53603|60946|58480|53716|66360|66588|64045|98991|40914|37376|
|class|NEAR_EARTH_ASTEROID|6200|6493|6659|6202|6840|7534|4050|14802|10615|13589|
|class|PLANET|5384|68480|5261|5368|68210|68307|68204|71110|74579|69833|
|class|TRANS_NEPTUNIAN_OBJECT|1046|1025|1763|1045|1765|1789|1679|738|216|193|
|class|TROJAN_ASTEROID|5623|9330|7095|5622|10750|10932|10928|24037|13037|12094|
|region|Comets and visitors|7754|7548|7585|7794|7946|10997|7233|15230|4624|4504|
|region|Earth and Moon|365|4800|293|367|5022|6827|5923|7716|7294|7278|
|region|Jupiter system|27587|31350|28938|27663|32732|32751|32642|46323|22430|18555|
|region|Main belt|48336|53092|54074|48610|58388|56095|63371|84204|29107|22550|
|region|Near-Earth and Mars|17615|81007|17480|17709|80590|81162|77796|106484|88167|86068|
|region|Pluto and Kuiper|3890|3866|4655|3889|4709|5239|4407|4650|554|553|
|region|Saturn system|20963|20986|24712|20958|25766|24099|26807|41855|18379|17689|
|region|Uranus and Neptune|7691|10541|8591|7663|10592|10644|7407|19295|4707|4835|

## Public data and controls

Flux records: 90; class defaults: 46. See flux.json and revenue_body_year.csv. No hidden-world data exported. G0 was replayed using the final copied model source; the initial exact gate and identity are retained separately.
Highest population: G7. Explorer: G0 and G7.
- S0_A0: step 4 PASS; exact global money FAIL - inherited; 3 callbacks, residual -4E-28.
- S0_C: step 4 PASS; exact global money FAIL - inherited; 9 callbacks, residual 6.2E-27.

Killed runs: none.

## Source line counts (domain functions; shared integration hooks separately)

|Switch|Lines in demand.py|Functions|
|---|---:|---|
|CX|128|compute;load_inputs|
|PR|6|propellant|
|LC|22|local_purchase;housing_purchases|
|KP|0||
|CP|29|multiplier;country_year|
|SE|39|enter;install_roster;restore_entries|
|Shared|33|on;val;sha;split;ledger;income;active_output|
|KP|0|habitat.py: 2 new lines, 1 loop replacement|

See conditional_effects.csv, compute_market.csv, compute_plants.csv, programs_funded.csv, program_lapses.csv, country_pressure_yearly.csv, country_pressure_decades.csv, sponsor_entries.csv, population_class_region.csv, revenue_top15_union.csv, chart_ready.csv, switch_line_counts.csv.
