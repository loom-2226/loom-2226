# E_R1_K1_G0.5 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run E_R1_K1_G0.5; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: b2df726c494364cc4a60a0160472d45d81ac38a314ba536fcffba713e9257560.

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

Residents at 2040, 2100, 2226: 241.342, 2728.626, 1118.230. Peak 2803.676 in 2110.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 4430.845656; births 6356.683931; deaths 2961.607892; exact stock residual 0E-18.
Total required imports 351709.620 tonnes; in 2226, 1118.230 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 9016; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 14.680031 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.113504 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 50.834748 | 975742.101 | 0.0000520985499 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 25.642323 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 25.516696 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 20.093656 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 14.140029 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 13.727311 | 12555305.376 | 0.00000109334745 | DERIVED_RECONCILIATION |
| CERES | 13.438615 | 7729118.998 | 0.00000173869950 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 13.444234 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 24.101677 | 1428938.373 | 0.0000168668417 | DERIVED_RECONCILIATION |
| DIDYMOS | 24.626211 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 25.225994 | 1203209.221 | 0.0000209655923 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 23.778898 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 14.333093 | 1061603.595 | 0.0000135013610 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 13.167544 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 12.378044 | 1894102.292 | 0.00000653504517 | DERIVED_RECONCILIATION |
| EURYBATES | 26.044087 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 24.954266 | 7869113.842 | 0.00000317116601 | DERIVED_RECONCILIATION |
| GASPRA | 23.520100 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 13.053269 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 12.344811 | 693658.696 | 0.0000177966645 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 13.558727 | 962567.377 | 0.0000140860032 | DERIVED_RECONCILIATION |
| IDA | 29.568766 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 26.202876 | 900.000 | 0.0291143069 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 16.487427 | 316481.729 | 0.0000520959829 | DERIVED_RECONCILIATION |
| ITOKAWA | 24.605166 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 12.034154 | 1100.000 | 0.0109401397 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 31.114038 | 5800.000 | 0.00536448926 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 14.301643 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 25.287653 | 1300.000 | 0.0194520404 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 12.265265 | 56448307.500 | 2.17283130e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 12.647856 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 27.977276 | 9238493.902 | 0.00000302833731 | DERIVED_RECONCILIATION |
| MIMAS | 15.777750 | 202139.149 | 0.0000780539059 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 13.127295 | 14960262.236 | 8.77477573e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 30.908218 | 870662.182 | 0.0000354996675 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 28.206616 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 27.982660 | 164522.446 | 0.000170084148 | DERIVED_RECONCILIATION |
| PATROCLUS | 20.059923 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 25.440967 | 2413018.573 | 0.0000105432121 | DERIVED_RECONCILIATION |
| PHOEBE | 13.896010 | 101069.575 | 0.000137489551 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 18.998697 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 26.995701 | 240000.000 | 0.000112482088 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 14.305528 | 1740642.673 | 0.00000821853226 | DERIVED_RECONCILIATION |
| RYUGU | 26.075246 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 25.833715 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 25.009159 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 15.151117 | 625668.795 | 0.0000242158749 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 25.501606 | 18172854.706 | 0.00000140328013 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 23.889983 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 24.829463 | 1143694.163 | 0.0000217098796 | DERIVED_RECONCILIATION |
| WILD2 | 23.758985 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 195.082 | 2255775.305 | 0.0000864810848 | 2255775.305 |
| Ceres | 13.439 | 7729118.998 | 0.00000173869950 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 67.547 | 22635003.240 | 0.00000298418549 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 61.808 | 60290264.446 | 0.00000102517230 | 60290264.446 |
| Mercury | 27.977 | 9238493.902 | 0.00000302833731 | 9238493.902 |
| Moon | 13.127 | 14960262.236 | 8.77477573e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 137.750 | 24069755.089 | 0.00000572294258 | 31269120.084 |
| Unmatched catalog bodies | 519.758 | — | — | — |
| Uranus | 81.743 | 3726584.253 | 0.0000219350915 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 598.472831, matched canon 177401192.978, ratio 0.00000337355584.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
