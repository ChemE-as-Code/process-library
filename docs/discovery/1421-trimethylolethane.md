# Crystalline trimethylolethane

[Issue #1421](https://github.com/ChemE-as-Code/process-library/issues/1421) · P3 · reference collection · proposed brief awaiting review.
Keep `trimethylolethane-1` as a candidate. Tier, calculation maturity and plant design remain open.

## Coverage decision

Use the trimethylolpropane (TMP) process as a template for a separate product.
Propionaldehyde gives a methyl-substituted triol (TME), whereas normal butyraldehyde
gives the ethyl analogue and isobutyraldehyde gives the diol neopentyl glycol (NPG)
after hydroxymethylation and reduction. TME needs its own crystal recovery and
salt specification. The checkout's `coverage.yaml` contains TMP and NPG but no TME route.
Keep the issue's low priority pending market evidence.

Track against #306 and #174. The issue identifies #834 and #835 as related.
Their scopes could not be verified in the checkout, so check both for duplicate work
before opening children. Propionaldehyde supply remains a gap (#1222).

## Route evidence and selection

The following open patent sections were read for this brief. Examples demonstrate
feasibility and give recovery benchmarks. They do not establish current plant practice.

* **Select aqueous NaOH.** [US 2806891 A, col. 1 lines 18–43 and col. 3 lines 19–51](https://patentimages.storage.googleapis.com/03/8d/e2/f5e4df82fbd1ba/US2806891.pdf)
  describes excess formaldehyde and base, crossed Cannizzaro reduction and formic
  acid neutralisation. Ca(OH)₂ substitutes on a hydroxide-equivalent basis and gives
  calcium formate. Retain sodium for the TMP separation analogy. Calcium salt
  solubility, scaling and yield need independent checks. Neither base has a verified
  reactor temperature, pressure or residence time here. In Example II, methyl
  isobutyl ketone (MIBK) extraction at 80–90 °C for 16 h followed by cooling to
  10 °C and holding for 3 h gave 80% crude yield on charged propionaldehyde.
  Example III recovered 72.8% of that crude mass after aqueous n-butanol
  recrystallisation, with 0.034 wt% sodium formate in the dried product.
  This impurity measurement alone cannot establish total assay.
* **Hydrogenation alternative.** [US 2818443 A, col. 3 lines 41–46 and col. 4 lines 1–36](https://patentimages.storage.googleapis.com/eb/4e/ff/9276cf172014a6/US2818443.pdf)
  used a basic resin at room temperature with 8 mol formaldehyde per mol propanal
  and 80 min contact. Steam stripping preceded Raney nickel reduction at 130 °C
  and 100 psig for 2 h. Evaporation and cooling gave successive crystal crops
  reported as 63 and 14.5 wt% on propanal feed. Verify the yield convention before
  comparing with Example II. Final recrystallisation recovery is unknown.
  No stoichiometric formate leaves this route, though resin regeneration produces
  wash liquor. It adds hydrogen handling and catalyst management.

[Ullmann's, Alcohols, Polyhydric](https://doi.org/10.1002/14356007.a01_305.pub2),
pub2, §3.2, pp. 277–278, is a discovery pointer. The issue reports a production
section read. No independent full-text access here. Use citation only and retain
only original notes and attributed open facts for publication.

## Proposed gate and basis

**ASSUMED** US Gulf Coast multiproduct site, 5 kt/y contained TME, dry crystals
at least 99 wt% TME. This is a screening scale and assay target. Confirm buyer
limits for moisture, colour, ash and residual solvents. **ASSUMED** liquid propanal,
aqueous formalin and caustic, liquid formic acid and solvent makeup at battery
limits. Concentrations, methanol stabiliser, feed purities and delivery conditions
remain open.

Include cooled, metered aqueous reaction, neutralisation, excess formaldehyde
stripping and recycle, partial water evaporation and MIBK extraction. Separate
the aqueous raffinate, recover dissolved solvent and concentrate and crystallise
sodium formate for possible sale. Cool the organic extract, centrifuge, redissolve
crude crystals in hot aqueous n-butanol, filter, cool, wash and dry. Recover both
solvents separately and purge accumulating organics. Route vents to capture and
saline liquor and residues to treatment. Count imported utilities and outgoing
waste at the gate. Exclude upstream manufacture, off-site treatment operations,
packaging, transport and downstream use.

## Stoichiometric check

Derived from the patent chemistry above. Double aldol addition incorporates both
formaldehyde molecules without eliminating water.

- C₃H₆O + 2 CH₂O → C₅H₁₀O₃ (dimethylolpropanal)
- C₅H₁₀O₃ + CH₂O + NaOH → C₅H₁₂O₃ + HCOONa
- 2 C₅H₁₀O₃ + 2 CH₂O + Ca(OH)₂ → 2 C₅H₁₂O₃ + Ca(HCOO)₂
- C₅H₁₀O₃ + H₂ → C₅H₁₂O₃

**ASSUMED** ideal conversion, selectivity and recovery, pure components, nominal
atomic masses H 1, C 12, O 16, Na 23 and Ca 40. Divide each reaction mass
by 120 and multiply by 1,000 for kg per tonne contained TME. Totals use
unrounded values. Atom counts on either side are per mole of TME.

| Route | Propanal | CH₂O | Other input | TME | Dry formate | Total each way | C, H, O, Na, Ca |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| Sodium | 483.33 | 750 | 333.33 NaOH | 1,000 | 566.67 | 1,566.67 | 6, 13, 5, 1, 0 |
| Calcium | 483.33 | 750 | 308.33 Ca(OH)₂ | 1,000 | 541.67 | 1,541.67 | 6, 13, 5, 0, 0.5 |
| Hydrogen | 483.33 | 500 | 16.67 H₂ | 1,000 | 0 | 1,000 | 5, 12, 3, 0, 0 |

This reaction balance excludes carrier water, solvent circulation and losses.
Extra NaOH consumes formic acid via NaOH + HCOOH → HCOONa + H₂O.
Measure excess base and formaldehyde disproportionation to methanol and formate
before predicting actual salt output.

Follow the [system model](../system-model.md) for saleable salt. Separate
product-specific finishing burdens first. For joint burdens the default price
ratio test gives economic allocation above 5 and mass otherwise. On ideal sodium
outputs the latter gives TME 120/188 of shared burdens. Obtain comparable prices
and confirm offtake first. `formate-salts-1` is a possible market contact point
only, currently a potassium formate design brief. Treat unsold discard as waste
without substitution credit.

## Integration, hazards and next evidence

Check `formaldehyde-1`, `chlor-alkali-1`, `hydrated-lime-1`, `formic-acid-1`
and variant gas supply from `hydrogen-1` against delivery specifications.
As documented in `coverage.yaml`, `trimethylolpropane-1` also generates one
formate per triol in the ideal reaction, hence less salt per unit mass of the
heavier triol. Revisit its stripper heat recovery for evaporation and solvent
recovery. Replace TMP vacuum finishing with crystal cooling and drying.
`neopentyl-glycol-1` needs only one formaldehyde addition and shares hydrogen
compression and reduction cooling with the alternative. Its amine recovery
and glycol distillation duties do not transfer directly.

[US OSHA formaldehyde limits](https://www.osha.gov/etools/hospitals/laboratory/formaldehyde)
are 0.75 ppm over 8 h and 2 ppm over 15 min.
[ILO/WHO ICSC 0550](https://www.ilo.org/dyn/icsc/showcard.display?p_card_id=0550&p_lang=en&p_version=2)
lists a propionaldehyde TWA TLV of 20 ppm as guidance. Verify current local
requirements. Provide closed transfer, vapour monitoring and ignition control.
Treat the aldol exotherm and possible base-induced propanal polymerisation as
loss-of-cooling scenarios. Obtain calorimetry before setting feed trips or relief
loads. Review caustic compatibility, solvent flammability and wet nickel handling.

The weakest inputs are capacity, assay and net recovery. After scope review,
prepare a block flow diagram with separate solvent and salt loops. Seek measured
per-pass and overall conversions, side products, kinetics, catalyst life,
salt partition and crystal solubility. Test electrolyte NRTL against measured
liquid equilibria and vapour data including formaldehyde hydration. Close water
and purge balances before estimating steam, power, cooling and fuel per tonne.
No plant utility benchmark, approved inventory or 3D work is implied.
