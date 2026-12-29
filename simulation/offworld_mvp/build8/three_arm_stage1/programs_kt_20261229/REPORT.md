# Programs anywhere — EXPERIMENTAL NONCANON

All authored values PLACEHOLDER; inherited C4 settings remain on. E4 is the exact committed D5 control.

|Run|Switch|2226 residents|Added on E2|Bodies|
|---|---|---:|---:|---:|
|E1|C4 base 300|36299.148|-3182.527|72|
|E2|C4 base 1000|39481.675|0.0|72|
|E3|HK base 1000|35030.766|-4450.909|72|
|E4|HK + NM (D5 control)|35394.168|-4087.507|73|
|E5|HK + NM2|71023.326|31541.651|87|
|E6|HK + NM2, j0=300, p=0.10|139288.871|99807.195|77|

## Conditional effects at base 1000

|Effect|From|To|Residents added|
|---|---|---|---:|
|housing base|E1|E2|3182.527224686711894639|
|HK|E2|E3|-4450.908850419788226865|
|NM conditional on HK|E3|E4|363.401469985731727174|
|NM2 conditional on HK and NM|E4|E5|35629.158743506729119562|
|larger j0 and p jointly|E5|E6|68265.544017849577029504|

Pure factorial interaction terms are not identifiable from this grid (no NM-only or NM2-without-HK case, and j0 and p move together). These are exact conditional differences, not estimates of isolated interactions.

|Run|Mining starts|Cash blocks|Max price|Freight paid|
|---|---:|---:|---:|---:|
|E1|477|11985|3.954190218730764914|1789.7416430405133110325386244869729838|
|E2|473|12064|3.918467791073662321|1817.0778986815345478102373894865852012|
|E3|477|11985|3.954190218730764914|1789.7416430405133110325386244869729838|
|E4|477|11985|3.954190218730764914|1789.7416430405133110325386244869729838|
|E5|548|14855|3.42410585516002124998|1589.0003169233687348324420102784053064|
|E6|472|16236|4.28084731011941990706|1616.1321042804781911201091525154838564|

## No-family bodies and programs

|Run|Body|Sponsor|First program year|2226 paid program jobs|2226 total jobs|2226 residents|Housing|Applied C_b|
|---|---|---|---:|---:|---:|---:|---:|---:|
|E1|VENUS|||0|0|0E-18|0|1|
|E2|VENUS|||0|0|0E-18|0|1|
|E3|VENUS|||0|0|0E-18|0|2.0960000000000000000|
|E4|VENUS|ESA|2037|30.000000000|114.7058823525|363.401469985731727174|1942.902613833969465649|2.0960000000000000000|
|E5|VENUS|ESA|2037|30.000000000|114.624662516|281.633268418859255989|576.577252193702290076|2.0960000000000000000|
|E6|VENUS|ESA|2037|0|0|156.295468434868494291|1820.500981068559570312|2.0960000000000000000|

|No-family body|G|R|T|P|Full C_b|
|---|---:|---:|---:|---:|---:|
|VENUS|0.096|1|0E-18|0E-18|2.0960000000000000000|

|Run|Funded programs|
|---|---:|
|E1|0|
|E2|0|
|E3|0|
|E4|1|
|E5|87|
|E6|51|

NM2 basis: PLACEHOLDER: one shared annual sponsor cash envelope after institutional payroll; existing program payroll first, then own public SUPPORTS_ADVANCE studies with usable quote, ranked by quote * C_b / j0. For a new program fund up to j0 paid jobs and the physical HK housing for their inherited founding-residents-per-base-job ratio together; partial if budget short. Allocate any remaining first-year envelope pro rata to new paid jobs (last receives exact currency remainder). No additional cap or mission debit. Existing NM unchanged when OFF. Sponsor processing uses authored roster order; one program per body.

Program basis: Annual envelope p times available sponsor budget after existing institutional payroll, before new mines. Pay up to j0 job-years at inherited wage; first funded envelope remainder builds housing. Later years pay wages only; usual settlement housing expansion applies. One program per body; earliest positive public no-family study, deterministic sponsor tie break. Program wages recorded as base-job wages, no imputed mining service jobs.

Housing factors: GM/radius from public live database or candidate scientific assertions with numeric GM and mean radius/effective diameter. Explicit habitat override wins. R defaults unless public atlas relative classification. Numeric temperature/pressure only when comparable habitat exterior; no brightness temperature substitution. Class defaults explicitly counted; 18-decimal factor representation and inherited person/currency quanta; no conservation tolerance.

|Field|Defaulted bodies|
|---|---:|
|g|45|
|R|86|
|Text|89|
|pext|89|
|phab|90|

## 2226 population by class and region

|Group|Name|E1|E2|E3|E4|E5|E6|
|---|---|---:|---:|---:|---:|---:|---:|
|class|ASTEROID|13647.141|14484.385|12818.988|12818.988|23901.168|51007.86|
|class|BINARY_ASTEROID_PRIMARY|1097.61|1424.072|1061.483|1061.483|2518.694|1115.552|
|class|CENTAUR|61.645|85.688|56.027|56.027|123.21|764.663|
|class|COMET|5336.924|5504.789|5295.899|5295.899|7728.675|6566.225|
|class|DWARF_PLANET|423.856|545.062|396.541|396.541|1440.406|6315.419|
|class|INTERSTELLAR_OBJECT|58.887|2.745|58.315|58.315|500.329|690.748|
|class|NATURAL_SATELLITE|9627.386|10536.976|9357.826|9357.826|21662.926|53735.232|
|class|NEAR_EARTH_ASTEROID|2091.445|2825.023|2062.822|2062.822|5304.128|8185.844|
|class|PLANET|1996.319|2025.656|2007.282|2370.684|3657.925|5384.037|
|class|TRANS_NEPTUNIAN_OBJECT|37.125|42.255|35.823|35.823|496.162|1045.74|
|class|TROJAN_ASTEROID|1920.81|2005.024|1879.761|1879.761|3689.703|4477.55|
|region|Comets and visitors|5457.456|5593.221|5410.24|5410.24|8352.214|8021.636|
|region|Earth and Moon|539.337|667.383|535.947|535.947|710.795|365.14|
|region|Jupiter system|5410.734|5798.197|5160.419|5160.419|11483.338|26675.256|
|region|Main belt|13158.912|14016.073|12349.76|12349.76|22923.223|52149.663|
|region|Near-Earth and Mars|5878.544|7182.201|5812.942|6176.343|12780.522|19687.679|
|region|Pluto and Kuiper|630.237|645.661|612.824|612.824|2146.105|3836.405|
|region|Saturn system|4372.011|4638.395|4339.913|4339.913|8795.984|20956.17|
|region|Uranus and Neptune|851.917|940.542|808.721|808.721|3831.145|7596.922|

## Top-15 canon overlap (comparison only)

|Run|Overlap out of 15|
|---|---:|
|E1|3|
|E2|3|
|E3|4|
|E4|4|
|E5|4|
|E6|4|

## Rank comparison: E4–E6 and canon

|Rank|Canon|E4|E5|E6|
|---:|---|---|---|---|
|1|MARS (56448307.50018367646)|IDA (2007.435)|PSYCHE (2707.045)|STEINS (8895.195)|
|2|VENUS (26278264.505733686264)|STEINS (1683.465)|LUTETIA (2570.233)|ENCELADUS (6616.41)|
|3|TITAN (18172854.705775182)|PSYCHE (1582.015)|STEINS (2513.491)|DINKINESH (6468.366)|
|4|MOON (14960262.236161033556)|INTERAMNIA (1560.747)|INTERAMNIA (2468.374)|DAVIDA (6245.227)|
|5|CALLISTO (12555305.376076765)|LUTETIA (1407.361)|GANYMEDE (2310.501)|CERES (6139.46)|
|6|MERCURY (9238493.9022498225)|GANYMEDE (1362.535)|DONALDJOHANSON (1954.806)|CALLISTO (5828.255)|
|7|GANYMEDE (7869113.842115274)|COMET_67P (1290.585)|PALLAS (1915.132)|DONALDJOHANSON (5692.249)|
|8|CERES (7729118.9979999995)|MARS (1289.207)|MARS (1888.033)|INTERAMNIA (5422.351)|
|9|TRITON (4368585.1121999519)|WILD2 (1221.498)|WILD2 (1768.816)|IAPETUS (5269.426)|
|10|PHOBOS (2413018.5729863946)|DONALDJOHANSON (1219.079)|EURYBATES (1746.51)|EUROPA (5074.473)|
|11|EUROPA (1894102.29204875887)|DEIMOS (1194.117)|TEMPEL1 (1739.68)|DEIMOS (4868.245)|
|12|RHEA (1740642.6727978557)|TEMPEL1 (970.819)|DEIMOS (1716.475)|ARIEL (4766.676)|
|13|DEIMOS (1428938.372829932)|HARTLEY2 (965.26)|TITAN (1631.3)|GASPRA (4609.663)|
|14|TITANIA (1357282.2808258003)|MIMAS (954.385)|HARTLEY2 (1594.972)|ITOKAWA (4478.677)|
|15|DIONE (1203209.2208280107)|TITAN (946.05)|ORUS (1578.26)|IO (4072.214)|

## Top 15 for highest-population run

|Rank|Body|Residents|Canon rank|Canon residents|
|---:|---|---:|---:|---:|
|1|STEINS|8895.195046832864588782|||
|2|ENCELADUS|6616.410171102716915120|17|1061603.5947762176|
|3|DINKINESH|6468.366391061577556548|||
|4|DAVIDA|6245.226736761709697136|42|600.0|
|5|CERES|6139.460161538611013269|8|7729118.9979999995|
|6|CALLISTO|5828.255298580703262481|5|12555305.376076765|
|7|DONALDJOHANSON|5692.249352309014210314|||
|8|INTERAMNIA|5422.351395504155545248|41|900.0|
|9|IAPETUS|5269.426202960495076741|19|962567.3766624087|
|10|EUROPA|5074.473120074246124133|11|1894102.29204875887|
|11|DEIMOS|4868.244679355819791007|13|1428938.372829932|
|12|ARIEL|4766.676224601608339816|18|975742.100501497|
|13|GASPRA|4609.663461569350481055|||
|14|ITOKAWA|4478.677106273686249354|||
|15|IO|4072.214404991854068130|26|316481.729442117917|

## Highest population run: E6

Explorer files: E4 and E6.

## Controls

Exact E4 comparison against committed D5, 8,798 Ceres transactions and 290 events, per-body and global money, population, program provenance and independent housing audit.
- S0_A0: step 4 comparison PASS; global exact money FAIL - inherited; 3 nonzero callbacks; residual -4E-28.
- S0_C: step 4 comparison PASS; global exact money FAIL - inherited; 9 nonzero callbacks; residual 6.2E-27.

Killed runs: none.
Initial E5 attempt stopped on inherited population-without-habitat invariant, not killed. Initial wage-only envelope could exhaust housing funds. Corrected NM2 funds physical founding housing together with new wages, preserving budget as sole limit. The OFF code is byte-identical (source evidence retained); E4 repeated with final source. E1–E3 use the original identical OFF branch.
Full public records, per-body housing factors, yearly population by class/region, program decisions and chart-ready body-years retained. Program jobs are included in paid base-job totals, not mining output. The legacy arrival_mine attribution column includes program base jobs; the union breakdown subtracts program jobs explicitly.

Detailed union breakdown: top15_union_breakdown.csv. Annual no-family population (including Venus): no_family_E4_E6_yearly.csv. Shared sponsor budget and ranking audit: program_budget_audit.csv.
