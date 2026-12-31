# Site life, cost and growth

PLACEHOLDER — all scenario numbers, inherited settings, rates and case switches are experimental.

The table counts commissioned bodies including idle sites. Residents are expected people. Each annual CSV carries the exact values.

|Run|Mine starts|Capacity additions|Bodies / residents 2100|Bodies / residents 2226|Kernel years with nonzero residual|
|---|---:|---:|---:|---:|---:|
|X0|819|0|55 / 3084.929695953028093183|56 / 2343.143627267600939314|15|
|S0_A0|56|0|55 / 465.299452537794854391|56 / 144.151037862916527857|3|
|S0_C|57|0|55 / 974.609130469455173316|57 / 447.002724364146432764|9|
|B1|1554|0|54 / 2946.90460008252468536|56 / 1815.349535750026029681|14|
|B2|1735|0|51 / 2445.70803284181706557|55 / 1710.559060048438829536|12|
|A1|819|0|55 / 3073.126355111745501303|56 / 2342.357584300547302221|0|
|A2|1817|0|55 / 3260.615727666969147529|56 / 4372.013843700483959443|0|
|A3|1939|0|55 / 3157.011036371108796493|56 / 4642.873967725971082126|0|
|C1|56|330|55 / 1762.520917651947612955|56 / 424.269098348281737508|0|
|ALL|56|295|55 / 1852.814372819790050621|56 / 532.598142260965449156|0|

## Interpretation

The inherited owner test values a unit of added production at the family price less unit operating cost. It ignores buyer saturation. Existing buyer demand and cash do not grow with capacity. Additional extraction can remain in inventory. An eligible mine may be cash-blocked. The operating column counts commissioning and actual sales under the inherited convention. The active column for annual life is eligibility after the margin and deposit tests.

Construction costs 0.060 and the operating float is 0.020 in these runs. A further project pays both plus the mission quote times the listed share. Additions only pay pro-rata construction. Funding and cash records remain attached to the same owner and body.

The exact sum of all body accounts is checked independently of the inherited whole-kernel callback diagnostic. Any nonzero callback is a failed strict whole-kernel check. No rounding threshold is used to count it. See growth_yearly.csv and comparison.csv.

For every run see deposit_identity.csv.gz for individual deposit equations and growth_yearly.csv for annual totals. Mine starts include uncommissioned projects. The operating column also includes commissioning without a sale. The state is reported separately. Deposits include the accessible quantities from completed studies only.

More mined bodies did not drive the largest population change. The discovery setting replenishes each working deposit by half a template extraction per successful operating year. Annual life alone changed little. Cheaper missions brought more starts and an earlier population peak. At a quarter of the mission quote the final footprint also lost one body.

For both growth cases, owners bought additions while new mines failed the owner affordability or payback tests. No further mine started. This is a joint test of capacity growth and the inherited payback screen. The price, maintenance and tranche trial also changes several inputs together. These comparisons do not isolate individual effects within either combination. See mechanisms.csv for unsold stocks and the exact footprint differences.

The combined case ended with every commissioned mine idle. Deposit means the specific mine could no longer draw its full annual requirement from its own family and body. Other deposits cannot substitute. The remaining mines failed the annual margin test. The eligible count in the fixed-schedule growth case includes cash-blocked sites. See the operating and blocked columns before reading active as sales.

The baseline and mission-only cases retain the original arithmetic. Dynamic cases use the inherited higher working precision. The strict annual audit is separate from the legacy internal threshold in run_sweep.py. Exact body-account balances do not remove nonzero global residuals.

## Controls

X0 matches the ordered O1 evidence in exact.json. The full economic report comparison is in raw_equivalence.json. The two disabled runs have their own control_comparison.json against Step 4. The event and transaction comparison is in runs/equivalence.json. The original control is a recorded hash comparison only.

|Case|Nonzero body balances after accounting for transfers|Nonzero deposit identities|Missing decisions|Whole-kernel callback residual sum|
|---|---:|---:|---:|---:|
|X0|0|0|0|-4E-29|
|S0_A0|0|0|0|-4E-28|
|S0_C|0|0|0|6.2E-27|
|B1|0|0|0|-1.494E-26|
|B2|0|0|0|9.6E-28|
|A1|0|0|0|0|
|A2|0|0|0|0|
|A3|0|0|0|0|
|C1|0|0|0|0|
|ALL|0|0|0|0|

## Authored settings and reasons

The complete settings below apply to the run identities. The price table in each input identity is the starting table. Annual effective prices for the dynamic cases are in price_rows.json, with the opening clock cell at the default index.

~~~json
{
  "annual_earth_inflow_model_currency": "1000",
  "cap_provenance": "Prior accepted sweep: four operating events, VOLATILES recoverable 8 at 2 per event; sale cap 4.",
  "classification": "TEST_ONLY_NONCANON_AUTHORED_SPONSOR_REFILL",
  "clock": {
    "end_year": 2226,
    "start_year": 2026
  },
  "coverage": {
    "bodies": 90,
    "sponsors": 20
  },
  "family_assignment": "On completed paid A1 review, categorical findings; choose greatest (unit_sale_price - unit_opex) * quantity_per_operation, tie authored table order; no hidden values in sponsor view",
  "governor": null,
  "material_families": {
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
  },
  "merged_price_file": "precedence_merged_prices.json",
  "merged_price_sha256": "49fbd0f1015268d24e931b9e1d7083cb8a0cd3f6c02a4942a130d0885695922f",
  "mission_type": "rendezvous",
  "names_in_policy": false,
  "operating_events_available": 4,
  "organics_placeholder_origin": "Original authored synthetic row retained unchanged; now eligible if study finds the family",
  "price_multipliers": [
    "1"
  ],
  "refill_rule": "For every owner return routed by existing table to country_treasury, after existing delay, appropriate authored share of actual receipt into that projects sponsor budget using existing appropriation operation. No change to financier or local reinvestment.",
  "sales_caps": [
    4
  ],
  "size_factor": null,
  "treasury_return_appropriation_share_levels": [
    "1"
  ],
  "world_id": "BUILD7-PERMANENT-RUNTIME-20261009-A",
  "sponsor_owner_types": {
    "NASA": "public_agency",
    "ESA": "public_agency",
    "CNES": "public_agency",
    "DLR": "public_agency",
    "CSA": "public_agency",
    "JAXA": "public_agency",
    "ISRO": "public_agency",
    "CNSA": "public_agency",
    "KASA": "public_agency",
    "UAE Space Agency": "public_agency",
    "Australian Space Agency": "public_agency",
    "Roscosmos": "public_agency",
    "SpaceX": "private_company",
    "Blue Origin": "private_company",
    "Axiom": "private_company",
    "Starlab": "private_company",
    "Interlune": "private_company",
    "ispace": "private_company",
    "Isar Aerospace": "private_company",
    "LandSpace": "private_company"
  },
  "world_family_to_price_family": {
    "VOLATILES": "VOLATILES",
    "METALS": "METALS",
    "SILICATES_ROCK": "SILICATES",
    "CARBONACEOUS_ORGANICS": "ORGANICS"
  },
  "site_life_runs": [
    {
      "name": "A0",
      "site_lifetime_years": 5,
      "reserve_extractions": null
    },
    {
      "name": "A",
      "site_lifetime_years": 5,
      "reserve_extractions": 4
    },
    {
      "name": "B",
      "site_lifetime_years": 25,
      "reserve_extractions": 125
    },
    {
      "name": "C",
      "site_lifetime_years": 100,
      "reserve_extractions": 125
    },
    {
      "name": "D",
      "site_lifetime_years": 100,
      "reserve_extractions": 25
    },
    {
      "name": "E",
      "site_lifetime_years": 100,
      "reserve_extractions": 50
    }
  ],
  "reserve_basis": "Null uses original authored family reserves. Otherwise annual quantity times reserve_extractions; preserve original gaps from recoverable to accessible and in situ.",
  "step6": {
    "source_step4_commit": "efba1a84d284abd5c6b5f631132c8ff01227d9c2",
    "source_step5_commit": "b50e6a7b572329fec926df4736ce1e0527131d2f",
    "max_starts_per_sponsor_per_year": 1,
    "default_discovery_units_per_operating_year": "0",
    "default_second_project_cost_share": "1",
    "discovery_placeholders": {
      "low": {
        "units": "0.25",
        "reason": "One quarter of annual extraction; partial replenishment."
      },
      "high": {
        "units": "1",
        "reason": "One annual extraction replaced; no true ceiling asserted."
      }
    },
    "funding_rule": "Earmarked receipts and unspent same-body pooled receipts may fund expansions. Ordinary spending consumes untagged pool funds first, then oldest pooled returns. Expansion spends earmarked receipts first, then same-body unspent pooled returns.",
    "known_deposit_basis": "Exact authored annual-quantity equivalents; reveal on completed study only; all projects share one balance per body/family. Discovery follows each successful operating extraction; no hidden quantities used.",
    "selection_rule": "Lowest commitment, earliest eligibility, roster index, existing one start per sponsor per year; stable input order for exact ties",
    "starting_deposit_units_by_run": {
      "A0": {
        "AMUN": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "APOPHIS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ARIEL": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ARROKOTH": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ASTEROID_6178": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ATLAS3I": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "BENNU": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "BORISOV": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "BORRELLY": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "BRAILLE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "CALLISTO": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "CERES": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "CHARON": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "CHIRON": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "COMET_67P": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "COMET_HALLEY": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "DACTYL": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "DAVIDA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "DEIMOS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "DIDYMOS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "DINKINESH": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "DIONE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "DONALDJOHANSON": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ENCELADUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ERIS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "EROS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "EUROPA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "EURYBATES": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "GANYMEDE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "GASPRA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "GONGGONG": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "HARTLEY2": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "HAUMEA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "HYDRA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "HYGIEA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "HYPERION": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "IAPETUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "IDA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "INTERAMNIA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "IO": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ITOKAWA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "IXION": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "JUNO": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "KERBEROS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "KLEOPATRA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "LEUCUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "LUTETIA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MAKEMAKE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MARS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MATHILDE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MERCURY": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MIMAS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MIRANDA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MOON": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "MS4": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "NEREID": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "NIX": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "OBERON": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ORCUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "ORUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "OUMUAMUA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "PALLAS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "PATROCLUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "PHOBOS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "PHOEBE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "PLUTO": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "POLYMELE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "PROTEUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "PSYCHE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "QUAOAR": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "RHEA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "RYUGU": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "SALACIA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "SEDNA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "SELAM": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "STEINS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "STYX": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "SWIFTTUTTLE": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "TEMPEL1": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "TETHYS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "THEMIS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "TITAN": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "TITANIA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "TOUTATIS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "TRITON": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "UMBRIEL": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "VARUNA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "VENUS": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "VESTA": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        },
        "WILD2": {
          "METALS": "14/3",
          "ORGANICS": "4",
          "SILICATES": "9/2",
          "VOLATILES": "4"
        }
      },
      "C": {
        "AMUN": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "APOPHIS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ARIEL": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ARROKOTH": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ASTEROID_6178": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ATLAS3I": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "BENNU": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "BORISOV": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "BORRELLY": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "BRAILLE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "CALLISTO": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "CERES": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "CHARON": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "CHIRON": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "COMET_67P": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "COMET_HALLEY": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "DACTYL": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "DAVIDA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "DEIMOS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "DIDYMOS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "DINKINESH": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "DIONE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "DONALDJOHANSON": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ENCELADUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ERIS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "EROS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "EUROPA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "EURYBATES": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "GANYMEDE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "GASPRA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "GONGGONG": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "HARTLEY2": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "HAUMEA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "HYDRA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "HYGIEA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "HYPERION": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "IAPETUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "IDA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "INTERAMNIA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "IO": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ITOKAWA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "IXION": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "JUNO": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "KERBEROS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "KLEOPATRA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "LEUCUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "LUTETIA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MAKEMAKE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MARS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MATHILDE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MERCURY": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MIMAS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MIRANDA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MOON": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "MS4": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "NEREID": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "NIX": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "OBERON": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ORCUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "ORUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "OUMUAMUA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "PALLAS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "PATROCLUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "PHOBOS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "PHOEBE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "PLUTO": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "POLYMELE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "PROTEUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "PSYCHE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "QUAOAR": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "RHEA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "RYUGU": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "SALACIA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "SEDNA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "SELAM": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "STEINS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "STYX": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "SWIFTTUTTLE": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "TEMPEL1": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "TETHYS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "THEMIS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "TITAN": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "TITANIA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "TOUTATIS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "TRITON": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "UMBRIEL": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "VARUNA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "VENUS": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "VESTA": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        },
        "WILD2": {
          "METALS": "125",
          "ORGANICS": "125",
          "SILICATES": "125",
          "VOLATILES": "125"
        }
      },
      "D": {
        "AMUN": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "APOPHIS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ARIEL": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ARROKOTH": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ASTEROID_6178": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ATLAS3I": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "BENNU": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "BORISOV": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "BORRELLY": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "BRAILLE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "CALLISTO": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "CERES": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "CHARON": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "CHIRON": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "COMET_67P": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "COMET_HALLEY": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "DACTYL": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "DAVIDA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "DEIMOS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "DIDYMOS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "DINKINESH": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "DIONE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "DONALDJOHANSON": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ENCELADUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ERIS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "EROS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "EUROPA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "EURYBATES": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "GANYMEDE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "GASPRA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "GONGGONG": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "HARTLEY2": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "HAUMEA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "HYDRA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "HYGIEA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "HYPERION": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "IAPETUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "IDA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "INTERAMNIA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "IO": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ITOKAWA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "IXION": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "JUNO": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "KERBEROS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "KLEOPATRA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "LEUCUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "LUTETIA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MAKEMAKE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MARS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MATHILDE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MERCURY": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MIMAS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MIRANDA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MOON": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "MS4": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "NEREID": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "NIX": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "OBERON": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ORCUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "ORUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "OUMUAMUA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "PALLAS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "PATROCLUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "PHOBOS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "PHOEBE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "PLUTO": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "POLYMELE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "PROTEUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "PSYCHE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "QUAOAR": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "RHEA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "RYUGU": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "SALACIA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "SEDNA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "SELAM": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "STEINS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "STYX": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "SWIFTTUTTLE": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "TEMPEL1": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "TETHYS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "THEMIS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "TITAN": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "TITANIA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "TOUTATIS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "TRITON": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "UMBRIEL": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "VARUNA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "VENUS": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "VESTA": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        },
        "WILD2": {
          "METALS": "25",
          "ORGANICS": "25",
          "SILICATES": "25",
          "VOLATILES": "25"
        }
      },
      "E": {
        "AMUN": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "APOPHIS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ARIEL": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ARROKOTH": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ASTEROID_6178": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ATLAS3I": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "BENNU": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "BORISOV": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "BORRELLY": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "BRAILLE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "CALLISTO": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "CERES": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "CHARON": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "CHIRON": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "COMET_67P": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "COMET_HALLEY": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "DACTYL": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "DAVIDA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "DEIMOS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "DIDYMOS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "DINKINESH": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "DIONE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "DONALDJOHANSON": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ENCELADUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ERIS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "EROS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "EUROPA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "EURYBATES": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "GANYMEDE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "GASPRA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "GONGGONG": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "HARTLEY2": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "HAUMEA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "HYDRA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "HYGIEA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "HYPERION": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "IAPETUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "IDA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "INTERAMNIA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "IO": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ITOKAWA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "IXION": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "JUNO": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "KERBEROS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "KLEOPATRA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "LEUCUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "LUTETIA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MAKEMAKE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MARS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MATHILDE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MERCURY": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MIMAS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MIRANDA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MOON": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "MS4": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "NEREID": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "NIX": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "OBERON": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ORCUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "ORUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "OUMUAMUA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "PALLAS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "PATROCLUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "PHOBOS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "PHOEBE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "PLUTO": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "POLYMELE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "PROTEUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "PSYCHE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "QUAOAR": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "RHEA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "RYUGU": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "SALACIA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "SEDNA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "SELAM": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "STEINS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "STYX": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "SWIFTTUTTLE": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "TEMPEL1": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "TETHYS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "THEMIS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "TITAN": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "TITANIA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "TOUTATIS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "TRITON": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "UMBRIEL": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "VARUNA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "VENUS": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "VESTA": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        },
        "WILD2": {
          "METALS": "50",
          "ORGANICS": "50",
          "SILICATES": "50",
          "VOLATILES": "50"
        }
      }
    },
    "runs": [
      {
        "name": "X0",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": false,
        "B": false,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": false,
        "owner_reinvestment_share": "0",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "S0_A0",
        "A": false,
        "B": false,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": false,
        "owner_reinvestment_share": "0",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "S0_C",
        "A": false,
        "B": false,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
      {
        "name": "B1",
        "source": "C",
        "second_projects_enabled": true,
        "local_reinvestment_share": "1",
        "second_project_cost_share": "0.5",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": false,
        "B": true,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
      {
        "name": "B2",
        "source": "C",
        "second_projects_enabled": true,
        "local_reinvestment_share": "1",
        "second_project_cost_share": "0.25",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": false,
        "B": true,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
      {
        "name": "A1",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": true,
        "B": false,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
      {
        "name": "A2",
        "source": "C",
        "second_projects_enabled": true,
        "local_reinvestment_share": "1",
        "second_project_cost_share": "1",
        "discovery_units_per_operating_year": "0.5",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": true,
        "B": false,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
      {
        "name": "A3",
        "source": "C",
        "second_projects_enabled": true,
        "local_reinvestment_share": "1",
        "second_project_cost_share": "1",
        "discovery_units_per_operating_year": "0.5",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": null,
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": true,
        "B": false,
        "C": false,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0.01",
        "price_index": "rising",
        "tranches": [
          {
            "level": "1.05",
            "units": "10"
          },
          {
            "level": "1.15",
            "units": "10"
          }
        ]
      },
      {
        "name": "C1",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": "20",
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": false,
        "B": false,
        "C": true,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0",
        "price_index": "flat",
        "tranches": []
      },
      {
        "name": "ALL",
        "source": "C",
        "second_projects_enabled": true,
        "local_reinvestment_share": "1",
        "second_project_cost_share": "0.5",
        "discovery_units_per_operating_year": "0.5",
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
        "local_authored_classification": "PLACEHOLDER \u2014 illustrative local demand sweep",
        "owner_reinvestment_enabled": true,
        "owner_reinvestment_share": "1",
        "max_payback_years": "20",
        "owner_authored_classification": "PLACEHOLDER",
        "owner_reference": "D1",
        "A": true,
        "B": true,
        "C": true,
        "growth_classification": "PLACEHOLDER",
        "maintenance_rate": "0.01",
        "price_index": "rising",
        "tranches": [
          {
            "level": "1.05",
            "units": "10"
          },
          {
            "level": "1.15",
            "units": "10"
          }
        ]
      }
    ],
    "expected_database_sha256": "e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde",
    "recorded_control_sha256": "4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430",
    "raw_file_limit_bytes": 25000000,
    "discovery_placeholder_labels": {
      "0": "no discovery control",
      "0.25": "low placeholder, one quarter annual quantity per operating year",
      "0.5": "medium placeholder, half annual quantity per operating year",
      "1": "full replacement placeholder, one annual quantity per operating year; stress case, run last"
    }
  },
  "plumbing": {
    "checkpoint_interval_years": 25,
    "log_interval_years": 10,
    "checkpoint_chunk_rows": 2048,
    "retention_definition": "Annual full scheduled extraction quantity times family unit operating cost times retention years. Keep existing reserve; withhold additional cash up to available payout, owner first, then financier, then local reinvestment. No additional cash creation.",
    "source_step6": "recorded full replacement scenario",
    "retention_default_years": 0
  },
  "local_demand": {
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
  },
  "owner_reinvestment": {
    "classification": "PLACEHOLDER",
    "source_commit": "bb85c1e14e58a395d03d8c091dbc5b3441a6e58d",
    "source_folder": "local_demand_kt_20261228",
    "payback_basis": "Existing family annual quantity times (unit_sale_price minus unit_opex), full mission plus construction plus operating float commitment.",
    "payback_placeholders": {
      "A": "20",
      "B": "10",
      "reason": "D1 first-project payback distribution from committed selection and family price tables: median 10.15 years, upper quartile 11.89, 27/56 at most 10, 53/56 at most 20. A admits most baseline sites; B approximately median. No canon tuning."
    },
    "funding": "A further candidate can be paid in full from last-year same-owner/body reinvestment funds, separately from existing returns; eligible mine funds preferred if both sources qualify. Retain the existing mandatory second operating year transfer. No mixing or bridging with other receipts except atomic transfer into authorized sponsor budget immediately followed by full project commitment.",
    "logging": "Owner tests and union selection rejection counts separately; exhausted original site is one no-deposit candidate opportunity each year."
  },
  "growth": {
    "classification": "PLACEHOLDER \u2014 all scenario numbers, inherited settings, rates and case switches are experimental.",
    "reference_folder": "owner_reinvest_kt_20261228",
    "reference_commit": "12424558d0deb0217ce8e595b393f0259c176a7e",
    "reference_case": "O1",
    "report_years": [
      2100,
      2226
    ],
    "defaults": {
      "A": false,
      "B": false,
      "C": false
    },
    "capacity_step": "3",
    "maintenance_default": "0",
    "price_default": "1",
    "index_paths": {
      "flat": {
        "METALS": {
          "2026": "1",
          "2027": "1",
          "2028": "1",
          "2029": "1",
          "2030": "1",
          "2031": "1",
          "2032": "1",
          "2033": "1",
          "2034": "1",
          "2035": "1",
          "2036": "1",
          "2037": "1",
          "2038": "1",
          "2039": "1",
          "2040": "1",
          "2041": "1",
          "2042": "1",
          "2043": "1",
          "2044": "1",
          "2045": "1",
          "2046": "1",
          "2047": "1",
          "2048": "1",
          "2049": "1",
          "2050": "1",
          "2051": "1",
          "2052": "1",
          "2053": "1",
          "2054": "1",
          "2055": "1",
          "2056": "1",
          "2057": "1",
          "2058": "1",
          "2059": "1",
          "2060": "1",
          "2061": "1",
          "2062": "1",
          "2063": "1",
          "2064": "1",
          "2065": "1",
          "2066": "1",
          "2067": "1",
          "2068": "1",
          "2069": "1",
          "2070": "1",
          "2071": "1",
          "2072": "1",
          "2073": "1",
          "2074": "1",
          "2075": "1",
          "2076": "1",
          "2077": "1",
          "2078": "1",
          "2079": "1",
          "2080": "1",
          "2081": "1",
          "2082": "1",
          "2083": "1",
          "2084": "1",
          "2085": "1",
          "2086": "1",
          "2087": "1",
          "2088": "1",
          "2089": "1",
          "2090": "1",
          "2091": "1",
          "2092": "1",
          "2093": "1",
          "2094": "1",
          "2095": "1",
          "2096": "1",
          "2097": "1",
          "2098": "1",
          "2099": "1",
          "2100": "1",
          "2101": "1",
          "2102": "1",
          "2103": "1",
          "2104": "1",
          "2105": "1",
          "2106": "1",
          "2107": "1",
          "2108": "1",
          "2109": "1",
          "2110": "1",
          "2111": "1",
          "2112": "1",
          "2113": "1",
          "2114": "1",
          "2115": "1",
          "2116": "1",
          "2117": "1",
          "2118": "1",
          "2119": "1",
          "2120": "1",
          "2121": "1",
          "2122": "1",
          "2123": "1",
          "2124": "1",
          "2125": "1",
          "2126": "1",
          "2127": "1",
          "2128": "1",
          "2129": "1",
          "2130": "1",
          "2131": "1",
          "2132": "1",
          "2133": "1",
          "2134": "1",
          "2135": "1",
          "2136": "1",
          "2137": "1",
          "2138": "1",
          "2139": "1",
          "2140": "1",
          "2141": "1",
          "2142": "1",
          "2143": "1",
          "2144": "1",
          "2145": "1",
          "2146": "1",
          "2147": "1",
          "2148": "1",
          "2149": "1",
          "2150": "1",
          "2151": "1",
          "2152": "1",
          "2153": "1",
          "2154": "1",
          "2155": "1",
          "2156": "1",
          "2157": "1",
          "2158": "1",
          "2159": "1",
          "2160": "1",
          "2161": "1",
          "2162": "1",
          "2163": "1",
          "2164": "1",
          "2165": "1",
          "2166": "1",
          "2167": "1",
          "2168": "1",
          "2169": "1",
          "2170": "1",
          "2171": "1",
          "2172": "1",
          "2173": "1",
          "2174": "1",
          "2175": "1",
          "2176": "1",
          "2177": "1",
          "2178": "1",
          "2179": "1",
          "2180": "1",
          "2181": "1",
          "2182": "1",
          "2183": "1",
          "2184": "1",
          "2185": "1",
          "2186": "1",
          "2187": "1",
          "2188": "1",
          "2189": "1",
          "2190": "1",
          "2191": "1",
          "2192": "1",
          "2193": "1",
          "2194": "1",
          "2195": "1",
          "2196": "1",
          "2197": "1",
          "2198": "1",
          "2199": "1",
          "2200": "1",
          "2201": "1",
          "2202": "1",
          "2203": "1",
          "2204": "1",
          "2205": "1",
          "2206": "1",
          "2207": "1",
          "2208": "1",
          "2209": "1",
          "2210": "1",
          "2211": "1",
          "2212": "1",
          "2213": "1",
          "2214": "1",
          "2215": "1",
          "2216": "1",
          "2217": "1",
          "2218": "1",
          "2219": "1",
          "2220": "1",
          "2221": "1",
          "2222": "1",
          "2223": "1",
          "2224": "1",
          "2225": "1",
          "2226": "1"
        },
        "ORGANICS": {
          "2026": "1",
          "2027": "1",
          "2028": "1",
          "2029": "1",
          "2030": "1",
          "2031": "1",
          "2032": "1",
          "2033": "1",
          "2034": "1",
          "2035": "1",
          "2036": "1",
          "2037": "1",
          "2038": "1",
          "2039": "1",
          "2040": "1",
          "2041": "1",
          "2042": "1",
          "2043": "1",
          "2044": "1",
          "2045": "1",
          "2046": "1",
          "2047": "1",
          "2048": "1",
          "2049": "1",
          "2050": "1",
          "2051": "1",
          "2052": "1",
          "2053": "1",
          "2054": "1",
          "2055": "1",
          "2056": "1",
          "2057": "1",
          "2058": "1",
          "2059": "1",
          "2060": "1",
          "2061": "1",
          "2062": "1",
          "2063": "1",
          "2064": "1",
          "2065": "1",
          "2066": "1",
          "2067": "1",
          "2068": "1",
          "2069": "1",
          "2070": "1",
          "2071": "1",
          "2072": "1",
          "2073": "1",
          "2074": "1",
          "2075": "1",
          "2076": "1",
          "2077": "1",
          "2078": "1",
          "2079": "1",
          "2080": "1",
          "2081": "1",
          "2082": "1",
          "2083": "1",
          "2084": "1",
          "2085": "1",
          "2086": "1",
          "2087": "1",
          "2088": "1",
          "2089": "1",
          "2090": "1",
          "2091": "1",
          "2092": "1",
          "2093": "1",
          "2094": "1",
          "2095": "1",
          "2096": "1",
          "2097": "1",
          "2098": "1",
          "2099": "1",
          "2100": "1",
          "2101": "1",
          "2102": "1",
          "2103": "1",
          "2104": "1",
          "2105": "1",
          "2106": "1",
          "2107": "1",
          "2108": "1",
          "2109": "1",
          "2110": "1",
          "2111": "1",
          "2112": "1",
          "2113": "1",
          "2114": "1",
          "2115": "1",
          "2116": "1",
          "2117": "1",
          "2118": "1",
          "2119": "1",
          "2120": "1",
          "2121": "1",
          "2122": "1",
          "2123": "1",
          "2124": "1",
          "2125": "1",
          "2126": "1",
          "2127": "1",
          "2128": "1",
          "2129": "1",
          "2130": "1",
          "2131": "1",
          "2132": "1",
          "2133": "1",
          "2134": "1",
          "2135": "1",
          "2136": "1",
          "2137": "1",
          "2138": "1",
          "2139": "1",
          "2140": "1",
          "2141": "1",
          "2142": "1",
          "2143": "1",
          "2144": "1",
          "2145": "1",
          "2146": "1",
          "2147": "1",
          "2148": "1",
          "2149": "1",
          "2150": "1",
          "2151": "1",
          "2152": "1",
          "2153": "1",
          "2154": "1",
          "2155": "1",
          "2156": "1",
          "2157": "1",
          "2158": "1",
          "2159": "1",
          "2160": "1",
          "2161": "1",
          "2162": "1",
          "2163": "1",
          "2164": "1",
          "2165": "1",
          "2166": "1",
          "2167": "1",
          "2168": "1",
          "2169": "1",
          "2170": "1",
          "2171": "1",
          "2172": "1",
          "2173": "1",
          "2174": "1",
          "2175": "1",
          "2176": "1",
          "2177": "1",
          "2178": "1",
          "2179": "1",
          "2180": "1",
          "2181": "1",
          "2182": "1",
          "2183": "1",
          "2184": "1",
          "2185": "1",
          "2186": "1",
          "2187": "1",
          "2188": "1",
          "2189": "1",
          "2190": "1",
          "2191": "1",
          "2192": "1",
          "2193": "1",
          "2194": "1",
          "2195": "1",
          "2196": "1",
          "2197": "1",
          "2198": "1",
          "2199": "1",
          "2200": "1",
          "2201": "1",
          "2202": "1",
          "2203": "1",
          "2204": "1",
          "2205": "1",
          "2206": "1",
          "2207": "1",
          "2208": "1",
          "2209": "1",
          "2210": "1",
          "2211": "1",
          "2212": "1",
          "2213": "1",
          "2214": "1",
          "2215": "1",
          "2216": "1",
          "2217": "1",
          "2218": "1",
          "2219": "1",
          "2220": "1",
          "2221": "1",
          "2222": "1",
          "2223": "1",
          "2224": "1",
          "2225": "1",
          "2226": "1"
        },
        "SILICATES": {
          "2026": "1",
          "2027": "1",
          "2028": "1",
          "2029": "1",
          "2030": "1",
          "2031": "1",
          "2032": "1",
          "2033": "1",
          "2034": "1",
          "2035": "1",
          "2036": "1",
          "2037": "1",
          "2038": "1",
          "2039": "1",
          "2040": "1",
          "2041": "1",
          "2042": "1",
          "2043": "1",
          "2044": "1",
          "2045": "1",
          "2046": "1",
          "2047": "1",
          "2048": "1",
          "2049": "1",
          "2050": "1",
          "2051": "1",
          "2052": "1",
          "2053": "1",
          "2054": "1",
          "2055": "1",
          "2056": "1",
          "2057": "1",
          "2058": "1",
          "2059": "1",
          "2060": "1",
          "2061": "1",
          "2062": "1",
          "2063": "1",
          "2064": "1",
          "2065": "1",
          "2066": "1",
          "2067": "1",
          "2068": "1",
          "2069": "1",
          "2070": "1",
          "2071": "1",
          "2072": "1",
          "2073": "1",
          "2074": "1",
          "2075": "1",
          "2076": "1",
          "2077": "1",
          "2078": "1",
          "2079": "1",
          "2080": "1",
          "2081": "1",
          "2082": "1",
          "2083": "1",
          "2084": "1",
          "2085": "1",
          "2086": "1",
          "2087": "1",
          "2088": "1",
          "2089": "1",
          "2090": "1",
          "2091": "1",
          "2092": "1",
          "2093": "1",
          "2094": "1",
          "2095": "1",
          "2096": "1",
          "2097": "1",
          "2098": "1",
          "2099": "1",
          "2100": "1",
          "2101": "1",
          "2102": "1",
          "2103": "1",
          "2104": "1",
          "2105": "1",
          "2106": "1",
          "2107": "1",
          "2108": "1",
          "2109": "1",
          "2110": "1",
          "2111": "1",
          "2112": "1",
          "2113": "1",
          "2114": "1",
          "2115": "1",
          "2116": "1",
          "2117": "1",
          "2118": "1",
          "2119": "1",
          "2120": "1",
          "2121": "1",
          "2122": "1",
          "2123": "1",
          "2124": "1",
          "2125": "1",
          "2126": "1",
          "2127": "1",
          "2128": "1",
          "2129": "1",
          "2130": "1",
          "2131": "1",
          "2132": "1",
          "2133": "1",
          "2134": "1",
          "2135": "1",
          "2136": "1",
          "2137": "1",
          "2138": "1",
          "2139": "1",
          "2140": "1",
          "2141": "1",
          "2142": "1",
          "2143": "1",
          "2144": "1",
          "2145": "1",
          "2146": "1",
          "2147": "1",
          "2148": "1",
          "2149": "1",
          "2150": "1",
          "2151": "1",
          "2152": "1",
          "2153": "1",
          "2154": "1",
          "2155": "1",
          "2156": "1",
          "2157": "1",
          "2158": "1",
          "2159": "1",
          "2160": "1",
          "2161": "1",
          "2162": "1",
          "2163": "1",
          "2164": "1",
          "2165": "1",
          "2166": "1",
          "2167": "1",
          "2168": "1",
          "2169": "1",
          "2170": "1",
          "2171": "1",
          "2172": "1",
          "2173": "1",
          "2174": "1",
          "2175": "1",
          "2176": "1",
          "2177": "1",
          "2178": "1",
          "2179": "1",
          "2180": "1",
          "2181": "1",
          "2182": "1",
          "2183": "1",
          "2184": "1",
          "2185": "1",
          "2186": "1",
          "2187": "1",
          "2188": "1",
          "2189": "1",
          "2190": "1",
          "2191": "1",
          "2192": "1",
          "2193": "1",
          "2194": "1",
          "2195": "1",
          "2196": "1",
          "2197": "1",
          "2198": "1",
          "2199": "1",
          "2200": "1",
          "2201": "1",
          "2202": "1",
          "2203": "1",
          "2204": "1",
          "2205": "1",
          "2206": "1",
          "2207": "1",
          "2208": "1",
          "2209": "1",
          "2210": "1",
          "2211": "1",
          "2212": "1",
          "2213": "1",
          "2214": "1",
          "2215": "1",
          "2216": "1",
          "2217": "1",
          "2218": "1",
          "2219": "1",
          "2220": "1",
          "2221": "1",
          "2222": "1",
          "2223": "1",
          "2224": "1",
          "2225": "1",
          "2226": "1"
        },
        "VOLATILES": {
          "2026": "1",
          "2027": "1",
          "2028": "1",
          "2029": "1",
          "2030": "1",
          "2031": "1",
          "2032": "1",
          "2033": "1",
          "2034": "1",
          "2035": "1",
          "2036": "1",
          "2037": "1",
          "2038": "1",
          "2039": "1",
          "2040": "1",
          "2041": "1",
          "2042": "1",
          "2043": "1",
          "2044": "1",
          "2045": "1",
          "2046": "1",
          "2047": "1",
          "2048": "1",
          "2049": "1",
          "2050": "1",
          "2051": "1",
          "2052": "1",
          "2053": "1",
          "2054": "1",
          "2055": "1",
          "2056": "1",
          "2057": "1",
          "2058": "1",
          "2059": "1",
          "2060": "1",
          "2061": "1",
          "2062": "1",
          "2063": "1",
          "2064": "1",
          "2065": "1",
          "2066": "1",
          "2067": "1",
          "2068": "1",
          "2069": "1",
          "2070": "1",
          "2071": "1",
          "2072": "1",
          "2073": "1",
          "2074": "1",
          "2075": "1",
          "2076": "1",
          "2077": "1",
          "2078": "1",
          "2079": "1",
          "2080": "1",
          "2081": "1",
          "2082": "1",
          "2083": "1",
          "2084": "1",
          "2085": "1",
          "2086": "1",
          "2087": "1",
          "2088": "1",
          "2089": "1",
          "2090": "1",
          "2091": "1",
          "2092": "1",
          "2093": "1",
          "2094": "1",
          "2095": "1",
          "2096": "1",
          "2097": "1",
          "2098": "1",
          "2099": "1",
          "2100": "1",
          "2101": "1",
          "2102": "1",
          "2103": "1",
          "2104": "1",
          "2105": "1",
          "2106": "1",
          "2107": "1",
          "2108": "1",
          "2109": "1",
          "2110": "1",
          "2111": "1",
          "2112": "1",
          "2113": "1",
          "2114": "1",
          "2115": "1",
          "2116": "1",
          "2117": "1",
          "2118": "1",
          "2119": "1",
          "2120": "1",
          "2121": "1",
          "2122": "1",
          "2123": "1",
          "2124": "1",
          "2125": "1",
          "2126": "1",
          "2127": "1",
          "2128": "1",
          "2129": "1",
          "2130": "1",
          "2131": "1",
          "2132": "1",
          "2133": "1",
          "2134": "1",
          "2135": "1",
          "2136": "1",
          "2137": "1",
          "2138": "1",
          "2139": "1",
          "2140": "1",
          "2141": "1",
          "2142": "1",
          "2143": "1",
          "2144": "1",
          "2145": "1",
          "2146": "1",
          "2147": "1",
          "2148": "1",
          "2149": "1",
          "2150": "1",
          "2151": "1",
          "2152": "1",
          "2153": "1",
          "2154": "1",
          "2155": "1",
          "2156": "1",
          "2157": "1",
          "2158": "1",
          "2159": "1",
          "2160": "1",
          "2161": "1",
          "2162": "1",
          "2163": "1",
          "2164": "1",
          "2165": "1",
          "2166": "1",
          "2167": "1",
          "2168": "1",
          "2169": "1",
          "2170": "1",
          "2171": "1",
          "2172": "1",
          "2173": "1",
          "2174": "1",
          "2175": "1",
          "2176": "1",
          "2177": "1",
          "2178": "1",
          "2179": "1",
          "2180": "1",
          "2181": "1",
          "2182": "1",
          "2183": "1",
          "2184": "1",
          "2185": "1",
          "2186": "1",
          "2187": "1",
          "2188": "1",
          "2189": "1",
          "2190": "1",
          "2191": "1",
          "2192": "1",
          "2193": "1",
          "2194": "1",
          "2195": "1",
          "2196": "1",
          "2197": "1",
          "2198": "1",
          "2199": "1",
          "2200": "1",
          "2201": "1",
          "2202": "1",
          "2203": "1",
          "2204": "1",
          "2205": "1",
          "2206": "1",
          "2207": "1",
          "2208": "1",
          "2209": "1",
          "2210": "1",
          "2211": "1",
          "2212": "1",
          "2213": "1",
          "2214": "1",
          "2215": "1",
          "2216": "1",
          "2217": "1",
          "2218": "1",
          "2219": "1",
          "2220": "1",
          "2221": "1",
          "2222": "1",
          "2223": "1",
          "2224": "1",
          "2225": "1",
          "2226": "1"
        }
      },
      "rising": {
        "METALS": {
          "2026": "1.000",
          "2027": "1.001",
          "2028": "1.002",
          "2029": "1.003",
          "2030": "1.004",
          "2031": "1.005",
          "2032": "1.006",
          "2033": "1.007",
          "2034": "1.008",
          "2035": "1.009",
          "2036": "1.010",
          "2037": "1.011",
          "2038": "1.012",
          "2039": "1.013",
          "2040": "1.014",
          "2041": "1.015",
          "2042": "1.016",
          "2043": "1.017",
          "2044": "1.018",
          "2045": "1.019",
          "2046": "1.020",
          "2047": "1.021",
          "2048": "1.022",
          "2049": "1.023",
          "2050": "1.024",
          "2051": "1.025",
          "2052": "1.026",
          "2053": "1.027",
          "2054": "1.028",
          "2055": "1.029",
          "2056": "1.030",
          "2057": "1.031",
          "2058": "1.032",
          "2059": "1.033",
          "2060": "1.034",
          "2061": "1.035",
          "2062": "1.036",
          "2063": "1.037",
          "2064": "1.038",
          "2065": "1.039",
          "2066": "1.040",
          "2067": "1.041",
          "2068": "1.042",
          "2069": "1.043",
          "2070": "1.044",
          "2071": "1.045",
          "2072": "1.046",
          "2073": "1.047",
          "2074": "1.048",
          "2075": "1.049",
          "2076": "1.050",
          "2077": "1.051",
          "2078": "1.052",
          "2079": "1.053",
          "2080": "1.054",
          "2081": "1.055",
          "2082": "1.056",
          "2083": "1.057",
          "2084": "1.058",
          "2085": "1.059",
          "2086": "1.060",
          "2087": "1.061",
          "2088": "1.062",
          "2089": "1.063",
          "2090": "1.064",
          "2091": "1.065",
          "2092": "1.066",
          "2093": "1.067",
          "2094": "1.068",
          "2095": "1.069",
          "2096": "1.070",
          "2097": "1.071",
          "2098": "1.072",
          "2099": "1.073",
          "2100": "1.074",
          "2101": "1.075",
          "2102": "1.076",
          "2103": "1.077",
          "2104": "1.078",
          "2105": "1.079",
          "2106": "1.080",
          "2107": "1.081",
          "2108": "1.082",
          "2109": "1.083",
          "2110": "1.084",
          "2111": "1.085",
          "2112": "1.086",
          "2113": "1.087",
          "2114": "1.088",
          "2115": "1.089",
          "2116": "1.090",
          "2117": "1.091",
          "2118": "1.092",
          "2119": "1.093",
          "2120": "1.094",
          "2121": "1.095",
          "2122": "1.096",
          "2123": "1.097",
          "2124": "1.098",
          "2125": "1.099",
          "2126": "1.100",
          "2127": "1.101",
          "2128": "1.102",
          "2129": "1.103",
          "2130": "1.104",
          "2131": "1.105",
          "2132": "1.106",
          "2133": "1.107",
          "2134": "1.108",
          "2135": "1.109",
          "2136": "1.110",
          "2137": "1.111",
          "2138": "1.112",
          "2139": "1.113",
          "2140": "1.114",
          "2141": "1.115",
          "2142": "1.116",
          "2143": "1.117",
          "2144": "1.118",
          "2145": "1.119",
          "2146": "1.120",
          "2147": "1.121",
          "2148": "1.122",
          "2149": "1.123",
          "2150": "1.124",
          "2151": "1.125",
          "2152": "1.126",
          "2153": "1.127",
          "2154": "1.128",
          "2155": "1.129",
          "2156": "1.130",
          "2157": "1.131",
          "2158": "1.132",
          "2159": "1.133",
          "2160": "1.134",
          "2161": "1.135",
          "2162": "1.136",
          "2163": "1.137",
          "2164": "1.138",
          "2165": "1.139",
          "2166": "1.140",
          "2167": "1.141",
          "2168": "1.142",
          "2169": "1.143",
          "2170": "1.144",
          "2171": "1.145",
          "2172": "1.146",
          "2173": "1.147",
          "2174": "1.148",
          "2175": "1.149",
          "2176": "1.150",
          "2177": "1.151",
          "2178": "1.152",
          "2179": "1.153",
          "2180": "1.154",
          "2181": "1.155",
          "2182": "1.156",
          "2183": "1.157",
          "2184": "1.158",
          "2185": "1.159",
          "2186": "1.160",
          "2187": "1.161",
          "2188": "1.162",
          "2189": "1.163",
          "2190": "1.164",
          "2191": "1.165",
          "2192": "1.166",
          "2193": "1.167",
          "2194": "1.168",
          "2195": "1.169",
          "2196": "1.170",
          "2197": "1.171",
          "2198": "1.172",
          "2199": "1.173",
          "2200": "1.174",
          "2201": "1.175",
          "2202": "1.176",
          "2203": "1.177",
          "2204": "1.178",
          "2205": "1.179",
          "2206": "1.180",
          "2207": "1.181",
          "2208": "1.182",
          "2209": "1.183",
          "2210": "1.184",
          "2211": "1.185",
          "2212": "1.186",
          "2213": "1.187",
          "2214": "1.188",
          "2215": "1.189",
          "2216": "1.190",
          "2217": "1.191",
          "2218": "1.192",
          "2219": "1.193",
          "2220": "1.194",
          "2221": "1.195",
          "2222": "1.196",
          "2223": "1.197",
          "2224": "1.198",
          "2225": "1.199",
          "2226": "1.200"
        },
        "ORGANICS": {
          "2026": "1.000",
          "2027": "1.001",
          "2028": "1.002",
          "2029": "1.003",
          "2030": "1.004",
          "2031": "1.005",
          "2032": "1.006",
          "2033": "1.007",
          "2034": "1.008",
          "2035": "1.009",
          "2036": "1.010",
          "2037": "1.011",
          "2038": "1.012",
          "2039": "1.013",
          "2040": "1.014",
          "2041": "1.015",
          "2042": "1.016",
          "2043": "1.017",
          "2044": "1.018",
          "2045": "1.019",
          "2046": "1.020",
          "2047": "1.021",
          "2048": "1.022",
          "2049": "1.023",
          "2050": "1.024",
          "2051": "1.025",
          "2052": "1.026",
          "2053": "1.027",
          "2054": "1.028",
          "2055": "1.029",
          "2056": "1.030",
          "2057": "1.031",
          "2058": "1.032",
          "2059": "1.033",
          "2060": "1.034",
          "2061": "1.035",
          "2062": "1.036",
          "2063": "1.037",
          "2064": "1.038",
          "2065": "1.039",
          "2066": "1.040",
          "2067": "1.041",
          "2068": "1.042",
          "2069": "1.043",
          "2070": "1.044",
          "2071": "1.045",
          "2072": "1.046",
          "2073": "1.047",
          "2074": "1.048",
          "2075": "1.049",
          "2076": "1.050",
          "2077": "1.051",
          "2078": "1.052",
          "2079": "1.053",
          "2080": "1.054",
          "2081": "1.055",
          "2082": "1.056",
          "2083": "1.057",
          "2084": "1.058",
          "2085": "1.059",
          "2086": "1.060",
          "2087": "1.061",
          "2088": "1.062",
          "2089": "1.063",
          "2090": "1.064",
          "2091": "1.065",
          "2092": "1.066",
          "2093": "1.067",
          "2094": "1.068",
          "2095": "1.069",
          "2096": "1.070",
          "2097": "1.071",
          "2098": "1.072",
          "2099": "1.073",
          "2100": "1.074",
          "2101": "1.075",
          "2102": "1.076",
          "2103": "1.077",
          "2104": "1.078",
          "2105": "1.079",
          "2106": "1.080",
          "2107": "1.081",
          "2108": "1.082",
          "2109": "1.083",
          "2110": "1.084",
          "2111": "1.085",
          "2112": "1.086",
          "2113": "1.087",
          "2114": "1.088",
          "2115": "1.089",
          "2116": "1.090",
          "2117": "1.091",
          "2118": "1.092",
          "2119": "1.093",
          "2120": "1.094",
          "2121": "1.095",
          "2122": "1.096",
          "2123": "1.097",
          "2124": "1.098",
          "2125": "1.099",
          "2126": "1.100",
          "2127": "1.101",
          "2128": "1.102",
          "2129": "1.103",
          "2130": "1.104",
          "2131": "1.105",
          "2132": "1.106",
          "2133": "1.107",
          "2134": "1.108",
          "2135": "1.109",
          "2136": "1.110",
          "2137": "1.111",
          "2138": "1.112",
          "2139": "1.113",
          "2140": "1.114",
          "2141": "1.115",
          "2142": "1.116",
          "2143": "1.117",
          "2144": "1.118",
          "2145": "1.119",
          "2146": "1.120",
          "2147": "1.121",
          "2148": "1.122",
          "2149": "1.123",
          "2150": "1.124",
          "2151": "1.125",
          "2152": "1.126",
          "2153": "1.127",
          "2154": "1.128",
          "2155": "1.129",
          "2156": "1.130",
          "2157": "1.131",
          "2158": "1.132",
          "2159": "1.133",
          "2160": "1.134",
          "2161": "1.135",
          "2162": "1.136",
          "2163": "1.137",
          "2164": "1.138",
          "2165": "1.139",
          "2166": "1.140",
          "2167": "1.141",
          "2168": "1.142",
          "2169": "1.143",
          "2170": "1.144",
          "2171": "1.145",
          "2172": "1.146",
          "2173": "1.147",
          "2174": "1.148",
          "2175": "1.149",
          "2176": "1.150",
          "2177": "1.151",
          "2178": "1.152",
          "2179": "1.153",
          "2180": "1.154",
          "2181": "1.155",
          "2182": "1.156",
          "2183": "1.157",
          "2184": "1.158",
          "2185": "1.159",
          "2186": "1.160",
          "2187": "1.161",
          "2188": "1.162",
          "2189": "1.163",
          "2190": "1.164",
          "2191": "1.165",
          "2192": "1.166",
          "2193": "1.167",
          "2194": "1.168",
          "2195": "1.169",
          "2196": "1.170",
          "2197": "1.171",
          "2198": "1.172",
          "2199": "1.173",
          "2200": "1.174",
          "2201": "1.175",
          "2202": "1.176",
          "2203": "1.177",
          "2204": "1.178",
          "2205": "1.179",
          "2206": "1.180",
          "2207": "1.181",
          "2208": "1.182",
          "2209": "1.183",
          "2210": "1.184",
          "2211": "1.185",
          "2212": "1.186",
          "2213": "1.187",
          "2214": "1.188",
          "2215": "1.189",
          "2216": "1.190",
          "2217": "1.191",
          "2218": "1.192",
          "2219": "1.193",
          "2220": "1.194",
          "2221": "1.195",
          "2222": "1.196",
          "2223": "1.197",
          "2224": "1.198",
          "2225": "1.199",
          "2226": "1.200"
        },
        "SILICATES": {
          "2026": "1.000",
          "2027": "1.001",
          "2028": "1.002",
          "2029": "1.003",
          "2030": "1.004",
          "2031": "1.005",
          "2032": "1.006",
          "2033": "1.007",
          "2034": "1.008",
          "2035": "1.009",
          "2036": "1.010",
          "2037": "1.011",
          "2038": "1.012",
          "2039": "1.013",
          "2040": "1.014",
          "2041": "1.015",
          "2042": "1.016",
          "2043": "1.017",
          "2044": "1.018",
          "2045": "1.019",
          "2046": "1.020",
          "2047": "1.021",
          "2048": "1.022",
          "2049": "1.023",
          "2050": "1.024",
          "2051": "1.025",
          "2052": "1.026",
          "2053": "1.027",
          "2054": "1.028",
          "2055": "1.029",
          "2056": "1.030",
          "2057": "1.031",
          "2058": "1.032",
          "2059": "1.033",
          "2060": "1.034",
          "2061": "1.035",
          "2062": "1.036",
          "2063": "1.037",
          "2064": "1.038",
          "2065": "1.039",
          "2066": "1.040",
          "2067": "1.041",
          "2068": "1.042",
          "2069": "1.043",
          "2070": "1.044",
          "2071": "1.045",
          "2072": "1.046",
          "2073": "1.047",
          "2074": "1.048",
          "2075": "1.049",
          "2076": "1.050",
          "2077": "1.051",
          "2078": "1.052",
          "2079": "1.053",
          "2080": "1.054",
          "2081": "1.055",
          "2082": "1.056",
          "2083": "1.057",
          "2084": "1.058",
          "2085": "1.059",
          "2086": "1.060",
          "2087": "1.061",
          "2088": "1.062",
          "2089": "1.063",
          "2090": "1.064",
          "2091": "1.065",
          "2092": "1.066",
          "2093": "1.067",
          "2094": "1.068",
          "2095": "1.069",
          "2096": "1.070",
          "2097": "1.071",
          "2098": "1.072",
          "2099": "1.073",
          "2100": "1.074",
          "2101": "1.075",
          "2102": "1.076",
          "2103": "1.077",
          "2104": "1.078",
          "2105": "1.079",
          "2106": "1.080",
          "2107": "1.081",
          "2108": "1.082",
          "2109": "1.083",
          "2110": "1.084",
          "2111": "1.085",
          "2112": "1.086",
          "2113": "1.087",
          "2114": "1.088",
          "2115": "1.089",
          "2116": "1.090",
          "2117": "1.091",
          "2118": "1.092",
          "2119": "1.093",
          "2120": "1.094",
          "2121": "1.095",
          "2122": "1.096",
          "2123": "1.097",
          "2124": "1.098",
          "2125": "1.099",
          "2126": "1.100",
          "2127": "1.101",
          "2128": "1.102",
          "2129": "1.103",
          "2130": "1.104",
          "2131": "1.105",
          "2132": "1.106",
          "2133": "1.107",
          "2134": "1.108",
          "2135": "1.109",
          "2136": "1.110",
          "2137": "1.111",
          "2138": "1.112",
          "2139": "1.113",
          "2140": "1.114",
          "2141": "1.115",
          "2142": "1.116",
          "2143": "1.117",
          "2144": "1.118",
          "2145": "1.119",
          "2146": "1.120",
          "2147": "1.121",
          "2148": "1.122",
          "2149": "1.123",
          "2150": "1.124",
          "2151": "1.125",
          "2152": "1.126",
          "2153": "1.127",
          "2154": "1.128",
          "2155": "1.129",
          "2156": "1.130",
          "2157": "1.131",
          "2158": "1.132",
          "2159": "1.133",
          "2160": "1.134",
          "2161": "1.135",
          "2162": "1.136",
          "2163": "1.137",
          "2164": "1.138",
          "2165": "1.139",
          "2166": "1.140",
          "2167": "1.141",
          "2168": "1.142",
          "2169": "1.143",
          "2170": "1.144",
          "2171": "1.145",
          "2172": "1.146",
          "2173": "1.147",
          "2174": "1.148",
          "2175": "1.149",
          "2176": "1.150",
          "2177": "1.151",
          "2178": "1.152",
          "2179": "1.153",
          "2180": "1.154",
          "2181": "1.155",
          "2182": "1.156",
          "2183": "1.157",
          "2184": "1.158",
          "2185": "1.159",
          "2186": "1.160",
          "2187": "1.161",
          "2188": "1.162",
          "2189": "1.163",
          "2190": "1.164",
          "2191": "1.165",
          "2192": "1.166",
          "2193": "1.167",
          "2194": "1.168",
          "2195": "1.169",
          "2196": "1.170",
          "2197": "1.171",
          "2198": "1.172",
          "2199": "1.173",
          "2200": "1.174",
          "2201": "1.175",
          "2202": "1.176",
          "2203": "1.177",
          "2204": "1.178",
          "2205": "1.179",
          "2206": "1.180",
          "2207": "1.181",
          "2208": "1.182",
          "2209": "1.183",
          "2210": "1.184",
          "2211": "1.185",
          "2212": "1.186",
          "2213": "1.187",
          "2214": "1.188",
          "2215": "1.189",
          "2216": "1.190",
          "2217": "1.191",
          "2218": "1.192",
          "2219": "1.193",
          "2220": "1.194",
          "2221": "1.195",
          "2222": "1.196",
          "2223": "1.197",
          "2224": "1.198",
          "2225": "1.199",
          "2226": "1.200"
        },
        "VOLATILES": {
          "2026": "1.000",
          "2027": "1.001",
          "2028": "1.002",
          "2029": "1.003",
          "2030": "1.004",
          "2031": "1.005",
          "2032": "1.006",
          "2033": "1.007",
          "2034": "1.008",
          "2035": "1.009",
          "2036": "1.010",
          "2037": "1.011",
          "2038": "1.012",
          "2039": "1.013",
          "2040": "1.014",
          "2041": "1.015",
          "2042": "1.016",
          "2043": "1.017",
          "2044": "1.018",
          "2045": "1.019",
          "2046": "1.020",
          "2047": "1.021",
          "2048": "1.022",
          "2049": "1.023",
          "2050": "1.024",
          "2051": "1.025",
          "2052": "1.026",
          "2053": "1.027",
          "2054": "1.028",
          "2055": "1.029",
          "2056": "1.030",
          "2057": "1.031",
          "2058": "1.032",
          "2059": "1.033",
          "2060": "1.034",
          "2061": "1.035",
          "2062": "1.036",
          "2063": "1.037",
          "2064": "1.038",
          "2065": "1.039",
          "2066": "1.040",
          "2067": "1.041",
          "2068": "1.042",
          "2069": "1.043",
          "2070": "1.044",
          "2071": "1.045",
          "2072": "1.046",
          "2073": "1.047",
          "2074": "1.048",
          "2075": "1.049",
          "2076": "1.050",
          "2077": "1.051",
          "2078": "1.052",
          "2079": "1.053",
          "2080": "1.054",
          "2081": "1.055",
          "2082": "1.056",
          "2083": "1.057",
          "2084": "1.058",
          "2085": "1.059",
          "2086": "1.060",
          "2087": "1.061",
          "2088": "1.062",
          "2089": "1.063",
          "2090": "1.064",
          "2091": "1.065",
          "2092": "1.066",
          "2093": "1.067",
          "2094": "1.068",
          "2095": "1.069",
          "2096": "1.070",
          "2097": "1.071",
          "2098": "1.072",
          "2099": "1.073",
          "2100": "1.074",
          "2101": "1.075",
          "2102": "1.076",
          "2103": "1.077",
          "2104": "1.078",
          "2105": "1.079",
          "2106": "1.080",
          "2107": "1.081",
          "2108": "1.082",
          "2109": "1.083",
          "2110": "1.084",
          "2111": "1.085",
          "2112": "1.086",
          "2113": "1.087",
          "2114": "1.088",
          "2115": "1.089",
          "2116": "1.090",
          "2117": "1.091",
          "2118": "1.092",
          "2119": "1.093",
          "2120": "1.094",
          "2121": "1.095",
          "2122": "1.096",
          "2123": "1.097",
          "2124": "1.098",
          "2125": "1.099",
          "2126": "1.100",
          "2127": "1.101",
          "2128": "1.102",
          "2129": "1.103",
          "2130": "1.104",
          "2131": "1.105",
          "2132": "1.106",
          "2133": "1.107",
          "2134": "1.108",
          "2135": "1.109",
          "2136": "1.110",
          "2137": "1.111",
          "2138": "1.112",
          "2139": "1.113",
          "2140": "1.114",
          "2141": "1.115",
          "2142": "1.116",
          "2143": "1.117",
          "2144": "1.118",
          "2145": "1.119",
          "2146": "1.120",
          "2147": "1.121",
          "2148": "1.122",
          "2149": "1.123",
          "2150": "1.124",
          "2151": "1.125",
          "2152": "1.126",
          "2153": "1.127",
          "2154": "1.128",
          "2155": "1.129",
          "2156": "1.130",
          "2157": "1.131",
          "2158": "1.132",
          "2159": "1.133",
          "2160": "1.134",
          "2161": "1.135",
          "2162": "1.136",
          "2163": "1.137",
          "2164": "1.138",
          "2165": "1.139",
          "2166": "1.140",
          "2167": "1.141",
          "2168": "1.142",
          "2169": "1.143",
          "2170": "1.144",
          "2171": "1.145",
          "2172": "1.146",
          "2173": "1.147",
          "2174": "1.148",
          "2175": "1.149",
          "2176": "1.150",
          "2177": "1.151",
          "2178": "1.152",
          "2179": "1.153",
          "2180": "1.154",
          "2181": "1.155",
          "2182": "1.156",
          "2183": "1.157",
          "2184": "1.158",
          "2185": "1.159",
          "2186": "1.160",
          "2187": "1.161",
          "2188": "1.162",
          "2189": "1.163",
          "2190": "1.164",
          "2191": "1.165",
          "2192": "1.166",
          "2193": "1.167",
          "2194": "1.168",
          "2195": "1.169",
          "2196": "1.170",
          "2197": "1.171",
          "2198": "1.172",
          "2199": "1.173",
          "2200": "1.174",
          "2201": "1.175",
          "2202": "1.176",
          "2203": "1.177",
          "2204": "1.178",
          "2205": "1.179",
          "2206": "1.180",
          "2207": "1.181",
          "2208": "1.182",
          "2209": "1.183",
          "2210": "1.184",
          "2211": "1.185",
          "2212": "1.186",
          "2213": "1.187",
          "2214": "1.188",
          "2215": "1.189",
          "2216": "1.190",
          "2217": "1.191",
          "2218": "1.192",
          "2219": "1.193",
          "2220": "1.194",
          "2221": "1.195",
          "2222": "1.196",
          "2223": "1.197",
          "2224": "1.198",
          "2225": "1.199",
          "2226": "1.200"
        }
      }
    },
    "reasons": {
      "step": "Three capacity units are the smallest positive integer step giving finite decimal extraction across all templates, including the six-unit template.",
      "maintenance": "One percent of committed capital annually tests a recurring burden without calibrating to outcomes.",
      "prices": "Linear addition of 0.001 to each index per year gives a modest 20 percent increase across this clock.",
      "tranches": "At 1.05 and 1.15 release ten annual units each, equal increments early and late on the rising path.",
      "discovery": "Inherited medium placeholder adds half a template extraction per operating year.",
      "cost": "Half and quarter of the existing mission quote per request. Full construction and operating float unchanged.",
      "payback": "Inherited O2 twenty-year maximum. No new payback cutoff."
    }
  }
}
~~~
