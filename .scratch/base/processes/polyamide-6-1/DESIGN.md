# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Polyamide 6 (nylon 6) by continuous hydrolytic polymerisation of caprolactam in a VK tube, issue
ChemE-as-Code/process-library#671, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library main at 13392768 (after #667; core pin v1.13.0). No library
entry makes polyamide 6, as a product, co-product or intermediate: a search of every
`processes/*/process.yaml`, `lca/` and the shared `lci/` finds it only as a keyword of
caprolactam-1 and cyclohexanone-1 and as a rejected route of polyamide-66-1 (its D-001), and no
library plant consumes it or maps it to a proxy. caprolactam-1 (Tier 2) has no consumer yet.
Templates: `polyamide-66-1` (the AA-BB polyamide, structure, the POL BREF of 2006),
`polyethylene-1` and `pet-1` (a continuous polymer with chain-end pseudo-components; pet-1's
review, #610, on counting every chain end), `vinyl-acetate-1` (register). Requires
cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC/EIPPCB (2006) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), October 2006, INERIS AIDA mirror https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf | section 9.1 (AB-type polyamides by ring opening and polyaddition of caprolactam); 9.2.1.1 (PA6 batch or continuous, VK columns for fibre grades with one or two reactors; ring opened by water, chain length set by a terminator such as acetic acid; chips cut from the melt; 89 to 90 % of the caprolactam converted at equilibrium, the rest monomer and cyclic oligomers removed by counter-current hot demineralised water; chips at 12 to 13 % water dried by hot, very pure nitrogen as PA6 is very sensitive to oxygen; extract water concentrated by evaporation and re-used, or depolymerised and the lactam distilled); 9.2.1.2 (continuous: caprolactam, demineralised water, viscosity regulator and opacifier fed to the top of the column, 15 to 20 h, below 300 C on diathermic oil, the melt through a spinneret, cooled and cut, the fumes treated; extraction, concentration line, drying in warm nitrogen, pneumatic conveying); 9.2.1.3 (batch autoclave at 250 to 270 C); 9.3.3 (water mostly recycled, wastewater with caprolactam below 0.1 % of the water; caprolactam in the cutting fumes removed in washing towers; HTM emissions filtered; scraps recycled); Table 9.2 (PA6 wastewater 1 to 3 m3/t); Table 9.3 (continuous PA6: total energy 6500 to 7000 MJ/t, water 19 to 25 t/t, caprolactam 1 t/t, caprolactam to air 6 to 10 g/t, VOC 10 to 30 g/t, HTM 30 to 35 g/t, COD before treatment 4300 to 5700 g/t; batch PA6 9500 to 10000 MJ/t); Table 9.5 (continuous PA6, APME: total energy 6500 to 7000 MJ/t, water 11.6 to 25 m3/t mainly cooling, caprolactam 1 to 1.15 t/t, the low values due to direct recovery) | read (the PDF's text, 2026-12-03); EU publication, facts only | D-001, D-004 to D-008, D-010, benchmarks |
| SRC-2 | US 5 218 080 A (1993) Constant composition recycle of nylon 6 polymerization wash water, https://patents.google.com/patent/US5218080 | about 10 % of the caprolactam unreacted and about 2.5 % cyclic oligomers form; Example 1: pellets of about 12.5 wt% extractables washed at about 97 C with 1.2 L of water per kg, to about 1.0 % extractables, the extract at about 7.9 % organics, concentrated to about 80 %; virgin polymerisation of caprolactam with about 3 wt% water at 260 C for 16 h; Table 1: 8.16 wt% lactam, 0.62 wt% cyclic dimer, 9.90 wt% extractables of the virgin polymer, 0.92 wt% dimer with unhydrolysed concentrate recycled, back to 0.63 with the concentrate hydrolysed (at about 265 C for about 4 h); the dimer's equilibrium about 1.3 % | read (Google Patents text, fetch summary, 2026-12-03); patent, facts only | D-005, D-006, D-007 |
| SRC-3 | US 6 093 788 A (2000) Process of recovering epsilon-caprolactam from PA-6 synthesis extract water, https://patents.google.com/patent/US6093788 | up to 15 wt% monomer and oligomers left in the polymer; monomer and oligomers below 0.5 wt% in extracted chips; extract water (example: 8.3 wt% caprolactam, 1.2 wt% oligomers, 0.4 wt% dimers) concentrated to at least 70, preferably 90 wt% solids (example 90 wt%, the water re-used for extraction); background: concentrates recirculated to the VK tube at above 90 wt% or at most 60 wt%, heated so that the dimer stays dissolved | read (Google Patents text, fetch summary, 2026-12-03); patent, facts only | D-006, D-007 |
| SRC-4 | US 5 687 090 A (1997) Polymer component characterization method and process simulation apparatus, https://patents.google.com/patent/US5687090A/en | nylon 6 example: the VK column a vertical tube at atmospheric pressure fed at the top with caprolactam, water and stabiliser, water evaporated in the first zone only, the DP set by the feed's water; three equilibria (ring opening, polycondensation, polyaddition); Table III: feed at 260 C and 1 atm, 97.0 wt% caprolactam and 1.0 wt% water, reactors at 260 C; Part B: pre-exponential factors and activation energies (kcal/mol) of the uncatalysed and catalysed forward and reverse reactions (ring opening 19.88/17.962, polycondensation 23.271/29.216, polyaddition 22.845/26.888) | read (Google Patents text, fetch summaries, 2026-12-03); patent, facts only | D-004, D-005, reactions |
| SRC-5 | Gaur, U.; Lau, S.-F.; Wunderlich, B. B.; Wunderlich, B. (1983) Heat Capacity and Other Thermodynamic Properties of Linear Macromolecules. VIII. Polyesters and Polyamides. J. Phys. Chem. Ref. Data 12, 65, doi 10.1063/1.555678 (NIST reprint https://srd.nist.gov/jpcrdreprint/1.555678.pdf) | nylon 6 (repeat unit 113.16 g/mol): Table 15 equilibrium melting 543 K and heat of fusion 26.0 kJ/mol; eq. 9: molten (and amorphous) Cp = 0.1526 T + 223.95 J/(mol K), 313 to 600 K; glass transition 313 K | read (PDF text, 2026-12-03); NIST reference data, facts only | materials, D-008, scripts/balance.py |
| SRC-6 | Wikipedia, Nylon 6 and Caprolactam (accessed 2026-12-03) | Nylon 6: melting point 218.3 C (infobox; 215 C in the text), glass transition 47 C, density 1.084 to 1.14 g/cm3, water uptake up to 2.4 %, autoignition 434 C, CAS 25038-54-4; Caprolactam: melting point 69.2 C, boiling point 270.8 C, flash point 125 C, explosive limits 1.4 to 8.0 %, H302, H315, H319, H332, H335, NIOSH REL 1 mg/m3 (8 h) and STEL 3 mg/m3 for dusts and vapours, about 90 % of the demand to nylon 6 | read (fetch summaries); CC BY-SA text, facts only; the primary works not read | D-001, D-009, materials |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | normal boiling and melting points (CRC_ORG, OPEN_NTBKM, HEOS); caprolactam liquid heat capacity (ZABRANSKY_SPLINE_C: 308.4 J/(mol K) at 508 K), latent heat (MORGAN_KOBAYASHI, an estimation method), vapour pressure (0.23 kPa at 373 K, 21.5 kPa at 483 K, LANDOLT); acetic acid (VDI_TABULAR, DIPPR_PERRY_8E); water (HEOS_FIT, IAPWS-95) | open-source packages queried 2026-12-03; single values, facts only, with their source (library ADR 0037); the underlying works were not read here | materials, scripts/balance.py |
| SRC-8 | EBI OLS (ChEBI) and PubChem PUG REST, queried 2026-12-03 | CHEBI:82519 Nylon 6, generalised formula (C6H11NO)n, cross-references CAS 25038-54-4; PubChem Substance records for the CAS, no compound | queried; identifiers only | registry |
| SRC-9 | processes/caprolactam-1, acetic-acid-1, asu-1, demineralised-water-1, polyamide-66-1, polyethylene-1, pet-1 (this library) | caprolactam-1's product (distilled, modelled pure, molten at 353.15 K, 300 kPa(a)); the producers linked; the polymer rule and the chain-end bookkeeping | library, internal | D-003, D-005, D-010 |
| SRC-10 | Ullmann's Encyclopedia, Polyamides; Kohan, Nylon Plastics Handbook; Arai, Tai et al. on the kinetics of hydrolytic polymerisation (J. Appl. Polym. Sci., Polymer); licensor brochures | - | not read (licensed or vendor material); the patents' kinetics in SRC-4 stand in for the primary papers | - |

## D-001 Route and boundary (2026-12-03)

Decided: polyamide 6 by **continuous hydrolytic polymerisation of caprolactam in a VK tube**
(vereinfacht kontinuierlich) at atmospheric pressure, water as the initiator and **acetic acid as
the chain regulator**, followed by strand casting and cutting, **counter-current hot-water
extraction** of the monomer and the cyclic oligomers, **drying in hot nitrogen**, and **direct
recovery** of the caprolactam: the extract water is concentrated by evaporation and returned to
the tube (SRC-1 section 9.2.1; SRC-4). The boundary runs from the molten caprolactam pipe
(caprolactam-1), the acid, nitrogen and demineralised water supplies to the product silos; the
heat-transfer oil heater, steam, cooling water, power and biological wastewater treatment are
utilities from outside.

Why: SRC-1 names the continuous VK column as the route of the high-volume fibre grades with the
higher productivity; it is a single tube at atmospheric pressure whose numbers (temperature,
time, the equilibrium's extractables, the extraction, the chips' water, the recovery) are all in
open sources, so a balance can be built without licensor data. Caprolactam is about 90 % used for
nylon 6 (SRC-6), and caprolactam-1 is already in the library.

Rejected and recorded:
- **Batch autoclave polymerisation** (SRC-1 9.2.1.3, 250 to 270 C, compounding grades with a wide
  range of molar mass): the coverage row's second variant; more energy per t (SRC-1 Table 9.3:
  9.5 to 10 GJ/t) and a recipe; a candidate `polyamide-6-2`.
- **Two-stage VK with a pressurised prepolymeriser**, and a vacuum finisher or solid-state
  post-condensation for high-viscosity tyre cord and engineering grades: more steps without open
  numbers; the single tube is SRC-1's base case.
- **Anionic polymerisation** (activated, below the melting point, cast or reactive moulding):
  makes parts, not chips.
- **Depolymerisation of the extract and lactam distillation** (SRC-1 9.2.1.1.5) instead of direct
  recovery: adds an acid- or base-catalysed cracking and a distillation; direct recovery is the
  low-consumption case of SRC-1 Table 9.5.

## D-002 Capacity, product and operating hours (2026-12-03)

50 kt/a of dry chips in 8000 h (6.25 t/h, 150 t/d), ASSUMED: one VK line of the fibre industry's
size (no open plant list read). The product is an unmodified polyamide 6 of number-average molar
mass 18 000 g/mol (ASSUMED, a textile or engineering grade; no open specification read), with
0.20 wt% caprolactam and 0.25 wt% cyclic oligomers left (0.45 wt% extractables, ASSUMED inside
SRC-3's below 0.5 wt%) and 0.06 wt% water (ASSUMED, a spinning grade). No additives: the
delustrant (titanium dioxide, SRC-1's opacifier), heat stabilisers and pigments are outside the
balance and the LCI (declared in `system_boundary.excluded`).

## D-003 Feeds (2026-12-03)

- **Caprolactam** from caprolactam-1, molten at 353.15 K and 300 kPa(a), modelled pure (its
  product stream), by pipe from the neighbouring plant (ASSUMED): no flakes are handled.
- **Acetic acid** from acetic-acid-1, glacial, taken as pure, 1.5 kg per t of chips (ASSUMED, see
  D-005).
- **Nitrogen** from asu-1, 10 kg per t of chips (ASSUMED): the tube's and the tanks' blankets, the
  dryer loop's purge and the silos. Modelled as entering at the dryer and leaving with its purge.
- **Demineralised water**, the make-up of the extraction loop, solved by the design
  specification `extraction-water` (0.134 kg/kg).

No separate water feed to the tube: the concentrate's water (10 wt% of it) is the initiator,
1.08 wt% of the tube's feed, as in SRC-4's 1.0 wt% (D-007).

## D-004 VK tube (2026-12-03)

One vertical tube at atmospheric pressure (SRC-4), modelled as two steps of one vessel R-101:

- **V101, the top zone**: the feed (S4, 358 K after mixing) is heated to 473 K (200 C, ASSUMED)
  on heat-transfer oil and the water above what the chains and the melt keep boils off through a
  reflux column E-101, which returns the caprolactam (0.2 % of it passes, ASSUMED); the vapour is
  condensed and goes to the evaporator. The water split (0.817) is hand-calculated so that the
  melt leaves R101 with 0.15 wt% water (ASSUMED) after the chains have taken theirs. SRC-4: water
  is evaporated only in the first zone.
- **R101, the reaction zones**: a conversion step (D-005) from 473 to 533 K (260 C, SRC-4's
  reactor temperature; SRC-1: below 300 C, 15 to 20 h). Its duty Q2 (33 kW, core) is the heating
  net of the polymerisation heat. Splitting the tube's heat into a top zone and reaction zones is
  bookkeeping: in a plant the ring opening starts in the top zone too.

At 17.5 h the tube holds about 120 m3 of melt (ASSUMED density 1000 kg/m3, polyamide-66-1's melt
value); not sized further.

## D-005 The polymer, the equilibrium and the conversions (2026-12-03)

**Representation** (core#410, L-1). The polymer is carried per caprolactam unit PA6U (C6H11NO)
with one pseudo-component per chain for its two ends: **WEND** (formula H2O) for a chain
H-[NH(CH2)5CO]n-OH started by water, and **ACEND** (formula C2H4O2) for a chain
CH3CO-[NH(CH2)5CO]n-OH capped by the acetic acid. Every chain carries exactly one of the two, so
**every chain end is counted**: chains = WEND + ACEND, DP = PA6U / (WEND + ACEND), Mn = (PA6U,
WEND and ACEND mass) / (WEND + ACEND). This avoids pet-1's first error (#610: free acid ends left
out of the count). Amine ends = WEND, carboxyl ends = WEND + ACEND. The cyclic oligomers (dimer to
about nonamer) are one component **CYD** with the cyclic dimer's formula: their mass is right,
their mole count is that of dimers; they have no ends and are not chains.

**Targets at the tube's outlet** (S7):
- **10.0 wt% extractables at the melt's equilibrium**: 8.2 wt% caprolactam and 1.8 wt% cyclic
  oligomers. SRC-1: 89 to 90 % of the caprolactam converted at equilibrium, the rest monomer and
  cyclic oligomers; SRC-2 Table 1: a virgin polymer at 260 C with 8.16 wt% lactam and 9.90 wt%
  extractables (so 1.74 wt% other than the lactam); SRC-2 also gives about 2.5 % cyclic oligomers
  and about 10 % unreacted monomer. The split follows SRC-2's Table 1.
- **0.15 wt% water** (ASSUMED) and **Mn 18 000 g/mol** (ASSUMED, D-002), DP 158.7.
- **Acetic acid** 1.5 kg per t, bound completely (CAP conversion 1.0, ASSUMED): 45 % of the chains
  are acid-capped; the chips have 30.3 mmol/kg amine and 55.3 mmol/kg carboxyl ends.

**Reactions** (reactions.yaml): CHAIN (CL + H2O -> PA6U + WEND, the chains that survive, i.e.
ring openings net of the polycondensations that join chains), CAP, ADD (polyaddition), CYC
(2 CL -> CYD) and RING (CYD -> 2 PA6U, conversion 1.0). Core has no equilibrium for these
liquid reactions (L-1), so the conversions are hand-calculated from the targets and the tube's
inlet (CHAIN 0.2474 of the water, ADD 0.89230 and CYC 0.01835 of the caprolactam) and
`scripts/balance.py` prints the outlet back. Because the inlet holds the recycled caprolactam and
oligomers, the conversions depend on the recycle: they were recalculated four times through the
tear until the outlet met the targets (within 0.1 %). RING opens the recycled oligomers so that
the melt leaves at the equilibrium whatever the feed holds; this **assumes** that the recycled
oligomers re-equilibrate: RING opens 17.4 kg of returned cyclic oligomers per t of chips (S3,
108.9 kg/h), which a plant would otherwise have to hydrolyse (a missing heat duty) or purge (up to
17 kg/t more caprolactam). SRC-2 shows that recycling an unhydrolysed concentrate raises the
polymer's cyclic dimer (0.62 to 0.92 wt%) and that hydrolysing the concentrate first (about
265 C, 4 h) brings it back (0.63); the hydrolyser is not in the flowsheet (an open input, and an
exclusion in the LCI).

**Heats** from SRC-4's activation energies (dH = E_f - E_r, our arithmetic: ring opening +8.0,
polycondensation -24.9, polyaddition -16.9 kJ/mol); the capping and the cyclisation by
analogy (ASSUMED). The adiabatic rise of the reaction zones' inlet is 53.8 K (screening, D-009).

## D-006 Casting, extraction and drying (2026-12-03)

- **X201**: the melt pump presses the melt through the strand die into a water bath; the strands
  are cut to chips (SRC-1). The fumes carry caprolactam to a water scrubber; 8 g per t of chips
  leaves to air, the middle of SRC-1 Table 9.3's 6 to 10 g/t. The cutting water is a closed loop
  on cooling water; its blowdown and the scrubber's water are not modelled (taken as joining the
  extract water, a cut-off without amount). The chips leave at 323 K (ASSUMED) with the melt's
  0.15 wt% water.
- **C301**: counter-current extraction column, chips down, water at 373 K up (E-301 on LP steam),
  1.2 kg of water per kg of chips (SRC-2's 1.2 L/kg at about 97 C; design specification
  `extraction-water`, the make-up varied). The chips leave at 371 K with 12.5 wt% water (SRC-1:
  12 to 13 %) and the residuals of D-002; the extract at 368 K with 8.25 wt% organics (SRC-2's
  example 7.9 %, SRC-3's 9.9 %). The recovery fractions (caprolactam 0.0219, oligomers 0.1254,
  water 0.1074 to the chips) are hand-calculated from the targets.
- **D401**: dryer with a closed hot-nitrogen loop at 393 K (ASSUMED), its condenser and a cooling
  zone to 323 K; the chips dried to 0.06 wt% (ASSUMED); the condensate (0.14 t/t, nearly pure
  water) goes to the evaporator feed tank, the nitrogen make-up leaves as the loop's purge. SRC-1:
  the nitrogen must be very pure, as polyamide 6 is very sensitive to oxygen.

## D-007 Caprolactam recovery (2026-12-03)

The extract water, the tube's condensed vapour and the dryer's condensate (9.05 t/h, 7.5 wt%
organics, 363 K) are concentrated in a **three-effect evaporator** E-501 to **90 wt% organics**
(SRC-3: at least 70, preferably 90 wt% solids; its example 90 wt%; SRC-2 concentrates to about
80 %) and the concentrate (752 kg/h at 393 K, ASSUMED hot so that the dimer stays dissolved, SRC-3)
returns to the tube's feed tank: **direct recovery**, the low-consumption case of SRC-1 Table 9.5.
0.6 % of the caprolactam goes overhead (ASSUMED), 0.04 wt% in the condensate (SRC-1: below 0.1 %
in the discharged water). The condensate returns to the extraction; 10 % of it is purged to the
biological wastewater treatment (ASSUMED), 0.133 t/t, so the water loop does not accumulate
what the evaporator carries over. The make-up of demineralised water (0.134 t/t) replaces it. The
purge is far below SRC-1 Table 9.2's 1 to 3 m3/t of PA6 wastewater, which includes the
demineralisation, the scrubbers, the cooling and cleaning; and the oligomers' purge or
depolymerisation that plants use to hold the dimer (SRC-1 9.2.1.1.5, SRC-2) is not modelled (D-005).

## D-008 Heat and power: every energy flow (2026-12-03)

Core writes the reaction zones' conversion-step duty Q2 (ADR 0059). Everything else comes from
`scripts/balance.py`: the liquid enthalpies on materials.yaml's heat capacities, caprolactam on
thermo's temperature-dependent liquid heat capacity, the polymer on SRC-5's eq. 9, the chips'
crystallinity 35 % (ASSUMED) at SRC-5's heat of fusion, and the latent heats of water (IAPWS-95)
and caprolactam (an estimation method, SRC-7).

| stream | kW | kWh/t | what |
|---|---|---|---|
| Q1 | 573 | 91.7 | VK top zone: feed to 473 K, water boiled off (script, heat-transfer oil) |
| Q2 | 33 | 5.2 | VK reaction zones to 533 K net of the polymerisation heat (core, heat-transfer oil) |
| Q3 | 42 | 6.6 | reflux condenser (script, cooling water) |
| Q4 | 1 168 | 186.9 | casting and cutting water: melt to 323 K chips with crystallisation (script, cooling water) |
| Q5 | 685 | 109.6 | extraction water heater (script, LP steam) |
| Q6 | 725 | 116.0 | dryer nitrogen heater: chips to 393 K, 0.89 t/h of water evaporated, +10 % losses (script, LP steam) |
| Q7 | 923 | 147.7 | dryer condenser and cooling zone (script, cooling water) |
| Q8 | 2 080 | 332.8 | evaporator, 8.3 t/h of water over a steam economy of 2.5 in three effects, ASSUMED (script, LP steam) |
| Q9 | 2 444 | 391.0 | evaporator condensers and condensate cooler (script, cooling water) |
| P1 to P5 | 612 | 98.0 | drives at ASSUMED specific powers: dryer blowers, conveying and silos 50, casting and cutting 20, tube pumps and oil circulation 15, evaporator 8, extraction 5 kWh/t |

**Totals per t of chips:** 98 kWh of power, 97 kWh of heat-transfer oil, 558 kWh of LP steam
(2.71 GJ/t of heat and power together) and 732 kWh to cooling water. Against SRC-1's 6.5 to
7.0 GJ/t of total energy for continuous PA6 (Tables 9.3 and 9.5) this is low, and the gap is not
closed here: SRC-1 does not say whether its figure is primary or final energy or how it adds fuel
and power; the flowsheet counts process duties only (no heater or boiler losses, heat losses,
tracing of the molten lines at about 360 to 400 K, tanks and buildings, chilled water, compressed
air, start-ups), the evaporator rests on an ASSUMED economy of 2.5 (a single effect, economy
about 1, would add about 1.8 GJ/t; one effect fewer, economy about 1.8, about 0.5 GJ/t), and the
powers are ASSUMED. The dataset states these exclusions
(`system_boundary.excluded`), and the benchmark records the gap (out_of_range_reason). The
evaporator is the largest consumer (60 % of the steam): the extraction's water ratio (SRC-2's
1.2 kg/kg) sets it.

## D-009 Hazards and operability (2026-12-03)

- **Caprolactam** (SRC-6): harmful if swallowed or inhaled, irritating to skin, eyes and the
  respiratory tract (H302, H315, H319, H332, H335); NIOSH REL 1 mg/m3 (8 h) and STEL 3 mg/m3 for
  dusts and vapours. Here it is handled molten (353 K, no flakes, D-003); its vapour from the
  hot strands and the cutter is the main workplace exposure and the main emission (SRC-1:
  washing towers): local extraction and the scrubber on X-201, closed sampling. Where flakes are
  handled (bagging, a different feed), the dust is an inhalation irritant and combustible.
- **Hot melt and hot liquids**: the melt at 533 K, the heat-transfer oil at 573 K, the
  concentrate at 393 K and the extraction water at 373 K: burns, and a melt or oil leak above its
  flash point. Caprolactam's flash point is 398 K (125 C) and its explosive limits 1.4 to 8.0 %
  (SRC-6): the tube (473 to 533 K) and the melt hold caprolactam above its flash point, the hot
  concentrate (393 K, 10 wt% water) about 5 K below it and the feed tank (358 K) about 40 K below
  it, so **air must be kept out**: nitrogen blankets on the feed tank, the tube's head and
  reflux column, the melt pump and the evaporator's concentrate tank, with low-oxygen
  monitoring. The heat-transfer oil circuit (fired heater, 573 K, above the melt's 533 K) needs
  a high-temperature trip on the oil and leak detection; its fluid's own flash and autoignition
  points decide the fire case (fluid not chosen, open input).
- **Oxygen and the product**: polyamide 6 discolours and degrades with oxygen at melt and drying
  temperatures (SRC-1: the dryer's nitrogen must be very pure); the same nitrogen protects the
  hot chips.
- **Nitrogen** is an asphyxiant in the dryer, the silos and the tube's enclosures: confined-space
  entry with gas testing.
- **Reaction**: mildly exothermic (polyaddition about -17 kJ/mol). Core's screening (`cheme
  process reactor-hazards`): R101 dT_ad 53.8 K, accumulation 0.084 (the melt's unconverted
  caprolactam), MTSR 537.6 K against an MTT of 544 K (caprolactam's normal boiling point); the
  tube is open to the reflux column at atmospheric pressure, so the relief path is the vapour
  line, which must not be blocked (oligomer sublimate in the vapour line and the condenser, SRC-2:
  the dimer deposits on equipment). No decomposition data (TD24).
- **Polymer dust**: fines in the pneumatic conveying and silos can form a combustible dust
  (polyamide 6's autoignition 434 C, SRC-6): filters, grounding.
- **Acetic acid**: corrosive and flammable, small quantity.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet.
- **Linked** (lca/mappings.yaml): caprolactam to caprolactam-1 (`product:PROD`, kg for kg, its
  first consumer), acetic acid to acetic-acid-1 (`product:HAC`), nitrogen to asu-1 (`product:GANP`),
  the extraction make-up to demineralised-water-1 (`product:DEMIN`), the heat-transfer oil as heat
  from natural gas (as polyamide-66-1 and polystyrene-1), the LP steam as steam heat; electricity,
  cooling water and wastewater through the shared vocabulary.
- **Gaps**: the heat-transfer oil make-up (32 g/t from SRC-1 Table 9.3's HTM to air, a consumable
  without background), caprolactam to air (no factor in the packaged GWP100), the template
  components declared not a flow.
- **Emissions to air**: 8 g/t caprolactam (SRC-1); VOC fugitives (SRC-1: 10 to 30 g/t), the HTM
  speciation, the scrubber water and the tank breathing are declared exclusions.
- **Wastewater** 0.133 kg/kg with 0.04 wt% caprolactam (about 0.05 kg/t; SRC-1's COD before
  treatment, 4.3 to 5.7 kg/t, includes the scrubbers and the cleaning, not modelled).
- One product, no allocation. No library plant consumes polyamide 6 or maps it to a proxy (a
  search of every `processes/*/lca/mappings.yaml` and of `lci/`); no consumer is relinked.

Per t of chips: 997.4 kg caprolactam, 1.5 kg acetic acid, 10 kg nitrogen, 134 kg demineralised
water. The caprolactam lies 0.3 % below SRC-1 Table 9.5's 1 to 1.15 t/t: 1 t of chips carries
1.5 kg of bound acid, 0.55 kg of water bound as chain ends and 0.6 kg of moisture besides the
caprolactam units and the residuals, and the only losses are 0.05 kg/t to the purge and 8 g/t to
air; off-grade, start-ups and an oligomer purge are not in the flowsheet. Plants use more than
1 t/t also because they purge part of the oligomers (up to 17.4 kg/t here, D-005) and lose
organics to the wastewater (SRC-1 Table 9.3's 4.3 to 5.7 kg/t of COD before treatment suggests
about 2 kg/t, against the model's 0.055 kg/t in the purge).

## D-011 Water vapour of the dryer purge; the oligomer sublimate stays open (2026-12-13)

**Water vapour (H2O), decided.** The dryer loop's nitrogen purge S18 (62.5 kg/h of N2 at 313.15 K,
101.325 kPa) is taken to leave saturated with water vapour (ASSUMED: the loop's condenser leaves the gas
cold and wet; a colder vent carries less, so this is an upper bound): vapour pressure of water at
313.15 K 7.385 kPa (IAPWS-95, CoolProp 8.0.0), y = 0.07288, 0.05056 kg of water per kg of nitrogen, 3.16
kg/h or 0.5 g per kg of chips. It is `emission_estimates` dryer-purge-water on S18, added to the
flowsheet's 0 kg. The water vapour of the scrubber's fume air is not estimated: the fume air is not
modelled (D-006, S8 carries the caprolactam only), so no basis exists; this remains a stated
omission. No impact method of the library characterises water vapour; biosphere3 counts Water to air in
m3, so the entry `water-vapour-air` of lci/mappings.yaml converts kg to m3 (`basis: volume`, 0.001 m3 per
kg; a build_lci.py addition, tests/test_lci_biosphere_split.py) and is named by this process's override only.

**Oligomer sublimate (CYD), left open.** The POL BREF (2006, Tables 9.3 and 9.5) gives caprolactam,
HTM and VOC to air for continuous PA6 but no oligomer or dust figure ("dust and aerosols" appear only
for the batch process and the fibre spinning, and partly in VOC); no AP-42 section covers nylon-6 resin
and the cyclic dimer's vapour pressure and the fume's loading were not found in an open source.
Without a defensible figure the exchange stays a reported gap (zero is not a figure).

## Method and dependency table

| result | method | depends on |
|---|---|---|
| feeds, recycles, every stream | core propagate: 2 specs, 1 tear, 1 conversion step, 5 component separators, 1 split | D-003 to D-007 |
| melt composition, Mn and DP | R101's conversions and V101's water split, hand-calculated from the targets through the recycle, printed by scripts/balance.py | D-005 |
| reaction zones' duty Q2 | core conversion-step duty | reactions' heats (SRC-4), materials' cp, S6's temperature |
| top zone, condensers, casting, extraction, dryer, evaporator, drives, S4 and S19 temperatures | scripts/balance.py | propagated flows, SRC-5, SRC-7, ASSUMED economy, crystallinity and powers |

## Core features used (core 1.13.0)

- Design specifications on a feed flow with linked feeds (`with:`) and on a mass ratio of two
  streams (ADR 0070), solved with one tear that both recycles pass (ADR 0060).
- A conversion step with five reactions and per-step conversions; its duty written on its energy
  stream (ADR 0059).
- Component separators (`recovery:`) for the top zone, the cutter's fumes, the extractor, the
  dryer and the evaporator; a splitter for the purge.
- `cheme process reactor-hazards`, `cheme process build`, `cheme assess lca --write`.

## Core limits hit (each a candidate core issue)

- **L-1: no polymer representation and no ring-chain equilibrium.** The molar mass and the end
  groups are not stream properties and no spec can target them; the melt's equilibrium content of
  monomer and cyclic oligomers is not a reactor model, so five net conversions are hand-calculated
  and recalculated through the recycle until the outlet meets the targets. Workaround: the
  chain-end pseudo-components WEND and ACEND (every chain counted) and the RING reaction.
  Existing **core#410** (commented: the AB ring-opening case with a chain regulator, two kinds of
  chain end and an equilibrium extractables target).
- **L-2: no property package** for caprolactam-water-oligomer mixtures: the top zone, the
  extractor and the evaporator are component splits with ASSUMED or hand-calculated shares
  instead of a flash or a solid-liquid distribution.
- **L-3: no solid phase, one constant heat capacity per component.** The chips are written as
  liquid; the polymer's temperature-dependent heat capacity and its heat of crystallisation are
  in the script only.
- **L-4: no design specification on a separator's share.** The extractor's, the dryer's and the
  evaporator's shares are hand-calculated from target contents (12.5 wt% water, 0.45 wt%
  residuals, 90 wt% concentrate). Existing core#401.
- **L-5: no duties of continuous evaporators, dryers and separators** that are component splits:
  the top zone, the three-effect evaporator and the dryer come from the script. Existing core#400.
- **L-6: adiabatic mixer temperatures** (S4, S19) from the script. Existing core#399.

## Open inputs

- An open specification of a PA6 grade (Mn or relative viscosity, end groups, extractables,
  moisture) and the acid dose that gives it.
- The split between caprolactam and the oligomers in the melt at other temperatures and water
  contents; the dimer's build-up with direct recovery, and the hydrolyser or oligomer purge that
  holds it (SRC-2).
- A plant's specific steam and power, the evaporator's effects and the extraction's residence
  time; the basis of SRC-1's total energy.
- The heat-transfer fluid and its flash and autoignition points; the VK tube's volume and zone
  temperatures; the dryer's nitrogen rate.
- The batch autoclave variant (`polyamide-6-2`).
