# Supported catalysts — palladium on alumina pellets

**P3 · unreviewed** discovery brief for [#1296](https://github.com/ChemE-as-Code/process-library/issues/1296)
under trackers #174 and #306. Calculation maturity and review are **not assessed**. No process ID is reserved.

## Product and route choice

Kirk-Othmer [1] places metals on porous carriers within a much broader catalyst family.
Use Aldrich 205745 as the saleable specification benchmark. The supplier lists alumina pellets
of 3.2 mm with 0.5 wt% Pd [2]. The as-shipped oxidation state, pore structure, strength,
residual chloride and distribution of Pd through the pellet are **OPEN**. Matching size and
metal assay alone would not establish equivalent performance.

| Candidate route | Demonstrated commercial scale | Verdict |
| --- | --- | --- |
| Wet impregnation of formed alumina with PdCl₂ [2] | Supplier offers 50 and 250 g packs [2]. A related Pt–Pd preparation reached about 5,000 lb [3, example 2]. Commercial throughput for Pd alone is **OPEN**. | Select for screening. The carrier already has the required shape. |
| Flame spray pyrolysis from aluminium and palladium organometallics [2] | **OPEN** for this shaped grade. The listing gives no route-specific sales or plant capacity. | Defer until pellet formation and retained porosity are demonstrated. |

Deployment of the selected manufacturing sequence remains **OPEN**. The vendor describes
possible methods. The patent's large batch includes platinum and cannot establish the vendor's recipe.

This is fresh heterogeneous hydrogenation catalyst. [#1088](1088-metallocene-catalysts.md)
covers a supported polymerisation complex, [#759](759-synthetic-zeolites.md) detergent zeolite A,
[#960](960-spent-catalyst-regeneration.md) restoration of used hydrotreating catalyst and
[#1181](1181-homogeneous-catalyst.md) a soluble rhodium system.

## Factory boundary

- Buy dry, sized porous alumina pellets, palladium(II) chloride, aqueous hydrochloric acid,
  purified water and hydrogen. Upstream manufacture and shaping stay outside.
  `alumina-1` is a possible upstream oxide source. `activated-alumina-1` makes balls [4].
  Qualification of either supply chain for these pellets is **OPEN**. No library producer
  of PdCl₂ was identified.
- Inside, prepare acidic liquor, impregnate the pellets, dry without draining, calcine,
  reduce with hydrogen, cool under inert gas, screen and pack. Acid impregnation through
  calcination follows the bimetallic analogue [3, examples 1–2]. **ASSUMED** supplier-side
  reduction and inert packing without oxidative passivation. Safe shipping state is **OPEN**.
- Send acidic dryer and furnace gases to external capture and treatment. Reject pellets,
  dust and any liquor heels go to external precious-metal recovery. No saleable co-product
  or recovery credit. Customer loading, use, regeneration and reclamation stay outside.

## Screening balance

**ASSUMED** basis of 1,000 kg dry reduced pellets with full metal retention, unchanged
support, no rejects or residual chloride. **ASSUMED** 500 kg total impregnation liquor
including 5 wt% free HCl, the lower end of the analogue's acid range [3, example 1].
Actual pore uptake and acid demand are **OPEN**. Water includes the solvent in purchased acid.

All stream masses below are *calculated* in kg per tonne. The assay [2] gives
1,000 × 0.005 = 5 kg Pd. Use the net accounting reaction PdCl₂ + H₂ → Pd + 2 HCl
across heating and reduction. **ASSUMED** rounded atomic masses in kg/kmol are
Pd 106.42, Cl 35.45 and H 1.008. The reaction extent is 5/106.42 kmol.

| Stream | In | Out | Calculation |
| --- | ---: | ---: | --- |
| Alumina | 995.000 | | Product less Pd |
| Anhydrous PdCl₂ | 8.331 | | Extent × 177.32 |
| Free HCl | 25.000 | | 500 × 0.05 |
| Water | 466.669 | | Liquor less salt and acid |
| Net H₂ | 0.095 | | Extent × 2.016 |
| Finished pellets | | 1,000.000 | Support plus Pd |
| Water vapour | | 466.669 | All solvent |
| Acid gas as HCl | | 28.426 | Free acid plus extent × 72.916 |
| Total | 1,495.095 | 1,495.095 | Difference 0.000 at shown precision |

The salt contributes *calculated* 3.331 kg chlorine by difference from Pd. All this
chlorine and the added acid leave together as HCl equivalents under the **ASSUMED**
split. This is a treatment load. Actual gas speciation, chloride retained on alumina,
scrubber discharge, sweep gas, excess hydrogen, heat and Pd losses remain **OPEN**.

## Library demand

**Catalyst use without a replacement exchange [4].** The closest consumer,
`cyclohexanone-1`, uses 1 wt% Pd/Al₂O₃. Its inventory neither includes catalyst
replacement nor treats it as a cutoff, so there is no exchange to link yet.
`vinyl-acetate-1` likewise omits Pd/Au catalyst replacement. `pygas-hydrotreating-1`
lists the first-stage palladium catalyst under `cutoff` and does not model replacement.

**Existing exchanges with Atlas proxies [4].** The following exchanges carry
`missing` notes but already have mappings.

- `aniline-1` maps `hydrogenation-catalyst` (promoted Pd–V–Pb on alumina) to
  `pd-on-alumina-catalyst`.
- `hydrogen-peroxide-1` maps `palladium-catalyst-loss` to `palladium` because
  it counts only replacement metal.
- `terephthalic-acid-1` and `isophthalic-acid-1` both map their Pd/C
  `hydrogenation-catalyst` exchanges to `pd-on-carbon-catalyst`.

None directly represents manufacture of this 0.5 wt% Pd on alumina grade.
Confirm the customer specification and metal recovery basis before linking.

## Sources

1. Clark and Macquarrie, [Catalysts, Supported](https://doi.org/10.1002/0471238961.1921161614090512.a01.pub3),
   Kirk-Othmer, 2011 revision, public abstract and version history. Bibliographic and scope
   facts only. Full chapter sections and print edition correspondence **OPEN**. No design data used.
2. Sigma-Aldrich, [205745](https://www.sigmaaldrich.com/US/en/product/aldrich/205745),
   pack selector, extent of labeling, particle size and general description. Public catalogue
   facts only, no vendor content reproduced.
3. [US3943053A](https://patents.google.com/patent/US3943053A/en), examples 1 and 2,
   catalyst preparation and batch quantity. Public patent facts only, calculations original.
4. Repository, `processes/<id>/process.yaml` titles for the two alumina entries,
   `lca/lca.yaml` technology descriptions, replacement notes, cutoffs and consumables
   for the seven consumers above (see `cyclohexanone-1/lca/lca.yaml`, lines 73–78),
   and `lca/mappings.yaml` for the four consumers with Atlas proxies.
   Library data under CC BY 4.0.
