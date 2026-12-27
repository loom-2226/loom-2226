# E_R1_K0.5_G0 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run E_R1_K0.5_G0; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: f7d7a19b8158026a6f6d83c2e8eb788a5d008bb80fd45194a418b71d27f860fc.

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

Residents at 2040, 2100, 2226: 241.342, 1982.343, 644.012. Peak 2212.875 in 2077.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 3863.071852; births 4505.668759; deaths 2152.584534; exact stock residual 0E-18.
Total required imports 252966.536 tonnes; in 2226, 644.012 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 4302; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 10.886958 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.113504 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 32.258514 | 975742.101 | 0.0000330604921 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 9.983349 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 16.270253 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 11.058305 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 8.168433 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 7.520052 | 12555305.376 | 5.98954134e-7 | DERIVED_RECONCILIATION |
| CERES | 7.725130 | 7729118.998 | 9.99483951e-7 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 8.617610 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 9.789805 | 1428938.373 | 0.00000685110381 | DERIVED_RECONCILIATION |
| DIDYMOS | 9.887669 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 10.473035 | 1203209.221 | 0.00000870425094 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 10.013461 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 8.842576 | 1061603.595 | 0.00000832945225 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 11.486432 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 8.512392 | 1894102.292 | 0.00000449415654 | DERIVED_RECONCILIATION |
| EURYBATES | 18.761889 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 10.389968 | 7869113.842 | 0.00000132034796 | DERIVED_RECONCILIATION |
| GASPRA | 9.839090 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 8.349551 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 9.329393 | 693658.696 | 0.0000134495435 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 7.747896 | 962567.377 | 0.00000804919867 | DERIVED_RECONCILIATION |
| IDA | 22.137262 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 19.386931 | 900.000 | 0.0215410340 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 9.377222 | 316481.729 | 0.0000296295833 | DERIVED_RECONCILIATION |
| ITOKAWA | 9.607631 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 9.196288 | 1100.000 | 0.00836026137 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 19.968803 | 5800.000 | 0.00344289707 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 9.508768 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 16.316837 | 1300.000 | 0.0125514133 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 7.411370 | 56448307.500 | 1.31294810e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 8.618717 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 24.205505 | 9238493.902 | 0.00000262007049 | DERIVED_RECONCILIATION |
| MIMAS | 9.511700 | 202139.149 | 0.0000470552091 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 11.391609 | 14960262.236 | 7.61457844e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 17.026772 | 870662.182 | 0.0000195561179 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 20.658940 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 11.452286 | 164522.446 | 0.0000696092633 | DERIVED_RECONCILIATION |
| PATROCLUS | 10.793011 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 9.581400 | 2413018.573 | 0.00000397071125 | DERIVED_RECONCILIATION |
| PHOEBE | 7.498725 | 101069.575 | 0.0000741936885 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 11.742334 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 11.295071 | 240000.000 | 0.0000470627962 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 8.430285 | 1740642.673 | 0.00000484320250 | DERIVED_RECONCILIATION |
| RYUGU | 17.449911 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 18.996535 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 10.317363 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 8.100721 | 625668.795 | 0.0000129472985 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 10.280424 | 18172854.706 | 5.65702226e-7 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 9.995626 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 10.453498 | 1143694.163 | 0.00000914011672 | DERIVED_RECONCILIATION |
| WILD2 | 10.003810 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 115.690 | 2255775.305 | 0.0000512859801 | 2255775.305 |
| Ceres | 7.725 | 7729118.998 | 9.99483951e-7 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 35.800 | 22635003.240 | 0.00000158160500 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 26.783 | 60290264.446 | 4.44227193e-7 | 60290264.446 |
| Mercury | 24.206 | 9238493.902 | 0.00000262007049 | 9238493.902 |
| Moon | 11.392 | 14960262.236 | 7.61457844e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 70.885 | 24069755.089 | 0.00000294499722 | 31269120.084 |
| Unmatched catalog bodies | 302.248 | — | — | — |
| Uranus | 49.285 | 3726584.253 | 0.0000132253246 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 341.764750, matched canon 177401192.978, ratio 0.00000192650762.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
