# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Metallurgical-grade silicon by carbothermic reduction of quartz in a submerged-arc furnace, issue
ChemE-as-Code/process-library#672. A new concept-stage Tier 2 entry: design basis, a BFD/PFD whose
material balance core solves, the energy balances core cannot do in a script, hazards and a
preliminary gate-to-gate LCI written from the flowsheet. Out of scope here: P&IDs, layout, HAZOP,
TEA, datasheets. Coverage rank 149 (new in the afternoon wave of 2026-12-03; set at the batch-8 integration).

Starting point (2026-12-03): library `main` at 13392768 with the core pin v1.13.0. Templates:
`iron-steel-1` (solids and melts as `phase: solid`, conversion steps, a furnace energy balance in a
script with Cantera's NASA data), `aluminium-1` (an electric smelter's electricity terminal, an
economic-type allocation deviation) and `waste-incineration-1` (fuel lumps with integer formulas;
biogenic carbon). Requires cheme-as-code 1.13 (plant.yaml).

Does the library already make silicon? A search of `processes/*/process.yaml` and the LCA files
(2026-12-03) finds no entry that produces silicon metal as a product, co-product or intermediate:
`iron-steel-1` carries silicon dissolved in its hot metal (oxidised in its converter),
`silicon-carbide-1` makes SiC, not Si, and `methylchlorosilanes-1` consumes silicon as a gap. A
dedicated route is therefore needed. `silicon-carbide-1` was checked for shared data: it has the
same SiO/CO chemistry but an Acheson resistance furnace, recalled formation enthalpies and no
silicon yield; nothing is taken over from it (the enthalpies here are the NASA data, SRC-6).

## Source register

Facts are restated in our own words; nothing is copied (no table or figure is reproduced). "Read"
means the passage named was read in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Cusano, G., Rodrigo Gonzalo, M., Farrell, F., Remus, R., Roudier, S., Delgado Sancho, L. (2017) Best Available Techniques (BAT) Reference Document for the Non-Ferrous Metals Industries, JRC EUR 28648 EN, doi:10.2760/8224 (data of the Nordic Report 2008 and Euroalliages) | section 8.1.2 (silicon metal above 96 % Si); Table 8.1, p. 791 (raw materials of Si metal: quartz, petrol coke, coal, charcoal, woodchips, limestone, amorphous carbon, graphite or combined electrodes); Table 8.2 (fines by free fall); section 8.1.2.2, p. 791-793 (low-shaft three-phase submerged-arc furnaces, open or semi-closed, rotating; self-igniting reductants; prebaked or combined electrodes; semi-closed furnaces raise the gas temperature and allow energy recovery; off-gas with silica fume cleaned in a bag filter; tapping continuous or at intervals, casting into moulds and crushing, or water granulation; almost slag-free, impurities go to the metal or the microsilica; refining by oxidation in the ladle with oxygen or air through lances, porous plugs or injectors, correcting slag, a fume hood to the bag filter); Figures 8.5 and 8.6, p. 792-793 (energy balance with and without recovery: electric power 100 %, reduction material 135 %, chemical energy in the product 74 %, sensible heat 7 %, off-gas 25-30 %); section 8.2.1, Table 8.7, p. 821 (Si metal per t: quartzite 2700 kg, reducing agent 1150-1500 kg, electrode 100 kg, woodchips 1000-2000 kg, electricity 10 800-12 000 kWh for the furnace per t of liquid metal tapped; note 2: ideal 10 100 kWh/t, with the heat of reaction printed as "8 kWh/t", which can only be 8000 kWh/t since 8000 + 900 + 1200 make the 10 100 kWh/t); section 8.2.2.1, Table 8.12, p. 826 (dust: smelting 0.1-1.5 kg/t and 1-20 mg/Nm3 for Si; bag filters below 5 mg/Nm3; handling losses about 0.2 %; building ventilation 0.2-0.6 kg/t; bypass of the filter at irregularities, start-ups and shutdowns); section 8.2.2.2, p. 829-830 (only fixed carbon reduces; volatiles burn near the surface in open and semi-closed furnaces; reductant sulfur 0.5-3 %; nearly all sulfur leaves as SO2 or bound to the microsilica); Table 8.18, p. 831 (Si metal after abatement: SO2 12-18 kg/t, CO not measured, CO2 7500 kg/t fossil and biogenic (note 4), NOx 10-13 kg/t, PCDD/F 40 ng/t, PAH 0.003 kg/t, VOC 0.13 kg/t, Hg 1.0 ug/Nm3; note 6: 24-hour surveys at two plants, not representative); section 8.2.5, Table 8.26, p. 838 (Si metal: 300-400 kg/t of dust; silica fume collected in the fabric filter and sold); section 8.2.6, p. 839-840 and Figure 8.20 (a 10 MWe silicon furnace: electric power 10 000, reductants 12 196 (fixed carbon 6353, volatiles 5843), chemical energy of the silicon 7160, product heat 730, off-gas 11 393, cooling water 1822, the rest radiation and convection; about 32 % of the energy input retained in the product) | read (PDF via the EIPPCB site, chapter 8, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-012 |
| SRC-2 | Nostvold, C., Pastor-Valles, E., Andersen, V., Tranell, G., et al., Pettersen, J. B. (2025) Life Cycle Assessment of Metallurgical Grade Silicon Comparing Charge Mixtures and Yields. J. Sustain. Metall. 11, 436-455, doi:10.1007/s40831-024-00941-z | Introduction (11-13 MWh per t Si; oxygen-enriched air bubbled through the melt in the ladle; tapped at approximately 1600 C; the IPCC factor of 5.0 t CO2 per t MG-Si); Methods: assumptions (electrode 100 kg/t Si; carbon loss of 5 % in the furnace; 8 and 13 % of the energy lost as heat and to cooling water; 30 % of recovered energy to electricity; functional unit 1 t refined, solidified and crushed Si), mass balance (quartz purity 99.50 %; refined Al 0.2 % and Ca 0.05 %; fume filter efficiency 99.96 %), energy balance (off-gas at 750 C into energy recovery, final off-gas 150 C; 4.6 MWh per t quartz); yields 85, 90 and 95 % studied; results (refining slag 9-10 % of the total output for the traditional mix) | read: the publisher's HTML text (2026-12-03); its tables and the supplementary charge mixes could not be retrieved; CC BY 4.0, facts only | D-004 to D-008 |
| SRC-3 | Voldsund, M., Wegge, H., Bublik, S., Valderhaug, Aa. (2026) Pilot-Scale Silicon Production Using SiC as Reduction Material. In: Silicon for the Chemical and Solar Industry XVIII, Kristiansand, doi:10.55669/oa900807 | section 1 (coal, coke, charcoal and woodchips reduce quartz in submerged-arc furnaces; open or semi-closed furnaces burn the process gas in the hood, needed for stable operation and against SiO condensation); section 2.1 (reactions I to V with their enthalpies at 2000 and 1700 C; overall reaction VI with the yield mu; carbon coverage as fixed carbon per twice the SiO2, effective coverage with carbon losses and electrode carbon, yield = 2 fC - 1; theoretical consumption about 8.4 MWh per t Si at mu = 1); abstract (best pilot campaign: yield 92 % on tapped metal, 88 % on filter dust, 11.8 MWh per t Si) | read (PDF, 2026-12-03); CC BY 4.0, facts only | D-001, D-005, D-008 |
| SRC-4 | U.S. Geological Survey (2025) Mineral Commodity Summaries 2025: Silicon | silicon metal 179.69 US cents per lb (2023 annual average) and 180 (2024 estimate, US spot); world silicon metal production 4280 kt (2023) and 4600 kt (2024, estimated); main uses aluminium alloys and chemicals (silicones) | read (PDF, 2026-12-03); US public domain | D-002, D-011, coverage |
| SRC-5 | Channiwala, S. A., Parikh, P. P. (2002) A unified correlation for estimating HHV of solid, liquid and gaseous fuels. Fuel 81, 1051-1063, doi:10.1016/S0016-2361(01)00131-4 | the correlation HHV = 0.3491 C + 1.1783 H + 0.1005 S - 0.1034 O - 0.0151 N - 0.0211 A (MJ/kg, wt% dry) | the coefficients, recalled (not re-read here); a published correlation, single facts | D-004, D-008 |
| SRC-6 | McBride, B. J., Gordon, S., Reno, M. A. (1993) NASA TM-4513, the NASA Glenn polynomials as Cantera 3.2 ships them (nasa_condensed.yaml, nasa_gas.yaml) | enthalpies of Si (crystal, liquid), SiO2 (quartz forms, liquid), Fe, Al, Ca (solid, liquid), Fe2O3, Al2O3, CaO, C (graphite), S, and the gases CO, CO2, H2O, N2, O2, Ar, SO2, SiO | queried; single facts (library ADR 0037) | scripts/balance.py, D-005, D-008 |
| SRC-7 | PubChem PUG View, GHS Classification of CID 5461123 (silicon) and CID 281 (carbon monoxide) | silicon: not classified by most notifiers (H228 flammable solid in some, fine powder); CO: H220, H331, H360D, H372 | read (PUG View JSON, 2026-12-03); facts only | D-012 |
| SRC-8 | Pastor-Valles, E., Abadias Llamas, A., Pettersen, J. B. (2025) Carbon-Neutral Silicon via Aluminothermic Reduction? Exploring Industrial Symbiosis through Life Cycle Assessment. ACS Sustainable Chem. Eng. 13 (36), 14893-14902, doi:10.1021/acssuschemeng.5c04666 | Table 1, column C (the carbothermic route, per t MG-Si, from the authors' HSC Chemistry process simulation with literature emission factors): quartz 2.68 t, hard coal 1.72 t, woodchips 0.49 t, CaCO3 0.08 t, electricity 13.52 MWh, microsilica 0.27 t, CO2 5.86 t and biogenic CO2 0.89 t listed apart; no charcoal or electrode line. Methods: biogenic CO2 discounted from the total (IPCC practice), a European reductant feed of about 35 % biocarbon described as 65 % coal and 35 % woodchips; sensitivity: substituting biocarbon for coal lowers the climate impact but needs more woodchips per unit of fixed carbon | read (full text, PMC12442225 JATS XML, 2026-12-11); CC BY 4.0, values quoted with attribution | D-013 |

## D-001 Route and boundary (2026-12-03)

**Decided.** Carbothermic reduction of lump quartz in a semi-closed three-phase submerged-arc
furnace, the route of all metallurgical silicon (SRC-1 section 8.1.2.2, SRC-3 section 1): the
charge of quartz, coal, charcoal and woodchips is fed from bins through charging tubes; carbon
electrodes dip into it and heat the reaction zone by arcs and resistance; the silicon is tapped
at the bottom, the process gas (CO with the SiO that escapes, the volatiles and the water) rises
through the charge and burns with the air drawn into the hood; the SiO burns to amorphous silica
fume (microsilica), which the bag filter collects as a co-product. The metal is refined in the
ladle with oxygen-enriched air, which oxidises Al and Ca into a slag (SRC-1, SRC-2), then cast into
moulds, cooled and crushed to lump.

**Boundary** (gate to gate): from the raw materials, the electrode, oxygen and electricity at the
battery limit to the refined silicon lump and the microsilica at the plant store. Inside: charge
handling and dosing, the furnace with its hood and cooling circuit, the off-gas cooler, the bag
filter and fans, the ladle refining, casting and crushing. Outside: quartz mining, coal mining,
charcoal making, forestry and chipping, electrode manufacture, power generation, the air separation
unit (asu-1), microsilica densification and packing, the landfill of the slag, milling of the
silicon for its users (methylchlorosilanes-1 counts its own milling).

**Rejected.**
- A closed furnace with CO recovery, as used for some ferroalloys: silicon furnaces are open or
  semi-closed because the process gas must burn in the hood for stable operation and against SiO
  condensation in the off-gas system (SRC-3 section 1).
- Energy recovery from the hot off-gas (a waste-heat boiler and turbine, SRC-1 Figure 8.5,
  section 8.2.6): site-specific (SRC-1); kept as a variant. It would add exported electricity, a
  co-product to allocate by exergy (docs/system-model.md section 2). At 33.9 MW of heat between
  1023 and 423 K (Q3) and a 30 % conversion (SRC-2's assumption) it would give about 10 MW, a
  third of the furnace's power; not part of the base case.
- Elkem's two-stage route through SiC (SRC-3): in pilot development; reported only.
- Petroleum coke as the main reductant: SRC-1 Table 8.1 lists it, but its sulfur raises SO2
  (SRC-1 Table 8.18 note 1 for FeSi); the low-ash coal, charcoal and woodchips mix is the one
  SRC-1 and SRC-3 describe for silicon.
- Water granulation instead of casting (SRC-1 section 8.1.2.2 names both): casting and crushing
  is the lump product that chemical users mill.

## D-002 Capacity, product and hours (2026-12-03)

**Decided.** 3000 kg/h of refined silicon (24 kt/a at 8000 h/a, ASSUMED), one furnace of about
35 MW (P1 35.2 MW). Product: Si 99.27, Fe 0.48, Al 0.20, Ca 0.05 wt% (stream S22). The Al and Ca
are SRC-2's refined targets; the Fe is what the raw materials bring. Above 96 % Si it is silicon
metal by SRC-1's classification (section 8.1.2); above the at least 98 % Si the direct process of
methylchlorosilanes-1 asks for. Tramp elements (Ti, P, B, C, O) are not carried (L-2).
**Reason.** A normalisation basis, not a plant claim. World silicon metal production was about
4.6 Mt in 2024 (SRC-4), from plants of a few furnaces of 10 to 45 MW each (order of magnitude;
SRC-1 Figure 8.20 shows a 10 MW furnace).

## D-003 Batch steps as year averages; base case without energy recovery (2026-12-03)

**Decided.** The furnace runs continuously; tapping is continuous or at intervals and the ladles
are refined and cast in batches (SRC-1). The flowsheet carries year averages per hour. No energy
recovery in the base case (D-001); the off-gas is cooled to 150 C before the bag filter (E101,
heat to the ambient).

## D-004 Raw materials and the reductant mix (2026-12-03)

**Decided.** As received, per t of tapped metal (scripts/balance.py prints them):

| raw material | rate | composition (ASSUMED unless sourced) |
|---|---|---|
| lump quartz | 2456 kg | 99.50 wt% SiO2 dry (SRC-2's purity), Al2O3 0.25, CaO 0.15, Fe2O3 0.10; 1 wt% moisture |
| low-ash coal | 865 kg (set by the carbon coverage, D-005) | fixed carbon 58.0, volatile matter 34.0, ash 2.0, moisture 6.0 wt%; daf C 81, H 5.5, O 10.9, N 1.7, S 0.9 wt%; ash SiO2 50, Al2O3 30, Fe2O3 12, CaO 8 % |
| charcoal | 300 kg (ASSUMED) | fixed carbon 82, volatiles 15, ash 3 wt% dry; 5 wt% moisture; ash CaO (with alkalis and MgO) 60, SiO2 25, Fe2O3 10, Al2O3 5 % |
| fresh woodchips | 1400 kg (ASSUMED, inside SRC-1's 1000-2000) | 45 wt% water; dry C 50.0, H 6.1, O 43.5, ash 0.4 wt%, fixed carbon 16 wt% dry |
| electrode | 100 kg (SRC-1 Table 8.7; SRC-2) | 99 wt% C, 1 wt% ash and iron as Fe2O3 |

Coal plus charcoal is 1165 kg/t, inside SRC-1's 1150-1500 kg/t of reducing agent. The reductants
are carried by their proximate analysis: fixed carbon as C, the volatile matter as one lump per
fuel family (VOLC C100H365O46 for the coal, VOLW C100H214O96 for wood and charcoal) whose formula
closes the stated ultimate analysis with integer atom counts (as waste-incineration-1 does, core
#413), N as N2 and S as S. The lumps' formation enthalpies make the dry coal and dry wood burn with
their Channiwala-Parikh HHV (SRC-5): 32.9 and 20.1 MJ/kg; the charcoal built from the same VOLW
then has 29.5 MJ/kg against 31.2 by the correlation (5 % lower, accepted; L-2).
**Biogenic share.** Charcoal and woodchips carry 46.1 % of the carbon that enters (654 of 1418
kg C per t of product; coal 662, electrode 102); the LCI traces it (D-011). The share is a design
choice: SRC-2 compares a traditional mix of fossil and biocarbon with a fully biobased one; its
tables with the mixes were not retrieved, so no source sets this share. An open LCA inventory with
a fossil-heavier mix (SRC-8) and a sensitivity run of the model on that mix are in D-013.
**Reason.** SRC-1 and SRC-3 name these reductants for silicon; low ash keeps impurities out of the
metal; woodchips keep the charge permeable. The quartz per t is below SRC-1's 2700 kg/t because the
model counts the quartz charged and no handling or fines losses (cut-off `quartz-fines`).

## D-005 Furnace reaction model, yield and carbon coverage (2026-12-03)

**Decided.** The furnace (R101) is lumped into SRC-3's overall reaction VI, SiO2 + (1+mu) C -> mu
Si + (1-mu) SiO + (1+mu) CO, written as RSI (SiO2 + 2 C -> Si + 2 CO, conversion mu on the SiO2)
and RSIO (SiO2 + C -> SiO + CO, 1 - mu); the inner-zone and outer-zone reactions I to V (through
SiC and the SiO condensate) are not modelled (L-3). The silicon yield mu is 0.86 (ASSUMED),
below SRC-3's best pilot campaign (0.92 on tapped metal, 0.88 on filter dust) and inside the 0.85
to 0.95 SRC-2 studies; the microsilica it gives, 345 kg/t, sits inside SRC-1's 300-400 kg/t
(Table 8.26), which is the check that this yield fits industrial furnaces. Iron oxide is reduced
completely to the metal; alumina 70 % and lime 50 % (ASSUMED); the unreduced oxides are tapped
with the metal as furnace slag (X101). Tapped metal: Si 97.71, Fe 0.47, Al 0.44, Ca 0.43 wt% with
0.96 wt% furnace slag.
**Carbon coverage.** The coal is set by the design specification `coverage`: 1.7665 mol fixed
carbon in the charge per mol SiO2, a carbon coverage of 0.883 by SRC-3's definition. With the
electrode carbon it leaves 5 % of the fixed carbon unused in the reduction, burnt at the charge
top (SRC-2's carbon loss; ASSUMED to hold here). The effective coverage is 0.930, giving mu =
2 fC - 1 = 0.86 (SRC-3 eq. 4): the model is consistent with SRC-3's relations.
**Reason.** No kinetics or zone model of a silicon furnace is open and usable at plant scale; the
issue forbids invented kinetics; a Gibbs reactor would not describe a furnace whose yield depends
on SiO recapture in the charge.

## D-006 Charge top, hood, off-gas and bag filter (2026-12-03)

**Decided.** In R102 the CO, the SiO (to microsilica), the volatiles and 90 % of the unused fixed
carbon burn with the air drawn into the hood; 10 % of the unused carbon leaves as soot in the
microsilica (ASSUMED), giving 1.4 wt% C in it. All sulfur leaves as SO2 (SRC-1 section 8.2.2.2
says SO2 or bound to the microsilica; all as SO2 is the conservative side): 13.8 kg per t of
tapped metal, inside SRC-1 Table 8.18's 12-18. The hood air is set by the furnace energy balance
(D-008): 55.2 kg per kg of tapped metal, an off-gas of 45 200 Nm3/t (wet) with 15.4 mol% O2 at
750 C. The off-gas cooler E101 takes it to 150 C (SRC-2's temperatures), the ladle gas joins it
(M102), and the bag filter F101 catches 99.85 % of the dust (ASSUMED; SRC-2 assumes 99.96 %):
0.52 kg/t and 11 mg/Nm3 to the stack, inside SRC-1 Table 8.12's 0.1-1.5 kg/t and 1-20 mg/Nm3
(well-run filters reach below 5 mg/Nm3, so this is the conservative side).

## D-007 Ladle refining, casting and crushing (2026-12-03)

**Decided.** R201 oxidises 55.7 % of the dissolved Al and 88.7 % of the Ca (set by hand so that
the product has SRC-2's 0.20 wt% Al and 0.05 wt% Ca; L-4) and 1.2 % of the silicon (ASSUMED) with
oxygen from asu-1 mixed 1:1 by mass with compressed air (ASSUMED; SRC-2: oxygen-enriched air);
25 mol% O2 is left in the ladle gas (ASSUMED, an oxygen use of 76 %). The slag, 46 kg per t of
product (SiO2 56, CaO 25, Al2O3 18 wt%), is skimmed (X201) and landfilled (ASSUMED inert; plants
also remelt it). The real slag carries entrained metal, which the model does not (L-2); SRC-2's
slag of 9-10 % of the total output for its traditional mix (its basis not read) is larger than
this one, so the silicon lost to the slag may be understated. The metal is cast at 1500 C,
cooled and crushed (Z201). No ladle preheating fuel is counted (cut-off).

## D-008 Energy: electricity, furnace balance and the other duties (2026-12-03)

**Decided.** Furnace electricity 11 400 kWh per t of tapped metal (P1, 35.2 MW), the midpoint of
SRC-1 Table 8.7's 10 800-12 000 kWh/t (our choice), inside SRC-2's 11-13 MWh/t Si and close to
SRC-3's pilot 11.8. Cooling water 13 % and heat losses 8 % of it (SRC-2's shares, its basis read as
the electricity, ASSUMED). scripts/balance.py closes the furnace block (R101, X101, R102) on the
NASA data (SRC-6): the charge, the electrode and the air at 298 K and the electricity in; the metal
at 1600 C (SRC-2), the off-gas at 750 C (SRC-2), the cooling water and the losses out. The hood
air is the closing term (spec `hood-air`, residual 0.2 kW). The other duties: off-gas cooler Q3
33.9 MW; ladle losses Q4 0.49 MW (the closing term of R201, positive as it must be); casting Q5
2.66 MW; fans P2 0.35 MW (S17's actual volume at 4.0 kPa and 0.70 efficiency, ASSUMED), handling
P3 10 kWh per t of charge and crushing P4 10 kWh per t of product (ASSUMED). Total electricity
11.90 kWh per kg of product (11.57 per kg tapped).
**Cross-checks against SRC-1's furnace energy balances** (per electricity = 100 %): the reductants
and electrode bring 126 % (LHV; SRC-1 Figures 8.5/8.6: 135 %; Figure 8.20: 122 %), the tapped
silicon holds 77 % as chemical energy (74 %; 72 %) and 7.9 % as sensible heat (7 %; 7.3 %). The
reaction zone needs 8 900 kWh per t Si with its inlets at 298 K, metal at 1600 C and gases at
298 K, against SRC-3's theoretical 8.4 MWh/t at mu = 1 and SRC-1's ideal 10 100 kWh/t (which
counts the off-gas heat): the model sits between, as expected at mu = 0.86.
**Reason.** Core has no electric smelting furnace model (`cheme process furnace` covers lime
calcination only) and no property package for the solids, melts and fuel lumps (L-1, L-3).

## D-009 Utilities (2026-12-03)

**Decided.** Electricity from the high-voltage grid (POWER); a closed cooling-water circuit for the
electrode holders, hood, roof and charging tubes (CW, 25/40 C ASSUMED); the off-gas cooler, ladle,
casting and furnace losses to the ambient (AMB, no utility system). No steam, no fuel.

## D-010 Benchmarks (2026-12-03)

**Decided.** Five KPIs in `benchmarks/inorganic-chemicals.yaml`, bound to SRC-1 (per t of tapped
metal through the constant tapped-per-product 1.0283): furnace electricity (inside, not
independent: the midpoint), reducing agent (inside, partly independent), microsilica (inside,
partly independent: the yield was chosen and then checked), SO2 (inside, partly independent:
ASSUMED coal sulfur) and total CO2 (out of range, explained). The CO2 of the stack is 5040 kg per
t of tapped metal (5180 per t of product; 2790 fossil and 2390 biogenic), a third below SRC-1's
single value of 7500 kg/t (fossil and biogenic, Table 8.18 note 4), which SRC-1 says (p. 830) is
not representative of the industry. The model burns only the carbon its charge carries, at the
middle of SRC-1 Table 8.7's ranges; the upper ends (1.5 t of reducing agent, 2.0 t of woodchips)
would carry about 6.6 t CO2/t; the source gives the figure without its charge. For the fossil part, SRC-2 quotes the IPCC factor of 5.0 t CO2 per t
MG-Si (all carbon counted fossil); the model's 2.79 t fossil per t is lower by the biogenic carbon
it chose (D-004). The IPCC chapter itself could not be downloaded (the IPCC site refused, as for
iron-steel-1) and is not cited as read.

## D-011 Preliminary gate-to-gate LCI and allocation (2026-12-03)

**Decided.** `lca/lca.yaml`, functional unit 1 kg of refined silicon lump (S22), boundary key
cradle-to-gate so that the purchased inputs stay gaps or links. Written from the flowsheet by
`cheme assess lca --write`. Per kg of product (unallocated): quartz 2.53 kg, coal 0.89, charcoal
0.31, woodchips 1.44, electrode 0.103, oxygen 0.019 kg, electricity 11.90 kWh, cooling water 1.52
kWh; microsilica 0.354 kg (co-product), slag 0.046 kg, CO2 5.18 kg (46 % biogenic), SO2 13.8 g,
dust 0.53 g; estimates: NOx 11.5 g (SRC-1 Table 8.18 midpoint), VOC 0.13 g, diffuse building dust
0.4 g (SRC-1 Table 8.12 note 4).
**Links in the Atlas LCI** (lca/mappings.yaml): electricity to the shared high-voltage entry (the
grid of an undecided country: a placeholder; a real smelter's contracted supply, often hydropower in
Norway, changes the result most); oxygen to asu-1's GOX; cooling water to the shared cooling-water
service; the slag to the shared inert-waste landfill (a treatment, ADR 0042: an output never links
to a supply). **Gaps** (no library or shared entry): quartz, coal, charcoal (its kiln methane can be
large), woodchips, electrode; the stack's silica and soot dust and the PM and VOC estimates (no
particle size, no CAS); CO is not a flow (all burnt). Declared exclusions: PAH, PCDD/F and Hg
(SRC-1's short surveys at two plants), the CO slip, filter bypass events. Cut-offs: quartz fines
and handling losses, furnace lining and refractories, ladle preheating fuel, the cooling circuit's
water (inside the service).
**Carbon.** One carbon pool (all carbon leaves through one stack): coal and electrode fossil,
charcoal and woodchips biogenic (`carbon_accounting.content`); core's trace splits the stack CO2
into fossil and biogenic (46.1 %). Balance (`cheme assess lca --balance`): mass, every element and
carbon by origin closed.
**Allocation.** The microsilica is a co-product (sold to concrete and refractories, SRC-1 Table
8.26). The library hierarchy (docs/system-model.md section 2) has no physical relationship between
the metal and its yield-loss fume (no fuel, no exergy without a property package), so the WBCSD
rule decides: silicon metal at 3962 USD/t (179.69 US cents per lb, 2023, SRC-4) against
microsilica at an ASSUMED 400 USD/t gives a price ratio of 9.9, above 5: economic allocation,
written as shares (silicon 0.9655, microsilica 0.0345). Recorded as `allocation.deviation` because
the microsilica price is ASSUMED (no authoritative open price; supplier pages suggest roughly
150-800 USD/t, uncited and also ASSUMED); the ratio stays above 5 for prices up to about 790 USD/t,
most but not all of that range, and the share itself depends on the price. Mass allocation would
give the microsilica 26 %.
**Price search (2026-12-03), no open citable microsilica price found; the 400 USD/t stays
ASSUMED.** Sources tried: USGS Mineral Commodity Summaries 2025 and 2026, Silicon (SRC-4; prices
only ferrosilicon and silicon metal); USGS Minerals Yearbook, Silicon 2004 (names silica fume as a
by-product of silicon furnaces and its addition to the EPA procurement guideline for cement and
concrete; no price in the parts seen); USGS Mineral Commodity Summaries 2025, Sand and gravel
(industrial) (prices industrial sand, not silica fume); EPD International EPD-IES-0005963, silica
fume (product page states no price or allocation factor); EPD Australasia draft guidance on the
allocation of supplementary cementitious materials v0.3, 2025-12-12 (per its search excerpt it asks
for economic allocation between silicon metal, ferrosilicon and silica fume on market prices
averaged over at least 3 years; it is a draft and its text could not be extracted here, so no
figure was taken); a 2024 Journal of Sustainable Metallurgy LCA of metallurgical silicon
(doi:10.1007/s40831-024-00941-z, behind a login redirect, not read) and an NREL report
(docs/fy25osti/89464, not reachable). Not tried: trade unit values (US ITC DataWeb, UN Comtrade)
for HS 2811.22, which lumps silica fume with precipitated and pyrogenic silica and so would not
price microsilica alone. Leads for a later pass: the EPD Australasia guidance once final, and the
Journal of Sustainable Metallurgy paper's allocation inputs.
**Result** (packaged screening factors, a partial footprint): 2.69 kg CO2-eq per kg after
allocation, which is the furnace's direct fossil CO2 only; the Atlas build adds the linked
electricity, oxygen, cooling water and landfill. It is not a carbon footprint (the gaps above).

## D-012 Hazards (2026-12-03)

At the concept stage, for the next stage's HAZOP; nothing here is a safeguard design.
- **Carbon monoxide.** The process gas under the hood and in the charge is mostly CO before it
  burns (SRC-3); CO is extremely flammable, toxic if inhaled, may damage the unborn child and
  damages organs on repeated exposure (H220, H331, H360D, H372; SRC-7). Exposure at the charge top
  during stoking and charging, at the electrode floors and at the taphole; a loss of hood draught
  or of the air supply leaves CO unburnt. Next stage: CO detection at the furnace floors, hood
  draught monitoring and a trip of the furnace power on loss of the off-gas fans.
- **Liquid silicon and slag.** Tapping at about 1600 C (SRC-2), ladles, refining and casting:
  burns and splashes, ladle or taphole breakouts, and steam explosions when molten metal meets
  water (wet moulds, leaks of the water-cooled electrode holders, hood or charging tubes into the
  furnace). Next stage: leak detection on the cooling circuits, dry moulds and tools.
- **Electrical.** The furnace transformers drive secondary currents of the order of 100 kA at low
  voltage through the electrodes (ASSUMED order of magnitude for 35 MW): arc flash, electrical
  burns, strong magnetic fields, and electrode slipping and breaks. Next stage: isolation and
  earthing of the secondary circuit, electrode slipping procedures.
- **Silica dust.** Crushing and handling quartz makes respirable crystalline silica, a known
  occupational lung hazard regulated as a carcinogen in the EU workplace rules; the microsilica is
  amorphous and sub-micron, still a respirable dust in handling and densification. Silicon fines
  from crushing are combustible (silicon powder is notified H228 by some suppliers, SRC-7). Next
  stage: dust extraction at the crushers and conveyors, enclosed microsilica handling.
- **Self-heating and fire.** Charcoal, high-volatile coal and woodchips can self-ignite in storage
  (SRC-1 section 8.1.2.2); the bag filter can be damaged by hot gas at furnace irregularities
  (SRC-1: the reason for bypasses), so the off-gas temperature before it needs control (E101).
- **Oxygen.** Oxygen-enriched gas in the ladle: oxygen service cleanliness of the supply line.

## D-013 Open-literature cross-check of the reductant mix; base case kept (2026-12-11)

**Context.** The reductant mix is one of the inventory's key assumptions: it sets the coal, the
biogenic share of the stack CO2 and so the fossil CO2 that dominates the direct climate result
(D-004, D-010, D-011). SRC-8, an open-access LCA from the same research group as SRC-2, publishes a
full inventory of the carbothermic route (its Table 1, column C, per t MG-Si). It is a process
simulation with literature emission factors, not plant data, so it is a second model to compare
with, not a measurement.

**Comparison** (model per t of product, from D-011 and scripts/balance.py; SRC-8 per t MG-Si):

| | model base case | SRC-8 | reading |
|---|---|---|---|
| coal | 0.89 t | 1.72 t hard coal | about twice the model's |
| charcoal | 0.31 t (ASSUMED) | none listed | SRC-8 carries no charcoal |
| woodchips | 1.44 t fresh, 45 % water (ASSUMED) | 0.49 t (moisture not stated) | about a third of the model's as received |
| limestone | none | 0.08 t CaCO3 | not in the model's charge |
| electricity | 11.90 MWh (furnace 11.4 per t tapped) | 13.52 MWh | at and slightly above the top of SRC-2's 11-13 MWh/t; above SRC-1's 10 800-12 000 kWh/t |
| microsilica | 0.354 t | 0.27 t | less fume, which implies a higher silicon yield (about 0.9) than the model's ASSUMED 0.86 (D-005) |
| CO2 to air | 2.79 t fossil, 2.39 t biogenic | 5.86 t, with 0.89 t biogenic listed apart | fossil about twice the model's |

SRC-8's inventory is fossil-heavy: its biogenic CO2 is a small part of the stack CO2, although its
text describes a European feed of about 35 % biocarbon (65 % coal, 35 % woodchips); the basis of
that 35 % (mass, fixed carbon or carbon) is not stated, and the table lists no electrode, so the
two cannot be reconciled from the paper alone.

**Sensitivity run (not committed as a case).** The model was rerun on a mix close to SRC-8's in a
scratch copy of this folder, with the pinned core (cheme-as-code at e4d2e8dc, extra cantera):
spec `charcoal` 0.0 and spec `woodchips` 0.49 (t per t of tapped metal, the model's fresh
woodchips), everything else unchanged; `cheme process propagate --fill` and `cheme run
scripts/balance.py` were run in turn until the two script-set targets stopped moving (`coverage`
1.76740, `hood-air` 55.420). The script's output: coal 1410 kg per t of tapped metal (from 865),
biogenic share of the carbon in 0.105 (from 0.461), stack CO2 4805 kg per t of product of which
4300 fossil and 504 biogenic (base case 2789 fossil, 2389 biogenic), SO2 22.5 kg per t tapped
(above SRC-1 Table 8.18's 12-18, from the coal's ASSUMED sulfur), microsilica and yield unchanged
(345 kg/t tapped, 0.86). The ladle conversions are set by hand for the base case (L-4) and were
not re-tuned, so the variant's product has Al 0.246 and Ca 0.027 wt% instead of the targets; this
does not change the carbon balance. With the same mix the model's fossil CO2 is 4.30 t against
SRC-8's 5.86 t per t: the mix explains most of the gap between the base case and SRC-8, and the
rest sits in what the two models do differently (SRC-8's coal, 1.72 t against the variant's
1.41 t per t of tapped metal; its reductant analyses, which the table does not give; and which
carbon its 5.86 t counts, which the paper does not break down). The variant's woodchips are below
SRC-1 Table 8.7's 1000-2000 kg/t: it is a sensitivity on SRC-8's feed, not a BREF-range case.

**Decided.** The base case stays as it is: its reductant amounts sit inside SRC-1 Table 8.7's
ranges (BREF, from European plant data), and the use of charcoal and woodchips varies widely from
plant to plant. **The reductant split is plant-specific**: a plant that runs on coal with few
woodchips has about 1.5 times the base case's fossil CO2 by this model (4.30 against 2.79 t per t
of product), and SRC-8's inventory sits higher still. Anyone using this dataset for a specific
plant or region must replace the mix (specs `charcoal`, `woodchips`; the coal follows from
`coverage`). The electricity and the microsilica of SRC-8 are recorded as cross-checks; the base
case's 11.4 MWh/t furnace electricity and yield 0.86 are not changed (D-005, D-008), but SRC-8
points to the upper end of the electricity range and a somewhat higher yield.
**Rejected.**
- Swapping the base case to SRC-8's numbers: they are a simulation for one assumed feed, not plant
  data, and their electricity lies outside SRC-1's range.
- Committing the fossil-heavy mix as a second flowsheet case now: it needs its own case values for
  the hood air and the coverage, the hand-set ladle conversions re-tuned and its own case dataset
  (library ADR 0034); left as an open input.

## Method and dependency table

| step | status | basis |
|---|---|---|
| raw materials, coal by carbon coverage, charcoal, woodchips, electrode per t | done in cheme (design specifications) | D-004, D-005, core ADR 0070 |
| furnace R101, hood R102, ladle R201 | done in cheme (conversion steps), conversions ASSUMED or set by hand | D-005 to D-007, L-3, L-4 |
| tapping X101, filter F101, skimming X201 | done in cheme (component separators) | D-005 to D-007 |
| hood air, energy streams, S17 temperature | script (scripts/balance.py), iterated with propagate | D-008, L-1 |
| LCI | done in cheme (`cheme assess lca --write`) | D-011 |

## Core features used (core 1.13.0)

- `phase: solid` components; integer lump formulas for the fuel volatiles; conversion steps with
  several reactions on one inlet (`reactor: conversion`); component separators (`recovery:`).
- Eight design specifications (`specs:`): a flow target, mole-basis component ratios within a
  stream (the carbon coverage), mass ratios to the tapped metal, a mole fraction target.
- `cheme assess lca` with `carbon_accounting.content` and the pool trace (fossil and biogenic CO2
  from one stack), emission estimates, exclusions and cut-offs, allocation by shares.

## Core limits hit (each a candidate core issue)

- **L-1: no energy model for solids, melts and fuel lumps.** No property package covers quartz,
  liquid silicon, slags, coal, charcoal or wood (`cheme process props --coverage`); conversion
  steps get duties from ideal-gas data only (core ADR 0059). The furnace, hood, ladle and casting
  heats are scripts/balance.py on the NASA data. Commented on core#9 (the solids row).
- **L-2: component basis.** No Ti, P, B, C or O in the metal; ash alkalis and MgO as CaO;
  microsilica as quartz enthalpy; no entrained metal in the slag; the charcoal's heating value 5 %
  below its correlation (D-004).
- **L-3: no electric smelting furnace.** `cheme process furnace` gives an energy basis for lime
  calcination only and refuses other solid reactions; a submerged-arc furnace for carbothermic
  reductions (Si, FeSi, SiC as in silicon-carbide-1, ferroalloys) has neither an energy closure
  nor a specific-energy fallback in core. The electricity is a labelled specific-energy basis
  (SRC-1 Table 8.7) and the closure a script. Opened as core#424.
- **L-4: a spec cannot vary a conversion.** The ladle's Al and Ca oxidation are set by hand to the
  product's targets. Commented on core#401.
- **L-5: no spec on an energy target.** The hood air is a ratio target iterated with the script
  (as iron-steel-1's stove gas). Commented on core#409.
- **L-6: lumped fuels by integer formulas.** VOLC and VOLW need integer atom counts and get their
  formation enthalpy from a script; commented on core#413.
- Block extents: `cheme process streams` fits the SAF block (R101, X101, R102) with a different but
  non-negative set of extents (the combustion of the unused carbon CBX is a combination of RSIO,
  SIOX and COX); every step balances. Related to core#422, noted there.

## Open inputs

- Furnace size and count, the plant's actual reductant mix and its analyses (coal, charcoal,
  woodchips, quartz), the yield and carbon loss of a real furnace, electrode type (prebaked,
  graphite or combined Soderberg) and its composition.
- Microsilica price (allocation; open sources searched without result, D-011), refining slag
  amount and its metal content, refining gas use.
- Energy recovery as a variant (D-001), with its electricity co-product.
- A fossil-heavy reductant mix as a committed flowsheet case with its own dataset (D-013: the
  sensitivity run on SRC-8's feed gave 4.30 t fossil CO2 per t of product; SRC-8 reports 5.86 t),
  and a second yield near 0.9 to match SRC-8's lower microsilica.
- Emission data: CO slip, NOx of the specific furnace, PAH and metals.

## Consumers (2026-12-03)

A search of `processes/*/lca/mappings.yaml` and `lci/mappings.yaml` finds one plant that consumes
silicon metal: `methylchlorosilanes-1` (feed:SIF, 0.276 kg per kg of Me2SiCl2), which had left it as
a gap. It is linked in this change to product:MGSI at its Si content (`content: {component: SI,
fraction: 0.992705}`, ADR 0043), because its flowsheet counts pure Si; its lca.yaml, process.yaml,
README, DESIGN.md (D-012 amendment) and flowsheet title are updated and its LCA regenerated
(`cheme assess lca --check` current). `iron-steel-1`'s ferroalloys are ferrosilicon and other
alloys, a different product, and stay its gap.
