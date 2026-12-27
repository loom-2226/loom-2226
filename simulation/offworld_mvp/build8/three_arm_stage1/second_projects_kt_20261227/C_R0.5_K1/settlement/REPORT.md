# C_R0.5_K1 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run C_R0.5_K1; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 512ee843b5fbdba535e86bb52e72003f9e8fd914ba591982effd6bfa8b6ce8f3.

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

Residents at 2040, 2100, 2226: 241.342, 2619.541, 1202.760. Peak 2623.712 in 2098.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 4348.465891; births 6325.819041; deaths 2928.593150; exact stock residual 0E-18.
Total required imports 348528.507 tonnes; in 2226, 1202.760 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 9119; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 21.568881 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.064057 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 51.159904 | 975742.101 | 0.0000524317892 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 17.185418 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 38.243378 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 20.405220 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 14.643348 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 13.454066 | 12555305.376 | 0.00000107158411 | DERIVED_RECONCILIATION |
| CERES | 15.115034 | 7729118.998 | 0.00000195559592 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 14.798935 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 15.977597 | 1428938.373 | 0.0000111814461 | DERIVED_RECONCILIATION |
| DIDYMOS | 16.663538 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 17.757157 | 1203209.221 | 0.0000147581625 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 16.364527 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 16.272492 | 1061603.595 | 0.0000153282186 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 15.921121 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 13.144630 | 1894102.292 | 0.00000693976789 | DERIVED_RECONCILIATION |
| EURYBATES | 17.882742 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 17.309929 | 7869113.842 | 0.00000219973035 | DERIVED_RECONCILIATION |
| GASPRA | 16.195645 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 14.131282 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 13.113144 | 693658.696 | 0.0000189043167 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 15.167520 | 962567.377 | 0.0000157573598 | DERIVED_RECONCILIATION |
| IDA | 53.851515 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 43.430436 | 900.000 | 0.0482560396 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 20.039546 | 316481.729 | 0.0000633197568 | DERIVED_RECONCILIATION |
| ITOKAWA | 16.692264 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 12.785246 | 1100.000 | 0.0116229511 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 50.755242 | 5800.000 | 0.00875090374 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 16.101846 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 38.640189 | 1300.000 | 0.0297232225 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 13.301930 | 56448307.500 | 2.35647993e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 13.429199 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 50.411236 | 9238493.902 | 0.00000545665089 | DERIVED_RECONCILIATION |
| MIMAS | 16.645037 | 202139.149 | 0.0000823444519 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 15.691460 | 14960262.236 | 0.00000104887601 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 30.908218 | 870662.182 | 0.0000354996675 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 47.595511 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 20.168771 | 164522.446 | 0.000122589785 | DERIVED_RECONCILIATION |
| PATROCLUS | 23.995285 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 17.303172 | 2413018.573 | 0.00000717075778 | DERIVED_RECONCILIATION |
| PHOEBE | 13.979358 | 101069.575 | 0.000138314208 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 18.385003 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 18.579147 | 240000.000 | 0.0000774131142 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 14.872158 | 1740642.673 | 0.00000854406143 | DERIVED_RECONCILIATION |
| RYUGU | 39.592555 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 43.364102 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 39.326715 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 15.237084 | 625668.795 | 0.0000243532749 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 17.128035 | 18172854.706 | 9.42506589e-7 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 16.446442 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 17.940544 | 1143694.163 | 0.0000156864876 | DERIVED_RECONCILIATION |
| WILD2 | 16.351434 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 223.703 | 2255775.305 | 0.0000991691236 | 2255775.305 |
| Ceres | 15.115 | 7729118.998 | 0.00000195559592 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 63.948 | 22635003.240 | 0.00000282518938 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 46.583 | 60290264.446 | 7.72640491e-7 | 60290264.446 |
| Mercury | 50.411 | 9238493.902 | 0.00000545665089 | 9238493.902 |
| Moon | 15.691 | 14960262.236 | 0.00000104887601 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 127.059 | 24069755.089 | 0.00000527877588 | 31269120.084 |
| Unmatched catalog bodies | 578.181 | — | — | — |
| Uranus | 82.068 | 3726584.253 | 0.0000220223445 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 624.578825, matched canon 177401192.978, ratio 0.00000352071378.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
