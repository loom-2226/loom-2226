# Step 1 — body and year inventory, 27 December 2026

**TEST_ONLY / NON-CANON.** Draft PR 427. Class: data (derived replay output and minimal lookup); no promotion, canon, schema/migration, Wayfarer, existing campaign code or environment changes.

The original baseline runner at `1a0370157843c78ab65ccfc1b70f368112be5007` was executed in the existing `/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv` environment, without installs or downloads. Its outputs were redirected into this new folder. Three pre-existing dirty baseline paths were read from the pinned local Git objects instead of being modified. Every historical baseline report field other than elapsed wall-clock runtime was compared exactly: **0 differing fields**. The existing baseline internal accounting behavior was not changed; no new clamp or tolerance was introduced.

## Counts

| Measure | Count |
|---|---:|
| Years | 201 (2026–2226 inclusive) |
| Catalog bodies | 90 |
| Catalog sponsors | 20 |
| Projects that reached commissioning | 57 |
| Kernel productive assets | 57 |
| Recorded physical commission events | 57 |
| Exported asset rows | 57 |
| Bodies with assets | 57 |
| Bodies with no commissioned assets | 33 |
| Sponsors with assets | 20 |
| Missing or extra assets/projects | 0 |
| Duplicate asset rows | 0 |
| Missing development-start event references | 0 |
| First commission year | 2038 |
| Last commission year | 2139 |

The thing type is the kernel's existing `PRODUCTIVE` asset category, not a fabricated station, habitat, workforce, or specific mine. All owners are the existing project owners; the baseline still routes even private-sponsor project ownership to states. The references are actual sponsor-visible `DEVELOP/DEVELOPMENT` causal events from the replay. The selector itself did not emit a stable decision ID; no such ID is fabricated. Assets are visible from their actual commissioning year onward. No future asset retirement behavior is asserted by this lookup.

## Hashes

- Input identity: `016f208b5f3e8b89cec44d7a91add7ea80450e0c03c8406bbf8cf8d2465ec5c7`
- Replayed Route 1 control: `4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430`
- Database before: `e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde`
- Database after: `e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde`

## Examples

| Body | Type | Owner | Year commissioned | Project | Sponsor | Start event |
|---|---|---|---:|---|---|---|
| CERES | PRODUCTIVE | STATE:IND | 2038 | PORTFOLIO:011_CERES_ISRO | ISRO | evt-001141 |
| MERCURY | PRODUCTIVE | STATE:DEU | 2041 | PORTFOLIO:050_MERCURY_ESA | ESA | evt-001962 |
| TITAN | PRODUCTIVE | STATE:USA | 2038 | PORTFOLIO:081_TITAN_Axiom | Axiom | evt-001181 |

Every row also carries the actual kernel asset ID.

## Cumulative inventory

The complete 201-row year-by-year table is `cumulative_by_year.csv`. For readability, here are the commissioning years only; between these years the total is unchanged.

| Year | New assets | Cumulative |
|---|---:|---:|
| 2026 | 0 | 0 |
| 2038 | 15 | 15 |
| 2039 | 10 | 25 |
| 2040 | 8 | 33 |
| 2041 | 2 | 35 |
| 2042 | 3 | 38 |
| 2043 | 1 | 39 |
| 2044 | 1 | 40 |
| 2045 | 1 | 41 |
| 2046 | 2 | 43 |
| 2047 | 2 | 45 |
| 2048 | 1 | 46 |
| 2049 | 1 | 47 |
| 2050 | 1 | 48 |
| 2051 | 1 | 49 |
| 2054 | 1 | 50 |
| 2055 | 1 | 51 |
| 2056 | 2 | 53 |
| 2064 | 3 | 56 |
| 2139 | 1 | 57 |
| 2226 | 0 | 57 |

## How to read the result

From this directory, `python3 -B inventory.py CERES 2038` returns the commissioned asset and its start event. At 2037 the lookup returns an empty list. Valid uncommissioned bodies likewise return empty lists; the full body and sponsor catalogs are in `inventory.json`. The asset table itself contains no made-up empty rows or hidden resource values.

- `inventory.csv` — 57 sponsor-visible asset rows.
- `inventory.json` — same rows, catalogs, year range, and existing start event evidence.
- `cumulative_by_year.csv` — all 201 years.
- `checks.json` — counts, named discrepancy lists and full hashes.
- `replay_inventory.py` — replays the unchanged baseline and projects its live kernel.
- `test_inventory.py` — 1 projection/lookup unit test.
- `test_replay_output.py` — 3 tests on the real exports, including all 90 bodies for all 201 years (18,090 lookups). Both test files executed successfully after the replay.

No new decision logic or Wayfarer integration was performed.
