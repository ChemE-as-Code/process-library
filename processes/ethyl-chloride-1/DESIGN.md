# Merchant chloroethane | decision proposed for #1542

## Scope and overlap

Use ethyl-chloride-1 for dedicated C2H5Cl production. The registry calls
CAS 75-00-3 chloroethane. A search of coverage.yaml and process manifests
found no dedicated producer. Keep the two family discovery issues (#905,
#912) cross-linked here to avoid duplicate route work. The EDC and VCM
chain (#603) makes an unrecovered light impurity in vcm-1 oxychlorination.
Chloromethanes (#915) have a different carbon skeleton. Ethylcellulose
(#723) and other ethylation users are prospective customers. The small
moderator input in ethylene-oxide-1 (#670) alone cannot establish scale
or customer purity. No children proposed.

| Route considered from #1542 | Boundary consequence and decision |
|---|---|
| Liquid ethylene hydrochlorination | Select a boiling liquid pool with dissolved AlCl3. Product evaporation removes heat and the two dry feeds fit a standalone merchant boundary. Accept refrigeration and catalyst residue handling [A,B]. |
| Gas-phase ethylene hydrochlorination | Unsourced screening judgement. Fixed or fluidised catalyst with reactant recycle avoids liquid catalyst withdrawal. Defer pending bed heat removal, life and recycle compression data. |
| Ethane chlorination coupled to hydrochlorination | C2H6 + Cl2 → C2H5Cl + HCl supplies the addition step. Requires chlorine handling and separation of higher chlorides [B]. Revisit for an integrated site. |
| Ethanol substitution | Unsourced screening judgement. C2H5OH + HCl → C2H5Cl + H2O allows renewable ethanol but adds wet acid recovery and drying. Revisit with a specific ethanol supply. |

## Evidence register

Reviewed 2026-12-26 except the unread pointer. Use cited facts and original
calculations only. No reproduction rights or patent clearance inferred.

| Source and locator | Access and use |
|---|---|
| [A · US3247267A](https://patents.google.com/patent/US3247267A/en), description, illustrated operating example and claim 1 | Open full text, sections read. Near-atmospheric boiling reactor, overhead recovery and removal of heavy material. |
| [B · US2905727A](https://patents.google.com/patent/US2905727A/en), description of hydrochlorination conditions and integrated ethane operation | Open full text, sections read. Catalyst concentration and tandem trade-offs. Trace ethylene in exit gas does not quantify standalone yield. |
| NIST Chemistry WebBook SRD 69, DOI 10.18434/T4D303, gas phase thermochemistry for [ethylene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74851&Mask=1), [HCl](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7647010&Mask=1), [chloroethane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75003&Mask=1) | Open entries read for formation enthalpies only. |
| NIOSH Pocket Guide [0267](https://www.cdc.gov/niosh/npg/npgd0267.html) and [0332](https://www.cdc.gov/niosh/npg/npgd0332.html), physical properties and incompatibilities, NOAA [CHRIS ACL](https://cameochemicals.noaa.gov/chris/ACL.pdf), hazards | Public web excerpts reviewed for hazard screening only. |
| Ullmann, Chloroethanes and Chloroethylenes, [pub2](https://doi.org/10.1002/14356007.o06_o01.pub2), §1.1.3 pp. 5–7 figs. 3–4 and §1.1.4 p. 7 | Issue locator only, licensed chapter unread here. No design inputs taken. |

## Gate-to-gate proposal

All design targets and splits below are **ASSUMED** unless attributed.
Generic site, 8,000 t/y contained product over 8,000 h/y (1,000 kg/h)
for convenient scaling only. Target technical grade ≥99.5 wt% liquid
at 20 °C and 300 kPa absolute to storage. Agree water, acidity and
heavy limits with customers before claiming suitability.

1. Receive dry gaseous ethylene and anhydrous HCl, each ≥99.9 mol%,
   water ≤10 ppmv, balance modelled as nitrogen. Verify drying and
   pressure control at battery limits.
   hydrogen-chloride-1 exports 33 wt% acid, chloromethane-1 consumes
   HCl and vcm-1 internally reuses cracker HCl. Two candidate dry HCl
   sources export `product:HCLG` at rates above the 0.58 t/h required.
   [tdi-1](../tdi-1/lca/inventory.csv) exports about 11 t/h (0.882 kg
   HCl/kg TDI at 12.5 t/h TDI) and [mdi-1](../mdi-1/lca/inventory.csv)
   about 12 t/h (0.542 kg HCl/kg crude MDI at 22.2 t/h crude MDI).
   Check trace organics against the feed specification, especially the
   [roughly 740 ppmv monochlorobenzene](../mdi-1/DESIGN.md) in mdi-1
   gas. Confirm availability and purification needs before crediting supply.
2. Feed gases to a boiling pool near atmospheric pressure [A].
   Reactor stirring is **ASSUMED**. Source A describes agitation in
   the boil-off kettle only.
   Screen 100–110 kPa absolute and 12–16 °C around the normal boiling
   point (54 °F, NIOSH 0267). Solve the bubble point jointly with
   pressure and dissolved gases. Test 0.1–0.3 wt% AlCl3 relative to
   solvent [B], subject to confirmation at this lower temperature.
3. Remove droplets and partially condense overhead with chilled brine.
   Return condensate for heat control and send net liquid to light-ends
   stripping then heavy-ends distillation. Compress and recycle uncondensed
   reactants and stripper lights, bleeding 1% of combined gas to site
   treatment pending inert and acid balances.
4. Withdraw a continuous liquid bleed at 1–10 wt% of the combined
   fresh ethylene and HCl feed [A, claim 1]. Use 5 wt% for screening
   (**ASSUMED**, 51 kg/h at the loss-adjusted feed rates below).
   Recover and return volatile solvent from the bleed.
   Isolate spent catalyst and oligomer-rich bottoms for specialist
   hazardous waste treatment. Route acid gases and chlorinated vapours
   to compatible site abatement with acid capture. No coproduct credit.

Reuse the compressor, condenser, flash, column and recycle patterns of
chloromethane-1 where compatible. Include power, refrigeration, cooling
water and reboiler steam at the gate. Fuel demand unknown. Exclude
feed manufacture, utility generation, final waste treatment, storage
and distribution. Include their interfaces in any future inventory.

## Hand check per kg contained product

C2H4 + HCl → C2H5Cl. Use rounded atomic weights C 12.011, H 1.008,
Cl 35.450 (ASSUMED calculation convention). Thus 28.054 + 36.458 =
64.512 kg/kmol. Screen **ASSUMED 98% overall isolated molar yield**
on both pure feeds. For this check alone take complete conversion,
100% selectivity and all loss as unrecovered product equivalent.
Actual per-pass and overall conversion, selectivity and recovery are
unknown. This simplification excludes inerts, catalyst and recycle
and cannot predict waste composition.

Divide each reactant mass by (64.512 × 0.98) to get 0.443740 kg
ethylene and 0.576669 kg HCl (443.74 and 576.67 kg/h). Output is
1 kg plus 0.020408 kg lost. For each of C, H and Cl both sides contain
respectively (2, 4+1, 1) / (64.512 × 0.98) kmol atoms. Mass and
each element therefore close exactly before rounding (<0.1% shown).

Hess law at 298.15 K, gas standard states, kJ/mol from SRD 69
(Chase 1998 for both reactants, six-value average for product)
gives ΔrH° = −109 − 52.47 − (−92.31) = −69.16 kJ/mol,
about −1.09 MJ/kg isolated including loss. Product uncertainty alone
is ±8 kJ/mol. Phase changes, dissolution and sensible heat remain
outside this reaction estimate.

## Review gates

The screening comparator is chloroethane-ethylene-hydrochlorination in
lci/open/chemicals-feeds-c1.yaml. It implies quantitative yield and
assumes 0.05 kWh electricity and 0.3 kWh steam heat per kg. Neither
patent replaces any of these three assumptions. Reaction heat cannot
determine distillation steam or compressor power.

Treat flammable liquefied gas release, loss of condensation and toxic
corrosive HCl as review cases. Exclude aluminium product contact per
#1542. Keep water out of AlCl3 service because hydrolysis releases
heat and HCl. Require corrosion review for wet and dry sections,
containment, ignition control and relief assessment before design.

Screen Peng–Robinson for dry lights and validate against measured HCl
solubility and mixture VLE. Wet sections would need electrolyte and
LLE data. No validated interaction parameters, kinetics, residence
time, catalyst life or oligomer distribution yet. Test ethylene
oligomerisation (n C2H4 → C2nH4n) and subsequent HCl addition as
possible sinks before assigning selectivity.

Next step after human review: a Tier 0 sensitivity note for the existing
activity comparing ideal and loss-adjusted feeds. Evaluate dry HCl
sourcing from tdi-1 and mdi-1, including trace organic removal.
Leave coverage, market links, benchmark changes and inventory revisions
pending evidence. No tier claimed or automatic progression to 3D.
