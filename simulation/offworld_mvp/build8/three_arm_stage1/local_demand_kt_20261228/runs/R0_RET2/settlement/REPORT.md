# R0_RET2 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run R0_RET2; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: ea5e04ef39ee660397d736feae0c56593e38ef4170592336c7428bafb0e151b3.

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

Residents at 2040, 2100, 2226: 241.342, 2713.979, 1748.477. Peak 2718.421 in 2098.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 4256.481970; births 7183.810043; deaths 3332.851328; exact stock residual 0E-18.
Total required imports 397062.255 tonnes; in 2226, 1748.477 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 11318; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 43.422326 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 17.134837 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 50.834748 | 975742.101 | 0.0000520985499 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 17.176552 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 38.702048 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 21.101759 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 14.319155 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 13.086711 | 12555305.376 | 0.00000104232520 | DERIVED_RECONCILIATION |
| CERES | 40.367222 | 7729118.998 | 0.00000522274555 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 13.470723 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 13.840952 | 600.000 | 0.0230682532 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 16.121218 | 1428938.373 | 0.0000112819550 | DERIVED_RECONCILIATION |
| DIDYMOS | 16.276819 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 43.029936 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 17.317623 | 1203209.221 | 0.0000143928607 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 16.587010 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 14.600768 | 1061603.595 | 0.0000137535025 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 42.973253 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 13.342417 | 1894102.292 | 0.00000704419042 | DERIVED_RECONCILIATION |
| EURYBATES | 17.933750 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 17.309929 | 7869113.842 | 0.00000219973035 | DERIVED_RECONCILIATION |
| GASPRA | 16.409236 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 12.880268 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 13.113144 | 693658.696 | 0.0000189043167 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 79.578066 | 962567.377 | 0.0000826727233 | DERIVED_RECONCILIATION |
| IDA | 110.656765 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 98.398988 | 900.000 | 0.109332209 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 57.869775 | 316481.729 | 0.000182853445 | DERIVED_RECONCILIATION |
| ITOKAWA | 16.557716 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 12.932910 | 1100.000 | 0.0117571909 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 52.160685 | 5800.000 | 0.00899322162 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 90.662109 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 39.444147 | 1300.000 | 0.0303416518 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 35.988484 | 56448307.500 | 6.37547620e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 13.468453 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 93.214555 | 9238493.902 | 0.0000100897999 | DERIVED_RECONCILIATION |
| MIMAS | 17.188771 | 202139.149 | 0.0000850343499 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 41.434856 | 14960262.236 | 0.00000276966109 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 30.908218 | 870662.182 | 0.0000354996675 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 45.657136 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 20.163839 | 164522.446 | 0.000122559805 | DERIVED_RECONCILIATION |
| PATROCLUS | 24.437195 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 16.525417 | 2413018.573 | 0.00000684844156 | DERIVED_RECONCILIATION |
| PHOEBE | 14.149184 | 101069.575 | 0.000139994496 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 19.515496 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 18.562464 | 240000.000 | 0.0000773435996 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 15.307353 | 1740642.673 | 0.00000879408104 | DERIVED_RECONCILIATION |
| RYUGU | 37.962024 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 41.859894 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 40.409598 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 15.228171 | 625668.795 | 0.0000243390293 | DERIVED_RECONCILIATION |
| THEMIS | 15.066811 | 4200.000 | 0.00358733603 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 41.489890 | 18172854.706 | 0.00000228306950 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 16.446442 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 17.305354 | 1143694.163 | 0.0000151311025 | DERIVED_RECONCILIATION |
| WILD2 | 16.573578 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 300.989 | 2255775.305 | 0.000133430530 | 2255775.305 |
| Ceres | 40.367 | 7729118.998 | 0.00000522274555 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 101.609 | 22635003.240 | 0.00000448901334 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 68.635 | 60290264.446 | 0.00000113841131 | 60290264.446 |
| Mercury | 93.215 | 9238493.902 | 0.0000100897999 | 9238493.902 |
| Moon | 41.435 | 14960262.236 | 0.00000276966109 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 214.860 | 24069755.089 | 0.00000892654809 | 31269120.084 |
| Unmatched catalog bodies | 805.624 | — | — | — |
| Uranus | 81.743 | 3726584.253 | 0.0000219350915 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 942.852671, matched canon 177401192.978, ratio 0.00000531480457.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
