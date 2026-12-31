# Frontier D + S — experimental noncanon

Full 90-body catalog, 20 sponsors, 201 years. Every new authored value is PLACEHOLDER. N5 baseline unchanged; new input identity includes ladder and toggles.

## Authored settings

{
  "classification": "PLACEHOLDER",
  "D_share": "0.30",
  "S_years": 10,
  "depot_family": "VOLATILES",
  "defaults": {
    "frontier_D": false,
    "frontier_S": false
  },
  "region_ladder_sha256": "e398aa72381142fae7849e74a408cc24683c609dc59674f211f283d1e066afd5",
  "orbital_threshold_source": "place_settings.json",
  "baseline": "N5"
}

### Ladder
{
  "classification": "PLACEHOLDER",
  "rungs": [
    "Earth and Moon",
    "Near-Earth and Mars",
    "Main belt",
    "Jupiter system",
    "Saturn system",
    "Uranus and Neptune",
    "Pluto and Kuiper",
    "Comets and visitors"
  ],
  "body_rung": {
    "MOON": 0,
    "AMUN": 1,
    "APOPHIS": 1,
    "ASTEROID_6178": 1,
    "BENNU": 1,
    "DEIMOS": 1,
    "DIDYMOS": 1,
    "EROS": 1,
    "ITOKAWA": 1,
    "MARS": 1,
    "MERCURY": 1,
    "PHOBOS": 1,
    "RYUGU": 1,
    "TOUTATIS": 1,
    "VENUS": 1,
    "BRAILLE": 2,
    "CERES": 2,
    "DACTYL": 2,
    "DAVIDA": 2,
    "DINKINESH": 2,
    "GASPRA": 2,
    "HYGIEA": 2,
    "IDA": 2,
    "INTERAMNIA": 2,
    "JUNO": 2,
    "KLEOPATRA": 2,
    "LUTETIA": 2,
    "MATHILDE": 2,
    "PALLAS": 2,
    "PSYCHE": 2,
    "SELAM": 2,
    "STEINS": 2,
    "THEMIS": 2,
    "VESTA": 2,
    "CALLISTO": 3,
    "DONALDJOHANSON": 3,
    "EUROPA": 3,
    "EURYBATES": 3,
    "GANYMEDE": 3,
    "IO": 3,
    "LEUCUS": 3,
    "ORUS": 3,
    "PATROCLUS": 3,
    "POLYMELE": 3,
    "DIONE": 4,
    "ENCELADUS": 4,
    "HYPERION": 4,
    "IAPETUS": 4,
    "MIMAS": 4,
    "PHOEBE": 4,
    "RHEA": 4,
    "TETHYS": 4,
    "TITAN": 4,
    "ARIEL": 5,
    "MIRANDA": 5,
    "NEREID": 5,
    "OBERON": 5,
    "PROTEUS": 5,
    "TITANIA": 5,
    "TRITON": 5,
    "UMBRIEL": 5,
    "ARROKOTH": 6,
    "CHARON": 6,
    "ERIS": 6,
    "GONGGONG": 6,
    "HAUMEA": 6,
    "HYDRA": 6,
    "IXION": 6,
    "KERBEROS": 6,
    "MAKEMAKE": 6,
    "MS4": 6,
    "NIX": 6,
    "ORCUS": 6,
    "PLUTO": 6,
    "QUAOAR": 6,
    "SALACIA": 6,
    "SEDNA": 6,
    "STYX": 6,
    "VARUNA": 6,
    "ATLAS3I": 7,
    "BORISOV": 7,
    "BORRELLY": 7,
    "CHIRON": 7,
    "COMET_67P": 7,
    "COMET_HALLEY": 7,
    "HARTLEY2": 7,
    "OUMUAMUA": 7,
    "SWIFTTUTTLE": 7,
    "TEMPEL1": 7,
    "WILD2": 7
  },
  "notes": "Earth is not a member of the model catalog. Inner planets are grouped with near-Earth; Jupiter Trojans with Jupiter; centaur Chiron with visitors. Illustrative ladder, not physical travel geometry."
}

The Jupiter rung includes Donaldjohanson as a mission-itinerary placeholder, although it is a main-belt asteroid. This is not a physical orbital classification. Earth is not in the 90 catalog IDs.

## Results

| Run | 2050 | 2100 | 2150 | 2200 | 2226 | 2226 residents | peak price/reference | blocked site-years |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F0 | 45 | 55 | 56 | 56 | 56 | 3504.594325673666108945 | 10.205564886940201056 | 4286 |
| F1 | 48 | 55 | 56 | 57 | 58 | 3839.20168919423785589 | 10.943379741864887344 | 5075 |
| F2 | 45 | 55 | 56 | 56 | 56 | 2988.123639174343837231 | 12.109699990710936616 | 4030 |
| F3 | 48 | 55 | 56 | 57 | 58 | 3606.111307585135642608 | 11.835281745846921616 | 7224 |

F1 and F3 open Miranda and Titania; F2 opens no additional body. F1 has the most residents. F3 has more starts but more cash-blocked site-years. Saving keeps the original target until expiry and suppresses all competing capital choices of that sponsor, including capacity additions, during the hold. Study costs and local activity continue. A released unchanged target is not held again. The entire 30% discount applies only to the mission quote; it is recalculated from the original each year and never stacks.

## Empty bodies

F0: 34 empty. {"TARGET_OBSERVED_UNAFFORDABLE": 18, "POSITIVE_NEVER_CHEAPEST_EMPTY_TARGET": 12, "NO_SUPPORTED_MISSION_QUOTE": 3, "NO_FAMILY_FOUND": 1}
ARROKOTH, ATLAS3I, BORISOV, CHARON, CHIRON, COMET_HALLEY, DACTYL, ERIS, GONGGONG, HAUMEA, HYDRA, HYPERION, IXION, KERBEROS, MAKEMAKE, MIRANDA, MS4, NEREID, NIX, ORCUS, OUMUAMUA, PLUTO, PROTEUS, QUAOAR, SALACIA, SEDNA, SELAM, STYX, SWIFTTUTTLE, TITANIA, TRITON, UMBRIEL, VARUNA, VENUS

F1: 32 empty. {"TARGET_OBSERVED_UNAFFORDABLE": 19, "POSITIVE_NEVER_CHEAPEST_EMPTY_TARGET": 9, "NO_SUPPORTED_MISSION_QUOTE": 3, "NO_FAMILY_FOUND": 1}
ARROKOTH, ATLAS3I, BORISOV, CHARON, CHIRON, COMET_HALLEY, DACTYL, ERIS, GONGGONG, HAUMEA, HYDRA, HYPERION, IXION, KERBEROS, MAKEMAKE, MS4, NEREID, NIX, ORCUS, OUMUAMUA, PLUTO, PROTEUS, QUAOAR, SALACIA, SEDNA, SELAM, STYX, SWIFTTUTTLE, TRITON, UMBRIEL, VARUNA, VENUS

F2: 34 empty. {"TARGET_OBSERVED_UNAFFORDABLE": 18, "POSITIVE_NEVER_CHEAPEST_EMPTY_TARGET": 12, "NO_SUPPORTED_MISSION_QUOTE": 3, "NO_FAMILY_FOUND": 1}
ARROKOTH, ATLAS3I, BORISOV, CHARON, CHIRON, COMET_HALLEY, DACTYL, ERIS, GONGGONG, HAUMEA, HYDRA, HYPERION, IXION, KERBEROS, MAKEMAKE, MIRANDA, MS4, NEREID, NIX, ORCUS, OUMUAMUA, PLUTO, PROTEUS, QUAOAR, SALACIA, SEDNA, SELAM, STYX, SWIFTTUTTLE, TITANIA, TRITON, UMBRIEL, VARUNA, VENUS

F3: 32 empty. {"TARGET_OBSERVED_UNAFFORDABLE": 19, "POSITIVE_NEVER_CHEAPEST_EMPTY_TARGET": 9, "NO_SUPPORTED_MISSION_QUOTE": 3, "NO_FAMILY_FOUND": 1}
ARROKOTH, ATLAS3I, BORISOV, CHARON, CHIRON, COMET_HALLEY, DACTYL, ERIS, GONGGONG, HAUMEA, HYDRA, HYPERION, IXION, KERBEROS, MAKEMAKE, MS4, NEREID, NIX, ORCUS, OUMUAMUA, PLUTO, PROTEUS, QUAOAR, SALACIA, SEDNA, SELAM, STYX, SWIFTTUTTLE, TRITON, UMBRIEL, VARUNA, VENUS

Quote unavailable: Dactyl, Hyperion, Selam. No family found: Venus. The other empty bodies have positive priced candidates; target observation is not proof of affordability in every non-target year. See empty_bodies.csv for each observed reason.

## Depot ladder
F0: Earth and Moon 2039, Near-Earth and Mars 2039, Main belt 2039, Jupiter system 2040, Saturn system 2039, Uranus and Neptune 2154, Comets and visitors 2041; 1031 depot rung-years, 44 qualifying export nodes, 0 discounted quotes, 0 discounted starts.
F1: Earth and Moon 2039, Near-Earth and Mars 2039, Main belt 2039, Jupiter system 2040, Saturn system 2039, Uranus and Neptune 2147, Comets and visitors 2041; 972 depot rung-years, 44 qualifying export nodes, 9077 discounted quotes, 236 discounted starts.
F2: Earth and Moon 2039, Near-Earth and Mars 2039, Main belt 2039, Jupiter system 2040, Saturn system 2039, Uranus and Neptune 2190, Comets and visitors 2041; 1053 depot rung-years, 44 qualifying export nodes, 0 discounted quotes, 0 discounted starts.
F3: Earth and Moon 2039, Near-Earth and Mars 2039, Main belt 2039, Jupiter system 2040, Saturn system 2039, Uranus and Neptune 2162, Comets and visitors 2041; 1031 depot rung-years, 45 qualifying export nodes, 9529 discounted quotes, 316 discounted starts.

The Pluto/Kuiper rung never formed a depot. The comet/visitor rung had early sites from the pre-existing campaign, independently of the ladder. There is no requirement to climb each rung before any initial mission. All eligible depot years and node first-crossing records are in depot_years.csv and depot_nodes.csv; every discounted candidate quote is listed in discounts.csv.

## Holds
F0: 0 sponsor-year holds; 0 released-target sponsor-years. Aggregate shortfall across hold years exactly 0; maximum annual sum 0.
F1: 0 sponsor-year holds; 0 released-target sponsor-years. Aggregate shortfall across hold years exactly 0; maximum annual sum 0.
F2: 334 sponsor-year holds; 3066 released-target sponsor-years. Aggregate shortfall across hold years exactly 1036129994169438646334439596052337069687793422955508466015624969/1562500000000000000000000000; maximum annual sum 602839269334947643653968223261967788734182187430252028412698429/10000000000000000000000000000.
F3: 340 sponsor-year holds; 3050 released-target sponsor-years. Aggregate shortfall across hold years exactly 1326246392536881467308082685473768337621011249443490940952378647/2000000000000000000000000000; maximum annual sum 602839269334947643654035841985520233673287705984506196666666659/10000000000000000000000000000.

Eris inherited commitment 60283926933493090000000000000000000.080 currency units; it dominates aggregate hold shortfalls (~6.63e35). Oumuamua is the next-largest (~1.67e22 cumulatively). This is an input scale problem; prices/quotes were not clamped or repaired. See hold_targets.csv for every target and exact shortfall.

## Controls
F0: all 33 economic/ordered comparisons byte-identical or exact after removing wall-time/run label; ordered transaction digest 9dc9cd4d5f8202001e1cba3f76f9780effbfd4cfaf2843c96d33883fa81bc9d8 (145277 transactions). Both S0 runs match Step 4 exactly. Ceres ordered equivalence 8798 transactions and 290 events, zero differences. Hidden-field injected input rejected in every run. All 108540 body-year balances exactly conserved; all F0-F3 kernel callbacks exactly zero. S0_A0 inherited 3 nonzero kernel callbacks net -4E-28; S0_C 9 callbacks net +6.2E-27, unchanged. They do not satisfy a literal zero whole-kernel residual. Raw observational S0 shortfall differences 2589 and 2458 respectively from inherited Decimal context; F0-F3 have zero shortfall discrepancies. Exact residuals are in control_logging_residuals.csv; no tolerance or ledger adjustment. Deposits, demand, price, stock, shared account and provenance checked independently; zero differences on applicable frontier runs. All six cases reached last year without memory kill. Peak memory F3 817108 KiB.

DB before/after e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde. Recorded original control (not recomputed) 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430.

## Chart files
frontier_yearly.csv (804 F0–F3 rows), frontier_summary.csv, empty_bodies.csv, depot_years.csv, depot_nodes.csv, discounts.csv, hold_yearly.csv, hold_targets.csv. Raw per-run figures, full settings, controls and logs under runs/. Exact fractions and display decimals both retained where relevant. See REPRODUCE.md.
