# E_service_multiplier_double — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run E; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 60897905ba09f3048af1267152246bc15e26f2ea0e7a3aaf00599960a8b972f7.

## Settings and formulas

- service_multiplier: 1.0 (Placeholder: one service job for every two base jobs.)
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

Residents at 2040, 2100, 2226: 241.369, 950.576, 290.890. Peak 1029.964 in 2088.
Occupied settlements in 2226: 31 (AMUN, APOPHIS, ARIEL, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DINKINESH, ENCELADUS, EROS, EUROPA, HARTLEY2, HYGIEA, IAPETUS, IO, JUNO, LEUCUS, MARS, MATHILDE, MIMAS, MOON, OBERON, PATROCLUS, PHOEBE, POLYMELE, RHEA, TETHYS, THEMIS, TITANIA). Ever founded: 31. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 936.000000; returns 1493.547393; births 1897.925199; deaths 1049.487533; exact stock residual 0E-18.
Total required imports 118444.271 tonnes; in 2226, 290.890 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 2864; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 2 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 8.081579 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.077740 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 33.511160 | 975742.101 | 0.0000343442797 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 10.464965 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 7.995433 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 7.098252 | 12555305.376 | 5.65358797e-7 | DERIVED_RECONCILIATION |
| CERES | 7.325868 | 7729118.998 | 9.47827049e-7 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 7.074772 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.984727 | 600.000 | 0.00664121137 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 0.000000 | 1428938.373 | 0 | DERIVED_RECONCILIATION |
| DIDYMOS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.985119 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 0.000000 | 1203209.221 | 0 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 7.717640 | 1061603.595 | 0.00000726979472 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 6.894610 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 7.263818 | 1894102.292 | 0.00000383496603 | DERIVED_RECONCILIATION |
| EURYBATES | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 0.000000 | 7869113.842 | 0 | DERIVED_RECONCILIATION |
| GASPRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 7.117164 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 7.296217 | 693658.696 | 0.0000105184535 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 7.362707 | 962567.377 | 0.00000764903029 | DERIVED_RECONCILIATION |
| IDA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 0.000000 | 900.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 8.985033 | 316481.729 | 0.0000283903684 | DERIVED_RECONCILIATION |
| ITOKAWA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 7.094078 | 1100.000 | 0.00644916222 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 0.000000 | 5800.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 7.844769 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 0.000000 | 1300.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 6.870742 | 56448307.500 | 1.21717411e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 7.378378 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 0.000000 | 9238493.902 | 0 | DERIVED_RECONCILIATION |
| MIMAS | 9.018944 | 202139.149 | 0.0000446175022 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 6.852403 | 14960262.236 | 4.58040332e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 19.235605 | 870662.182 | 0.0000220930753 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 0.000000 | 164522.446 | 0 | DERIVED_RECONCILIATION |
| PATROCLUS | 11.399296 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 0.000000 | 2413018.573 | 0 | DERIVED_RECONCILIATION |
| PHOEBE | 7.490910 | 101069.575 | 0.0000741163737 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 9.583195 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 0.000000 | 240000.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 8.171296 | 1740642.673 | 0.00000469441352 | DERIVED_RECONCILIATION |
| RYUGU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 8.085977 | 625668.795 | 0.0000129237341 | DERIVED_RECONCILIATION |
| THEMIS | 4.273444 | 4200.000 | 0.00101748658 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 0.000000 | 18172854.706 | 0 | DERIVED_RECONCILIATION |
| TITANIA | 30.354430 | 1357282.281 | 0.0000223641245 | DERIVED_RECONCILIATION |
| TOUTATIS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 0.000000 | 1143694.163 | 0 | DERIVED_RECONCILIATION |
| WILD2 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 22.648 | 2255775.305 | 0.0000100402135 | 2255775.305 |
| Ceres | 7.326 | 7729118.998 | 9.47827049e-7 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 23.347 | 22635003.240 | 0.00000103146012 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 6.871 | 60290264.446 | 1.13961050e-7 | 60290264.446 |
| Mercury | 0.000 | 9238493.902 | 0 | 9238493.902 |
| Moon | 6.852 | 14960262.236 | 4.58040332e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 47.847 | 24069755.089 | 0.00000198786714 | 31269120.084 |
| Unmatched catalog bodies | 92.897 | — | — | — |
| Uranus | 83.101 | 3726584.253 | 0.0000222995615 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 197.993252, matched canon 177401192.978, ratio 0.00000111607622.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
