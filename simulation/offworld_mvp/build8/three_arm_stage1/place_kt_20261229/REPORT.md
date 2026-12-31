# Place bundle (physical) — EXPERIMENTAL NONCANON

All authored switches PLACEHOLDER; inherited B6 settings remain on. Exact C0 gate and Ceres/S0 controls in run folders.

|Run|Switch|2226 residents|Added on C0|Bodies|
|---|---|---:|---:|---:|
|C0|baseline|93818.708|0.0|71|
|C1|PULL|40105.593|-53713.115|74|
|C2|FREIGHT|74264.628|-19554.08|70|
|C3|HOUSING|37173.988|-56644.72|75|
|C4|all|25885.477|-67933.231|71|
|interaction|interaction||61978.683||

|Run|Mining starts|Cash blocks|Max price|Freight paid|
|---|---:|---:|---:|---:|
|C0|491|11928|3.3243521502841522695|0|
|C1|513|13133|2.95473594025722631516|0|
|C2|476|12063|3.918467791073662321|1772.8538204587123452306909772918789793|
|C3|492|12500|3.13433259531154453928|0|
|C4|478|11985|3.954190218730764914|1778.3718453812212708379956034273953860|

## B6 local job loop

Every year: prior population drives local need demand; delivered units = min(need, installed capacity, available household budget / price). Local jobs = delivered units × jobs per unit. Site payroll is 0.15 of mining receipts; suppliers pay 0.5 of household sales to wages, and 0.2 is the wage levy; households can spend 0.8 of available cash locally. Funded institutional payroll is an additional income source; local wages are paid after household spending and feed the following year. Capacity investment and household cash constrain delivery, not the number of mine workers. See B6_local_job_loop.csv for every body-year and capacity/cash blockers.

|Body|2226 mine jobs|Service jobs|Local jobs|Institutional jobs|Household income|
|---|---:|---:|---:|---:|---:|
|MARS|20|10.0|275.066584573750|72.92636435725|0.583428622960|
|OUMUAMUA|160|80.0|6548.0000000000|824.9968824885|14.049115389931|

2226 capacity- and cash-constrained needs:
- MARS: 0 capacity-limited needs, 3 household-cash-limited needs, 0 blocked local project categories; housing 1490.635560221740300868 vs residents 884.120585703415272602.
- OUMUAMUA: 4 capacity-limited needs, 0 household-cash-limited needs, 2 blocked local project categories; housing 22294.9022764497600 vs residents 11351.430745858659382593.

## B6 mines after 2100

Commissioned site-years by reason; commission counts as operating. Margin is last recorded state-transition reason, so repeated idle years inherit that reason. Cash blocks are explicit.

|Body|Operating|Deposit|Margin|Cash|Other|
|---|---:|---:|---:|---:|---:|
|MOON|5|749|0|128|0|
|CERES|13|323|6|131|0|
|MARS|138|323|7|131|0|

## Population by class and region (2226)

|Group|Name|C0|C4|
|---|---|---:|---:|
|class|ASTEROID|14203.467|8241.2|
|class|BINARY_ASTEROID_PRIMARY|1986.775|839.723|
|class|CENTAUR|955.535|48.304|
|class|COMET|3516.092|3869.277|
|class|DWARF_PLANET|13296.673|349.502|
|class|INTERSTELLAR_OBJECT|16718.168|0.092|
|class|NATURAL_SATELLITE|30069.692|7401.141|
|class|NEAR_EARTH_ASTEROID|3080.521|1960.937|
|class|PLANET|2279.27|1654.877|
|class|TRANS_NEPTUNIAN_OBJECT|3012.018|32.108|
|class|TROJAN_ASTEROID|4700.498|1488.315|
|region|Comets and visitors|21189.794|3917.673|
|region|Earth and Moon|193.357|444.164|
|region|Jupiter system|11403.57|4029.513|
|region|Main belt|13115.179|7881.385|
|region|Near-Earth and Mars|7588.819|4996.337|
|region|Pluto and Kuiper|26510.637|566.971|
|region|Saturn system|6008.664|3177.646|
|region|Uranus and Neptune|7808.688|871.788|

## Empty bodies (fewer than one resident)

|Run|Count|First blocker counts|
|---|---:|---|
|C0|19|NO_FAMILY: 1, NO_QUOTE: 3, UNAFFORDABLE: 15|
|C1|16|NO_FAMILY: 1, NO_QUOTE: 3, UNAFFORDABLE: 12|
|C2|20|NO_FAMILY: 1, NO_QUOTE: 3, UNAFFORDABLE: 16|
|C3|15|NO_FAMILY: 1, NO_QUOTE: 3, UNAFFORDABLE: 11|
|C4|19|NO_FAMILY: 1, NO_QUOTE: 3, UNAFFORDABLE: 15|
See first_settled.csv and empty_bodies.csv for every body; full annual decisions retained.

## C4 canon comparison (not used)

|Rank|Body|Residents|Canon|Canon rank|
|---:|---|---:|---:|---:|
|1|STEINS|1098.715475632723514200|||
|2|INTERAMNIA|1044.151851121679974945|900.0|41|
|3|GANYMEDE|1037.598531730830259558|7869113.842115274|7|
|4|DEIMOS|1007.770634207636386753|1428938.372829932|13|
|5|MARS|1007.073507790113215197|56448307.50018367646|1|
|6|IDA|994.111244068989784135|||
|7|DONALDJOHANSON|982.909670849711643723|||
|8|COMET_67P|978.995260530899697300|||
|9|WILD2|964.464498880157905140|||
|10|PSYCHE|827.223002308160388355|240000.0|27|
|11|BENNU|779.911594882034239047|||
|12|PALLAS|755.670373247274307893|164522.445810566646|31|
|13|EURYBATES|706.977500953005279099|||
|14|HARTLEY2|705.429064519800947218|||
|15|LUTETIA|701.887210384674574653|1300.0|39|

## Assessment

The bundle moves population share toward the inner system (Earth/Moon and near-Earth/Mars 8.29% in C0 vs 21.02% in C4), but matches only 3 of the 15 highest-ranked canon bodies and does not model habitability.
PULL carries the largest single-switch change in that share (+11.00 percentage points); HOUSING has the largest absolute single-switch population effect (-56,645 residents).

Freight is represented at the inherited 18 decimal places; exact accounting checks use rational arithmetic without tolerance. No missing physical data were invented.
B6 local job loop rules: local_demand.py:111–125, 290–331; population and vacancies: local_demand.py:333–353. Mine eligibility: growth.py:195–239. Source geometry: growth3.py:36–67. The physical housing audit reconstructs installed housing from recorded construction debits; reference orbit radius is exported separately because it is not necessarily semimajor axis.

## Controls

C0: nine exact baseline comparisons, including ordered kernel digest. Population, local/body money, sponsor budget and market reconciliations passed in each C run. Ceres equivalence and hidden-field injection checks passed in every run. Decision provenance/coverage was independently checked across every C body-year and sponsor-year.
S0_A0: exact inherited-control comparison=True; nonzero inherited kernel callbacks=3; net residual=-4E-28 (reported without tolerance).
S0_C: exact inherited-control comparison=True; nonzero inherited kernel callbacks=9; net residual=6.2E-27 (reported without tolerance).
