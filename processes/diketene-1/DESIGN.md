# Methyl acetoacetate via captive diketene

[Issue #1489](https://github.com/ChemE-as-Code/process-library/issues/1489) ·
Unreviewed discovery brief. Calculation maturity unassessed. No operating recipe,
plant design, inventory or engineering sign-off.

## Product and overlap decision

Select liquid methyl acetoacetate. The methyl route has an isolated-yield
benchmark (E below) and an existing methanol supply candidate. Keeping both
reactive intermediates on site avoids shipping diketene and gives one product
against which to count cracking, purification and waste treatment.

Checked [coverage](../../coverage.yaml) and process folders against the issue
descriptions supplied for #1489. No existing entry delivers this ester.

- [Acetic anhydride](../acetic-anhydride-1/DESIGN.md) (#131) cracks acid,
  removes condensate and recovers acid. Its coil heat input Q2 is 4543.8 kW
  on that design's basis (search Q2 in its duty discussion). Reuse the unit
  sequence through the crude ketene gas outlet. Include a dedicated generator
  and acid recovery once here, sized independently. No anhydride absorber,
  imported ketene, inherited duty or assumed spare plant capacity.
- [Acetic acid](../acetic-acid-1/) and [methanol](../methanol-1/) are potential
  upstream suppliers. Carbonylation and syngas processing are outside the gate.
  [Ethanol](../ethanol-1/) serves only the ethyl variant.
  [Chloroacetic acid](../chloroacetic-acid-1/) (#911) chlorinates acid and
  does not supply a chlorinated ester.
- [Acetylacetone](../acetylacetone-1/) (#1492) takes ketene into a different
  acetone route. Its alternative acetoacetate feed would be downstream here.
  Sorbic acid (#813) competes for ketene. Acesulfame K would consume diketene.
  Neither gets a share of this generator. #836 indexes literature and #306
  and #174 track discovery. No separate sweetener issue number verified.

## Evidence register

Open documents read in part at the locators below. Use individual facts and
independent calculations only. Patent examples are comparisons, with no claim
of design validation or freedom to operate.

- K — [US4455439A](https://patents.google.com/patent/US4455439A/en),
  description and Example before the comparison run. Fired vapour cracking,
  catalyst and quench train. The example converts 84% of fed acid with 92%
  ketene yield on converted acid, about 77% on feed. This is a single pass.
- D — [US3865846A](https://patents.google.com/patent/US3865846A/en),
  description of withdrawal and finishing, first absorption example.
  Supports a circulating diketene medium, cooling and the choice between
  direct ester manufacture and distillation. Its off-gas integration with
  anhydride manufacture is outside this case.
- E — [US3441597A](https://patents.google.com/patent/US3441597A/en),
  description of pumped circulation and Examples 1–2. Example 1 reports
  95.2% of theoretical methyl ester from technical feed assaying 75% diketene.
  This is a recovery benchmark across reaction and workup. It cannot supply
  a conversion or a column split for the proposed distilled feed.
- H — [ILO/WHO ICSC 1280](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=1280),
  November 2019, chemical dangers and transportation. Basis for the captive
  boundary and the need for a separate process safety review.

Bibliographic pointers only, original Ullmann editions, section locators
from #1489, not independently read here. [Ketenes](https://doi.org/10.1002/14356007.a15_063)
§2.3 pp. 173–174, §§3.3–3.5 pp. 178–181, §5 pp. 182–183 and
[Oxocarboxylic Acids](https://doi.org/10.1002/14356007.a18_313) §3 pp. 603–605.
No chapter content or numerical inputs used.

## Battery limits and route

**ASSUMED** generic integrated site, 10,000 t/year of dispatched grade over
8,000 operating hours/year (1.25 t/h). **ASSUMED** liquid glacial acetic acid
and liquid methanol each at least 99.8 wt%, balance provisionally water.
**ASSUMED** liquid technical methyl acetoacetate at least 99 wt% at the
product tank. Trace specifications, delivery temperatures and pressures open.
These are screening targets, independent of supplier guarantees.

1. Vaporise fresh and recovered acid. Crack in a heated coil (K).
   Triethyl phosphate catalyses cracking. Ammonia downstream inhibits
   further catalyst action during cooling. No evidence here supports
   treating triethyl phosphate as a diketene stabiliser. Condense acid
   and water in stages, reconcentrate acid for return and purge aqueous
   residue to treatment.
2. Absorb crude ketene gas in cooled circulating liquid diketene (D).
   Allow residual dissolved ketene to react in the withdrawn stream.
   Distil diketene before alcohol addition to separate oligomers upstream.
   Direct technical feed (E) saves that duty but shifts impurity removal
   to ester workup. Compare both before retaining the extra hot inventory.
   Ultrapure-grade crystallisation is an unverified variant outside scope.
3. **ASSUMED** cooled continuous loop with methanol, a tertiary amine
   catalyst (E) and limited diketene feed. Strip lights before ester
   fractionation. **ASSUMED** recover methanol where assay permits.
   Route mixed lights including possible acetone, acetic acid and methyl
   acetate to solvent waste treatment, with no sale or fuel credit.
   Send oligomer and catalyst-bearing bottoms to controlled incineration
   and residual gases to abatement. External disposal, utility production,
   packaging and distribution are excluded. Record wastes at handoff.

Heat or acid/base contamination can trigger violent diketene polymerisation.
H limits transport to stabilised material. Minimise holdup and segregate
acid recovery and amine handling from the diketene circuit. Loss of amine
activity can leave a growing reactive inventory even as heat release falls.
Independent feed isolation, cooling failure, relief and safe disposal need
review before any operating conditions are selected.

The ethyl variant substitutes ethanol. Ammonia or amines instead give amides,
including arylamides. Chlorinated derivatives, dehydroacetic acid and the
acetone adduct require separate boundaries. No derivative credit is taken.

## Independent stoichiometric check

Ideal reactions inferred from K, D and E, with the amide variant shown
for scope only (R is H, alkyl or aryl).

- CH3COOH → CH2CO + H2O
- 2 CH2CO → C4H4O2
- C4H4O2 + CH3OH → C5H8O3
- Ethyl variant, C4H4O2 + C2H5OH → C6H10O3
- Amide variant, C4H4O2 + RNH2 → CH3COCH2CONHR

Use IUPAC 2021 abridged atomic weights as in the
[registry](../../chemicals/chemicals.yaml), C 12.011, H 1.008, O 15.999.
Formula sums in kg/kmol give acid 60.052, ketene 42.037, diketene 84.074,
methanol 32.042, ester 116.116 and water 18.015.

Per tonne of **contained methyl acetoacetate**, at complete conversion,
selectivity and recovery, the ester amount is 1000 / 116.116 kmol.

| Component | Calculation | kg/t contained ester |
|---|---|---:|
| Acetic acid in | 1000 × 2 × 60.052 / 116.116 | 1034.345 |
| Methanol in | 1000 × 32.042 / 116.116 | 275.948 |
| Diketene internal | 1000 × 84.074 / 116.116 | 724.052 |
| Water formed | 1000 × 2 × 18.015 / 116.116 | 310.293 |

Mass closure is 1310.293 kg in and 1000 + 310.293 kg out. At the minimum
grade multiply by 0.99 per tonne shipped for the contained ester contribution.
Methane is zero on this path. The competing acid decomposition in
[#131](../acetic-anhydride-1/DESIGN.md), CH3COOH → CH4 + CO2,
would give one mole of methane per mole diverted. Its extent is unknown.

## Open points and next decision

1. Confirm scale, site, feed water and trace limits, ester assay and
   acceptable residual alcohol with a supplier and customer.
2. Obtain stage conversions, side-product assays, recycle purges, catalyst
   consumption and life, kinetics, phase-specific temperature and pressure
   ranges and residence times. Do not multiply unrelated patent yields.
3. Compare crude and distilled feeds using measured splits. Screen NRTL
   with vapour association for acid service (**ASSUMED**). Validate against
   acid/water and alcohol/ester VLE, check condensate LLE and obtain
   reactive-intermediate property and calorimetry data.
4. Quantify fuel for cracking, steam for recovery, electricity for circulation
   and vacuum, cooling water and refrigerated brine per tonne. Close vent,
   wastewater and heavy-organic loads before assigning any recovery credit.
5. Establish compatible materials, contamination limits, stability and
   runaway safeguards with specialist review. Verify local transport rules.
6. Seek human acceptance of this brief and update project fields after
   review. Next bounded deliverable would be a block flow diagram comparing
   purification options with explicit recycle and waste outlets. No automatic
   advance to simulation, inventory or 3D.
