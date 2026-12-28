# Waelz oxide from steelworks dust

Discovery proposal for [#1714](https://github.com/ChemE-as-Code/process-library/issues/1714)
under #306 and #174. Review pending. No process ID, tier or maturity assigned.

## Product and route decision

Use **one tonne of dry, unwashed crude Waelz oxide at the filter discharge**
for a proposed European case. This is the solid intermediate weighed for transfer
to washing. Report contained Zn alongside it so dilution cannot masquerade as
better recovery. Annual capacity, operating hours and buyer limits for Zn, Pb,
Cd, Cl, F and moisture are **OPEN**. The powder contains other oxides and salts.
It cannot be booked as pure ZnO.

Start with collected electric arc furnace (EAF) dust. Qualify similar oxidic
residues, including galvanising residues, separately before blending. Require
dry assays for Zn (including the split between ZnO and zinc ferrite, ZnFe₂O₄),
Fe, Pb, Cd, Hg, carbon, halides, CaO and SiO₂ plus incoming moisture and size
distribution. These determine reductant demand, slag chemistry and gas cleaning.

Choose **basic operation** as the provisional reference case pending the
matched comparison below. **ASSUMED** — the dust already contains enough CaO
that reaching the basic target requires less added flux than reaching the
acid target. Compare flux demand per tonne of dry dust for both routes.

Use **purchased quicklime** to raise the CaO/SiO₂ mass ratio independently
of kiln carbonate decomposition. Confirm the
target ratio by slag softening and kiln accretion tests. Acid operation would
add silica to lower that ratio. Compare both on Zn remaining in slag, halide
partition and dioxin measurements at matched dust assay. Keep the hotter basic
variant with discharge-end air injection separate because iron reoxidation
changes the heat and oxygen balances. Slag fuming and submerged-lance smelting
use a bath, rotary hearth reduction changes solids handling and iron recovery,
and plasma heating changes energy supply. All four are comparators only.

## Gate and stream accounting

Apply [system model §3](../system-model.md#3-wastes-recyclables-and-energy-recovery).
Treat waste dust as **recycling feedstock** entering without steelmaking burdens.
Steelworks dust collection stays upstream. Charge recovery to oxide, with no
avoided zinc credit or second treatment service per tonne of dust. Charge
disposal of unrecovered wastes to this operation.

1. Enclose receipt, mix dust with coke (coal alternative), quicklime and
   conditioning water, and agglomerate. Include handling filters and return
   compatible fines internally.
2. Dry and heat the moving bed in a long rotary kiln. Carbon and CO reduce
   zinc compounds. Zinc vapour and some lead leave with the gas. Admit air
   for reoxidation. Cool and sample the iron-bearing slag for residual metals,
   carbon and leachability. Carry it as waste pending a qualified outlet.
3. Cool gas, separate coarse carryover for possible return after assay and
   collect the oxide fume in a bag filter. Count only dispatched powder as
   product. Track rejected filter dust separately to treatment.
4. Provide acid-gas sorbent and activated carbon polishing with separate final
   filtration. Segregate spent sorbent and Hg/dioxin-bearing dust for hazardous
   waste assessment. Measure cleaned stack gas including CO, CO₂, dust, metals,
   HCl, HF and organics. Address hot solids, CO exposure, combustible carbon
   fines and toxic dust containment in the next review.

**Stage two, outside this gate**, would wash oxide countercurrently, filter
and send washed cake to the zinc plant. Track dissolved Zn losses, salt
crystallisation and residual effluent treatment there. The receiving plant's
halide limits and water circuit determine wash duty. Exclude hydrometallurgical
zinc production including leaching and electrowinning (#1169).

## Overlap and reuse

No Waelz route found in `coverage.yaml`, `processes/` or the chemical records.
The related issue scopes supplied with #1714 place #1159 upstream as a possible
dust source, #1169 downstream and #1357 at broader metals recycling scope.
Check #773 and live issue status before creating children. None proposed here.

Use `iron-steel-1` for furnace and dust accounting conventions, `lime-1` for
kiln fuel versus calcination, `silicon-metal-1` for reductant carbon and fume,
and `waste-incineration-1` for gas cleaning and residuals. Recheck all splits.
Include electricity for drives, fans and filtration, cooling duty, compressed
air and auxiliary fuel. Steam demand, including any later crystalliser, is open.

There is no zinc or Waelz activity in `lci/open/metals-minerals.yaml`.
In `lci/open/coverage/candidates.yaml`, `zinc` screens special high grade metal
with unverified volume and intensity. It points to the global production mix
`zinc` in `chemicals-feeds-w7.yaml`. The generic `zinc-oxide` screen assumes
1.5 Mt/a and 3.5 kg CO₂e/kg (both ASSUMED). Its activity
`zinc-oxide-zinc-metal-indirect-process` in `inorganics-gases-fertilisers.yaml`
uses stoichiometric zinc metal (0.8034 kg/kg ZnO) and heat. Neither represents
residue fuming. No Waelz screen found.

## Independent check (calculated)

Illustrative inputs only, all **ASSUMED** for the arithmetic. Use 20 wt% Zn
in dry dust, 90% Zn volatilisation, complete capture of volatilised Zn in
product, all remaining Zn in slag and 60 wt% Zn in dry oxide. Represent all
Zn as ZnO equivalent. Assume pure fixed carbon for the reduction step, no
other carbon reactions and complete CO burnout. Use rounded formula masses
on the [CIAAW standard atomic weight](https://ciaaw.org/atomic-weights.htm) basis.

- **Calculated Zn** — 600 kg in product requires 600 / (0.20 × 0.90) =
  3,333.3 kg dry dust. Of 666.7 kg Zn in, 66.7 kg stays in slag.
- **Calculated reductant** — ZnO + CO → Zn(g) + CO₂ together with
  CO₂ + C → 2 CO gives ZnO + C → Zn(g) + CO. Count this net reaction once.
  At 600 / 65.38 = 9.177 kmol Zn, carbon consumed is 9.177 × 12.01 =
  110.2 kg. Reoxidation follows 2 Zn + O₂ → 2 ZnO.
- **Calculated carbon CO₂** — 2 CO + O₂ → 2 CO₂ gives
  9.177 × 44.01 = 403.9 kg CO₂ carrying the same 110.2 kg C.
  Actual coke, fuel combustion, iron and lead reduction, residual char
  and stack CO require a separate plant balance.
- **Calculated flux CO₂** — ASSUMED carbonate-free dust and quicklime give
  zero direct calcination CO₂. Quicklime production stays in purchased supply.
  For a limestone alternative, CaCO₃ → CaO + CO₂ adds 44.01 / 100.09 =
  0.440 kg CO₂ per kg CaCO₃ decomposed. Flux rate is **OPEN**.

## Evidence and next decision

- [Materials 15 (2022), 4127](https://doi.org/10.3390/ma15124127),
  §3.3.1, open HTML read for agglomeration, reduction and reoxidation.
  Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  The reported 1000–1200 °C reaction interval is a comparison window only.
- [EU Decision 2016/1032](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32016D1032),
  Annex, BAT 121–126, open text reviewed for dust, organics, acid gases and
  wash water. Use these conclusions to check controls. The full non-ferrous
  metals BREF was not reviewed. [EUR-Lex reuse terms](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html?locale=en)
  allow commercial and non-commercial reuse of legal documents unless
  otherwise specified.
- [Ullmann's Zinc, pub2](https://doi.org/10.1002/14356007.a28_509.pub2),
  §3.3 p. 5, §4.2 pp. 7–9, §§5.1.4 and 5.2.4 pp. 12–13 and 20–21,
  §7 p. 24. Issue author's reading only, used as a route and variant
  pointer. No open licence verified. No chapter data reused.

For all sources retain citations and independently expressed facts only,
without reproducing text or graphics.

Next deliverable after review is a **block flow diagram with a stream list**.
Obtain one matched campaign covering dust, coke, slag, filter fractions and
stack analyses before balancing. Kiln fuel, pressure, residence time, off-gas
volume, water balance, specific utilities and per-pass versus overall recovery
remain **OPEN**. Screen gas–solid equilibrium with an ideal gas phase and
nonideal oxide phases against measured partitions. Ferrite reduction kinetics,
slag phase data, refractory compatibility and later aqueous electrolyte
solubilities need validation. No catalyst proposed. No equipment sizing or 3D.
