# Design decisions

9,10-Anthraquinone from phthalic anhydride and benzene, library issue
ChemE-as-Code/process-library#1465. Concept stage. The numbers live in `process/*.yaml`,
`lca/lca.yaml` and `scripts/balance.py`; this file keeps the reasons.

## Source register

| id | source | read | used for |
|---|---|---|---|
| SRC-1 | CN 106008187 B (2018), background, Example 15, claim 1 | machine translation on Google Patents; its tables were not readable | charge ratios, overall yield, temperatures, sequence of steps (D-004 to D-006) |
| SRC-2 | US 1,895,788 A, Example 1 | text | ring closure in 98 to 100 % acid, drowning, 3 % caustic and hot water washes (D-005, D-006) |
| SRC-3 | US 2,842,562 A, Examples II and III | text | ring closure yields of a catalytic-acid variant at 523 to 533 K, for comparison (D-005) |
| SRC-4 | US 1,656,575 A | text | aluminium chloride ratio, dry HCl led off, benzene recovered by steam distillation (D-004, D-006, benchmark) |
| SRC-5 | US 4,379,092 A | text | the HF/BF3 variant: 82 % overall; its statement of 2 mol AlCl3 per mol for the classic route (D-001, D-005, benchmark) |
| SRC-6 | NIST Chemistry WebBook, SRD 69 | pages of anthraquinone, phthalic anhydride, benzene | formation enthalpies, benzene vapour pressure (D-007, D-008) |
| SRC-7 | Python packages chemicals 1.5.2 and thermo 0.6.1 | queried, single values | heat capacities, heats of vaporization, formation enthalpies not in SRC-6 (D-008) |
| SRC-8 | PubChem CID 6780 and 6813 | PUG REST | identity of anthraquinone and o-benzoylbenzoic acid |
| SRC-9 | CN 101125808 A | background only | overview of the routes (D-001) |

- He Yan (2002), Chemical Intermediates no. 23, is where SRC-1 takes the industrial procedure and
  consumption from. It was not read: those figures are second-hand.
- US 2,652,408 A, a lead of the plan, concerns the naphthoquinone route. Only its opening was looked at;
  nothing is taken from it.
- Ullmann's anthraquinone article, named in the issue, was not read or used.
- Searched and not found openly: kinetics or calorimetry of the acylation, a plant's steam or power
  use, the treatment of the acidic aluminium liquor by a named plant, a world production figure.

## D-001 Product, route and boundary (2026-12-24)
Decision: technical anthraquinone by Friedel-Crafts acylation of benzene with phthalic anhydride over
aluminium chloride to o-benzoylbenzoic acid, then ring closure in concentrated sulfuric acid.
Overall: C8H4O3 + C6H6 -> C14H8O2 + H2O. In: the raw materials at the battery limit. Out: dried product
to packing. Neutralising the two acidic liquors is outside, and a gap (D-010).
Reason: the library already makes every feed (phthalic-anhydride-1, btx-1,
aluminium-chloride-anhydrous-1, sulfuric-acid-1, chlor-alkali-1), so the inventory links upstream. The
issue suggests oxidising anthracene; no library process makes anthracene.
Rejected here, kept as uncovered variants in `coverage.yaml`: anthracene oxidation; naphthalene via
naphthoquinone and butadiene. The HF/BF3 variant (SRC-5) is another catalyst system. This choice is
not a claim that the route is the largest or the best: it uses 1.48 kg of aluminium chloride per kg,
all of which ends as waste.

## D-002 Capacity (2026-12-24)
2500 t/a in 7920 h/a, 315.66 kg/h. ASSUMED: one batch train; no open plant size was read.

## D-003 Batch recipe (2026-12-24)
2601 kg per batch on an 8.24 h cycle, set by R-101 (`process/recipe.yaml`). The dosing and post-reaction
times come from the reactor model on an ASSUMED rate (D-005), the hold of the ring closure from SRC-1,
all other times are ASSUMED. The hydrolysis vessels and the filter-dryers are doubled so that R-101
stays the bottleneck. R-101 holds 7.4 m3 in 10 m3; its jacket, on water at 303 K on average, removes 131 kW against
a peak of 125 kW, a thin margin. The flowsheet's flows and duties are year averages.

## D-004 Charge ratios and feeds (2026-12-24)
Per mol of phthalic anhydride:

| | value | basis |
|---|---|---|
| aluminium chloride | 2.15 mol | SRC-1, background and Example 15. SRC-4 gives 2:1 by mass, which is 2.22 mol; SRC-1's own claim is lower, 1.75 to 1.85 |
| benzene charged | 3.5 mol | middle of SRC-1's 3 to 4 |
| sulfuric acid, both uses | 1.51 mol | SRC-1 |
| of it to the ring closure | 0.80 mol | middle of SRC-1's 0.75 to 0.85; the rest to the hydrolysis |

Sulfuric acid is 98.5 wt% as sulfuric-acid-1 makes it, and counted per kg of that solution. Benzene,
phthalic anhydride and aluminium chloride are taken as pure; their impurities and the by-products
they cause (from thiophene or toluene in benzene, for instance) are not modelled.

## D-005 Conversions (2026-12-24)
SRC-1 gives 0.93 mol of anthraquinone per mol of phthalic anhydride for the industrial route. It does not
split the loss over the steps. Decision: ring closure 97.5 %, ASSUMED; acylation 96.35 %, set so that
the overall yield with all losses is 0.93.
- Comparison: SRC-3 reports 95.5 and 96.9 % for the ring closure with catalytic acid at 523 to 533 K,
  another variant. SRC-5's 82 % overall is for HF/BF3. Neither is mixed into the model.
- The acylation takes two AlCl3 per anhydride, one on the acid group (which loses one HCl) and one on
  the carbonyl group. The complex is one formal species, C14H9Al2Cl5O3.
- Unreacted phthalic anhydride becomes phthalic acid in the hydrolysis and leaves with the liquor.
  Unconverted o-benzoylbenzoic acid leaves as its sodium salt with the alkaline filtrate.
- The rate of the acylation is ASSUMED, sized to about two hours of post-reaction. It sets the cycle
  time and the hazard screening, not the stream table.
- 333 K for the acylation and 405 K for the ring closure lie in SRC-1's ranges.

## D-006 Separations, water and washes (2026-12-24)
SRC-1 gives the sequence: hydrolysis with sulfuric acid and water, benzene distilled off, cooling to
293 to 303 K, filtration, washing, drying before the ring closure. SRC-2 gives the finishing:
drowning, filtration, water, 3 % caustic, hot water. All recoveries, cake moistures and water
amounts are ASSUMED and written next to each step in `process/flowsheet.yaml`.
- Drowning water is 8 kg per kg of acid. SRC-2 used about 30 parts of water in its laboratory
  example; that would make the spent acid too thin to use again.
- 98.5 % of the unreacted benzene is recycled, 0.5 % vented, 1 % left in the liquor (ASSUMED).
- The water that distils with the benzene returns to H-101 and is internal. Drying the recycled
  benzene is needed and not modelled.

**Benzene is optimistic against the source.** The balance uses 0.436 kg/kg. SRC-1's industrial
consumption, 1.54 mol per 0.93 mol of product, is 0.62 kg/kg. The difference is the ASSUMED recovery.

## D-007 Off-gas, benzene vents and acidic liquors (2026-12-24)
- One mol of HCl per mol acylated leaves dry, passes the vent condenser at 288 K and is absorbed to
  30 wt% acid: 0.604 kg of acid per kg. The other chloride stays in solution as aluminium chloride.
- The condenser runs on 280 K water, because benzene freezes at 278.65 K.
- The off-gas is saturated with benzene (Raoult's law, SRC-6), so 0.033 kg/kg goes to the tail gas;
  with the stripper vent 0.037 kg/kg goes to thermal oxidation. ASSUMED: the acid takes no benzene and
  the tail gas no HCl. Real by-product acid would hold benzene and need stripping before sale.
- Aluminium liquor, 9.34 kg/kg: 13.4 wt% AlCl3, 3 wt% aluminium sulfate, 1.2 wt% sulfuric acid, 0.1 wt%
  benzene. Dilute spent sulfuric acid, 5.35 kg/kg at 7.4 wt%. ASSUMED route of both: lime
  neutralisation, with aluminium hydroxide and gypsum sludge to landfill. It is not designed.
- Options not taken: sale of the liquor as a coagulant, and spent acid in the hydrolysis. The spent acid
  carries more sulfuric acid than the hydrolysis takes, so re-use could replace that fresh acid,
  0.365 kg/kg.

## D-008 Heats, duties and power (2026-12-24)
`scripts/balance.py` calculates the duties; the acylation and its vent condenser come from core's
semi-batch model.
- Heat of acylation -150 kJ/mol, ASSUMED: no calorimetry was found. The hydrolysis follows by
  difference (Hess), so the sum of the two does not depend on that assumption.
- Formation enthalpies: SRC-6 and SRC-7. That of solid o-benzoylbenzoic acid is an ESTIMATE from a
  group contribution and an ASSUMED heat of sublimation. The values of aqueous Al3+ and Cl-, of water
  and HCl, and of acid dilution are the usual NBS-type standard values; the table itself was not opened.
- ASSUMED: 10 % loss of steam heat, 70 % dryer efficiency, 0.30 kg of water distilled per kg of
  benzene, 60 % of the acid's heat of dilution left after the ring closure.
- The hydrolysis gives off more heat than the stripping needs. At the 333 K of
  the quench it is too cold to use, so all of it is cooled away. A hydrolysis at the boil could use
  it, which is not designed; the steam figure is therefore conservative.
- Electricity is 36 kW on average, ASSUMED per section, and the weakest energy number.
- Nitrogen, 100 kg per batch, is ASSUMED. Neutralisation heat of the alkaline wash is not counted.

Per kg: 1.56 kWh of steam heat, 0.114 kWh of electricity, 2.21 kWh to cooling water and 0.029 kWh to
chilled water. No open figure was found to compare them with.

## D-009 Thermal hazard of the acylation (2026-12-24)
`cheme process reactor-hazards` with the ASSUMED rate and heat: accumulation 0.20, adiabatic
temperature rise 174 K, MTSR 366 K. That is above the MTT, 353 K, the boiling point of benzene: a
cooling failure during the dosing would boil benzene and release HCl. The warning is kept, not
tuned away. Before any later stage: reaction calorimetry, TD24, slower dosing or an interlock that
stops it, and a vent sized for the case. Water in the feeds or the vessel would react with aluminium
chloride and release HCl. The ring closure mass always goes into water, never the reverse.

## D-010 LCI links, allocation and gaps (2026-12-24)
- Feeds link to the library processes named in D-001, nitrogen to asu-1, wastewater, water, steam and
  power to the shared entries.
- **Gaps:** neutralisation of the aluminium liquor (9.34 kg/kg) and of the spent acid (5.35 kg/kg),
  with their lime and sludge. These are the main wastes of the route, so the footprint is
  understated. They are not linked to ordinary wastewater treatment, which would hide them.
- The benzene vent links to the highest carbon level of the thermal oxidation service, 75 wt%. Benzene
  holds 92 wt%, so the CO2 of this small stream is understated by about a fifth.
- All burdens go to the anthraquinone (shares 1 and 0). The hydrochloric acid carries no burden and
  gives no credit, as in benzoyl-chloride-1. For the LCA practitioner to confirm.
- Not estimated and not claimed zero: fugitive benzene, HCl in the tail gas.

## Limits
- L-1: second-hand industrial consumption figures from one patent; no plant data.
- L-2: the product's 99.9 wt% is what the balance leaves, not a predicted purity.
- L-3: no simulator run. No property package here covers the aluminium chloride complex, strong sulfuric
  acid and the solids. Solubilities are not modelled.
- L-4: the steam, power and water figures rest on ASSUMED values and have no open comparison.
