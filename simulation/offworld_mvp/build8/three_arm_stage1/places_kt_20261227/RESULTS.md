# PR427 — Step 2: study-derived places and sponsor ownership
TEST_ONLY_NONCANON. Full authored baseline 2026–2226, all 90 catalog bodies and all 20 sponsors.
World: BUILD7-PERMANENT-RUNTIME-20261009-A (scenario UUID a1b3eb6e-567a-5345-8420-05406459b013).

## Live replay
Original 1a037015 scenario, original mission-price bytes, original material table values and order. The world was read in a read-only repeatable-read PostgreSQL transaction; no world was generated, edited or copied. Delivered A1 reviews disclose categorical family findings to their studying sponsor; the existing review standing still gates development. This is a deterministic categorical study projection, not a new noise, geological grade or dominance model. Study view strict allowlist rejects injected fields. The sponsor chooses by (unit sale price − unit opex) × quantity per operation, tie by authored table order. Synthetic quantities remain the existing family-table quantities. Public owner = country, return to treasury, three-year appropriation. Company owner = sponsor, immediate return to existing company budget. No additional appropriations for companies.

| Measure | Step 1 | Step 2 |
|---|---:|---:|
| Projects started / commissioned | 57 / 57 | 56 / 56 |
| Sponsors with commissioned assets | 20 | 20 |
| Bodies with commissioned assets | 57 | 56 |
| First / last commissioning | 2038 / 2139 | 2038 / 2139 |
| Public agency assets | 57 | 29 |
| Company assets | 0 | 27 |
| Total committed | 119.4807108013423935 | 118.6903583173757684 |
| Money returned (owner + financier) | 9.12000 | 9.336000 |

All 90 bodies studied; 72 multiple families; 17 single family; 1 no family: VENUS. No unstudied bodies.
| Family | Bodies where found (overlapping) | Bodies pursued / commissioned |
|---|---:|---:|
| METALS | 36 | 26 |
| ORGANICS | 46 | 3 |
| SILICATES | 52 | 1 |
| VOLATILES | 75 | 26 |

Globally highest-price family (METALS) pursued at 26/56 bodies; highest-price family within the study findings pursued at 56/56. The authored margin ranking is identical to unit-price ranking. Direct company receipts: 108, amount 3.979500. Public owner receipts: 116, amount 4.189500; 116 appropriations exactly three years later, total 4.189500, zero pending. No company appropriation.

## Changes
VENUS removed (study found no family); no body added. 43 retained bodies changed in pursued family, ownership or commissioning year. 13 retained bodies have unchanged pursued family, owner, sponsor/project and commissioning year. No sponsor/project identity changes among retained bodies. Exact per-body old/new fields in checks.json.
- Family (30): APOPHIS, ASTEROID_6178, BENNU, DAVIDA, DEIMOS, DIDYMOS, DINKINESH, DIONE, DONALDJOHANSON, EURYBATES, GANYMEDE, GASPRA, IDA, INTERAMNIA, ITOKAWA, KLEOPATRA, LUTETIA, MERCURY, ORUS, PALLAS, PHOBOS, PSYCHE, RYUGU, STEINS, TEMPEL1, THEMIS, TITAN, TOUTATIS, VESTA, WILD2.
- Owner (27): ARIEL, BORRELLY, BRAILLE, DAVIDA, DEIMOS, DIDYMOS, DIONE, DONALDJOHANSON, EUROPA, GANYMEDE, GASPRA, HARTLEY2, HYGIEA, JUNO, MARS, MATHILDE, MIMAS, OBERON, PALLAS, PATROCLUS, PSYCHE, RHEA, TEMPEL1, TITAN, TOUTATIS, VESTA, WILD2.
- Commissioning earlier (6): BORRELLY 2064→2063; EURYBATES 2040→2038; MERCURY 2041→2040; MIMAS 2056→2055; RHEA 2050→2049; VESTA 2044→2043.
- The other 33 baseline uncommissioned bodies remain uncommissioned (names in checks.json). The asset class remains PRODUCTIVE.

| Body | Study found | Pursued | Owner / sponsor | Commissioned | Project | Start decision |
|---|---|---|---|---:|---|---|
| CERES | ORGANICS, VOLATILES | VOLATILES | STATE:IND / ISRO | 2038 | PORTFOLIO:011_CERES_ISRO | evt-001141 |
| TITAN | METALS, ORGANICS, SILICATES, VOLATILES | METALS | Axiom / Axiom | 2038 | PORTFOLIO:081_TITAN_Axiom | evt-001181 |
| DAVIDA | ORGANICS | ORGANICS | SpaceX / SpaceX | 2038 | PORTFOLIO:017_DAVIDA_SpaceX | evt-001165 |

## Checks and identity
- Original control: 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430
- Ceres reference vs generic equivalence: 8,798 vs 8,798 ordered transactions, 290 events each, first mismatch null; zero tolerance.
- DB before: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
- DB after: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
- Run identity: 847d702714d7bbdfe9079fce8730f92afad8a1b4464dbfbb49ec36125234b6bb
- Authored scenario SHA256: 4c239140baf13c30791716aca27d05ae6898961a0fd62ef9616653c088ac9c8d
- Authored ownership SHA256: 2114b864e5396b8c085942518e692f4fb4e1def98f705466522d4bb1095596e2
- Mission price table SHA256: 49fbd0f1015268d24e931b9e1d7083cb8a0cd3f6c02a4942a130d0885695922f
- 56 start / 56 commissioning / 56 kernel assets / 56 inventory rows; zero missing, duplicate or unmatched assets and zero missing start decision references.
- 4 unit tests completed (including clean vs injected sponsor view and actual CSV/JSON study provenance); 18,090 body/year lookups exercised. Exact receipt destinations, amounts and delays verified.
- The baseline's pre-existing Decimal conservation implementation is unchanged (including its 20-decimal accounting check). The largest raw callback residual in this run is 4.0E-28; no new tolerance, clamp or adjustment was introduced. Hash and Ceres comparisons are exact.
- Original Route 1 study results, mission pricing, owner-return shares and lifecycle schedule preserved; no changes to decision 2 or place targets. Current inventory captures commissions only, not asset retirement or operational state.

Artifacts: inventory.csv, inventory.json (categorical paid-study provenance and all 90 bodies), cumulative_by_year.csv (all 201 years), checks.json (full reconciliation and changes), input_identity.json. Raw replay reports and Ceres projections remain in ignored replay_artifacts/ on VM; no hidden world rows written to files.
