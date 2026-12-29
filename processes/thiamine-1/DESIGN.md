# Design decisions: thiamine-1

Thiamine chloride hydrochloride (vitamin B1, CAS 67-03-8) by the Grewe diamine route, a continuous concept plant of
2000 t/a (issue [#1408](https://github.com/ChemE-as-Code/process-library/issues/1408)). Every value the files carry is
given with its source or marked ASSUMED; the numbers live in the YAML files and in `scripts/thiamine_balance.py`
(the `P` and `RXN` tables), this file keeps the decisions and the reasons. Maturity `concept`, validation `unreviewed`.
Checked with the library's pinned core, commit 067587f (cheme 1.14.0), which `.github/workflows/validate.yml` installs; first built on core main 2513faf.

## Source register

| id | source | what it gives | read |
|---|---|---|---|
| SRC-1 | US 11,834,425 B2 (Fudan University, 2023), <https://patents.google.com/patent/US11834425B2/en> | the continuous thiazole route from the Grewe diamine: ratios diamine : CS2 : chloroketone 1 : 1.3 : 1.2, addition 50 C and 10 min, cyclisation with HCl at 78 C (1.5 mol), hydrolysis with aqueous NaOH to pH 6.5 to 7.5, oxidation 25 C and 30 min with 1.05 mol H2O2, ethanolic HCl 1.15 mol at 60 C; Example 1: 70.2 % overall, 98.8 % purity; Examples 2 to 11 vary (53 to 72.4 %) | Example 1 to 11 and claim 1; no solvent, no concentration, no recovery named |
| SRC-2 | US 11,618,727 B2 (Fudan University), <https://patents.google.com/patent/US11618727B2/en> | 3-chloro-4-oxopentyl acetate from acetylbutyrolactone: chlorine 1 to 1.2 mol, ring opening in aqueous acetic acid (140 C, 30 min, 2 MPa), quench with aqueous base, extraction; yields 48 to 93 %, Example 1 93 % at 96.7 % purity | Examples 1 to 10 |
| SRC-3 | US 4,716,243 A, <https://patents.google.com/patent/US4716243> | the 2-chlorophenyl enamine from the sodium enolate in water at pH 1.2 to 1.5 (92.6 to 97.6 %), its reaction with 2 mol acetamidine at 50 C (83 to 95.5 %), acetonitrile or no solvent, diethyl ketone as antisolvent | Examples 1a to 4d |
| SRC-4 | US 3,954,756 A (<https://patents.google.com/patent/US3954756>) and US 4,226,799 A (<https://patents.google.com/patent/US4226799>) | formylation of beta-aminopropionitrile with methyl formate (about 4.8 mol per mol, 300 parts per 70 parts) and sodium methylate: the 92.5 % yield (purity 71.4 %) is the run under carbon monoxide at 30 to 80 kg/cm2 and 70 C; the run without CO (Example 3, 70 C, 4 h) gives 120 parts of salt at 80 % purity, about 65 % (derived here); the enamine route with aniline hydrochloride | Example 1 and 3 (checked by the independent review) |
| SRC-5 | US 5,434,291 A, <https://patents.google.com/patent/US5434291> | acrylonitrile with 10 to 80 mol of liquid ammonia over a heterogeneous catalyst at 50 to 120 C and 15 to 23 MPa; Example 2: 99.4 % conversion, 81.0 wt% aminopropionitrile, 18.2 wt% bis(2-cyanoethyl)amine, ammonia recycled | Examples 1 to 3 |
| SRC-6 | EP 1 841 745 B1, <https://patents.google.com/patent/EP1841745B1/en> | hydrolysis of the formylaminomethylpyrimidine with aqueous alkali (5 to 30 wt%) in a water-immiscible alcohol; all examples use 1.05 mol NaOH per mol; Example 16 (butan-1-ol, 25.35 wt% NaOH, 100 C, 3.5 h): 96.2 % isolated, 200 ppm 2-chloroaniline; Table 10: 98.2 to 98.4 % in other runs; phase separation at 50 to 70 C, formate to the aqueous phase | Examples and Table 10 (corrected on the independent review) |
| SRC-7 | US 4,539,403 A, US 11,554,354 B2, US 6,365,740 B1, US 8,658,793 B2 | alternative Grewe diamine routes: reductive amination of the 5-formyl compound (89 to 95 %), hydrogenation of the 5-cyano compound in methanolic ammonia over Raney nickel (95 to 100 %), amination of 5-methoxymethyl pyrimidine over alumina (80 %), 5-cyano pyrimidine from aminomethylene malononitrile (60 %) | not in the base case (D-001) |
| SRC-8 | Jiang et al., Engineering 32 (2024) 226, **retracted** | route chemistry only; no number taken | not used for numbers |
| SRC-10 | Yoshida, S.; Udoki, J., Yakugaku Zasshi 72 (1952) 966-968, <https://www.jstage.jst.go.jp/article/yakushi1947/72/7/72_7_966/_article/-char/ja> | oxidation of thiothiamine (the thiothiazolone) by 3 mol of hydrogen peroxide per mol, in water at 25 to 35 C, thiamine sulfate precipitated with alcohol | abstract and the review's extract |
| SRC-9 | US 9,663,507 (crystallisation of thiamine hydrochloride from isopropanol and water, 4 L/kg) | an alternative final crystallisation medium; ethanol is kept for the sourced HCl-ethanol step | search excerpt only |

Not used: the Ullmann chapter itself (its content as summarised in the issue is only the route and market; no number from it enters the folder).
No open source with solvent masses, concentrations, utilities or recoveries of a full thiamine plant was found.

## Decisions

**D-001 Route.** Grewe diamine from acrylonitrile (the route the issue names as more readily available) through
3-aminopropionitrile, the sodium enolate, the 2-chlorophenyl enamine and acetamidine, then the thiazole build-up of SRC-1. Chosen
because every step has an open patent example (SRC-3 to SRC-6). Rejected as base case: malononitrile (needs cyanogen chloride at 700 C
and hydrogenation, SRC-7, no open yields for the first step), hydrogenation of 4-amino-5-cyano-2-methylpyrimidine (SRC-7, high yields but
the nitrile's own manufacture has no open plant data), the methoxymethyl route (80 % at 4 h and 230 C, SRC-7). The route differs from the
issue's text in one point: the enamine is hydrolysed to the Grewe diamine through the formylaminomethyl pyrimidine (SRC-6), not directly.

**D-002 Capacity and site.** 2000 t/a in 8000 h (ASSUMED): about a fifth of the working world output of 10^4 t/a, one large line of the Chinese
producers. Site China (the issue's scope), no location chosen; electricity and utilities come from the Atlas build's install-time choice.

**D-003 Continuous, not batch.** The thiazole route of SRC-1 is a continuous-flow process; the pyrimidine steps of SRC-3 to SRC-6 are lab batch
examples. A continuous year-average balance is the simplest consistent picture; industrial plants are batch (a campaign recipe, vessel sizing,
cycle times and the `cheme process recipe` check are not done, L-3). `scripts/thiamine_balance.py` writes the materials, reactions and flowsheet
files and the balance output (ADR 0027 of the library); edit the script, not the files.

**D-004 What the model is.** A mass balance by conversion and recovery per step, no thermodynamics (no property data are loaded; the
`property_method` is a placeholder). 38 components; the intermediates have no CAS number except where one is registered. Mass, component and
C/H/N/O/S/Cl/Na element balances close in `cheme process streams` with the reaction extents; the recycles are solved in the script.

**D-005 Aminopropionitrile.** 27 mol ammonia per mol acrylonitrile (SRC-5 Example 2: 215 mL ammonia and 19 mL acrylonitrile, 0.61 g/mL at 20 C
gives 26.7, 0.68 g/mL at -33 C gives 29.8; the claims give 10 to 80), conversion to the product 0.791 and to the bis-adduct 0.203 of the acrylonitrile
(SRC-5 Example 2, 99.4 % conversion: 81.0 wt% / 70.09 = 1.156 and 18.2 wt% / 123.16 = 0.148 give 79.6 % of the converted acrylonitrile to the product),
ammonia recovered 99.5 % (ASSUMED), aminopropionitrile 98 % recovered in the distillation (ASSUMED); the bis-adduct (3,3'-iminodipropionitrile, CAS
111-94-4) and the 0.6 % acrylonitrile are not recycled: the bis-adduct to incineration (a recycle by aminolysis exists, not modelled), the ammonia and
acrylonitrile lights to a scrubber.

**D-006 Formylation.** The model has no carbon monoxide: methyl formate 4.8 mol and sodium methoxide 1.05 mol per mol (SRC-4 Example 3 charges 300 parts
methyl formate, about 4.8 mol, and 59.5 parts methylate on 70 parts of aminopropionitrile), conversion 0.65 DERIVED from that example (96 g of salt of
148.1 g/mol from 0.999 mol). The 92.5 % that a first reading of the patent took is the run under carbon monoxide (30 to 80 kg/cm2), which would be the
better route (APN + MF + CO + NaOMe -> salt + 2 MeOH, one more feed) and is an open variant. 90 % of the methyl formate and 97 % of the methanol are
recovered (ASSUMED). The methanol leaves as a co-product (D-014). The loss is carried as unconverted aminopropionitrile to the effluent.

**D-007 Enamine.** 1.1 mol 2-chloroaniline, hydrochloric acid 1.2 mol per mol enolate plus what the leftover methoxide takes, 7.5 kg water
per kg enamine (derived from SRC-3 Example 4a: 350 mL solvent plus 450 mL washing per 0.452 mol), conversion 0.93 (SRC-3: 92.6 to 97.6 %), cake
99.5 % of the enamine with 3 % of the water. The acidic filtrate is neutralised with caustic soda and its 2-chloroaniline extracted at 90 %
(ASSUMED): the remaining 10 % goes to the wastewater, a genotoxic aniline that needs its own treatment (the Chinese emission-standard note of the
issue names it; limit open). The 2-chloroaniline released in the pyrimidine step is recovered at 95 % and recycled.

**D-008 Pyrimidine.** 2 mol acetamidine per mol enamine (SRC-3), freed from the hydrochloride by sodium methoxide in methanol (the NaCl is a solid
waste; the library has no producer of acetamidine, so the free base is not bought), 3-pentanone 2.5 kg per kg enamine (SRC-3 uses about 6 kg/kg
on a lab scale; ASSUMED reduced) with 95 % recovered, conversion 0.90 (SRC-3: 83 to 95.5 %). The excess acetamidine, a costly reagent, is not
recovered (it ends in the residue): the largest avoidable burden of this block (acetamidine hydrochloride 0.96 kg/kg).

**D-009 Hydrolysis.** Sodium hydroxide 1.05 mol per mol as 25 wt% solution made from the 50 wt% purchase (SRC-6: all examples 1.05 mol, Example 16
25.35 wt%), butanol 6 kg per kg of formyl compound (ASSUMED), conversion 0.962 (SRC-6 Example 16, isolated), butanol 99.8 % recovered by evaporation to
the solid diamine (ASSUMED), the sodium formate stays in the aqueous phase to the effluent.

**D-010 Chloroketone.** Acetylbutyrolactone to the chloro lactone 0.97 and ring opening 0.96 (SRC-2 Example 1: 93 % over both, split ASSUMED),
chlorine 1.0 mol per mol converted (SRC-2 uses 1 : 0.9 to 1.2 in the flow examples 2 and 4, 1 : 3 in Example 3 and 1 : 5 in Example 1, a large excess that
is not carried), acetic acid 6 mol per mol (the patent's intermediate : acetic acid ratio 1 : 6 is molar: GIVEN) with water at 1.5 : 3.5 mol to the
acid, 0.129 kg water per kg acid (corrected: a first version used 0.43 kg/kg), 95 % of the acid and 85 % of the water recovered, the HCl gas 98 %
separated and absorbed to 33 wt% acid for use in the plant, the CO2 vented as a fossil emission, the residue quenched with caustic soda (the patent
quenches with saturated NaHCO3, which would add CO2 and a bicarbonate stream; NaOH is chosen to keep the carbon balance simple), extracted with
3 kg ethyl acetate per kg (SRC-2 names ethyl acetate; the ratio is ASSUMED) 97 % recovered. The chloroketone is sized for 1.2 mol per mol diamine (SRC-1).

**D-011 Thiazole build-up.** Carbon disulfide 1.3 mol, chloroketone 1.2 mol per mol diamine (SRC-1). SRC-1 names no solvent for the addition
(neat, or an alcohol, ether, ester or ketone; methanol in Example 11): ethanol 4 kg per kg diamine (ASSUMED), dithiocarbamate conversion 0.97 (ASSUMED),
CS2 90 % and ethanol 99 % recovered from the filtrate (ASSUMED), the excess chloroketone and the filtrate residue to incineration. **The CS2 steps
(RT1 and the recovery ST) are heated by tempered hot water at 353 K, not by MP steam** (CS2 auto-ignites at about 90 to 100 C), with the recovery
column under vacuum (D-015, safety/hazards.md).

**D-012 Cyclisation, oxidation.** Cyclisation with 1.5 mol HCl per mol, conversion to thiothiamine 0.90 (ASSUMED split), neutralised with caustic
soda to pH about 7. **Oxidation: 3 mol of H2O2 per mol of thiothiamine (3.15 with a 5 % excess), in water.** SRC-1 states the ratio thiothiamine : H2O2
as molar, 1 : 1.05 in Example 1, with a range of 1 : (0.9 to 5) and a preferred range of 1 : (1.2 to 4). The element balance (TT + 3 H2O2 -> thiamine
hydrogen sulfate + 2 H2O) and the redox count (the thione sulfur from -2 to +6 via 0) need 3 mol, and SRC-10 (Yoshida and Udoki 1952) adds "3 moles of
hydrogen peroxide to the suspension of 1 mole" in water at 25 to 35 C and precipitates the sulfate with alcohol. Example 1's 1 : 1.05 cannot give a
sulfate and is not used (an untested reading would be a mass ratio to a 30 to 35 wt% solution, 2.7 to 3.2 mol/mol). Sensitivity if it were taken
literally (sulfur leaving as S0 or thiosulfate): 0.27 instead of 0.80 kg/kg of 50 wt% H2O2. The oxidation medium is water (3 kg per kg thiothiamine,
ASSUMED); ethanol (3 kg per kg) is added only after the peroxide is spent, as antisolvent in the filter step FO. Conversion 0.98 (SRC-1: above 98 %).

**D-013 Salt formation and purification.** SRC-1's ratio thiamine sulfate : HCl is molar 1 : 1.15, range 0.9 to 5, preferred 1 to 3: below the 2 mol the
chloride hydrochloride needs; 2.3 mol (a stoichiometric 2 plus 15 %, ASSUMED), ethanol 5 kg per kg of sulfate (ASSUMED), the conversion 0.82 closes the
sourced 70.2 % overall from the diamine (0.97 x 0.90 x 0.98 x 0.82 = 0.7015; the split is ASSUMED), cake 99.5 % of the product with 2 % of the
ethanol. **Recrystallisation (XR, ASSUMED):** the crude cake is dissolved in water (0.8 kg/kg) and ethanol (4 kg/kg), treated with activated carbon
(1 wt%, a consumable not carried in the LCI) and crystallised at 278 K (US 9,663,507 uses isopropanol and water at 4 L/kg for the same salt, SRC-9),
yield 0.90 per pass, the mother liquor returns to the salt reactor (95 %, 5 % purged to the ethanol column); the dryer takes out 98 % of the ethanol.
This is the step towards a pharmacopoeial grade; the grade itself (impurity profile, Ph. Eur. or USP limits) is not modelled or demonstrated (L-6).
The sulfuric acid and HCl of the salt filtrate are neutralised with caustic soda (RN) before the ethanol column (ethyl sulfates, corrosion).

**D-014 Co-product and allocation.** The recovered methanol (3.16 kg/kg, mostly the solvent of the purchased methoxide solutions; modelled as pure
methanol, its recovery purity ASSUMED) leaves as a co-product; economic allocation with ASSUMED prices 28 USD/kg thiamine (within the 50 to 550 RMB/kg
range the issue quotes for 2014 to 2018; the unit basis is not stated) and 0.4 USD/kg methanol gives the thiamine 95.7 %. No sourced price:
sensitivity: all burden on the thiamine (100 %, the conservative case, the amounts of lca/dataset.yaml) or mass allocation (24 %). A closed loop that
returns the methanol to the methoxide supplier is the alternative. The sodium chloride cake and the effluents are wastes, not co-products.

**D-015 Utilities.** ASSUMED: steam is the latent heat of each recovery's overhead at twice (a reflux of 1; once for the ammonia flash) with
handbook-order latent heats (`LAT` in the script), plus the heat-up of the reactor feeds (cp 2.5 kJ/(kg K), half recovered): 12.8 kWh/kg MP steam, 1.1
kWh/kg tempered hot water at 353 K (CS2 steps), 13.9 kWh/kg cooling water (95 % of the columns' steam heat, the neutralisation heats at 57.1 kJ/mol and
the oxidation heat, 231 kW), electricity 2.3 kWh/kg (0.03 kWh per kg of reactor throughput plus the pumping of the ammonia loop to 18 MPa). Each duty is
on the step that uses it. Not counted: reaction heats other than the oxidation and the neutralisations, refrigeration (the 278 K crystallisations, the CS2
and methyl formate condensers), vacuum, the dryer's vacuum pump: the figure is a probable lower bound. No heat integration; the ethanol column is 4.7 kWh/kg.

**D-016 Wastes and effluent.** Incineration of organic residues (1.53 kg/kg), landfill of the NaCl cake (0.59 kg/kg, linked to the shared
inert-waste-landfill entry), one neutralised effluent S124 of 24.3 kg/kg (pH about 7 by RW; NaCl 1.3, Na2SO4 0.43, acetate 0.43, formate 0.30,
ethanol 0.17, butanol 0.14, unconverted thiamine species 0.29 and traces of 2-chloroaniline, kg per kg of product): about 2 kg COD per kg of product at
roughly 8 wt%, high strength; ethanol is stripped to 0.5 % of its inlet (99.5 % recovery in the ethanol column). The neutralising caustic is in the
inventory (NaOH 50 wt%, 2.4 kg/kg in all).

**D-017 LCI.** Cradle-to-gate per kg thiamine chloride hydrochloride at the plant gate, economic allocation to the methanol (D-014). Linked to library
producers: acrylonitrile-1, ammonia-1, chlor-alkali-1 (chlorine, caustic soda 50 wt%), acetic-acid-1, ethanol-1, hydrogen-peroxide-1,
hydrogen-chloride-1 (33 wt% acid) and sodium-methoxide-1 (30 wt% solution in methanol, by solution mass).
The Atlas build links `feed:NAOMEF` even though the standalone `lca/gaps.csv` lists sodium methoxide as a gap.
Steam and tempered hot water count as heat delivered, the salt cake goes to inert-waste-landfill and the CO2 vent counts as a fossil
emission. Gaps: methyl formate, 2-chloroaniline, acetamidine hydrochloride, 3-pentanone, butanol, acetylbutyrolactone, ethyl acetate,
carbon disulfide, anhydrous HCl, the scrubber and incineration. See `lca/README.md`. The product key `product:THCL` is the link for cocarboxylase-1.

**D-018 Structure of the energy streams.** One utility stream per step that uses it (not per block): MP steam on the columns, evaporators, dryer and hot
reactors, tempered hot water on RT1 and ST, cooling water on the condensers and exothermic steps, power on each block's main reactor. The reactors
whose reaction heat is unknown carry no cooling stream.

**D-019 Screening chain: a footprint with its gaps and range (2026-12-10).** The library's own LCA (`lca/results.md`) keeps no total while gaps remain
(ADR 0029). A screening footprint, labelled as such, is built in a scratch copy by `scripts/lca_chain.py` and written to `lca/screening/` (the pattern of
tris-1): the script links the original eight feeds of D-017 plus anhydrous HCl and carbon disulfide as datasets and, recursively, what their own `lca/mappings.yaml` link (propylene-pdh-1,
sulfuric-acid-1, sulfur-recovery-1, methanol-1, ethylene-1, hydrogen-1, nitric-acid-1, formaldehyde-1, acetylene-1, asu-1, 1-4-butanediol-1; a link back
to a dataset on the path is a cycle and stays a gap); their unlinked utilities get open factors of their kind (electricity of China, Ember 2025,
0.528 kg CO2e/kWh; gas-boiler steam, DESNZ 2026 / 0.9; natural gas upstream only where the dataset carries its combustion CO2; process water and
wastewater, DESNZ). To preserve the D-019 baseline, screening deliberately keeps the `sodium-methoxide-30` proxy for `feed:NAOMEF`
even though the library LCI links that feed to `sodium-methoxide-1`. The original screening used ten stoichiometric Tier 0 proxies (core's tier defaults after Hischier et al. 2005:
95 % yield per step, 0.3333 kWh electricity and 0.5556 kWh heat per kg and step, ASSUMED), whose reactants link to the library copies (acetonitrile as
acrylonitrile-1's by-product, benzene as ethylene-1's pyrolysis gasoline, anhydrous HCl as the HCl of hydrogen-chloride-1's acid, 1,4-butanediol for
the butyrolactone) or to open factors (carbon monoxide as tris-1's syngas estimate); 1-butanol takes the published ESIG/OSPA oxo-alcohol eco-profile
(2.48 kg CO2-eq/kg, EF 3.0, Europe 2018, section 1.4.2 and Table 13) as a PROXY. The plant's wastes: the carbon of the incinerated residues (1.56 kg CO2 per
kg of RESID), of the vent and of the effluent's organics (0.133 kg CO2 per kg of WW, all oxidised, ASSUMED) is fossil CO2 computed from the stream
compositions. Result (`lca/screening/chain-results.md`, `chain-range.md`): **25.6 kg CO2-eq per kg** (economic shares of D-014), range **17.5 to 42.4**
(proxies x0.5 to x2, library entries x0.8 to x1.3, coal instead of gas steam x1.69 after the IPCC 2006 default CO2 factors, half of the effluent's carbon not
oxidised, all burdens to the thiamine), floor 14.0 without the ten proxies. Contributions: sodium methoxide 4.0, the effluent's carbon 3.1, MP steam 2.9,
acetamidine hydrochloride 2.7, incinerated residues 2.3, acetylbutyrolactone 2.2, acrylonitrile 1.8, electricity 1.2; the proxies together 11.6 (45 %).
Gaps left (listed in chain-results.md, none in the number): the salt cake's landfill, the incinerator's support fuel, the upstream entries' catalysts,
consumables, waste treatments and exported steam. Not a supplier PCF and not a complete LCA; `lca/results.md` stays the library's partial result. It is
the thiamine of cocarboxylase-1's screening chain (processes/cocarboxylase-1/scripts/lca_chain.py reads build/chain/).

## Limits

- **L-1** No thermodynamics, no vapour-liquid data, no solubilities: recoveries, cake compositions and solvent ratios are ASSUMED; the balance is
  a mass balance, not a simulation. `cheme process propagate` does not recalculate the stream values (they are script values).
- **L-2** Hazard screening is by hand (safety/hazards.md); no heat of reaction was found in open sources except by formation enthalpies. The
  oxidation: S0 + 3 H2O2 -> H2SO4 + 2 H2O gives -909.3 + 2 (-285.8) - 3 (-191.2) = **-907 kJ/mol** of thiothiamine (about -300 kJ per mol H2O2); at
  the 0.66 mol/kg of RO's feed and cp about 3 kJ/(kg K) the full-charge adiabatic rise is **about 200 K**, far above the boiling point of the medium. No
  TD24, so no MTSR and no Stoessel class are given and `cheme process reactor-hazards` is not run; the oxidation must be dosing-controlled in a
  cooled continuous reactor, as the patent's oscillatory tube is. The ethanol/H2O2/water detonable region is avoided by running the oxidation in water
  (D-012); the CS2 steps are on hot water, not steam (D-011).
- **L-3** No batch recipe, no vessel sizing, no equipment list beyond the template, no P&IDs.
- **L-4** The patent examples are lab scale (10 mL reactors); the plant's scale-up, residence times and the filtration of the sticky dithiocarbamate
  cake are not demonstrated.
- **L-5** The retracted 2024 paper is route chemistry only; the 70.2 % of SRC-1 is an example of one patent, not a plant figure.
- **L-6** Impurities (1 % level) and the pharmacopoeial grade are not modelled; the thiamine mononitrate variant is not modelled; the model's product
  purity is a mass-balance artefact (99.8 wt% THCL).

## Open items

1. Carbon monoxide formylation (SRC-4, 92.5 %) against the no-CO route at 65 %: the former cuts acrylonitrile, ammonia, methyl formate and methoxide by about
   30 % per kg (REPORT.md); needs a CO feed and a pressure vessel.
2. Solvent and concentrations of the thiazole steps (D-011) and what happens to the first filtrate (SRC-1 names a recovery system only).
3. A plant-scale solvent balance of the pyrimidine steps (acetamidine recovery, 2-chloroaniline in the effluent).
4. Energy: no open plant data; D-015 is a screening and a probable lower bound.
5. Variants: malononitrile route, the hydrogenation of the cyanopyrimidine (SRC-7), thiamine mononitrate (ion exchange or nitrate precipitation).
6. Replace the ASSUMED prices of D-014; map the gaps of `lca/gaps.csv`; replace the ten Tier 0 proxies of the screening chain (D-019), which are 45 % of its result, with library entries or published data (sodium methoxide, acetamidine hydrochloride and acetylbutyrolactone first).
7. Calorimetry and the hazard items of safety/hazards.md.

2026-12-23 (#891) — Linked feed:CS2F to carbon-disulfide-1 liquid product by mass in the Atlas inventory. The foreground balance is unchanged.
