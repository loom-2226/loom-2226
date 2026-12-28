# Explorer data — EXPERIMENTAL NONCANON VERSION 0

Source: verified version 0, O1, all 90 eligible bodies, all 20 sponsors in the roster, 2026–2226 inclusive.

World identity SHA-256: `1a3181d85fabf2bdcc4b551edd3a36925ce08fd7001e1213454d6ab150978701`

O1 run identity SHA-256: `58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd`

These CSVs are a compact projection of the version 0 snapshots, not a new run. Join through `body_id`, `year` and `project_id`. No hidden-world values. Flows count sales; ships and shipment journeys are NOT_MODELED. Facilities have no precise location. Canon comparison is separate and never used to change modeled population.

## body_catalog.csv (90 rows)

All nonblank columns are from the committed `simulation/offworld_mvp/build7/inputs/BUILD7_SOLAR_BODY_CATALOG_V1.json`, `bodies[]`. No orbital elements, radii or masses occur in that authoritative catalog; those columns remain blank (the separate solar baseline contains unpreferred candidate assertions, not adopted catalog fields).

- body_id — `semantic_key`, stable ID.
- name — `canonical_name`, display name.
- class — `body_class`, catalog class.
- parent_body_id — `parent_body_id`; null is blank. Some references are to supporting barycenters outside the eligible 90.
- catalog_status — `status_lexeme`, catalog standing, not settlement status.
- orbit_semimajor_axis — blank; no catalog field.
- orbit_unit — blank; no catalog field.
- mean_radius — blank; no catalog field.
- radius_unit — blank; no catalog field.
- mass — blank; no catalog field.
- mass_unit — blank; no catalog field.

## body_year.csv (18,090 rows)

Source: version 0 `world/<body>/<year>.json` (verified against committed `world_manifest.csv`), with references resolved through committed `shared/records.json` and `shared/projects.json`. Expected headcounts and jobs may be fractional; decimal strings are retained exactly. Population is a formula, not an independently recorded census.

- body_id — snapshot body, foreign key to body_catalog.
- year — snapshot year.
- status — snapshot `population.settlement_label`: SETTLEMENT at 50 or more expected residents, OUTPOST for positive residents below 50, NONE_HERE for zero residents. This refers to residents only, not absence of infrastructure.
- residents — `population.residents`, expected residents at year end.
- base_jobs — `population.site_jobs`, operating mining job slots.
- service_jobs — `population.inherited_service_jobs`, formula-based service job slots.
- paid_local_jobs — `population.local_jobs`, paid local job slots.
- births — `population.births`, annual expected births.
- deaths — `population.deaths`, annual expected deaths.
- departures — `population.departures`, annual expected departures.
- commissioned_sites_to_date — count of linked SURFACE_INFRASTRUCTURE records; the asset persists.
- sites_operating — count of `operating_projects` (commission or sale in that year), same definition as recorded O1.
- local_capacity_projects_to_date — count of installed LOCAL_CAPACITY project IDs plus pending local project IDs; includes construction started but not installed.
- orbital_nodes — count of linked ORBITAL_INFRASTRUCTURE records; nodes are a sales-threshold proxy, not ships.
- sales_that_year — count of linked FLOWS records.
- distinct_owners — distinct owner IDs among commissioned surface sites and installed local capacity; does not count an unbuilt capacity project.
- surface_status — `targets.SURFACE_INFRASTRUCTURE.status`.
- orbital_status — `targets.ORBITAL_INFRASTRUCTURE.status`.
- institutions_status — `targets.INSTITUTIONS.status`; owner presence, not local government.
- populations_status — `targets.POPULATIONS.status`; includes job presence even before founding.
- flows_status — `targets.FLOWS.status`.
- local_capacity_status — `targets.LOCAL_CAPACITY.status`; installed capacity only, unlike the count including pending projects.

Target status: PRESENT means the rule found something, NONE_HERE means the rule ran and found nothing, NOT_MODELED means no rule exists. Ships, shipment journeys, precise locations, local institutions, cohorts, delivered imports and income-gap migration are NOT_MODELED in the version 0 subtarget statuses; do not read their absence as zero.

## projects.csv (1,525 rows)

Source: `shared/projects.json`, linked surface and installed local capacity records in `shared/records.json`, cross-checked to the corrected committed O1 `inventory.json`, `site_lifecycle.json`, and `local_capacity_projects.json`. There are 819 mining and 706 local capacity projects. Start and commission years allow time-filtering; all local projects commissioned by the end of the run.

- project_id — unique project reference.
- body_id — body where the project exists.
- kind — shared project kind (MINING or LOCAL_CAPACITY).
- family — observed pursued material family from the surface record; blank for local capacity, which is not a mineral-family project.
- need — installed local capacity's authored need, blank for mining.
- owner — owner ID (country, company or settlement).
- operator — authorized sponsor for mining; blank for local capacity because no separate operator was recorded.
- start_year — year the project starts.
- year_commissioned — year the asset was commissioned or local capacity installed.
- funding_source — normalized shared source label: initial (INITIAL_SPONSOR_FINANCIER), return-funded (RETURN_FUNDED), owner reinvestment (OWNER_REINVESTMENT) or settlement investment (SETTLEMENT_INVESTMENT). Local funding is not sponsor reinvestment.
- decision_reference — original recorded project decision.
- study_reference — original study observation, blank for local capacity which has no new study.
- funding_decision_reference — recorded funding decision, blank for initial projects without a separate one.
- parent_project — recorded parent, blank when no parent was recorded.
- stopped_operating_year — last active year (last sale, or commission if no sales) for a mining project not active in the final year. Blank for the still-active mine and local capacity: no local retirement rule. This is an observed operating proxy, not an explicit kernel closure; surface assets stay present.

## canon_comparison.csv (90 rows, 42 figures)

Source: V0 snapshot `canon_comparison`, identical to the recorded comparison column in the committed owner-run `runs/S0_C/settlement/canon_body.csv`. Blank means no independent canon figure.

- body_id — catalog body ID.
- year — canon reference year.
- canon_population — untouched canon biological population value, or blank.
- label — COMPARISON ONLY, NOT USED.

## yearly_totals.csv (201 rows)

Exact roll-up of body-year rows and project start-year counts; the idle balance comes from committed V0 O1 `owner_yearly.csv` (`stranded_balance`), checked against corrected O1. All dates and thresholds come from source files.

- year — simulated year.
- residents — sum of expected year-end residents in body_year; exact finite decimal.
- outposts — count of OUTPOST body-year rows.
- settlements — count of SETTLEMENT body-year rows (50-person display threshold); older O1 counted occupied bodies at one or more expected residents, reconciled separately.
- sites_operating — sum across bodies.
- projects_started — mining plus local capacity starts in that year, not cumulative; older O1 yearly.csv contains mining starts only, while local_yearly.csv contains both.
- sales — sum of sales_that_year, not shipment journeys.
- idle_mine_balance — recorded stranded mine-reinvestment balance at year end, in model currency.

## limitations.csv (76 mappings, 16 distinct limitations)

Source: committed version 0 `limitations.json`; one row for each affected target/file pair. The same limitation can appear on several rows.

- limitation_id — stable version 0 limit ID.
- wording — original plain wording.
- source — original file and setting/line reference, relative to version 0 unless a repo path is supplied.
- target — original target (ALL applies globally).
- applies_to_file — affected explorer CSV.
- applies_to_columns — space-separated column names; * means all columns.

## Other files

`explorer_settings.json` pins source commits, identity and checks. `build_explorer.py` projects and verifies; it never invokes a simulation. `checks.json` records numbers, controls and blanks. `hashes.csv` pins read inputs, output and release files (except itself). `REPRODUCE.md` describes the exact procedure. The complete world history remains in the version 0 source; this release contains everything needed for the requested compact GitHub explorer view, not detailed per-sale or household histories.
