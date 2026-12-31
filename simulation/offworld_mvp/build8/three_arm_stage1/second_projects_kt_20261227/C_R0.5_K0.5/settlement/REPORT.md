# C_R0.5_K0.5 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run C_R0.5_K0.5; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 11c605dfa9554c4218755d63c627bf85bcaa383ed607a90c65598d030e36d79b.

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

Residents at 2040, 2100, 2226: 241.342, 2630.339, 1151.795. Peak 2666.001 in 2108.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 4604.712030; births 6634.429023; deaths 3031.921622; exact stock residual 0E-18.
Total required imports 362231.748 tonnes; in 2226, 1151.795 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 11690; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 21.963496 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.064057 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 50.998056 | 975742.101 | 0.0000522659174 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 14.663575 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 25.547242 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 18.416014 | — | — | NO_INDEPENDENT_CANON_FIGURE |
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
| DIDYMOS | 14.124729 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 28.946973 | 1203209.221 | 0.0000240581377 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 27.196789 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 13.959062 | 1061603.595 | 0.0000131490345 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 23.203982 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 11.941690 | 1894102.292 | 0.00000630467017 | DERIVED_RECONCILIATION |
| EURYBATES | 31.687696 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 14.609221 | 7869113.842 | 0.00000185652686 | DERIVED_RECONCILIATION |
| GASPRA | 15.748079 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 10.561167 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 15.035618 | 693658.696 | 0.0000216758159 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 13.694463 | 962567.377 | 0.0000142270179 | DERIVED_RECONCILIATION |
| IDA | 51.549538 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 33.703559 | 900.000 | 0.0374483987 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 23.412720 | 316481.729 | 0.0000739781107 | DERIVED_RECONCILIATION |
| ITOKAWA | 14.389320 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 19.598072 | 1100.000 | 0.0178164294 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 30.984985 | 5800.000 | 0.00534223888 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 15.877408 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 25.260583 | 1300.000 | 0.0194312178 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 10.493211 | 56448307.500 | 1.85890623e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 15.584980 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 44.467607 | 9238493.902 | 0.00000481329614 | DERIVED_RECONCILIATION |
| MIMAS | 14.985762 | 202139.149 | 0.0000741358739 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 19.158581 | 14960262.236 | 0.00000128063139 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 30.908218 | 870662.182 | 0.0000354996675 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 34.970807 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 29.611103 | 164522.446 | 0.000179982145 | DERIVED_RECONCILIATION |
| PATROCLUS | 21.295740 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 14.709655 | 2413018.573 | 0.00000609595585 | DERIVED_RECONCILIATION |
| PHOEBE | 11.111521 | 101069.575 | 0.000109939326 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 17.775507 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 19.143235 | 240000.000 | 0.0000797634788 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 11.725694 | 1740642.673 | 0.00000673641643 | DERIVED_RECONCILIATION |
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
| TITAN | 23.477843 | 18172854.706 | 0.00000129191826 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 18.368828 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 14.933702 | 1143694.163 | 0.0000130574257 | DERIVED_RECONCILIATION |
| WILD2 | 23.031308 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 196.561 | 2255775.305 | 0.0000871369579 | 2255775.305 |
| Ceres | 13.652 | 7729118.998 | 0.00000176631244 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 60.723 | 22635003.240 | 0.00000268268525 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 57.007 | 60290264.446 | 9.45542109e-7 | 60290264.446 |
| Mercury | 44.468 | 9238493.902 | 0.00000481329614 | 9238493.902 |
| Moon | 19.159 | 14960262.236 | 0.00000128063139 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 130.176 | 24069755.089 | 0.00000540827407 | 31269120.084 |
| Unmatched catalog bodies | 548.144 | — | — | — |
| Uranus | 81.906 | 3726584.253 | 0.0000219789138 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 603.651305, matched canon 177401192.978, ratio 0.00000340274659.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
