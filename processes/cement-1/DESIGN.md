# Design brief for common cement finish grinding

## D-001 Product and decision to review

Start with **Portland cement, CEM I 42.5 N** (ASSUMED target, EU bulk dispatch).
This lets us study fineness and sulfate control with the existing clinker supply before
introducing slag drying or a second major constituent with different grindability.
The type constrains the clinker fraction. The recipe below fixes it for this case.
Strength class and normal early strength are targets pending tests and standards review.

[Issue #1566](https://github.com/ChemE-as-Code/process-library/issues/1566) is a proposal
under #306 and #174. Human acceptance, calculation maturity and independent review remain open.
The folder name reserves no stable ID. A later registration PR could propose mixture slug
`cement`, family `cement-lime`, coverage id and chemical `cement` (common hydraulic cements),
variant `cem-i-ball-mill`, upstream `cement-clinker`, with tier and ranking pending evidence.

## D-002 Feed basis and gate

ASSUMED comparison basis per **1 t dry bulk cement** with no net losses or changes in
bound water for recipe bookkeeping. Use the existing CEM I screening hypothesis [L] to
isolate the effect of replacing its power estimate. Percentages include calcium sulfate
and its crystal water and exclude free moisture.

| Incoming solid | ASSUMED mass share | ASSUMED nominal charge |
|---|---:|---:|
| Cooled grey clinker nodules, `cement-clinker` | 93% | 930 kg |
| Crushed natural gypsum, `gypsum` (CaSO₄·2H₂O), set regulator | 5% | 50 kg |
| Fine crushed limestone, `limestone`, minor constituent | 2% | 20 kg |
| Total | 100% | 1000 kg |

On the constituent basis excluding sulfate, clinker is 93/95 or about 97.9% (derived
from the assumptions). Use 0.93 for the nominal upstream mass multiplier. Recalculate
fresh feed per dispatched tonne when assays, free water, dehydration, additives and dust
losses are known. Check clinker sulfate and aluminate phases before fixing gypsum demand.
Do not substitute `calcium-sulfate` (anhydrite) or FGD gypsum without a new water and purity basis.

ASSUMED continuous dry feed with no dedicated dryer. Obtain feed size distributions,
temperatures after storage, free moisture and purity by stream. Leave hourly capacity,
annual schedule, site, permissible moisture, product temperature, Blaine area, sieve
residue and size distribution open until a matching mill campaign supplies them.
Require setting, soundness and strength results alongside fineness before claiming a grade.

[Clinker design](../cement-clinker-1/DESIGN.md) ends at the grate cooler outlet and
excludes the store. Take [product:CLK](../cement-clinker-1/lca/dataset.yaml) there once.
Include conveyance into the clinker store, storage and reclaim, receipt of prepared additions,
weigh feeding, finish grinding, classification, dust recovery, cement silos and bulk loading.
Exclude quarry and addition preparation, raw and coal mills, kiln, cooler and their emissions
and power, bagging, offsite haulage and concrete production. Track storage cooling separately
from mill ventilation. No kiln heat credit is assumed.

## D-003 Circuit choice

The comparisons below are design judgments informed by [G], [S] and [E].

* **Intergrind in a ball mill** for the reference. One dosing train and a common cut
  simplify the layout. Sample the fines for preferential grinding of softer limestone.
  Lift discharge to a dynamic air separator, return coarse solids to the mill and recover
  fines in cyclones with a filtered air bleed. Recirculate carrier air with a fan.
* **Two stages** could use high-pressure grinding rolls (HPGR) to pregrind clinker,
  then deagglomeration and ball milling with additions in closed circuit. Test whether
  reduced ball milling offsets extra conveying and classification. In semi-finish mode
  check the size and composition of fines bypassing the ball mill.
* **Separate grinding and blending** allows independent fineness targets but requires
  intermediate silos, accurate feeders and blend uniformity checks. Prefer testing this
  for slag cement. Wet granulated slag needs a measured evaporation duty and hot gas
  source. Purchased ground slag enters at the blender with its grinding already upstream.

A vertical roller mill can combine drying, compression and air separation. Compare a
horizontal roller mill with external air classification on the same product tests.
For both, check gas demand, bed stability and sulfate phase distribution before switching.
Retain limestone CEM II/A-LL, slag CEM III/A, fly ash, pozzolanic and other composite
grades through CEM V as separate recipes. Reassess clinker demand and upstream emissions
for each. Qualify ash, pozzolana, burnt shale or silica fume sources individually.

## D-004 Evidence needed for a model

[G] gives a **20.8–38.2 kWh/t cement** span across grinding systems at comparable
throughput and fineness (extremes of the comparison). This is a mill-system comparison.
Auxiliary meter coverage is unclear. It cannot establish a ball-mill motor duty,
dispatch demand or integrated plant total. Obtain matched metering before adding fan,
separator, elevator, filters, conveying and loading loads. The
[family benchmarks](../../benchmarks/cement-lime.yaml) cover upstream operations.
An independent finish-circuit observation with the same grade and meter boundary is missing.

* Model solids by clinker phase, sulfate form, carbonate and size class. Fit a reusable
  mill specific-energy relation to feed size, grindability and target fineness, initially
  by script if needed. Fit classifier bypass, cut and sharpness from simultaneous feed,
  fines and reject samples. Solve circulating load from the split. Compare drive and fan
  power per saleable tonne as return flow varies. Breakage kernels remain unknown.
* Use solid heat capacities and humid-air enthalpy. Balance shaft heat, ventilation,
  evaporation and losses. Check gypsum dehydration [S] via
  2 CaSO₄·2H₂O → 2 CaSO₄·½H₂O + 3 H₂O, then possible further water loss to anhydrite.
  Measure residence time, humidity, temperature and sulfate phases to constrain conversion
  and false set risk. No reactor, catalyst, selectivity or liquid equilibrium model is
  proposed. No dehydration kinetics or operating window has been selected.
* [Registry](../../chemicals/chemicals.yaml) dependencies are `electricity` (voltage and
  supplier open), `air` and conditional `water` for spray or `cooling-water` for indirect
  cooling. Meter filter pulse air and pneumatic transfer separately. ASSUMED no purchased
  steam or fuel for the dry case. Record media and liner wear, filter waste and rejected
  dust. Materials and wear rates await abrasion tests. No saleable co-product assumed.
* Enclose transfers, extract dust at loading and check collected dust quality before
  return [D]. Quantify vent and fugitive losses. Assess alkaline burns from wet cement
  and chromate sensitisation [H]. Provide for reducer dosing pending soluble Cr(VI)
  tests through shelf life and EU compliance review. Reducer identity, dose and addition
  point remain open. ASSUMED no grinding aid in the baseline. Test any aid against
  power, strength and setting and renormalise the recipe for retained additives.

## D-005 Overlap and next deliverable

[Coverage](../../coverage.yaml) lists clinker separately. The supplied issue record
links #1125 for gypsum and #626 and #1182 as related work. Live issue overlap remains
unverified. Recheck before creating children. No child is proposed here.

The [open screening activities](../../lci/open/cement-concrete.yaml) [L] already consume
clinker. Replace their ASSUMED mass fractions below only for the corresponding verified
grade. Never feed an existing cement activity into this plant.

| Activity | ASSUMED clinker / gypsum / other, mass % including gypsum [L] |
|---|---|
| `cement-cem-i` | 93 / 5 / 2 limestone |
| `cement-cem-ii-a-ll` | 78 / 5 / 17 limestone |
| `cement-cem-iii-a` | 45 / 5 / 50 `slag-ggbs` |
| `cement-fly-ash-blended` | 60 / 5 / 35 `fly-ash` |

All carry the same ASSUMED **0.04 kWh/kg combined grinding, packing and handling**
exchange [L]. Replace that bundle once with measured operations, reconciling bulk versus
packed supply, geography and the separate lorry exchange. Keep `gypsum-natural` distinct
from the registry identity. [Iron and steel](../iron-steel-1/README.md) supplies a potential
`blast-furnace-slag` link with granulation and drying unresolved. Check fly ash grade
eligibility independently before assigning a standard designation.

**Next after human acceptance** is a CEM I block flow diagram with named material,
air, dust and utility interfaces and meter locations. First confirm grade, recipe,
capacity basis and dispatch boundary. Inventory, balanced PFD and 3D remain outside this task.

## Source register

Read status refers to the passages consulted for this brief. Open access here means
publicly readable. Reuse is limited to cited facts and original analysis.

| Key and source | Year and locator | Access, reading and limits |
|---|---|---|
| G · Verma, [Improving a plant’s operational cost structure](https://holtecnet.com/holtecdocs/TechnicalPapers/p_2024_3.pdf) | International Cement Review, July 2024, PDF p. 2, Grinding systems and Table 1 | Open, read, industry comparison only |
| S · [Gypsum dehydration potential and mean residence time of a stirred media mill during ultra-fine grinding of cement clinker and gypsum](https://www.zkg.de/en/artikel/zkg_Gypsum_dehydration_potential_and_mean_residence_time_of_a_stirred_media-3749114.html) | ZKG International 2/2022, §§1–2 | Open, read, mechanism only |
| E · ECRA, [Future Grinding Technologies](https://www.ecra-online.org/research/future-grinding-technologies) | Undated, universal grinding unit and flowsheet simulation paragraphs | Open, read, concepts only |
| D · [Commission Implementing Decision 2013/163/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013D0163) | 2013, Annex, cement BAT 29, collected dust | Open, read dust reuse passage, no permit determination |
| H · HSE, [Construction hazardous substances – Cement](https://www.hse.gov.uk/construction/healthrisks/hazardous-substances/cement.htm) | Undated, What you should know | Open, read, hazard identification only |
| L · Linked library files above | Working revision, four cement inputs and clinker boundary | Read, internal assumptions only |
| [EN 197-1](https://knowledge.bsigroup.com/products/cement-composition-specifications-and-conformity-criteria-for-common-cements) | 2011 edition, common cement designations | Licensed, unread, verification pending |
| Ullmann, [Cement](https://doi.org/10.1002/14356007.a05_489.pub2) | 2008, pub2, §§3, 4.2, 6, 7.2.3, 11, pp. 402–410, 428–430, 433–435, 454 | Licensed, unread, publication metadata only, pointer only |
| Ullmann, [Size Reduction](https://doi.org/10.1002/14356007.b02_05) and [Air Classifying](https://doi.org/10.1002/14356007.b02_17.pub2) | 2000 original, §2.3 pp. 172–173 and 2009 pub2, §4.1 pp. 229–230 respectively | Licensed, unread, publication metadata only, pointers only |
