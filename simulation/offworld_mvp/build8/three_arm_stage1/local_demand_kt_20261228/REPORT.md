# Local demand replay — measured output

Settings SHA-256: `e4ded7b2fe3f7afcb9429fc971a4fe948baa017382801fa5ba134534ab71bea5`

All new inputs below are PLACEHOLDERS, not calibrated to canon. Existing world, mining prices and demographic inputs unchanged.

| Run | Peak year | Peak residents | Final residents | Final local jobs | Mining projects | New local projects | Final settlements |
|---|---:|---:|---:|---:|---:|---:|---:|
| S0_A0 | 2066 | 703.973 | 144.151 | 0.000 | 56 | 0 | 30 |
| S0_C | 2137 | 1034.553 | 447.003 | 0.000 | 57 | 0 | 31 |
| R0_RET0 | 2097 | 2615.517 | 1221.035 | 0.000 | 382 | 0 | 56 |
| R0_RET2 | 2098 | 2718.421 | 1748.477 | 0.000 | 428 | 0 | 56 |
| D1 | 2105 | 2795.620 | 1659.736 | 25.413 | 324 | 571 | 56 |
| D2 | 2104 | 2714.786 | 1534.646 | 0.000 | 324 | 0 | 56 |
| D3 | 2105 | 2789.798 | 1628.426 | 17.053 | 324 | 516 | 56 |
| D4 | 2101 | 2772.503 | 1798.507 | 28.637 | 390 | 600 | 56 |

Each completed row contains exact per-body and annual settlement-account reconciliation; see local_body_year.csv and local_yearly.csv. Separate inherited whole-kernel residuals are not disguised as local zeroes.

## Authored settings

```json
{
  "classification": "PLACEHOLDER \u2014 all new authored numeric settings in this block are illustrative, not canon",
  "currency_quantum": {
    "value": "0.000000000001",
    "classification": "PLACEHOLDER",
    "basis": "Integer settlement currency denomination; exact transfer bookkeeping, no residual tolerance"
  },
  "household_local_spending_share": {
    "value": "0.8",
    "classification": "PLACEHOLDER",
    "basis": "Illustrative propensity to buy local output after the investment levy; undelivered budget leaves body"
  },
  "needs": [
    {
      "need": "food",
      "classification": "PLACEHOLDER",
      "annual_units_per_resident": "1",
      "unit_price": "0.0004",
      "capacity_per_module": "25",
      "cost_per_module": "0.025",
      "build_years": 2,
      "jobs_per_used_capacity": "0.30",
      "basis": "Annual food basket, small capacity module, paid labour proportional to actual output"
    },
    {
      "need": "water",
      "classification": "PLACEHOLDER",
      "annual_units_per_resident": "1",
      "unit_price": "0.0002",
      "capacity_per_module": "25",
      "cost_per_module": "0.02",
      "build_years": 2,
      "jobs_per_used_capacity": "0.10",
      "basis": "Annual water service via illustrative processing/recycling; no mineral deposit model"
    },
    {
      "need": "services",
      "classification": "PLACEHOLDER",
      "annual_units_per_resident": "1",
      "unit_price": "0.0004",
      "capacity_per_module": "25",
      "cost_per_module": "0.025",
      "build_years": 1,
      "jobs_per_used_capacity": "0.40",
      "basis": "Annual local service basket"
    },
    {
      "need": "repair",
      "classification": "PLACEHOLDER",
      "annual_units_per_resident": "0.25",
      "unit_price": "0.0005",
      "capacity_per_module": "10",
      "cost_per_module": "0.015",
      "build_years": 1,
      "jobs_per_used_capacity": "0.20",
      "basis": "Annual repair service units, not equipment retirement"
    }
  ],
  "rules": {
    "wages": "PLACEHOLDER: site payroll share of realized sale proceeds (paid before existing distributions); local supplier payroll share of realized local sales; levy on both payroll receipts; supplier payroll available to households next year; no subsidy or sponsor earmark reallocation.",
    "expansion": "PLACEHOLDER: positive gap after installed and pending capacity, demand-funded modules in authored need order; buy complete modules within actual investment cash, commit before construction, construction vendor outside body; no closure.",
    "supply": "PLACEHOLDER: allocate affordable household budget in authored need order, delivery limited by actual operating capacity and prior-year demand, paid jobs from used capacity; not a recycling loop within same year.",
    "population": "Inherited founding threshold, founding multiplier, service multiplier, housing investment proxy and demographic rates; live mine jobs based on commissioning or actual current sale instead of unknowable last-sale retrospective intervals. Local paid jobs affect departures only.",
    "conservation": "Settlement account boundary includes household, investment, suppliers and committed project cash; wages from mine projects are inflows, construction payments and household purchases outside body are outflows. Exact Fraction balance reconciliation for every body/year."
  }
}
```

## Run inputs and used family price tables

### S0_A0

```json
{
  "name": "S0_A0",
  "source": "A0",
  "second_projects_enabled": false,
  "local_reinvestment_share": "0",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 0,
  "checkpoint_mode": "chunked",
  "control_compare": true,
  "step6_reference": "S0_A0",
  "plumbing_reference": "S0_A0",
  "demand_enabled": false,
  "local_investment_share": "0",
  "site_wage_share": "0",
  "supplier_wage_share": "0",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `55bf4ef1b9579d54670ebb07649c112c267f78338af542d7d211ec8b18e0ed7e`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
{
  "METALS": {
    "accessible": "9",
    "demand_per_year": "1.5",
    "earth_supply_fraction": "1",
    "in_situ": "18",
    "productive_capacity": "4",
    "quantity_per_operation": "1.5",
    "recoverable": "7",
    "unit_opex": "0.012",
    "unit_sale_price": "0.075"
  },
  "ORGANICS": {
    "accessible": "10",
    "demand_per_year": "2",
    "earth_supply_fraction": "1",
    "in_situ": "20",
    "productive_capacity": "5",
    "quantity_per_operation": "2",
    "recoverable": "8",
    "unit_opex": "0.010",
    "unit_sale_price": "0.040"
  },
  "SILICATES": {
    "accessible": "12",
    "demand_per_year": "2",
    "earth_supply_fraction": "1",
    "in_situ": "24",
    "productive_capacity": "6",
    "quantity_per_operation": "2",
    "recoverable": "9",
    "unit_opex": "0.008",
    "unit_sale_price": "0.035"
  },
  "VOLATILES": {
    "accessible": "10",
    "demand_per_year": "2",
    "earth_supply_fraction": "1",
    "in_situ": "20",
    "productive_capacity": "5",
    "quantity_per_operation": "2",
    "recoverable": "8",
    "unit_opex": "0.010",
    "unit_sale_price": "0.050"
  }
}
```

### S0_C

```json
{
  "name": "S0_C",
  "source": "C",
  "second_projects_enabled": false,
  "local_reinvestment_share": "0",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 0,
  "checkpoint_mode": "chunked",
  "control_compare": true,
  "step6_reference": "S0_C",
  "plumbing_reference": "S0_C",
  "demand_enabled": false,
  "local_investment_share": "0",
  "site_wage_share": "0",
  "supplier_wage_share": "0",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `169401629714f24158f72057cdf9b5b7cfe05167da23047ba708415b8986de18`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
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
```

### R0_RET0

```json
{
  "name": "R0_RET0",
  "source": "C",
  "second_projects_enabled": true,
  "local_reinvestment_share": "1",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 0,
  "checkpoint_mode": "chunked",
  "control_compare": false,
  "step6_reference": "C_R1_K1",
  "plumbing_reference": "RET0",
  "demand_enabled": false,
  "local_investment_share": "0",
  "site_wage_share": "0",
  "supplier_wage_share": "0",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `974acbf67b52ee79e28d7e4a80f9250eb1700600e7da8f351c6cd1055a204940`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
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
```

### R0_RET2

```json
{
  "name": "R0_RET2",
  "source": "C",
  "second_projects_enabled": true,
  "local_reinvestment_share": "1",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 2,
  "checkpoint_mode": "chunked",
  "control_compare": false,
  "step6_reference": "C_R1_K1",
  "plumbing_reference": "RET2",
  "demand_enabled": false,
  "local_investment_share": "0",
  "site_wage_share": "0",
  "supplier_wage_share": "0",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `1ee8b618a67dab1fc6022542e3c9a2b31fdb655a9590256651bf1f0c9e2ce899`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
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
```

### D1

```json
{
  "name": "D1",
  "source": "C",
  "second_projects_enabled": true,
  "local_reinvestment_share": "1",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 2,
  "checkpoint_mode": "chunked",
  "control_compare": false,
  "step6_reference": "C_R1_K1",
  "plumbing_reference": "RET2",
  "demand_enabled": true,
  "local_investment_share": "0.2",
  "site_wage_share": "0.15",
  "supplier_wage_share": "0.5",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `6eeca44969a22cdff4a3025ecd1e3910e9f17d141afb86e9758b5f81162f5c41`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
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
```

### D2

```json
{
  "name": "D2",
  "source": "C",
  "second_projects_enabled": true,
  "local_reinvestment_share": "1",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 2,
  "checkpoint_mode": "chunked",
  "control_compare": false,
  "step6_reference": "C_R1_K1",
  "plumbing_reference": "RET2",
  "demand_enabled": true,
  "local_investment_share": "0",
  "site_wage_share": "0.15",
  "supplier_wage_share": "0.5",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `7043dabec727c70e73b9a8249a7c1dca90597dd6d2b3501316efb8ad21d02766`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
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
```

### D3

```json
{
  "name": "D3",
  "source": "C",
  "second_projects_enabled": true,
  "local_reinvestment_share": "1",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 2,
  "checkpoint_mode": "chunked",
  "control_compare": false,
  "step6_reference": "C_R1_K1",
  "plumbing_reference": "RET2",
  "demand_enabled": true,
  "local_investment_share": "0.4",
  "site_wage_share": "0.15",
  "supplier_wage_share": "0.5",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `111edcd5df7c7382faefdac6940b1f296ef376e12948c58eb2ce619accdccaf2`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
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
```

### D4

```json
{
  "name": "D4",
  "source": "C",
  "second_projects_enabled": true,
  "local_reinvestment_share": "1",
  "second_project_cost_share": "1",
  "discovery_units_per_operating_year": "0",
  "price_multiplier": "1",
  "retention_years": 2,
  "checkpoint_mode": "chunked",
  "control_compare": false,
  "step6_reference": "C_R1_K1",
  "plumbing_reference": "RET2",
  "demand_enabled": true,
  "local_investment_share": "0.2",
  "site_wage_share": "0.075",
  "supplier_wage_share": "0.25",
  "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep"
}
```
Identity: `36910f093239365e34737a2c8b3279b6616f4e2b5ce745ec8c40fb4249c179f7`
World: `BUILD7-PERMANENT-RUNTIME-20261009-A`

```json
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
```

## Boundaries

Demand comes exclusively from the previous end-year stock. Actual paid delivery drives jobs, as opposed to nominal installed jobs. The inherited housing and founding rules are applied causally rather than relying on future last-sale data. Supplier retained earnings are not silently redistributed. Water is a processing/recycling placeholder, and no resource deposit is consumed. No household subsistence, migration, closure, or housing feedback is modeled. R0 has no local demand, transfers or projects.

Raw outputs, run comparisons, exact controls and settings are in this directory. Private checkpoints and any output above 25,000,000 bytes are not committed; see manifest. The original control was compared with the recorded hash only.

## Findings and controls

All 8 runs reached 2226 across 90 catalog bodies and 20 sponsor roster entries. Each contains 18,090 body-years and 72,360 need-years. All four live cases have exactly zero local-account residual in every one of their 72,360 body-years and 804 system-years combined. The independent exported-row checks found no lag or capacity-gap mismatches, and no missing start decision or funding transaction among the 1,687 capacity projects. All 1,687 were installed by the final year. The control projections compare exactly (19 raw files per control, no report field or annual result mismatches; R0 ordered transactions/events equal the plumbing digests). S0 A0 and C also have no Step 4 differences. Ceres: 8,798 transactions against 8,798, 290 events, zero tolerance. The inherited hidden-field injection was rejected.

D1's 20% investment share, 15% site payroll and 50% supplier payroll produced 571 capacity projects, 25.4132018265 paid local jobs in 2226 and 1,659.735765 residents. Zero investment D2 had no capacity or jobs and ended at 1,534.645705; doubling the levy to 40% increased cash earmarked for local investment (68.412838957693 vs 37.276951173846), but household spending fell (73.940694804839 vs 104.646011778952) and the final population fell to 1,628.425641. D3 installed slightly less capacity than D1. D4 cut both wage shares in half and had the largest final-population effect against D1 (+138.770990069363814577); it produced 390 mining projects versus 324 and 600 local projects, ending at 1,798.506755 residents, with 208 mining and 28.63748550675 paid local jobs. It narrowly exceeded the R0 RET2 final stock (1,748.476746), but every demand-on run still declined after its peak. No mining project generated a profitable cash-blocked year in these four demand-on runs. All retained 56 occupied settlements in 2226.

The reason for decline remains loss of extractive employment as fixed operating schedules end. Local capacity helps only where households can pay for its output, and wages are diverted from mining revenue before sponsor distributions: D1–D3 start 104 fewer mining projects than R0 RET2. Supplier retained earnings accumulate and external household spending leaks out. Required imports, survival needs, migration, housing expansion and site lifetime do not feed back. These are illustrative wage/price/investment assumptions, not calibrated results.

The inherited whole-kernel decimal diagnostic remains distinct: D1, D2 and D3 each have 17 nonzero old diagnostic years, D4 has 15; each has an exact maximum absolute value of 5.00E-27. It is not an exact-zero whole-kernel assertion, and was not changed. All exact values and years (including controls) are in inherited_kernel_residuals.csv and inherited_kernel_residual_summary.json. The old check is in copied run_sweep.py:117–125; no new tolerance is added.

Database SHA-256 before and after: `e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde`. Recorded original control comparison: `4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430` (not recomputed). The original database and frozen files were not modified. D3 was deliberately interrupted during a checkpoint write because the host had only 207 MiB available; the same run resumed from 2125 and reached 2226. No memory setting was changed. The new demand-state checkpoint resume was exercised, but its uninterrupted equality has not been separately tested; the demand-off ordered equality and all local annual exact checks were tested. The stress case was not rerun.
