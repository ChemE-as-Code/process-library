# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Nitrobenzene by continuous adiabatic mixed-acid nitration of benzene, issue
ChemE-as-Code/process-library#578, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` at ef715ff0 with cheme-as-code 1.13.0 (the version
the library CI pins). Core solves a loop with design specifications and component separators
(core ADR 0070) together with tear streams (ADR 0060); this entry uses both, so the whole
material balance is calculated by `cheme process propagate`. The energy balance is a script
(`scripts/balance.py`, library ADR 0027), as no property package of core covers the acid (L-2).
Templates: `vinyl-acetate-1` (structure, specifications, the balance-output script) and
`aniline-1`, the consumer of the product.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, Wikipedia, PubChem, the data packaged in `chemicals`
and `thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 091 042 A, V. Alexanderson, J. B. Trecek, C. M. Vanderwaart (American Cyanamid), filed 1977-08-19: Continuous adiabatic process for the mononitration of benzene, https://patents.google.com/patent/US4091042A/en | mixed acid 3-7.5 % HNO3, 58.5-66.5 % H2SO4, 28-37 % water; benzene up to about 10 % in excess (1.05 in Examples 4-9); four stirred reactors in series at superatmospheric pressure; mixed acid at 80-120 C, at most about 145 C; Example 1: feed 90 C with 5.2 % HNO3, 62.5 % H2SO4, outlets 132-136 C, 91 to 99.5 % conversion, spent acid 65 % flashed under vacuum at 90 C and 60 mmHg to 68 % with the heat of reaction and recycled; DNB below 500 ppm (below 100 ppm in Examples 1-3), dinitrophenol and picric acid about 0.1 % each; sodium carbonate wash in four counter-current stages; excess benzene steam-stripped and recycled | read (Google Patents); patent, facts only | D-001, D-004, D-005, D-009 check |
| SRC-2 | US 5 313 009 A, A. A. Guenkel, J. M. Rae, E. G. Hauptmann (NRM International Technologies), priority 1990-01-04: Nitration process, https://patents.google.com/patent/US5313009A/en | plug-flow pipe nitrator with static mixing elements, optionally followed by a stirred back-mix stage; 0.5-3 % HNO3 (examples 2.8-3.0 % with 68-72 % H2SO4), benzene in 0.5-25 % molar excess; inlet 97-120 C, at most 120-135 C; about 25 s for 90 % and 70 s for essentially full conversion; atmospheric separator from which the nitrous gases are vented; vacuum flash concentrator returning about 71 % acid; feeds preheated with waste heat of the washing and stripping; by-products of the crude (DNB 50 ppm, nitrophenols 1700-4500 ppm) | read (Google Patents, first 100 000 characters); patent, facts only | D-001, D-005, D-009 |
| SRC-3 | US 9 227 909 B2, T. Knauf, J. Muennig, J. Schmiedler (Bayer MaterialScience), priority 2012-10-10: Method for the continuous production of nitrobenzene, https://patents.google.com/patent/US9227909B2/en | adiabatic nitration with benzene excess, the acid concentrated and recycled, the excess benzene recycled; acid, alkaline (NaOH) and neutral washes; distillation at 220-480 mbar top pressure, 100-200 C bottoms (160-180 C preferred), below 100 ppm water; crude with about 100-300 ppm DNB and 1500-2500 ppm nitrophenols, picric acid 10-50 % of them; the off-gas scrubbed with nitrobenzene to recover its benzene (Example 5 at 42 t/h: 0.5 kg/h lost), NOx removed after the scrubbing because of the benzene/oxygen explosive limits | read (Google Patents); patent, facts only | D-004, D-005, D-008, D-010 |
| SRC-4 | US 9 302 978 B1, A. Mairata, T. Knauf (Covestro), priority 2013-04-29: Process for the preparation of nitrobenzene by adiabatic nitration, https://patents.google.com/patent/US9302978B1/en | benzene 2-20 % over theory (5-10 % preferred; 6 % in the examples); tube reactor with dispersing elements, product at about 130 C; crude cooled to about 40-50 C before washing; one or two acid washes, one or two alkaline washes (NaOH preferred), two to four neutral washes with an electrophoresis step in the last; a rectifying column takes water and benzene overhead, the benzene recycled | read (Google Patents); patent, facts only | D-005, D-006, D-007 |
| SRC-5 | Wikipedia, Nitrobenzene, https://en.wikipedia.org/wiki/Nitrobenzene | made by nitrating benzene with mixed acid, dH = -117 kJ/mol, "one of the most dangerous processes" for its exothermicity; about 95 % hydrogenated to aniline; melting point 5.7 C, boiling point 210.9 C, flash point 88 C, autoignition 480 C, 0.19 g/100 ml in water at 20 C; H301, H311, H331, H351, H360, H372, H412 | read; CC BY-SA, facts only | D-001, D-009, D-010 |
| SRC-6 | US 7 344 650 B2, T. Knauf, F.-U. von Gehlen, W. Dohmen, J. Schmiedler (Bayer MaterialScience), priority 2004-04-10: Process for the working-up of waste waters containing aromatic nitro compounds, https://patents.google.com/patent/US7344650B2/en | acid wash at 0.5-2 wt% H2SO4 then alkaline wash; the alkaline wash water with 100-3000 ppm benzene, 1000-10 000 ppm nitrobenzene and 2000-25 000 ppm nitrophenolates at pH 10-14; undissolved organics settled and recycled (1200-3000 ppm nitrobenzene, 100-1000 ppm benzene left), optionally stripped, then thermal pressure decomposition at 150-500 C (270-290 C preferred), 50-350 bar (70-130), 5-120 min (15-30) without oxygen, nitrophenolates below 5-10 ppm, then biological treatment; Example 3: 13 568 ppm nitrophenolates, 1.7 wt% NaOH; Example 4: 12 250 ppm, 1.0 wt% NaOH | read (Google Patents); patent, facts only | D-006, D-007, D-010, D-011 |
| SRC-7 | US 7 763 759 B2, T. Knauf, A. Racoes, W. Dohmen, A. Rausch (Bayer MaterialScience), priority 2008-09-24: Continuous process for the manufacture of nitrobenzene, https://patents.google.com/patent/US7763759B2/en | mixed acid at least 3.0 % HNO3 and 67.0 % H2SO4 (3.0-5.0 and 67-75 preferred; examples 2.3-3.7 % HNO3 with 67.0-68.0 % H2SO4); start temperature 100-102 C, end 123.6-137.3 C; 7 % benzene excess; tubular reactor with tantalum dispersing elements; space-time yield above 5 t/(m3 h) (examples 4.3-6.0); 99.07-99.6 % of the nitric acid converted at the outlet; condensate of the flash with 0.06 wt% HNO3, about 0.2 % of the nitric acid; crude with 2079-2127 ppm nitrophenols, 239-354 ppm picric acid, 153-224 ppm DNB | read (Google Patents); patent, facts only | D-004, D-005, equipment list |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | CRC standard-state liquid heat capacities, J/(mol K): benzene 136.0, nitrobenzene 185.8, nitric acid 109.9, sulfuric acid 138.9, water 75.3; liquid formation enthalpies (CRC), kJ/mol: benzene 49.1, nitric acid -174.1, nitrobenzene 12.5, water -285.825 (ATcT); heats of vaporization (water 40.65 kJ/mol at 373.15 K, benzene 32.90, water 43.25 and nitrobenzene 53.93 at 315.4 K, nitric acid 38.77 at 373.15 K); vapour pressures: nitrobenzene boils at 447.7 K at 40 kPa, benzene and water together boil at 315.4 K at 35 kPa, water at 319.0 K at 10 kPa; normal boiling points | open-source packages queried 2026-12-02; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (the CRC Handbook, ATcT, VDI, the property correlations) were not read here | balance.py, materials, D-008, D-009 |
| SRC-9 | US 8 729 309 B2, T. Knauf, A. Racoes, A. K. Rausch, D. Wulf (Bayer), priority 2010-07-28: Method for producing nitrobenzene by adiabatic nitration, https://patents.google.com/patent/US8729309B2/en | crude at above 100 to 145 C; spent acid flashed at 60-120 mbar; three-stage counter-current washing at 20-95 C, nitrophenols below 200 ppm after washing; benzene distillation at 0.05-1.0 bar(a) (0.1-0.5 preferred), 3-40 theoretical plates, about 100 ppm benzene left, recycle benzene below 4 % nitrobenzene; simulated energy of the distillation after washing (40 to 170 C, 350 mbar): 39.2 kW per t/h of nitrobenzene, 18.9-37.4 kW per t/h in the integrated variants | read (Google Patents); patent, facts only | D-005, D-008, benchmark context |
| SRC-10 | US 12 180 135 B2, T. Knauf, M. Kalem, C. Drumm, A. Racoes (Covestro), priority 2019-04-17: Process for the continuous production of nitrobenzene, https://patents.google.com/patent/US12180135B2/en | benzene 2-40 % over theory; mixed acid at least 2.0 % HNO3 and 66 % H2SO4 (2.0-4.0 and 66-75 particularly); adiabatic reactor 98-140 C; gas and phase separators 50-100 mbar above ambient; three reactors into one separator, each about 250 t/h aqueous and 14 t/h organic phase | read (Google Patents, first 100 000 characters); patent, facts only | D-005, equipment list |
| SRC-11 | PubChem CID 145068 (PUG REST); ChEBI | nitric oxide: NO, InChIKey MWUXSHHQAYIFBG-UHFFFAOYSA-N; CHEBI:16480 | read | registry |
| SRC-12 | processes/btx-1, nitric-acid-1, sulfuric-acid-1, chlor-alkali-1, aniline-1, 4-aminophenol-1 (this library) | the feeds' grades (benzene 99.8 % or more, nitric acid 60 wt%, sulfuric acid 98.5 wt%, caustic soda 50 wt%); aniline-1 takes 33 222 kg/h of nitrobenzene at 500 kPa(a) and 313 K, 4-aminophenol-1 178.7 kg/h | library, internal | D-002, D-003, D-011 |
| SRC-13 | Wikipedia, Picric acid, https://en.wikipedia.org/wiki/Picric_acid | an explosive; its metal salts can be more sensitive than the acid; picrate build-up on metal is an explosion hazard; stored wet | read; CC BY-SA, facts only | D-010 |
| SRC-14 | Ullmann's Encyclopedia, Nitrobenzene and Nitrobenzene Derivatives; the EU BREF for Large Volume Organic Chemicals (2017); Gmitro and Vermeulen, Vapor-liquid equilibria for aqueous sulfuric acid (UCRL-10886, 1963) | - | not read (licensed, or not found in full text); leads for plant consumption figures | open inputs |
| SRC-15 | F. J. Zeleznik, Thermodynamic properties of the aqueous sulfuric acid system to 350 K, J. Phys. Chem. Ref. Data 20 (1991) 1157, https://doi.org/10.1063/1.555899 (NIST reprint https://srd.nist.gov/jpcrdreprint/1.555899.pdf) | Table 7 (pp. 1191 and 1193), at the spent acid's H2SO4 mole fraction 0.286 (68.6 wt%) and the circulating acid's 0.308 (70.8 wt%), interpolated: water's relative partial molar enthalpy -8.6 and -9.7 kJ/mol at 298.15 K, and -10.2 and -11.6 kJ/mol at 350 K relative to pure water at 350 K; -mu2/RT about 2.70 at 350 K for 0.308 (the x1 = 0 row at 0.110), so a water activity of about 0.075; heat capacity Cp/R 10.03 per mole of solution at x1 0.30 and 298.15 K (about 1.99 kJ/(kg K)) | read (scanned reprint, the two table pages); single values, facts only | D-005, D-009 |

## D-001 Route and boundary (2026-12-02)

Decided: continuous adiabatic nitration of benzene with mixed acid, as the open patents of the
licensors and producers describe it (SRC-1, SRC-2, SRC-7, SRC-3): C6H6 + HNO3 -> C6H5NO2 + H2O in
sulfuric acid, which forms the nitronium ion and binds the water. The heat of reaction stays in
the large circulation of acid, which leaves the nitrator hotter; a vacuum flash then evaporates
the water that came with the nitric acid and that the reaction formed, so the acid goes back at
its strength. The nitrator is a pipe with dispersing elements (SRC-2, SRC-7, SRC-4), the crude is
washed with acid, alkaline and neutral water (SRC-3, SRC-4) and stripped of the excess benzene,
which is recycled (SRC-9). Nitrobenzene is the precursor of aniline (about 95 % of it, SRC-5),
and this plant is sized for the library's aniline-1.

The boundary is the plant gate: benzene, nitric acid, sulfuric acid make-up and caustic from the
library's producers (btx-1, nitric-acid-1, sulfuric-acid-1, chlor-alkali-1), demineralised water
and utilities from the site; the off-gas, the acidic effluent and the alkaline wash water to the
site's treatment, which is outside the boundary and named in the LCI (D-011).

Rejected:
- **Isothermal nitration in cooled stirred tanks** (the older batch and continuous route, e.g.
  US 3 092 671, cited in SRC-10 at 49-66 C): the heat goes to cooling water and the spent acid
  must be reconcentrated with steam; the adiabatic route uses the heat of reaction for the
  concentration, runs faster and has displaced it in large plants (SRC-1, SRC-2).
- **A train of stirred reactors** (SRC-1) instead of the pipe nitrator: valid, but the newer
  sources (SRC-2, SRC-7, SRC-10) and the large plants use pipe reactors with dispersing
  elements, with seconds of residence and a small hold-up of nitrating mixture (D-010).
- **Vapour-phase nitration and nitration with nitrogen oxides or solid acids**: no open process
  data at this scale were found; not the industrial route.
- **Buying 65-70 % nitric acid** to avoid the steam of D-009: the library's nitric-acid-1 makes
  60 wt% acid, and linking the library's producer is the point of this entry. The effect of a
  stronger acid is quantified in D-009.

## D-002 Capacity, product and operating hours (2026-12-02)

283.5 kt/a of nitrobenzene in 8400 h (33.75 t/h), ASSUMED: aniline-1 takes 33.22 t/h and
4-aminophenol-1 0.18 t/h (SRC-12), so one plant covers both with about 1 % to spare; of the order
of a single world-scale train (SRC-3's Examples run 42 t/h). The design specification `rate`
holds the nitrobenzene component of the product at 283 500 t/a in 8400 h; the product stream is 33.76 t/h
with 99.96 wt% nitrobenzene, 200 ppm dinitrobenzene, 100 ppm benzene and 63 ppm water. The
dinitrobenzene stays in the product (no residue column is modelled): aniline-1 takes its feed as
pure nitrobenzene (its D-002), which is the difference.

Updated 2026-12-17 (process-library#1904, from the Rotterdam comparison #1887): the plant ran
8000 h/a (270 kt/a) while its consumer aniline-1 runs 8400 h/a (33.22 t/h, 279.0 kt/a), so the
two matched per hour but not per year: a year of aniline-1 needed more nitrobenzene than a year
of this plant made. The operating hours are now 8400 h/a, aniline-1's, so the annual capacity is
283.5 kt/a for the same 33.75 t/h. The annual demand is 279.0 kt/a (aniline-1) plus 1.4 kt/a
(4-aminophenol-1, 0.18 t/h in its 7920 h) = 280.5 kt/a, 1.1 % below the capacity. Every per-kg
value of the LCI is unchanged (the flowsheet is per hour); only the dataset's production volume
moves from 270.1 to 283.6 kt/a. Rejected: raising the hourly rate to 35.1 t/h at 8000 h, which
would change every stream for no gain, and editing aniline-1's hours (another entry's design).

## D-003 Feeds (2026-12-02)

The feeds are the library producers' products (SRC-12): benzene (btx-1, 99.8 % or more, taken as
pure; its toluene would give nitrotoluenes and its aliphatics collect in the recycle benzene,
not modelled), nitric acid 60 wt% (nitric-acid-1), sulfuric acid 98.5 wt% (sulfuric-acid-1) and
caustic soda 50 wt% (chlor-alkali-1). Their flows are not given: core's design specifications
solve them (D-005, D-007). Demineralised water: 5.0 t/h to dilute the caustic and 3.0 t/h to the
neutral wash (D-007).

## D-004 Reactions and by-products (2026-12-02)

R101 is a conversion reactor on the nitric acid (process/reactions.yaml shows the arithmetic):
99.8 % of the nitric acid it receives reacts, ASSUMED (SRC-7: 99.07-99.6 % at the pipe's outlet,
with about 0.2 % of the nitric acid found in the flash condensate; SRC-1: 99.5 %). The by-products
are set by the crude's composition, ASSUMED after SRC-7's examples: 200 ppm 1,3-dinitrobenzene
(standing for the dinitrobenzenes), 1800 ppm 2,4-dinitrophenol and 300 ppm picric acid on the
nitrobenzene formed (2100 ppm nitrophenols; SRC-7 2079-2127 ppm with 239-354 ppm picric acid;
SRC-3 100-300 ppm DNB and 1500-2500 ppm nitrophenols). The nitrophenols come from the oxidation
of benzene by nitric acid; the nitric acid reduced in it is written as nitric oxide, so the
element balance closes (the real nitrous gases are NO, NO2 and N2O, vented from the separator as
SRC-2 does). Per kg of product the reactions consume 0.516 kg HNO3; 99.2 % of it and 99.6 % of
the benzene end in the product.

## D-005 Nitration loop, separator and flash (2026-12-02)

Three design specifications (`specs:`, core ADR 0070) set the loop, solved with the two tears:
- `rate`: the nitric acid S2 for 283.5 kt/a in 8400 h (D-002);
- `excess`: the fresh benzene S1 for 1.06 mol of benzene per mol of nitric acid into the
  nitrator, ASSUMED 6 % (SRC-4's examples; SRC-7 uses 7 %);
- `acid`: the sulfuric acid make-up S3 for 3.2 wt% HNO3 in the mixed acid S4, as SRC-7's
  Example 3; the mixed acid then holds 67.1 wt% H2SO4 (SRC-7's examples 67.0-67.2 wt%). As the
  make-up replaces only the acid the crude entrains, this specification fixes the circulation:
  515 t/h of acid for 33.75 t/h of product, about 15 kg of mixed acid per kg of crude (SRC-10:
  250 t/h aqueous and 14 t/h organic per reactor, about 18).

The separator V101 is a component split, ASSUMED: the organics to the crude (their solution in
the spent acid not modelled), the nitric oxide to the off-gas with 3e-4 of the benzene (0.42 kg/h,
of the order of what SRC-3's Example 5 loses after scrubbing the off-gas with nitrobenzene; the
scrubber is part of the step, not drawn), and 0.5 wt% of spent acid entrained in the crude with
0.3 wt% water in all (both ASSUMED; the acid goes to the acid wash and is the make-up). The spent
acid (68.6 wt% H2SO4) is heated (E101, D-009) and flashed at 10 kPa(a) and 373 K (V102; inside
SRC-9's 60-120 mbar; SRC-1 flashes 68 % acid at 90 C and 60 mmHg). The pressure follows from
SRC-15: the leaving 70.8 wt% acid has a water activity of about 0.075 at 350 K, which with the
table's partial enthalpy (-11.6 kJ/mol) extrapolates to about 0.097 at 373 K, so about 9.8 kPa
of water over it (pure water 101.4 kPa); 10 kPa(a) is that equilibrium, rounded; the split takes 9.89 %
of its water and all of its nitric acid into the vapour, which returns the acid at 70.8 wt%. The
split's value is a design choice: it sets the circulating strength. Temperatures: the circulating
acid at the flash's 373 K (SRC-7's start temperature 100-102 C), feeds at 298 K. Pressures: the
pump P-101 gives 600 kPa(a) at the tee (the dispersing elements take 0.5-4 bar each in SRC-7),
the separator runs at 110 kPa(a) (SRC-10: 50-100 mbar above ambient).

Tears: the circulating acid S20 and the recycle benzene S30 (core ADR 0060); propagate's Broyden
solver converges them with the four specifications (with `caustic`, D-007) in one iteration
from the given initial values (`cheme.process-recycle`: worst residual below 1e-5 kg/h).

## D-006 Acid wash (2026-12-02)

The crude is cooled to 323 K (E-103; SRC-4: 40-50 C) and washed with the flash condensate in
W101, ASSUMED split: all the entrained sulfuric acid and the nitric acid go to the water
(0.63 wt% H2SO4 in it; SRC-6's acid wash runs at 0.5-2 wt%). The wash water leaves saturated,
with about 2000 ppm nitrobenzene and 500 ppm benzene (ASSUMED inside what SRC-6 measures in the
settled alkaline water, 1200-3000 and 100-1000 ppm; nitrobenzene's solubility is 1900 ppm at
20 C, SRC-5). The nitrophenols are left in the crude for the alkaline wash (ASSUMED: picric acid,
a strong acid, would partly go to the acid wash water in a plant). Using the condensate as the
acid wash water saves 16.5 t/h of fresh water; it goes to the effluent WWA.

## D-007 Alkaline and neutral wash; the wash waters (2026-12-02)

W102 takes the nitrophenols into dilute caustic as their sodium salts. The neutralisation is not
written as a reaction (the mass is the same; its heat, about 5 kW, is left out). The design
specification `caustic` sets the 50 wt% caustic S17 for 1.25 wt% NaOH in the wash water S22, of
which about 0.27 wt% is bound by the phenols and 1.0 wt% free, as SRC-6's Example 4. The
dilution water S18, 5.0 t/h (ASSUMED), gives 1.36 wt% nitrophenolates in the 5.2 t/h of wash
water, as SRC-6's examples (12 250-13 568 ppm). The neutral wash W103 takes 3.0 t/h of
demineralised water (ASSUMED, about 0.09 kg per kg of crude; SRC-4 runs two to three neutral
washes and an electrophoresis step, not modelled). Each wash leaves its water saturated (D-006)
and the crude with 0.3 wt% water.

The **alkaline wash water** WWB, 0.154 kg/kg, goes to the treatment of SRC-6: undissolved
organics settled and returned to the plant, stripping, thermal pressure decomposition at about
270-290 C and 70-130 bar for 15-30 min without oxygen, which takes the nitrophenolates below
5-10 ppm, then biological treatment. Outside the boundary; the LCI links it to the generic
wastewater proxy, which leaves this treatment out (D-011). The **acidic and
neutral effluent** WWA, 0.585 kg/kg (the acid wash water, the neutral wash water and the
column's water), is neutralised and treated biologically; a stripper recovering its dissolved
benzene and nitrobenzene (about 1.5 kg/t of product) is a next-stage option.

## D-008 Benzene stripping (2026-12-02)

C101 strips benzene and water from the washed crude under vacuum, ASSUMED split: 99.75 % of the
benzene, 98 % of the water and 0.1 % of the nitrobenzene overhead, leaving 100 ppm benzene and
63 ppm water in the bottoms (SRC-9: about 100 ppm benzene; SRC-3: below 100 ppm water). Top
35 kPa(a) (SRC-3: 220-480 mbar), bottoms 40 kPa(a) at nitrobenzene's boiling point 447.7 K
(SRC-8; SRC-3: 160-180 C preferred); 3-40 theoretical plates in SRC-9, reflux 1 ASSUMED. The
overhead condenses at 313 K (benzene and water together boil at 315.4 K at 35 kPa, SRC-8) and is
decanted: 1.41 t/h of recycle benzene with 2.4 wt% nitrobenzene (SRC-9: below 4 %) back to the
nitrator, 0.10 t/h of water to the effluent. SRC-9 strips the benzene from the hot crude before
the washes to save heat; this entry keeps the conventional order of SRC-3 and SRC-4 (its
energy is small, D-009).

## D-009 Heat and power: every energy flow (2026-12-02)

No step asks core for a duty: the nitrator is adiabatic (`process/simulation.yaml`), and core
has no property package for the acid (L-2). `scripts/balance.py` (balance-output contract,
library ADR 0027) gives every duty and power and the temperatures core does not derive (L-4),
on one basis: liquids from 298.15 K at the constant mass heat capacities of SRC-8 (the nitro
by-products at nitrobenzene's, ASSUMED), mixtures by mass-weighted sum (ideal mixing, ASSUMED),
vapours through their heats of vaporization at their temperature (SRC-8).

- **Nitration.** -117 kJ/mol of nitrobenzene formed in mixed acid (SRC-5), 8.92 MW; the side
  reactions' heats are left out. The pure-liquid formation enthalpies give -148.3 kJ/mol (SRC-8);
  the difference is the heats of solution of the acids, which are not tabulated in an open source
  read here. Check: with this basis SRC-1's Example 1 (5.2 % HNO3, 90 C feed) gives a rise of
  about 39 K against the 46 K it reports, so the ideal-mixing heat capacity of the acid is some
  15 % too high and the nitrator's outlet here, 396.8 K, is likely a few kelvin low (SRC-7's
  examples end at 123.6-137.3 C, this one at 123.6 C). SRC-15 confirms it: 30 mol% acid has
  Cp of about 1.99 kJ/(kg K) at 298 K against the 2.2 of ideal mixing; the acid's heat capacity
  from SRC-15 is a next-stage refinement. The steam below barely depends on it: the
  acid's sensible heat goes round the loop.
- **Water in the acid.** The 60 wt% nitric acid's water dilutes the acid at the tee and the
  flash takes it out again; both are counted with one partial heat of desorption of water from
  the acid, HDES = 10.9 kJ/mol: the negative of water's relative partial molar enthalpy in
  SRC-15 at 350 K (its highest temperature), 10.2 kJ/mol at the spent acid's 68.6 wt% and
  11.6 at the circulating 70.8 wt%, the mean over the flash's path (the value rises with the
  temperature, so at the flash's 373-412 K it is likely somewhat higher). The tee releases
  1.95 MW; the flash needs it back on all the water it evaporates.
- **Flash and steam (Q1).** The flash evaporates 16.5 t/h of water at 373 K, which with its heat
  of desorption needs 13.1 MW beyond the spent acid at 373 K; the acid leaving the nitrator
  brings 8.0 MW of it, and **E-101 adds 5.14 MW of LP steam** (600 kPa(a), 432 K; the acid to
  412 K). The deficit comes from the feed: 60 wt% nitric acid brings 0.34 kg of water per kg of
  product. Q1 moves by 0.075 MW per kJ/mol of HDES: 4.97 MW at SRC-15's 298 K value for the
  spent acid (8.6 kJ/mol), 5.19 MW at its 350 K value for the circulating acid (11.6); with
  65 wt% nitric acid about
  1.4 MW less water heat. The sources say the heat of reaction concentrates the acid (SRC-1,
  SRC-2); their nitric acid strength was not stated in the passages read, so no deficit is
  claimed for them.

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 5139.2 | E-101: the flash's need less S9's heat above 373 K (above) |
| Q2 | 11482.4 | E-102: the flash vapour condensed at 10 kPa(a) and cooled to 313 K |
| Q3 | 1107.4 | E-103: the crude from 396.8 to 323.15 K |
| Q4 | 1532.9 | E-104: the bottoms from 447.7 K to 30 K above the column feed (339.4 K); the feed to 411.9 K |
| Q5 | 472.2 | C-101's condenser: top vapour twice the decanted top product (reflux 1) at 315.4 K, to 313 K |
| Q6 | 899.9 | C-101's reboiler on MP steam 1500 kPa(a): the column's balance with Q5 |
| Q7 | 371.8 | E-105: the product from 339.4 to 313.15 K |
| P1 | 74.6 | P-101: 515 t/h at 1615 kg/m3 (ASSUMED) over 590 kPa, efficiency 0.70 |
| P2, P3, P4 | 75, 100, 50 | the flash's vacuum pump; the wash and effluent pumps; C-101's vacuum system and the reflux and product pumps (P3 and P4 split an ASSUMED 150 kW lump, D-012) |

The script also gives the temperatures of the mixed acid S4 (374.1 K), the benzene S5 (299.1 K),
the nitrator's outlet S6 and with it S8 and S9 (396.8 K), the heated acid S10 (412.0 K), the
washes' outlets (317.6, 312.0 and 309.4 K), the dilute caustic S19, the effluent S33, the
column feed S26 and the cooled bottoms S31; the flowsheet takes them from it. Heats left out,
each below about 25 kW: the make-up acid's dilution, the caustic's dilution, the acids'
dilution in the acid wash, the phenols' neutralisation. C-101's reboiler, 26.7 kWh per t of
product, compares with SRC-9's simulated 18.9-39.2 kW per t/h for the distillation of a washed
crude. Per kg of product: 0.152 kWh LP and 0.027 kWh MP steam, 0.398 kWh to cooling water
(85 % of it the flash condenser), 0.009 kWh of electricity. Heat recovery from the crude cooler
or the product to the feeds (SRC-2) is a next-stage option: the crude cooler's 1.1 MW would
cover a fifth of Q1.

## D-010 Hazards (2026-12-02)

- **Runaway of the nitration.** The nitration is strongly exothermic, "one of the most dangerous
  processes" of the industry (SRC-5). In the adiabatic loop the circulating acid is the heat
  sink: at about 15 kg of mixed acid per kg of crude the mixture rises about 23 K (to 397 K). The rise
  scales with the nitric acid per kg of acid: a loss of acid circulation while nitric acid and
  benzene keep flowing, a mis-set ratio or a too-strong mixed acid takes it up; half the
  circulation roughly doubles the rise, to about 145 C, where SRC-1 sets its maximum and above
  which dinitration and oxidation grow and the nitro compounds' own decomposition comes nearer. A
  loss of dispersion lets nitric acid and benzene accumulate and react later in the separator.
  Core's thermal screening (`reactor-hazards`) needs a rate law; the conversion reactor has none
  and no open kinetics were read, so no screening is run (L-3). For the next stage: the nitric
  acid fed in ratio to the measured acid circulation, trips of the nitric acid and the benzene
  on low acid flow, high nitrator temperature and low pressure drop of the dispersing elements,
  the pipe's small hold-up (about 66 s, equipment list) as an inherent limit, the decomposition
  onset of the crude with its nitrophenols from calorimetry.
- **Nitrophenols and their salts.** Picric acid is an explosive and its metal salts can be more
  sensitive; picrate deposits on metal are an explosion hazard; it is kept wet (SRC-13). The
  alkaline wash water carries 1.36 wt% sodium nitrophenolates (D-007): it is never evaporated
  to dryness, its lines and tanks are kept free of deposits, and it is treated by thermal
  pressure decomposition, which destroys the nitrophenolates (SRC-6), before biological
  treatment. 2,4-Dinitrophenol is acutely toxic as well.
- **Benzene and nitrobenzene.** Benzene is a carcinogen and highly flammable; nitrobenzene is
  toxic by every route, absorbed through the skin, suspected of carcinogenicity and of damage
  to fertility (H301, H311, H331, H351, H360, H372; flash point 88 C, SRC-5). The off-gas of the
  separator carries benzene with nitrous gases: SRC-3 scrubs the benzene out with nitrobenzene
  before the NOx treatment because of the explosive limits of benzene with oxygen.
- **Acids and nitrous gases.** Hot 67-71 wt% sulfuric acid with nitric acid is corrosive (lined
  equipment, tantalum elements, to be confirmed); the nitrous gases are toxic. The vacuum
  flash and the column run below atmospheric pressure: air ingress into the benzene-bearing
  column is a next-stage item.

## D-011 Preliminary gate-to-gate LCI (2026-12-02)

`lca/lca.yaml` takes every exchange of the design case per kg of product (`cheme assess lca
--write`). In the Atlas LCI (`scripts/build_lci.py`), lca/mappings.yaml links the benzene to
btx-1, the nitric acid (60 wt%, by mass of solution) to nitric-acid-1, the sulfuric acid make-up
to sulfuric-acid-1 and the caustic (50 wt%, by mass of solution) to chlor-alkali-1, the steam as
heat (kWh) and the wash water to deionised water; the shared lci/mappings.yaml links electricity,
cooling water and both effluents (the wastewater proxy per kg). For the alkaline wash water WWB
that proxy (average treatment) leaves out the thermal pressure decomposition it needs, so its
burden is understated; a treatment entry for it is an open input. Order of magnitude of what is
missing: heating the 5.2 t/h to about 280 C with 70-80 % heat recovery takes roughly 0.25-0.35 MW,
about 0.01 kWh per kg of nitrobenzene against the 0.179 kWh of steam counted, and the proxy does
not represent the nitrophenolates' COD. The one Atlas gap is the
off-gas OFFG (no mapping for a NOx waste gas). The core study (`cheme assess lca`, lca/gaps.csv) links no background,
so there every exchange is listed as missing with the activity it should connect to. One
product, no allocation. The neutralisation chemicals of WWA and the vents of the vacuum pumps
are not inventoried (named in lca.yaml).

Consumers linked in the same change: aniline-1's and 4-aminophenol-1's `feed:NBF` now take this
dataset (their lca/mappings.yaml); paracetamol-1's 4-aminophenol is linked to 4-aminophenol-1,
which closes its nitrobenzene through that producer. Their own `lca.yaml` texts are left as
they are (rewriting their datasets is their own change).

## D-012 DWSIM as primary simulator for the organic side (2026-12-16)

Decided: `cheme process simulate` (DWSIM 9.0.5, Peng-Robinson) models the benzene-stripping
block DIS: the feed/bottoms exchanger E-104, the vacuum column C-101 (Fenske-Underwood-Gilliland
shortcut, total condenser, 35/40 kPa(a), keys benzene and nitrobenzene with the end specs of
D-008 as mole fractions: 160 ppm benzene in the bottoms, 1.16 mol% nitrobenzene in the overhead),
the decanter V-103 (a specified split, DWSIM's flash is VLE only) and the product cooler E-105
(core's ADR 0110/0113: DWSIM is the primary simulator). The package follows from the selection
recorded in `process/simulation.yaml` (polar, a second liquid expected, no fitted interaction
parameters, below 10 bar): the recommended activity-coefficient model with a liquid-liquid flash
is not run by the route, so Peng-Robinson is the recorded substitute, to be confirmed by the
reviewer. Known weak spots (ADR 0113): no liquid-liquid equilibrium (the benzene/water and
nitrobenzene/water splits of the overhead and the water in the washed crude are stated, not
predicted), no fitted binary parameters, 1,3-dinitrobenzene (a solid at room temperature) enters
as a liquid compound, the shortcut method gives stages and reflux minima only.

Excluded and kept on `cheme process propagate` and scripts/balance.py: the whole nitration loop
NIT (mixed acid tee, nitrator, separator, acid heater, flash, pump, vapour condenser) and the
washes WASH (acid, alkaline and neutral wash with H2SO4, HNO3 and NaOH in water). Sulfuric acid,
nitric acid and caustic with water are an electrolyte, which the DWSIM route refuses
(`cheme.process-sim-electrolyte`, L-2). The washed crude S24 enters the simulation as a boundary
stream with propagate's values.

Result: the model converges (feed/bottoms exchanger torn at S26, energy closure within
tolerance, the stated V-103 split imbalance is shown as such). Every flowsheet value is already
`assumed` or calculated by propagate and is protected, so `--fill` wrote no stream value; the run
is recorded in `process/simulation-run.json` and the differences show as `sim-deviation`
warnings. The comparison is DWSIM against the hand balance of scripts/balance.py (D-008, D-009),
not against a second simulator; each difference is classified by source as core's ADR 0113
requires. Nothing is propagated into balance.py, the flowsheet or the LCI: that is the owner's
decision, for which this entry gives the values.

Critical units (sized or costed from the value, equipment/equipment-list.yaml cites the duties):
**C-101** (reboiler and condenser duties), **E-104** (duty, hence area) and **E-105** (duty).
E-102, E-103 and the nitration units are outside the DWSIM model. The plant is therefore not
final: the C-101 reboiler and E-104 differences below are open.

| unit, quantity | script | DWSIM | difference | source | state |
|---|---|---|---|---|---|
| C-101 reboiler | 900 kW (Q6) | 1092 kW | +21 % | property data for part (E-104-type liquid enthalpy), the rest unexplained, see below | open, critical |
| E-104 duty | 1533 kW (Q4) | 1810 kW | +18 % | property data (constant liquid cp in the script) | open, critical |
| E-105 duty | 372 kW (Q7) | 391 kW | +5 % | property data, same cause | open, critical, small |
| C-101 condenser | 472 kW (Q5) | 486 kW | +3 % | agrees (same reflux, same top flow) | none |
| feed S26 leaving E-104 | 411.9 K | 419.6 K | +7.7 K | property data (E-104 chain) | open |
| bottoms S28 | 447.7 K | 450.8 K | +3 K | PR bubble point at 40 kPa(a) with the traces | small |

(The first run, before the pump P102 was drawn, gave 1094 kW; the figures are those of the
recorded run, `process/simulation-run.json`.)

**E-104 and the liquid cp.** The script (SRC-8) holds nitrobenzene's liquid heat capacity at the
handbook's constant 185.8 J/(mol K) (the `chemicals` CRCSTD value, the only method of the packaged
`HeatCapacityLiquid` for this compound at the reference temperature, returned at every T). The
exchanger's hot side (S34 at 451.1 K to S31 at 339.4 K, 33 760 kg/h, 99.97 mol% nitrobenzene,
so pure nitrobenzene is used for the estimator; this side is liquid throughout, which the cold
side may not be: its benzene-bearing crude at 419.7 K and 200 kPa(a) is probably partly
vaporised in DWSIM, so its sensible-heat cp cannot be read from the duty) carries 1810 kW in
DWSIM. That is an implied mean cp of 212.7 J/(mol K) (274.2 kmol/h, 111.7 K); the script's
constant 185.8 over its own range reproduces its Q4 (1532.6 against 1532.9 kW). The packaged
Rowlinson-Bondi estimator (critical data and acentric factor, 188.7 at 298.15 K against the
measured 185.8; Rowlinson-Poling 190.4) averages 212.2 over the hot side's range (1805 kW, 0.3 %
from DWSIM's duty); Rowlinson-Poling 214.0, Dadgostar-Shaw 204.7. Recomputed here with
`thermo` 0.6.1 (queried 2026-12-16, mean of 200 equally spaced temperatures); it agrees with the
independent review's 213.2 and 212.1 within 0.3 %. So for E-104 the constant-cp side is the
weaker one: DWSIM's duty is within about 0.3 % of a temperature-dependent estimate. Over the
crude's 310 to 450 K the estimator means are Dadgostar-Shaw 199.3 and Rowlinson-Bondi 208.4
(+7 % and +12 % over the script), so the size of the effect depends on the estimator. The
Dadgostar-Shaw group-contribution estimator gives 168 J/(mol K) at 298 K, 9 % below the
handbook value: it is not evidence for either side.
Both liquid enthalpies are estimates; no measured enthalpy of the mixture at 400 to 450 K was
found, so none of the numbers is validated.

**C-101 reboiler: isolation and the unexplained remainder.** A scratch run (not committed) with
E-104's cold outlet fixed at the script's 411.9 K gave a reboiler of 1229 kW and an exchanger
duty of 1673 kW, the condenser unchanged: the reboiler difference is not inherited from E-104's
hotter feed (a hotter feed lowers it). The column balance gives the reboiler as
Q6 = Q5 + (enthalpy of the products minus the feed): the script's difference Q6 - Q5 is 427.7 kW
(reproducible to 0.2 kW with constant-cp liquid enthalpy) and DWSIM's 606 kW (1092 - 486).
Substituting any temperature-dependent cp in the script's balance moves its 427.7 kW only to
424 to 446 kW (the independent review). Liquid cp therefore explains little of the reboiler: of
the +180 kW roughly 160 to 180 kW is something else. The candidate that fits in size is the
V-103 specified-split residual that the run states: -180.5 kW (enthalpy out minus in: the
split's two outlets carry 180.5 kW less than its inlet, which the plant closure takes as a
stated residual). A VLE-only Peng-Robinson treats the benzene and the water of the overhead,
subcooled at 317 K and 35 kPa(a) and immiscible, as one liquid phase, so the
mixing/demixing enthalpy of the pair appears in the column's top products and not in the
decanter's; that is a model artefact of the VLE-only flash, not vaporisation. This is the
arithmetic's candidate, not a proven cause: it was not tested (a DWSIM run with a
liquid-liquid-capable overhead is not available in the route). Do not read the +21 % as a
settled shortfall of the script's reboiler: the open input is the column's balance with an
immiscible-liquid model or measured data. ADR 0113: until then the more demanding result
(DWSIM's 1092 kW reboiler, 1810 kW exchanger, 391 kW product cooler) is the margin for sizing
and costing; both values are named in equipment/equipment-list.yaml, whose rows still use the
script's duties as the design values.

**Not a simulator difference: the overhead temperature.** The overhead (S27, S29, S30) is at its
predicted bubble point of 317 K at 35 kPa(a), while the flowsheet assumes 313 K. The assumption
was wrong, not the simulation: a total condenser cannot deliver a liquid colder than the
mixture's bubble point without subcooling. The 313 K reaches further than Q5: it is
`T_DECANT` in scripts/balance.py (line 84), which sets Q5 and the temperature of S30, the benzene
recycle into the nitration mixer M102 (effect on the mixer under 0.3 K), and it is the operating
basis of V103's specified split in simulation.yaml (now stated as the bubble point, 317 K).
Subcooling the overhead from 317 K to 313 K is about 6.5 kW including the reflux (the net
product alone is about 3 kW). The flowsheet, Q5 and the script stay unchanged; amending them to
317 K, or an explicit subcooler, is the owner's decision.

Pressures downstream of the column: the pump P102 (drawn for this run, 300 kPa(a), efficiency
0.65 and drive 0.95 ASSUMED) lifts the bottoms to the 300 kPa(a) that S31 states; DWSIM gives it
3.8 kW (shaft 3.6 kW), while P4 (50 kW) lumps the column's vacuum system and the reflux and
product pumps, so P4 stays a stated assumption and shows as a deviation; the pumps to 500 kPa(a)
(S32) and 650 kPa(a) (S30) and the effluent pump are not drawn.

The flowsheet change for this run: the electricity P3 of 150 kW (ASSUMED; column vacuum pump, wash,
reflux, product and effluent pumps) was attached to C-101 as a second reboiler-type energy stream,
which the simulation refuses. It is now split, ASSUMED, with no source for the split, which only
places the lump: P3 100 kW (wash and effluent pumps) to the effluent mixer M-201 in block WASH, and
P4 50 kW (column vacuum system, reflux and product pumps) to the new pump step P-102 in block DIS,
on the column bottoms (S28 to S34). The total (150 kW), the LCA exchange and the plant's power are
unchanged. The 100/50 split is an assumed division of a previously assumed 150 kW lump: it adds no
information. DWSIM computes only 3.8 kW for the bottoms pump against the 50 kW assigned to P4, a
13-fold gap, so most of what P4 stands for is not that pump (the column's vacuum system, the
reflux pump); a later reviewer should size the vacuum system separately. M-201 is a mixer: the wash pumps are not drawn as steps, so P3 hangs on it only to
place the power in WASH.

## D-013 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/nitrobenzene-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds the benzene-stripping block of D-012: the feed/bottoms exchanger E-104 (its cold side torn at S26), the shortcut column C-101 (DSTWU, 35/40 kPa(a), reflux 1.0, keys benzene and nitrobenzene with the D-008 end specifications as design specs), the decanter V-103 as a specified split (SEP), P-102 and the product cooler E-105; the nitration loop and the washes stay outside. Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: 1,3-dinitrobenzene is `M-DINITROBENZENE` (572.8 K against 569.2 K in DWSIM; the bare formula `C6H4N2O4` is not in the databank), `H2SO4` instead of the drafted `H2O4S`, `NAOH` instead of `HNAO`. Nitrobenzene (bare `C6H5NO2`, 485.0 K, the same as `NITROBENZENE`), benzene, dinitrophenol (`C6H4N2O5`, 554.5 K) and picric acid (`C6H3N3O7`, 628.3 K, the same as `PICRIC-ACID`) are the intended compounds; the phenols, the acids and the nitrous gas carry no flow in the simulated part. The model ends with no error and 1 warning (NaOH's vapour pressure at its normal boiling point looks unreasonable; NaOH carries no flow).

Temperatures, pressures and the specified split are authored by the case, so the check tests mixing and the column's split: it lists no difference (flows within 2.0 %: S29 +2.0 %, the others within 0.1 %; the largest mole-fraction difference is water in the column distillate S27, +0.0037). The duties are not mapped (they are `assumed` in the flowsheet); they and the column's minimum reflux are read from Aspen's report and set against the script's (scripts/balance.py) and DWSIM's values of D-012 by hand.

Classification (ADR 0113):
- C-101 reboiler (Q6): Aspen 898 kW, the script's 900 kW (-0.2 %), DWSIM's 1 092 kW (+21 % over the script). Aspen sides with the script: **property data**, and the cause named in D-012 is supported: DWSIM's reboiler excess came with the -180 kW residual of the specified-split V-103 (a VLE-only enthalpy of the benzene/water overhead), while Aspen's V-103 residual is -23 kW. Critical (reboiler and steam); sizing keeps DWSIM's 1 092 kW, the more demanding.
- E-104 (Q4, hot side 451 to 339 K): Aspen 1 796 kW, DWSIM 1 810 kW (-0.8 %), the script 1 533 kW (+17 %): **property data**, the script's constant liquid heat capacity of nitrobenzene (185.8 J/(mol K), D-012) is the weaker side: two equation-of-state runs and the temperature-dependent estimate (1 805 kW) agree within 1 %. Critical (area); sizing keeps 1 810 kW (DWSIM), the more demanding; the feed leaves E-104 at 419.8 K (Aspen) against 419.6 K (DWSIM), the script's 411.9 K being the low one.
- E-105 (Q7): Aspen 385 kW, DWSIM 391 kW, the script 372 kW (+3.6 %): within the threshold; sizing keeps 391 kW.
- C-101 condenser (Q5): Aspen 460 kW, DWSIM 486 kW (-5.3 %), the script 472 kW (-2.5 %): **property data**, heat of vaporization of the overhead; not critical beyond D-012; sizing keeps 486 kW.
- Minimum reflux: Aspen 0.206 (reflux 1.0 is 4.9 times it); DWSIM's value is in D-012's run. S28 bottoms nitrobenzene 0.99969 against 0.99926 (+0.0004): within the threshold.
- S27 water +0.0037 and S29 flow +2.0 % (the decanter water phase): **model choice**, the shortcut column's distribution of the non-key water (D-012's weak spot: no liquid-liquid equilibrium) with **property data**; not critical.

Open: D-012's critical items stay as they are, now with the Aspen values; no new issue. The tracker is #1942.

## D-014 C-101 as a rigorous column in Aspen RADFRAC, a shortcut in DWSIM (2026-12-19)

ADR 0118: `cheme process rigorous-spec C101` seeded the stripper from the shortcut run (D-008, D-012): **7 stages (1.1 x Gilliland's 5.293 stages, plus the condenser), feed stage 4 (Kirkbride), reflux ratio 1.0, bottoms 274.227 kmol/h**, total condenser, 35 / 40 kPa(a). **DWSIM does not solve it.** Fourteen set-ups end with "maximum number of iterations": 7 / 4 / 1.0 (the seed), 9 / 5 / 1.5, 10 / 5 / 2.0, 12 / 6 / 1.2, 15 / 7 / 1.0, 10 / 5 / 4.0, 10 / 3 / 0.5 (bottoms 274.5), 8 / 2 / 1.0, 20 / 10 / 2.0, 6 / 3 / 1.0, 7 / 3 / 2.0 and 6 / 2 / 3.0 (stages / feed stage / reflux ratio). Only 5 stages (feed 3, reflux 1.0) converged, and it misses both key fractions (benzene in the bottoms 0.0034 against 0.00016, nitrobenzene in the distillate 0.050 against 0.0116), so it is not a design. Water (a heteroazeotrope with benzene, no liquid-liquid split in DWSIM's flash, D-012) is the likely cause; not narrowed further. By ADR 0119 DWSIM keeps the shortcut column (D-012: the plant's stream values) and Aspen RADFRAC holds the rigorous design.

**Aspen Plus:** C-101 is a RADFRAC (`process/aspen/nitrobenzene-1.inp`: the DSTWU block and its two design specifications replaced by the drafted RADFRAC block; `.bkp` rebuilt, user name removed; the mapping `process/simulation.aspen-plus.yaml` is unchanged). The ends are a reflux ratio and the bottoms flow of the shortcut run, 274.227 kmol/h. Aspen's runs of the stage count and reflux (stages / feed / reflux, key fractions benzene in S28 and nitrobenzene in S27, limits 1.6e-4 and 0.0116): 7 / 4 / 1.0 (the seed) 1.0e-3 and 0.021; 6 / 3 / 1.0 1.7e-3 and 0.030; 5 / 3 / 1.0 3.5e-3 and 0.051; 8 / 4 / 2.0 3.5e-5 and 0.0101; 9 / 4 / 1.2 3.8e-5 and 0.0101; 10 / 5 / 1.0 7.8e-5 and 0.0106; **8 / 4 / 1.5 7.9e-5 and 0.0106, the final design**: 8 stages (the seed's 7 plus one), feed stage 4, reflux ratio 1.5 (1.5 x the shortcut's), bottoms 274.227 kmol/h. The purities are not relaxed: the seed misses them. The model runs with the 1 warning of D-013 and no error. Condenser 576.1 kW, reboiler 1 014.3 kW, top 311.4 K, bottom 450.8 K.

**Differences (ADR 0113).** Reboiler Q6: Aspen RADFRAC 1 014 kW against DWSIM's shortcut 1 092 kW (-7.1 %) and the script's 900 kW (+12.7 %); the stage-by-stage column needs 13 % more than D-013's DSTWU (898 kW, reflux 1.0) because it needs the 8th stage and reflux 1.5 for the keys: **model choice**, the reflux and the stage count of the design. Condenser Q5: 576 kW against DWSIM's shortcut 486 kW (+18.5 %), DSTWU 460 kW and the script's 472 kW (+22 %): **model choice** (reflux 1.5 against 1.0). Critical (reboiler and steam, condenser); sizing takes the more demanding value of each (ADR 0113): the reboiler stays at DWSIM's 1 092 kW, the condenser takes Aspen's 576 kW. S27 flow +0.1 %, water in S27 +0.0037, nitrobenzene in S28 +0.0005 and in S30 -0.0013, S29 +2.0 % (the decanter water phase): **model choice** (the rigorous column's distribution of the non-key water against the shortcut's, D-012's weak spot); not critical. The flowsheet's Q5 stays the script's value until DWSIM can hold this column (a rigorous DWSIM column would also need the water's liquid-liquid split). The Aspen run needs an AspenTech licence to repeat.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| feeds S1, S2, S3, S17 and every other flow and composition | propagate: specs, R101, separators, tears | reactions.yaml, the splits, the targets |
| Q1 to Q7, P1 to P3, the temperatures of S4, S5, S6, S8, S9, S10, S15, S16, S19, S21, S22, S24, S25, S26, S31, S33 | scripts/balance.py | any stream (rerun the script after propagate) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with four design specifications on feed flows: an annual component target, a mole
  ratio across two streams, two mass fractions (ADR 0070)
- `recovery:` component separators on seven steps (ADR 0070)
- `tears:` on two streams, converged with the specifications (ADR 0060)
- `reactor: conversion` with four reactions keyed on one component, and `mode: adiabatic` in
  process/simulation.yaml

## Core limits hit (each a candidate core issue)

- **L-1** No continuous column model in propagate: C-101 is a component split, its duties from the script on
  an ASSUMED reflux (as vinyl-acetate-1's L-1); D-012 cross-checks it with DWSIM's shortcut column.
- **L-2** No property package for the sulfuric acid, nitric acid and water electrolyte with the
  aromatics: no heats of mixing and dilution, no vapour pressure of water over the acid, no
  liquid-liquid split of the acid and the crude. The script takes the heat of desorption and
  the flash's pressure from SRC-15's tabulated values (by hand, at 350 K, the table's highest
  temperature); the acid's heat capacity is ideal mixing and the flash's split a design choice
  (D-005, D-009). The nitration's heat is the sources' effective value, not derived. Use case added to core's roadmap issue
  ChemE-as-Code/core#9 (electrolyte thermodynamics).
- **L-3** No thermal screening for a continuous adiabatic reactor without kinetics; the runaway
  is reasoned in D-010.
- **L-4** Propagate derives no temperature of a mixer or an adiabatic reactor without ideal-gas
  data, and none for liquids: the script solves them and the flowsheet takes them from it.
  Opened as ChemE-as-Code/core#399.

## Open inputs

- SRC-15's values above 350 K (the flash runs at 373-412 K) and its heat capacity of the acid in
  place of ideal mixing (D-009).
- Kinetics of the nitration in the pipe nitrator from an open source, for the thermal screening.
- The crude's decomposition onset with its nitrophenols (calorimetry).
- The nitric acid strength the sources' self-sufficient concentration assumes.
- A stripper on the acidic effluent; heat recovery from the crude and the product to the feeds.
- A treatment entry for the alkaline wash water (thermal pressure decomposition), to replace the
  generic wastewater proxy (D-011); a NOx waste-gas treatment mapping for the off-gas.

## Amendment 2026-12-03: btx-1 upgraded to Tier 2 (process-library#633)

btx-1's hand-written Tier 1 dataset (`lca/datasets/btx-reformate-extraction.yaml`) is replaced
by the dataset of its concept flowsheet. The benzene link in `lca/mappings.yaml` now names
`processes/btx-1/lca/dataset.yaml`, `product:BENZENE`: the same product of the same route, kg for kg,
still a co-product by mass allocation; its stated grade is 99.89 wt% benzene, inside the LVOC BREF's 99.8 to 99.95 %, taken as pure here as
before (btx-1 DESIGN.md D-011). This plant's own study does not read the link; `cheme assess
lca --check` is current.
