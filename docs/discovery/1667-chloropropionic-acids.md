# Chloropropionic acids and acid chlorides

For [#1667](https://github.com/ChemE-as-Code/process-library/issues/1667)
(trackers #306 and #174), take **racemic 2-chloropropionic acid by catalysed
chlorination of propionic acid** through purification and HCl recovery as the
reference case. This isolates the competition between first and second
chlorination and puts the gas treatment load on the same basis as acid output.
Discovery only, pending review. No process ID or plant capacity is proposed.

## Route choices

These are net balances. R denotes CH₃CHCl–, ClCH₂CH₂– or CH₃CCl₂– throughout
each derivative reaction.

| Product | Balanced chemistry | Boundary decision |
| --- | --- | --- |
| Racemic 2-chloro acid | CH₃CH₂COOH + Cl₂ → CH₃CHClCOOH + HCl | Reference. Limit further substitution and recover unreacted propionic acid. |
| 3-chloro acid | CH₂=CHCOOH + HCl → ClCH₂CH₂COOH | Separate HCl consumer using inhibited feed from `acrylic-acid-1`. Check inhibitor compatibility and gas purity before integration. |
| 3-chloro acid by UV initiation | CH₃CH₂COOH + Cl₂ → ClCH₂CH₂COOH + HCl | Alternative requiring light input and evidence for positional selectivity. |
| 2,2-dichloro acid | CH₃CHClCOOH + Cl₂ → CH₃CCl₂COOH + HCl | Impurity in the reference case. Deliberate further chlorination doubles total HCl per mole from propionic acid and needs its own separation study. |
| Acid chlorides | RCOOH + SOCl₂ → RCOCl + SO₂ + HCl or RCOOH + COCl₂ → RCOCl + CO₂ + HCl | Separate dry processing with `thionyl-chloride-1` or captive `phosgene-1`. Different gas cleanup and containment. |
| Direct chloride alternatives | CH₃CH₂COCl + Cl₂ → CH₃CHClCOCl + HCl or CH₂=CHCOOH + COCl₂ → ClCH₂CH₂COCl + CO₂ | Propionyl chloride substitution or acrylic addition followed by phosgenation. HCl cancels in the latter net balance but must be available for addition. |
| Methyl ester | RCOOH + CH₃OH ⇌ RCOOCH₃ + H₂O | Downstream with methanol recovery and water removal. Confirm target isomer. |
| Single-enantiomer 2-chloro grade | CH₃CH(OH)COOCH₃ + SOCl₂ → CH₃CHClCOOCH₃ + SO₂ + HCl, then CH₃CHClCOOCH₃ + H₂O → CH₃CHClCOOH + CH₃OH | Separate D-lactate route. Methyl ester, reagent and hydrolysis sequence **ASSUMED** for bookkeeping. Verify configuration and enantiomeric excess after each step. |

The local coverage and process lists show no matching route and no library
producer for propionic acid. Against the issue descriptions in #1667, #1224
is the upstream propionic acid gap and #475 concerns acrylic acid. #911
covers the two-carbon analogue. Phenoxypropionic herbicides (#917) and
other end uses stay outside. Live issue status has not been rechecked.

## One tonne of contained racemic acid

**ASSUMED** ideal limit with pure feeds, complete chlorine consumption,
zero molar selectivity to 2,2-dichloro acid, no other substitution and full
product recovery. Using rounded atomic masses (C 12.011, H 1.008, O 15.999,
Cl 35.45, [CIAAW abridged weights](https://ciaaw.org/abridged-atomic-weights.htm)),
the extent is 1,000 / 108.521 kmol. Each coefficient is one.

| Stream | Calculation | kg |
| --- | --- | ---: |
| Liquid propionic acid in | 1,000 × 74.079 / 108.521 | 682.624 |
| Gaseous chlorine in | 1,000 × 70.900 / 108.521 | 653.330 |
| Liquid acid out | 1,000 × 108.521 / 108.521 | 1,000.000 |
| HCl gas to recovery | 1,000 × 36.458 / 108.521 | 335.953 |

Rounded reaction balance error = 100 × (1,335.954 − 1,335.953) / 1,335.954
= 0.000075%. Only half the chlorine atoms enter product even at this limit.
Each kmol diverted to dichloro acid costs two additional kmol of chlorine
and produces two additional kmol of HCl at fixed monoacid delivery.

## Proposed battery limits and evidence

**ASSUMED** stream states above and sequence below. Site, geography,
operating hours, water and impurity limits in feeds, product assay,
residual HCl and allowed isomer content remain open.

1. Meter chlorine from `chlor-alkali-1` into cooled, agitated liquid acid.
   Condense entrained organics for return. Screen vacuum fractionation for
   feed recycle and product finishing. Quantify chlorinated residue for treatment.
2. Keep gas cleanup, cooled water absorption and final caustic scrubbing
   inside. Use the absorber in `hydrogen-chloride-1` as a comparison.
   Export aqueous acid only against an agreed specification. Capture,
   dilution water, scrubber liquor, vent losses and customer remain open.
   Take no export credit. An alternative external loop to `chlorine-from-hcl-1`
   requires clean anhydrous gas upstream of absorption and a chlorine return.
3. Include cooling, steam, vacuum power and effluent handling. Screen
   glass-lined reaction equipment (**ASSUMED**) pending corrosion tests
   across wet and dry service. Review heat release, chlorine breakthrough,
   acid mist and loss of cooling before equipment selection.

[Ullmann’s, Propionic Acid and Derivatives](https://doi.org/10.1002/14356007.a22_223.pub4),
pub4, §§11.4.1–11.4.2, pp. 15–17, was reported read in #1667.
Only the issue's route notes were available here. No chapter data used.
The public English [CH337501A](https://patents.google.com/patent/CH337501A/en)
Example 1 excerpt reviewed reports a phosphorus trichloride charge of
3% by mass at 115–120 °C and residual chlorine accompanying HCl.
This provides a laboratory comparison only. Verify the full example and
catalyst basis before modelling. Both references are for citation and
original analysis only.

**Next deliverable after review** is a block flow diagram with separate
organic and gas balances. First obtain measured per-pass and overall
conversion, isomer distribution, chlorine slip, catalyst fate and lifetime,
pressure, residence time and kinetics. Test an associating-vapour model
with NRTL liquid activity coefficients against acid VLE and electrolyte
NRTL against aqueous HCl absorption data. Recoveries, thermal stability,
utility consumption per tonne and a plant benchmark remain unknown.
