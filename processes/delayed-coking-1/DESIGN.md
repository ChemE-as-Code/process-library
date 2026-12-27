# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Delayed coking of vacuum residue to coker gas, naphtha, gas oils and green petroleum coke, a Tier 2
entry of the library. Concept stage: design basis, balanced BFD/PFD solved by core as a year average
of the coke drum cycle, a heater and process energy balance, equipment, line and instrument lists and a
preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Issue: process-library#1501. Templates: `fcc-1` (surrogate lumps, lumped yield reaction, energy
allocation of refinery products, exported steam) and `refinery-distillation-1` (the feed, the fired
heater). Requires cheme-as-code 1.17 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work (2026-12-24).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Barthe, P., Chaugny, M., Roudier, S., Delgado Sancho, L. (2015) BAT Reference Document for the Refining of Mineral Oil and Gas (REF BREF), EUR 27140 EN, doi 10.2791/010758 | section 2.7 p. 59 (drums at 440 to 450 degC and 1.5 to 7.0 barg; steaming, water quench, high-pressure water cutting with the water settled and reused; 25 to 30 % coke and 65 to 75 % light products; the same section also gives 0.13 t of coke per t of feed, which conflicts); Table 3.44 p. 173, delayed coking per t: fuel 800 to 1200 MJ, electricity 20 to 30 kWh including the decoking pump, steam consumed 50 to 60 kg and produced 50 to 125 kg, cooling water 6 to 10 m3 at 17 K; p. 174 waste water about 140 l/t for coking; section 4.7.1 p. 323 investment basis 1 Mt/yr | read (copy hosted by INERIS); EU publication, facts only | D-001, D-002, D-004, D-006, D-010 |
| SRC-2 | Volk, M., Wisecarver, K. D., Sheppard, C. M. (2002) Fundamentals of Delayed Coking, final report, University of Tulsa, US DOE award DE-FG26-99BC15182, OSTI 807578 | Table 30 p. 116 (linear correlations of coke, gas, liquid, gasoline to 430 degF, diesel 430 to 650 degF and gas oil with micro carbon residue 16 to 29 wt%, 900 to 950 degF, 6 to 40 psig, liquid space velocity; no recycle); pp. 120-121 (scale-up factors to pilot and commercial yields); p. 122 (the Gary correlations assume drums at 35 to 45 psig; Table 33, their error against four refineries); p. 123 (a drop of about 100 degF across the drum is reasonable; Table 34, liquid yields of four refineries against these correlations) | read; US government report, facts only | D-004, D-006 |
| SRC-3 | Jechura, J. (2019) Delayed Coking, CBEN 409 course notes, Colorado School of Mines | slide 14 (worked example of the Gary et al. correlations: gas 7.8 + 0.144 CCR, naphtha 11.29 + 0.343 CCR, coke 1.6 CCR in wt%; sulfur split gas 30, naphthas 5, gas oils 35, coke 30 %; sulfur-free gas composition); slide 15 (reported yields of 1050 degF+ residues at 15 psig by carbon residue, conventional and ConocoPhillips process; the slide cites Hughes, Wohlgenant and Doerksen in Meyers' Handbook of Petroleum Refining Processes, 3rd ed., 2004, not read here); slide 21 (furnace outlet about 925 degF, steam in the coil, drums in pairs); slide 24 (cycle times); slide 28 (cutting water 4000 psig); slide 30 (green coke moisture 6 to 14 %) | read; (c) Jechura, no open licence, facts only | D-004, D-006, D-010 |
| SRC-4 | Abella, J. P., Motazedi, K., Bergerson, J. A. (2015) PRELIM v1.0 documentation, University of Calgary | Table 4 with notes (delayed coker, after Gary et al.: 148 MJ/bbl of fuel; 30 kWh per t of coke for decoking and 0.5 kWh per bbl of coker liquids; 5 lb of stripping steam per bbl of gas oil); Table 5 (fuel 114 to 178 MJ/bbl, electricity 4.32 to 13.0 MJ/bbl); Table 8 (coker gas oil 934 kg/m3 and 11.0 wt% H, coker naphtha 12.0 wt% H) | read; open documentation, facts only | D-004, D-006, D-010 |
| SRC-5 | Al-Haj Ibrahim, H. (2006) J. King Saud Univ. Eng. Sci. 18(2), 261-270 | Table 1: a green sponge coke with 3.85 wt% H, 3.85 S, 1.74 N | read, facts only | D-005 |
| SRC-6 | TotalEnergies, crude oil data sheet Johan Sverdrup (assay of 1 April 2021) | residue above 565 degC: 1033 kg/m3, 1.84 wt% S, 0.58 wt% N, Conradson carbon 19.0 wt%, C7 asphaltenes 9.8 wt%, Ni 19 and V 59 mg/kg | read; manufacturer literature, facts only | D-003, D-004 |
| SRC-7 | Yun et al. (2026) IntechOpen chapter, doi 10.5772/intechopen.1016876 | a non-calcined petroleum coke: 3.82 wt% H, gross calorific value 8549 kcal/kg | read; open access, facts only | D-005 |
| SRC-8 | `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell, MIT) | property data and correlations of the surrogates, the Dadgostar-Shaw liquid heat capacity, IAPWS-IF97 | queried; single values with the package named (library ADR 0037) | materials, reactions, scripts |
| SRC-9 | Chen, K., Wang, Z., Liu, H., Guo, A. (2012) Study on thermal performance of heavy oils by using differential scanning calorimetry, Fuel Processing Technology 99, 82-89, doi 10.1016/j.fuproc.2012.02.004 | enthalpies of the endothermic pyrolysis of Daqing, Karamay, Liaohe and Venezuelan vacuum residue 1070, 570, 489 and 393 J/g, of vaporisation 188, 181, 161 and 128 J/g | **abstract only read**; facts only | D-007 |
| SRC-10 | US EPA, AP-42, section 1.4 Natural Gas Combustion | Tables 1.4-1 and 1.4-2: NOx 140 (large units, low-NOx burners), CO 84, total PM 7.6, SO2 0.6 lb per million scf at 1020 Btu/scf; note c: all PM below 1 um | read; US government, facts only | D-009 |
| SRC-11 | IPCC (2006) Guidelines, Vol. 2, ch. 1 Table 1.2, ch. 2 Table 2.2 | net calorific values; CH4 and N2O of natural gas firing | as the library's refining entries cite them; not re-read | D-009 |

## D-001 Route and boundary (2026-12-24)

Decided: delayed coking as SRC-1 section 2.7 describes it, for fuel-grade green coke: charge pump and
pumparound preheat, fired heater with velocity steam, a pair of coke drums, steam-out, water quench
and hydraulic decoking with recirculated cutting water, main fractionator with two gas oil draws,
overhead receiver, wet gas compressor, absorber and debutaniser. Boundary: from the residue at the
charge pump to the products at rundown, the green coke drained on the pad, the flue gas at the stack,
the sour water to the stripper and the exported steam.

Rejected for this entry: fluid coking and flexicoking (other reactors, coke burnt or gasified),
needle coke (other feeds and severity) and calcining (a separate process with its own kiln). Outside
the boundary: amine treating of the coker gas, hydrotreating of the naphtha and gas oils, the sour
water stripper, coke crushing and loading.

## D-002 Capacity and operating hours (2026-12-24)

125 t/h of residue, 1.0 Mt/a in 8000 h, ASSUMED: the size SRC-1 (section 4.7.1) takes as the basis of
its coker investment. Most of the LCI does not depend on it; the decoking power per t does (D-006).
The feed arrives at 180 degC, the rundown temperature in refinery-distillation-1.

## D-003 Feed: the library's vacuum residue on four surrogate lumps (2026-12-24)

The feed is the vacuum residue of refinery-distillation-1, on that entry's four defined lumps in its
proportions, so the link between the two carries one material: n-tetratetracontane, benzo[ghi]perylene,
a dinaphthothiophene and dibenz[a,h]acridine (process/materials.yaml). Its 10 mg/kg of salt is left
out. It carries 87.08 wt% C, 10.50 H, 1.84 S and 0.58 N, with sulfur and nitrogen of the assay
(SRC-6). The assay's Conradson carbon, 19.0 wt%, is used as the micro carbon residue of the yield
correlation (the two tests agree closely). The metals (78 mg/kg of Ni and V) are not carried; in
practice they stay in the coke, about 0.03 wt%.

## D-004 Yields and product lumps (2026-12-24)

The yields are SRC-2's correlations at 19.0 wt% carbon residue, 925 degF and 25 psig, with the
report's own scale-up factors to commercial drums (scripts/yields.py). They were chosen because they
are open, state their ranges (this point lies inside all of them), depend on temperature and pressure,
and split the liquid. Yields in wt%, against the other open figures:

| | this entry (SRC-2) | Gary et al. (SRC-3, at 19 % CCR) | reported at 15.4 and 23.0 % CCR (SRC-3 slide 15) | SRC-1 |
|---|---|---|---|---|
| green coke | 25.2 | 30.4 | 23.2 and 30.8 | 25 to 30 |
| gas (C4 and lighter, H2S) | 9.0 | 10.5 | 6.9 and 9.6 | |
| naphtha | 16.3 | 17.8 | | |
| gas oils | 49.5 (18.7 light, 30.8 heavy) | 41.3 | | |
| gas and liquids together | 74.8 | 69.6 | | 65 to 75 |
| liquids alone (C5+) | 65.8 | 59.1 | 69.9 and 59.5 | |

The coke lies at the low end of the BREF's range and 5 points below the Gary correlation: SRC-2's
correlations are for no recycle at low pressure, both of which lower the coke, and the Gary form does
not know pressure or recycle. Linear interpolation of the reported yields gives about 26.8 % coke. The
BREF's 0.13 t/t in the same section fits neither its own range nor the others and is not used.

**Liquid yield against open references.** One basis for every figure: wt% of the fresh vacuum residue
(recycle not counted as feed) at 19.0 wt% carbon residue; liquid is all C5+ product, that is naphtha
plus light and heavy gas oil, without C4 and lighter, H2S and coke, before any hydrotreating. This
entry gives 16.3 + 18.7 + 30.8 = **65.8 wt%**. The best match is SRC-3 slide 15: residues cut at
1050 degF (565 degC), the same cut as the assay's residue (SRC-6), with C4 and lighter reported apart.
Its cuts above C4 are added up here, and the residues at 15.43 and 22.96 % carbon residue, which
bracket the feed, are interpolated linearly to 19.0 %. The liquid values are printed by scripts/yields.py.

| reference | pressure, psig | C5+ liquid, wt% | this entry (25 psig) less reference | this entry's correlation at the reference's pressure | difference at equal pressure |
|---|---|---|---|---|---|
| SRC-3 slide 15, conventional coking (69.9 and 59.5) | 15 | 65.0 | +0.9 | 68.3 | +3.4 |
| SRC-3 slide 15, ConocoPhillips process (71.6 and 60.6) | 15 | 66.4 | -0.6 | 68.3 | +1.9 |
| Gary et al. at 19 % (SRC-3 slide 14) | 35 to 45 (SRC-2 p. 122) | 59.1 | +6.8 | 63.3 to 60.8 | +4.2 to +1.7 |

As designed, the liquid yield agrees with the reported yields within 1 point. Part of that agreement
is chance: the reported units run at 15 psig, and SRC-2 gives 2.5 points more liquid there than at
25 psig. At equal pressure this entry is 2 to 3 points high, for these reasons:

- **Recycle.** SRC-2's experiments had none. Recycling heavy gas oil turns part of it into coke and
  gas. The slide does not state the recycle, so its share of the gap is likely but not shown.
- **Temperature.** The slide does not give it; in SRC-2, 25 degF at the heater outlet moves the liquid
  by 1.0 point.
- **Feeds and interpolation.** The two reported residues are different crudes, and carbon residue is
  the only feed property used; a straight line between them is an ASSUMPTION.
- **Scatter of the correlation.** For four refinery cokers SRC-2 (Table 34) finds predicted less actual
  liquid of +1.3, -1.9, -0.1 and +2.7 points. The report names a unit's 20 % recycle as the likely reason
  for its largest difference. This is not an independent check, since the scale-up factors were fitted
  to data that include commercial units.

The Gary correlation is 6.8 points lower. According to SRC-2 it was made for drums at 35 to 45 psig,
which explains 2.5 to 5.0 of these points (45 psig is just outside SRC-2's 6 to 40 psig). The rest is
not resolved; it lies well inside the error of a form that knows only the carbon residue, which for the
same four refineries misses the liquid by up to 16 points (SRC-2 Table 33). The
BREF's 65 to 75 % "light products" is not used here, as it does not say whether gas is included; it is
compared with gas and liquids together above. The 65.8 % is therefore kept, as a **once-through figure
that is probably 2 to 3 points high for a real unit with recycle**; the difference would go mostly
to coke.

**Once-through** (no heavy recycle) is ASSUMED because the correlation has none; real units recycle a
few per cent up to about 20 %, which makes more coke and less heavy gas oil and needs more heater duty.

The slate is put on surrogate lumps by one reaction, COK (process/reactions.yaml), balanced in C, H, S
and N by construction:

- sulfur: 30 % to H2S, 5 % to the naphtha, 35 % to the gas oils (the same wt% in both), 30 % to the
  coke, the split of SRC-3's example;
- gas: SRC-3's sulfur-free composition without its 0.2 % CO2 (the feed has no oxygen), plus H2S;
- nitrogen: 75 % to the coke, 25 % to the heavy gas oil, ASSUMED, which gives the coke 1.7 wt% N (SRC-5: 1.74);
- naphtha 13.5 wt% H with 40 % 1-octene, light gas oil 11.5 wt% H, both ASSUMED; the heavy gas oil
  closes the hydrogen balance at 10.8 wt%, and the gas oils together carry 11.06 wt% (SRC-4: 11.0).
  SRC-4's 12.0 wt% H for the naphtha is not used: it would mean a mostly aromatic naphtha.

The conversion is 1.0 on the sulfur lump, which the rounded coefficients use up first. Rejected: a
kinetic model of the drum (core has none, L-2; open constants are for other feeds).

## D-005 Green coke (2026-12-24)

The coke is a hydrocarbon matrix of pseudo-formula C2H with bound sulfur and nitrogen carried as S and
N: 92.2 wt% C, 3.9 H, 2.2 S, 1.7 N, dry. The matrix gives the 3.85 wt% H of SRC-5 without fitting. Its
formation enthalpy, -2716 kJ/kmol of C2H, follows from a net calorific value of 34.95 MJ/kg (SRC-7,
gross 35.79 less the water of 3.85 wt% H). The residual volatile matter of green coke is inside the
matrix, not a separate component. Coke grade (sponge or shot) and metals are not modelled.

## D-006 Drum cycle and its averaging, steam and water (2026-12-24)

**Cycle.** One drum pair. A drum fills for 18 h (SRC-3: the usual design; many units run 16 h or less)
while the other is decoked in the same 18 h; so a drum's full cycle is 36 h, and in 8000 h 444 drums of
about 568 t of coke (dry) are cut. A decoking sequence inside SRC-3's ranges, ASSUMED: steam-out 1.5 h,
quench 5 h, vent and drain 1 h, unheading 1 h, boring and cutting 2.5 h, reheading and test 2 h,
warm-up with vapour 5 h.

**Averaging.** Feed, heater, fractionator and gas plant see a nearly constant load, so their streams
are read as continuous. Everything a drum does in batches is averaged over the 18 h between two drums:
steam-out steam, quench steam, blowdown condensate, cutting power, make-up water, coke discharge. For
an LCI per kg this is exact, for equipment sizes it is not: the quench raises about 19 t/h of steam
on average over its 5 h against 5.2 t/h in the flowsheet, and the jet pump takes about 2.9 MW while
cutting against 0.40 MW. The dips and upsets of a drum switch are not shown.

**Conditions.** Drum 25 psig (1.7 barg), overhead 100 degF below the heater outlet (440.6 degC), inside
SRC-1's 440 to 450 degC and 1.5 to 7.0 barg. The coke bed is taken at the overhead temperature.

**Steam.** 55 kg/t in all, the midpoint of SRC-1's 50 to 60 kg/t, so this figure is an input, not a
check: velocity steam 10 (ASSUMED), light gas oil stripping 7.6 (SRC-4's 5 lb/bbl), the rest, 37.4, for
steam-out. All of it is taken to the fractionator and the sour water (in practice the last part of
the steam-out goes to the blowdown).

**Water.** The drum stays at 200 kPa(a) during the whole quench (S12, ASSUMED), where water boils at
393.36 K (120.2 degC, IAPWS). The coke's heat above that temperature, and 15 % more for the drum steel
(ASSUMED), evaporates 41.6 kg/t of quench water, condensed in the blowdown condenser; 28.0 kg/t stays in
the drained coke at 10 wt% of the wet coke (SRC-3: 6 to 14 %) and evaporates later. The make-up is their
sum, 70 kg/t; the cutting water is settled and reused. The blowdown condensate goes to the sour water.
Units that reuse it for the quench need less make-up.

**End of the quench** (corrected 2026-12-27, review of #1501). The quench first ended at 100 degC, the
boiling point at 1 atm, while its steam left at 200 kPa(a): at that pressure water no longer evaporates
below 120 degC. scripts/balance.py now takes the saturation temperature at the pressure of S12 and stops
if S12 is colder than that, so the two cannot drift apart. The change per t of residue: quench steam
43.6 to 41.6 kg, make-up water 71.7 to 69.6 kg, sour water 98.6 to 96.6 kg, heater duty 1046.0 to
1045.3 MJ (less heat stored in the steel) with fuel and its CO2 0.07 % lower; the blowdown condenser
E-301 goes from 3.79 to 3.61 MW.

Rejected: a depressurisation step from 200 kPa(a) to the atmosphere as its own stream. Cooling the coke
and the steel from 120 to 100 degC by flashing would raise about 2 kg/t of steam, and more would come
from the water standing in the drum. It would leave in the "vent and drain" hour through the drum vent,
whose pressure and route are not set (D-009, exclusion `drum-vents-and-opening`). The heat below
120 degC is therefore counted in Q5, to the cutting water and its pit.

**Cutting pump.** 250 m3/h (ASSUMED) at 4000 psig (SRC-3) for 2.5 h of each 18 h: 3.2 kWh/t of feed.
SRC-4 gives 30 kWh per t of coke, 7.6 kWh/t of feed, more than twice as much (D-010).

## D-007 Heater duty, fuel and other duties (2026-12-24)

**Heater.** scripts/balance.py, per t of residue:

| | MJ/t |
|---|---|
| residue as liquid from 290 to 440.6 degC (Dadgostar-Shaw heat capacity, SRC-8) | 420 |
| reaction, 441 kJ/kg: mean of 393 and 489 J/g (SRC-9) | 441 |
| vaporisation, 144.5 kJ/kg: mean of 128 and 161 J/g (SRC-9) | 144 |
| velocity steam | 5 |
| heat stored in the drum steel and given to the quench | 14 |
| drum and transfer line losses, 2 % of the duty (ASSUMED) | 21 |
| **heater duty** | **1045** |

The heater supplies all of it, as the drums are not heated: the oil leaves at 496 degC and cools in the
drum while it cracks. That fixes the drum temperature as the end state, and implies that about 0.8 of
the reaction and vaporisation heat is already taken up in the coil and transfer line.

SRC-9 measured four residues; the two heaviest are the nearest to a coker feed, but none is this one,
and only the abstract was read. The enthalpy is ASSUMED to transfer. This is the weakest number of the
energy balance: the two values alone move the fuel by about +/- 70 MJ/t, and the paraffinic Daqing
residue (1070 J/g) would put it near 1900 MJ/t. Rejected: the formation enthalpies of the surrogates, which
make coking exothermic (about -340 kJ/kg), because a small error in the calorific values of coke and
residue is larger than the reaction heat (L-4).

**Preheat.** 290 degC from the gas oil pumparounds, ASSUMED. The surplus of the pumparounds raises
steam for export (Q8). Each 10 K more preheat would save about 29 MJ/t of fuel and cost about as much
steam heat.

**Firing.** Natural gas as methane (LHV 50.03 MJ/kg), burnt completely with 2.5 mol-% O2 in the wet
flue gas, flue gas at 200 degC, 2 % casing loss (all ASSUMED, as refinery-distillation-1): efficiency
0.90, 23.2 kg of fuel or 1163 MJ/t, 63.7 kg of CO2/t, all the fuel's carbon. In a refinery this fuel is
mostly the unit's own treated gas (89.5 kg/t made, 23 needed); the entry exports the gas and buys the fuel,
so that no loop through the amine unit outside the boundary is hidden.

**Other duties.** Products as ideal gases less the heat of vaporisation where liquid (thermo, or Riedel
and Watson), ideal flash at the receiver, steam by IAPWS-IF97. Pumps 70 %, compressor 80 % isentropic,
motors 95 %, fans 1 % of the air-cooled duty, 1.5 kWh/t for the small pumps (pumparound, reflux,
product and water pumps; the gas oil rundown pumps are taken out of it, D-008): ASSUMED. The script's
closure from feed to products is 0 kW by construction (Q9 and Q15 close the two columns); it is a check
on the arithmetic, not on the data.

## D-008 Fractionation and gas plant (2026-12-24)

Component splits (`recovery:`), sharp by lump, because the correlation's yields are distillation cuts.
The receiver V-201 (40 degC, 200 kPa(a)) uses the vapour shares of an ideal flash, rounded. The gas
plant splits sharply between C4 and C5: the correlation's gas is C4 and lighter, so no LPG cut is
drawn; a refinery would recover the C3 and C4 (31.7 kg/t, 35 % of the gas). The H2S leaves with the gas
to the amine unit, which is outside. The gas oil side draws and the heat they give up are ASSUMED
temperatures. Overlap between cuts, coke fines in the heavy gas oil and cracking in the column are not
modelled.

**Gas oil rundown pumps.** The draws leave the column at 240 and 250 kPa(a) and the products go to
rundown at 600 kPa(a), so each has a pump between the draw and its cooler: P-201 (light, ahead of
E-202) and P-202 (heavy, ahead of E-203). They discharge at 650 kPa(a), which leaves 50 kPa for the
cooler (ASSUMED). At 750 kg/m3 for both hot gas oils (ASSUMED, from SRC-4's 934 at 15 degC) and the
efficiencies of D-007 they take 5.3 and 8.6 kW of electricity (P5, P6), 0.11 kWh/t together. Their shaft
work leaves through the coolers (Q11, Q12). fcc-1's 1.5 kWh/t for small pumps already covers product
pumps, so P5 and P6 are subtracted from P4 and the total electricity does not change.

The naphtha also leaves the gas plant at a higher pressure (700 kPa(a)) than the receiver's 200. That
pump is inside the lumped step C-301 and its power inside the same 1.5 kWh/t in P4; it is not shown
apart, as the gas plant's own columns, pumps and pressures are not either.

## D-009 LCI: functional unit, allocation and links (2026-12-24)

**Functional unit** 1 kg of green petroleum coke, dry. Coke is the product the library's registry and
its consumers name, though a refinery runs a coker for the liquids; the dataset is unallocated per
hour, so any product can be the reference.

**Allocation** by energy (LHV) over coke, gas, naphtha, light and heavy gas oil and the exported steam
(docs/system-model.md section 2; ADR 0042), IPCC category values as the library's other refining
entries (SRC-11): coke 19.8 %, gas 10.7 %, naphtha 17.5 %, light gas oil 19.4 %, heavy gas oil 32.0 %,
steam 0.5 %. With this entry's own coke value of 34.95 MJ/kg the coke would carry 21.0 %. Allocation by
price would load the coke far less; no open prices were looked up.

**Links.** The residue links refinery-distillation-1. The coke has no `inventory_key`: with one the
build would offer this unit as the Atlas producer of `petroleum-coke` and re-point titanium-dioxide-1
and silicon-carbide-1, whose coke grade and moisture basis need their own review. That is a follow-up,
not part of this entry. The three liquids are new registry slugs without consumers yet; the gas has no key,
as fcc-1 and catalytic-reforming-1 already offer `refinery-fuel-gas`.

**Emissions.** CO2 from the flowsheet. Heater NOx, CO, SO2 and PM from SRC-10, CH4 and N2O from SRC-11.
Declared exclusions, not zeros: drum venting and opening (probably the unit's largest direct release
of hydrocarbons), coke dust, fugitives, sour water contaminants, heater decoking, flare. Antifoam is a
cut-off: no open dose was found.

## D-010 Comparison with open utility data (2026-12-24)

| per t of residue | this entry | SRC-1 Table 3.44 | SRC-4 (at 0.164 t/bbl) |
|---|---|---|---|
| fuel, MJ | 1163 | 800 to 1200 | 900 (694 to 1084) |
| electricity, kWh | 15.8 | 20 to 30 | about 10 (7 to 22) |
| steam used, kg | 55 (chosen) | 50 to 60 | |
| steam raised, kg | 77 | 50 to 125 | |
| cooling water at 17 K, m3 | 4.6 | 6 to 10 | |
| waste water, kg | 97 | about 140 | |

SRC-4's figures are per barrel; the conversion uses the assay's 1033 kg/m3 (our arithmetic), and its
electricity the 30 kWh per t of coke plus 0.5 kWh per bbl of liquids.

- **Fuel** lies in the upper part of the BREF's range: no recycle would lower it, the modest preheat raises it.
- **Electricity is below the BREF**: compressor, charge and cutting pumps, fans and a lump for small
  pumps only. Coke conveying, water settling and recirculation pumps, lighting and buildings are
  missing (cut-off `coke-handling`), and the cutting pump is less than half of SRC-4's figure. The gap is
  at least 4 kWh/t and was not filled with an invented load.
- **Cooling water is below the BREF** because the fractionator overhead and the blowdown are air cooled.
- **Waste water is below the BREF's figure**, which covers coking processes in general; pad drainage and
  coil or drum flushing are not modelled.

## D-011 Line and instrument lists at concept (2026-12-26)

Both lists are filled as far as a flowsheet without P&IDs carries them, so that the first P&ID starts
from numbered lines and named functions.

**Lines** (`piping/line-list.yaml`): 28 lines, one for each of the 26 material streams that run in a pipe
and two for the decoking pump P-301, which the flowsheet shows only by its power (P3). Seven streams have
no line: S6 and S31 are inside the drums and the coil, S9, S11 and S13 are coke and the water in it, S29
and S30 belong to the heater. The quench steam (S12) leaves the flowsheet's step X102 but in the plant the
overhead of the drum, so its line starts at R-101A/B.

**Diameters** are first-pass sizes from ASSUMED velocities: liquid 1.5 m/s, pump suction 0.6, gas 20 below
1000 kPa(a) and 15 above, two-phase 10, transfer line 30, cutting water 5 m/s; ideal-gas density, the
liquid densities of `scripts/line_sizes.py`. The script calculates them and fails when the list differs or
misses a stream. Lines of a batch step are sized for the step, not for the year average: 1.5 h of
steam-out, 5 h of quench (D-006). As D-006 sends all the steam-out steam (about 56 t/h while it runs) to the
fractionator, it sets the vapour and overhead lines: CV-108 is DN1400 and OV-116 DN1200, against DN800
and DN600 without it. A longer steam-out, or its last part to the blowdown, makes them smaller; this has
to be settled before anything is sized from them. The transfer line takes 80 % of the drum vapours as formed
at the heater outlet (from D-007, ASSUMED).

**Instruments** (`control/instrument-list.yaml`): 52 functions that the operating point, the splits, the
drum cycle and the hazards below ask for. Seven of them are marked TRIP candidate: proposals for the HAZOP,
without limit, voting or SIL, so `control/cause-effect.yaml` stays empty.

Left to the P&IDs, because nothing here fixes them yet: pumparound, reflux, quench water, warm-up, utility,
relief, vent and drain lines; valves, insulation, pressure classes and materials; local and vendor
instruments, control loops and settings.

## Hazards noted for later stages

- Opening a drum: hot spots, hot water and steam eruptions and falling coke at unheading; interlocks on the
  switch valve so that a live drum is never opened. The main hazard of the unit.
- Hot residue above its autoignition temperature in the heater and transfer line; coil coking and tube rupture.
- Coker gas with about 4 mol-% H2S, and H2S from the sour water; closed systems and flare relief.
- Foam-over from a drum into the fractionator; thermal fatigue of the drums; coke dust and wet coke fires.

## Method and dependency table

| value | from | depends on |
|---|---|---|
| composition of S1, stoichiometry of COK, coke formation enthalpy | scripts/yields.py (printed, copied by hand; CI re-runs it and compares S1, library ADR 0027) | carbon residue, temperature, pressure, sulfur and nitrogen splits, surrogates |
| every flow and composition but the feeds' | `cheme process propagate --fill` | the stoichiometry, the splits, the air specification |
| S10 and S28 flows, S2, S8, S32 and S33 temperatures, Q1 to Q15, P1 to P6 | scripts/balance.py | the propagated streams and the assumed temperatures |
| the steam share of X102, the splits of V201 | printed by scripts/balance.py, rounded, copied by hand | coke heat above saturation at the pressure of S12, and moisture; the ideal flash |
| nominal diameters of the line list | scripts/line_sizes.py (printed, copied by hand; CI re-runs it and compares) | the streams, the velocities and the batch hours of D-006 |

After a change: yields.py, propagate, balance.py, write its values, propagate, balance.py again,
line_sizes.py.

## Core limits hit

- **L-1: no petroleum fraction in a flowsheet** (core#44): defined surrogates instead.
- **L-2: no coke drum model**, neither kinetics nor the cycle: one lumped yield step and year averages.
  Core's recipe averaging describes a batch train, not a continuous unit with a cyclic drum pair.
- **L-3: no fired heater model** that gives fuel from a duty: scripts/balance.py.
- **L-4: no usable reaction enthalpy from surrogates of heavy cuts** and no enthalpies of heavy liquids
  in core: measured enthalpies and the script.

## Open inputs

- An open commercial yield set for a residue near 19 wt% carbon residue, with recycle ratio.
- The full text of SRC-9, or a pyrolysis enthalpy for this residue.
- Drum vent emissions, decoking pump data, coke handling power, antifoam dose.
- Whether titanium-dioxide-1 and silicon-carbide-1 should take their petroleum coke from here
  (green or calcined, sulfur, moisture).
