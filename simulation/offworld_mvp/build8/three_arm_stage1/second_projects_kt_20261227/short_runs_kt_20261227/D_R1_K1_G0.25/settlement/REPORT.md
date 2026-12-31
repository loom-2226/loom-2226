# D_R1_K1_G0.25 — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run D_R1_K1_G0.25; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: 9bb0f82a37f67be290e7282f582ae2235e87b3a7c646f4d43ce10078289bcf50.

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

Residents at 2040, 2100, 2226: 241.342, 1745.095, 504.296. Peak 2068.942 in 2083.
Occupied settlements in 2226: 55 (AMUN, APOPHIS, ARIEL, ASTEROID_6178, BENNU, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, ENCELADUS, EROS, EUROPA, EURYBATES, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, IAPETUS, IDA, INTERAMNIA, IO, ITOKAWA, JUNO, KLEOPATRA, LEUCUS, LUTETIA, MARS, MATHILDE, MERCURY, MIMAS, MOON, OBERON, ORUS, PATROCLUS, PHOBOS, PHOEBE, POLYMELE, PSYCHE, RHEA, RYUGU, STEINS, TEMPEL1, TETHYS, THEMIS, TITAN, TOUTATIS, VESTA, WILD2). Ever founded: 55. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 2106.000000; returns 3432.689303; births 3635.468056; deaths 1804.482686; exact stock residual 0E-18.
Total required imports 209362.988 tonnes; in 2226, 504.296 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 2745; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 3 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 7.916837 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 5.113504 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 26.079577 | 975742.101 | 0.0000267279406 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 11.068026 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 11.059277 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 10.679617 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 7.585560 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 6.936638 | 12555305.376 | 5.52486576e-7 | DERIVED_RECONCILIATION |
| CERES | 7.135319 | 7729118.998 | 9.23173669e-7 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 6.946736 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.980721 | 600.000 | 0.00663453473 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 10.472896 | 1428938.373 | 0.00000732914462 | DERIVED_RECONCILIATION |
| DIDYMOS | 10.601195 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.981214 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 10.005755 | 1203209.221 | 0.00000831588921 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 10.651548 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 7.463652 | 1061603.595 | 0.00000703054541 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 6.794161 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 6.989430 | 1894102.292 | 0.00000369010186 | DERIVED_RECONCILIATION |
| EURYBATES | 9.948205 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 9.818170 | 7869113.842 | 0.00000124768432 | DERIVED_RECONCILIATION |
| GASPRA | 10.538118 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 6.853668 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 7.052586 | 693658.696 | 0.0000101672272 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 7.149108 | 962567.377 | 0.00000742712512 | DERIVED_RECONCILIATION |
| IDA | 12.782479 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 9.820767 | 900.000 | 0.0109119637 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 8.610233 | 316481.729 | 0.0000272060979 | DERIVED_RECONCILIATION |
| ITOKAWA | 10.662304 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 6.871121 | 1100.000 | 0.00624647359 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 11.529063 | 5800.000 | 0.00198776951 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 7.687128 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 9.599217 | 1300.000 | 0.00738401309 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 6.660576 | 56448307.500 | 1.17994250e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 7.080239 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 10.405008 | 9238493.902 | 0.00000112626666 | DERIVED_RECONCILIATION |
| MIMAS | 8.949982 | 202139.149 | 0.0000442763417 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 6.765671 | 14960262.236 | 4.52242802e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 13.795378 | 870662.182 | 0.0000158446970 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 10.566543 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 0.000000 | 164522.446 | 0 | DERIVED_RECONCILIATION |
| PATROCLUS | 8.870933 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 10.537495 | 2413018.573 | 0.00000436693499 | DERIVED_RECONCILIATION |
| PHOEBE | 7.232045 | 101069.575 | 0.0000715551193 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 9.831612 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 10.570533 | 240000.000 | 0.0000440438894 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 8.010957 | 1740642.673 | 0.00000460229842 | DERIVED_RECONCILIATION |
| RYUGU | 10.872945 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 9.673618 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 9.716228 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 7.886697 | 625668.795 | 0.0000126052265 | DERIVED_RECONCILIATION |
| THEMIS | 4.309820 | 4200.000 | 0.00102614756 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 9.691482 | 18172854.706 | 5.33294442e-7 | DERIVED_RECONCILIATION |
| TITANIA | 0.000000 | 1357282.281 | 0 | DERIVED_RECONCILIATION |
| TOUTATIS | 10.710149 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 11.133821 | 1143694.163 | 0.00000973496385 | DERIVED_RECONCILIATION |
| WILD2 | 10.640502 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 74.868 | 2255775.305 | 0.0000331893204 | 2255775.305 |
| Ceres | 7.135 | 7729118.998 | 9.23173669e-7 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 32.354 | 22635003.240 | 0.00000142939988 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 27.671 | 60290264.446 | 4.58962441e-7 | 60290264.446 |
| Mercury | 10.405 | 9238493.902 | 0.00000112626666 | 9238493.902 |
| Moon | 6.766 | 14960262.236 | 4.52242802e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 66.390 | 24069755.089 | 0.00000275821996 | 31269120.084 |
| Unmatched catalog bodies | 238.832 | — | — | — |
| Uranus | 39.875 | 3726584.253 | 0.0000107001352 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 265.463719, matched canon 177401192.978, ratio 0.00000149640324.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
