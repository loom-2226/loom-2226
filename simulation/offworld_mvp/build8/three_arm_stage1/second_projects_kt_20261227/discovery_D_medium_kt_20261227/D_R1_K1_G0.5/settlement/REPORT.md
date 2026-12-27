# D_R1_K1_G0.5 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run D_R1_K1_G0.5; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: cff8b9be98c7be9286636315ce39d621a27e628a2f5556d9de66152b1cea9e00.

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

Residents at 2040, 2100, 2226: 241.342, 2307.835, 710.494. Peak 2390.523 in 2087.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 3885.165786; births 4721.861644; deaths 2280.201591; exact stock residual 0E-18.
Total required imports 267270.988 tonnes; in 2226, 710.494 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 4621; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 10.326449 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.113504 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 33.144189 | 975742.101 | 0.0000339681856 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 15.603017 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 15.577578 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 12.423462 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 9.871206 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 8.965008 | 12555305.376 | 7.14041408e-7 | DERIVED_RECONCILIATION |
| CERES | 9.330811 | 7729118.998 | 0.00000120722826 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 8.897764 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 14.283607 | 1428938.373 | 0.00000999595700 | DERIVED_RECONCILIATION |
| DIDYMOS | 14.647391 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 15.911664 | 1203209.221 | 0.0000132243532 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 14.753086 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 9.816749 | 1061603.595 | 0.00000924709449 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 8.707184 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 8.812982 | 1894102.292 | 0.00000465285419 | DERIVED_RECONCILIATION |
| EURYBATES | 16.017881 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 15.524676 | 7869113.842 | 0.00000197286205 | DERIVED_RECONCILIATION |
| GASPRA | 14.583414 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 8.665812 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 8.897821 | 693658.696 | 0.0000128273760 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 9.436254 | 962567.377 | 0.00000980321391 | DERIVED_RECONCILIATION |
| IDA | 18.133067 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 15.726478 | 900.000 | 0.0174738642 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 11.328655 | 316481.729 | 0.0000357956051 | DERIVED_RECONCILIATION |
| ITOKAWA | 15.014678 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 8.671458 | 1100.000 | 0.00788314321 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 18.554657 | 5800.000 | 0.00319907887 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 10.048072 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 15.417098 | 1300.000 | 0.0118593062 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 8.412916 | 56448307.500 | 1.49037516e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 8.923384 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 16.542435 | 9238493.902 | 0.00000179059871 | DERIVED_RECONCILIATION |
| MIMAS | 10.323683 | 202139.149 | 0.0000510721600 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 8.673426 | 14960262.236 | 5.79764325e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 17.488687 | 870662.182 | 0.0000200866511 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 16.858903 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 16.825747 | 164522.446 | 0.000102270223 | DERIVED_RECONCILIATION |
| PATROCLUS | 10.933152 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 14.789407 | 2413018.573 | 0.00000612900685 | DERIVED_RECONCILIATION |
| PHOEBE | 9.535052 | 101069.575 | 0.0000943414657 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 12.887622 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 16.627631 | 240000.000 | 0.0000692817958 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 10.225231 | 1740642.673 | 0.00000587440001 | DERIVED_RECONCILIATION |
| RYUGU | 15.255206 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 15.475309 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 15.483675 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 10.374831 | 625668.795 | 0.0000165819863 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 15.419728 | 18172854.706 | 8.48503318e-7 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 14.810834 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 15.411669 | 1143694.163 | 0.0000134753415 | DERIVED_RECONCILIATION |
| WILD2 | 14.738314 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 124.423 | 2255775.305 | 0.0000551575769 | 2255775.305 |
| Ceres | 9.331 | 7729118.998 | 0.00000120722826 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 44.631 | 22635003.240 | 0.00000197178327 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 37.486 | 60290264.446 | 6.21757588e-7 | 60290264.446 |
| Mercury | 16.542 | 9238493.902 | 0.00000179059871 | 9238493.902 |
| Moon | 8.673 | 14960262.236 | 5.79764325e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 91.043 | 24069755.089 | 0.00000378247269 | 31269120.084 |
| Unmatched catalog bodies | 327.731 | — | — | — |
| Uranus | 50.633 | 3726584.253 | 0.0000135869399 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 382.763090, matched canon 177401192.978, ratio 0.00000215761283.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
