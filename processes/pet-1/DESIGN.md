# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Bottle-grade polyethylene terephthalate (PET) by continuous PTA esterification, melt
polycondensation and solid-state polycondensation, issue ChemE-as-Code/process-library#608, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs,
layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library main at fc30ffac (after #601, #605, #606; core pin v1.13.0)
and the Tier 1 entry of this folder (`process.yaml`, `README.md`, a hand-written LCI dataset
`lca/datasets/pet-pta-continuous-ssp.yaml` from the POL BREF's losses and NAPCOR's US energy
figures). This change keeps that entry's id, route, product grade, registry slug, coverage rank
(28) and its producer links (PTA from `terephthalic-acid-1`, MEG from `ethylene-glycol-1`), and
replaces its dataset with one written from a flowsheet (D-011 lists what changed). Templates:
`terephthalic-acid-1` (an upgrade in place, the producer of this entry's PTA),
`polyamide-66-1` and `polystyrene-1` (a polymer per structural unit), `vinyl-acetate-1`
(structure and register). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2007) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf | chapter 10: the continuous DMT process (polycondensation at 285-300 degC and 1-2 torr, antimony trioxide, triglycolate or triacetate, or catalysts without antimony; polyphosphoric acid as stabiliser; amorphous IV 0.64), the continuous TPA process (paste, prepolycondensation, polycondensation; for food packaging with DEG and isophthalic acid added), continuous SSP (chips crystallised to about 40 % at 120-170 degC under nitrogen or air, then 215-240 degC under counter-current nitrogen in a plug-flow moving bed; the nitrogen recycled through filtration, catalytic oxidation, catalytic hydrogenation and drying; Table 10.2: 20-400 t/d per reactor), Table 10.4 (TPA process: total energy 2087-4500 MJ/t, 18 500 MJ/t for high-viscosity food-packaging PET; TPA 0.825-0.87 t/t; EG 0.32-0.355 t/t; catalyst 270-615 g/t; P-stabiliser 0-100 g/t; acetaldehyde and EG to air up to 60 and 10 g/t; polymer waste 140-18 000 g/t; COD before treatment 2000-16 000 g/t), Table 10.5 (continuous SSP: 903-949 MJ/t; polymer waste up to 667 g/t; COD up to 663 g/t) | read (the PDF's text, 2026-12-03); EU publication, facts only | D-001, D-004, D-006, D-010, benchmarks |
| SRC-2 | US 4 609 721 A, Goodyear (1986): Process for making molding grade polyethylene terephthalate, https://patents.google.com/patent/US4609721A/en | continuous esterification of TPA with EG at 1.05-1.35 (1.15-1.25 preferred) mol/mol, 240-260 degC at 1-5 atm (245-255 degC at 2-4 atm preferred) to at least 95 % esterified, oligomers up to about 6 units (average 2-3), then 260-275 degC at about 1 atm; polycondensation at 270-280 degC and at most 40 mmHg, then at 12-15 mmHg to IV 0.25-0.28, then 283-285 degC at 1-3 mmHg to IV at least 0.64; 325-600 ppm Sb (350-450 preferred), 125 ppm P as polyphosphoric acid; melt-phase chips with at least about 20 (typically 30-45) ppm acetaldehyde; moulding resin below about 3 ppm; the prior art's SSP (US 4 223 128) at 180-220 degC for 2-20 h | read (Google Patents, via a fetch summary of the first 100 000 characters, 2026-12-03); patent, facts only | D-004, D-005, D-007 |
| SRC-3 | Tran, A. and West, K.J. (2021) Decarbonisation options for the Dutch bottle-grade PET industry, PBL Netherlands Environmental Assessment Agency and TNO (MIDDEN), publication 4617, https://www.pbl.nl/en/publications/decarbonisation-options-for-the-dutch-bottle-grade-pet-industry | section 2.4: melt polymerisation to amorphous PET of IV 0.6 dl/g or lower, SSP to about 0.8 dl/g; paste of PTA, PIA and MEG at 1:1.15 mol (after Santhana Gopala Krishnan and Kulkarni 2008); esterification at about 280 degC and standard pressure with antimony, about 5 h; prepolymerisation and melt polymerisation in a disc reactor under vacuum at about 300 degC, about 5 h together; strands cooled with water and chipped; pre-crystallisation in hot nitrogen at 185 degC (about 1 h), crystallisation at 210-220 degC (about 1 h), SSP at 205-215 degC (about 15 h), the nitrogen heated with steam; bottle grade 100-200 monomers per chain; two natural-gas thermal oil heaters of 14 MWth; Table 3: 0.720 GJ electricity, 0.430 GJ steam and 2.208 GJ fuel per t PET (author estimates); Table 5: 0.5 kg process water and 9.6 kg cooling water per kg PET | read (the PDF's text, 2026-12-03); public report, facts only | D-001, D-004 to D-006, D-008, benchmarks |
| SRC-4 | US 7 244 806 B2, Lurgi Zimmer (2007): Method and device for the continuous production of polyesters, https://patents.google.com/patent/US7244806B2/en | conventional plants: first prepolycondensation stage at 50 mbar or more against foaming, prepolycondensate IV 0.20-0.24, horizontal cascade finishers at 284-288 (or 277-283) degC; the invention at 268-275 degC and 7-18 mbar; the glycol's equilibrium pressure over the melt p = 4 p_sat / (DP^2 - 1) | read (Google Patents, via a fetch summary, 2026-12-03; the examples not read); patent, facts only | D-004, D-005, L-1 |
| SRC-5 | US 6 500 890 B2, Wellman (2002): Polyester bottle resins having reduced frictional properties, https://patents.google.com/patent/US6500890B2/en | melt phase to about 0.6 dl/g, then crystallisation and SSP; IV about 0.45 dl/g roughly 13 000 g/mol; esterification at 240-290 degC and 5-85 psia for 1-5 h; low and high polymerisers at 250-305 degC and 0-70 and 0-40 torr; terephthalate to diol 1.0:1.0 to 1:1.6 | read (Google Patents, via a fetch summary of the first 100 000 characters, 2026-12-03); patent, facts only | D-005 |
| SRC-6 | Franklin Associates (2020) Cradle-to-resin LCA of PET resin for NAPCOR, revised 3.2.20, https://napcor.com/wp-content/uploads/2020/05/Final-Revised-Virgin-PET-Resin-LCA.pdf | Table 36 (US average of seven plants, 2015): 838 kg PTA and 22.4 kg PIA per t, 345 kg glycol (MEG and DEG), 230 kWh electricity, 62 m3 natural gas, 730 l water consumed | read by the Tier 1 entry (2026-11-05), not re-read | D-003, D-011, benchmarks |
| SRC-7 | Saygin, D., Patel, M.K., Tam, C., Gielen, D.J. (2009) Chemical and Petrochemical Sector: Potential of best practice technology and other measures for improving energy efficiency, IEA Information Paper, OECD/IEA, https://iea.blob.core.windows.net/assets/c2d071e4-4142-44f1-8a41-88ece29be439/ChemicalandPetrochemicalSector.pdf | Table 1 (printed p. 16, PDF p. 18): PET best practice 0.7 GJ/t electricity and 4.1 GJ/t fuel, after Boustead 2008; the boundary (printed p. 18, PDF p. 20): the best-practice values are for the core of the process, without heat cascading or material integration across the plants of a site and without CHP, factory gate to factory gate; Table 13 (printed p. 52, PDF p. 54): 0.8 GJ/t electricity and 4.9 GJ/t fuel for PET in Western Europe, with no source, so by the table's footnote 1 assumed to be best practice plus 20 %, not a survey | read (the PDF's text, 2026-12-18; the Tier 1 entry read it 2026-11-05); IEA information paper, facts only | D-013 and flowsheet P6, benchmarks |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of N2, O2, CO2, water, glycol and acetaldehyde (formation enthalpies ATCT_G, entropies CRC, cp fitted to HEOS_FIT/TRCIG); condensed formation enthalpies (acetic acid, ethanol, ethyl acetate, water, ethylene glycol, diethylene glycol, acetaldehyde: CRC, ATcT); liquid heat capacities at 440 K (HEOS_FIT, DADGOSTAR_SHAW), solid ones (LASTOVKA_S); heats of vaporization and vapour pressures of water, glycol and acetaldehyde; the saturation temperature of steam (IAPWS-95) | open-source packages queried 2026-12-03; single values, facts only, with their source (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py |
| SRC-9 | Wikipedia, Polyethylene terephthalate and Terephthalic acid (accessed 2026-12-03) | PET density 1.370 g/cm3 amorphous, melting point about 260 degC, heat capacity 1.0 kJ/(kg K), IV of carbonated-drink bottle grades 0.78-0.85 and general-purpose bottles 0.70-0.78 dl/g; PTA density 1.522 g/cm3 | read (fetch summary); CC BY-SA text, facts only | materials, D-002, D-005 |
| SRC-10 | processes/terephthalic-acid-1, ethylene-glycol-1, demineralised-water-1, asu-1, bhet-pet-glycolysis-1, polyamide-66-1, polystyrene-1 (this library) | the producers linked (PTA 99.99 wt%, MEG 99.90 wt%, demineralised water, gaseous nitrogen); bhet-pet-glycolysis-1 takes post-consumer flake, not this resin; the polymer rule | library, internal | D-003, D-005, D-010 |
| SRC-11 | Ullmann's Encyclopedia, Polyesters; Santhana Gopala Krishnan and Kulkarni (2008); Papaspyrides and Vouyiouka (2009) Solid State Polymerization | - | not read (licensed books); cited only through SRC-3 | - |

## D-001 Route and boundary (2026-12-03)

Decided: bottle-grade PET by continuous direct esterification of purified terephthalic acid
(with 2.6 wt% isophthalic acid of the diacids) with ethylene glycol, continuous melt
polycondensation under vacuum with an antimony catalyst, glycol recovery and recycle, underwater
pelletising, crystallisation and continuous solid-state polycondensation (SSP) under nitrogen
with catalytic gas cleaning. The boundary runs from the PTA, isophthalic acid and glycol
deliveries to the chip silos; the heat-transfer-medium (HTM) heater, the steam, cooling water,
nitrogen and wastewater treatment are utilities from outside.

Why: PTA-based continuous polycondensation is the main industrial route (SRC-1 section 10.2,
SRC-3, SRC-6), the Tier 1 entry and the coverage row name it, and both its monomers have Tier 2
producers in the library (`terephthalic-acid-1`, `ethylene-glycol-1`).

Grade: **bottle grade with SSP**, not amorphous chip. The Tier 1 entry, its NAPCOR data, the
MIDDEN report (Indorama Rotterdam) and the coverage note are all bottle-grade resin, which is
the largest non-fibre PET use and needs the SSP for its viscosity and acetaldehyde. Amorphous
chip (fibre or film grade, IV about 0.6) is this flowsheet up to the pelletiser (S35); a fibre
entry would leave out the comonomer and the SSP.

Rejected and recorded:
- **DMT transesterification** (SRC-1 10.2.1): methanol as by-product, more glycol (3.8 mol/mol),
  a manganese catalyst to deactivate; DMT has no library producer; a minor route for new
  capacity.
- **Melt-to-resin (MTR) without SSP** (SRC-2 makes moulding grade without SSP; NAPCOR's plants
  include MTR): it needs a high-viscosity finisher and an acetaldehyde scavenger or stripping;
  fewer open numbers than the SSP route and not what the Tier 1 entry modelled.
- **Batch polycondensation** (SRC-1 10.2.5) and batch SSP tumblers (1-4 kt/a): specialities.
- **Titanium catalyst** instead of antimony: used in some bottle grades, but the open sources read
  give antimony levels only (SRC-1, SRC-2); the catalyst is a consumable outside the balance
  either way (D-004).
- **Chemical recycling feeds** (BHET from `bhet-pet-glycolysis-1`, rPET): a different entry; the
  BHET entry notes it feeds a polycondensation like this one.
- **Integrated PTA/PET site** (Eastman IntegRex, the MIDDEN site): the PTA is bought here so that
  `terephthalic-acid-1` stays the linked producer.

## D-002 Capacity, product and operating hours (2026-12-03)

400 kt/a of chips in 8000 h (50 t/h, 1200 t/d), ASSUMED: one melt-phase line with one SSP train
of world scale (SRC-1 Table 10.2 gives 20-400 t/d per continuous SSP reactor, so 1200 t/d is
three reactors or one beyond the BREF's range; the flowsheet lumps them, R201). Product: chips
of IV about 0.80 dl/g (SRC-3; SRC-9: 0.78-0.85 for carbonated-drink bottles), 2.6 wt%
isophthalic acid of the diacids (SRC-6), about 1.3 wt% diethylene glycol (ASSUMED, D-005), about
1 ppm acetaldehyde (SRC-2: below about 3 ppm in moulding resin).

## D-003 Feeds (2026-12-03)

- **PTA** as pure terephthalic acid (terephthalic-acid-1 makes 99.99 wt%); 0.836 kg/kg.
- **Isophthalic acid** at 2.6730 % of the PTA mass, i.e. 2.6 wt% of the diacids, NAPCOR's US
  average (SRC-6: 22.4 in 860 kg/t); in the rate spec's `with:`.
- **Glycol** as pure MEG (ethylene-glycol-1 makes 99.90 wt%), its flow solved for the paste ratio
  (D-004); 0.332 kg/kg. NAPCOR's 345 kg/t includes the DEG some plants buy (SRC-6); here the DEG
  forms in the melt (D-005) and none is bought.
- **Demineralised water** for the cutter water loop, 50 kg/t (ASSUMED), and **nitrogen** for the
  SSP loop, about 2 kg/t (ASSUMED: no open figure read), both in the rate spec's `with:`;
  **air** for the gas cleaning by its own spec (D-006).

## D-004 Paste, esterification and catalyst (2026-12-03)

- **Paste** M101 at 1.15 mol glycol per mol of diacids (SRC-3; SRC-2 1.05-1.35, 1.15-1.25
  preferred), written as 1.1807 mol per mol of PTA (with the isophthalic acid), counting the
  recovered glycol (spec `paste`, given). The recovered glycol (column bottoms and spray
  condensate, S4) is the tear (ADR 0060); it converges in 6 to 7 iterations.
- **Esterifiers** R101: the two stirred esterifiers of a plant lumped as one conversion step at
  the second one's 538 K (265 degC) and 110 kPa(a) (SRC-2: 245-255 degC at 2-4 atm to at least
  95 %, then 260-275 degC at about 1 atm; SRC-5: 240-290 degC at 5-85 psia; SRC-3's about
  280 degC is above SRC-2's range and not used). Residence time about 5 h (SRC-3), not sized.
  97 % of the acid ends esterified (ES1 0.946 plus DEG1 0.024 of the PTA, ES2 0.97 of the
  isophthalic acid, ASSUMED, inside SRC-2's at least 95 %).
- **Catalyst and stabiliser**: antimony (triacetate or trioxide dissolved in glycol) at the BREF's
  midpoint of 270-615 g/t of catalyst for the TPA process (SRC-1 Table 10.4), about 0.44 kg/t
  (about 180 ppm Sb as the triacetate's 40.7 wt%, below SRC-2's 325-600 ppm for a resin made
  without SSP); phosphorus stabiliser 0.05 kg/t (SRC-1: 0-100 g/t; SRC-2: 125 ppm P as
  polyphosphoric acid). Both stay in the resin; they are consumables of `lca/lca.yaml`, outside
  the material balance (a few hundred g/t).
- **Vacuum stages**: the two prepolymerisers lumped as R102 at the second's 548 K (275 degC) and
  2.0 kPa(a) (15 mmHg; SRC-2: 270-280 degC, 40 then 12-15 mmHg); the disc-ring finisher R103 at
  557 K (284 degC) and 0.20 kPa(a) (1.5 mmHg; SRC-2: 283-285 degC, 1-3 mmHg; SRC-1 for DMT:
  285-300 degC, 1-2 torr). SRC-3's about 300 degC for both stages is above the patents' ranges
  and not used. SRC-4's equilibrium relation gives the glycol pressure over a melt of 101 units
  at 557 K as 4 x 851 kPa / (101^2 - 1) = 0.33 kPa (thermo's vapour pressure of glycol): the
  finisher's 0.20 kPa sits below it, as it must to remove glycol.

## D-005 The polymer, the degree of polymerisation and the conversions (2026-12-03)

**Representation** (materials.yaml, reactions.yaml). Core has no polymer component (L-1). The
chain HO-CH2CH2-O-[CO-C6H4-CO-O-CH2CH2-O]n-H is written as n structural units C10H8O4 (PETU;
PEIU for isophthalate units; DEGU, C12H12O5, for a terephthalate unit with diethylene glycol in
place of the glycol) plus one glycol per chain as the pseudo-component EGE (formula C2H6O2, the
hydroxyethyl ester end groups) for each hydroxyl-ended chain. Unesterified acid ends are counted
as free terephthalic or isophthalic acid in the melt (two carboxyl ends per molecule), as
polyamide-66-1 counts its unlinked ends as salt; each such molecule stands for one acid-ended
chain. The number-average degree of polymerisation counts every chain end:
DP = (units + PTA + IPA) / (EGE + PTA + IPA), i.e. Mn = 2 / ([OH] + [COOH]) with [OH] = 2 EGE and
[COOH] = 2 (PTA + IPA) per kg. (The first version of this entry took units / EGE and so left
the acid-ended chains out: its chips were at DP 125, not 157; corrected after review.) The
element balance closes exactly with these formulas.

**Reactions.** Esterification ES1/ES2 (acid + glycol -> unit + 2 water), DEG1 (acid + 2 glycol
-> DEG unit + 3 water), END (glycol -> chain-end glycol: the oligomer's chains form), ESE/ESI (a
remaining acid end + a hydroxyethyl end -> unit + 2 water: chains joined), PC (chain-end glycol
-> glycol: polycondensation by transesterification), AAE and AAP (acetaldehyde from glycol or
from chain ends, D-007), OX1/OX2 (the SSP gas cleaning, D-006). Heats: each ester bond as the
liquid acetic acid/ethanol esterification, -4.515 kJ/mol (chemicals 1.5.2, ASSUMED analogue:
no open value of the PTA/glycol esterification heat was read; open web sources disagree on its
sign); transesterification thermoneutral (ASSUMED); DEG and acetaldehyde from formation
enthalpies. The reaction heats are a few hundred kW against 17.8 MW of HTM heat (D-008).

**Targets and conversions** (ASSUMED; each step's `conversion:` in flowsheet.yaml):

| stage | outlet | DP (all chain ends) | Mn, g/mol | IV, dl/g | basis |
|---|---|---|---|---|---|
| esterifiers R101 | S8 | 7.7 | - | - | END 0.08685 of the glycol fed (SRC-2: up to about 6 units after the first esterifier) |
| prepolymerisers R102 | S14 | 30.0 | about 5 800 | about 0.25 | SRC-2: 0.25-0.28; SRC-4: 0.20-0.24 conventional |
| finisher R103 | S17 | 101 | about 19 500 | about 0.60 | SRC-3: 0.6 or lower; SRC-5: about 0.6 |
| SSP R201 | S30 | 157 | about 30 400 | about 0.80 | SRC-3: about 0.8; SRC-9: 0.78-0.85 |

The DP for an IV is ASSUMED: SRC-5's 0.45 dl/g at about 13 000 g/mol (68 units) scaled with a
Mark-Houwink exponent of 0.7 (ASSUMED, DP proportional to IV^1.43) gives 29, 103 and 155 units at
0.25, 0.60 and 0.80 dl/g, inside SRC-3's 100-200 units for bottle grade. The END and PC
conversions (END 0.08685; PC 0.48468, 0.58582, 0.27884) are calculated by hand from these targets
(L-1); `scripts/balance.py` prints the DP of S8, S14, S17 and S30 and the chips' end groups as the
check. ESE/ESI convert 80 %, 60 % and 30 % of the remaining acid ends in R102, R103 and R201,
leaving about 17 mmol/kg of carboxyl and 48 mmol/kg of hydroxyl ends in the chips (ASSUMED; open
patents give 10 to 100 meq/kg of carboxyl ends for PET grades). DEG1 at 2.4 % of the PTA gives
about 1.3 wt% diethylene glycol in the resin (ASSUMED: no open figure read; SRC-1 names DEG
among the raw materials of food-packaging PET).

**Vapour spaces** (component splits after each reactor, L-4): V101 sends 98 % of the water, half
of the free glycol and all acetaldehyde to the process column; V102 all water and acetaldehyde
and 97 % of the free glycol; V103 all water, 98 % of the glycol and 20 % of the acetaldehyde
formed in the finisher (the rest, about 40 ppm, stays in the viscous melt; SRC-2: 20 to 45 ppm or
more in melt-phase chips). All ASSUMED.

## D-006 Glycol recovery, vacuum, pelletising and SSP (2026-12-03)

- **Process column** C101 (C-101): a rectifier on the esterifiers' vapour with no reboiler (the
  esterifiers boil it up); water and acetaldehyde overhead (99.5 %), 10 % of the glycol fed lost
  to the column water (0.5 wt% glycol, 0.14 wt% acetaldehyde in it), the bottoms (about 10 wt%
  water) back to the paste through the recovered glycol tank T-103. ASSUMED split and an ASSUMED
  reflux ratio of 0.5 on the column water (no open figure read; water/glycol is an easy
  separation): the reflux is boiled up again in the esterifiers (in Q2) and condensed in the
  column's condenser (in Q3), 0.21 GJ/t each. No stages designed (L-5).
- **Spray condensers** V104 (E-104) condense 99.5 % of the glycol and 30 % of the water of the vacuum
  vapours with spray glycol at 313 K; the rest goes to the **vacuum system** V105 (J-105, P-105):
  glycol vapour ejectors (3 kg of motive glycol per kg of suction vapour, ASSUMED) with
  after-condensers and liquid-ring pumps; their condensate (water with 2.3 wt% glycol) to
  wastewater, the acetaldehyde to the vent (0.040 g/kg). The vacuum system's leak air is not
  modelled.
- **Pelletiser** P101 (X-101): underwater strand cutting (SRC-3: strands cooled with water and cut),
  the chips dried on a centrifugal dryer at 333 K; the cutter water loop's make-up (50 kg/t,
  ASSUMED) leaves as blowdown; the chips' surface moisture (SRC-2: 0.1-0.4 wt%) not modelled.
- **Crystallisers** CR201 (CR-201A, CR-201B): pre-crystalliser at 458 K and crystalliser to 483 K in hot nitrogen
  (SRC-3: 185 then 210-220 degC, about 1 h each; SRC-1: 120-170 degC, about 40 % crystallinity),
  the nitrogen heated with MP steam (SRC-3); the chips lose their free glycol and half their
  acetaldehyde.
- **SSP** R201 (R-201) at 483 K (SRC-3: 205-215 degC, about 15 h; SRC-1: 215-240 degC; SRC-2's prior
  art 180-220 degC for 2-20 h) under counter-current nitrogen (SRC-1); adiabatic
  (`process/simulation.yaml`): its reaction heat is under 1 kW. V201 sends the glycol, water and
  95 % of the acetaldehyde into the nitrogen (about 1 ppm left).
- **Gas cleaning** R202 (R-202): the loop gas's glycol and acetaldehyde oxidised (99.9 %, ASSUMED) over
  a Pt/Pd catalyst with air dosed for 0.5 mol% O2 left (spec `oxygen`, ASSUMED; SRC-1 names
  filtration, catalytic oxidation, hydrogenation and drying), the water removed by a molecular
  sieve dryer. The flowsheet carries the loop's net flows only: the volatiles, the air and the
  nitrogen make-up in, the purge (equal to the make-up and the oxidation products) out at the
  loop's 483 K; the circulating nitrogen (about 0.8 kg per kg chips, ASSUMED) is in the
  script's blower power only.
- **Chip cooler** E201 (E-201) to 323 K.

Equipment tags follow the flowsheet's step ids (step R102 is R-102A/R-102B, step E201 is E-201;
the first version had them offset, so that R-202 was a prepolymeriser and E-201 the spray
condensers; renamed after review).

## D-007 Acetaldehyde (2026-12-03)

Formed from the glycol in the esterifiers (AAE, 0.25 kg/t), from chain ends in the
prepolymerisers (AAP, 0.03 kg/t) and in the finisher (0.05 kg/t); all ASSUMED orders of
magnitude, no open formation rate read. The esterifiers' acetaldehyde leaves with the column
water to treatment (in plants often stripped and burnt in the HTM heater: an exclusion in
`lca/lca.yaml`); the vacuum stages' goes to the vacuum vent, 0.040 kg/t, inside SRC-1's up to
60 g/t for the TPA process; the SSP strips the chips' rest to the gas cleaning.

## D-008 Heat and power: every energy flow (2026-12-03)

HTM (a diphenyl/diphenyl oxide type medium, ASSUMED) from a natural-gas-fired heater, 603/583 K
(SRC-3 names thermal oil heaters for the PET process), heats the esterifiers, prepolymerisers,
finisher and the ejectors' motive glycol. Core writes the reactors' conversion-step duties on
the liquid basis (ADR 0059): the paste's or melt's heating to the vessel temperature and the
reaction heats. The vapour each reactor forms is counted as liquid by core (one outlet, L-4), so
`scripts/balance.py` adds its heat of vaporization at the vessel temperature on its own HTM
stream (Q2, Q5, Q7); Q2 also holds the process column's reflux boiled up again (ratio 0.5,
ASSUMED, D-006), which the column's condenser Q3 takes back. The rest comes from the script on
materials.yaml's constant heat capacities and thermo's heats of vaporization and vapour
pressures: the paste's temperature (adiabatic mixing, 299.5 K), the column bottoms' bubble point
(413 K at 110 kPa(a), Raoult), the gas cleaning's inlet (335 K, ideal-gas mixing). The chips' solid heat capacity is 1.3 kJ/(kg K)
between 333 and 483 K and 1.7 kJ/(kg K) on average from the melt to the chips (both ASSUMED,
SRC-9: 1.0 at room temperature), not the melt's 2.0 the conversion steps use (L-3). MP steam
(2500 kPa(a), 497 K) heats the crystallisers' nitrogen (SRC-3). The heat of crystallisation
released in CR201 and the HTM system's and vessels' heat losses are not counted.

| stream | kW | MJ/t PET | what |
|---|---|---|---|
| Q1 | 9133.4 | 658 | esterifiers: paste to 538 K and reaction (core, HTM) |
| Q2 | 7226.3 | 520 | esterifiers: vapour evaporated and the column's reflux boiled up (script, HTM) |
| Q3 | 9762.9 | 703 | process column condenser with the reflux (script, cooling water) |
| Q4 | 327.7 | 24 | prepolymerisers: to 548 K and reaction (core, HTM) |
| Q5 | 437.8 | 32 | prepolymerisers: vapour evaporated (script, HTM) |
| Q6 | 257.7 | 19 | finisher: to 557 K and reaction (core, HTM) |
| Q7 | 76.2 | 5 | finisher: vapour evaporated (script, HTM) |
| Q8 | 377.5 | 27 | ejectors' motive glycol (script, HTM) |
| Q9 | 725.9 | 52 | spray condensers (script, cooling water) |
| Q10 | 587.9 | 42 | after-condensers with the motive glycol (script, cooling water) |
| Q11 | 5221.7 | 376 | pelletiser, melt to chips (script, cooling water) |
| Q12 | 2712.8 | 195 | crystallisers' nitrogen heaters (script, MP steam) |
| Q13 | 2888.9 | 208 | chip cooler (script, cooling water) |
| Q14 | 193.4 | 14 | SSP gas cleaning to the loop cooler (core, cooling water) |
| P1 | 838.9 | 60 | paste mixer, esterifier agitators, paste and HTM pumps |
| P2 | 802.2 | 58 | melt pumps (15 MPa), prepolymeriser and finisher drives |
| P3 | 250.0 | 18 | vacuum pumps, spray glycol pumps |
| P4 | 350.0 | 25 | pelletiser, cutter water pumps, chip dryer |
| P5 | 1353.5 | 97 | crystalliser and SSP nitrogen blowers, conveying |
| P6 | 6127.6 | 441 | site services and drives not listed in P1 to P5 (allowance, D-013) |

Totals per t of PET: HTM 1284 MJ (357 kWh) absorbed, MP steam 195 MJ (54 kWh), electricity
71.9 kWh (259 MJ), cooling water 1395 MJ (388 kWh); 1.74 GJ/t of final energy in all. Updated
2026-12-17: P6 adds 122.6 kWh/t of site services, so the electricity is 194.4 kWh (700 MJ) and
the final energy 2.18 GJ/t (D-013).

**The gap to published figures, and what it is.** Against SRC-3's 2208 MJ fuel, 430 MJ steam
and 720 MJ electricity per t (author estimates for one site) the flowsheet's process heat
(1.48 GJ/t) is about 56 % and its electricity about a third. Against SRC-1's 2.09-4.5 GJ/t for the
continuous TPA melt phase plus 0.90-0.95 GJ/t for continuous SSP (2.99-5.45 GJ/t together) the
total is about 58 % of the bottom of the range; the SSP part (0.20 GJ/t of steam and about
0.1 GJ/t of blowers) is about a third of the BREF's SSP figure. What is not in the flowsheet:
- the heat losses of the HTM system, the vessels and the jacketed melt lines (heated everywhere at
  550 to 600 K) and the start-up, cleaning and standby heat: not estimated, no open figure;
- the heater's efficiency is *not* missing: the HTM is counted as heat absorbed and linked to the
  background "heat from natural gas" per MJ delivered, whose activity holds the furnace losses
  (SRC-3's heaters run at 92 and 107 % LHV, so the efficiency explains little of the gap anyway);
  adding one here would count it twice;
- the dissolution heat of PTA and the heat of crystallisation (L-3);
- the site utilities' own power: chilled water, compressed air, buildings, lighting (the cooling
  water's pumps and fans are in the linked cooling-water service, the nitrogen's power in asu-1);
  the drives counted are ASSUMED allowances.
`lca/lca.yaml` states these in the dataset's `system_boundary.excluded` and in notes on
`feed:HTM` and `feed:POWER`, so the gap travels with the LCI. No loss allowance is added: it
would be a guess, not a correction. Updated 2026-12-17 (D-013): the site services' power is now
an allowance (P6), and the heat's gap an uncertainty in the LCI.

## D-009 Hazards and operability (2026-12-03)

- **Hot heat-transfer medium.** The HTM circulates at about 603 K, above its flash point; a leak
  at flanges or on jacketed melt lines is a fire source (spray fires, insulation fires). Its
  heater is natural-gas fired.
- **Glycol and acetaldehyde.** Hot glycol vapour in the esterifiers, column and vacuum system;
  acetaldehyde (extremely flammable, boils at 294 K, a possible carcinogen) in the column water,
  the vacuum vent and the SSP gas. Air ingress into the vacuum stages makes a flammable mixture
  with glycol vapour and degrades the melt: leak-tight design and oxygen monitoring.
- **Reaction hazards (core screening, `cheme process reactor-hazards`).** The esterification and
  polycondensation heats are small. R101: dT_ad 45.3 K for the whole feed's reaction, an
  accumulation of 4.8 %, MTSR 540.3 K against an MTT of 521.6 K (glycol boiling at the paste's
  400 kPa(a)); the warning `reactor-hazard-mtsr` says the esterifiers boil on a cooling failure,
  which is their normal state (they run at their boiling point, tempered by the water and glycol
  evaporating). R103: dT_ad 1.3 K, MTSR 557.5 K. The gas cleaning R202's (R-202's) 1682 K is
  an artefact of carrying the loop's net purge only (D-006): in the plant the oxidiser sees the
  circulating nitrogen with a few hundred ppm of organics; its rise is to be calculated with the
  loop flow. TD24 and decomposition data are open inputs.
- **Hot melt under pressure.** About 557 K melt through gear pumps and filters at up to 15 MPa
  (ASSUMED): rupture discs on the melt lines, burns.
- **Dust.** PTA powder in the paste preparation and PET dust and fines in the crystallisers,
  SSP and pneumatic conveying: dust explosion protection (zoning, venting, grounding).
- **Nitrogen.** Asphyxiation in the SSP loop, silos and confined spaces.
- **Antimony** compounds are toxic: catalyst preparation by closed handling.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet; the Tier 1 dataset
`lca/datasets/pet-pta-continuous-ssp.yaml` is removed, as terephthalic-acid-1 removed its Tier 0
dataset.
- **Linked** (lca/mappings.yaml): PTA to terephthalic-acid-1 (`product:PTA`, kg for kg), glycol to
  ethylene-glycol-1 (`product:MEG`), the cutter water to demineralised-water-1, the nitrogen to
  asu-1 (`product:GANP`); the HTM heat as heat from natural gas (kWh absorbed, as
  polyamide-66-1 and terephthalic-acid-1 count their hot oil); the MP steam as steam heat;
  electricity, cooling water and wastewater through the shared vocabulary.
- **Gaps:** isophthalic acid (no library producer, no shared entry); the antimony catalyst
  (0.44 kg/t) and the phosphorus stabiliser (0.05 kg/t), consumables without a background (they
  stay in the resin; antimony is a never-cut metal, system-model section 4); acetaldehyde and
  glycol to air have no factor in the packaged GWP100 (they have none in IPCC AR6's direct GWP
  either); the template components declared not a flow.
- **Energy as stated in the dataset:** `system_boundary.excluded` names the HTM and jacket heat
  losses, the assumed column reflux and the PTA dissolution and crystallisation heats, with the
  size of the heat gap (about 56 % of SRC-3's site estimate); `feed:HTM` carries a note saying so
  (D-008). Updated 2026-12-18 (D-013): the site services' power is no longer excluded but
  included as the allowance P6, named in `system_boundary.included` and the `feed:POWER` note;
  the HTM and MP steam are stated as lower bounds.
- **Emissions to air:** 1.2 g fossil CO2 per kg from the glycol and acetaldehyde burnt in the
  gas cleaning, 0.040 g acetaldehyde, 1 mg glycol. The combustion of the natural gas for the HTM
  heater and the steam belongs to the linked background heat.
- **Wastewater:** 0.239 kg/kg with about 1.8 g COD per kg of PET (glycol 1.04 g, acetaldehyde
  0.25 g), below SRC-1's 2 to 16 g/kg before treatment: the flowsheet carries no spills,
  cleaning, oligomer or glycol losses other than the column and vacuum condensate.
- **Antimony:** all of it is taken to stay in the resin. Plants also lose some with the glycol
  purges and to the wastewater (and its sludge); no open figure was read, so that share is not
  in the inventory.
- **Not counted:** polymer waste (SRC-1: 140-18 000 g/t for the melt phase, up to 667 g/t for
  SSP; the Tier 1 dataset took 9.7 kg/t), the HTM make-up (SRC-1 gives none for the TPA
  process), the gas cleaning's catalyst and the dryer's sieve (cut off with amounts), fugitives.
- **Updated 2026-12-23 (#733):** `feed:IPA` is no longer a gap in the Atlas build; it links
  `isophthalic-acid-1` (`product:PIA`, kg for kg, polyester comonomer grade), which closes the last
  open input below. That producer's m-xylene is itself a reported gap, so the isophthalic acid's
  burden in this resin is incomplete.

No other library plant consumes this resin: `bhet-pet-glycolysis-1` takes washed post-consumer
flake (burden-free waste under cut-off) and keeps it a gap; no plant maps PET to a proxy. The
LCA has one product (no allocation).

## D-011 Tier 1 to Tier 2 (2026-12-03)

Per t of PET:

| exchange | Tier 1 (hand-written) | Tier 2 (flowsheet) |
|---|---|---|
| PTA | 850.2 kg | 836.4 kg |
| isophthalic acid | 22.7 kg | 22.4 kg |
| glycol | 333.7 kg | 331.6 kg |
| electricity | 230 kWh (NAPCOR) | 71.9 kWh (bottom-up drives); 194.4 kWh with the site services (P6, D-013) |
| heat | 42.0 kg natural gas, 2.10 GJ (NAPCOR, fired in the HTM heater by our reading) | 357 kWh HTM heat absorbed (1.28 GJ) and 54 kWh MP steam (0.20 GJ) |
| water | 730 kg consumed (NAPCOR) | 50 kg demineralised make-up; cooling water as a service (388 kWh rejected) |
| nitrogen | not counted | 2.0 kg |
| CO2 to air | 115 kg (the natural gas, foreground) | 1.2 kg (gas cleaning); the heat's CO2 in the background |
| acetaldehyde to air | 0.060 kg (BREF bound) | 0.040 kg |
| wastewater | 189 kg (reaction water) | 239 kg (column water, vacuum condensate, cutter blowdown) |
| polymer and other waste | 9.7 and 3.5 kg (BREF midpoints) | not modelled |
| catalyst, stabiliser | 0.44, 0.05 kg | the same (consumables) |

The feeds fall slightly: the Tier 1 entry added the BREF's polymer waste midpoint (9.7 kg/t) to
the stoichiometry, the flowsheet has none, and its diethylene glycol units carry more mass per
diacid than ethylene glycol units. The diacids are now 859 kg/t, inside the BREF's 0.825-0.87
and next to NAPCOR's 860; the glycol 332 kg/t, inside 0.32-0.355. The energy is lower than
NAPCOR's and the IEA's: D-008 says why.

## D-012 Polymer dust to air (2026-12-13)

Decision: the dust of the crystallisers, the SSP reactor and the chip conveying is estimated at
**56 g per t of PET** (ASSUMED), `emission_estimates` polymer-dust on the product PET. The vents S21
and S34 keep their 0 kg of PETU; the estimate is added. Mapped to particulate matter by size
(`dust.polymer-fines-fabric-filter`, lci/mappings.yaml).

Source and why it is only a transfer: the POL BREF (2007) gives no dust figure for PET (Tables 10.4 to
10.6 give acetaldehyde, glycol, HTM, VOC and polymer waste). US EPA AP-42 has no section for PET resin
(its polyester section 4.4 is product fabrication from liquid resin; its section 6.9 gives particulate factors for the aerosols of fibre spinning, not for the resin chips of this plant).
The BREF's dust of the polymer plants it does quantify is of one order, 17 to 61 g/t for LDPE (Table 3.9)
and 56 to 175 g/t for HDPE (Table 3.11, BAT level 56 g/t in Table 13.4), and its dust measures for conveying
air (section 12.1.5) apply to the pellets of any polymer. The HDPE BAT level is therefore taken for the
PET chips of a new plant, ASSUMED. The SSP nitrogen loop, which removes polymer dust in its filters (BREF
section 10.2), is the reason a figure of the order of a drying and conveying plant is plausible rather than
the larger one of an open pneumatic system. The size distribution is the ASSUMED one of D-012 of
polyethylene-1 (AP-42 Appendix B.2, mechanically generated dust after a fabric filter).

The polymer waste and the oligomer caught in the filters remain not modelled (the `chip-dust` exclusion).

## D-013 Site power, the heat as a lower bound, and no steam from the esterification vapours (2026-12-17)
Issue #1904 found the electricity (72 kWh/t) at about a third of the published site figures and
no steam raised from the esterification vapours.
Decision:
- Power: a new energy stream P6, 6127.6 kW from POWER to the paste mixer M101 (a mixing step
  without a computed duty, so the work is not counted as heat), closes the plant's electricity to
  the IEA's best-practice 0.7 GJ/t (SRC-7): 194.44 kWh/t x 50 t/h = 9722.2 kW, less the drives P1
  to P5 (3594.6 kW). P6 holds what the flowsheet does not list: chilled water, compressed air, tank
  farm and loading, glycol and chip handling, buildings, lighting and control room (ASSUMED to
  make up the difference; no open breakdown was read). The IEA gives its best-practice values
  factory gate to factory gate for the core of the process, without heat cascading or material
  integration across the plants of a site and without CHP (SRC-7, printed p. 18); it does not say
  whether the PET figure covers site services such as buildings, lighting or the tank farm, so
  treating P6's content as inside it is ASSUMED. The best-practice value is the lowest of the
  open figures (MIDDEN site 200 kWh/t, SRC-3; NAPCOR US average of seven plants 230 kWh/t,
  SRC-6), as a new plant would be; the IEA's 222 kWh/t for Western Europe is not a further
  figure, being its best practice plus 20 % by the footnote of Table 13 (no source, not a
  survey). The linked cooling-water service carries its own power: about 3.9 kWh/t at the shared
  Atlas proxy's 0.01 kWh per kWh rejected, or 7.5 kWh/t at processes/utility-cooling-tower's
  0.0194 kWh per kWh, for the 388 kWh/t rejected; asu-1's nitrogen (about 2 kg/t) a fraction of
  a kWh/t more. These 4 to 8 kWh/t (2 to 4 % of the total) are counted twice, in P6 and in the
  services, and not subtracted: P6's content is not designed, and the double count is smaller
  than its uncertainty. Electricity goes from 0.072 to 0.194 kWh per kg of PET. The benchmark
  pet-specific-electricity is now inside its range by construction, so it no longer tests the
  drives; benchmarks/polymers.yaml says so in the reference's note and the file's header, and of
  the 2.18 GJ/t bound to the total energy 0.70 GJ/t is set to the same IEA value.
- Heat: the 1.48 GJ/t of HTM heat and MP steam is kept and stated as a lower bound. The MIDDEN
  site's 2.208 GJ/t of fuel at its heaters' 92 to 107 % LHV (D-008) plus 0.430 GJ/t of steam is
  2.46 to 2.79 GJ/t of heat, 1.66 to 1.88 times ours. No consumer is identified for the
  difference (heat losses, start-up, cleaning), so it is not booked as a stream. The LCI's
  uncertainty of feed:HTM and feed:MPS already covers it: their pedigree scores [4, 4, 1, 3, 3] on
  a basic 1.05 give a lognormal gsd2 of 2.09, whose 97.5th percentile is 2.06 times the modelled
  value, above the MIDDEN site's 1.88. No explicit gsd2 is set (amended 2026-12-18: a first
  version set gsd2 1.8, which replaces the pedigree's 2.09 and so narrowed the range).
- No steam from the esterification vapours: the process column runs at 110 kPa(a) (D-004, D-008), so its
  water overhead condenses at 375.4 K (IAPWS saturation, as SRC-8). At a 10 K approach the
  condenser could raise steam only at 365 K, 76 kPa(a), below atmospheric; the plant's only steam
  user needs MP steam at 497 K (Q12), and no low-temperature user is designed. Q3 stays on cooling
  water. A column at SRC-2's preferred 2 to 4 atm would condense at about 394 to 417 K and could
  raise steam of about 150 to 300 kPa(a) for a site header (up to Q3's 9.8 MW, 0.70 GJ/t); that is an
  alternative design with a site steam balance, not done here (open input).
- Rejected: scaling the heat duties to the MIDDEN site (one site's author estimates, its losses
  not broken down); a steam credit for the vapours at the present column pressure (no user).

## Method and dependency table

| result | method | depends on |
|---|---|---|
| feeds, recycle, every stream | core propagate: 3 specs, 1 tear, 5 conversion steps, 9 component separators | D-003 to D-006 |
| degrees of polymerisation | the conversions of D-005, checked by scripts/balance.py | D-005 |
| esterifier, prepolymeriser, finisher heat on the liquid basis (Q1, Q4, Q6), gas cleaning (Q14) | core conversion-step duty | reactions' heats, materials' cp, S5 and S33 temperatures (script) |
| evaporation, column, vacuum, pelletiser, crystallisers, cooler, drives | scripts/balance.py | propagated flows, thermo 0.6.1, ASSUMED cp and powers |

## Core features used (core 1.13.0)

- Design specifications on a feed flow with linked feeds (`with:`), a ratio on one stream and a
  fraction (ADR 0070), solved with one tear (ADR 0060).
- Conversion steps with several reactions and per-step conversions; conversion-step duties
  written on energy streams (ADR 0059), on the liquid basis and, for R202, the ideal-gas basis.
- Component separators (`recovery:`), a pump step, `process/simulation.yaml` for the adiabatic
  SSP reactor.
- `cheme process reactor-hazards`, `cheme process build`, `cheme assess lca --write`.

## Core limits hit (each a candidate core issue)

- **L-1: no polymer representation.** No component carries a chain length; the degree of
  polymerisation, Mn and IV are not stream properties, a design specification cannot target
  them, and nothing ties a stage's vacuum to the DP it can reach (SRC-4's relation). Workaround:
  the chain-end glycol pseudo-component EGE, conversions calculated by hand from the target DPs,
  the DP printed by the script. **New core issue core#410.**
- **L-2: no property package** for the melt, the oligomer or glycol/water/acetaldehyde vapour:
  constant heat capacities in core's duties and the script, thermo's vapour pressures and heats
  of vaporization in the script.
- **L-3: no solid phase, one constant heat capacity per component, no heat of crystallisation.**
  The chips and the PTA powder are written as liquid; the melt's 2.0 kJ/(kg K) and the chips'
  1.3 kJ/(kg K) cannot both be in materials.yaml, so the solid steps are in the script; the
  dissolution of PTA in the paste and the heat of crystallisation are not counted.
- **L-4: a continuous liquid conversion step that forms vapour has one outlet** and counts the
  vapour as liquid. Workaround: a separator after each reactor and the vapour's latent heat on
  its own stream from the script. Existing core#408 (commented).
- **L-5: no continuous column model.** C101 is a component split; its condenser from the
  script's energy balance. Existing core#400 (commented).
- **L-6: adiabatic mixer temperatures** (the paste S5, the loop gas S33) from the script.
  Existing core#399 (commented).

## Open inputs

- An open esterification and polycondensation kinetics or plant data for the conversions and
  residence times (L-1), and the esterifiers' vapour composition (the column's load).
- The PET melt's heat capacity, the heat of crystallisation, the esterification heat.
- The acetaldehyde and DEG formation, the carboxyl end groups of a bottle grade.
- The SSP loop's nitrogen consumption and gas-to-chip ratio; the heat losses of the HTM system.
- An isophthalic acid producer in the library.
