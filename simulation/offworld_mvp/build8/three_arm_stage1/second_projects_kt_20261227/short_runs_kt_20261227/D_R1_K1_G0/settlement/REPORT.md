# D_R1_K1_G0 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run D_R1_K1_G0; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 350ff80a92ec23621d55f4ce22d735dd134a297f3a55c24802acb63587880197.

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

Residents at 2040, 2100, 2226: 241.342, 1004.946, 301.142. Peak 1276.939 in 2074.
Occupied settlements in 2226: 40 (AMUN, APOPHIS, ARIEL, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IO, JUNO, LEUCUS, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, PATROCLUS, PHOEBE, POLYMELE, PSYCHE, RHEA, TETHYS, THEMIS, TOUTATIS, VESTA, WILD2). Ever founded: 40. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 1350.000000; returns 2191.857121; births 2273.296764; deaths 1130.297495; exact stock residual 0E-18.
Total required imports 131030.879 tonnes; in 2226, 301.142 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 1822; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 8.563257 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.113504 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 22.377421 | 975742.101 | 0.0000229337450 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 7.856337 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 7.504690 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 5.058808 | 12555305.376 | 4.02921936e-7 | DERIVED_RECONCILIATION |
| CERES | 6.996457 | 7729118.998 | 9.05207514e-7 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 6.268389 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 7.832470 | 1428938.373 | 0.00000548132135 | DERIVED_RECONCILIATION |
| DIDYMOS | 7.934346 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 0.000000 | 1203209.221 | 0 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 7.998674 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 7.249692 | 1061603.595 | 0.00000682900061 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 6.133004 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 6.371823 | 1894102.292 | 0.00000336403325 | DERIVED_RECONCILIATION |
| EURYBATES | 9.318827 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 0.000000 | 7869113.842 | 0 | DERIVED_RECONCILIATION |
| GASPRA | 7.903825 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 6.264372 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 6.437035 | 693658.696 | 0.00000927982988 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 7.016578 | 962567.377 | 0.00000728944123 | DERIVED_RECONCILIATION |
| IDA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 0.000000 | 900.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 9.228904 | 316481.729 | 0.0000291609381 | DERIVED_RECONCILIATION |
| ITOKAWA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 6.272380 | 1100.000 | 0.00570216357 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 0.000000 | 5800.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 7.538204 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 0.000000 | 1300.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 6.091862 | 56448307.500 | 1.07919310e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 6.452798 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 11.842597 | 9238493.902 | 0.00000128187526 | DERIVED_RECONCILIATION |
| MIMAS | 6.644647 | 202139.149 | 0.0000328716492 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 6.108596 | 14960262.236 | 4.08321432e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 11.851931 | 870662.182 | 0.0000136125486 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 0.000000 | 164522.446 | 0 | DERIVED_RECONCILIATION |
| PATROCLUS | 7.789786 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 0.000000 | 2413018.573 | 0 | DERIVED_RECONCILIATION |
| PHOEBE | 5.285630 | 101069.575 | 0.0000522969482 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 7.262142 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 8.980894 | 240000.000 | 0.0000374203929 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 7.214797 | 1740642.673 | 0.00000414490423 | DERIVED_RECONCILIATION |
| RYUGU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 5.734569 | 625668.795 | 0.00000916550219 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 0.000000 | 18172854.706 | 0 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 8.025294 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 8.356177 | 1143694.163 | 0.00000730630372 | DERIVED_RECONCILIATION |
| WILD2 | 7.989675 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 38.337 | 2255775.305 | 0.0000169950555 | 2255775.305 |
| Ceres | 6.996 | 7729118.998 | 9.05207514e-7 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 20.660 | 22635003.240 | 9.12725080e-7 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 13.924 | 60290264.446 | 2.30954914e-7 | 60290264.446 |
| Mercury | 11.843 | 9238493.902 | 0.00000128187526 | 9238493.902 |
| Moon | 6.109 | 14960262.236 | 4.08321432e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 39.146 | 24069755.089 | 0.00000162635279 | 31269120.084 |
| Unmatched catalog bodies | 129.898 | — | — | — |
| Uranus | 34.229 | 3726584.253 | 0.00000918518125 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 171.243809, matched canon 177401192.978, ratio 9.65291189e-7.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
