# E_R1_K1_G0 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run E_R1_K1_G0; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 937bb263d71bdc547f1134513ea90911f323f12a835323423264e748374cdfb3.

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

Residents at 2040, 2100, 2226: 241.342, 1915.616, 590.699. Peak 2193.041 in 2083.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 3668.564672; births 4079.821426; deaths 1974.558227; exact stock residual 0E-18.
Total required imports 230980.241 tonnes; in 2226, 590.699 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 3302; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 11.530370 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.113504 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 32.258514 | 975742.101 | 0.0000330604921 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 10.964130 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 10.945841 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 11.866635 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 10.040518 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 8.436682 | 12555305.376 | 6.71961538e-7 | DERIVED_RECONCILIATION |
| CERES | 9.387102 | 7729118.998 | 0.00000121451129 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 8.372205 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 10.275846 | 1428938.373 | 0.00000719124497 | DERIVED_RECONCILIATION |
| DIDYMOS | 10.404882 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 11.120680 | 1203209.221 | 0.00000924251549 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 10.481422 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 9.799036 | 1061603.595 | 0.00000923041004 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 8.194320 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 8.505490 | 1894102.292 | 0.00000449051232 | DERIVED_RECONCILIATION |
| EURYBATES | 11.101851 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 10.966313 | 7869113.842 | 0.00000139358930 | DERIVED_RECONCILIATION |
| GASPRA | 10.360970 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 8.258330 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 8.505570 | 693658.696 | 0.0000122618949 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 9.496095 | 962567.377 | 0.00000986538235 | DERIVED_RECONCILIATION |
| IDA | 12.682320 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 10.979908 | 900.000 | 0.0121998975 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 12.544195 | 316481.729 | 0.0000396363951 | DERIVED_RECONCILIATION |
| ITOKAWA | 10.553267 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 8.289838 | 1100.000 | 0.00753621607 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 12.828341 | 5800.000 | 0.00221178298 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 10.110920 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 10.758759 | 1300.000 | 0.00827596828 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 8.045286 | 56448307.500 | 1.42524846e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 8.611154 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 22.944348 | 9238493.902 | 0.00000248355937 | DERIVED_RECONCILIATION |
| MIMAS | 9.969303 | 202139.149 | 0.0000493190112 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 8.163285 | 14960262.236 | 5.45664554e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 17.026772 | 870662.182 | 0.0000195561179 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 11.761191 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 11.328687 | 164522.446 | 0.0000688580011 | DERIVED_RECONCILIATION |
| PATROCLUS | 10.673964 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 10.452358 | 2413018.573 | 0.00000433165254 | DERIVED_RECONCILIATION |
| PHOEBE | 8.027627 | 101069.575 | 0.0000794267400 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 10.961649 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 11.842757 | 240000.000 | 0.0000493448218 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 9.607371 | 1740642.673 | 0.00000551943923 | DERIVED_RECONCILIATION |
| RYUGU | 10.712541 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 10.802548 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 10.893547 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 8.675518 | 625668.795 | 0.0000138659919 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 10.855807 | 18172854.706 | 5.97363854e-7 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 10.520780 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 10.945700 | 1143694.163 | 0.00000957047777 | DERIVED_RECONCILIATION |
| WILD2 | 10.470724 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 93.770 | 2255775.305 | 0.0000415689007 | 2255775.305 |
| Ceres | 9.387 | 7729118.998 | 0.00000121451129 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 40.453 | 22635003.240 | 0.00000178717358 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 28.773 | 60290264.446 | 4.77249362e-7 | 60290264.446 |
| Mercury | 22.944 | 9238493.902 | 0.00000248355937 | 9238493.902 |
| Moon | 8.163 | 14960262.236 | 5.45664554e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 77.551 | 24069755.089 | 0.00000322194544 | 31269120.084 |
| Unmatched catalog bodies | 260.371 | — | — | — |
| Uranus | 49.285 | 3726584.253 | 0.0000132253246 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 330.327729, matched canon 177401192.978, ratio 0.00000186203781.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
