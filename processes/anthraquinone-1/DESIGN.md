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
| SRC-6 | NIST Chemistry WebBook, SRD 69 | pages of anthraquinone, phthalic anhydride, benzene, aluminium chloride, o-benzoylbenzoic acid | formation enthalpies, benzene vapour pressure (D-007, D-008); it has no enthalpy of o-benzoylbenzoic acid |
| SRC-7 | Python packages chemicals 1.5.2 and thermo 0.6.1 | queried, single values | heat capacities, heats of vaporization, formation enthalpy of phthalic acid, Joback estimate for o-benzoylbenzoic acid gas (D-008) |
| SRC-8 | PubChem CID 6780 and 6813 | PUG REST | identity of anthraquinone and o-benzoylbenzoic acid |
| SRC-9 | CN 101125808 A | background only | overview of the routes (D-001) |
| SRC-10 | CODATA key values for thermodynamics (Cox, Wagman, Medvedev 1989), https://www.codata.info/resources/databases/key1.html | the web table | formation enthalpies of water, HCl gas, aqueous Al3+ and Cl-; bisulfate and sulfate as limits of the acid's dilution (D-008) |
| SRC-12 | NIST-JANAF Thermochemical Tables, tables H-075, H-092 and H-094 to H-097, https://janaf.nist.gov/ | the values at 298.15 K | formation enthalpies and heat capacities of liquid sulfuric acid and its hydrates (D-008) |

- SRC-11 is withdrawn: its table of heat contents is no longer used (D-008).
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
2600 kg per batch on an 8.24 h cycle, set by R-101 (`process/recipe.yaml`). The dosing and post-reaction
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
- Of the benzene that reaches H-101, 1 % stays in the liquor (ASSUMED), 1.05 % leaves with H-101's
  nitrogen (calculated, D-007) and the rest, 97.9 %, is recycled.
- The water that distils with the benzene returns to H-101 and is internal. Drying the recycled
  benzene is needed and not modelled.

**Benzene is optimistic against the source.** The balance uses 0.445 kg/kg. SRC-1's industrial
consumption, 1.54 mol per 0.93 mol of product, is 0.62 kg/kg. The difference is the ASSUMED recovery.

## D-007 Off-gas, nitrogen, benzene vents and acidic liquors (2026-12-24, vents revised 2026-12-25)
- One mol of HCl per mol acylated leaves dry, passes the vent condenser at 288 K and is absorbed to
  30 wt% acid: 0.604 kg of acid per kg. The other chloride stays in solution as aluminium chloride.
- The condenser runs on 280 K water, because benzene freezes at 278.65 K.
- **Nitrogen** is in the balance: 100 kg per batch, ASSUMED (80 Nm3, three volume changes of about
  25 m3 of vapour space), split 40 kg to R-101, 40 kg to H-101 and 20 kg to R-201 and the
  filter-dryers, ASSUMED. All of it leaves through the vent header. R-101's share is taken as a
  sweep during the dosing, so all of it carries benzene.
- **Benzene leaves only with a gas that can carry it** (Raoult's law, SRC-6). Behind E-101 the HCl and
  the nitrogen are saturated at 288 K: 0.036 kg/kg. In A-101 the HCl dissolves and only the nitrogen is
  left. Saturated at 303 K (ASSUMED, 5 K above the cooling water) it keeps 22 % of that benzene. The
  other 78 %, 0.028 kg/kg, condenses, is decanted off the acid and incinerated. Before
  2026-12-25 all of it was written as a pure benzene vapour at 298 K, which cannot exist at
  atmospheric pressure.
- H-101's nitrogen leaves V-101 saturated at 308 K, with 0.010 kg/kg. This replaces an ASSUMED 0.5 %
  vent. The water vapour in the vents is left out.
- To thermal oxidation: 0.057 kg/kg, of it 0.038 nitrogen and 0.018 benzene. The two benzene losses
  together are 0.047 kg/kg. Recycling the condensed benzene would save up to 0.028 kg/kg; it is wet with
  hydrochloric acid and would need washing and drying, not designed.
- ASSUMED: the acid dissolves no benzene and the tail gas holds no HCl. Real by-product acid would hold
  some benzene and need stripping before sale.
- Aluminium liquor, 9.34 kg/kg: 13.4 wt% AlCl3, 3 wt% aluminium sulfate, 1.2 wt% sulfuric acid, 0.1 wt%
  benzene. Dilute spent sulfuric acid, 5.35 kg/kg at 7.4 wt%. ASSUMED route of both: lime
  neutralisation, with aluminium hydroxide and gypsum sludge to landfill. It is not designed.
- Options not taken: sale of the liquor as a coagulant, and spent acid in the hydrolysis. The spent acid
  carries more sulfuric acid than the hydrolysis takes, so re-use could replace that fresh acid,
  0.365 kg/kg.

## D-008 Heats, duties and power (2026-12-24, ring closure, sources and acid dilution revised 2026-12-25)
`scripts/balance.py` calculates the duties; the acylation and its vent condenser come from core's
semi-batch model.
- Heat of acylation -150 kJ/mol, ASSUMED: no calorimetry was found. The hydrolysis follows by
  difference (Hess), so the sum of the two does not depend on that assumption.
- Formation enthalpies at 298 K, kJ/mol. Solids and liquid benzene from SRC-6: phthalic anhydride
  -460.37, benzene 49.0, anthraquinone -188.5, aluminium chloride -705.63. Phthalic acid -782.1 from
  SRC-7. From SRC-10: water -285.83, HCl gas -92.31, aqueous Al3+ -538.4 and Cl- -167.08.
- Solid o-benzoylbenzoic acid, -464.6 kJ/mol, is an ESTIMATE: Joback's groups for the gas (-333.55, SRC-7)
  less an ASSUMED heat of sublimation of 131. No measured value was found. It moves heat between the
  hydrolysis and the ring closure; an error of 30 kJ/mol is 13 kW in each.
- **Heat of dilution of the acid: our own correlation**, q = 78.41 n/(n + 1.807) kJ per mol of H2SO4 mixed
  with n mol of water at 298 K; a step from n1 to n2 gives q(n2) - q(n1). The script derives it: the
  heats of mixing at n = 1, 2, 3, 4 and 6.5 follow by Hess from the formation enthalpies of the liquid
  acid and hydrates (SRC-12, one table each) and of water (SRC-10), and n/q is fitted as a straight line in n.
  - It meets those five heats within 0.7 %. The ring closure lies among them (n = 0.08 to 1.3); the
    drowned slurry (n = 45) and the hydrolysis (n = 70) are extrapolated, 75.4 and 76.4 kJ/mol.
  - Check on the extrapolation: with SRC-10, complete dilution to bisulfate gives 72.9 kJ/mol and to
    sulfate 95.4. Dilute acid of this strength is mostly bisulfate, so a value slightly above the first
    is expected. An error of 3 kJ/mol would be 1 kW in X-201 or in H-101.
- Heat capacity of the acid, SRC-12 at 298 K: 1.42 kJ/(kg K) for the 98.5 wt% acid, taken as pure, and 1.88
  for the 80 wt% acid of R-201, between the mono- and the dihydrate.
- **Ring closure and drowning are one enthalpy balance**, which the script asserts. Reaction and
  mixing are taken at 298 K, and R-201 heats and X-201 cools the same mass with the same heat
  capacities. In R-201: heating 298 to 405 K takes 21.0 kW, the reaction (-9.8 kJ/mol) gives 4.1 kW and the
  acid, which takes up the water of the reaction, 10.8 kW. Steam covers the remaining 6.1 kW and the
  10 % loss, 6.8 kW. The other 15.2 kW of the dilution heat comes free in X-201.
  - What was wrong before: 40 % of the dilution heat was left out of X-201 but not credited in R-201, so
    it was lost from the balance; and the melting heat of o-benzoylbenzoic acid, an unlabelled Joback
    estimate, was added to a reaction already written between solids and never returned. (For
    anthraquinone Joback gives 17.5 kJ/mol against 32.6 measured, SRC-6.)
  - Limit: the credit assumes that the acid closes while it is heated. If none of that heat were used,
    R-201 would need 23.4 kW, 0.053 kWh/kg more steam. The heats of dissolving both solids in the acid
    are not known and left out.
- ASSUMED: 10 % loss of steam heat, 70 % dryer efficiency, 0.30 kg of water distilled per kg of
  benzene, the heat capacities of the organic solids.
- The hydrolysis gives off more heat than the stripping needs. At the 333 K of
  the quench it is too cold to use, so all of it is cooled away. A hydrolysis at the boil could use
  it, which is not designed; the steam for the stripping is therefore conservative.
- Electricity is 36 kW on average, ASSUMED per section, and the weakest energy number.
- Neutralisation heat of the alkaline wash is not counted.

Per kg: 1.48 kWh of steam heat, 0.114 kWh of electricity, 2.23 kWh to cooling water and 0.033 kWh to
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
- The vent (nitrogen with benzene, 29.8 wt% carbon) links to thermal oxidation at the 30 wt% level, and
  the condensed benzene (92.3 wt% carbon) to incineration at the 90 wt% level. The CO2 of both together
  is within 2 % of their carbon.
- Nitrogen is a feed of the flowsheet (`feed:N2`), no longer a consumable beside it.
- All burdens go to the anthraquinone (shares 1 and 0). The hydrochloric acid carries no burden and
  gives no credit, as in benzoyl-chloride-1. For the LCA practitioner to confirm.
- Not estimated and not claimed zero: fugitive benzene, HCl in the tail gas.

## Limits
- L-1: second-hand industrial consumption figures from one patent; no plant data.
- L-2: the product's 99.9 wt% is what the balance leaves, not a predicted purity.
- L-3: no simulator run. No property package here covers the aluminium chloride complex, strong sulfuric
  acid and the solids. Solubilities are not modelled.
- L-4: the steam, power and water figures rest on ASSUMED values and have no open comparison.
