# E_base_birth_rate_double — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run E; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 19274d92187ec4d8cb63ec3a26f7407241a226661686fa021ec15361c627b12c.

## Settings and formulas

- service_multiplier: 0.5 (Placeholder: one service job for every two base jobs.)
- founding_residents_per_base_job: 1.5 (Placeholder: workers and some dependants; no measured founder population.)
- housing_capacity_per_capital: 100 (Placeholder: 100 residents per model currency committed; Step 4 Ceres capital 0.8973420490819302 gives about 90 capacity. This includes operating float, not measured housing.)
- base_birth_rate: 0.04 (Illustrative young-settlement demographic, 0.02 births per resident-year at negligible density.)
- base_death_rate: 0.008 (Illustrative young-settlement demographic, 0.008 deaths per resident-year at negligible density.)
- birth_crowding_slope: 1.0 (Dimensionless placeholder: halves births per resident-year at capacity.)
- death_crowding_slope: 0.004 (Placeholder 0.004 deaths per resident-year maximum additive crowding effect, half at capacity.)
- leaving_share: 0.02 (Illustrative share of expected residents in excess of total jobs leaving per year.)
- required_import_tonnes_per_person_year: 1 (Illustrative 1 tonne/person-year food and goods, requirements only; no deliveries or binding rule.)
- Inherited: {'staff_per_capacity': '4', 'resident_jobs_threshold': '18', 'resident_consecutive_years': 3, 'operating_interval': 'Commissioning to last sale inclusive, unchanged Step 3 rule'}.
- Initial stock 0; occupied threshold 1; annual flow precision 18 decimal places.
- Density x = pre-demographic residents / commissioned housing capacity, dimensionless. Births/resident/year = 0.04 / (1 + 1.0 × x). Deaths/resident/year = 0.008 + 0.004 × x / (1 + x).
- Births equal deaths at x = 8/3 (266.666667% of capacity), before departures. Both flows use the same pre-demographic stock including founders. Carrying capacity is nominal; no clamp.

## Result

Residents at 2040, 2100, 2226: 244.812, 1450.499, 1493.093. Peak 1493.093 in 2226.
Occupied settlements in 2226: 31 (AMUN, APOPHIS, ARIEL, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DINKINESH, ENCELADUS, EROS, EUROPA, HARTLEY2, HYGIEA, IAPETUS, IO, JUNO, LEUCUS, MARS, MATHILDE, MIMAS, MOON, OBERON, PATROCLUS, PHOEBE, POLYMELE, RHEA, TETHYS, THEMIS, TITANIA). Ever founded: 31. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 936.000000; returns 4209.951694; births 7004.118976; deaths 2237.074586; exact stock residual 0E-18.
Total required imports 245347.633 tonnes; in 2226, 1493.093 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 2864; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 2 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 36.418515 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 30.940760 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 141.249180 | 975742.101 | 0.000144760772 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 50.774950 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 39.890371 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 34.843910 | 12555305.376 | 0.00000277523397 | DERIVED_RECONCILIATION |
| CERES | 37.261232 | 7729118.998 | 0.00000482088999 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 34.139930 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 30.061233 | 600.000 | 0.0501020542 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 0.000000 | 1428938.373 | 0 | DERIVED_RECONCILIATION |
| DIDYMOS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 29.489716 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 0.000000 | 1203209.221 | 0 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 40.027949 | 1061603.595 | 0.0000377051747 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 33.740482 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 36.182710 | 1894102.292 | 0.0000191028277 | DERIVED_RECONCILIATION |
| EURYBATES | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 0.000000 | 7869113.842 | 0 | DERIVED_RECONCILIATION |
| GASPRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 34.471820 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 35.355383 | 693658.696 | 0.0000509694224 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 37.572747 | 962567.377 | 0.0000390338883 | DERIVED_RECONCILIATION |
| IDA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 0.000000 | 900.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 39.497861 | 316481.729 | 0.000124802973 | DERIVED_RECONCILIATION |
| ITOKAWA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 35.340610 | 1100.000 | 0.0321278275 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 0.000000 | 5800.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 36.884178 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 0.000000 | 1300.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 33.552177 | 56448307.500 | 5.94387660e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 36.562983 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 0.000000 | 9238493.902 | 0 | DERIVED_RECONCILIATION |
| MIMAS | 42.370942 | 202139.149 | 0.000209612744 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 33.407948 | 14960262.236 | 0.00000223311249 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 260.043516 | 870662.182 | 0.000298673265 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 0.000000 | 164522.446 | 0 | DERIVED_RECONCILIATION |
| PATROCLUS | 74.054061 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 0.000000 | 2413018.573 | 0 | DERIVED_RECONCILIATION |
| PHOEBE | 38.670638 | 101069.575 | 0.000382614036 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 41.940091 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 0.000000 | 240000.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 38.249068 | 1740642.673 | 0.0000219741068 | DERIVED_RECONCILIATION |
| RYUGU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 39.391768 | 625668.795 | 0.0000629594569 | DERIVED_RECONCILIATION |
| THEMIS | 29.775172 | 4200.000 | 0.00708932658 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 0.000000 | 18172854.706 | 0 | DERIVED_RECONCILIATION |
| TITANIA | 30.930792 | 1357282.281 | 0.0000227887690 | DERIVED_RECONCILIATION |
| TOUTATIS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 0.000000 | 1143694.163 | 0 | DERIVED_RECONCILIATION |
| WILD2 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 130.532 | 2255775.305 | 0.0000578658686 | 2255775.305 |
| Ceres | 37.261 | 7729118.998 | 0.00000482088999 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 110.524 | 22635003.240 | 0.00000488290102 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 33.552 | 60290264.446 | 5.56510702e-7 | 60290264.446 |
| Mercury | 0.000 | 9238493.902 | 0 | 9238493.902 |
| Moon | 33.408 | 14960262.236 | 0.00000223311249 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 236.283 | 24069755.089 | 0.00000981659808 | 31269120.084 |
| Unmatched catalog bodies | 479.308 | — | — | — |
| Uranus | 432.223 | 3726584.253 | 0.000115983823 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 1013.784837, matched canon 177401192.978, ratio 0.00000571464498.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
