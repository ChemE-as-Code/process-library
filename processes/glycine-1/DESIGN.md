# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Glycine by ammonolysis of monochloroacetic acid, issue ChemE-as-Code/process-library#1443, a
continuous Tier 2 concept entry of the library. Concept stage: design basis, balanced BFD/PFD
solved by core, duties, equipment list, reactor-hazard screen and a preliminary gate-to-gate LCI.
Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-10): library `main` at 162248c7 with the core pin
067587fa5985952c087d02f14ed36b61f40fc86a (cheme-as-code 1.14). The folder was created with
`cheme init`. Models followed: `acetic-anhydride-1` (folder, balance script, LCI with gaps) and
`ammonium-sulfate-1` (core's crystallizer, centrifuge and dryer models, design specifications
with tears, the liquid-basis duty convention).

**Clean-room build.** Every number comes from the open sources below (patents read on Google
Patents, Wikipedia, the `chemicals`/`thermo` packages) or is marked ASSUMED. The encyclopaedia
article the issue names was not read for this entry and nothing in it is used.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (2026-12-10, through the Google Patents full-text pages; OCR gaps noted).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Guinot, H. (Societe de Produits Chimiques Industriels S.P.C.I.) (1965) Preparation of amino acids, US 3,215,736, https://patents.google.com/patent/US3215736A/en | Example I: 5 mol MCA (96 % commercial acid) dissolved in one third of its weight of water, 0.75 mol HMT in 105 g water, 28 Be aqueous ammonia, 2 h addition at 75 to 80 degC, pH about 6; 5 L methanol; 346 g glycine, 92 %, 98.5 % purity, under 0.12 % NH4Cl. Example II: HMT from 360 kg of 30 % formaldehyde saturated with ammonia; 400 kg MCA; 60 to 70 degC, pH about 7 with gaseous ammonia, 6 h; 1300 L methanol, cooled to 15 to 20 degC; cake washed with 200 L methanol; 290 kg glycine, 91.5 %, 99.5 % purity; recrystallisation from water with charcoal for the pharmacopoeia grade, 98 % recovery. Examples III and IV: HMT 0.075 and 0.21 mol/mol give about 89 % and 94 to 95 % crude. Description: yield highest near 0.15 mol HMT per mol MCA (FIG. 1), while at least 0.075 is preferred and more than about 0.5 uneconomic, the lower ratios trading a few % of yield for less catalyst; yield nearly flat from pH 5.5 to 8 (FIG. 2); 40 to 90 degC, preferably 50 to 80; continuous variant (FIG. 3) at 75 to 85 degC with minutes of residence; methanol 2 to 3 times the solution volume; HMT recoverable from the mother liquor; mother liquor to methanol distillation | read (OCR text; some gram figures garbled); expired US patent, facts only | D-001, D-003 to D-006 |
| SRC-2 | Colburn, C.B. (Chattem) (1970) Method of making glycine, US 3,510,515, https://patents.google.com/patent/US3510515A/en | reaction at pH 6.0 to 7.5 and 70 to 85 degC, about 90 % of the MCA to glycine per reaction; cooling to about 25 degC co-precipitates glycine and NH4Cl; mother liquor recycled to save HMT, a part removed each cycle (fresh HMT 15.8 % of a single batch's at equilibrium); centrifuge leaves under 10 % mother liquor in the cake; technical MCA about 75 % MCA, 2 % dichloroacetic, 2 % acetic acid, 20 % water | read (OCR text, partly garbled); expired US patent, facts only | D-003, D-005, D-006 |
| SRC-3 | Hubei Taisheng Chemical (2020) Process and device for producing glycine by alcohol phase method, CN 111362819 A, https://patents.google.com/patent/CN111362819A/en | ammonolysis in methanol with urotropine at 40 to 64.5 degC, pH 7 to 9.5; mixed crystals dissolved in water and glycine extracted with 75 to 82 % methanol; filtrate rectified (bottom 95 to 110 degC, top 60 to 70 degC) to recover methanol; the residue evaporated in a thin-film evaporator to ammonium chloride, the evaporated water reused | read (machine translation on Google Patents); patent application, facts only | D-005 to D-007 |
| SRC-4 | Donghua Chemical Industry General Co., Hebei (1996) Preparation of amino-acetic acid, CN 1136035 A, https://patents.google.com/patent/CN1136035A/en | per 500 L batch: 180 to 210 kg liquid chloroacetic acid, 60 to 70 kg liquid ammonia, 20 to 40 kg HMT, 100 to 150 kg water, 70 to 85 degC, pH 6.5 to 8 (7 to 8 in its example), 3 to 4 h; about 2 m3 of 95 % methanol, cooled to 30 to 45 degC; yield above 80 %, purity above 97.5 %; methanol recovered by continuous rectification, ammonium chloride from the still residue | read (machine translation); withdrawn application, facts only | D-005, D-006 (cross-check of the methanol ratio) |
| SRC-5 | Chen, M.F. (Hakko Tsusho) (1992) Process for preparing glycine in high yield, US 5,155,264 (family of EP 0 474 334 A2), https://patents.google.com/patent/US5155264A/en | background: the Strecker process (aminoacetonitrile hydrolysed) as the main prior route; the MCA-ammonia route gives iminodiacetic and nitrilotriacetic acids as by-products, needs much ammonia (at least 3 mol per mol MCA for 90 % in one cited process) and makes the NH4Cl separation hard; an HMT process cited at only 70 to 80 % conversion with separation hindered by HMT | read (background); expired US patent, facts only | D-001, D-004 |
| SRC-6 | Mitsui Toatsu Chemicals (1993) Process for preparing glycine, US 5,202,479, https://patents.google.com/patent/US5202479A/en | glycolonitrile with ammonia, carbon dioxide and water at 100 to 200 degC (150 to 170 preferred), 4 to 9 mol ammonia per mol; by-products hydantoic acid, glycylglycine, hydantoin, diketopiperazine; isolated yield at most about 60 % without and 75 % or more with mother liquor recycle (86 % in Example 1, rising to about 90 % in the continuous run); Example 1: 150 degC, 50 kg/cm2, 5 h residence, 98.6 % purity | read (Google Patents summary); expired US patent, facts only | D-001 (variant) |
| SRC-7 | Asahi Kasei (2005) Process for producing glycine, US 6,916,638 B2, https://patents.google.com/patent/US6916638B2/en | glycinonitrile from formaldehyde, hydrogen cyanide and ammonia; hydrolysed by a nitrile-hydrolysing enzyme without alkali; ammonium glycinate concentrated and crystallised, about 90 % overall in the continuous pilot | read (first part of the page); US patent, facts only | D-001 (variant) |
| SRC-8 | Wikipedia, Ammonium chloride and Glycine (read 2026-12-10), https://en.wikipedia.org/wiki/Ammonium_chloride, https://en.wikipedia.org/wiki/Glycine | NH4Cl solubility in water 294, 383.0, 454.4 and 740.8 g/L at 0, 25, 40 and 100 degC; decomposes at 337.6 degC; its dominant use as a nitrogen fertiliser. Glycine: chloroacetic acid with ammonia and the Strecker synthesis as the industrial routes (Strecker the main one in the US and Japan); about 15 kt/a; glycine solubility 249.9 g/L at 25 degC | read; CC BY-SA text, single facts only, restated | D-002, D-007, coverage |
| SRC-9 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT), queried in core's environment | formation enthalpies (CRC: MCA solid -509.7, glycine solid -528.5, NH4Cl solid -314.4, iminodiacetic acid solid -932.6 kJ/mol; ATcT: ammonia gas -45.558); CRC standard heat capacity of NH4Cl solid 84.1 J/(mol K); liquid heat capacities of water and methanol, ideal-gas heat capacities, heats of vaporization and vapour pressures (methanol 35.25 kJ/mol at 338 K, water 42.91 kJ/mol at 323 K, ammonia 20.35 kJ/mol at its 291 K saturation at 800 kPa(a)); normal boiling points | open-source packages, single values with their source (library ADR 0037); not open data; the underlying works not read here | materials, reactions, scripts/glycine_balance.py |
| SRC-10 | PubChem (identifiers of glycine CID 750, chloroacetic acid CID 300, hexamethylenetetramine CID 4101: formula, InChIKey, CAS and ChEBI cross-references) | REST queries 2026-12-10 | public domain data | chemicals/chemicals.yaml |

Not used: the Ullmann's article the issue cites as a discovery lead (not read for this entry).

## D-001 Route, product and boundary (2026-12-10)

Decided: **glycine by ammonolysis of monochloroacetic acid (MCA) with ammonia and
hexamethylenetetramine (HMT) as catalyst, product precipitated with methanol** (SRC-1, SRC-2,
SRC-4), continuous, with the ammonium chloride recovered as a co-product and the HMT recycled
with its mother liquor. Product: technical glycine, dried crystals, about 99.8 wt%.

Reason: it is the route of the open sources that give a complete recipe (feeds, ratios,
temperatures, methanol, yields, purities: SRC-1 Examples I and II) and the recycle and recovery
steps (SRC-2, SRC-3, SRC-4). Wikipedia names it and the Strecker synthesis as the industrial
routes (SRC-8); SRC-5 says the Strecker process dominated the prior art.

Variants recorded, not modelled:
- **Strecker** (SRC-5, SRC-7): formaldehyde, hydrogen cyanide and ammonia to glycinonitrile
  (aminoacetonitrile), hydrolysed with alkali (then a sodium salt to separate and neutralise) or,
  in SRC-7, enzymatically to ammonium glycinate, ammonia stripped and glycine crystallised. The
  hydrogen cyanide handling and the alkali hydrolysis are a different plant;
- **hydantoin route** (SRC-6): glycolonitrile (from formaldehyde and hydrogen cyanide) with
  ammonia, carbon dioxide and water at about 150 degC under pressure, through hydantoic acid and
  hydantoin, without a salt by-product; ammonia and carbon dioxide recovered and recycled; 75 to
  90 % isolated with mother liquor recycle.
Both would be separate entries (e.g. glycine-2) linked to a hydrogen cyanide producer. Neither is
in this flowsheet; the coverage entry lists them as variants.

Rejected for this entry: the HMT-free ammonolysis with a large ammonia excess (SRC-5: by-products
and a hard salt separation) and the methanol-phase variant of SRC-3 (ammonolysis in methanol,
mixed crystals redissolved and re-extracted), whose recipe is less complete in the open text.

Boundary: plant gate. Feeds MCA as a 75 wt% solution, liquid ammonia, HMT and methanol; LP steam,
power, cooling water and chilled water from the site; glycine to packing and ammonium chloride to
bagging; the liquor purge and the surplus condensate to the site's wastewater treatment. The MCA
dissolver, storage and packing are outside the flowsheet.

## D-002 Capacity (2026-12-10)

Decided: **10 kt/a of dried glycine in 8000 h** (1.25 t/h), one continuous train. ASSUMED: a
mid-size plant for a product of a few tens of kt/a worldwide (SRC-8 gives about 15 kt/a for the
chemical routes, without a year). Not a client figure.

## D-003 Reactor feed and conditions (2026-12-10)

Decided:
- MCA as a **75 wt% aqueous solution** at 323 K (SRC-1 Example I: dissolved in one third of its
  weight of water); taken as MCA and water only (L-3);
- **gaseous ammonia** sparged into the reactor (SRC-1 Example II), from refrigerated liquid
  ammonia vaporised on LP steam in E-101;
- **343 K** (SRC-1 Example II 60 to 70 degC; SRC-2 70 to 85 degC; SRC-4 70 to 85 degC), about
  200 kPa(a), pH about 7 held with ammonia;
- ammonia: what the reactions consume (0.95 x 2 + 0.05 x 1.5 = 1.975 mol per mol MCA) plus
  **one mol of free ammonia per mol of iminodiacetic acid** in the reactor liquor, which holds the
  acid in solution as its monoammonium salt (D-006), ASSUMED (the model has no pH, L-2). With the
  recycled iminodiacetic acid this is about 0.14 mol free ammonia per mol MCA; it circulates
  with the liquor and leaves with the purge and the salt (0.48 kg fresh ammonia per kg glycine);
- dilution: **0.41 kg NH4Cl per kg water** in the reactor outlet, our derivation from SRC-1
  Example II, the example with gaseous ammonia like this plant: about 226 kg NH4Cl (4230 mol
  chloride) in about 550 kg of water (252 kg from the 360 kg of 30 % formalin, 65 kg formed with
  the HMT, 100 L added in the reactor, and about 133 kg dissolving the MCA, ASSUMED as in Example
  I since the OCR text loses that volume). Example I with aqueous ammonia gives a similar 0.43.
  Both lie below the solubility of about 0.60 kg/kg at 343 K (SRC-8 interpolated). The water
  comes from the evaporator condensate (S30), set by a design specification.
- Residence time 30 min in a continuous stirred tank, ASSUMED (SRC-1 FIG. 3: 8 to 20 min at
  75 degC in the continuous variant).

## D-004 Reactions (2026-12-10)

Decided: MCA **fully converted**, **0.95 to glycine and 0.05 to iminodiacetic acid** (process/
reactions.yaml), a conversion model.
- The 0.95 lies between SRC-1 Example II's 91.5 % isolated (the isolated yield is lower by the
  glycine left in the methanol mother liquor, D-005) and Example IV's 94 to 95 % crude; SRC-2
  gives about 90 % per reaction. ASSUMED.
- The rest to **iminodiacetic acid**, the by-product of a second alkylation of glycine that SRC-5
  names (with nitrilotriacetic acid, not modelled). The split between them, and glycolic acid from
  MCA hydrolysis, are not in the open sources read: ASSUMED all to iminodiacetic acid (L-3).
- MCA complete: SRC-1 follows the reaction to its end by chloride titration.
- HMT is a catalyst, not consumed in the model. Its losses are what the purge, the salt and the
  product carry out (D-006). Whether HMT decomposes partly in the reactor or the evaporator is not
  known from the sources read (open item).
- Heats of reaction from the solids' formation enthalpies (SRC-9): -242.0 kJ/mol for glycine,
  -405.3 kJ/mol of iminodiacetic acid formed. The heats of solution of MCA and of the products
  are left out (L-4).

**The model is optimistic** against the patents, and this is a known bias, not a finding:
- the glycine recycled with the catalyst liquor (about 3 % of the reactor's glycine) passes the
  reactor inert, while at 343 K beside MCA part of it would be alkylated to iminodiacetic acid;
  with the 0.96 crystal yield applied to all of it and the recycle recovering the rest, the plant
  reaches **94.5 % on MCA** where SRC-1's examples isolate 91.5 to 92 %;
- the product is **99.5 mol% glycine** (99.8 wt%, the rest the dryer's residual methanol) where
  SRC-1 reports 98.5 to 99.5 %; its NH4Cl is about **10 ppm by mass** (the washed cake keeps
  0.04 % of its liquor) where SRC-1 Example I reports under 0.12 %, because the model has no
  occlusion or co-precipitation of NH4Cl (L-5).
Lower bounds would follow from letting the recycled glycine react (a third reaction keyed on
glycine) and from a crystal yield fitted to 91.5 %; both are open items.

Source conflict: SRC-5 cites an HMT process at only 70 to 80 % conversion; SRC-1 and SRC-2 report
90 % and more. This entry follows the primary examples (SRC-1, SRC-2).

## D-005 Glycine precipitation, centrifuge and dryer (2026-12-10)

Decided:
- methanol at **3.4 kg per kg of dissolved glycine** in the crystallizer feed (about 3.5 kg per
  kg of product, 4.2 t/h): SRC-1 Example II, 1300 L of methanol (about 1029 kg) on about 302 kg
  of glycine in its liquor; plus the wash of 0.545 kg/kg below. The solvent is then about 59 wt%
  methanol. **Sensitivity:** the first version of this entry used 3.5 kg methanol per kg of water
  (8.1 kg per kg glycine, about 75 wt% methanol, after SRC-1's general 2 to 3 volumes and SRC-3's
  75 to 82 wt%; SRC-1 Example I and SRC-4 use about 11 and 9 to 11 kg/kg). That case (commit
  8ebcbcb6 of this branch) needed 7.46 MW in the column reboiler instead of 3.86 MW, 7.28 instead
  of 4.46 kWh of steam per kg of glycine, with the same yields (the crystal yield is imposed);
  more methanol lowers the NH4Cl co-precipitation risk (L-5);
- crystallizer CR-201 at **293 K** (SRC-1 Example II: 15 to 20 degC), core's crystallizer on an
  **imposed yield of 0.96** of the dissolved glycine, our derivation from SRC-1 Example II
  (91.5 % isolated over the 0.95 of D-004), ASSUMED; the ammonium chloride, HMT, iminodiacetic
  acid and methanol are spectators (L-5: no solubility of NH4Cl in the methanol-water liquor was
  checked; SRC-1 Example I's product holds under 0.12 % NH4Cl; at Example II's methanol the
  solvent holds about 0.16 kg NH4Cl per kg, so co-precipitation is the main risk of this choice);
- centrifuge CF-201: all crystals to the cake (fines not modelled, L-6), **10 wt% liquid** in the
  cake (SRC-2), a methanol displacement wash of **0.545 kg per kg glycine** (SRC-1 Example II,
  200 L per 290 kg) at a wash efficiency of 0.8 (ASSUMED);
- dryer DR-201 at 353 K to 0.2 wt% volatiles (ASSUMED), steam-heated, its vapour condensed in
  E-202 and returned to the methanol column;
- no recrystallisation: the product is technical grade (99.8 wt% in the model). A food or
  pharmacopoeia grade needs SRC-1's recrystallisation from water with charcoal (98 % recovery),
  not included (open item).

## D-006 Methanol recovery, catalyst recycle and purge (2026-12-10)

Decided:
- methanol column T-301 as a **component split**: 99.9 % of the methanol and 6 % of the water
  overhead (about 96.5 wt% methanol), ASSUMED; reflux ratio 1.0 (ASSUMED; scripts/glycine_
  balance.py), bottoms 378 K, top condensed at about 338 K (SRC-3: bottom 95 to 110, top 60 to
  70 degC). The column is not designed in stages (open item). SRC-4 recycles 95 % methanol, close to
  this distillate;
- the distillate splits into the wash (spec wash) and the crystallizer's methanol (spec
  methanol); the make-up S07 replaces what leaves with the products and the purge (2.6 g/kg). Vent
  losses are not modelled (emission_exclusions of lca/lca.yaml), so the real make-up is higher;
- the **ammonium chloride mother liquor returns to the reactor with the HMT** (SRC-2 recycles
  the glycine mother liquor for the same purpose; SRC-1 names HMT recovery from the mother
  liquor), **15 % purged** (ASSUMED, close to SRC-2's 15.8 % fresh HMT at equilibrium) to bleed
  the iminodiacetic acid;
- HMT make-up by the design specification catalyst (0.15 mol/mol at the reactor inlet,
  SRC-1): 0.052 kg per kg glycine. SRC-1 prefers at least 0.075 mol/mol and finds the yield
  highest at 0.15; at 0.075 the make-up would halve for a few % less yield (Example III, about 89 %),
  a cost choice this entry leaves open (0.15 kept for the yield).

The purge (0.195 kg/kg) holds about 22 wt% HMT, 20 wt% iminodiacetic acid, 17 wt% NH4Cl and
2.6 wt% free ammonia: its treatment (biological after dilution, or incineration) and an HMT or
iminodiacetic acid recovery are open items. At this purge the iminodiacetic acid reaches about
0.59 kg per kg water in the salt's mother liquor. The free acid is far less soluble, so **the
ammonia specification keeps one mol of ammonia per mol of iminodiacetic acid in the liquor**
(D-003): the acid circulates as its monoammonium salt, which the model counts as the acid and
ammonia side by side (L-2). Its solubility at this concentration is still unchecked (L-5); the
alternative, a larger purge, costs HMT and salt in proportion.

## D-007 Ammonium chloride recovery (2026-12-10)

Decided: the column bottoms go to a **vacuum evaporative crystallizer CR-401 at 323 K** (about
12 kPa(a)), heated by LP steam (forced circulation), which evaporates **80 % of the feed's
water** (ASSUMED) and leaves the mother liquor saturated in NH4Cl on its solubility in water
(SRC-8 data, read as g per kg of water, interpolated by core to 0.502 kg/kg at 323 K; the other
solutes ASSUMED without effect, L-5). The crystals (0.89 t/h) are centrifuged (5 wt% liquid,
ASSUMED, no wash) and dried at 373 K to 0.5 wt% water (ASSUMED). The vapour is condensed in E-401
and the condensate is the reactor's dilution water (SRC-3 reuses the evaporated water likewise);
the surplus goes to treatment.

Rejected: SRC-3's evaporation of the residue to dryness, which puts every dissolved impurity into
the salt, and selling no salt (the salt is 0.74 kg per kg of glycine).

The salt is 96.2 wt% NH4Cl with HMT, iminodiacetic acid and glycine from its cake liquor (no wash,
L-6). A washed or recrystallised salt is an open item; its market grade is not checked.

## D-008 Model structure (2026-12-10)

Four blocks (RXN, PRE, MRC, AMC) and 18 steps; six design specifications (rate, ammonia,
catalyst, dilution, methanol, wash) and two tears: the reactor feed S05 and the recovered methanol
S18. The S18 tear breaks both methanol loops (to the crystallizer and to the wash); a tear at the
crystallizer feed does not, as the centrifuge's wash comes from the same column. Core converges
them in 3 Broyden iterations. Trace MCA (floating-point) is declared a spectator of both
crystallizers so that core's models accept the liquor.

## D-009 Energy and utilities (2026-12-10)

Decided: LP steam 450 kPa(a), cooling water 298/308 K, chilled water 280/285 K, electric
drives; all ASSUMED levels.
- No property package of core covers these electrolyte and methanol liquors (L-1): the duties use
  constant liquid heat capacities of process/materials.yaml (water and methanol from thermo
  0.6.1; NH4Cl CRC; the organic solutes by Kopp's rule, ASSUMED), the convention of core's
  liquid-basis conversion-step duty (ADR 0059);
- core gives the reactor's duty (Q02, 1.06 MW: 1.17 MW of reaction heat less the feed's heating
  from 319 K), the crystallizers' (Q03 chilled water 0.27 MW; Q08 steam 1.29 MW) and the dryers'
  (Q04, Q09, entered from `cheme process crystallizers`);
- scripts/glycine_balance.py gives the mixed-stream temperatures and the other duties: ammonia
  vaporiser 0.24 MW, methanol column reboiler 3.86 MW and condenser 3.47 MW (reflux ratio 1.0),
  the dryer vapour condenser 47 kW, the evaporator condenser 1.55 MW, and power allowances
  (105 kW in total). The script's balance-output follows library ADR 0027;
- heats of solution and crystallization are left out consistently (L-4).

Per kg of glycine: 4.46 kWh of steam heat (3.09 in the methanol column, so the methanol ratio of
D-005 drives the plant's energy; 7.28 at the 8.1 kg/kg sensitivity), 4.90 kWh to cooling water,
0.21 kWh to chilled water, 0.084 kWh electricity. Heat integration is an open item: the column
feed (S17, 294 K) could be preheated against its bottoms (S19, 378 K, going to a vacuum
crystallizer at 323 K, about 0.23 MW available if the bottoms are cooled to 323 K); the column's condenser cannot heat anything
useful at 338 K, but a vapour-recompression column or a multiple-effect evaporator could cut
steam.

## D-010 Hazards at concept level (2026-12-10)

- **Reactor.** `cheme process reactor-hazards` on R-101 (conversion model, accumulation 1, the
  fresh feed at 319 K): adiabatic rise 258 K, MTSR 578 K, above the MTT of 393 K (boiling of water
  at the reactor's 200 kPa(a), ASSUMED; the salts raise it a few K). Before the liquor boils, the
  free ammonia (about 0.14 mol per mol MCA, D-003) and the ammonia in the sparger are released:
  at 343 K the liquor's ammonia partial pressure is already significant, so a loss of pressure or
  a temperature excursion vents ammonia first; the reactor's vent goes to a scrubber (not
  designed). The ammonolysis is strongly exothermic; in the plant the MCA and the ammonia
  are dosed into a liquor that reacts within minutes (SRC-1: continuous at minutes of residence,
  batch additions over 2 to 6 h), so the accumulation is far below 1, but this is not shown by
  the model. A dosing interlock on cooling failure and temperature, and calorimetry (heat of
  reaction in the liquor, TD24 of the liquor and of HMT, which releases formaldehyde and ammonia
  when it decomposes) are needed before basic engineering (open item). The screen's warning is
  kept, not accepted.
- **Methanol**: flammable; crystallizer, centrifuge, dryer and column inerted with nitrogen and
  the area classified (not designed).
- **Ammonia**: toxic; vaporiser and reactor off-gas to a scrubber (not modelled, L-2).
- **MCA**: toxic and corrosive (skin absorption); chloride liquors corrosive at 343 K: glass-lined
  or high-alloy wetted parts (to be selected).
- **Ammonium chloride** decomposes to ammonia and hydrogen chloride only well above the dryer's
  373 K (337.6 degC, SRC-8).

## D-011 LCI (2026-12-10)

Decided: a preliminary gate-to-gate inventory from the flowsheet (`cheme assess lca --write`), per
kg of dried glycine.
- Links (lca/mappings.yaml): ammonia to ammonia-1, methanol to methanol-1, LP steam as heat;
  shared entries for electricity, cooling water and wastewater. HMT has no
  library producer: the shared mappings' background entry stands for it.
  The MCA solution had none either until 2026-12-23 (#911). The shared entry, which counts 100 %
  acid, stood for it kg for kg and so overstated the 75 wt% solution. It now
  links chloroacetic-acid-1, whose product is the same 75 wt% solution, kg for kg. That solution
  holds 0.12 wt% dichloroacetic and 0.04 wt% acetic acid, which this flowsheet does not model
  (L-3); the flowsheet's numbers did not change.
  The chilled water (7 degC) was a gap too until the library added the shared treatment entry
  `chilled-water` (2026-12-12, library ADR 0048): it now links the Atlas utility-chiller (6 degC
  supply, inside its range).
- **Allocation by mass** between glycine (57.4 %) and ammonium chloride (42.6 %): one reaction
  makes them in fixed proportion and one train separates them, so subdivision is impossible; no
  open, dated price of either product was sourced (glycine has no HS subheading of its own), so
  the WBCSD price ratio cannot be computed and the library's fallback, mass, applies
  (docs/registry.md, "Missing prices"). Economic allocation would very likely raise glycine's
  share; to be redone once prices are sourced (open item).
- Emission exclusions: methanol and ammonia vents, fugitive losses and tank breathing are not
  estimated (no vent stream in the model).
- The generated totals have no climate total: every contribution is a gap in the project's own
  background (desnz-ghg-2026 factors not mapped), as in acetic-anhydride-1.

## Limitations

- **L-1** No property package for the liquors: phase equilibria, boiling-point rises and the
  column are not computed; temperatures are set or mixed on constant heat capacities.
- **L-2** Molecular inventory basis: no ions, no pH, no ammonium glycinate or iminodiacetate; the
  free ammonia is carried in the liquor and no ammonia vent is modelled.
- **L-3** Feed impurities (dichloroacetic and acetic acid in technical MCA) and the minor
  by-products (nitrilotriacetic acid, glycolic acid) are not modelled.
- **L-4** Heats of solution and crystallization are left out (reaction on the solids' formation
  enthalpies, crystallizers with zero heat of crystallization): the reactor's heat is overstated
  by the products' endothermic heats of solution, the conservative side.
- **L-5** Solubilities: NH4Cl in the methanol-water liquor is not checked (assumed to stay
  dissolved, SRC-1's product purity); NH4Cl in the salt's mother liquor taken from pure water;
  iminodiacetic acid's and HMT's solubilities not checked.
- **L-6** Centrifuges pass no fines; the salt cake is not washed.

## ASSUMED values (summary)

1. Capacity 10 kt/a and 8000 h (D-002).
2. Reaction split 0.95 glycine / 0.05 iminodiacetic acid, MCA fully converted (D-004).
3. Free ammonia one mol per mol of iminodiacetic acid in the reactor liquor (D-003, D-006).
4. Reactor 343 K picked from the sources' ranges; 200 kPa(a); 30 min residence; the water that
   dissolves the MCA in SRC-1 Example II (D-003).
5. Methanol ratio 3.4 kg per kg dissolved glycine, read from SRC-1 Example II (D-005).
6. Glycine crystallizer yield 0.96 (derived from SRC-1, D-005).
7. Wash efficiency 0.8; dryer residual 0.2 wt%; dryer 353 K and efficiency 0.6 (D-005).
8. Methanol column split (99.9 % methanol, 6 % water overhead) and reflux ratio 1.0 (D-006).
9. Purge 15 % of the salt's mother liquor (D-006).
10. Evaporation 80 % of the bottoms' water at 323 K; other solutes without effect on NH4Cl
    solubility (D-007).
11. Salt cake 5 wt% liquid, no wash; salt dryer 373 K, 0.5 wt% water, efficiency 0.6 (D-007).
12. Utility levels and temperatures; stream pressures and the set temperatures marked ASSUMED in
    the flowsheet (D-009).
13. Heat capacities of glycine, MCA, HMT and iminodiacetic acid by Kopp's rule (D-009).
14. Power allowances (agitation, centrifuges, fans, pumps, vacuum pump) (D-009).
15. MTT 393 K for the reactor screen (D-010).
16. Mass allocation as the library's fallback, not a sourced choice (D-011).

## Open items

- Calorimetry of the ammonolysis liquor and TD24 of liquor and HMT; dosing and interlocks
  (D-010).
- Solubility of NH4Cl in methanol-water at 293 K (co-precipitation risk) and of iminodiacetic
  acid in the recycled liquor; HMT stability in the reactor and evaporator (D-004 to D-007).
- Purge treatment or HMT/iminodiacetic acid recovery (D-006).
- Methanol column stages and reflux from a VLE model; vent and storage methanol losses (D-006).
- Heat integration: column feed (S17) against its bottoms (S19); vapour recompression on the
  column or the evaporator (D-009).
- Salt grade (washing or recrystallising) against a buyer's specification (D-007).
- Food or pharmacopoeia grade: recrystallisation from water with activated carbon (D-005).
- Open prices of glycine and ammonium chloride for the WBCSD allocation test (D-011).
- A library producer of HMT for the LCI link (MCA: chloroacetic-acid-1 since 2026-12-23).
- Strecker / hydantoin route entries as separate processes (D-001).
