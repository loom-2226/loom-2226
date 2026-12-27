# Step 3 — Five place targets

Derived only from Step 2 replay at d4faefe3e6d37f88feeff0bd46a503aa63da3de0, world BUILD7-PERMANENT-RUNTIME-20261009-A. 90 bodies, 20 sponsors in source scope, 2026–2226 inclusive. No simulation rerun and no economic feedback. Read the CSV/JSON exports or use the body/year lookup in targets.py.

| Target | Records | PRESENT cells | NONE_HERE cells | NOT_MODELED cells |
|---|---:|---:|---:|---:|
| Surface | 56 | 10201 | 7889 | 0 |
| Orbital | 29 | 5155 | 12747 | 188 |
| Populations | 86 | 280 | 17810 | 0 |
| Institutions | 56 | 10201 | 7889 | 0 |
| Flows | 224 | 224 | 17866 | 0 |

18,090 cells per target. Population records comprise 56 crew/job and 30 resident presence records. Resident presence covers 90 cells; resident headcount, local institutions and ships are NOT_MODELED in all 18,090 cells each. Missing project/decision traces: 0. Clean sponsor-view inputs accepted: 1; hidden-field injections rejected: 2. Four tests on rules and actual outputs ran without failures.

Authored settings: 4 staff per capacity; residence requires jobs strictly above 18 for three consecutive years. Shipments must strictly exceed 1.5 family resource units in a calendar year to trigger an orbital node. Capital classes: small below 1, medium from 1 to below 5, large from 5; actual counts 48/6/2. Family-based site/node kinds and owner-type institutions are in settings.json. Surface, orbital and owner presence stay open without a retirement/departure rule. The full settings and all source hashes are printed in input_identity.json.

| Staff/ capacity | Job slots across sites | Peak crew (2042) | Crew person-years | Resident sites | Resident site-years |
|---:|---:|---:|---:|---:|---:|
| 2 | 510 | 328 | 2550 | 0 | 0 |
| 4 | 1020 | 656 | 5100 | 30 | 90 |
| 8 | 2040 | 1312 | 10200 | 56 | 168 |

All 56 sites operate five inclusive calendar years from commissioning to last sale (four elapsed years). No crew or residence persists after last sale. Orbital threshold low 1: 55 known nodes, first 2039, last 2140; default 1.5: 29, first 2039, last 2140; high 2: zero. Ceres is unknown at all thresholds; exact start-year distributions are in checks.json.

| Body (2040) | Surface, owner | Orbit | Crew; residents | Institution | Flow |
|---|---|---|---|---|---|
| Ceres | small volatile site, India/ISRO, 2038–open | NOT_MODELED | 20, 2038–2042; presence 2040–2042 | agency, 2038–open | one, amount unknown |
| Titan | small metal site, Axiom, 2038–open | NONE_HERE | 16, 2038–2042; NONE_HERE | company, 2038–open | one, 1.5 metals |
| Mars | small volatile site, Interlune, 2038–open | volatile export node, 2039–open | 20, 2038–2042; presence 2040–2042 | company, 2038–open | one, 2 volatiles |
| Venus | NONE_HERE | NONE_HERE | NONE_HERE | NONE_HERE | NONE_HERE |
| Pluto | NONE_HERE | NONE_HERE | NONE_HERE | NONE_HERE | NONE_HERE |

Decision references Ceres evt-001141, Titan evt-001181, Mars evt-001125. Ceres lacks its detailed sale rows: four annual sale counts (2039–2042) are exactly recoverable from the aggregate residual, but quantities and transaction references are not. Capacity is from the Step 2 authored family table, not the missing detailed chain. Consequently Ceres orbital status is NOT_MODELED from 2039 onward (188 cells). All 224 sales use the authored Earth buyer market; neither physical destination nor actual shipment travel time is retained. 220 rows have a reference outbound Earth-to-body quote in days; the Moon's four show NOT_APPLICABLE. Reference quote days are not return or shipment travel times. No physical shipments or fleet are inferred from sales.

Control digest recorded identically in three pinned reports: 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430. The original hash payload was not retained, so the digest is cross-verified, not recomputed (no re-simulation). Original control report file SHA256: ab986efbe35b049422b8936631b68b9adfd0710ff8bc912957464926a6cccf03.
Database SHA256 before: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
Database SHA256 after: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
Settings SHA256: 67bf9c97002e81901b191867ef18740d494427bca8548fb3ff6c733f3f720108
Derived run identity SHA256: 5f5a8316f8f52b2ab1f6c868739a7ac0aac97e69db3f0ac502648ddca43bf62d
