# C_R0_K0.5 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run C_R0_K0.5; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: de00bd7034a21c9089208bd44f731981ae5e62df9ed5c4d840a41c02e782b91a.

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

Residents at 2040, 2100, 2226: 241.342, 2657.272, 1195.459. Peak 2714.409 in 2115.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 4633.668673; births 6770.399219; deaths 3095.271468; exact stock residual 0E-18.
Total required imports 369820.735 tonnes; in 2226, 1195.459 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 11969; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 21.864397 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.064057 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 51.159904 | 975742.101 | 0.0000524317892 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 14.793901 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 25.547242 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 20.423801 | — | — | NO_INDEPENDENT_CANON_FIGURE |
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
| DIDYMOS | 14.377497 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 29.524215 | 1203209.221 | 0.0000245378892 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 27.196789 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 13.959062 | 1061603.595 | 0.0000131490345 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 23.070999 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 11.941690 | 1894102.292 | 0.00000630467017 | DERIVED_RECONCILIATION |
| EURYBATES | 31.687696 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 14.761079 | 7869113.842 | 0.00000187582479 | DERIVED_RECONCILIATION |
| GASPRA | 15.748079 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 10.561167 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 15.035618 | 693658.696 | 0.0000216758159 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 13.875551 | 962567.377 | 0.0000144151479 | DERIVED_RECONCILIATION |
| IDA | 54.322341 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 33.703559 | 900.000 | 0.0374483987 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 22.966872 | 316481.729 | 0.0000725693448 | DERIVED_RECONCILIATION |
| ITOKAWA | 14.553885 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 19.598072 | 1100.000 | 0.0178164294 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 30.452882 | 5800.000 | 0.00525049691 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 15.575937 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 25.260583 | 1300.000 | 0.0194312178 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 11.535855 | 56448307.500 | 2.04361404e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 15.584980 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 44.467607 | 9238493.902 | 0.00000481329614 | DERIVED_RECONCILIATION |
| MIMAS | 20.674502 | 202139.149 | 0.000102278565 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 19.158581 | 14960262.236 | 0.00000128063139 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 30.908218 | 870662.182 | 0.0000354996675 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 33.447648 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 32.431517 | 164522.446 | 0.000197125181 | DERIVED_RECONCILIATION |
| PATROCLUS | 20.958084 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 15.238932 | 2413018.573 | 0.00000631529838 | DERIVED_RECONCILIATION |
| PHOEBE | 11.111521 | 101069.575 | 0.000109939326 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 18.437249 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 30.992593 | 240000.000 | 0.000129135802 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 11.776562 | 1740642.673 | 0.00000676563989 | DERIVED_RECONCILIATION |
| RYUGU | 31.091944 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 33.757291 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 26.638050 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 12.016945 | 625668.795 | 0.0000192065596 | DERIVED_RECONCILIATION |
| THEMIS | 4.269177 | 4200.000 | 0.00101647065 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 27.742394 | 18172854.706 | 0.00000152658426 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 18.368828 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 28.960063 | 1143694.163 | 0.0000253215102 | DERIVED_RECONCILIATION |
| WILD2 | 23.031308 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 224.685 | 2255775.305 | 0.0000996042400 | 2255775.305 |
| Ceres | 13.652 | 7729118.998 | 0.00000176631244 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 60.429 | 22635003.240 | 0.00000266969692 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 58.579 | 60290264.446 | 9.71614676e-7 | 60290264.446 |
| Mercury | 44.468 | 9238493.902 | 0.00000481329614 | 9238493.902 |
| Moon | 19.159 | 14960262.236 | 0.00000128063139 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 140.681 | 24069755.089 | 0.00000584471055 | 31269120.084 |
| Unmatched catalog bodies | 551.740 | — | — | — |
| Uranus | 82.068 | 3726584.253 | 0.0000220223445 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 643.719390, matched canon 177401192.978, ratio 0.00000362860801.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
