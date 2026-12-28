# Experimental noncanon version 0 — O1

Source commit eac7fff29b15c63aaac2c84ebb290f1025397821; 90 bodies, 20 sponsors, 201 years. No economic change. All snapshots have all five targets plus local capacity. Read-only world export; no Wayfarer integration.
Run identity: 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd; world identity: 1a3181d85fabf2bdcc4b551edd3a36925ce08fd7001e1213454d6ab150978701; settings SHA-256: a15f8ef635a81916f2406dbb68f64e046fa307443ce5a26f5cd23aa11d4192d1.
Body-year files 18,090; samples 30; allow-list scans 18,125; hidden injection rejected; missing project/decision/owner/funding traces 0.
Snapshot size 111.65 MiB; shared tables 17.55 MiB; combined 129.19 MiB. Full snapshots stay on VM; generator, manifest, shared tables and 30 samples committed.

## Controls
- Corrected O0: 17 raw files, ordered transactions/events and annual records exactly reproduce D1.
- Corrected S0_A0 and S0_C: original Step 4 economic, commissioning, lifecycle, decision and cash block comparisons exact (authored metadata separately recorded).
- Ceres: [8798, 8798] transactions, 290 events, ordered zero tolerance.
- Corrected O1: 32 comparisons, zero differences; 150,859 transactions and 56,779 kernel events in exact order. Only execution timing/RSS and operational logs excluded.
- New owner and local account conservation exact zero. Inherited whole-kernel residuals remain nonzero (O1 maximum absolute 4.00E-27); no tolerance added or inherited check changed.
- DB before: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
- DB after: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
- Recorded control comparison, not recomputation: 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430

## Targets and provenance

|Target|PRESENT cells|NONE_HERE|NOT_MODELED|Shared records / formula cells|Reference uses|
|---|---:|---:|---:|---:|---:|
|FLOWS|4926|13164|0|12560|12560|
|INSTITUTIONS|10169|7921|0|819|101032|
|LOCAL_CAPACITY|9168|8922|0|706|93384|
|ORBITAL_INFRASTRUCTURE|9421|8669|0|101|14535|
|POPULATIONS|10169|7921|0|10169|124967|
|SURFACE_INFRASTRUCTURE|10169|7921|0|819|101032|

Funding: {'INITIAL_SPONSOR_FINANCIER': 56, 'OWNER_REINVESTMENT': 410, 'RETURN_FUNDED': 353, 'SETTLEMENT_INVESTMENT': 706}. Initial mines have sponsor/financier funding, linked FINANCE transaction refs and paid study, not falsely labelled returned earnings. Subsequent mines have the two actual funding routes; local capacity uses settlement investment. All shared records carry project/start-decision/owner/funding; orbital nodes also carry trigger-sale and contributing project refs. Population and need records are formula aggregates, not independent decisions. Their exact contributing installed, active, founding and pending project links and prior population are explicit; a local job is not allocated to a fictional individual project. No precise facilities, independent institutions, ship movements or delivered imports are modeled.

## Population sizes (cumulative counts below each breakpoint)

PLACEHOLDER display rule: at least 50 expected residents = settlement; positive smaller stock = outpost. The original occupied-body rule (at least one expected resident) is unchanged. Crew-only sites are not resident settlements. No population changed.

|Year|Original occupied|Under 2|Under 10|Under 50|Under 200|200+|Outposts|Settlements|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|2050|21|0|0|21|21|0|21|0|
|2100|55|0|0|29|55|0|29|26|
|2150|56|0|0|22|56|0|22|34|
|2226|56|0|0|44|56|0|44|12|

## Authored settings (display only)

{
  "classification": "EXPERIMENTAL NONCANON VERSION 0",
  "source_commit": "eac7fff29b15c63aaac2c84ebb290f1025397821",
  "source_folder": "owner_reinvest_kt_20261228",
  "source_run": "O1",
  "canon_reference": "runs/S0_C/settlement/canon_body.csv",
  "settlement_min_expected_residents": "50",
  "settlement_min_classification": "PLACEHOLDER \u2014 display label only; 50 expected residents is the middle small-site reporting breakpoint, distinguishing outposts without claiming a calibrated demographic threshold.",
  "original_occupied_min_expected_residents": "1",
  "size_breaks": [
    "2",
    "10",
    "50",
    "200"
  ],
  "report_years": [
    2050,
    2100,
    2150,
    2226
  ],
  "brief_bodies": [
    "CERES",
    "TITAN",
    "MARS",
    "MOON",
    "VENUS"
  ],
  "brief_years": [
    2050,
    2100,
    2226
  ],
  "sample_years": [
    2026,
    2050,
    2100,
    2150,
    2200,
    2226
  ],
  "full_export_commit_limit_mib": 20
}

O1 economic settings and table (unchanged):
{
  "checkpoint_mode": "chunked",
  "control_compare": false,
  "demand_enabled": true,
  "discovery_units_per_operating_year": "0",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
  "local_investment_share": "0.2",
  "local_reinvestment_share": "1",
  "max_payback_years": null,
  "name": "O1",
  "owner_authored_classification": "PLACEHOLDER",
  "owner_reference": "D1",
  "owner_reinvestment_enabled": true,
  "owner_reinvestment_share": "1",
  "plumbing_reference": "RET2",
  "price_multiplier": "1",
  "retention_years": 2,
  "second_project_cost_share": "1",
  "second_projects_enabled": true,
  "site_wage_share": "0.15",
  "source": "C",
  "step6_reference": "C_R1_K1",
  "supplier_wage_share": "0.5"
}
{
  "METALS": {
    "accessible": "189.5",
    "demand_per_year": "1.5",
    "earth_supply_fraction": "1",
    "in_situ": "198.5",
    "productive_capacity": "4",
    "quantity_per_operation": "1.5",
    "recoverable": "187.5",
    "unit_opex": "0.012",
    "unit_sale_price": "0.075"
  },
  "ORGANICS": {
    "accessible": "252",
    "demand_per_year": "2",
    "earth_supply_fraction": "1",
    "in_situ": "262",
    "productive_capacity": "5",
    "quantity_per_operation": "2",
    "recoverable": "250",
    "unit_opex": "0.010",
    "unit_sale_price": "0.040"
  },
  "SILICATES": {
    "accessible": "253",
    "demand_per_year": "2",
    "earth_supply_fraction": "1",
    "in_situ": "265",
    "productive_capacity": "6",
    "quantity_per_operation": "2",
    "recoverable": "250",
    "unit_opex": "0.008",
    "unit_sale_price": "0.035"
  },
  "VOLATILES": {
    "accessible": "252",
    "demand_per_year": "2",
    "earth_supply_fraction": "1",
    "in_situ": "262",
    "productive_capacity": "5",
    "quantity_per_operation": "2",
    "recoverable": "250",
    "unit_opex": "0.010",
    "unit_sale_price": "0.050"
  }
}

## Reader tests
15 briefs, compare and year commands executed. All text below is verbatim reader output; canon population is comparison only, not used.

### CERES 2050

```text
CERES 2050 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 31.941847064905551617 (OUTPOST); site jobs: 20; inherited service jobs: 10.0; paid local jobs: 1.58835958280.
Housing capacity proxy: 89.7342049081930200; required imports (not delivered): 31.941847064905551617.
Founders: 0; births: 0.469229781079474698; deaths: 0.287360343677107903; departures: 0.007214030247052074. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (1 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: PRESENT (1 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001727
  Node contributor projects: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER
INSTITUTIONS: PRESENT (1 references)
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
POPULATIONS: PRESENT (2 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:CERES:repair:2043 | owner settlement:CERES | decision evt-003797 | funding SETTLEMENT_INVESTMENT | funding decision evt-003797 | contributing project; no separate demographic decision
FLOWS: PRESENT (1 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-007596, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: PRESENT (1 references)
  INSTALLED_CAPACITY: local-capacity:CERES:repair:2043 | owner settlement:CERES | decision evt-003797 | funding SETTLEMENT_INVESTMENT | funding decision evt-003797 | capacity=10, need=repair
Local capacity under construction: local-capacity:CERES:water:2050 | owner settlement:CERES | decision evt-008090 | funding SETTLEMENT_INVESTMENT | funding decision evt-008090
  food: demand 31.767191657750236896; installed capacity 0; pending before new starts 0; unmet 31.767191657750236896; paid jobs 0E-10
  water: demand 31.767191657750236896; installed capacity 0; pending before new starts 0; unmet 31.767191657750236896; paid jobs 0E-10
  services: demand 31.767191657750236896; installed capacity 0; pending before new starts 0; unmet 31.767191657750236896; paid jobs 0E-10
  repair: demand 7.94179791443755922400; installed capacity 10; pending before new starts 0; unmet -2.05820208556244077600; paid jobs 1.58835958280
  water capacity decision links: local-capacity:CERES:water:2050 | owner settlement:CERES | decision evt-008090 | funding SETTLEMENT_INVESTMENT | funding decision evt-008090
  repair capacity decision links: local-capacity:CERES:repair:2043 | owner settlement:CERES | decision evt-003797 | funding SETTLEMENT_INVESTMENT | funding decision evt-003797
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 7729118.9979999995 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### CERES 2100

```text
CERES 2100 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 45.006700993324374107 (OUTPOST); site jobs: 20; inherited service jobs: 10.0; paid local jobs: 8.2058704290.
Housing capacity proxy: 807.6078441737371800; required imports (not delivered): 45.006700993324374107.
Founders: 0; births: 0.846497195260008062; deaths: 0.366688781427862115; departures: 0.138792460496415798. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (9 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:1 | owner STATE:IND | decision evt-021200 | funding OWNER_REINVESTMENT | funding decision evt-021194 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:2 | owner STATE:IND | decision evt-031249 | funding RETURN_FUNDED | funding decision evt-031243 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:3 | owner STATE:IND | decision evt-048448 | funding OWNER_REINVESTMENT | funding decision evt-048440 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:4 | owner STATE:IND | decision evt-064766 | funding RETURN_FUNDED | funding decision evt-064760 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:5 | owner STATE:IND | decision evt-075118 | funding OWNER_REINVESTMENT | funding decision evt-075109 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:6 | owner STATE:IND | decision evt-086402 | funding RETURN_FUNDED | funding decision evt-086396 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:7 | owner STATE:IND | decision evt-088583 | funding OWNER_REINVESTMENT | funding decision evt-088573 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | capacity=5, size_class=SMALL, family=ORGANICS, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001727
  Node contributor projects: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER
  ORGANIC_MATERIAL_EXPORT_NODE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | family=ORGANICS, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-101028
  Node contributor projects: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279
INSTITUTIONS: PRESENT (9 references)
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:1 | owner STATE:IND | decision evt-021200 | funding OWNER_REINVESTMENT | funding decision evt-021194 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:2 | owner STATE:IND | decision evt-031249 | funding RETURN_FUNDED | funding decision evt-031243 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:3 | owner STATE:IND | decision evt-048448 | funding OWNER_REINVESTMENT | funding decision evt-048440 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:4 | owner STATE:IND | decision evt-064766 | funding RETURN_FUNDED | funding decision evt-064760 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:5 | owner STATE:IND | decision evt-075118 | funding OWNER_REINVESTMENT | funding decision evt-075109 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:6 | owner STATE:IND | decision evt-086402 | funding RETURN_FUNDED | funding decision evt-086396 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:7 | owner STATE:IND | decision evt-088583 | funding OWNER_REINVESTMENT | funding decision evt-088573 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | family=ORGANICS
POPULATIONS: PRESENT (11 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:1 | owner STATE:IND | decision evt-021200 | funding OWNER_REINVESTMENT | funding decision evt-021194 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:2 | owner STATE:IND | decision evt-031249 | funding RETURN_FUNDED | funding decision evt-031243 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:3 | owner STATE:IND | decision evt-048448 | funding OWNER_REINVESTMENT | funding decision evt-048440 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:4 | owner STATE:IND | decision evt-064766 | funding RETURN_FUNDED | funding decision evt-064760 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:5 | owner STATE:IND | decision evt-075118 | funding OWNER_REINVESTMENT | funding decision evt-075109 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:6 | owner STATE:IND | decision evt-086402 | funding RETURN_FUNDED | funding decision evt-086396 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:7 | owner STATE:IND | decision evt-088583 | funding OWNER_REINVESTMENT | funding decision evt-088573 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:CERES:food:2061 | owner settlement:CERES | decision evt-016714 | funding SETTLEMENT_INVESTMENT | funding decision evt-016714 | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:CERES:food:2067 | owner settlement:CERES | decision evt-023679 | funding SETTLEMENT_INVESTMENT | funding decision evt-023679 | contributing project; no separate demographic decision
FLOWS: PRESENT (1 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | family=ORGANICS, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-104420, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: PRESENT (8 references)
  INSTALLED_CAPACITY: local-capacity:CERES:repair:2043 | owner settlement:CERES | decision evt-003797 | funding SETTLEMENT_INVESTMENT | funding decision evt-003797 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:CERES:water:2050 | owner settlement:CERES | decision evt-008090 | funding SETTLEMENT_INVESTMENT | funding decision evt-008090 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:CERES:water:2055 | owner settlement:CERES | decision evt-011745 | funding SETTLEMENT_INVESTMENT | funding decision evt-011745 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:CERES:food:2061 | owner settlement:CERES | decision evt-016714 | funding SETTLEMENT_INVESTMENT | funding decision evt-016714 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:CERES:food:2067 | owner settlement:CERES | decision evt-023679 | funding SETTLEMENT_INVESTMENT | funding decision evt-023679 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:CERES:services:2070 | owner settlement:CERES | decision evt-028775 | funding SETTLEMENT_INVESTMENT | funding decision evt-028775 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:CERES:services:2073 | owner settlement:CERES | decision evt-035040 | funding SETTLEMENT_INVESTMENT | funding decision evt-035040 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:CERES:repair:2083 | owner settlement:CERES | decision evt-064157 | funding SETTLEMENT_INVESTMENT | funding decision evt-064157 | capacity=10, need=repair
  food: demand 44.665685039988643958; installed capacity 50; pending before new starts 0; unmet -5.334314960011356042; paid jobs 8.2058704290
  water: demand 44.665685039988643958; installed capacity 50; pending before new starts 0; unmet -5.334314960011356042; paid jobs 0E-10
  services: demand 44.665685039988643958; installed capacity 50; pending before new starts 0; unmet -5.334314960011356042; paid jobs 0E-10
  repair: demand 11.16642125999716098950; installed capacity 20; pending before new starts 0; unmet -8.83357874000283901050; paid jobs 0E-10
  food capacity decision links: local-capacity:CERES:food:2061 | owner settlement:CERES | decision evt-016714 | funding SETTLEMENT_INVESTMENT | funding decision evt-016714; local-capacity:CERES:food:2067 | owner settlement:CERES | decision evt-023679 | funding SETTLEMENT_INVESTMENT | funding decision evt-023679
  water capacity decision links: local-capacity:CERES:water:2050 | owner settlement:CERES | decision evt-008090 | funding SETTLEMENT_INVESTMENT | funding decision evt-008090; local-capacity:CERES:water:2055 | owner settlement:CERES | decision evt-011745 | funding SETTLEMENT_INVESTMENT | funding decision evt-011745
  services capacity decision links: local-capacity:CERES:services:2070 | owner settlement:CERES | decision evt-028775 | funding SETTLEMENT_INVESTMENT | funding decision evt-028775; local-capacity:CERES:services:2073 | owner settlement:CERES | decision evt-035040 | funding SETTLEMENT_INVESTMENT | funding decision evt-035040
  repair capacity decision links: local-capacity:CERES:repair:2043 | owner settlement:CERES | decision evt-003797 | funding SETTLEMENT_INVESTMENT | funding decision evt-003797; local-capacity:CERES:repair:2083 | owner settlement:CERES | decision evt-064157 | funding SETTLEMENT_INVESTMENT | funding decision evt-064157
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 7729118.9979999995 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### CERES 2226

```text
CERES 2226 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 34.911850578279208723 (OUTPOST); site jobs: 0; inherited service jobs: 0.0; paid local jobs: 0E-10.
Housing capacity proxy: 1346.0130736228953000; required imports (not delivered): 34.911850578279208723.
Founders: 0; births: 0.686499624644114858; deaths: 0.285378671531117493; departures: 0.712486746495494056. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (15 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:1 | owner STATE:IND | decision evt-021200 | funding OWNER_REINVESTMENT | funding decision evt-021194 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:2 | owner STATE:IND | decision evt-031249 | funding RETURN_FUNDED | funding decision evt-031243 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:3 | owner STATE:IND | decision evt-048448 | funding OWNER_REINVESTMENT | funding decision evt-048440 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:4 | owner STATE:IND | decision evt-064766 | funding RETURN_FUNDED | funding decision evt-064760 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:5 | owner STATE:IND | decision evt-075118 | funding OWNER_REINVESTMENT | funding decision evt-075109 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:6 | owner STATE:IND | decision evt-086402 | funding RETURN_FUNDED | funding decision evt-086396 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:7 | owner STATE:IND | decision evt-088583 | funding OWNER_REINVESTMENT | funding decision evt-088573 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:9 | owner STATE:IND | decision evt-123616 | funding OWNER_REINVESTMENT | funding decision evt-123604 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:10 | owner STATE:IND | decision evt-151812 | funding RETURN_FUNDED | funding decision evt-151806 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:11 | owner STATE:IND | decision evt-154820 | funding OWNER_REINVESTMENT | funding decision evt-154813 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:12 | owner STATE:IND | decision evt-167703 | funding OWNER_REINVESTMENT | funding decision evt-167694 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:13 | owner STATE:IND | decision evt-170976 | funding RETURN_FUNDED | funding decision evt-170970 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:14 | owner STATE:IND | decision evt-175025 | funding OWNER_REINVESTMENT | funding decision evt-175015 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001727
  Node contributor projects: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER
  ORGANIC_MATERIAL_EXPORT_NODE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | family=ORGANICS, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-101028
  Node contributor projects: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279
INSTITUTIONS: PRESENT (15 references)
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:1 | owner STATE:IND | decision evt-021200 | funding OWNER_REINVESTMENT | funding decision evt-021194 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:2 | owner STATE:IND | decision evt-031249 | funding RETURN_FUNDED | funding decision evt-031243 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:3 | owner STATE:IND | decision evt-048448 | funding OWNER_REINVESTMENT | funding decision evt-048440 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:4 | owner STATE:IND | decision evt-064766 | funding RETURN_FUNDED | funding decision evt-064760 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:5 | owner STATE:IND | decision evt-075118 | funding OWNER_REINVESTMENT | funding decision evt-075109 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:6 | owner STATE:IND | decision evt-086402 | funding RETURN_FUNDED | funding decision evt-086396 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:7 | owner STATE:IND | decision evt-088583 | funding OWNER_REINVESTMENT | funding decision evt-088573 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | family=ORGANICS
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:9 | owner STATE:IND | decision evt-123616 | funding OWNER_REINVESTMENT | funding decision evt-123604 | family=ORGANICS
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:10 | owner STATE:IND | decision evt-151812 | funding RETURN_FUNDED | funding decision evt-151806 | family=ORGANICS
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:11 | owner STATE:IND | decision evt-154820 | funding OWNER_REINVESTMENT | funding decision evt-154813 | family=ORGANICS
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:12 | owner STATE:IND | decision evt-167703 | funding OWNER_REINVESTMENT | funding decision evt-167694 | family=ORGANICS
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:13 | owner STATE:IND | decision evt-170976 | funding RETURN_FUNDED | funding decision evt-170970 | family=ORGANICS
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:011_CERES_ISRO:FURTHER:14 | owner STATE:IND | decision evt-175025 | funding OWNER_REINVESTMENT | funding decision evt-175015 | family=ORGANICS
POPULATIONS: PRESENT (15 references)
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:10 | owner STATE:IND | decision evt-151812 | funding RETURN_FUNDED | funding decision evt-151806 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:11 | owner STATE:IND | decision evt-154820 | funding OWNER_REINVESTMENT | funding decision evt-154813 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:12 | owner STATE:IND | decision evt-167703 | funding OWNER_REINVESTMENT | funding decision evt-167694 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:13 | owner STATE:IND | decision evt-170976 | funding RETURN_FUNDED | funding decision evt-170970 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:14 | owner STATE:IND | decision evt-175025 | funding OWNER_REINVESTMENT | funding decision evt-175015 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:1 | owner STATE:IND | decision evt-021200 | funding OWNER_REINVESTMENT | funding decision evt-021194 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:2 | owner STATE:IND | decision evt-031249 | funding RETURN_FUNDED | funding decision evt-031243 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:3 | owner STATE:IND | decision evt-048448 | funding OWNER_REINVESTMENT | funding decision evt-048440 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:4 | owner STATE:IND | decision evt-064766 | funding RETURN_FUNDED | funding decision evt-064760 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:5 | owner STATE:IND | decision evt-075118 | funding OWNER_REINVESTMENT | funding decision evt-075109 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:6 | owner STATE:IND | decision evt-086402 | funding RETURN_FUNDED | funding decision evt-086396 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:7 | owner STATE:IND | decision evt-088583 | funding OWNER_REINVESTMENT | funding decision evt-088573 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:8 | owner STATE:IND | decision evt-096285 | funding RETURN_FUNDED | funding decision evt-096279 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO:FURTHER:9 | owner STATE:IND | decision evt-123616 | funding OWNER_REINVESTMENT | funding decision evt-123604 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:011_CERES_ISRO | owner STATE:IND | decision evt-001125 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
FLOWS: NONE_HERE (0 references)
LOCAL_CAPACITY: PRESENT (11 references)
  INSTALLED_CAPACITY: local-capacity:CERES:repair:2043 | owner settlement:CERES | decision evt-003797 | funding SETTLEMENT_INVESTMENT | funding decision evt-003797 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:CERES:water:2050 | owner settlement:CERES | decision evt-008090 | funding SETTLEMENT_INVESTMENT | funding decision evt-008090 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:CERES:water:2055 | owner settlement:CERES | decision evt-011745 | funding SETTLEMENT_INVESTMENT | funding decision evt-011745 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:CERES:food:2061 | owner settlement:CERES | decision evt-016714 | funding SETTLEMENT_INVESTMENT | funding decision evt-016714 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:CERES:food:2067 | owner settlement:CERES | decision evt-023679 | funding SETTLEMENT_INVESTMENT | funding decision evt-023679 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:CERES:services:2070 | owner settlement:CERES | decision evt-028775 | funding SETTLEMENT_INVESTMENT | funding decision evt-028775 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:CERES:services:2073 | owner settlement:CERES | decision evt-035040 | funding SETTLEMENT_INVESTMENT | funding decision evt-035040 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:CERES:repair:2083 | owner settlement:CERES | decision evt-064157 | funding SETTLEMENT_INVESTMENT | funding decision evt-064157 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:CERES:food:2116 | owner settlement:CERES | decision evt-132162 | funding SETTLEMENT_INVESTMENT | funding decision evt-132162 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:CERES:water:2116 | owner settlement:CERES | decision evt-132165 | funding SETTLEMENT_INVESTMENT | funding decision evt-132165 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:CERES:services:2116 | owner settlement:CERES | decision evt-132167 | funding SETTLEMENT_INVESTMENT | funding decision evt-132167 | capacity=25, need=services
  food: demand 35.223216371661705414; installed capacity 75; pending before new starts 0; unmet -39.776783628338294586; paid jobs 0E-10
  water: demand 35.223216371661705414; installed capacity 75; pending before new starts 0; unmet -39.776783628338294586; paid jobs 0E-10
  services: demand 35.223216371661705414; installed capacity 75; pending before new starts 0; unmet -39.776783628338294586; paid jobs 0E-10
  repair: demand 8.80580409291542635350; installed capacity 20; pending before new starts 0; unmet -11.19419590708457364650; paid jobs 0E-10
  food capacity decision links: local-capacity:CERES:food:2061 | owner settlement:CERES | decision evt-016714 | funding SETTLEMENT_INVESTMENT | funding decision evt-016714; local-capacity:CERES:food:2067 | owner settlement:CERES | decision evt-023679 | funding SETTLEMENT_INVESTMENT | funding decision evt-023679; local-capacity:CERES:food:2116 | owner settlement:CERES | decision evt-132162 | funding SETTLEMENT_INVESTMENT | funding decision evt-132162
  water capacity decision links: local-capacity:CERES:water:2050 | owner settlement:CERES | decision evt-008090 | funding SETTLEMENT_INVESTMENT | funding decision evt-008090; local-capacity:CERES:water:2055 | owner settlement:CERES | decision evt-011745 | funding SETTLEMENT_INVESTMENT | funding decision evt-011745; local-capacity:CERES:water:2116 | owner settlement:CERES | decision evt-132165 | funding SETTLEMENT_INVESTMENT | funding decision evt-132165
  services capacity decision links: local-capacity:CERES:services:2070 | owner settlement:CERES | decision evt-028775 | funding SETTLEMENT_INVESTMENT | funding decision evt-028775; local-capacity:CERES:services:2073 | owner settlement:CERES | decision evt-035040 | funding SETTLEMENT_INVESTMENT | funding decision evt-035040; local-capacity:CERES:services:2116 | owner settlement:CERES | decision evt-132167 | funding SETTLEMENT_INVESTMENT | funding decision evt-132167
  repair capacity decision links: local-capacity:CERES:repair:2043 | owner settlement:CERES | decision evt-003797 | funding SETTLEMENT_INVESTMENT | funding decision evt-003797; local-capacity:CERES:repair:2083 | owner settlement:CERES | decision evt-064157 | funding SETTLEMENT_INVESTMENT | funding decision evt-064157
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 7729118.9979999995 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### TITAN 2050

```text
TITAN 2050 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 0 (NONE_HERE); site jobs: 16; inherited service jobs: 8.0; paid local jobs: 0E-10.
Housing capacity proxy: 89.6470563588463800; required imports (not delivered): 0.
Founders: 0; births: 0; deaths: 0; departures: 0. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (1 references)
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | capacity=4, size_class=SMALL, family=METALS, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: NONE_HERE (0 references)
INSTITUTIONS: PRESENT (1 references)
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | family=METALS
POPULATIONS: PRESENT (1 references)
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
FLOWS: PRESENT (1 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | family=METALS, quantity=1.5, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-007626, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: NONE_HERE (0 references)
  food: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  water: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  services: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  repair: demand 0.00; installed capacity 0; pending before new starts 0; unmet 0.00; paid jobs 0E-10
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 18172854.705775182 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### TITAN 2100

```text
TITAN 2100 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 90.075369009621616241 (SETTLEMENT); site jobs: 40; inherited service jobs: 20.0; paid local jobs: 21.1752766590.
Housing capacity proxy: 986.1176199473101800; required imports (not delivered): 90.075369009621616241.
Founders: 0; births: 1.638751950668681884; deaths: 0.744603875533312037; departures: 0.181634537767788087. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (11 references)
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:2 | owner Axiom | decision evt-018896 | funding RETURN_FUNDED | funding decision evt-018890 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:3 | owner Axiom | decision evt-033340 | funding OWNER_REINVESTMENT | funding decision evt-033332 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:4 | owner Axiom | decision evt-035568 | funding RETURN_FUNDED | funding decision evt-035562 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:5 | owner Axiom | decision evt-048462 | funding OWNER_REINVESTMENT | funding decision evt-048452 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:6 | owner Axiom | decision evt-051423 | funding RETURN_FUNDED | funding decision evt-051417 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:7 | owner Axiom | decision evt-064790 | funding OWNER_REINVESTMENT | funding decision evt-064780 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:8 | owner Axiom | decision evt-068402 | funding RETURN_FUNDED | funding decision evt-068396 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | capacity=5, size_class=SMALL, family=VOLATILES, commissioning/sale activity this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:10 | owner Axiom | decision evt-086422 | funding RETURN_FUNDED | funding decision evt-086416 | capacity=5, size_class=SMALL, family=VOLATILES, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  METAL_EXPORT_NODE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | family=METALS, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-020101
  Node contributor projects: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER; PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858
  VOLATILE_EXPORT_NODE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-085437
  Node contributor projects: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215
INSTITUTIONS: PRESENT (11 references)
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:2 | owner Axiom | decision evt-018896 | funding RETURN_FUNDED | funding decision evt-018890 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:3 | owner Axiom | decision evt-033340 | funding OWNER_REINVESTMENT | funding decision evt-033332 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:4 | owner Axiom | decision evt-035568 | funding RETURN_FUNDED | funding decision evt-035562 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:5 | owner Axiom | decision evt-048462 | funding OWNER_REINVESTMENT | funding decision evt-048452 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:6 | owner Axiom | decision evt-051423 | funding RETURN_FUNDED | funding decision evt-051417 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:7 | owner Axiom | decision evt-064790 | funding OWNER_REINVESTMENT | funding decision evt-064780 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:8 | owner Axiom | decision evt-068402 | funding RETURN_FUNDED | funding decision evt-068396 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:10 | owner Axiom | decision evt-086422 | funding RETURN_FUNDED | funding decision evt-086416 | family=VOLATILES
POPULATIONS: PRESENT (13 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:10 | owner Axiom | decision evt-086422 | funding RETURN_FUNDED | funding decision evt-086416 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:2 | owner Axiom | decision evt-018896 | funding RETURN_FUNDED | funding decision evt-018890 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:3 | owner Axiom | decision evt-033340 | funding OWNER_REINVESTMENT | funding decision evt-033332 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:4 | owner Axiom | decision evt-035568 | funding RETURN_FUNDED | funding decision evt-035562 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:5 | owner Axiom | decision evt-048462 | funding OWNER_REINVESTMENT | funding decision evt-048452 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:6 | owner Axiom | decision evt-051423 | funding RETURN_FUNDED | funding decision evt-051417 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:7 | owner Axiom | decision evt-064790 | funding OWNER_REINVESTMENT | funding decision evt-064780 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:8 | owner Axiom | decision evt-068402 | funding RETURN_FUNDED | funding decision evt-068396 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:TITAN:food:2067 | owner settlement:TITAN | decision evt-023913 | funding SETTLEMENT_INVESTMENT | funding decision evt-023913 | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:TITAN:food:2073 | owner settlement:TITAN | decision evt-035470 | funding SETTLEMENT_INVESTMENT | funding decision evt-035470 | contributing project; no separate demographic decision
FLOWS: PRESENT (2 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | family=VOLATILES, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-103930, destination_market=earth_market, shipment_count=1
  SALE_SHIPMENT_COUNT: PORTFOLIO:081_TITAN_Axiom:FURTHER:10 | owner Axiom | decision evt-086422 | funding RETURN_FUNDED | funding decision evt-086416 | family=VOLATILES, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-104040, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: PRESENT (13 references)
  INSTALLED_CAPACITY: local-capacity:TITAN:food:2067 | owner settlement:TITAN | decision evt-023913 | funding SETTLEMENT_INVESTMENT | funding decision evt-023913 | capacity=75, need=food
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2067 | owner settlement:TITAN | decision evt-023915 | funding SETTLEMENT_INVESTMENT | funding decision evt-023915 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:repair:2067 | owner settlement:TITAN | decision evt-023917 | funding SETTLEMENT_INVESTMENT | funding decision evt-023917 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2069 | owner settlement:TITAN | decision evt-027257 | funding SETTLEMENT_INVESTMENT | funding decision evt-027257 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:repair:2070 | owner settlement:TITAN | decision evt-029125 | funding SETTLEMENT_INVESTMENT | funding decision evt-029125 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2072 | owner settlement:TITAN | decision evt-033253 | funding SETTLEMENT_INVESTMENT | funding decision evt-033253 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:food:2073 | owner settlement:TITAN | decision evt-035470 | funding SETTLEMENT_INVESTMENT | funding decision evt-035470 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2075 | owner settlement:TITAN | decision evt-040247 | funding SETTLEMENT_INVESTMENT | funding decision evt-040247 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2076 | owner settlement:TITAN | decision evt-042805 | funding SETTLEMENT_INVESTMENT | funding decision evt-042805 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2077 | owner settlement:TITAN | decision evt-045522 | funding SETTLEMENT_INVESTMENT | funding decision evt-045522 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2078 | owner settlement:TITAN | decision evt-048344 | funding SETTLEMENT_INVESTMENT | funding decision evt-048344 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2079 | owner settlement:TITAN | decision evt-051283 | funding SETTLEMENT_INVESTMENT | funding decision evt-051283 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:repair:2081 | owner settlement:TITAN | decision evt-057642 | funding SETTLEMENT_INVESTMENT | funding decision evt-057642 | capacity=10, need=repair
  food: demand 89.362855472254034481; installed capacity 100; pending before new starts 0; unmet -10.637144527745965519; paid jobs 21.1752766590
  water: demand 89.362855472254034481; installed capacity 100; pending before new starts 0; unmet -10.637144527745965519; paid jobs 0E-10
  services: demand 89.362855472254034481; installed capacity 100; pending before new starts 0; unmet -10.637144527745965519; paid jobs 0E-10
  repair: demand 22.34071386806350862025; installed capacity 30; pending before new starts 0; unmet -7.65928613193649137975; paid jobs 0E-10
  food capacity decision links: local-capacity:TITAN:food:2067 | owner settlement:TITAN | decision evt-023913 | funding SETTLEMENT_INVESTMENT | funding decision evt-023913; local-capacity:TITAN:food:2073 | owner settlement:TITAN | decision evt-035470 | funding SETTLEMENT_INVESTMENT | funding decision evt-035470
  water capacity decision links: local-capacity:TITAN:water:2067 | owner settlement:TITAN | decision evt-023915 | funding SETTLEMENT_INVESTMENT | funding decision evt-023915; local-capacity:TITAN:water:2069 | owner settlement:TITAN | decision evt-027257 | funding SETTLEMENT_INVESTMENT | funding decision evt-027257; local-capacity:TITAN:water:2072 | owner settlement:TITAN | decision evt-033253 | funding SETTLEMENT_INVESTMENT | funding decision evt-033253; local-capacity:TITAN:water:2075 | owner settlement:TITAN | decision evt-040247 | funding SETTLEMENT_INVESTMENT | funding decision evt-040247
  services capacity decision links: local-capacity:TITAN:services:2076 | owner settlement:TITAN | decision evt-042805 | funding SETTLEMENT_INVESTMENT | funding decision evt-042805; local-capacity:TITAN:services:2077 | owner settlement:TITAN | decision evt-045522 | funding SETTLEMENT_INVESTMENT | funding decision evt-045522; local-capacity:TITAN:services:2078 | owner settlement:TITAN | decision evt-048344 | funding SETTLEMENT_INVESTMENT | funding decision evt-048344; local-capacity:TITAN:services:2079 | owner settlement:TITAN | decision evt-051283 | funding SETTLEMENT_INVESTMENT | funding decision evt-051283
  repair capacity decision links: local-capacity:TITAN:repair:2067 | owner settlement:TITAN | decision evt-023917 | funding SETTLEMENT_INVESTMENT | funding decision evt-023917; local-capacity:TITAN:repair:2070 | owner settlement:TITAN | decision evt-029125 | funding SETTLEMENT_INVESTMENT | funding decision evt-029125; local-capacity:TITAN:repair:2081 | owner settlement:TITAN | decision evt-057642 | funding SETTLEMENT_INVESTMENT | funding decision evt-057642
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 18172854.705775182 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### TITAN 2226

```text
TITAN 2226 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 44.774390714563498154 (OUTPOST); site jobs: 0; inherited service jobs: 0.0; paid local jobs: 0E-10.
Housing capacity proxy: 1703.2940708180812200; required imports (not delivered): 44.774390714563498154.
Founders: 0; births: 0.880138835953709909; deaths: 0.366061146014437750; departures: 0.913763075807418330. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (19 references)
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:2 | owner Axiom | decision evt-018896 | funding RETURN_FUNDED | funding decision evt-018890 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:3 | owner Axiom | decision evt-033340 | funding OWNER_REINVESTMENT | funding decision evt-033332 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:4 | owner Axiom | decision evt-035568 | funding RETURN_FUNDED | funding decision evt-035562 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:5 | owner Axiom | decision evt-048462 | funding OWNER_REINVESTMENT | funding decision evt-048452 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:6 | owner Axiom | decision evt-051423 | funding RETURN_FUNDED | funding decision evt-051417 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:7 | owner Axiom | decision evt-064790 | funding OWNER_REINVESTMENT | funding decision evt-064780 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:8 | owner Axiom | decision evt-068402 | funding RETURN_FUNDED | funding decision evt-068396 | capacity=4, size_class=SMALL, family=METALS, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:10 | owner Axiom | decision evt-086422 | funding RETURN_FUNDED | funding decision evt-086416 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:11 | owner Axiom | decision evt-108836 | funding OWNER_REINVESTMENT | funding decision evt-108828 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:12 | owner Axiom | decision evt-115538 | funding RETURN_FUNDED | funding decision evt-115532 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:13 | owner Axiom | decision evt-123629 | funding OWNER_REINVESTMENT | funding decision evt-123620 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:14 | owner Axiom | decision evt-128822 | funding RETURN_FUNDED | funding decision evt-128816 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:15 | owner Axiom | decision evt-134384 | funding OWNER_REINVESTMENT | funding decision evt-134374 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:16 | owner Axiom | decision evt-138024 | funding RETURN_FUNDED | funding decision evt-138018 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:17 | owner Axiom | decision evt-141472 | funding OWNER_REINVESTMENT | funding decision evt-141461 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:18 | owner Axiom | decision evt-145061 | funding RETURN_FUNDED | funding decision evt-145055 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  METAL_EXPORT_NODE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | family=METALS, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-020101
  Node contributor projects: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER; PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858
  VOLATILE_EXPORT_NODE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-085437
  Node contributor projects: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215
INSTITUTIONS: PRESENT (19 references)
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:2 | owner Axiom | decision evt-018896 | funding RETURN_FUNDED | funding decision evt-018890 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:3 | owner Axiom | decision evt-033340 | funding OWNER_REINVESTMENT | funding decision evt-033332 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:4 | owner Axiom | decision evt-035568 | funding RETURN_FUNDED | funding decision evt-035562 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:5 | owner Axiom | decision evt-048462 | funding OWNER_REINVESTMENT | funding decision evt-048452 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:6 | owner Axiom | decision evt-051423 | funding RETURN_FUNDED | funding decision evt-051417 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:7 | owner Axiom | decision evt-064790 | funding OWNER_REINVESTMENT | funding decision evt-064780 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:8 | owner Axiom | decision evt-068402 | funding RETURN_FUNDED | funding decision evt-068396 | family=METALS
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:10 | owner Axiom | decision evt-086422 | funding RETURN_FUNDED | funding decision evt-086416 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:11 | owner Axiom | decision evt-108836 | funding OWNER_REINVESTMENT | funding decision evt-108828 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:12 | owner Axiom | decision evt-115538 | funding RETURN_FUNDED | funding decision evt-115532 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:13 | owner Axiom | decision evt-123629 | funding OWNER_REINVESTMENT | funding decision evt-123620 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:14 | owner Axiom | decision evt-128822 | funding RETURN_FUNDED | funding decision evt-128816 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:15 | owner Axiom | decision evt-134384 | funding OWNER_REINVESTMENT | funding decision evt-134374 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:16 | owner Axiom | decision evt-138024 | funding RETURN_FUNDED | funding decision evt-138018 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:17 | owner Axiom | decision evt-141472 | funding OWNER_REINVESTMENT | funding decision evt-141461 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:081_TITAN_Axiom:FURTHER:18 | owner Axiom | decision evt-145061 | funding RETURN_FUNDED | funding decision evt-145055 | family=VOLATILES
POPULATIONS: PRESENT (19 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:10 | owner Axiom | decision evt-086422 | funding RETURN_FUNDED | funding decision evt-086416 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:11 | owner Axiom | decision evt-108836 | funding OWNER_REINVESTMENT | funding decision evt-108828 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:12 | owner Axiom | decision evt-115538 | funding RETURN_FUNDED | funding decision evt-115532 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:13 | owner Axiom | decision evt-123629 | funding OWNER_REINVESTMENT | funding decision evt-123620 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:14 | owner Axiom | decision evt-128822 | funding RETURN_FUNDED | funding decision evt-128816 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:15 | owner Axiom | decision evt-134384 | funding OWNER_REINVESTMENT | funding decision evt-134374 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:16 | owner Axiom | decision evt-138024 | funding RETURN_FUNDED | funding decision evt-138018 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:17 | owner Axiom | decision evt-141472 | funding OWNER_REINVESTMENT | funding decision evt-141461 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:18 | owner Axiom | decision evt-145061 | funding RETURN_FUNDED | funding decision evt-145055 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:1 | owner Axiom | decision evt-017864 | funding OWNER_REINVESTMENT | funding decision evt-017858 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:2 | owner Axiom | decision evt-018896 | funding RETURN_FUNDED | funding decision evt-018890 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:3 | owner Axiom | decision evt-033340 | funding OWNER_REINVESTMENT | funding decision evt-033332 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:4 | owner Axiom | decision evt-035568 | funding RETURN_FUNDED | funding decision evt-035562 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:5 | owner Axiom | decision evt-048462 | funding OWNER_REINVESTMENT | funding decision evt-048452 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:6 | owner Axiom | decision evt-051423 | funding RETURN_FUNDED | funding decision evt-051417 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:7 | owner Axiom | decision evt-064790 | funding OWNER_REINVESTMENT | funding decision evt-064780 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:8 | owner Axiom | decision evt-068402 | funding RETURN_FUNDED | funding decision evt-068396 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom:FURTHER:9 | owner Axiom | decision evt-078227 | funding OWNER_REINVESTMENT | funding decision evt-078215 | contributing project; no separate demographic decision
  METAL_EXTRACTION_SITE: PORTFOLIO:081_TITAN_Axiom | owner Axiom | decision evt-001149 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
FLOWS: NONE_HERE (0 references)
LOCAL_CAPACITY: PRESENT (16 references)
  INSTALLED_CAPACITY: local-capacity:TITAN:food:2067 | owner settlement:TITAN | decision evt-023913 | funding SETTLEMENT_INVESTMENT | funding decision evt-023913 | capacity=75, need=food
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2067 | owner settlement:TITAN | decision evt-023915 | funding SETTLEMENT_INVESTMENT | funding decision evt-023915 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:repair:2067 | owner settlement:TITAN | decision evt-023917 | funding SETTLEMENT_INVESTMENT | funding decision evt-023917 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2069 | owner settlement:TITAN | decision evt-027257 | funding SETTLEMENT_INVESTMENT | funding decision evt-027257 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:repair:2070 | owner settlement:TITAN | decision evt-029125 | funding SETTLEMENT_INVESTMENT | funding decision evt-029125 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2072 | owner settlement:TITAN | decision evt-033253 | funding SETTLEMENT_INVESTMENT | funding decision evt-033253 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:food:2073 | owner settlement:TITAN | decision evt-035470 | funding SETTLEMENT_INVESTMENT | funding decision evt-035470 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2075 | owner settlement:TITAN | decision evt-040247 | funding SETTLEMENT_INVESTMENT | funding decision evt-040247 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2076 | owner settlement:TITAN | decision evt-042805 | funding SETTLEMENT_INVESTMENT | funding decision evt-042805 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2077 | owner settlement:TITAN | decision evt-045522 | funding SETTLEMENT_INVESTMENT | funding decision evt-045522 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2078 | owner settlement:TITAN | decision evt-048344 | funding SETTLEMENT_INVESTMENT | funding decision evt-048344 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2079 | owner settlement:TITAN | decision evt-051283 | funding SETTLEMENT_INVESTMENT | funding decision evt-051283 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:TITAN:repair:2081 | owner settlement:TITAN | decision evt-057642 | funding SETTLEMENT_INVESTMENT | funding decision evt-057642 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:TITAN:food:2113 | owner settlement:TITAN | decision evt-126935 | funding SETTLEMENT_INVESTMENT | funding decision evt-126935 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:TITAN:water:2113 | owner settlement:TITAN | decision evt-126938 | funding SETTLEMENT_INVESTMENT | funding decision evt-126938 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:TITAN:services:2113 | owner settlement:TITAN | decision evt-126940 | funding SETTLEMENT_INVESTMENT | funding decision evt-126940 | capacity=25, need=services
  food: demand 45.174076100431644325; installed capacity 125; pending before new starts 0; unmet -79.825923899568355675; paid jobs 0E-10
  water: demand 45.174076100431644325; installed capacity 125; pending before new starts 0; unmet -79.825923899568355675; paid jobs 0E-10
  services: demand 45.174076100431644325; installed capacity 125; pending before new starts 0; unmet -79.825923899568355675; paid jobs 0E-10
  repair: demand 11.29351902510791108125; installed capacity 30; pending before new starts 0; unmet -18.70648097489208891875; paid jobs 0E-10
  food capacity decision links: local-capacity:TITAN:food:2067 | owner settlement:TITAN | decision evt-023913 | funding SETTLEMENT_INVESTMENT | funding decision evt-023913; local-capacity:TITAN:food:2073 | owner settlement:TITAN | decision evt-035470 | funding SETTLEMENT_INVESTMENT | funding decision evt-035470; local-capacity:TITAN:food:2113 | owner settlement:TITAN | decision evt-126935 | funding SETTLEMENT_INVESTMENT | funding decision evt-126935
  water capacity decision links: local-capacity:TITAN:water:2067 | owner settlement:TITAN | decision evt-023915 | funding SETTLEMENT_INVESTMENT | funding decision evt-023915; local-capacity:TITAN:water:2069 | owner settlement:TITAN | decision evt-027257 | funding SETTLEMENT_INVESTMENT | funding decision evt-027257; local-capacity:TITAN:water:2072 | owner settlement:TITAN | decision evt-033253 | funding SETTLEMENT_INVESTMENT | funding decision evt-033253; local-capacity:TITAN:water:2075 | owner settlement:TITAN | decision evt-040247 | funding SETTLEMENT_INVESTMENT | funding decision evt-040247; local-capacity:TITAN:water:2113 | owner settlement:TITAN | decision evt-126938 | funding SETTLEMENT_INVESTMENT | funding decision evt-126938
  services capacity decision links: local-capacity:TITAN:services:2076 | owner settlement:TITAN | decision evt-042805 | funding SETTLEMENT_INVESTMENT | funding decision evt-042805; local-capacity:TITAN:services:2077 | owner settlement:TITAN | decision evt-045522 | funding SETTLEMENT_INVESTMENT | funding decision evt-045522; local-capacity:TITAN:services:2078 | owner settlement:TITAN | decision evt-048344 | funding SETTLEMENT_INVESTMENT | funding decision evt-048344; local-capacity:TITAN:services:2079 | owner settlement:TITAN | decision evt-051283 | funding SETTLEMENT_INVESTMENT | funding decision evt-051283; local-capacity:TITAN:services:2113 | owner settlement:TITAN | decision evt-126940 | funding SETTLEMENT_INVESTMENT | funding decision evt-126940
  repair capacity decision links: local-capacity:TITAN:repair:2067 | owner settlement:TITAN | decision evt-023917 | funding SETTLEMENT_INVESTMENT | funding decision evt-023917; local-capacity:TITAN:repair:2070 | owner settlement:TITAN | decision evt-029125 | funding SETTLEMENT_INVESTMENT | funding decision evt-029125; local-capacity:TITAN:repair:2081 | owner settlement:TITAN | decision evt-057642 | funding SETTLEMENT_INVESTMENT | funding decision evt-057642
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 18172854.705775182 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### MARS 2050

```text
MARS 2050 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 31.745519534781072709 (OUTPOST); site jobs: 20; inherited service jobs: 10.0; paid local jobs: 1.57933615560.
Housing capacity proxy: 78.8352315712355600; required imports (not delivered): 31.745519534781072709.
Founders: 0; births: 0.451023827377131162; deaths: 0.288835911926956232; departures: 0.003391497534307606. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (1 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: PRESENT (1 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001810
  Node contributor projects: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER
INSTITUTIONS: PRESENT (1 references)
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
POPULATIONS: PRESENT (2 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:MARS:repair:2043 | owner settlement:MARS | decision evt-003826 | funding SETTLEMENT_INVESTMENT | funding decision evt-003826 | contributing project; no separate demographic decision
FLOWS: PRESENT (1 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-007676, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: PRESENT (1 references)
  INSTALLED_CAPACITY: local-capacity:MARS:repair:2043 | owner settlement:MARS | decision evt-003826 | funding SETTLEMENT_INVESTMENT | funding decision evt-003826 | capacity=10, need=repair
Local capacity under construction: local-capacity:MARS:water:2050 | owner settlement:MARS | decision evt-008153 | funding SETTLEMENT_INVESTMENT | funding decision evt-008153
  food: demand 31.586723116865205385; installed capacity 0; pending before new starts 0; unmet 31.586723116865205385; paid jobs 0E-10
  water: demand 31.586723116865205385; installed capacity 0; pending before new starts 0; unmet 31.586723116865205385; paid jobs 0E-10
  services: demand 31.586723116865205385; installed capacity 0; pending before new starts 0; unmet 31.586723116865205385; paid jobs 0E-10
  repair: demand 7.89668077921630134625; installed capacity 10; pending before new starts 0; unmet -2.10331922078369865375; paid jobs 1.57933615560
  water capacity decision links: local-capacity:MARS:water:2050 | owner settlement:MARS | decision evt-008153 | funding SETTLEMENT_INVESTMENT | funding decision evt-008153
  repair capacity decision links: local-capacity:MARS:repair:2043 | owner settlement:MARS | decision evt-003826 | funding SETTLEMENT_INVESTMENT | funding decision evt-003826
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 56448307.50018367646 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### MARS 2100

```text
MARS 2100 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 46.266875404181478159 (OUTPOST); site jobs: 20; inherited service jobs: 10.0; paid local jobs: 8.470570766250.
Housing capacity proxy: 788.3523157123556000; required imports (not delivered): 46.266875404181478159.
Founders: 0; births: 0.868125513456716335; deaths: 0.377600399891050104; departures: 0.159108257916968942. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (10 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:1 | owner Interlune | decision evt-017884 | funding OWNER_REINVESTMENT | funding decision evt-017878 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:2 | owner Interlune | decision evt-021190 | funding RETURN_FUNDED | funding decision evt-021184 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:3 | owner Interlune | decision evt-035580 | funding OWNER_REINVESTMENT | funding decision evt-035572 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:4 | owner Interlune | decision evt-037906 | funding RETURN_FUNDED | funding decision evt-037900 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:5 | owner Interlune | decision evt-051468 | funding OWNER_REINVESTMENT | funding decision evt-051459 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:6 | owner Interlune | decision evt-057759 | funding RETURN_FUNDED | funding decision evt-057753 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:7 | owner Interlune | decision evt-064837 | funding OWNER_REINVESTMENT | funding decision evt-064826 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:8 | owner Interlune | decision evt-071937 | funding RETURN_FUNDED | funding decision evt-071931 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | capacity=5, size_class=SMALL, family=ORGANICS, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001810
  Node contributor projects: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER
  ORGANIC_MATERIAL_EXPORT_NODE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | family=ORGANICS, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-085458
  Node contributor projects: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259
INSTITUTIONS: PRESENT (10 references)
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:1 | owner Interlune | decision evt-017884 | funding OWNER_REINVESTMENT | funding decision evt-017878 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:2 | owner Interlune | decision evt-021190 | funding RETURN_FUNDED | funding decision evt-021184 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:3 | owner Interlune | decision evt-035580 | funding OWNER_REINVESTMENT | funding decision evt-035572 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:4 | owner Interlune | decision evt-037906 | funding RETURN_FUNDED | funding decision evt-037900 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:5 | owner Interlune | decision evt-051468 | funding OWNER_REINVESTMENT | funding decision evt-051459 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:6 | owner Interlune | decision evt-057759 | funding RETURN_FUNDED | funding decision evt-057753 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:7 | owner Interlune | decision evt-064837 | funding OWNER_REINVESTMENT | funding decision evt-064826 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:8 | owner Interlune | decision evt-071937 | funding RETURN_FUNDED | funding decision evt-071931 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | family=ORGANICS
POPULATIONS: PRESENT (12 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:1 | owner Interlune | decision evt-017884 | funding OWNER_REINVESTMENT | funding decision evt-017878 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:2 | owner Interlune | decision evt-021190 | funding RETURN_FUNDED | funding decision evt-021184 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:3 | owner Interlune | decision evt-035580 | funding OWNER_REINVESTMENT | funding decision evt-035572 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:4 | owner Interlune | decision evt-037906 | funding RETURN_FUNDED | funding decision evt-037900 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:5 | owner Interlune | decision evt-051468 | funding OWNER_REINVESTMENT | funding decision evt-051459 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:6 | owner Interlune | decision evt-057759 | funding RETURN_FUNDED | funding decision evt-057753 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:7 | owner Interlune | decision evt-064837 | funding OWNER_REINVESTMENT | funding decision evt-064826 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:8 | owner Interlune | decision evt-071937 | funding RETURN_FUNDED | funding decision evt-071931 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:MARS:food:2061 | owner settlement:MARS | decision evt-016819 | funding SETTLEMENT_INVESTMENT | funding decision evt-016819 | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:MARS:food:2066 | owner settlement:MARS | decision evt-022399 | funding SETTLEMENT_INVESTMENT | funding decision evt-022399 | contributing project; no separate demographic decision
FLOWS: PRESENT (1 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | family=ORGANICS, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-103940, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: PRESENT (8 references)
  INSTALLED_CAPACITY: local-capacity:MARS:repair:2043 | owner settlement:MARS | decision evt-003826 | funding SETTLEMENT_INVESTMENT | funding decision evt-003826 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:MARS:water:2050 | owner settlement:MARS | decision evt-008153 | funding SETTLEMENT_INVESTMENT | funding decision evt-008153 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MARS:water:2055 | owner settlement:MARS | decision evt-011844 | funding SETTLEMENT_INVESTMENT | funding decision evt-011844 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MARS:food:2061 | owner settlement:MARS | decision evt-016819 | funding SETTLEMENT_INVESTMENT | funding decision evt-016819 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MARS:food:2066 | owner settlement:MARS | decision evt-022399 | funding SETTLEMENT_INVESTMENT | funding decision evt-022399 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MARS:services:2069 | owner settlement:MARS | decision evt-027151 | funding SETTLEMENT_INVESTMENT | funding decision evt-027151 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MARS:services:2071 | owner settlement:MARS | decision evt-031030 | funding SETTLEMENT_INVESTMENT | funding decision evt-031030 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MARS:repair:2083 | owner settlement:MARS | decision evt-064451 | funding SETTLEMENT_INVESTMENT | funding decision evt-064451 | capacity=10, need=repair
  food: demand 45.935458548532780870; installed capacity 50; pending before new starts 0; unmet -4.064541451467219130; paid jobs 8.470570766250
  water: demand 45.935458548532780870; installed capacity 50; pending before new starts 0; unmet -4.064541451467219130; paid jobs 0E-10
  services: demand 45.935458548532780870; installed capacity 50; pending before new starts 0; unmet -4.064541451467219130; paid jobs 0E-10
  repair: demand 11.48386463713319521750; installed capacity 20; pending before new starts 0; unmet -8.51613536286680478250; paid jobs 0E-10
  food capacity decision links: local-capacity:MARS:food:2061 | owner settlement:MARS | decision evt-016819 | funding SETTLEMENT_INVESTMENT | funding decision evt-016819; local-capacity:MARS:food:2066 | owner settlement:MARS | decision evt-022399 | funding SETTLEMENT_INVESTMENT | funding decision evt-022399
  water capacity decision links: local-capacity:MARS:water:2050 | owner settlement:MARS | decision evt-008153 | funding SETTLEMENT_INVESTMENT | funding decision evt-008153; local-capacity:MARS:water:2055 | owner settlement:MARS | decision evt-011844 | funding SETTLEMENT_INVESTMENT | funding decision evt-011844
  services capacity decision links: local-capacity:MARS:services:2069 | owner settlement:MARS | decision evt-027151 | funding SETTLEMENT_INVESTMENT | funding decision evt-027151; local-capacity:MARS:services:2071 | owner settlement:MARS | decision evt-031030 | funding SETTLEMENT_INVESTMENT | funding decision evt-031030
  repair capacity decision links: local-capacity:MARS:repair:2043 | owner settlement:MARS | decision evt-003826 | funding SETTLEMENT_INVESTMENT | funding decision evt-003826; local-capacity:MARS:repair:2083 | owner settlement:MARS | decision evt-064451 | funding SETTLEMENT_INVESTMENT | funding decision evt-064451
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 56448307.50018367646 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### MARS 2226

```text
MARS 2226 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 28.990070022183789741 (OUTPOST); site jobs: 0; inherited service jobs: 0.0; paid local jobs: 0E-10.
Housing capacity proxy: 1340.1989367110045200; required imports (not delivered): 28.990070022183789741.
Founders: 0; births: 0.572423503675393222; deaths: 0.236464237319885339; departures: 0.591634082085383464. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (17 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:1 | owner Interlune | decision evt-017884 | funding OWNER_REINVESTMENT | funding decision evt-017878 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:2 | owner Interlune | decision evt-021190 | funding RETURN_FUNDED | funding decision evt-021184 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:3 | owner Interlune | decision evt-035580 | funding OWNER_REINVESTMENT | funding decision evt-035572 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:4 | owner Interlune | decision evt-037906 | funding RETURN_FUNDED | funding decision evt-037900 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:5 | owner Interlune | decision evt-051468 | funding OWNER_REINVESTMENT | funding decision evt-051459 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:6 | owner Interlune | decision evt-057759 | funding RETURN_FUNDED | funding decision evt-057753 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:7 | owner Interlune | decision evt-064837 | funding OWNER_REINVESTMENT | funding decision evt-064826 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:8 | owner Interlune | decision evt-071937 | funding RETURN_FUNDED | funding decision evt-071931 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:10 | owner Interlune | decision evt-110553 | funding RETURN_FUNDED | funding decision evt-110547 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:11 | owner Interlune | decision evt-121926 | funding OWNER_REINVESTMENT | funding decision evt-121916 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:12 | owner Interlune | decision evt-139715 | funding OWNER_REINVESTMENT | funding decision evt-139707 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:13 | owner Interlune | decision evt-141495 | funding RETURN_FUNDED | funding decision evt-141489 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:14 | owner Interlune | decision evt-153365 | funding OWNER_REINVESTMENT | funding decision evt-153356 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:15 | owner Interlune | decision evt-154830 | funding RETURN_FUNDED | funding decision evt-154824 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:16 | owner Interlune | decision evt-160347 | funding OWNER_REINVESTMENT | funding decision evt-160337 | capacity=5, size_class=SMALL, family=ORGANICS, no commissioning/sale this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001810
  Node contributor projects: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER
  ORGANIC_MATERIAL_EXPORT_NODE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | family=ORGANICS, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-085458
  Node contributor projects: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259
INSTITUTIONS: PRESENT (17 references)
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:1 | owner Interlune | decision evt-017884 | funding OWNER_REINVESTMENT | funding decision evt-017878 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:2 | owner Interlune | decision evt-021190 | funding RETURN_FUNDED | funding decision evt-021184 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:3 | owner Interlune | decision evt-035580 | funding OWNER_REINVESTMENT | funding decision evt-035572 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:4 | owner Interlune | decision evt-037906 | funding RETURN_FUNDED | funding decision evt-037900 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:5 | owner Interlune | decision evt-051468 | funding OWNER_REINVESTMENT | funding decision evt-051459 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:6 | owner Interlune | decision evt-057759 | funding RETURN_FUNDED | funding decision evt-057753 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:7 | owner Interlune | decision evt-064837 | funding OWNER_REINVESTMENT | funding decision evt-064826 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:8 | owner Interlune | decision evt-071937 | funding RETURN_FUNDED | funding decision evt-071931 | family=VOLATILES
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | family=ORGANICS
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:10 | owner Interlune | decision evt-110553 | funding RETURN_FUNDED | funding decision evt-110547 | family=ORGANICS
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:11 | owner Interlune | decision evt-121926 | funding OWNER_REINVESTMENT | funding decision evt-121916 | family=ORGANICS
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:12 | owner Interlune | decision evt-139715 | funding OWNER_REINVESTMENT | funding decision evt-139707 | family=ORGANICS
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:13 | owner Interlune | decision evt-141495 | funding RETURN_FUNDED | funding decision evt-141489 | family=ORGANICS
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:14 | owner Interlune | decision evt-153365 | funding OWNER_REINVESTMENT | funding decision evt-153356 | family=ORGANICS
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:15 | owner Interlune | decision evt-154830 | funding RETURN_FUNDED | funding decision evt-154824 | family=ORGANICS
  COMPANY_PRESENCE: PORTFOLIO:048_MARS_Interlune:FURTHER:16 | owner Interlune | decision evt-160347 | funding OWNER_REINVESTMENT | funding decision evt-160337 | family=ORGANICS
POPULATIONS: PRESENT (17 references)
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:10 | owner Interlune | decision evt-110553 | funding RETURN_FUNDED | funding decision evt-110547 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:11 | owner Interlune | decision evt-121926 | funding OWNER_REINVESTMENT | funding decision evt-121916 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:12 | owner Interlune | decision evt-139715 | funding OWNER_REINVESTMENT | funding decision evt-139707 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:13 | owner Interlune | decision evt-141495 | funding RETURN_FUNDED | funding decision evt-141489 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:14 | owner Interlune | decision evt-153365 | funding OWNER_REINVESTMENT | funding decision evt-153356 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:15 | owner Interlune | decision evt-154830 | funding RETURN_FUNDED | funding decision evt-154824 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:16 | owner Interlune | decision evt-160347 | funding OWNER_REINVESTMENT | funding decision evt-160337 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:1 | owner Interlune | decision evt-017884 | funding OWNER_REINVESTMENT | funding decision evt-017878 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:2 | owner Interlune | decision evt-021190 | funding RETURN_FUNDED | funding decision evt-021184 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:3 | owner Interlune | decision evt-035580 | funding OWNER_REINVESTMENT | funding decision evt-035572 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:4 | owner Interlune | decision evt-037906 | funding RETURN_FUNDED | funding decision evt-037900 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:5 | owner Interlune | decision evt-051468 | funding OWNER_REINVESTMENT | funding decision evt-051459 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:6 | owner Interlune | decision evt-057759 | funding RETURN_FUNDED | funding decision evt-057753 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:7 | owner Interlune | decision evt-064837 | funding OWNER_REINVESTMENT | funding decision evt-064826 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:8 | owner Interlune | decision evt-071937 | funding RETURN_FUNDED | funding decision evt-071931 | contributing project; no separate demographic decision
  ORGANIC_MATERIAL_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune:FURTHER:9 | owner Interlune | decision evt-078270 | funding OWNER_REINVESTMENT | funding decision evt-078259 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:048_MARS_Interlune | owner Interlune | decision evt-001189 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
FLOWS: NONE_HERE (0 references)
LOCAL_CAPACITY: PRESENT (11 references)
  INSTALLED_CAPACITY: local-capacity:MARS:repair:2043 | owner settlement:MARS | decision evt-003826 | funding SETTLEMENT_INVESTMENT | funding decision evt-003826 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:MARS:water:2050 | owner settlement:MARS | decision evt-008153 | funding SETTLEMENT_INVESTMENT | funding decision evt-008153 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MARS:water:2055 | owner settlement:MARS | decision evt-011844 | funding SETTLEMENT_INVESTMENT | funding decision evt-011844 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MARS:food:2061 | owner settlement:MARS | decision evt-016819 | funding SETTLEMENT_INVESTMENT | funding decision evt-016819 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MARS:food:2066 | owner settlement:MARS | decision evt-022399 | funding SETTLEMENT_INVESTMENT | funding decision evt-022399 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MARS:services:2069 | owner settlement:MARS | decision evt-027151 | funding SETTLEMENT_INVESTMENT | funding decision evt-027151 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MARS:services:2071 | owner settlement:MARS | decision evt-031030 | funding SETTLEMENT_INVESTMENT | funding decision evt-031030 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MARS:repair:2083 | owner settlement:MARS | decision evt-064451 | funding SETTLEMENT_INVESTMENT | funding decision evt-064451 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:MARS:food:2110 | owner settlement:MARS | decision evt-121737 | funding SETTLEMENT_INVESTMENT | funding decision evt-121737 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MARS:water:2110 | owner settlement:MARS | decision evt-121740 | funding SETTLEMENT_INVESTMENT | funding decision evt-121740 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MARS:services:2110 | owner settlement:MARS | decision evt-121742 | funding SETTLEMENT_INVESTMENT | funding decision evt-121742 | capacity=25, need=services
  food: demand 29.245744837913665322; installed capacity 75; pending before new starts 0; unmet -45.754255162086334678; paid jobs 0E-10
  water: demand 29.245744837913665322; installed capacity 75; pending before new starts 0; unmet -45.754255162086334678; paid jobs 0E-10
  services: demand 29.245744837913665322; installed capacity 75; pending before new starts 0; unmet -45.754255162086334678; paid jobs 0E-10
  repair: demand 7.31143620947841633050; installed capacity 20; pending before new starts 0; unmet -12.68856379052158366950; paid jobs 0E-10
  food capacity decision links: local-capacity:MARS:food:2061 | owner settlement:MARS | decision evt-016819 | funding SETTLEMENT_INVESTMENT | funding decision evt-016819; local-capacity:MARS:food:2066 | owner settlement:MARS | decision evt-022399 | funding SETTLEMENT_INVESTMENT | funding decision evt-022399; local-capacity:MARS:food:2110 | owner settlement:MARS | decision evt-121737 | funding SETTLEMENT_INVESTMENT | funding decision evt-121737
  water capacity decision links: local-capacity:MARS:water:2050 | owner settlement:MARS | decision evt-008153 | funding SETTLEMENT_INVESTMENT | funding decision evt-008153; local-capacity:MARS:water:2055 | owner settlement:MARS | decision evt-011844 | funding SETTLEMENT_INVESTMENT | funding decision evt-011844; local-capacity:MARS:water:2110 | owner settlement:MARS | decision evt-121740 | funding SETTLEMENT_INVESTMENT | funding decision evt-121740
  services capacity decision links: local-capacity:MARS:services:2069 | owner settlement:MARS | decision evt-027151 | funding SETTLEMENT_INVESTMENT | funding decision evt-027151; local-capacity:MARS:services:2071 | owner settlement:MARS | decision evt-031030 | funding SETTLEMENT_INVESTMENT | funding decision evt-031030; local-capacity:MARS:services:2110 | owner settlement:MARS | decision evt-121742 | funding SETTLEMENT_INVESTMENT | funding decision evt-121742
  repair capacity decision links: local-capacity:MARS:repair:2043 | owner settlement:MARS | decision evt-003826 | funding SETTLEMENT_INVESTMENT | funding decision evt-003826; local-capacity:MARS:repair:2083 | owner settlement:MARS | decision evt-064451 | funding SETTLEMENT_INVESTMENT | funding decision evt-064451
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 56448307.50018367646 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### MOON 2050

```text
MOON 2050 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 31.737255290723366759 (OUTPOST); site jobs: 20; inherited service jobs: 10.0; paid local jobs: 1.57895605280.
Housing capacity proxy: 78.4184564971493600; required imports (not delivered): 31.737255290723366759.
Founders: 0; births: 0.450261903188978138; deaths: 0.288897072037373278; departures: 0.003230596692313607. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (1 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: PRESENT (1 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001820
  Node contributor projects: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER
INSTITUTIONS: PRESENT (1 references)
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
POPULATIONS: PRESENT (2 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:MOON:repair:2043 | owner settlement:MOON | decision evt-003831 | funding SETTLEMENT_INVESTMENT | funding decision evt-003831 | contributing project; no separate demographic decision
FLOWS: PRESENT (1 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-007686, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: PRESENT (1 references)
  INSTALLED_CAPACITY: local-capacity:MOON:repair:2043 | owner settlement:MOON | decision evt-003831 | funding SETTLEMENT_INVESTMENT | funding decision evt-003831 | capacity=10, need=repair
Local capacity under construction: local-capacity:MOON:water:2050 | owner settlement:MOON | decision evt-008164 | funding SETTLEMENT_INVESTMENT | funding decision evt-008164
  food: demand 31.579121056264075506; installed capacity 0; pending before new starts 0; unmet 31.579121056264075506; paid jobs 0E-10
  water: demand 31.579121056264075506; installed capacity 0; pending before new starts 0; unmet 31.579121056264075506; paid jobs 0E-10
  services: demand 31.579121056264075506; installed capacity 0; pending before new starts 0; unmet 31.579121056264075506; paid jobs 0E-10
  repair: demand 7.89478026406601887650; installed capacity 10; pending before new starts 0; unmet -2.10521973593398112350; paid jobs 1.57895605280
  water capacity decision links: local-capacity:MOON:water:2050 | owner settlement:MOON | decision evt-008164 | funding SETTLEMENT_INVESTMENT | funding decision evt-008164
  repair capacity decision links: local-capacity:MOON:repair:2043 | owner settlement:MOON | decision evt-003831 | funding SETTLEMENT_INVESTMENT | funding decision evt-003831
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 14960262.236161033556 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### MOON 2100

```text
MOON 2100 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 47.562039797868422806 (OUTPOST); site jobs: 24; inherited service jobs: 12.0; paid local jobs: 7.411596749250.
Housing capacity proxy: 784.1845649714936000; required imports (not delivered): 47.562039797868422806.
Founders: 0; births: 0.889430786242133843; deaths: 0.387855856197776735; departures: 0.084702919359559649. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (10 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:1 | owner STATE:KOR | decision evt-017894 | funding OWNER_REINVESTMENT | funding decision evt-017888 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:2 | owner STATE:KOR | decision evt-024001 | funding RETURN_FUNDED | funding decision evt-023995 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:3 | owner STATE:KOR | decision evt-035592 | funding OWNER_REINVESTMENT | funding decision evt-035584 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:4 | owner STATE:KOR | decision evt-048485 | funding RETURN_FUNDED | funding decision evt-048479 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:5 | owner STATE:KOR | decision evt-054541 | funding OWNER_REINVESTMENT | funding decision evt-054532 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:6 | owner STATE:KOR | decision evt-068417 | funding OWNER_REINVESTMENT | funding decision evt-068406 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:7 | owner STATE:KOR | decision evt-071947 | funding RETURN_FUNDED | funding decision evt-071941 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:8 | owner STATE:KOR | decision evt-081196 | funding OWNER_REINVESTMENT | funding decision evt-081185 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | capacity=6, size_class=SMALL, family=SILICATES, commissioning/sale activity this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001820
  Node contributor projects: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER
  SILICATE_EXPORT_NODE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | family=SILICATES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-089832
  Node contributor projects: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011
INSTITUTIONS: PRESENT (10 references)
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:1 | owner STATE:KOR | decision evt-017894 | funding OWNER_REINVESTMENT | funding decision evt-017888 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:2 | owner STATE:KOR | decision evt-024001 | funding RETURN_FUNDED | funding decision evt-023995 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:3 | owner STATE:KOR | decision evt-035592 | funding OWNER_REINVESTMENT | funding decision evt-035584 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:4 | owner STATE:KOR | decision evt-048485 | funding RETURN_FUNDED | funding decision evt-048479 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:5 | owner STATE:KOR | decision evt-054541 | funding OWNER_REINVESTMENT | funding decision evt-054532 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:6 | owner STATE:KOR | decision evt-068417 | funding OWNER_REINVESTMENT | funding decision evt-068406 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:7 | owner STATE:KOR | decision evt-071947 | funding RETURN_FUNDED | funding decision evt-071941 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:8 | owner STATE:KOR | decision evt-081196 | funding OWNER_REINVESTMENT | funding decision evt-081185 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | family=SILICATES
POPULATIONS: PRESENT (12 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:1 | owner STATE:KOR | decision evt-017894 | funding OWNER_REINVESTMENT | funding decision evt-017888 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:2 | owner STATE:KOR | decision evt-024001 | funding RETURN_FUNDED | funding decision evt-023995 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:3 | owner STATE:KOR | decision evt-035592 | funding OWNER_REINVESTMENT | funding decision evt-035584 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:4 | owner STATE:KOR | decision evt-048485 | funding RETURN_FUNDED | funding decision evt-048479 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:5 | owner STATE:KOR | decision evt-054541 | funding OWNER_REINVESTMENT | funding decision evt-054532 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:6 | owner STATE:KOR | decision evt-068417 | funding OWNER_REINVESTMENT | funding decision evt-068406 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:7 | owner STATE:KOR | decision evt-071947 | funding RETURN_FUNDED | funding decision evt-071941 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:8 | owner STATE:KOR | decision evt-081196 | funding OWNER_REINVESTMENT | funding decision evt-081185 | contributing project; no separate demographic decision
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:MOON:food:2061 | owner settlement:MOON | decision evt-016837 | funding SETTLEMENT_INVESTMENT | funding decision evt-016837 | contributing project; no separate demographic decision
  INSTALLED_CAPACITY: local-capacity:MOON:food:2066 | owner settlement:MOON | decision evt-022423 | funding SETTLEMENT_INVESTMENT | funding decision evt-022423 | contributing project; no separate demographic decision
FLOWS: PRESENT (1 references)
  SALE_SHIPMENT_COUNT: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | family=SILICATES, quantity=2, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, sale_transaction_ref=tx-104000, destination_market=earth_market, shipment_count=1
LOCAL_CAPACITY: PRESENT (8 references)
  INSTALLED_CAPACITY: local-capacity:MOON:repair:2043 | owner settlement:MOON | decision evt-003831 | funding SETTLEMENT_INVESTMENT | funding decision evt-003831 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:MOON:water:2050 | owner settlement:MOON | decision evt-008164 | funding SETTLEMENT_INVESTMENT | funding decision evt-008164 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MOON:water:2055 | owner settlement:MOON | decision evt-011861 | funding SETTLEMENT_INVESTMENT | funding decision evt-011861 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MOON:food:2061 | owner settlement:MOON | decision evt-016837 | funding SETTLEMENT_INVESTMENT | funding decision evt-016837 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MOON:food:2066 | owner settlement:MOON | decision evt-022423 | funding SETTLEMENT_INVESTMENT | funding decision evt-022423 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MOON:services:2069 | owner settlement:MOON | decision evt-027177 | funding SETTLEMENT_INVESTMENT | funding decision evt-027177 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MOON:services:2071 | owner settlement:MOON | decision evt-031060 | funding SETTLEMENT_INVESTMENT | funding decision evt-031060 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MOON:repair:2084 | owner settlement:MOON | decision evt-068126 | funding SETTLEMENT_INVESTMENT | funding decision evt-068126 | capacity=10, need=repair
  food: demand 47.145167787183625347; installed capacity 50; pending before new starts 0; unmet -2.854832212816374653; paid jobs 7.411596749250
  water: demand 47.145167787183625347; installed capacity 50; pending before new starts 0; unmet -2.854832212816374653; paid jobs 0E-10
  services: demand 47.145167787183625347; installed capacity 50; pending before new starts 0; unmet -2.854832212816374653; paid jobs 0E-10
  repair: demand 11.78629194679590633675; installed capacity 20; pending before new starts 0; unmet -8.21370805320409366325; paid jobs 0E-10
  food capacity decision links: local-capacity:MOON:food:2061 | owner settlement:MOON | decision evt-016837 | funding SETTLEMENT_INVESTMENT | funding decision evt-016837; local-capacity:MOON:food:2066 | owner settlement:MOON | decision evt-022423 | funding SETTLEMENT_INVESTMENT | funding decision evt-022423
  water capacity decision links: local-capacity:MOON:water:2050 | owner settlement:MOON | decision evt-008164 | funding SETTLEMENT_INVESTMENT | funding decision evt-008164; local-capacity:MOON:water:2055 | owner settlement:MOON | decision evt-011861 | funding SETTLEMENT_INVESTMENT | funding decision evt-011861
  services capacity decision links: local-capacity:MOON:services:2069 | owner settlement:MOON | decision evt-027177 | funding SETTLEMENT_INVESTMENT | funding decision evt-027177; local-capacity:MOON:services:2071 | owner settlement:MOON | decision evt-031060 | funding SETTLEMENT_INVESTMENT | funding decision evt-031060
  repair capacity decision links: local-capacity:MOON:repair:2043 | owner settlement:MOON | decision evt-003831 | funding SETTLEMENT_INVESTMENT | funding decision evt-003831; local-capacity:MOON:repair:2084 | owner settlement:MOON | decision evt-068126 | funding SETTLEMENT_INVESTMENT | funding decision evt-068126
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 14960262.236161033556 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### MOON 2226

```text
MOON 2226 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 31.932917194302119640 (OUTPOST); site jobs: 0; inherited service jobs: 0.0; paid local jobs: 0E-10.
Housing capacity proxy: 1254.6953039543897600; required imports (not delivered): 31.932917194302119640.
Founders: 0; births: 0.628216184380988416; deaths: 0.260965062241418742; departures: 0.651692187638818768. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: PRESENT (16 references)
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:1 | owner STATE:KOR | decision evt-017894 | funding OWNER_REINVESTMENT | funding decision evt-017888 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:2 | owner STATE:KOR | decision evt-024001 | funding RETURN_FUNDED | funding decision evt-023995 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:3 | owner STATE:KOR | decision evt-035592 | funding OWNER_REINVESTMENT | funding decision evt-035584 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:4 | owner STATE:KOR | decision evt-048485 | funding RETURN_FUNDED | funding decision evt-048479 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:5 | owner STATE:KOR | decision evt-054541 | funding OWNER_REINVESTMENT | funding decision evt-054532 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:6 | owner STATE:KOR | decision evt-068417 | funding OWNER_REINVESTMENT | funding decision evt-068406 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:7 | owner STATE:KOR | decision evt-071947 | funding RETURN_FUNDED | funding decision evt-071941 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:8 | owner STATE:KOR | decision evt-081196 | funding OWNER_REINVESTMENT | funding decision evt-081185 | capacity=5, size_class=SMALL, family=VOLATILES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | capacity=6, size_class=SMALL, family=SILICATES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:10 | owner STATE:KOR | decision evt-117060 | funding RETURN_FUNDED | funding decision evt-117054 | capacity=6, size_class=SMALL, family=SILICATES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:11 | owner STATE:KOR | decision evt-128865 | funding OWNER_REINVESTMENT | funding decision evt-128853 | capacity=6, size_class=SMALL, family=SILICATES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:12 | owner STATE:KOR | decision evt-150233 | funding OWNER_REINVESTMENT | funding decision evt-150225 | capacity=6, size_class=SMALL, family=SILICATES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:13 | owner STATE:KOR | decision evt-151832 | funding RETURN_FUNDED | funding decision evt-151826 | capacity=6, size_class=SMALL, family=SILICATES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:14 | owner STATE:KOR | decision evt-161620 | funding OWNER_REINVESTMENT | funding decision evt-161610 | capacity=6, size_class=SMALL, family=SILICATES, no commissioning/sale this year
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:15 | owner STATE:KOR | decision evt-165459 | funding RETURN_FUNDED | funding decision evt-165453 | capacity=6, size_class=SMALL, family=SILICATES, no commissioning/sale this year
ORBITAL_INFRASTRUCTURE: PRESENT (2 references)
  VOLATILE_EXPORT_NODE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-001820
  Node contributor projects: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER
  SILICATE_EXPORT_NODE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | family=SILICATES, quantity_unit=MODEL_RESOURCE_UNIT_BY_FAMILY, trigger_sale_transaction=tx-089832
  Node contributor projects: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011
INSTITUTIONS: PRESENT (16 references)
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:1 | owner STATE:KOR | decision evt-017894 | funding OWNER_REINVESTMENT | funding decision evt-017888 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:2 | owner STATE:KOR | decision evt-024001 | funding RETURN_FUNDED | funding decision evt-023995 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:3 | owner STATE:KOR | decision evt-035592 | funding OWNER_REINVESTMENT | funding decision evt-035584 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:4 | owner STATE:KOR | decision evt-048485 | funding RETURN_FUNDED | funding decision evt-048479 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:5 | owner STATE:KOR | decision evt-054541 | funding OWNER_REINVESTMENT | funding decision evt-054532 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:6 | owner STATE:KOR | decision evt-068417 | funding OWNER_REINVESTMENT | funding decision evt-068406 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:7 | owner STATE:KOR | decision evt-071947 | funding RETURN_FUNDED | funding decision evt-071941 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:8 | owner STATE:KOR | decision evt-081196 | funding OWNER_REINVESTMENT | funding decision evt-081185 | family=VOLATILES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | family=SILICATES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:10 | owner STATE:KOR | decision evt-117060 | funding RETURN_FUNDED | funding decision evt-117054 | family=SILICATES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:11 | owner STATE:KOR | decision evt-128865 | funding OWNER_REINVESTMENT | funding decision evt-128853 | family=SILICATES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:12 | owner STATE:KOR | decision evt-150233 | funding OWNER_REINVESTMENT | funding decision evt-150225 | family=SILICATES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:13 | owner STATE:KOR | decision evt-151832 | funding RETURN_FUNDED | funding decision evt-151826 | family=SILICATES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:14 | owner STATE:KOR | decision evt-161620 | funding OWNER_REINVESTMENT | funding decision evt-161610 | family=SILICATES
  PUBLIC_AGENCY_PRESENCE: PORTFOLIO:053_MOON_KASA:FURTHER:15 | owner STATE:KOR | decision evt-165459 | funding RETURN_FUNDED | funding decision evt-165453 | family=SILICATES
POPULATIONS: PRESENT (16 references)
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:10 | owner STATE:KOR | decision evt-117060 | funding RETURN_FUNDED | funding decision evt-117054 | contributing project; no separate demographic decision
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:11 | owner STATE:KOR | decision evt-128865 | funding OWNER_REINVESTMENT | funding decision evt-128853 | contributing project; no separate demographic decision
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:12 | owner STATE:KOR | decision evt-150233 | funding OWNER_REINVESTMENT | funding decision evt-150225 | contributing project; no separate demographic decision
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:13 | owner STATE:KOR | decision evt-151832 | funding RETURN_FUNDED | funding decision evt-151826 | contributing project; no separate demographic decision
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:14 | owner STATE:KOR | decision evt-161620 | funding OWNER_REINVESTMENT | funding decision evt-161610 | contributing project; no separate demographic decision
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:15 | owner STATE:KOR | decision evt-165459 | funding RETURN_FUNDED | funding decision evt-165453 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:1 | owner STATE:KOR | decision evt-017894 | funding OWNER_REINVESTMENT | funding decision evt-017888 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:2 | owner STATE:KOR | decision evt-024001 | funding RETURN_FUNDED | funding decision evt-023995 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:3 | owner STATE:KOR | decision evt-035592 | funding OWNER_REINVESTMENT | funding decision evt-035584 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:4 | owner STATE:KOR | decision evt-048485 | funding RETURN_FUNDED | funding decision evt-048479 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:5 | owner STATE:KOR | decision evt-054541 | funding OWNER_REINVESTMENT | funding decision evt-054532 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:6 | owner STATE:KOR | decision evt-068417 | funding OWNER_REINVESTMENT | funding decision evt-068406 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:7 | owner STATE:KOR | decision evt-071947 | funding RETURN_FUNDED | funding decision evt-071941 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:8 | owner STATE:KOR | decision evt-081196 | funding OWNER_REINVESTMENT | funding decision evt-081185 | contributing project; no separate demographic decision
  SILICATE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA:FURTHER:9 | owner STATE:KOR | decision evt-084017 | funding RETURN_FUNDED | funding decision evt-084011 | contributing project; no separate demographic decision
  VOLATILE_EXTRACTION_SITE: PORTFOLIO:053_MOON_KASA | owner STATE:KOR | decision evt-001197 | funding INITIAL_SPONSOR_FINANCIER | contributing project; no separate demographic decision
FLOWS: NONE_HERE (0 references)
LOCAL_CAPACITY: PRESENT (11 references)
  INSTALLED_CAPACITY: local-capacity:MOON:repair:2043 | owner settlement:MOON | decision evt-003831 | funding SETTLEMENT_INVESTMENT | funding decision evt-003831 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:MOON:water:2050 | owner settlement:MOON | decision evt-008164 | funding SETTLEMENT_INVESTMENT | funding decision evt-008164 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MOON:water:2055 | owner settlement:MOON | decision evt-011861 | funding SETTLEMENT_INVESTMENT | funding decision evt-011861 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MOON:food:2061 | owner settlement:MOON | decision evt-016837 | funding SETTLEMENT_INVESTMENT | funding decision evt-016837 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MOON:food:2066 | owner settlement:MOON | decision evt-022423 | funding SETTLEMENT_INVESTMENT | funding decision evt-022423 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MOON:services:2069 | owner settlement:MOON | decision evt-027177 | funding SETTLEMENT_INVESTMENT | funding decision evt-027177 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MOON:services:2071 | owner settlement:MOON | decision evt-031060 | funding SETTLEMENT_INVESTMENT | funding decision evt-031060 | capacity=25, need=services
  INSTALLED_CAPACITY: local-capacity:MOON:repair:2084 | owner settlement:MOON | decision evt-068126 | funding SETTLEMENT_INVESTMENT | funding decision evt-068126 | capacity=10, need=repair
  INSTALLED_CAPACITY: local-capacity:MOON:food:2108 | owner settlement:MOON | decision evt-118523 | funding SETTLEMENT_INVESTMENT | funding decision evt-118523 | capacity=25, need=food
  INSTALLED_CAPACITY: local-capacity:MOON:water:2108 | owner settlement:MOON | decision evt-118525 | funding SETTLEMENT_INVESTMENT | funding decision evt-118525 | capacity=25, need=water
  INSTALLED_CAPACITY: local-capacity:MOON:services:2108 | owner settlement:MOON | decision evt-118527 | funding SETTLEMENT_INVESTMENT | funding decision evt-118527 | capacity=25, need=services
  food: demand 32.217358259801368734; installed capacity 75; pending before new starts 0; unmet -42.782641740198631266; paid jobs 0E-10
  water: demand 32.217358259801368734; installed capacity 75; pending before new starts 0; unmet -42.782641740198631266; paid jobs 0E-10
  services: demand 32.217358259801368734; installed capacity 75; pending before new starts 0; unmet -42.782641740198631266; paid jobs 0E-10
  repair: demand 8.05433956495034218350; installed capacity 20; pending before new starts 0; unmet -11.94566043504965781650; paid jobs 0E-10
  food capacity decision links: local-capacity:MOON:food:2061 | owner settlement:MOON | decision evt-016837 | funding SETTLEMENT_INVESTMENT | funding decision evt-016837; local-capacity:MOON:food:2066 | owner settlement:MOON | decision evt-022423 | funding SETTLEMENT_INVESTMENT | funding decision evt-022423; local-capacity:MOON:food:2108 | owner settlement:MOON | decision evt-118523 | funding SETTLEMENT_INVESTMENT | funding decision evt-118523
  water capacity decision links: local-capacity:MOON:water:2050 | owner settlement:MOON | decision evt-008164 | funding SETTLEMENT_INVESTMENT | funding decision evt-008164; local-capacity:MOON:water:2055 | owner settlement:MOON | decision evt-011861 | funding SETTLEMENT_INVESTMENT | funding decision evt-011861; local-capacity:MOON:water:2108 | owner settlement:MOON | decision evt-118525 | funding SETTLEMENT_INVESTMENT | funding decision evt-118525
  services capacity decision links: local-capacity:MOON:services:2069 | owner settlement:MOON | decision evt-027177 | funding SETTLEMENT_INVESTMENT | funding decision evt-027177; local-capacity:MOON:services:2071 | owner settlement:MOON | decision evt-031060 | funding SETTLEMENT_INVESTMENT | funding decision evt-031060; local-capacity:MOON:services:2108 | owner settlement:MOON | decision evt-118527 | funding SETTLEMENT_INVESTMENT | funding decision evt-118527
  repair capacity decision links: local-capacity:MOON:repair:2043 | owner settlement:MOON | decision evt-003831 | funding SETTLEMENT_INVESTMENT | funding decision evt-003831; local-capacity:MOON:repair:2084 | owner settlement:MOON | decision evt-068126 | funding SETTLEMENT_INVESTMENT | funding decision evt-068126
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 14960262.236161033556 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### VENUS 2050

```text
VENUS 2050 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 0 (NONE_HERE); site jobs: 0; inherited service jobs: 0.0; paid local jobs: 0E-10.
Housing capacity proxy: 0; required imports (not delivered): 0.
Founders: 0; births: 0; deaths: 0; departures: 0. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: NONE_HERE (0 references)
ORBITAL_INFRASTRUCTURE: NONE_HERE (0 references)
INSTITUTIONS: NONE_HERE (0 references)
POPULATIONS: NONE_HERE (0 references)
FLOWS: NONE_HERE (0 references)
LOCAL_CAPACITY: NONE_HERE (0 references)
  food: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  water: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  services: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  repair: demand 0.00; installed capacity 0; pending before new starts 0; unmet 0.00; paid jobs 0E-10
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 26278264.505733686264 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### VENUS 2100

```text
VENUS 2100 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 0 (NONE_HERE); site jobs: 0; inherited service jobs: 0.0; paid local jobs: 0E-10.
Housing capacity proxy: 0; required imports (not delivered): 0.
Founders: 0; births: 0; deaths: 0; departures: 0. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: NONE_HERE (0 references)
ORBITAL_INFRASTRUCTURE: NONE_HERE (0 references)
INSTITUTIONS: NONE_HERE (0 references)
POPULATIONS: NONE_HERE (0 references)
FLOWS: NONE_HERE (0 references)
LOCAL_CAPACITY: NONE_HERE (0 references)
  food: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  water: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  services: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  repair: demand 0.00; installed capacity 0; pending before new starts 0; unmet 0.00; paid jobs 0E-10
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 26278264.505733686264 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```

### VENUS 2226

```text
VENUS 2226 — EXPERIMENTAL NONCANON VERSION 0
Run 58b2e0d7b28f234fa648641665cc5f240d9dde3eeb8d287901b492db2e6462fd
Residents: 0 (NONE_HERE); site jobs: 0; inherited service jobs: 0.0; paid local jobs: 0E-10.
Housing capacity proxy: 0; required imports (not delivered): 0.
Founders: 0; births: 0; deaths: 0; departures: 0. Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.
SURFACE_INFRASTRUCTURE: NONE_HERE (0 references)
ORBITAL_INFRASTRUCTURE: NONE_HERE (0 references)
INSTITUTIONS: NONE_HERE (0 references)
POPULATIONS: NONE_HERE (0 references)
FLOWS: NONE_HERE (0 references)
LOCAL_CAPACITY: NONE_HERE (0 references)
  food: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  water: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  services: demand 0; installed capacity 0; pending before new starts 0; unmet 0; paid jobs 0E-10
  repair: demand 0.00; installed capacity 0; pending before new starts 0; unmet 0.00; paid jobs 0E-10
Subtargets: cohorts=NOT_MODELED, imports_delivered=NOT_MODELED, income_gap_migration=NOT_MODELED, local_institutions=NOT_MODELED, precise_facility_location=NOT_MODELED, shipment_journeys=NOT_MODELED, ships=NOT_MODELED
Canon 2226: 26278264.505733686264 — comparison only, not used
Applicable limits:
  V0_NONCANON: Experimental scenario, not canon or an empirical forecast; all authored economic and settlement parameters are placeholders. [REPORT.md; local_demand_settings.json:classification]
  RESOURCE_PRIORS: Resource families are categorical fictional priors in a modeled prospecting domain; found presence is used as economic eligibility, not a measured deposit or grade. [simulation/offworld_mvp/build7/inputs/BUILD7_MATERIAL_FAMILY_PRIORS_V1.json:standing,numeric_choices; study.py:57–78; scenario.json:family_assignment]
  FLAT_EARTH_MARKET: Mineral sales use flat authored prices, price multiplier 1 and Earth as the only buyer; Earth economic growth and interbody trade do not drive demand. [scenario.json:material_families,annual_earth_inflow_model_currency; runs/O1/input_identity.json:family_price_table,settings.price_multiplier]
  FIXED_SITE_SIZE: Mine capacity is a fixed authored family template; investment adds projects rather than expanding a mine; capital includes mission and operating float. [scenario.json:material_families.productive_capacity; place_settings.json:surface.capital_basis]
  FINITE_SCHEDULE: O1 uses a 100-year scheduled life, 125 annual extraction units per body-family, and zero discovery; no price-driven reserves or annual closure decision. [runs/O1/input_identity.json:site_life,settings.discovery_units_per_operating_year; local_demand_settings.json:reserve_basis]
  NO_RETIREMENT: Commissioned surface assets, orbital nodes and owner presence persist even when sales stop; there is no modeled retirement or owner-departure rule. [place_settings.json:surface.asset_end,orbital.end,institutions.end; local_demand_settings.json:local_demand.rules.expansion]
  ORBITAL_PROXY: An orbital node is a derived threshold crossing in annual sales, not a separately built station or separate decision; no facility location or docking geometry. [place_settings.json:orbital; targets.py:120–158]
  NO_PRECISE_LOCATION: Facilities are associated with a body, not precise surface or orbital positions; not navigable docking or landing targets. [inventory.py:FIELDS; targets.py:VIEW_FIELDS; local_capacity_projects.json:body]
  OWNER_PRESENCE: Institutions are owner agency/company presence only; independent local institutions are NOT_MODELED. [place_settings.json:institutions.local_institutions]
  DEMOGRAPHY_PROXY: Population is a fractional expected stock; founding, housing, births, deaths, and departures are authored formulas. Housing is a capital proxy, not built housing inventory. Settlement/outpost is a display classification only. [settings.json:values,inherited; local_demand.py:230–241; world_settings.json:settlement_min_expected_residents]
  LOCAL_DEMAND_PROXY: Local needs and jobs are aggregate placeholder rates, one-year lag, paid from household/supplier and settlement accounts; no new outside demand; capacity is modular and not spatially located. [local_demand_settings.json:local_demand,step6.runs; local_demand.py:162–241]
  NO_MIGRATION_IMPORTS: Income-gap migration, cohorts, ships and delivered imports are NOT_MODELED; import requirements do not bind on population. [settings.json:not_modeled,values.required_import_tonnes_per_person_year]
  SALE_NOT_SHIPMENT: Each flow is a recorded sale count and family quantity, not a physical shipment or ship. Actual destinations and shipment journeys are NOT_MODELED; any flight time is an outbound mission quote only. [place_settings.json:flows; targets.py:SALE_FIELDS]
  STARTS_AND_FUNDING: Starts are affordability- and deposit-limited and capped at one per sponsor per year; O1 has 100% mine reinvestment share, no payback test, and two years operating-cost retention. First projects use sponsor/financier funding and local projects use settlement investment. [local_demand_settings.json:step6,owner_reinvestment,plumbing; runs/O1/input_identity.json:settings]
  KERNEL_RESIDUAL: Inherited whole-kernel decimal diagnostic is nonzero; its existing convention is untouched. New body-account reconciliation is exactly zero; this is not a claim of zero global residual. [inherited_kernel_residual_summary.json; REPORT.md]
  AGGREGATE_LINEAGE: Annual population and need rows are formulas without separate decisions; linked contributing projects and prior population are derived references, not invented decisions or individual job allocation. [local_demand.py:175–241; local_export.py:14–51]
```
