# E_service_multiplier_half — settlement layer V1

World: BUILD7-PERMANENT-RUNTIME-20261009-A. Step 4 run E; no re-simulation or economic feedback.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1; run identity: c2c9a27468a15dbebfb73b917df34cdd63d77dd21893600be35f1b82993df48f.

## Settings and formulas

- service_multiplier: 0.25 (Placeholder: one service job for every two base jobs.)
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

Residents at 2040, 2100, 2226: 240.542, 807.431, 257.358. Peak 887.164 in 2088.
Occupied settlements in 2226: 31 (AMUN, APOPHIS, ARIEL, BORRELLY, BRAILLE, CALLISTO, CERES, COMET_67P, DAVIDA, DINKINESH, ENCELADUS, EROS, EUROPA, HARTLEY2, HYGIEA, IAPETUS, IO, JUNO, LEUCUS, MARS, MATHILDE, MIMAS, MOON, OBERON, PATROCLUS, PHOEBE, POLYMELE, RHEA, TETHYS, THEMIS, TITANIA). Ever founded: 31. Fractional resident stocks retained even below occupancy definition.
Earth founder outflow 936.000000; returns 1470.093170; births 1712.174545; deaths 920.723582; exact stock residual 0E-18.
Total required imports 104584.565 tonnes; in 2226, 257.358 tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.
Source traces checked 2864; derived body-year cells 18090; missing traces 0. Hidden-field test: 2 clean accepted, 2 injected rejected.

## 2226 canon comparison (biological residents, never tuned)

Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.

| Body | Model residents | Canon residents | Model/canon | Note |
|---|---:|---:|---:|---|
| AMUN | 7.163573 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| APOPHIS | 4.973266 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ARIEL | 26.733364 | 975742.101 | 0.0000273979818 | DERIVED_RECONCILIATION |
| ARROKOTH | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ASTEROID_6178 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ATLAS3I | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BENNU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORISOV | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BORRELLY | 9.026575 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| BRAILLE | 7.037488 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| CALLISTO | 6.320636 | 12555305.376 | 5.03423531e-7 | DERIVED_RECONCILIATION |
| CERES | 6.487970 | 7729118.998 | 8.39419072e-7 | DERIVED_RECONCILIATION |
| CHARON | 0.000000 | 342840.099 | 0 | Pluto–Charon network separately retained. |
| CHIRON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_67P | 6.309789 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| COMET_HALLEY | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DACTYL | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DAVIDA | 3.941122 | 600.000 | 0.00656853665 | EXPLICIT_DERIVED_SMALL_BODY |
| DEIMOS | 0.000000 | 1428938.373 | 0 | DERIVED_RECONCILIATION |
| DIDYMOS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DINKINESH | 3.941793 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| DIONE | 0.000000 | 1203209.221 | 0 | DERIVED_RECONCILIATION |
| DONALDJOHANSON | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| ENCELADUS | 6.793715 | 1061603.595 | 0.00000639948391 | DERIVED_RECONCILIATION |
| ERIS | 0.000000 | 111718.584 | 0 | DERIVED_RECONCILIATION |
| EROS | 6.155844 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| EUROPA | 6.448085 | 1894102.292 | 0.00000340429585 | DERIVED_RECONCILIATION |
| EURYBATES | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GANYMEDE | 0.000000 | 7869113.842 | 0 | DERIVED_RECONCILIATION |
| GASPRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| GONGGONG | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| HARTLEY2 | 6.342582 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HAUMEA | 0.000000 | 198610.816 | 0 | DERIVED_RECONCILIATION |
| HYDRA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| HYGIEA | 6.488175 | 693658.696 | 0.00000935355489 | DERIVED_RECONCILIATION |
| HYPERION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IAPETUS | 6.516110 | 962567.377 | 0.00000676951087 | DERIVED_RECONCILIATION |
| IDA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| INTERAMNIA | 0.000000 | 900.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| IO | 7.904567 | 316481.729 | 0.0000249763769 | DERIVED_RECONCILIATION |
| ITOKAWA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| IXION | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| JUNO | 6.310081 | 1100.000 | 0.00573643743 | EXPLICIT_DERIVED_SMALL_BODY |
| KERBEROS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| KLEOPATRA | 0.000000 | 5800.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| LEUCUS | 6.948625 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| LUTETIA | 0.000000 | 1300.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| MAKEMAKE | 0.000000 | 132998.314 | 0 | DERIVED_RECONCILIATION |
| MARS | 6.137316 | 56448307.500 | 1.08724540e-7 | DERIVED_RECONCILIATION |
| MATHILDE | 6.543600 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| MERCURY | 0.000000 | 9238493.902 | 0 | DERIVED_RECONCILIATION |
| MIMAS | 7.889932 | 202139.149 | 0.0000390321811 | DERIVED_RECONCILIATION |
| MIRANDA | 0.000000 | 162623.683 | 0 | DERIVED_RECONCILIATION |
| MOON | 6.123071 | 14960262.236 | 4.09288985e-7 | DERIVED_RECONCILIATION |
| MS4 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| NEREID | 0.000000 | 78970.074 | 0 | DERIVED_RECONCILIATION |
| NIX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OBERON | 15.374026 | 870662.182 | 0.0000176578548 | DERIVED_RECONCILIATION |
| ORCUS | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| ORUS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| OUMUAMUA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PALLAS | 0.000000 | 164522.446 | 0 | DERIVED_RECONCILIATION |
| PATROCLUS | 9.637565 | — | — | Canon Patroclus–Menoetius joint figure; no independent allocation. |
| PHOBOS | 0.000000 | 2413018.573 | 0 | DERIVED_RECONCILIATION |
| PHOEBE | 6.613761 | 101069.575 | 0.0000654377061 | DERIVED_RECONCILIATION |
| PLUTO | 0.000000 | 806265.336 | 0 | Pluto–Charon network separately retained. |
| POLYMELE | 8.383633 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| PROTEUS | 0.000000 | 177682.668 | 0 | DERIVED_RECONCILIATION |
| PSYCHE | 0.000000 | 240000.000 | 0 | EXPLICIT_DERIVED_SMALL_BODY |
| QUAOAR | 0.000000 | — | — | Quaoar–Orcus–Gonggong network only; no independent allocation. |
| RHEA | 7.214374 | 1740642.673 | 0.00000414466094 | DERIVED_RECONCILIATION |
| RYUGU | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SALACIA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SEDNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SELAM | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STEINS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| STYX | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| SWIFTTUTTLE | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TEMPEL1 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TETHYS | 7.123333 | 625668.795 | 0.0000113851502 | DERIVED_RECONCILIATION |
| THEMIS | 4.226481 | 4200.000 | 0.00100630503 | EXPLICIT_DERIVED_SMALL_BODY |
| TITAN | 0.000000 | 18172854.706 | 0 | DERIVED_RECONCILIATION |
| TITANIA | 30.247341 | 1357282.281 | 0.0000222852252 | DERIVED_RECONCILIATION |
| TOUTATIS | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| TRITON | 0.000000 | 4368585.112 | 0 | DERIVED_RECONCILIATION |
| UMBRIEL | 0.000000 | 360274.006 | 0 | DERIVED_RECONCILIATION |
| VARUNA | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |
| VENUS | 0.000000 | 26278264.506 | 0 | AUTHORITATIVE_DERIVED_PARTITION;DERIVED_RECONCILIATION |
| VESTA | 0.000000 | 1143694.163 | 0 | DERIVED_RECONCILIATION |
| WILD2 | 0.000000 | — | — | NO_INDEPENDENT_CANON_FIGURE |

| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |
|---|---:|---:|---:|---:|
| Belt Majors | 20.966 | 2255775.305 | 0.00000929430291 | 2255775.305 |
| Ceres | 6.488 | 7729118.998 | 8.39419072e-7 | 7729118.998 |
| Earth | — | — | — | 8312538895.186 |
| Earth Orbit | — | — | — | 64735591.263 |
| Heliocentric | — | — | — | 206037.610 |
| Jupiter | 20.673 | 22635003.240 | 9.13332660e-7 | 24183718.018 |
| Kuiper | 0.000 | 1592433.149 | 0 | 3216464.063 |
| Mars | 6.137 | 60290264.446 | 1.01796141e-7 | 60290264.446 |
| Mercury | 0.000 | 9238493.902 | 0 | 9238493.902 |
| Moon | 6.123 | 14960262.236 | 4.09288985e-7 | 14960262.236 |
| Neptune | 0.000 | 4625237.854 | 0 | 6842252.283 |
| Oort | — | — | — | 242.374 |
| Saturn | 42.151 | 24069755.089 | 0.00000175121123 | 31269120.084 |
| Unmatched catalog bodies | 82.464 | — | — | — |
| Uranus | 72.355 | 3726584.253 | 0.0000194158315 | 8080099.671 |
| Venus | 0.000 | 26278264.506 | 0 | 26278264.506 |

Matched body count: 42. Matched model 174.893461, matched canon 177401192.978, ratio 9.85864062e-7.
Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED.
