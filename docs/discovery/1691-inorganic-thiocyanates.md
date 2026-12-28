# Inorganic thiocyanates

Discovery brief for [#1691](https://github.com/ChemE-as-Code/process-library/issues/1691), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No ID reserved or design approved.

## Route choice and overlap

Select continuous reaction of carbon disulfide and ammonia over activated carbon to aqueous ammonium thiocyanate. The open patent below demonstrates solution withdrawal and reagent recycle. This gives a common intermediate for several salts without needing a cyanide stream or an assumed contaminant profile for recovered liquor. The pressurised alternative in the issue lacks a comparable operating basis here.

Checked `coverage.yaml`, the catalog and the following local manifests against the related issues listed in #1691. The sodium salt is a catalyst input to `tert-butyldimethylsilyl-chloride-1`. No dedicated producer was found. The overlap check covers local records and supplied issue summaries only.

| Route | Existing interface and decision |
| --- | --- |
| CS2 and NH3 | `processes/carbon-disulfide-1/process.yaml` (methane and sulfur, #891) and `processes/ammonia-1/process.yaml` (natural gas, #848 family) provide upstream candidates. Keep synthesis of both feeds outside. |
| Coke-oven gas cyanide and sulfur liquor | Potential recovery alongside `processes/coke-oven-1/process.yaml`. Its `lca/lca.yaml` explicitly omits thiocyanate from stream S25 accounting. No recoverable rate, impurity split or treatment credit can be inferred. |
| HCN or cyanide and sulfur | `processes/hydrogen-cyanide-1/process.yaml` supplies liquid Andrussow HCN (#1445). HCN + NH3 + S → NH4SCN requires cyanide containment. Solid NaCN from `processes/sodium-cyanide-1/process.yaml` instead feeds NaCN + S → NaSCN in `lci/open/chemicals-feeds-c2.yaml`, activity `sodium-thiocyanate-from-sodium-cyanide-and-sulfur`. This distinct direct sodium route remains unchanged. |

## Reference gate

**ASSUMED** generic site with sulfur recovery access, no country or annual capacity selected. Normalize to 1 t NH4SCN in 2 t technical aqueous intermediate at 50 wt% (nominal concentration based on the patent's first ammonium example). No customer purity guarantee. Dissolved sulfide, residual CS2, free ammonia, colour and insolubles limits remain open. Solution feeds downstream conversion directly. Crystal sales would require separate evidence for evaporation, crystallisation, mother liquor purge and drying.

**ASSUMED** battery limits run from pure liquid CS2, anhydrous NH3 gas and deoxygenated liquid water through vaporisation, carbon bed reaction, thermal decomposition and stripping, overhead condensation with CS2/water return, and product cooling. Route separated H2S by closed header to offsite sulfur recovery without credit. Include vent capture and purge collection. Exclude final waste treatment, transport and salt conversion. Confirm header capacity and limits on NH3 and CS2 before siting.

The candidate library destination for about 448 kg H2S per tonne of contained NH4SCN is `processes/sulfur-recovery-1`. Its basis is refinery acid gas. Its tolerance for CS2 and NH3 carry-over remains open.

## Reactor basis

[US3615177A](https://patents.google.com/patent/US3615177A/en) describes a fixed bed of granulated activated carbon at about 1 atm. The temperature discussion gives about 50–70 °C at the feed point and about 60–100 °C in the reaction zone above it, preferably 70–85 °C. Below the feed, the decomposition zone runs from about 100 °C to the solution boiling point (e.g. 115 °C).

Example 1 produced 34.9 g NH4SCN per hour per litre of carbon. With upper-bed cooling, Example 4 achieved 35.58 g/h/L. Example 5 used the same tube without cooling at a lower feed rate and achieved 20.5 g/h/L. Increasing feed without cooling sent NH3 and subliming ammonium trithiocarbonate overhead. Retain upper-bed cooling for higher throughput.

NH3 is limiting. The reactor receives excess CS2 and the condenser returns unreacted CS2. Calculated multiples of stoichiometric CS2 use one mole per two moles of NH3.

- Example 1 fed 75 g/h CS2 and 34 L/h NH3, about 1.3 times stoichiometric CS2 (**ASSUMED** gas molar volume 22.4 L/mol).
- Example 4 fed 15.0 kg/h CS2 and 4.5 kg/h NH3, about 1.5 times stoichiometric CS2.

## Calculated balance

Idealised steps from the patent description, with S expressed as atomic equivalents in the alternative routes above.

- CS2 + 2 NH3 → NH4[NH2CS2] (ammonium dithiocarbamate)
- NH4[NH2CS2] → NH4SCN + H2S
- Possible parallel path via ammonium trithiocarbonate follows CS2 + 2 NH3 + H2S → (NH4)2CS3 and (NH4)2CS3 → NH4SCN + 2 H2S.

**ASSUMED** calculation weights in kg/kmol are H 1.008, C 12.011, N 14.007, S 32.060, O 15.999 and Na 22.990. Calculated net kg per tonne of delivered NH4SCN follow. Both cases assume complete reaction with no side losses and all net water in solution. The sensitivity assumes **95%** overall yield solely from solution recovery, with the balance discarded at product concentration. It estimates neither bed conversion nor measured purge.

| Stream | Ideal | Recovery sensitivity |
| --- | ---: | ---: |
| CS2 net make-up | 1000.184 | 1052.825 |
| NH3 in | 447.495 | 471.048 |
| Water in | 1000.000 | 1052.632 |
| Solution out | 2000.000 | 2000.000 |
| H2S out | 447.679 | 471.241 |
| Solution purge out | 0 | 105.263 |

Calculated on the ideal basis using the Example 4 feed ratio, gross reactor CS2 feed is 447.495 × (15.0/4.5) ≈ 1492 kg per tonne of contained NH4SCN. Subtracting net make-up before rounding gives about 491 kg of internal CS2 recycle per tonne (**ASSUMED** complete recovery of excess CS2).

For recovery r, react q = 1000/(76.117 r) kmol CS2 with 2q kmol NH3. Product and purge together contain q kmol NH4SCN. Each side carries q kmol C, 2q N and 2q S including q kmol H2S on discharge. Total mass on each side is (76.131 + 34.062)q + 1000/r = (76.117 + 34.076)q + 1000/r kg. Calculated unrounded residuals for total mass, C, N and S are zero in both cases.

## Salt variants outside the gate

NH4SCN + NaOH → NaSCN + NH3 + H2O. Per tonne of contained NH4SCN, calculated ideal demand is 525.47 kg pure NaOH, giving 1065.04 kg NaSCN, 236.68 kg water and 223.75 kg NH3 recovered assuming complete stripping and capture. Check ammonia purity before recycle. KOH gives KSCN analogously. For M = Ca or Ba, 2 NH4SCN + M(OH)2 → M(SCN)2 + 2 NH3 + 2 H2O. Keep direct caustic cofeeding as an alternative. Copper(I) precipitation by reduction, aluminium salts and free HSCN by acidification remain minor scope notes.

## Hazards and simulation gaps

CS2 vapour presents ignition and toxic exposure risks. H2S can cause rapid respiratory arrest and NH3 can burn tissue. Evaluate oxygen exclusion, ignition control, gas detection and closed relief treatment. Acid contact with residual free cyanide in alternative liquors can release HCN. Segregate these streams from acids. Characterise condensate, scrubber blowdown and purge for sulfide, ammonia, thiocyanate and organics before treatment. Check spent carbon handling and corrosion tests in hot concentrated liquor before choosing materials.

The weakest estimates are recovery and net water demand. The patent's first ammonium run reports about 50 wt% solution and 99.7% yield on ammonia. Scale-up still requires commercial recovery data, full-scale bed temperature and pressure profiles, kinetics for competing pathways, quantified catalyst life and commercial purge rates. Test an electrolyte NRTL model against aqueous NH3/H2S speciation, salt solubility and CS2/water vapour and liquid equilibria. Obtain heat duties and site data for steam, cooling, electricity and fuel per tonne.

**Next deliverable** — a block flow diagram for the ammonium solution route showing recycle, sulfur recovery handoff and waste outlets. Brief acceptance and Project updates remain open. No automatic progression to 3D.

## Evidence and reuse

- [US3615177A](https://patents.google.com/patent/US3615177A/en), abstract, reaction and temperature discussion, overhead condenser description and Examples 1, 4 and 5. Used for reactor conditions, feed rates and experimental benchmarks.
- NIOSH Pocket Guide online entries read for flammability, symptoms or incompatibilities of [carbon disulfide](https://www.cdc.gov/niosh/npg/npgd0104.html), [hydrogen sulfide](https://www.cdc.gov/niosh/npg/npgd0337.html), [ammonia](https://www.cdc.gov/niosh/npg/npgd0028.html) and [sodium cyanide](https://www.cdc.gov/niosh/npg/npgd0562.html).
- [Ullmann’s, Thiocyanates, Inorganic](https://doi.org/10.1002/14356007.a26_759), original edition per #1691, §§2.1–2.5 pp. 619–625, §3 p. 625, §4 pp. 625–626. Issue summary only for alternatives and scope. Chapter not accessed.
- References support factual summaries and original calculations only. No rights to redistribute source text, artwork or licensed data are assumed.
