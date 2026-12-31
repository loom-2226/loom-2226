# C_R1_K0.5 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run C_R1_K0.5; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 3cec2a875802f1eb8e9d8fa3edcbdd2856f6aa2b1277b79f9288ca4d54927f1f.

## Settings and formulas

- service_multiplier: 0.5 (Placeholder: one service job for every two base jobs.)
- founding_residents_per_base_job: 1.5 (Placeholder: workers and some dependants; no measured founder population.)
- housing_capacity_per_capital: 100 (Placeholder: 100 residents per model currency committed; Step 4 Ceres capital 0.8973420490819302 gives about 90 capacity. This includes operating float, not measured housing.)
- base_birth_rate: 0.02 (Illustrative young-settlement demographic, 0.02 births per resident-year at negligible density.)
- base_death_rate: 0.008 (Illustrative young-settlement demographic, 0.008 deaths per resident-year at negligible density.)
- birth_crowding_slope: 1.0 (Dimensionless placeholder: halves births per resident-year at capacity.)
- death_crowding_slope: 0.004 (Placeholder 0.004 deaths per resident-year maximum additive crowding effect, half at capacity.)
- leaving_share: 0.02 (Illustrative share of expected residents in excess of total jobs leaving per year.)
- required_import_tonnes_per_person_year: 1 (Illustrative 1 tonne/person-year food and goods, requirements only; no deliveries or binding rule.)
- Inherited: {'staff_per_capacity': '4', 'resident_jobs_threshold': '18', 'resident_consecutive_years': 3, 'operating_interval': 'Commissioning to last sale inclusive, unchanged Step 3 rule'}.
- Initial stock 0; occupied threshold 1; annual flow precision 18 decimal places.
- Density x = pre-demographic residents / commissioned housing capacity, dimensionless. Births/resident/year = 0.02 / (1 + 1.0 × x). Deaths/resident/year = 0.008 + 0.004 × x / (1 + x).
- Births equal deaths at x = 1 (100.000000% of capacity), before departures. Both flows use the same pre-demographic stock including founders. Carrying capacity is nominal; no clamp.

## Result

Residents at 2040, 2100, 2226: 241.342, 2641.452, 1166.242. Peak 2673.186 in 2111.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 4617.702740; births 6679.275019; deaths 3049.329833; exact stock residual 0E-18.
Total required imports 364444.312 tonnes; in 2226, 1166.242 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 11788; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 22.485443 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.113504 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 50.834748 | 975742.101 | 0.0000520985499 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 14.664771 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 25.547242 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 17.739802 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 16.698076 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 10.758958 | 12555305.376 | 8.56925200e-7 | DERIVED_RECONCILIATION |
| CERES | 13.652039 | 7729118.998 | 0.00000176631244 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 14.957230 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 31.804118 | 1428938.373 | 0.0000222571657 | DERIVED_RECONCILIATION |
| DIDYMOS | 13.754409 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 27.107513 | 1203209.221 | 0.0000225293425 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 27.196789 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 13.959062 | 1061603.595 | 0.0000131490345 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 24.286854 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 11.941690 | 1894102.292 | 0.00000630467017 | DERIVED_RECONCILIATION |
| EURYBATES | 31.687696 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 14.477349 | 7869113.842 | 0.00000183976870 | DERIVED_RECONCILIATION |
| GASPRA | 15.748079 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 10.561167 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 15.035618 | 693658.696 | 0.0000216758159 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 13.694463 | 962567.377 | 0.0000142270179 | DERIVED_RECONCILIATION |
| IDA | 55.961427 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 33.703559 | 900.000 | 0.0374483987 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 23.412720 | 316481.729 | 0.0000739781107 | DERIVED_RECONCILIATION |
| ITOKAWA | 14.149586 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 19.598072 | 1100.000 | 0.0178164294 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 31.038974 | 5800.000 | 0.00535154727 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 14.000087 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 25.260583 | 1300.000 | 0.0194312178 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 11.271979 | 56448307.500 | 1.99686750e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 15.584980 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 44.467607 | 9238493.902 | 0.00000481329614 | DERIVED_RECONCILIATION |
| MIMAS | 14.789076 | 202139.149 | 0.0000731628480 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 19.158581 | 14960262.236 | 0.00000128063139 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 30.908218 | 870662.182 | 0.0000354996675 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 34.970807 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 31.702877 | 164522.446 | 0.000192696365 | DERIVED_RECONCILIATION |
| PATROCLUS | 21.094964 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 13.912497 | 2413018.573 | 0.00000576559892 | DERIVED_RECONCILIATION |
| PHOEBE | 11.111521 | 101069.575 | 0.000109939326 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 18.708354 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 19.377558 | 240000.000 | 0.0000807398240 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 11.933587 | 1740642.673 | 0.00000685585099 | DERIVED_RECONCILIATION |
| RYUGU | 31.091944 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 33.757291 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 26.638050 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 12.274514 | 625668.795 | 0.0000196182288 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 23.755329 | 18172854.706 | 0.00000130718755 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 18.368828 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 25.229192 | 1143694.163 | 0.0000220593868 | DERIVED_RECONCILIATION |
| WILD2 | 23.031308 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 209.237 | 2255775.305 | 0.0000927561241 | 2255775.305 |
| Ceres | 13.652 | 7729118.998 | 0.00000176631244 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 60.591 | 22635003.240 | 0.00000267685924 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 56.989 | 60290264.446 | 9.45237096e-7 | 60290264.446 |
| Mercury | 44.468 | 9238493.902 | 0.00000481329614 | 9238493.902 |
| Moon | 19.159 | 14960262.236 | 0.00000128063139 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 128.625 | 24069755.089 | 0.00000534384601 | 31269120.084 |
| Unmatched catalog bodies | 551.780 | — | — | — |
| Uranus | 81.743 | 3726584.253 | 0.0000219350915 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 614.462545, matched canon 177401192.978, ratio 0.00000346368891.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
