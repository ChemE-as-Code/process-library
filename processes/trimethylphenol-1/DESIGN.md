# Purified 2,3,6-trimethylphenol · proposed basis

## 1. Scope and overlap

For [#1503](https://github.com/ChemE-as-Code/process-library/issues/1503)
(trackers #306 and #174), use one product boundary for the three routes below.
The starting coverage list, process manifests and registry had no match for
2,3,6-trimethylphenol or m-cresol. Both substances are added here. Purchase
m-cresol pending #933 (cresols and xylenols). [methanol-1](../methanol-1/)
is a potential supplier subject to a grade check. The ketones in #1058 are
upstream of an alternative. Keep broader alkylphenols (#1276) separate.
These issue comparisons use the descriptions in #1503. No child is proposed.

Stop before oxidation to trimethylhydroquinone for vitamin E and before
copolymerisation to poly(phenylene ether) (#807). Neither 2,3,5- nor
2,4,6-trimethylphenol counts towards product. Exclude isophorone
aromatisation to the 2,3,5-isomer.

## 2. Evidence and choice

Access checked 2026-12-27. Use public records for cited facts and independent
calculations only. No third-party artwork, tables, proprietary data or numerical
inputs from Ullmann's or other licensed works are used.

- [EP 0419045 A1 (1991)](https://patents.google.com/patent/EP0419045A1/en),
  English HTML, Example 8 and its yield results read in part. A nitrogen-diluted
  tube test at 322 °C used modified iron oxide and a 5:1:1 molar charge of
  methanol, m-cresol and water. Reported target molar yield fell from about
  93% at 200 h to 85% at 1,500 h despite near-complete cresol conversion.
  This gives a reactor comparison point only. It establishes neither catalyst
  replacement interval nor isolated yield.
- [US 4128728 A (1978)](https://patents.google.com/patent/US4128728A/en),
  English HTML, description of starting materials and condensation read in
  part for route C. Patent disclosures do not establish commercial performance.
- [Phenol Derivatives](https://doi.org/10.1002/14356007.a19_313), Ullmann's,
  original edition, §1.5.1, pp. 531–533 per #1503. Discovery team reports
  reading production sections. Chapter not accessed here. Route B, the
  recycle option in C and end uses remain issue leads.
- Identity records read in part via PubChem (synonyms and InChIKey for
  [342](https://pubchem.ncbi.nlm.nih.gov/compound/342) and
  [17016](https://pubchem.ncbi.nlm.nih.gov/compound/17016)) and EBI OLS
  (ChEBI name matches 17231 and 169180 respectively).

**A · Select m-cresol ortho-methylation.** Successive substitution via
2,3- and 2,5-xylenol can converge on the same target. This route has a
direct feed and yield reference and uses library methanol. Propose a
steam-diluted vapour feed to a multitubular fixed bed for temperature control.
The main uncertainties are catalyst ageing and the cost of methanol recovery.

**B · Defer 2,6-xylenol methylation over gamma-alumina.** Only one methyl
addition is required, but both ortho positions are occupied. Competing
substitution can produce 2,4,6-trimethylphenol. Require a measured isomer
distribution and separation demonstration before favouring this route.

**C · Defer ketone condensation.** Base-catalysed condensation of diethyl
ketone with methyl vinyl ketone (alternatively crotonaldehyde) gives
trimethylcyclohexenones. Gas-phase aromatisation over supported palladium
would add a second catalyst system and require separation and recycle of
over-hydrogenated ketone. Quantify that loop and base waste before comparison.

## 3. Material basis

ASSUMED continuous, site-neutral screening case. Run one material-balance
basis per hour (1,000 kg/h contained product) over an ASSUMED 8,000 h/y,
using the continuous operating calendar in [PA12](../polyamide-12-1/DESIGN.md#screening-case)
for comparability. This gives 8,000 t/y for scaling recycle flows without
implying demand or a commercial plant size. Normalise to 1,000 kg of contained target in
purified solid flakes (ASSUMED screening target at least 99 wt%, customer
limits pending). Receive separate liquid m-cresol and methanol, heat-traced
as needed, and clean steam. Count each as pure for arithmetic only
(ASSUMED). Water and other cresol limits in purchased feeds remain open.

Balanced steps and one candidate decomposition path:

    C7H8O + CH3OH → C8H10O + H2O
    C8H10O + CH3OH → C9H12O + H2O
    CH3OH → CO + 2 H2

ASSUMED perfect aromatic conversion, selectivity and recovery for a limiting
case. Apply the EP Example 8 charge ratio, excluding inert nitrogen from
reactive totals. Using C 12.011, H 1.008 and O 15.999 (IUPAC 2021 abridged
atomic weights), n = 1000 / 136.194 = 7.342 kmol target, retaining unrounded
n below. All masses are kg per tonne of contained target.

- m-Cresol charge = 108.140 n = 794.01.
- Methanol charge = 5 × 32.042 n = 1,176.34. Methylation consumes
  2 × 32.042 n = 470.53, leaving 705.80 before decomposition.
- Feed steam = 18.015 n = 132.27. Reaction adds 2 × 18.015 n = 264.55,
  giving 396.82 water before any utility condensate.
- Let f be the unknown fraction of excess methanol decomposed by the
  indicated path (0 to 1). Then 3 n f kmol yields 84.030 n f kg CO
  and 12.096 n f kg hydrogen. Their sum equals 705.80 f kg to rounding.
  Recoverable methanol is 705.80 (1 − f) kg. With complete recovery
  (ASSUMED), fresh makeup is 470.53 + 705.80 f kg. Add actual purge and
  recovery losses when known. Gas analysis must test this simplified split.

## 4. Battery limits and next decisions

Include feed conditioning, vaporisation, reaction, heat recovery and
condensation. Separate noncondensables to a closed gas treatment header
without fuel credit. Recover methanol overhead for recycle, test phase
separation of the bottoms and strip phenolics from aqueous discharge.
Fractionate organics under vacuum to return cresol and eligible xylenols,
purge heavies and polish the trimethylphenol cut by trial melt
crystallisation. Check both unwanted isomers in crystals and mother liquor
before recycling any liquor. Include flaking. Export wastewater, organic
purges and spent catalyst for external treatment. Exclude feed production,
utility generation, transport and downstream conversion.

Compare routes B and C with A per tonne of contained product at the same
flake purity, tracking fresh organics, recycle and rejected isomers.

Next deliverable after human review is a block flow diagram with recycle
and purge boundaries. There is no achieved tier, independent benchmark, inventory
or approval for detailed design or 3D modelling.

1. Agree commercial capacity, location, feed assays, product form and individual
   isomer limits with the intended buyer.
2. Obtain pressure, space velocity basis, inert rate, kinetics, gas analysis,
   per-pass and overall selectivities and catalyst life from pilot data.
3. Test NRTL against measured methanol/water/phenolic VLE and LLE.
   Obtain solid-liquid equilibria for the isomer cut and measure recoveries.
4. Screen utility-steam-ng-boiler, utility-cooling-tower and utility-wwtp
   for compatibility. Separate dilution steam from reboiler duty. Steam,
   cooling, fuel and power per tonne need a heat balance and site basis.
5. Review hot phenolic containment, CO exposure, ignition of methanol and
   hydrogen, relief routing and metallurgy. Confirm waste acceptance and
   obtain an independent plant balance before validation.
