# Sebacic acid | proposed design basis

## Decision and overlap

For [#1572](https://github.com/ChemE-as-Code/process-library/issues/1572)
(trackers #306 and #174, family #950), propose castor oil pressure cleavage.
The open example follows actual oil through acid isolation and identifies
impurities in the alcohol. The Kolbe example stops at ester analysis and
leaves both recycle performance and electrical scale-up unresolved.
Keep it as a separate future process under the same coverage product.

No prior sebacic acid row, producer or castor oil producer was found in the
local catalog. The issue descriptions supplied for #1510 (11-aminoundecanoic
acid) and #1508 (PA11 chain) imply shared castor supply, distinct products.
Check #1210 and live duplicates before opening children. No children proposed.
Use chlor-alkali-1 and sulfuric-acid-1 as potential suppliers. Their process.yaml
output notes specify liquid caustic at 50 wt% and acid at 98.5 wt% respectively.
Convert solution deliveries to active mass. glycerol-1 produces refined material,
so it cannot stand in for recovery from brine. adipic-acid-1 (#600) and
methanol-1 supply only the alternative.

## Evidence and limits

- A. [US2182056A](https://patents.google.com/patent/US2182056A/en),
  description of pressure and workup, Example 1 including variation (a)
  and Example 2, read in part. Historical batch evidence only.
- B. [US3511765A](https://patents.google.com/patent/US3511765A/en),
  Example 2, partial read via indexed excerpts. Laboratory electrolysis only.
- [Ullmann, Dicarboxylic Acids, Aliphatic, pub3](https://doi.org/10.1002/14356007.a08_523.pub3),
  Table 1 p. 3, §§2.3.1 p. 4, 2.3.3 pp. 7–8 (Fig. 3), 2.4.8 pp. 10–11.
  Discovery read reported in #1572, not independently read here. Pointer only.
- [Issue scope](https://github.com/ChemE-as-Code/process-library/issues/1572)
  read as supplied for industrial route history, minor alternatives and proposed
  finishing. Neither route has verified current site capacity or market share.

Use only independently expressed facts from A and B. No licensed values,
copied illustrations or patent text. Patent examples give no operating guarantee
or conclusion on freedom to operate.

## Reference boundary and benchmark

ASSUMED India, stand-alone gate to gate, 10,000 t/y acid equivalent over
8,000 h/y (average 1.25 t/h). Normalize to 1 t contained acid in dry solid
prills targeting ≥99 wt% as shipped (ASSUMED technical grade). Confirm water,
ash, color, residual oil and particle size before specifying polymer service.
Include receipt of liquid castor oil, aqueous reagents as above and process
water through bulk storage of prills, crude 2-octanol and fatty acid residue,
offgas handling and segregated waste handoff. Exclude cultivation, extraction, reagent manufacture,
external treatment, freight and use. Obtain oil water, free acidity and acyl
profile. Pure triricinolein is an ASSUMED limiting surrogate only.

A, Example 1 charges oil, NaOH and water in mass ratio 156/79/100
to a stirred autoclave at 275 °C for 10 h at a reported 1,200 psi.
A describes usual pressures as gauge but does not repeat the qualifier
in Example 1. No added catalyst or phenolic diluent proposed. Budget high-temperature
heat, agitation, dilution and cooling. Following A, dilute hot discharge,
use sulfuric acid near pH 6 to split fatty acids and alcohol from aqueous
sebacate, steam-strip the oil cut and collect crude alcohol. A reports
72% octanol and 28% ketone in the longer run's technical cut. Acidify the
aqueous phase further to about pH 4, heat and cool to crystallize, filter,
wash and dry. ASSUMED melt and air prill after drying, subject to stability
and dust checks. Determine washing losses and need for recrystallization.
Send sulfate liquor with organics to treatment assessment.

## Derived material screens

All masses below use ASSUMED rounded atomic weights C 12, H 1, O 16,
Na 23 and S 32. Equations give kg per kmol reaction extent.
Ideal free acid cleavage after cancelling the base and acid cycle:

    C18H34O3 + 2 H2O → C10H18O4 + C8H18O + H2
    298 + 36 = 202 + 130 + 2 = 334

Divide by 202 for t/t acid, giving 1.475 ricinoleic acid and 0.178 water
to 1 acid, 0.644 octanol and 0.00990 hydrogen. Restore the actual salts:

    C57H104O9 + 3 H2O → 3 C18H34O3 + C3H8O3
    C18H34O3 + 2 NaOH → Na2C10H16O4 + C8H18O + H2
    Na2C10H16O4 + H2SO4 → C10H18O4 + Na2SO4
    932 + 54 + 240 + 294 = 606 + 390 + 6 + 92 + 426 = 1520

Thus per 606 kg acid, divide through by 606 for t/t. Oil 1.538,
water 0.089, NaOH 0.396 and H2SO4 0.485 give the same acid and
cleavage products plus glycerol 0.152 and sodium sulfate 0.703.

**Reference balance (10 h).** A, Example 1 reports 47.9 wt% sebacic acid
and 20.5 wt% fatty acid residue, both on oil. A's description puts
non-ricinoleic acids at about 15% of castor oil and identifies the fatty
acid stream as a valuable by-product. Use the measured residue yield
for the stripped oil cut. The feed composition estimate is not a second output.

ASSUMED dry pure acid recovery, ideal reaction for the productive fraction
and complete neutralization of excess NaOH to sulfate. Deduct the fatty
acid cut from the oil left after ideal conversion. The remainder is
unresolved. This accounting does not predict ketone formation or glycerol
recovery. Masses in tonnes per tonne of sebacic acid, rounded after calculation.

    Oil o = 1/0.479 = 2.0877
    NaOH b = o × 79/156 = 1.0572, charge water w = o × 100/156 = 1.3383
    H2SO4 = b × 98/80 = 1.2951, Na2SO4 = b × 142/80 = 1.8766
    Fatty acid residue f = o × 0.205 = 0.4280
    Unresolved remainder = o − 932/606 − f = 0.1218
    Net water out = w − 54/606 + (b − 80/202) × 36/80 = 1.5467
    In ≈ 2.0877 + 1.0572 + 1.3383 + 1.2951 = 5.7783
    Out ≈ 1 + 390/606 + 6/606 + 92/606 + 0.4280 + 0.1218 + 1.8766 + 1.5467
        ≈ 5.7783 (before rounding individual streams)

Supplier demand is b/0.50 ≈ 2.1144 t of 50 wt% caustic and
1.2951/0.985 ≈ 1.3148 t of 98.5 wt% sulfuric acid. Caustic carrier
water counts toward the charge, leaving w − b ≈ 0.2810 t of separate
reactor water. Acid carrier, dilution and wash water pass through on
both sides pending measured splits.

**Short residence time sensitivity (1 h).** A, Example 1(a) reports
35.8 wt% sebacic acid on oil. At unchanged charge ratios, oil demand
rises to 1/0.358 ≈ 2.7933 t/t and reagent demands scale by
0.479/0.358 ≈ 1.34 relative to the 10 h reference.

## Electrochemical comparison

Proposed sequence from #1572, with conditions only from B. Half-esterify
adipic acid with methanol over ion exchanger, partially neutralize and couple
in methanol. B used sodium methoxide, 35 °C, 20 A/dm² and 11 V, reporting
74.6% dimethyl sebacate yield on reacted monoester. This does not establish
overall acid yield. Replace analytical extraction in the comparison concept
with ester distillation, returning dimethyl adipate to ester equilibration.
Hydrolyze dimethyl sebacate under pressure, recover methanol, purify and
finish to the same assumed grade. Quantify electrolyte and organic purge,
steam for distillation and hydrolysis, and cooling for cells and condensers.

    2 C6H10O4 + 2 CH3OH → 2 C7H12O4 + 2 H2O       292 + 64 = 320 + 36
    2 C7H12O4 → C12H22O4 + 2 CO2 + H2             320 = 230 + 88 + 2
    C12H22O4 + 2 H2O → C10H18O4 + 2 CH3OH         230 + 36 = 202 + 64

Free-acid equivalents cancel electrolyte. Ideal methanol return is 64/202
t/t. Net 292/202 t adipic acid gives 1 t acid plus 88/202 t CO2 and
2/202 t H2. Actual methanol makeup and diester circulation remain unknown.
Two anodic decarboxylations require two electrons per coupling. Use B,
Example 2's 55.3% current efficiency for ester formation. Applying chemical
yield again would count selectivity losses twice. With ASSUMED complete
downstream recovery and rounded Faraday constant 96,485 C/mol, DC demand is
(1,000,000/202) × 2 × 96,485 × 11 / (0.553 × 3,600,000) ≈ 5,278 kWh/t,
or 6.60 MW average at the proposed rate before rectification losses.

Minor options from #1572, all unscreened beyond identification:

- Stearic acid oxidation with dinitrogen tetroxide requires NOx control data.
- Decanediol oxidation needs a credible diol supply basis.
- Fermentation needs an isolation and broth waste benchmark.

## Holds before a Tier 2 inventory

- Keep castor-derived carbon biogenic across sebacic acid, alcohol, fatty acids,
  glycerol and waste.
  ASSUMED fossil adipate puts ten carbons in acid and two in vent CO2 per
  coupling. Track fossil methanol losses and utility emissions separately.
  Establish saleability and compare mass and economic allocation for crude
  2-octanol, fatty acid residue and any recovered glycerol.
  Assume no displacement credit.
- Review hydrogen evolution and relief under hot pressurized caustic,
  ignition control, acid dilution heat, corrosion coupons and metallurgy.
  Phenolic variants would add toxic exposure and wastewater monitoring.
  Review methanol ignition, gas disengagement and CO2 accumulation for Kolbe.
- Next after human acceptance, prepare a castor BFD with measured yields,
  ketone pathway, per-pass conversion, selectivity and recovery splits.
  Test electrolyte NRTL against measured acid solubility, salt precipitation
  and liquid partition data, and validate alcohol steam stripping against VLE.
  Obtain kinetics, cycle times, utility metering per tonne (fuel, steam,
  electricity and cooling), brine flow, COD, disposal and air emissions.
  For Kolbe also obtain resin and electrode life, sustained plant current efficiency and
  recycle assays. No inventory or further engineering sign-off implied.
