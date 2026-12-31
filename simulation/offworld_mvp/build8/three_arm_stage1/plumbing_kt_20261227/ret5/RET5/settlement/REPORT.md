# RET5 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run RET5; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 3f896523b991427fe43a92c963cb20e2e2046f552f226dd9fb3dd4301ca3aaf5.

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

Residents at 2040, 2100, 2226: 241.342, 2721.427, 1718.083. Peak 2721.427 in 2100.
Occupied settlements in 2226: 56 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PALLAS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 56. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2154.000000; returns 4213.975835; births 7078.087042; deaths 3300.028388; exact stock residual 0E-18.
Total required imports 392534.566 tonnes; in 2226, 1718.083 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 10915; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 48.902537 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 17.949142 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 50.834748 | 975742.101 | 0.0000520985499 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 17.336095 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 41.395079 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 22.133401 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 14.960441 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 13.609959 | 12555305.376 | 0.00000108400066 | DERIVED_RECONCILIATION |
| CERES | 45.128428 | 7729118.998 | 0.00000583875443 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 13.830289 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 14.161174 | 600.000 | 0.0236019563 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 16.326697 | 1428938.373 | 0.0000114257529 | DERIVED_RECONCILIATION |
| DIDYMOS | 16.633060 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 50.797905 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 17.564990 | 1203209.221 | 0.0000145984502 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 16.716688 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 14.995361 | 1061603.595 | 0.0000141251984 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 13.542672 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 13.872731 | 1894102.292 | 0.00000732417223 | DERIVED_RECONCILIATION |
| EURYBATES | 43.759553 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 41.492412 | 7869113.842 | 0.00000527281890 | DERIVED_RECONCILIATION |
| GASPRA | 16.537419 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 13.465586 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 13.847263 | 693658.696 | 0.0000199626455 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 46.037551 | 962567.377 | 0.0000478278737 | DERIVED_RECONCILIATION |
| IDA | 93.740540 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 45.050929 | 900.000 | 0.0500565873 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 63.477478 | 316481.729 | 0.000200572330 | DERIVED_RECONCILIATION |
| ITOKAWA | 16.702451 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 13.500330 | 1100.000 | 0.0122730273 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 20.598345 | 5800.000 | 0.00355143880 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 73.639473 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 42.324126 | 1300.000 | 0.0325570199 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 12.930697 | 56448307.500 | 2.29071467e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 14.031812 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 83.116264 | 9238493.902 | 0.00000899673314 | DERIVED_RECONCILIATION |
| MIMAS | 18.009650 | 202139.149 | 0.0000890953074 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 13.500195 | 14960262.236 | 9.02403604e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 30.908218 | 870662.182 | 0.0000354996675 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 95.497913 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 20.131774 | 164522.446 | 0.000122364909 | DERIVED_RECONCILIATION |
| PATROCLUS | 25.452037 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 16.519185 | 2413018.573 | 0.00000684585909 | DERIVED_RECONCILIATION |
| PHOEBE | 14.523393 | 101069.575 | 0.000143696984 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 20.155580 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 18.719384 | 240000.000 | 0.0000779974350 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 48.118053 | 1740642.673 | 0.0000276438434 | DERIVED_RECONCILIATION |
| RYUGU | 93.421922 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 45.005075 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 43.390080 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 15.998722 | 625668.795 | 0.0000255705927 | DERIVED_RECONCILIATION |
| THEMIS | 15.787528 | 4200.000 | 0.00375893521 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 17.055940 | 18172854.706 | 9.38539401e-7 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 16.806916 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 17.434486 | 1143694.163 | 0.0000152440110 | DERIVED_RECONCILIATION |
| WILD2 | 16.703142 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 221.555 | 2255775.305 | 0.0000982169360 | 2255775.305 |
| Ceres | 45.128 | 7729118.998 | 0.00000583875443 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 132.453 | 22635003.240 | 0.00000585167051 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 45.777 | 60290264.446 | 7.59269824e-7 | 60290264.446 |
| Mercury | 83.116 | 9238493.902 | 0.00000899673314 | 9238493.902 |
| Moon | 13.500 | 14960262.236 | 9.02403604e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 192.304 | 24069755.089 | 0.00000798943154 | 31269120.084 |
| Unmatched catalog bodies | 902.507 | — | — | — |
| Uranus | 81.743 | 3726584.253 | 0.0000219350915 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 815.576012, matched canon 177401192.978, ratio 0.00000459735359.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
