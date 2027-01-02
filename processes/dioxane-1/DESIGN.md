# 1,4-Dioxane production · issue #1583

## Route and overlap

Select a standalone unit buying diethylene glycol (DEG). The
[ethylene glycol process](../ethylene-glycol-1/process.yaml) already exports
`product:DEG`. Its available surplus, grade and distance to a customer are unknown.
Buying DEG keeps this case independent of the glycol plant's product mix and
utility allocation. [Ethylene oxide](../ethylene-oxide-1/process.yaml) supplies
the upstream chemistry or an alternative feed, not a second DEG source.

The coverage and manifest search found no dedicated producer. Dioxane removal
in ethoxylation (#1534) and incidental formation in polyester manufacture are
quality and effluent problems outside this case. Keep #1545 and trackers #174
and #306 linked for coordination. Issue overlap here uses the supplied discovery
record only.

* **DEG cyclodehydration** has a continuous vacuum reactor precedent [1].
  Accept the acid purge and water separation burden to use a transportable
  liquid feed and avoid on-site ethylene oxide handling.
* **Ethylene oxide (EO) dimerisation**, 2 C2H4O → C4H8O2, avoids reaction water.
  Acid resin catalysis [2] merits reconsideration at an EO site after assessing
  EO containment, heat release and resin life.
* **Halogenated routes** introduce a halide waste stream. Formal net balances
  for chlorohydrin ring closure and glycol coupling with dibromoethane are
  C4H9ClO2 → C4H8O2 + HCl and C2H6O2 + C2H4Br2 → C4H8O2 + 2 HBr.
  Base capture would also require salt handling. No comparable plant benchmark
  was identified for either route.

Compare EO with purchased DEG per tonne of pure dioxane at the grade below.
Track fresh reactant, water removal and purge treatment on the same standalone
boundary, with upstream feed production excluded.

## Proposed basis and battery limits

**ASSUMED for discussion** — generic European site, 1,000 t/year on a pure
dioxane basis over 8,000 h/year (125 kg/h). This is a calculation scale only.
Receive ambient liquid DEG at 99.5 wt% with water as the provisional balance.
Deliver liquid solvent at ≥99.5 wt% 1,4-dioxane and ≤0.05 wt% water from
closed ambient storage. Confirm climate and freeze protection before siting.

The desired reaction is C4H10O3 → C4H8O2 + H2O (C/H/O counts 4/10/3
on both sides). Using IUPAC 2021 abridged atomic weights, the corresponding
molar masses are 106.121, 88.106 and 18.015 g/mol. Per tonne of pure product
at complete yield, pure DEG demand is 106.121/88.106 = 1.2045 t and reaction
water is 18.015/88.106 = 0.2045 t. For an **ASSUMED** overall isolated molar
yield Y of 90–95%, fresh pure DEG is 1.2045/Y = 1.268–1.338 t, or
1.274–1.345 t as received after dividing by 0.995. Reaction water above
counts only recovered product. Actual condensate also depends on unrecovered
product, side reactions, feed moisture and wash water.

1. Meter DEG into a continuous heated liquid reactor with sulfuric acid
   (H2SO4). Screen vacuum operation against tar and foam carryover [1].
   Withdraw vapour through a demister and condense it. Purge heavy glycols,
   tar and spent acid separately.
2. Remove residual entrained acid by controlled neutralisation before
   fractionation. Separate salt liquor and quantify dissolved solvent losses.
   Strip light aldehydes and check 2-methyl-1,3-dioxolane partitioning.
   The water–dioxane azeotrope limits ordinary rectification. Screen extractive
   distillation with solvent regeneration and recycle, followed by final
   rectification. Confirm solvent choice and water removal experimentally.
3. Include nitrogen blanketing, closed transfer and vent collection. Air
   exposure can form explosive peroxides [3]. Require peroxide testing before
   concentration or rework, prevent distillation to dryness and hold suspect
   lots for specialist review. Assess ignition control and exposure containment.
4. Segregate aqueous cuts, washes and neutralisation liquor through sampling
   and measured handoff to industrial wastewater treatment. Track residual
   dioxane mass explicitly because it is mobile and persistent in water [4].
   Assume no removal credit. Send organic residues and spent acid to managed
   waste handling. Exclude downstream treatment, drinking-water remediation,
   upstream manufacture, utility generation and product use.

## Evidence and reuse

Public sources read in part for this brief. Use individual facts and original
calculations only. No licensed database or encyclopedia values were used.

1. [US4764626A (1988)](https://patents.google.com/patent/US4764626A/en),
   description and Examples 1–7. Reactor comparison only. Example 4 gives a
   screening point of 170 °C and 400 mmHg absolute, without downstream recovery.
2. [US4365071A (1982)](https://patents.google.com/patent/US4365071A/en),
   description of acid exchange resins and solvent selection.
3. [ILO/WHO ICSC 0041](https://www.inchem.org/documents/icsc/icsc/eics0041.htm),
   chemical dangers and storage excerpts.
4. [US EPA technical fact sheet](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100THWG.TXT),
   environmental behaviour summary excerpt.
5. [ChEBI 47032](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:47032),
   identity fields checked against the chemicals 1.5.2 CAS and InChIKey lookup.

Discovery pointer only — [Ullmann's, Dioxane, pub2, DOI
10.1002/14356007.a08_545.pub2](https://doi.org/10.1002/14356007.a08_545.pub2).
Issue #1583 reports reading §§1–3 pp. 1–3 (azeotrope, peroxide chemistry,
production), §§4–6 pp. 3–4 (fate, quality, storage) and §§8–10 pp. 4–7
(market and exposure). Not independently accessed here.

## Open points for review

1. Confirm demand, location, DEG assay, customer limits and peroxide release
   criteria. Review corrosion data before specifying wetted materials.
2. Source kinetics, side balances, residence time, per-pass conversion,
   selectivity, acid strength, life and make-up. Verify the operating window.
3. Fit NRTL to open water–dioxane and entrainer VLE data and check LLE,
   salt effects, column splits, recycle accumulation and isolated yield.
4. Reuse standard pumps, condensers, reboilers and vacuum equipment where
   compatible. Quantify steam, cooling, electricity, nitrogen and any fuel
   per tonne alongside vent, purge and wastewater loads.

This brief awaits human acceptance. The next proposed deliverable after
review is a block flow diagram with stream boundaries. No inventory, balanced
PFD or 3D work is authorised by this brief.
