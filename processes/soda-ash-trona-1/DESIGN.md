# Design decisions: soda-ash-trona-1

Dense soda ash from mined trona by the monohydrate process. Concept stage, issue
ChemE-as-Code/process-library#1530. Every number below is taken from a source in the register
(with its locator), calculated by `scripts/monohydrate_balance.py`, or marked ASSUMED. Nothing is
copied from the sources: only single facts in our own words. The values of the design case are in
`process/flowsheet.yaml`.

## Source register

All read 2026-12-25, except where the table says otherwise.

| id | source | used for |
|---|---|---|
| SRC-1 | U.S. Geological Survey (2026), *Mineral Commodity Summaries, Soda Ash*, <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-soda-ash.pdf> | p. 2, footnote 5: about 1.8 t of trona per t of soda ash (D-003, D-011) |
| SRC-2 | BCS for the US Department of Energy (2002), *Energy and Environmental Profile of the U.S. Mining Industry*, chapter 3, <https://www.energy.gov/sites/default/files/2013/11/f4/potash_soda_borate.pdf> | p. 3-13: 7.2 MMBtu per short ton for natural and 15.8 for synthetic soda ash (1973 basis), about half of the refining energy in the triple-effect evaporators and a third in calcining; since 1973 gas-fired dryers were replaced by steam-tube units and triple-effect evaporators by mechanical vapour recompression; Table 3-1 (p. 3-14): purchased electricity and production of the potash, soda ash and borate sector, 1992 and 1997; p. 3-17: the calciner's dust is raw soda ash, cyclones and precipitators in series; Tables 3-7 and 3-8 (p. 3-18, 3-19): 110-150 kg of insolubles and 0.5-2 kg of filter aid and carbon per t |
| SRC-3 | US EPA (1993, reformatted 1995), *AP-42, section 8.12 Sodium Carbonate*, <https://www.epa.gov/sites/default/files/2020-09/documents/8.12_sodium_carbonate.pdf> | p. 8.12-1, 8.12-2: the route; Table 8.12-1: controlled total particulate per t of product, rotary ore calciner 0.12 kg (rating B), rotary soda ash dryer 0.25 kg (rating D); Table 8.12-3: 90 kg/t from the uncontrolled calciner; Table 8.12-4: 200 kg CO2/t from the calciner (rating E); the text says the data did not allow factors for CO, NOx and SO2 |
| SRC-4 | US EPA (22 January 2009), *Technical Support Document for the Soda Ash Manufacturing Sector*, <https://www.epa.gov/sites/production/files/2015-03/documents/subpartcc-tsd-sodaash.pdf> | the default factors of the 2006 IPCC Guidelines, Volume 3, as this document quotes them: 0.0974 t CO2 per t of trona, 0.138 t per t of soda ash (the IPCC site refused the download, so the Guidelines themselves were not read); Table 3: coal, natural gas and fuel oil used by the plants |
| SRC-5 | Ciner Resources LP (June 2016), investor presentation, <https://www.mlpassociation.org/wp-content/uploads/2016/06/Ciner-Q1-2016-IR-Presentation.pdf> | PDF p. 8: 4-6 MMBtu per ton for the trona route, 10-14 for the synthetic one; p. 11: ore-to-ash ratio of its Wyoming plant, from 1.80 down to 1.52; soda recovered from the purge ponds. A producer's figures |
| SRC-6 | Texasgulf (1979), US 4,160,812 A, <https://patents.google.com/patent/US4160812A/en> | ore with 90-95 % sodium sesquicarbonate, the rest mostly insolubles; calcination at 150-200 C; liquor of about 30 wt%; carbon treatment; mother liquor with up to 30 % of the fresh liquor's soda; three effects at about 100, 75 and 50 C; purge; it cites a limit of 5000 ppm organic carbon on Na2CO3 (US 3,653,848) |
| SRC-7 | FMC (1976), US 3,975,499 A, <https://patents.google.com/patent/US3975499A/en> | a typical ore analysis (NaCl 0.09, Na2SO4 0.02, iron oxide 0.14, organics 0.30, insolubles 6.70 wt%); examples: calcination at 175 C, a 30 % liquor with 50 ppm carbon after treatment, boiling at 104 C at atmospheric pressure; monohydrate dried to dense ash |
| SRC-8 | FMC (1981), US 4,299,799 A, <https://patents.google.com/patent/US4299799A/en> | dissolver at 85-95 C, clarifier, sludge washed with make-up water in a thickener whose overflow goes to the dissolver, evaporator condensate reused |
| SRC-9 | US 10,059,600 B2 (2018), <https://patents.google.com/patent/US10059600B2/en> | transition from monohydrate to anhydrous salt at about 107 C and 31.4 wt% Na2CO3; crystallizers of about 100 t/h; multiple effect or mechanical vapour recompression |
| SRC-10 | Robie, R. A.; Hemingway, B. S. (1995), *USGS Bulletin 2131*, <https://pubs.usgs.gov/bul/2131/report.pdf> | formation enthalpies at 298.15 K of trona, thermonatrite, sodium carbonate, water, steam, CO2, methane and the ions (the script lists them) |
| SRC-11 | European Commission (2007), LVIC-S BREF, Table 2.1 (Takuji Miyata 1983) | 6.1-7.7 GJ per t for the North American sodium minerals. **Not read here** (the site was not available): taken from the citation in this library's `lci/open/inorganics-gases-fertilisers.yaml` |
| SRC-12 | U.S. Geological Survey, *2016 Minerals Yearbook*, Kenya, <https://pubs.usgs.gov/myb/vol3/2016/myb3-2016-kenya.pdf>, and Botswana, <https://pubs.usgs.gov/myb/vol3/2016/myb3-2016-botswana.pdf> | trona mined from Lake Magadi; soda ash and salt made at Sua Pan (D-012) |
| SRC-13 | US Bureau of Mines, *1988 Minerals Yearbook*, Southern Africa and Soda Ash, University of Wisconsin digital collection, <https://search.library.wisc.edu/digital/AE6B6RIWCWHM6C8S/text/AI65QZVNFZ3ZIE8C> | Sua Pan planned on underground brine and solar ponds (D-012). **Seen only as a search engine's extract**; the page itself did not open |

Looked for and not found: an open inventory of trona mining, a plant's own electricity figure, an
open split of activated carbon and filter aid, open NOx or CO factors for trona calciners.

## Decisions

### D-001 Route and scope

**Chosen: the monohydrate process on dry-mined trona ore** (SRC-3): calcine the ore, dissolve,
take out the insolubles, crystallise Na2CO3.H2O by evaporation, dewater, dehydrate. It gives dense
soda ash directly.

Not covered:

- *The sesquicarbonate process* (dissolve first, crystallise sodium sesquicarbonate by cooling,
  then calcine). Another order of steps and a lighter product.
- *Solution mining.* The feed is a liquor with bicarbonate, not an ore; it has no ore calciner and
  a larger evaporation load.
- *Lake brines* (California, Botswana): carbonation of a brine, another process.

The plant starts at the crushed ore at the gate. Mining, hoisting and crushing are upstream and a
**reported gap** (D-010): no open figure per t of trona was read that separates the mine from the
refinery.

### D-002 Capacity

100 t/h of dense soda ash, 8000 h/a, 0.8 Mt/a. ASSUMED: a round basis of the size of one
crystallizer train (SRC-9), not a real plant. The site is generic and beside the mine.

### D-003 Ore

92.5 wt% trona, the middle of the range of SRC-6. NaCl 0.09 and Na2SO4 0.02 wt% (SRC-7). The rest,
7.39 wt%, is one component INSOL: shale, dolomite and quartz with the iron oxide and the organics,
ASSUMED inert and written as SiO2 only so that the element balances evaluate. This matches
the analysis of SRC-7 (insolubles, iron oxide and organics 7.14 wt%).

Result: 1.596 t of ore per t, inside the producer's 1.52-1.80 (SRC-5) and below the rounded 1.8 of
SRC-1. Insolubles 118 kg/t, inside the 110-150 of SRC-2.

### D-004 Calcination

2 Na2CO3.NaHCO3.2H2O -> 3 Na2CO3 + CO2 + 5 H2O, complete, at 448 K (SRC-7, inside SRC-6's
range), in a direct gas-fired rotary kiln. The off-gas leaves at 473 K, the air ratio is 1.30 and
5 % of the fuel's heat is lost through the shell (all ASSUMED). The natural gas is taken as
methane. The fuel closes the enthalpy balance: 35.8 kg, 1.79 GJ (LHV) per t.

**CO2.** Process CO2 is a component of its own (CO2P), apart from the fuel's (CO2F). It is
0.1384 kg per kg of Na2CO3 formed and 0.0974 kg per kg of trona: the IPCC default factors (SRC-4)
to their last digit. Per kg of *product* it is 0.1437, because 3.75 % of the soda formed is lost.
The fuel adds 0.0981. The sum, 242 kg/t, compares with the 200 kg/t that AP-42 gives for a
calciner at its lowest rating (SRC-3).

**Dust.** 90 kg/t leaves the kiln with the gas (SRC-3, uncontrolled) and is returned from the
cyclones and precipitator; 0.12 kg/t reaches the stack (SRC-3, controlled). Both are counted as
Na2CO3, as SRC-2 describes the dust. NOx, CO, SO2 and organics are not estimated (L-4).

### D-005 Dissolution and insolubles

The dissolver makes a 30 wt% liquor (SRC-6, SRC-7) at 363 K, the middle of SRC-8's range. The
clarifier's underflow has 35 wt% solids and the washed tailings 40 wt% (ASSUMED). The thickener is
one ideal wash stage: it takes the underflow, all evaporator condensate and the make-up water, and
its overflow is the dissolver's weak liquor (SRC-8). 0.4 % of the soda leaves with the
tailings.

The make-up water follows from the balance: 456 kg/t, for the water in the tailings, the purge and
the dryer's vapour. The heat of the hot ash and of dissolution is slightly more than the
section needs; the condensate cooler E-202 (1.8 MW) takes the surplus.

### D-006 Liquor treatment, crystallisation, purge

Activated carbon and filter aid: 1.25 kg/t, the middle of SRC-2's range for the spent material;
the split is unknown. Their effect on the liquor's mass is left out.

The mother liquor is saturated at 31.4 wt% Na2CO3 (SRC-9, at the transition; ASSUMED at the lower
temperatures, since the solubility changes little). It carries 30 % of the fresh liquor's soda
(SRC-6, the upper value), and the cake holds 5 wt% of it (ASSUMED).

**Purge.** The treated liquor brings 50 ppm carbon (SRC-7), 167 ppm on its soda. At a limit of
5000 ppm in the crystallizers (SRC-6) the purge takes 3.33 % of the soda, if no carbon leaves
with the crystals (ASSUMED). The mother liquor then holds 1.0 wt% NaCl + Na2SO4, far below the
about 5 % at which older patents purge. The purge is the plant's main soda loss: recovery 96.2 %.
Producers recover soda from the ponds (SRC-5); no credit is taken.

### D-007 Evaporators

Three effects at 373, 348 and 323 K (SRC-6), all below the transition at 380 K (SRC-9). Each
effect gets the same mix of fresh and recycled liquor (parallel feed, ASSUMED). The
boiling-point elevation is 4 K (SRC-7). Each effect loses 3 % of its heat (ASSUMED). The script
solves the three heat balances with the heat of crystallisation: 1.74 GJ of steam per t, 2.68 kg of
water evaporated per kg of steam.

*Recorded alternative:* mechanical vapour recompression (SRC-3, SRC-9), which trades the steam
for electricity. It is the main lever on this plant's energy and an open item.

### D-008 Drying and electricity

A steam-tube dryer (SRC-2) heats the cake to 423 K, evaporates the liquor's water and drives off
the crystal water (vapour at 393 K, 5 % heat loss, ASSUMED): 0.79 GJ/t. The stack carries 0.25 kg/t of
dust (SRC-3, rotary dryers, rating D).

Electricity is **ASSUMED** at 111 kWh/t: purchased electricity over production of the US potash,
soda ash and borate sector, mean of 1992 (132) and 1997 (91) (SRC-2, Table 3-1). It includes
mining and two other products and leaves out self-generated power. No plant figure was found.

### D-009 Model

Core has no model of the Na2CO3-H2O electrolyte, and `cheme process furnace` accepts limestone, not
trona. So the script supplies every stream and duty (ASSUMED in the flowsheet) and writes them
under the balance-output contract (library ADR 0027). Mass and elements close to
rounding; the enthalpy balance of the whole plant closes as well. Enthalpies are formation enthalpies
(SRC-10) plus constant heat capacities (ASSUMED). Pressures are nominal.

### D-010 Life cycle inventory

Gate to gate, one product, no allocation. The Atlas build links natural gas, water, steam,
electricity and cooling water. **Gaps:** the ore (mining), the tailings, the purge liquor, the soda
ash dust, and the carbon and filter aid with their disposal. The steam is bought as heat: its
fuel and CO2 are in the background, not in this plant's stack.

### D-011 Comparison

**Energy.** Delivered: calciner 1.79, evaporators 1.74, dryer 0.79, electricity 0.40, together
4.72 GJ/t. With a boiler efficiency of 0.85 (ASSUMED) for the steam: **5.17 GJ/t**.

- SRC-5, converted from short tons: 4.65-6.98 GJ/t. Inside.
- SRC-11: 6.1-7.7 GJ/t. **0.9 GJ/t below the range, and not tuned to reach it.** Likely reasons:
  the figures date from 1983 or before and SRC-2 describes less efficient equipment replaced
  since; they may count electricity as primary energy (at an ASSUMED 40 % generating efficiency
  ours would add 0.6 GJ/t, giving 5.8) and may include mining, which the citation does not
  say; and this is an ideal steady state without start-ups, blowdown, vacuum ejectors or building
  heat.
- SRC-2's split of the refining energy (half evaporators, a third calcining, the rest drying):
  ours, electricity left out, is 43, 38 and 20 %.

**Against `soda-ash-1`** (Solvay process, its DESIGN.md), per t of soda ash:

| | this plant | `soda-ash-1` |
|---|---|---|
| energy delivered (fuel, steam heat, electricity) | 4.7 GJ | about 9.7 GJ |
| CO2 from the plant's own stacks | 242 kg (144 from the mineral, 98 from fuel) | 306 kg (kiln CO2 not absorbed) |
| waste | 295 kg of tailings slurry (118 kg dry) and 111 kg of purge liquor | 11.2 t of distiller waste, with 1.04 t CaCl2 and 0.40 t NaCl |
| product | dense soda ash | light soda ash |

Neither CO2 figure contains the steam boilers or the power station. The products differ: dense ash
has the higher bulk density that glass makers want; light ash needs a further hydration and
drying to become dense, which `soda-ash-1` does not include, so the table flatters the Solvay route.

### D-012 Markets

This process supplies the `natural` route of the world, US, Chinese and Kenyan soda ash markets.
Not all of the first three is dry-mined trona (SRC-1 names a brine plant in California): the
monohydrate route stands for the whole. **Kenya** mines trona from Lake Magadi
(SRC-12); it is represented by this route, though its trona comes from a lake and no source
read says how the plant there works. **Botswana** stays a gap: Sua Pan is a brine deposit (SRC-13), so there is no ore to
calcine and this route would misstate it.

## Limits

- **L-1** Solubility, boiling-point elevation and heat capacities are single values, not functions
  of temperature and composition.
- **L-2** Dissolved soda has the enthalpy of a 1 molal solution; the real heat of solution of a 30 wt%
  liquor differs.
- **L-3** The product carries no insolubles, organics or moisture, so its purity is an upper value.
- **L-4** The ore's organics (about 0.3 wt%) are inert here. Burnt completely in the calciner they
  would add up to about 14 kg of CO2 per t (at an ASSUMED carbon content of 80 %).
- **L-5** No accuracy is demonstrated; nothing was checked against a plant's own balance.

## Open items

1. An open inventory of trona mining, with its methane.
2. Mechanical vapour recompression as a second case (D-007).
3. A plant's electricity figure (D-008).
4. The LVIC-S BREF's Table 2.1 read at the source, with its boundary (D-011).
5. A primary, readable source for the Sua Pan deposit (D-012).
6. Solution mining and brine carbonation as entries of their own (D-001).
