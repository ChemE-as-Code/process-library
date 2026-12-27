# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
1,3-Butadiene by extractive distillation of a steam cracker's crude C4 cut with aqueous NMP,
issue ChemE-as-Code/process-library#615, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0, and the
Tier 1 entry of this folder (`process.yaml`, `README.md`, a hand-written LCI dataset on US EPA's
typical cut, BASF's recovery bound and IEA energy averages; PRs #381 and #501). This change keeps
that entry's id, registry slugs, feed composition, sources and its consumers' links, and replaces
its dataset with one written from a flowsheet (D-012 lists what changed). Templates:
`tert-butanol-1` and `mtbe-1` (the C4 raffinate they take from here, the balance-output script),
`vinyl-acetate-1` (structure and register). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US EPA (1996) Locating and Estimating Air Emissions from Sources of 1,3-Butadiene, EPA-454/R-96-008 | section 4.1, Table 4-3 (typical C4 co-product of naphtha cracking, wt%: 1,3-butadiene 39.30, isobutene 29.0, 1-butene 9.6, trans-2-butene 7.5, cis-2-butene 4.7, n-butane 6.8, isobutane 1.6, propadiene 0.53, propyne 0.65, vinylacetylene 0.11, 1,2-butadiene 0.08, ethylacetylene 0.05, dimethylacetylene 0.08); Table 4-5 (butadiene from process vents 0.0034 to 0.0275 kg/Mg, mean 0.0157, and from wastewater 0.00034 to 2.2 kg/Mg, mean 0.468; factor rating E); pp. 4-6 to 4-13 (generalized recovery unit, residues to flares) | read by the Tier 1 entry and its audit (#501), not re-read; US government document | D-003, D-010 |
| SRC-2 | US 7 226 527 B2, BASF (priority 2001, granted 2007): Method for recovering crude 1,3-butadiene by extractive distillation from a C4 cut, https://patents.google.com/patent/US7226527B2/en | prior art (DE-A 27 24 365): three columns, the main scrubber (C4 vapour against NMP, butenes and butanes overhead), the countercurrent column (its upper part strips the butenes back, the butadiene-rich vapour with the C3 acetylenes, 1,2-butadiene, cis-2-butene and C5 drawn off at its transition to the after-scrubber, its lower part partly degasses the NMP), the after-scrubber (NMP holds the C4 acetylenes back, crude butadiene overhead), the degasser (fully degassed NMP at the bottom, its gas compressed back to the countercurrent column, the C4 acetylenes as a side draw through a small water scrub with partial condensation on cooling water to limit solvent losses); typical C4 ranges (butadiene 30-60, vinylacetylene 0.1-3, ethylacetylene 0.1-2 wt%); NMP with 7 to 10, particularly 8.3 wt% water; crude butadiene at least 80 wt% butadiene | read (Google Patents, via fetch summaries, 2026-12-03); patent, facts only | D-001, D-004 to D-006 |
| SRC-3 | US 6 337 429 B1, BASF (priority 1998, granted 2002): Method for separating a C4-hydrocarbon mixture, https://patents.google.com/patent/US6337429B1/en | example: NMP with about 8.3 wt% water at 38 degC; 165 000 kg/h of solvent to the first extraction zone for 15 000 kg/h of C4 feed (with 40.0 wt% butadiene, 0.15 propyne, 0.75 vinylacetylene); solvent ratio 5:1 to 20:1 in that zone (description); the first extraction column at 4.5 bar and 41.5 degC on plate 1; desorption at 1.52 bar, bottom limit 150 degC; the washed gaseous product about 160 ppm(wt) NMP after a 2-plate water wash; column 160 (crude butadiene, propyne overhead) 46 plates, 7 bar, 46.6 degC, hydrocarbon back-flow 6130 kg/h, 761 kW, propyne in its top held below 50 vol% for safety; column 170 (final) 45 plates, 4.2 bar, 39.3 degC, back-flow 11 197 kg/h, 1671 kW, its bottoms preset at 25 wt% butadiene; product specification at least 99.6 wt% butadiene, 10 ppm propyne, 50 ppm 1,2-butadiene, below 5 ppm C4 acetylenes; lean solvent passes heat exchangers on its way back (one of them 1671 kW, the final column's energy) | read (Google Patents, via fetch summaries, 2026-12-03); patent, facts only. It separates four fractions (butanes, butenes, butadiene, acetylenes), more than this plant | D-004, D-005, D-007, D-008 |
| SRC-4 | US 7 132 038 B2, BASF (granted 2006): Method and device for the distillation of crude 1,3-butadiene, https://patents.google.com/patent/US7132038B2/en | example: 11 027 kg/h of crude butadiene (99.44 wt% butadiene, 0.27 cis-2-butene, 0.14 1,2-butadiene, 800 ppm propyne, 49 ppm 1-butyne, 82 ppm C4 acetylene, 49 ppm isobutene, 28 ppm n-butene, 17 ppm isobutane, 13 ppm trans-2-butene, 9 ppm n-butane, 48 ppm C5, 405 ppm water) to one dividing-wall column at 5.5 bar, heating power 4778 kW; the conventional two-column work-up: propyne overhead at about 7 bar, 1,2-butadiene and C5 at the bottom at about 4.5 bar; the dividing wall claims 16 % lower energy cost | read (Google Patents, via a fetch summary, 2026-12-03); patent, facts only | D-004, D-007, D-008 |
| SRC-5 | US 9 744 475 B2, Lummus Technology (priority 2012, granted 2017): Butadiene extraction process, https://patents.google.com/patent/US9744475B2/en | NMP with 0 to 20, preferably 8 to 8.5 wt% water among the solvents; conventional design (FIG. 1, Table 1): rectifier reboiler 9.588 x 10^6 kcal/h heating the rectifier bottoms from 76 to 120 degC with a 150 degC heating medium, the "degasser inlet flash" row 1.163 (22 101 kg/h, 120 to 104.5 degC; the conventional design names no feed heater) and degasser reboiler 9.168 x 10^6 kcal/h, 19.919 in all, the rectifier reboiler the largest part, degasser at about 0.7 kg/cm2 gauge with about 105 degC at the top and 149-150 degC at the bottom, lean solvent 311 433 kg/h, rich solvent dissolved gas 68 783 kg/h, recycle compressor (screw or centrifugal) 31 256 kg/h at a ratio of 3.42 and 799.2 kW, about 58 % of the dissolved gas degassed in the rectifier step; vinylacetylene below 20 mol% in a degasser at high temperature; degasser reboiler on MP steam, the invention's degasser feed heater on LP steam at 150 degC | read (Google Patents, via fetch summaries, 2026-12-03); patent, facts only. The heating medium of the conventional rectifier reboiler is not named: read here as the lean solvent from the degasser at 150 degC (the invention heats it with the lean solvent at 120 degC) | D-005, D-008, D-009 |
| SRC-6 | US 7 994 378 B2 (Wang, Zhao, Wang; granted 2011): Process of butadiene-1,3 extraction, https://patents.google.com/patent/US7994378B2/en | conventional extraction (DMF example; the invention said to apply to NMP and acetonitrile too): the vinylacetylene off-gas about 50 % vinylacetylene and 30 % butadiene, diluted with butane and butylene for safety, mostly flared, its safe operation below 50 % concentration and under 0.075 MPa partial pressure; the methylacetylene off-gas about 35 % propyne and 65 % butadiene; butadiene in the butane/butylene at most 0.3 %; overall butadiene yield about 97 % | read (Google Patents, via a fetch summary, 2026-12-03); patent, facts only; the basis of the percentages (mass or mole) is not stated: read as mass, ASSUMED | D-004, D-006, D-007, benchmarks |
| SRC-7 | US 7 393 992 B2, BASF (granted 2008): Method for working up crude 1,3-butadiene, https://patents.google.com/patent/US7393992B2/en | acetylenes diluted (there with 1,3-butadiene) to below 30 mol%, generally sufficient against spontaneous decomposition | read (Google Patents, via a fetch summary, 2026-12-03); patent, facts only | D-006, D-009 |
| SRC-8 | US 4 237 330 A / EP 0 007 571 B1, BASF (1980): butadiene from a C4 stream containing oxygen | NMP with particular advantage as the selective solvent, two extractive distillation zones in series; oxygen in the feed causes polymer fouling and is stripped ahead of the extraction; polymerisation inhibitors such as sodium nitrite may be added | read (Google Patents, EP 0 007 571 B1, via a fetch summary, 2026-12-03); patent, facts only | D-005, D-009 |
| SRC-9 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid and ideal-gas heat capacities, heats of vaporization, vapour pressures and saturated liquid volumes (HeatCapacityLiquid, HeatCapacityGas, EnthalpyVaporization, VaporPressure, VolumeLiquid) in scripts/balance.py; steam saturation (IAPWS-95); lower heating values from the formation enthalpies (chemicals.combustion, D-011) | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (ATcT, CRC, API TDB, Yaws, the TRC tables, DIPPR 801 by way of Perry's, IAPWS) were not read here | materials, scripts/balance.py, D-008, D-011 |
| SRC-10 | Saygin et al. (2009) IEA Information Paper, Tables 1 and 13; Neelis et al. (2007) Energy 32:1104-1123, Table A1 | C4 separation: IEA Western European average 0.7 GJ/t electricity and 7.3 GJ/t steam, best practice 0.5 and 6.7 GJ/t; Neelis et al. 0.90 GJ/t electricity and 6.43 GJ/t steam (2000), 10 to 30 % uncertainty | read by the Tier 1 entry (2026-11-05), not re-read; the Tier 1 dataset's energy, now benchmarks only | D-012, D-013 |
| SRC-11 | BASF SE, Butadiene extraction technology (manufacturer web page), https://www.basf.com/cn/en/products/chemicals/Intermediates/solutions/butadiene-extraction | yield above 98 %, purity above 99.7 %, about a third of the world's extraction plants on its NMP process, four to eight years between turnarounds, NMP consumption cut by up to 90 % or more against competing technologies | read by the Tier 1 entry (2026-11-05), not re-read; manufacturer's claims | D-001, D-005, benchmarks |
| SRC-12 | American Chemistry Council: Overview - 1,3-Butadiene Physical and Chemical Properties (about 2024), https://americanchemistry.com/content/download/17025/file/Overview-1-3-Butadiene-Physical-and-Chemical-Properties.pdf; NIOSH Pocket Guide, 1,3-butadiene, https://www.cdc.gov/niosh/npg/npgd0067.html; ASTM D1157-23 (public summary), https://store.astm.org/d1157-23.html | ACC: steam cracking over 96 % of world butadiene in 2022, extraction processes in use (aqueous NMP, DMF, acetonitrile, methoxypropionitrile/furfural), TBC added against peroxides, pressurised spheres without working losses, flash point -76 degC, autoignition 420 degC; NIOSH: LEL 2.0 %, UEL 12.0 %, potential occupational carcinogen, explosive peroxides on exposure to air, inhibitor against self-polymerisation; ASTM: TBC commonly added to commercial butadiene at 50 to 250 mg/kg | read (2026-12-03); public documents, facts only | D-001, D-007, D-009 |
| SRC-13 | Commission Regulation (EU) 2018/588 (REACH Annex XVII, entry 71, NMP), https://eur-lex.europa.eu/eli/reg/2018/588/oj; ECHA guidance on entry 71 | NMP restricted at 0.3 % or more unless the conditions (exposure below the RAC's DNELs) are met; ECHA: NMP is toxic for reproduction, category 1B, and irritates the respiratory system, skin and eyes | read in search summaries (2026-12-03); the DNEL values were not read | D-009 |
| SRC-14 | processes/ethylene-naphtha-1, mtbe-1, tert-butanol-1 (this library); before #1905 processes/ethylene-1 | ethylene-naphtha-1's crude C4 (a naphtha cracker's cut) and its exergy allocation (its D-020); until #1905 ethylene-1's crude C4 (an ethane cracker's cut); mtbe-1 and tert-butanol-1 link this entry's raffinate-1 by mass | library, internal | D-010, D-011 |
| SRC-15 | Mantingh, J., Kiss, A.A. (2021) Enhanced process for energy efficient extraction of 1,3-butadiene from a crude C4 cut. Sep. Purif. Technol. 267:118656, doi 10.1016/j.seppur.2021.118656 (CC BY) | an open simulation study of the NMP process | not read: the publisher's and the repository's pages refused automated access; named for the next stage | open input |
| SRC-16 | thermo 0.6.1 (C. Bell, MIT): original UNIFAC group data and interaction parameters, PR equation of state and flasher; DWSIM 9.0.5 | activity coefficients of the C4 hydrocarbons in NMP and aqueous NMP (an estimate; the NMP subgroup is in the original set, the Dortmund set gives unusable values), Peng-Robinson enthalpies of the hydrocarbon streams (scripts/hand_checks.py) | open-source packages queried 2026-12-16; computed at run time, no value transcribed (library ADR 0037) | D-014 |

## D-001 Route, solvent and boundary (2026-12-03)

Decided: butadiene from the crude C4 cut of a steam cracker by extractive distillation with
N-methyl-2-pyrrolidone containing 8.3 wt% water, in the arrangement of BASF's patents (SRC-2,
SRC-3): main washer, rectifier (countercurrent column), after-washer, degasser with a recycle
compressor and a C4 acetylenes side draw, then a propyne column and a butadiene column. The
route is the one of the Tier 1 entry and of `coverage.yaml` (C4 extraction); steam cracking
gives over 96 % of world butadiene (SRC-12). The boundary is the plant gate: the crude C4 from
the cracker, the raffinate-1 to its consumers, three C3/C4 residues to the site's fuel system,
NMP, water and TBC make-ups and utilities from the site.

Solvent: NMP. It has the most open process data of the solvents (SRC-2, SRC-3, SRC-5, SRC-8),
BASF names about a third of the world's plants on it (SRC-11), and its aqueous form is the one
US 9 744 475 B2's conventional design describes. Rejected:
- **DMF (Zeon's process, non-aqueous)**: no open design data with duties read here; SRC-6's
  example is a DMF plant and gives compositions only, which are used as such (D-006, D-007).
- **Acetonitrile (aqueous)**: ACC lists it (SRC-12); no open data read.
- **Furfural or methoxypropionitrile with acetylene hydrogenation**: the older US plants of
  SRC-1; the hydrogenation step of SRC-1's generalized unit is not modelled (D-006).
- **A dividing-wall work-up** (SRC-2's invention, SRC-4): claims lower capital and energy, but
  the conventional columns are the documented base; kept as a benchmark (D-008).
- **On-purpose dehydrogenation of butane or butenes**: a minor route (SRC-12); not covered.

## D-002 Capacity, product and operating hours (2026-12-03)

100 kt/a of butadiene (12.5 t/h in 8000 h), ASSUMED: the size of a single-train extraction unit
(SRC-4 names 90 000 t/a of crude butadiene for its comparison); the per-kg results do not depend
on it. The product (S29) is 99.89 wt% 1,3-butadiene with 0.08 wt% cis-2-butene, 21 ppm
1,2-butadiene, 9 ppm propyne and 3 ppm C4 acetylenes, inside SRC-3's specification (at least
99.6 wt%; 10, 50 and 5 ppm). It leaves the butadiene column's condenser at 312 K and is pumped to
pressure spheres at 800 kPa(a) (ASSUMED); TBC is dosed (D-007).

## D-003 Crude C4 feed (2026-12-03)

The feed is US EPA (1996)'s typical naphtha-cracker cut (SRC-1, Table 4-3), as in the Tier 1
entry: 39.30 wt% butadiene and the twelve other components the table lists, each its own
component here. It arrives liquid at 303 K and 700 kPa(a) (ASSUMED) and the design
specification `rate` sets it, 33.08 t/h (2.647 t per t of butadiene). The cut holds 0.65 wt%
propyne, more than BASF's typical feed (SRC-2: C3 components 0 to 0.5 wt% each; SRC-3's example
0.15 wt%): this sets the butadiene lost with the propyne (D-007). Real cuts range from about 39
to 44 % butadiene for naphtha (the Tier 1 entry's reading of the LVOC BREF, Table 3.3); C5
hydrocarbons are not in this cut.

## D-004 Extractive section: main washer, rectifier and after-washer (2026-12-03)

The extractive columns are component splits (`recovery:`; core has no column model, L-1). The
shares are ASSUMED so that the products carry the compositions the sources report:

- **E-101** vaporises the crude C4 at 500 kPa(a) to its dew point (318.3 K) on the lean
  solvent's heat (D-008), as SRC-3 and SRC-2 feed it as vapour.
- **C101, main washer with the rectifier's upper part.** Top 450 kPa(a) (SRC-3's first
  extraction column: 4.5 bar and 41.5 degC on plate 1), 82.5 % of the lean solvent at the top,
  11 kg per kg of feed (D-005). Overhead (raffinate-1): all the butanes, the butenes and propadiene except traces;
  0.30 wt% butadiene, the upper bound of SRC-6 for the butane/butylene stream (0.46 % of the
  feed's butadiene); about 340 ppm(wt) water and 2.5 ppm NMP (ASSUMED). Into the solvent: the
  butadiene, all the propyne, C4 acetylenes, 1,2-butadiene and 2-butyne, 2.2 % of the
  cis-2-butene and traces of the other C4, so that the crude butadiene carries them in SRC-4's
  proportions. Propadiene goes overhead (ASSUMED: SRC-4's crude butadiene lists none). The
  raffinate is condensed at 312.1 K on cooling water at a reflux of 0.25 (ASSUMED); C-101's
  bottoms leave at 316.3 K from its energy balance.
- **C102, rectifier with the after-washer.** It takes the rich solvent, 17.5 % of the lean
  solvent at the after-washer's top (D-005) and the degasser's gas (D-005). Overhead, the crude
  butadiene: 97.6 wt% butadiene, 1.6 % propyne, 0.26 % cis-2-butene, 0.20 % each 1,2-butadiene
  and 2-butyne, 405 ppm water (SRC-4's value), 3 % of the vinylacetylene and 4 % of the
  ethylacetylene (SRC-4: 82 ppm C4 acetylene, 49 ppm 1-butyne). The butadiene share per pass
  (0.226) sets the gas recycled through K-101 at 0.100 kg per kg of solvent, SRC-5's
  conventional ratio (31 256 on 311 433 kg/h): set by hand, a design specification cannot vary a
  recovery share (L-3). Top 500 kPa(a), crude condensed at 317.5 K at a reflux of 0.25
  (ASSUMED); the loaded solvent leaves at 393.15 K (SRC-5: the rectifier bottoms heated to
  120 degC).

## D-005 Solvent loop and degasser (2026-12-03)

- **Solvent.** NMP with 8.3 wt% water (SRC-2, SRC-3), 13.3 kg of lean solvent per kg of crude
  C4 in total (440.0 t/h): SRC-3's example on a like basis, 165 000 kg/h to its first extraction
  zone and 35 000 kg/h to its acetylene washing zone on 15 000 kg/h of C4 (200 000 / 15 000 =
  13.3), ASSUMED to carry over to this plant. The after-washer takes the same 17.5 %, so the main
  washer runs at 11:1, the example's first zone and inside the patent's 5:1 to 20:1 for that
  zone. (The first version of this entry took 10:1 in total, which put the main washer at
  8.25:1 and compared it with the example's first zone alone; on a like basis it was a quarter
  short, and its steam (4.14 GJ/t) 23 % below this version's; review of PR #625.) SRC-5's conventional design circulates
  311 433 kg/h, the same order for a plant of unstated size. The design specification `solvent`
  holds the ratio by the NMP make-up; `water` holds the 8.3 wt% by the acetylene wash water
  (D-006). The make-up equals the NMP leaving with the products: 0.08 kg/h (7 g per t of
  butadiene), in the raffinate (2.5 ppm) and the washed acetylenes (158 ppm). Not counted: the regeneration of a solvent slipstream
  (polymers and degraded NMP, no open figure read; BASF claims only a relative saving, SRC-11)
  and solvent-side inhibitors such as sodium nitrite (SRC-8): both declared cut-offs without an
  amount (lca/lca.yaml).
- **Degasser C103.** 170 kPa(a) (0.7 kg/cm2 gauge), about 378 K at the top and 423 K at the
  bottom, SRC-5's conventional design; SRC-3's desorption column runs at 1.52 bar with 150 degC
  as its bottom limit. Every hydrocarbon leaves the solvent (the lean solvent's residual
  hydrocarbon, 0.08 wt% in SRC-3, is not modelled). The top gas (butadiene, 45.0 t/h) is cooled
  to 313 K, its water condensed back into the degasser (Q5), and compressed by K-101 to
  580 kPa(a) (ratio 3.42, SRC-5) into the rectifier's bottom. The C4 acetylenes leave in the side
  draw (D-006).
- **The two tears** are the lean solvent S22 and the recycle gas S10; with the specifications
  they converge in a few Broyden iterations to below 1e-9 kg/h. The loop has no purge: the NMP
  leaves only with the products, so the circulation is fixed by the specification `solvent`, not
  by the make-up (plain substitution would not settle it).

## D-006 C4 acetylenes: side draw, dilution and water wash (2026-12-03, amended 2026-12-03)

The vinylacetylene and ethylacetylene leave the degasser in a side draw, as SRC-2 describes
(the hydrogenation of SRC-1's generalized unit is not modelled). Its composition follows SRC-6's
conventional off-gas: 30 kg of butadiene per 50 kg of acetylenes (0.24 % of the feed's
butadiene), with about 1 kg of water vapour and 0.05 kg of NMP per kg of hydrocarbon (ASSUMED).

**The diluent goes in ahead of the wash** (amended after the review of PR #625). Raffinate-1
(X102, 0.64 % of it, 127 kg/h) joins the side draw in M103, upstream of C-104, so that no
concentrated acetylenes gas forms when C-104's partial condenser takes the water vapour out. The
design specification `dilution` sets the washed gas (S14) at 17 mol% vinylacetylene, 24 mol% C4
acetylenes with the ethylacetylene; the limits and margins are in D-009. In the first version
the raffinate joined after the wash, and the washed gas held 42 mol% vinylacetylene and 60 mol%
acetylenes (67 kPa vinylacetylene at C-104's 160 kPa(a)) before its dilution. SRC-6 names
butanes and butylene as the usual diluent; SRC-7 dilutes with butadiene.

C-104, a small water wash with a partial condenser on cooling water (SRC-2), returns the water and
NMP to the solvent; every hydrocarbon goes overhead; the washed gas holds 3.3 kg/h of water (its
saturation at 313 K and 160 kPa(a)) and 158 ppm(wt) NMP, about SRC-3's 160 ppm after its
comparable wash. Its demineralised water, 15.4 kg/h, is the plant's whole water make-up (the
water leaving with the raffinate, the crude and the washed gas). The washed, diluted stream
(C4AC, 17.0 g per kg of butadiene) goes to the site's fuel system, ASSUMED: SRC-6 says most such off-gas is flared, and SRC-1's plants send
alkyne residues to flares, some with fuel gas recovery. Burnt as a fuel it is a co-product
(D-011); flared, it would be a waste to a flare, which has no treatment entry yet.

## D-007 Purification: propyne column, butadiene column, TBC (2026-12-03)

- **C201, propyne column**, 700 kPa(a) (SRC-3's column 160: 7 bar, 46.6 degC on plate 1, 46
  plates; SRC-4: about 7 bar). Overhead: 99.95 % of the propyne (8.6 ppm left in the product,
  SRC-3's specification 10 ppm), the crude's water (a decanter in the reflux drum, not
  modelled) and butadiene at 65 kg per 35 kg of propyne, SRC-6's methylacetylene off-gas (read
  as mass, ASSUMED). That puts the propyne at about 41 mol%, below the 50 vol% SRC-3 keeps at the
  top for safety, and takes 3.1 % of the feed's butadiene: this propyne-rich cut (D-003) makes it
  the largest loss of the plant. A leaner overhead (more butadiene) would be safer and lose more;
  SRC-6's invention recovers part of it. The overhead (C3L, 49.5 g per kg of butadiene) goes to
  the fuel system as vapour at its dew point (322.0 K); bottoms at 332.6 K.
- **C202, butadiene column**, 420 kPa(a) (SRC-3's column 170: 4.2 bar, 39.3 degC on plate 1, 45
  plates; SRC-4: about 4.5 bar). Overhead the product; at the bottom 70 % of the cis-2-butene,
  99 % of the 1,2-butadiene, 98 % of the C4 acetylenes and nearly all the 2-butyne (ASSUMED,
  SRC-4: the high boilers at the bottom), with 25 wt% butadiene, the concentration SRC-3's example
  presets there (0.20 % of the feed's butadiene). The bottoms (HVY, 8.3 g per kg) go to the fuel
  system.
- **Recovery.** 96.0 % of the feed's butadiene reaches the product: 3.07 % leaves with the
  propyne, 0.46 % with the raffinate, 0.24 % with the acetylenes and 0.20 % with the heavies.
  BASF states above 98 % (SRC-11), SRC-6 about 97 % for conventional plants. With SRC-3's
  example feed (0.15 wt% propyne) the propyne loss would be about a quarter of this; running
  C-201's overhead closer to SRC-3's 50 vol% propyne would cut it to about 2.2 %, with less
  safety margin; the raffinate's 0.3 wt% is SRC-6's upper bound.
- **TBC.** 100 mg per kg of product (design specification `inhibitor`), ASSUMED inside the 50 to
  250 mg/kg commonly added (SRC-12, ASTM D1157); booked as pure TBC, its carrier solution not
  modelled.

## D-008 Heat and power: every energy flow (2026-12-03)

Core has no column model and no property package for C4 hydrocarbons in aqueous NMP (L-1,
L-2), so every duty comes from `scripts/balance.py` (balance-output contract, library ADR 0027).
Two duties and the compressor are taken per kg from SRC-5's conventional design, the rest from
energy balances:

- **The degasser's steam** (Q3 on LP, Q4 on MP steam) is SRC-5's conventional "degasser inlet
  flash" (1.163 x 10^6 kcal/h; the conventional design names no feed heater, so this row is booked
  as the degasser's feed heating) and degasser reboiler (9.168 x 10^6 kcal/h) per kg of lean
  solvent (this plant's 440.0 t/h against 311 433 kg/h). The conventional design's three heating
  rows total 19.919 x 10^6 kcal/h, of which the rectifier reboiler takes 9.588: how that reboiler
  is heated is the dominant energy assumption (next point). The script's own estimate of the
  solvent's heat-up from 393 to 423 K and the hydrocarbons' desorption is 13.01 MW against these
  16.98 MW; the difference is the water boiled up and condensed back in the top cooler (Q5, from
  the degasser's balance). Whether the inlet flash runs on steam is not stated (ASSUMED LP steam,
  as the invention's degasser feed heater).
- **The rectifier reboiler** (QX1) closes C-102's energy balance: 18.12 MW, 15.0 % above SRC-5's
  conventional rectifier reboiler per kg of solvent (15.76 MW). It is heated by the lean solvent
  (E-104), reading SRC-5's "150 degC heating medium" of the conventional rectifier reboiler as the
  lean solvent from the degasser bottoms (SRC-5's note in the register). That reading is not
  stated in the patent; if the reboiler runs on steam, it adds 5.22 GJ/t, about 10.6 GJ/t of
  steam in all (D-013).
- **The lean solvent's heat** then drives C-202's reboiler (E-105) and the crude C4 vaporiser
  (E-106), as SRC-3's lean solvent passes heat exchangers on its way back, one with the final
  column's duty; the trim cooler E-107 takes it to 311.15 K (38 degC, SRC-3). Its temperatures:
  423.15, 358.14, 344.67, 330.63, 311.15 K; the cold ends have 17 K (C-202's bottoms at 327.7 K)
  and about 19 K (the C4 starting to boil near 312 K) of approach.
- **The compressor K-101** at SRC-5's conventional specific power (799.2 kW on 31 256 kg/h);
  its power goes into the gas (discharge 368.9 K); an ideal-gas compression at SRC-5's ratio 3.42
  and an efficiency of 0.76 gives 1017 kW, 10 % less.
- **The purification columns** at SRC-3's refluxes: C-201 1 kg of reflux per kg of feed (6130
  kg/h on about 6 t/h of crude), C-202 a reflux ratio of 1.9 (11 197 kg/h on about 5.9 t/h of
  product; our arithmetic); condensers from the heats of vaporization, reboilers from the
  columns' balances. Both reboilers together need 0.390 kWh per kg of crude butadiene; SRC-4's
  dividing-wall column needs 0.433 kWh/kg (4778 kW on 11 027 kg/h) and claims a 16 % lower energy
  cost than two columns, so these refluxes are probably low (open input).

| stream | duty, kW | basis |
|---|---|---|
| QX1 | 18120.4 | C-102's rectifier reboiler from its energy balance, heated by the lean solvent (E-104) |
| QX2 | 3548.3 | C-202's reboiler from its balance with its condenser, heated by the lean solvent (E-105) |
| QX3 | 3619.3 | E-101: the crude C4 from 303.15 K to vapour at 318.3 K, heated by the lean solvent (E-106) |
| Q1 | 2396.3 | C-101's condenser: the raffinate at reflux 0.25 (ASSUMED) |
| Q2 | 1672.8 | C-102's condenser: the crude butadiene at reflux 0.25 (ASSUMED) |
| Q3 | 1911.0 | degasser feed heating, LP steam (SRC-5's degasser inlet flash per kg of solvent) |
| Q4 | 15064.7 | degasser reboiler, MP steam (SRC-5 per kg of solvent) |
| Q5 | 5296.1 | degasser top cooler: the degasser's energy balance |
| Q6 | 44.8 | C-104's partial condenser: the energy balance of M-103 and C-104 |
| Q7 | 4879.8 | E-107: the lean solvent from 330.6 to 311.15 K |
| Q8 | 1605.8 | C-201's reboiler, LP steam, from its balance with its condenser |
| Q9 | 1403.7 | C-201's condenser: 1 kg of reflux per kg of feed |
| Q10 | 3724.0 | C-202's condenser: reflux 1.9 |
| P1 | 1129.9 | K-101 (SRC-5's specific power) |
| P2 | 114.8 | lean and rich solvent and wash water pumps, efficiency 0.65 (ASSUMED) |
| P3 | 19.4 | raffinate, crude, reflux and product pumps, efficiency 0.65 (ASSUMED) |

Enthalpy basis: every component as liquid at 298.15 K is zero; liquids with thermo's liquid heat
capacity, vapours with their heat of vaporization at 298.15 K and the ideal-gas heat capacity;
a hydrocarbon dissolved in the solvent is a vapour less that heat of vaporization (the heat of
desorption taken equal to it, ASSUMED); no heats of mixing. Bubble and dew points by Raoult's law
for the hydrocarbons. On this basis the plant's energy balance closes within 0.7 % (19 954 kW in,
19 819 kW out). Per kg of butadiene: 1.205 kWh MP steam and 0.281 kWh LP steam (5.35 GJ/t),
0.1011 kWh electricity, 1.553 kWh to cooling water. These are lower bounds (D-013).

## D-009 Hazards and operability (2026-12-03)

- **Butadiene peroxides and popcorn polymer.** Butadiene forms explosive peroxides with air
  and polymerises readily, especially with oxygen (SRC-12). Oxygen in the crude C4 causes polymer
  fouling (SRC-8); inhibitors (TBC in the product, SRC-12; nitrite in the solvent loop, SRC-8)
  and oxygen exclusion (nitrogen blanketing, no air ingress at the vacuum-free columns) are the
  basic measures. Popcorn polymer (engineering judgement, not sourced here) is expected where hot
  butadiene vapour meets traces of oxygen: the degasser's top, K-101 and its discharge (369 K) and
  the reboilers are the places to inspect; the dimer (4-vinylcyclohexene) forms faster at higher
  degasser temperatures (SRC-5). The product is inhibited; its storage temperature is an open
  point, since it leaves the condenser at 312 K.
- **Acetylenes** (amended after the review of PR #625). Vinylacetylene can decompose
  spontaneously. The sourced limits: SRC-6 calls the vinylacetylene off-gas safe below 50 % and
  below 0.075 MPa partial pressure; SRC-7 calls a dilution of acetylenes to below 30 mol%
  generally sufficient; SRC-5 keeps vinylacetylene below 20 mol% in a hot degasser. The
  design meets all three with a margin, at every point of the acetylenes' path:
  - in the degasser's side draw S11 (175 kPa(a), 383 K, with its water vapour) about 11 mol%
    vinylacetylene and 16 mol% acetylenes, 20 kPa vinylacetylene: 26 % of SRC-6's 75 kPa;
  - after the raffinate joins it (S13, ahead of the wash) 8 mol% and 12 mol%;
  - in the washed gas S14, where the partial condenser has taken the water out, 17 mol%
    vinylacetylene and 24 mol% acetylenes at C-104's 160 kPa(a): 27 kPa, 36 % of SRC-6's
    0.075 MPa, 6 points under SRC-7's 30 mol% and 3 under SRC-5's 20 mol%. C-104's pressure
    (ASSUMED 160 kPa(a)) may rise to about 440 kPa(a) before S14's vinylacetylene reaches
    0.075 MPa; the next stage keeps C-104 and the line to the fuel header below that, with the
    design specification `dilution` (S14 at 17 mol%) as the basis of the raffinate's flow
    control.
  The first version diluted after the wash, where the washed gas held 42 mol% vinylacetylene
  and 60 mol% acetylenes (67 kPa, 89 % of SRC-6's limit): the reviewer's finding B3, now
  designed out (D-006). Propyne at the propyne column's top is held at about 41 mol%, under
  SRC-3's 50 vol% (D-007).
- **Flammability and toxicity.** Butadiene: LEL 2.0 %, UEL 12.0 %, a potential occupational
  carcinogen (SRC-12); the C4 and C3 streams are liquefied flammable gases. Relief on fire and
  on loss of condenser cooling (up to 4 MW per condenser) and on loss of the lean solvent's
  cooling are the governing cases for the next stage; core's relief scenarios are not run.
- **NMP.** Toxic for reproduction, category 1B, and an irritant; restricted in the EU unless
  exposure stays below the RAC's limits (SRC-13). The solvent loop is closed; its losses
  (D-005) and the regeneration residue are the exposure and emission points.

## D-010 Preliminary gate-to-gate LCI and links (2026-12-03)

`lca/lca.yaml` takes every exchange of the design case per kg of butadiene (`cheme assess lca
--write`, `lca/dataset.yaml`). The core study links no background, so lca/gaps.csv lists every
input as missing with the activity it should connect to. In the Atlas LCI, lca/mappings.yaml:

- **feed:CC4 to ethylene-naphtha-1's crude C4 cut, kg for kg** (`product:CRUDEC4`, since #1905).
  The naphtha cracker's cut (about 46 mol% butadiene) is the grade this feed is (a naphtha
  cracker's, SRC-1's typical cut of 39.3 wt% butadiene). ethylene-naphtha-1 allocates by exergy
  over its five hydrocarbon products and its exported steam (its D-020, 12.7 % to the crude C4), so
  a kg of the cut carries its own exergy share, about 0.97 of the burden of a kg of ethylene
  (46 927 vs 48 524 kJ/kg), not a mass-average burden. Before #1905 the feed was linked to the
  ethane cracker ethylene-1's cut (about 80 mol% butadiene), standing in for the naphtha cracker;
  the Tier 1 entry had left it unlinked. Effect of the relink in the open Atlas build (IPCC AR6
  GWP100, 2026-12-18): the crude C4 from about 2.03 to 1.31 kg CO2-eq/kg, this entry's products
  (mass allocation, D-011) from 2.20 to 1.47 kg CO2-eq/kg; its consumers inherit it (mtbe-1 1.87
  to 1.41, tert-butanol-1 1.93 to 1.38, polybutadiene-1 3.02 to 2.30 kg CO2-eq/kg). The cut's
  burden is the naphtha cracker's concept-stage foreground (ethylene-naphtha-1 is unreviewed).
- both steams as heat delivered (kWh), the wash water as deionised water; electricity and cooling
  water through the shared mappings;
- the NMP make-up (feed:NMPM) links, by its registry slug, the Atlas market
  market:n-methyl-2-pyrrolidone:GLO, made by n-methyl-2-pyrrolidone-1 since 2026-12-17 (a concept
  entry whose GBL feed is an ADR 0039 estimate proxy on 1-4-butanediol-1's BDO, so its burden is a
  lower bound); the TBC make-up links the shared lci/mappings.yaml entry of its registry slug (a
  Tier-0 organic-chemical estimate; no library process makes TBC). Both replace the earlier
  statement that NMP and TBC stay unlinked gaps.

The raffinate-1 links its consumers: `mtbe-1` and `tert-butanol-1` take the isobutene of it
(their feed:IBC), now from `processes/butadiene-1/lca/dataset.yaml`, `product:RAF1`, instead of
the removed Tier 1 dataset. The grade fits: both model a raffinate-1 of 45 (tert-butanol-1) and
about 36 wt% isobutene (mtbe-1), this one holds 48.5 wt%; both read "that dataset allocates by
mass", which stays true (D-011).

Not in the inventory: the butadiene from process vents and wastewater that the Tier 1 dataset
booked from SRC-1's Table 4-5 (0.0157 and 0.468 kg/t, 1984 US data, rated E): this balance has no
vent and no wastewater stream (the wash water returns to the solvent), so they are a declared
emission exclusion until the P&IDs give the vents; fugitive losses, the NMP tank and the flare are
declared too, and the solvent regeneration and inhibitors are cut off without an amount (D-005).

## D-011 Allocation (2026-12-03)

Five products leave one separation of the crude C4: the butadiene (37.8 % of the product mass),
the raffinate-1 (59.4 %), the diluted acetylenes (0.6 %), the propyne overhead (1.9 %) and the
heavies (0.3 %). Mass allocation among all five, the Tier 1 entry's method (the crude C4's
supplier, ethylene-naphtha-1, allocates by exergy over its products and exported steam, its
D-020, which is its own choice and does not bear on this plant's five C4 products). The hierarchy of docs/system-model.md: the price-ratio test
cannot run without prices (a recorded deviation), and the three residues are exported fuels,
which take an energy (LHV) allocation; by LHV (chemicals 1.5.2: 44.5 MJ/kg butadiene, 45.2
raffinate-1, 44.4 to 45.1 the residues) the butadiene's share is 37.45 % against 37.76 % by mass,
less than 1 % apart, so mass is kept for all of them (ADR 0042: none of these outputs is linked).
The raffinate-1 thus carries the same burden per kg as the butadiene, as its consumers assume.

## D-012 What changed against the Tier 1 entry (2026-12-03)

The Tier 1 dataset `lca/datasets/butadiene-c4-extractive-distillation.yaml` is removed (its
sources stay here: SRC-1, SRC-10, SRC-11, and in process.yaml). Per t of butadiene:

| exchange | Tier 1 (sourced conceptual inventory) | Tier 2 (this flowsheet) | why |
|---|---|---|---|
| crude C4 | 2596 kg (EPA cut, recovery 0.98, the licensor's bound) | 2647 kg (the same cut, recovery 0.960) | the losses computed (D-007) |
| raffinate-1 | 1537 kg (butenes and butanes, no butadiene) | 1573 kg (with 0.30 wt% butadiene) | SRC-6's bound (D-004) |
| residues to fuel | 59 kg, one purge | 74.9 kg: acetylenes (with their diluting raffinate) 17.0, propyne overhead 49.5, heavies 8.3 | D-006, D-007 |
| steam | 7.3 GJ (IEA Western European average) | 5.35 GJ (MP 4.34, LP 1.01), a lower bound | D-008, D-013 |
| electricity | 194 kWh (IEA, 0.7 GJ) | 101.1 kWh, a lower bound | D-008, D-013 |
| cooling water | not counted | 1553 kWh | D-008 |
| NMP, water, TBC | not counted | 7 g, 1.2 kg, 100 g | D-005 to D-007 |
| butadiene to air | 0.48 kg (EPA 1984 vents and wastewater) | declared exclusion | D-010 |
| allocation | mass, three products | mass, five products | D-011 |
| crude C4 link | a gap | ethylene-naphtha-1's C4 cut, kg for kg, exergy-allocated there (ethylene-1's until #1905) | D-010 |

## D-013 Benchmarks (2026-12-03)

benchmarks/olefins.yaml binds the new dataset: electricity (101 kWh/t) and steam (1487 kWh/t,
5.35 GJ/t) against Neelis et al. (SRC-10, 250 kWh/t and 6.43 GJ/t), both explained: the steam
17 % below Neelis et al. and 20 % below the IEA's best practice (6.70 GJ/t), the electricity
60 % and 27 % below them. Both are lower bounds, and the LCI says so in its dataset's
`system_boundary.excluded` and in notes on feed:LPS, feed:MPS and feed:POWER (amended after
the review of PR #625, as pet-1 does):

- the gap: steam 300 kWh/t below Neelis et al. and 375 kWh/t below the IEA's best practice;
  electricity 149 and 38 kWh/t below them;
- what the balance leaves out: the solvent regeneration, steam tracing, heat losses, start-up,
  the flare purge and the site utilities' own power (the cooling water's pumps and fans are in
  its linked service);
- the two assumptions that drive the steam: the solvent circulation (13.3 kg per kg of feed;
  the degasser's steam scales with it per kg of solvent, D-005) and reading SRC-5's 150 degC
  heating medium of the conventional rectifier reboiler as the lean solvent (D-008). On steam,
  that reboiler (QX1, 18.1 MW) adds 5.22 GJ/t, about 10.6 GJ/t in all, above both references.

A new KPI, the recovery (product per butadiene fed, 0.961), against BASF's above 98 % and
SRC-6's 97 %, explained by the propyne loss (D-007).

## D-014 Hand checks of the published numbers, and a partial DWSIM cross-check (2026-12-16)

**Decided.** Two additions, neither changes a value of the design: `scripts/hand_checks.py` (run with
`cheme run scripts/hand_checks.py`: Underwood minimum reflux, the volatility consistency of the
specified splits, energy balances on a second enthalpy basis, reachability of the impurity
specifications, and the extractive section's demands on the solvent), and a DWSIM model of part of the
flowsheet, `process/simulation.yaml`. The balance script and DWSIM's Peng-Robinson both start from the
same pure-component data, so the DWSIM run alone says little about feasibility; the hand checks
use the entry's own streams and open data only and are where the findings are (the order of this
record follows that). Property data: `thermo` 0.6.1 and `chemicals` 1.5.2 (SRC-9), queried at run
time, no value transcribed; vapour pressures on four bases (thermo's correlation, which scripts/
balance.py uses; Peng-Robinson's own from Tc, Pc and the acentric factor, which is what DWSIM's
package computes; Lee-Kesler corresponding states; thermo's Antoine fit where it has one, else the
default). Activity coefficients of the C4 hydrocarbons in NMP: thermo's original UNIFAC, an
ESTIMATE, ASSUMED (SRC-16; its Dortmund set returns coefficients of 10 to 400 for NMP and is not
used).

**Scope of the DWSIM model, stated where a reader of the Atlas catalog's "Process simulation" row
will not see it otherwise.** Six of 17 steps are simulated (35 %): E101 with its heat source E106 (DWSIM
joins the two steps into one exchanger), E104, E107, K101 and C202. Of the 16 energy streams (64.6 MW,
of which QX1 to QX3 18.1, 3.5 and 3.6 MW are heat recovery counted once) 35.0 MW (54 %) have a simulated
end; of the 39.3 MW exchanged with utilities (steam 18.6, cooling water 19.4, power 1.3 MW) 9.7 MW
(25 %), and none of the 18.6 MW of steam. **The model fills no value**: `cheme process simulate --fill`
has not been run and must not be run against this file; the flowsheet's diff against main is
fingerprints only; no run record (`process/simulation-run.json`) is committed. The file is the plant's
primary simulation slot, not ADR 0110's labelled cross-check (`process/simulation.<label>.yaml`), and
`cheme process crosscheck` does not exist in the pinned core: this entry does not claim ADR 0110
compliance. Excluded, with the reason (the messages are DWSIM's or cheme's, verbatim):
- C-101 and C-102 (the extractive columns): rigorous stage-by-stage columns were tried and do not
  converge. C-101 (with a condenser at reflux 0.25, 30 stages; as an absorber with 8 stages): "Solver
  reached the maximum number of iterations without converging."; (a distillate-flow specification;
  an absorber with 20 stages): "A convergence error was found while trying to solve the column.
  Possible reasons are: unfeasible specs, initial estimates far from solution and/or very non-ideal
  (wide-boiling or azeotropic) mixtures being fed to the column." C-102 (three feeds, 20 stages, reflux
  0.25): "Failed to fulfill mass balance for 1,3-butadiene: Relative Error = 0.9969281313303363
  [Tolerance = 0.001]". Peng-Robinson with kij = 0 has no solvent selectivity; UNIFAC puts the
  coefficients of the C4 hydrocarbons in NMP at 1.5 (butadiene) to 4.8 (n-butane) against 1 in
  PR. This does not say DWSIM cannot run an extractive column: it says this package, without fitted
  NMP interaction parameters, does not carry this one. C-102 would also be refused with E-104 kept:
  QX1 joins the two ("energy stream ... connects two units").
- C-103 (degasser): "C103 (distillation_column) has more than one reboiler energy stream (Q3, Q4)"
  and "(Q3, P2)" (LP steam, MP steam and pump power); C-201 (propyne column): "has more than one
  reboiler energy stream (Q8, P3)", and its partial condenser with a vapour product only is refused
  ("outlets must name each connected outlet port once as vapor and distillate and bottoms"). The
  flowsheet's energy streams are left as they are.
- E-105: "energy stream QX2 connects two units (E105, C202)": C-202 is kept, E-105 is not.
- M-103 and C-104 (side-draw mixer and water wash, the wash run as a VLE flash at 313.15 K and
  160 kPa(a)): M-103 warned "enthalpy out minus in (16.71 kW) differs from heat plus work in (0 kW)
  ... (tolerance 0.102 kW)", and C-104's flash gave 32.6 kg/h of washed gas against propagate's
  212.4 kg/h (S14) and 275.8 kg/h of liquid with 62 mol % water against 96.0 kg/h with 99 mol % (S15);
  the cause was not traced and the pair is left out rather than shipped. DWSIM's flash is VLE
  only, so the water-hydrocarbon split is not predicted in any case.
- X-102, M-102, X-101 (a splitter, a mixer, a splitter: none carries a duty): they repeat the
  flowsheet's split fractions and predict nothing; M-102 takes the lowest inlet pressure, so the
  implicit pumps would show as pressure deviations. M-201 (TBC dosing): TBC has no ideal-gas data.
Property package: Peng-Robinson with kij = 0 as a recorded substitution (a polar mixture without
known interaction parameters wants an activity-coefficient model, which this route does not run);
the C4 hydrocarbon units are non-polar, the lean-solvent exchangers carry liquid NMP and water only,
where the heat capacity is the weak point (E-104 and E-107 below). It applies to every unit in the
model and is repeated in the equipment note of each.

**Findings of the hand checks** (basis named; vapour-pressure bases thermo / PR / Lee-Kesler /
Antoine; the design values are not changed, ADR 0113):

| check | published | computed | result |
|---|---|---|---|
| C-202 minimum reflux, Underwood with the flowsheet's own distribution, cis-2-butene the controlling component | R = 1.9 (D-007, D-008) | 2.10 / 2.08 / 2.06 / 2.11 on a saturated-liquid feed; 2.14 / 2.12 / 2.11 / 2.15 with the feed as the 14 % flash it is at 420 kPa(a) (q = 0.864) | **does not survive**: 1.9 is 8 to 12 % below the minimum; no number of stages gives the split |
| C-202 the same with vinylacetylene (the heavy key of the acetylenes): binary pinch BD / VA and the multi-root Underwood | R = 1.9 | 3.08 / 3.95 / 3.78 / 3.09 | 1.9 is 38 to 52 % below it; the basis matters because vinylacetylene's vapour pressure at 312 K spans 292 to 338 kPa over thermo's own methods (it is more volatile than cis-2-butene on PR and Lee-Kesler, less on thermo's correlation) |
| C-202 implied stages (Fenske, N = ln S / ln alpha) of each split | 98 % of the vinylacetylene and of the ethylacetylene to the bottoms, 70 % of the cis-2-butene | cis-2-butene fixes N = 28 (alpha 1.28 to 1.29); vinylacetylene then needs alpha(BD/VA) = 1.43; the four bases give 1.25 to 1.32 | **does not survive**: at the same column 23 to 47 % of the vinylacetylene goes overhead, 20 to 41 ppm(wt) in the product against the 3 ppm claimed and the 5 ppm for all C4 acetylenes of SRC-3; only the least volatile of thermo's vapour pressures (292 kPa, alpha 1.44) reaches 1.43 |
| C-201 minimum reflux, propyne against butadiene (distillate 3.1 % of the butadiene) | L/D = 21.35 (1 kg of reflux per kg of feed, SRC-3) | 18.4 / 18.0 / 18.1 / 17.7 saturated; 16.8 / 16.3 / 16.5 / 16.0 at q = 1.09 | survives: 16 to 33 % above the minimum (alpha(propyne/BD) = 1.98 to 2.02); end-to-end binary pinch 17.7 to 18.4 |
| C-201 implied stages | propyne 99.95 % overhead, butadiene 3.07 % | N = 15.7 to 16.1 (alpha 1.99 to 2.02) | survives; the C4 hydrocarbons lighter than butadiene (isobutene, 1-butene, isobutane) are put 100 % in the bottoms while 3 % of the butadiene goes overhead, against the volatility order: 0.022 kmol/h, about 100 ppm(wt) of the product (54 ppm isobutene); conservative for the purity |
| C-201 and C-202 energy: condenser and reboiler against the enthalpy change of their own streams, Peng-Robinson enthalpies of the saturated streams | C-201: Q9 1403.7, Q8 1605.8 kW (difference 202.1); C-202: Q10 3724.0, QX2 3548.3 kW (difference -175.7) | stream enthalpy change 197.6 and -175.9 kW; condensers from (R+1) D lambda 1445 and 3751 kW; reboilers then 1643 and 3575 kW | survives: residuals +4.5 and +0.2 kW, condensers 0.971 and 0.993, reboilers 0.977 and 0.992 of the Peng-Robinson value |
| E-101 vaporiser | QX3 3619.3 kW | 3588.2 kW (Peng-Robinson, 303.15 K liquid to the dew point at 500 kPa(a)); DWSIM 3599.3 kW | survives (+0.9 %, +0.6 %); Peng-Robinson dew point 318.30 K against 318.34 K |
| Condensers of C-101 and C-102 against D lambda | Q1 2396.3, Q2 1672.8 kW | 1947.2 and 1351.1 kW | survive: 1.231 and 1.238 times D lambda, the design 1 + 0.25 |
| Degasser steam against the water its gas can carry | Q3 + Q4 16 976 kW; the 3964 kW above the solvent heat-up and desorption (13 012 kW) boils 6.4 t/h of water | at 378 K and 170 kPa(a) the gas carries at most 4.7 t/h of water (UNIFAC activity coefficient of water 1.02, an ESTIMATE): 2929 kW | soft: the SRC-5 scaling is 6 % above that (16.0 MW) |
| Solvent capacity at the main washer | S6 loaded to x(BD) = 0.045 | equilibrium with the feed's butadiene partial pressure (200 kPa, 318 K): x(BD) at most 0.20 (UNIFAC) | survives: the circulation is 5.3 times the capacity minimum; the 11:1 is set by the butene split, not by capacity |
| Main washer, separation factors the solvent must deliver | e.g. 99.989 % of the 1-butene overhead against 99.54 % of the butadiene below: S = 2.0 x 10^6 | N_min (Fenske, UNIFAC alpha): 8 to 35 stages (n-butane 8 to 15, trans-2-butene 22 to 35, cis-2-butene 15 to 27 with and without the 8.3 wt% water) | not contradicted; ideal alpha of trans- and cis-2-butene and n-butane against butadiene is 0.84, 0.78, 0.87 (BD is the more volatile), so the solvent has to lift them by 1.2, 1.3 and 1.15 times: UNIFAC gives 1.8 to 2.3 for the 2-butenes (NMP, with 8.3 wt% water; it cannot tell cis from trans) and 3.1 to 4.7 for n-butane. The entry states no selectivity (L-2). Measured activity coefficients at infinite dilution were not read |
| Acetylene partial pressures | S11 20 kPa, S13 14 kPa, S14 27 kPa | 19.7, 13.9, 27.2 kPa; 11.3, 8.2, 17.0 mol % | survive (arithmetic) |
| Water in C-201's overhead | decanter not modelled (D-007) | S25 holds 2.28 mol % water = 15.9 kPa against 11.7 kPa saturation at 322 K: 1.37 times | soft: part of the water is a liquid in the condenser; the stream is a two-phase one |

**ADR 0113: what DWSIM adds, both numbers, nothing overwritten.**

| quantity | design (scripts/balance.py or propagate) | DWSIM (PR) | note |
|---|---|---|---|
| C-202 reflux for the bottoms specification | 1.9, bottoms 25.1 mol % butadiene | at 1.9 and 45 stages (SRC-3's column 170): bottoms 39.6 mol % butadiene, distillate x(BD) 0.9979 against 0.9991; 70 stages 35.1 %; reflux 2.3 35.8 %, 3.0 31.3 %, 4.0 27.0 % (45 stages) and 19.0 % (70 stages) | model and design difference, not property data: the reflux; the one that gives 25.1 % is about 4.4 at 45 stages and about 3.2 at 70 (interpolated), 1.1 to 2.1 times the minima of the hand checks |
| C-202 condenser Q10 | 3724.0 kW | 3762.3 kW at 1.9; 4281 at 2.3; 5189 at 3.0; 6487 at 4.0 | +1.0 % at the design reflux; at R = 4 (27 % butadiene in the bottoms) +74 % |
| C-202 reboiler QX2 | 3548.3 kW | 2366.8 kW at 1.9; 2886 / 3794 / 5091 at 2.3 / 3.0 / 4.0 | the 1.9 value is not comparable: C-202's feed S26 is labelled 332.61 K at 720 kPa(a) (the Raoult bubble point), on Peng-Robinson 58 mol % vapour (bubble 332.58 K, dew 332.65 K); a saturated-liquid Peng-Robinson balance gives 3575 kW (+0.8 %) |
| E-104 / QX1 (the rectifier reboiler's heat) | 18 120.4 kW | 16 810.3 kW | -7.2 %: the heat capacity of liquid NMP with water, Peng-Robinson against thermo's correlation (property data, not separated); the C-102 balance that sets QX1 is not simulated |
| E-107 / Q7 | 4879.8 kW | 4088.6 kW | -16.2 %: DWSIM's lean solvent leaves E-106 at 329.26 K, not 330.63 K (7 % less temperature drop to cool), and carries about 10 % less heat per kelvin |
| K-101 / P1 | 1129.9 kW (SRC-5's specific power) | 1007.8 kW (isentropic efficiency 0.76) | -10.8 %; scripts/balance.py's own ideal-gas check gives 1017 kW; discharge 367.8 K against 368.9 K |

What the C-202 reflux would cost: at 1.1 times the cis-2-butene minimum (R about 2.3) the condenser rises
by 15 % (4.28 MW) and the reboiler by 22 % on DWSIM's own basis (2.89 against 2.37 MW at 1.9); at R = 4
the condenser is 6.5 MW (+2.8 MW of cooling water, +7 % of the plant's 39 MW with utilities) and the
reboiler 5.1 MW, +1.5 MW on the published 3.55 MW; the reboiler is heated by the lean solvent (E-105), so
that extra heat comes out of the trim cooler E-107 (Q7) and no steam is added: cooling water net +1.2 MW. The design is left as it is; the entry's steam, power
and cooling-water figures in the LCI stand, with C-202's condenser as a lower bound of the cooling
water. The classification and the sizing rule are in process/design-basis.yaml.

**What was not done.** No `--fill`. The propyne column and the degasser are not simulated. Measured
vapour-liquid data of butadiene, the C4 olefins and vinylacetylene in NMP were not read (SRC-15 is
still unread). The Underwood and Fenske results assume constant relative volatility and ideal
mixtures of the C4 hydrocarbons, no activity coefficients among themselves.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S12, S21, S28, X102's fraction and every flow and composition but the feeds' | propagate: specs, separators, tears | the splits, the targets, the feed composition |
| C102's butadiene share (0.226), C103's side-draw share, C201's and C202's butadiene shares | chosen by hand for the recycle ratio, the off-gas compositions and 25 wt% in the bottoms (L-3) | the feed, the solvent ratio |
| QX1 to QX3, Q1 to Q10, P1 to P3, the temperatures of S2 to S7, S10, S17 to S19, S25 to S30 | scripts/balance.py | any stream (rerun the script after propagate, then propagate again) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |
| the hand checks (D-014), the DWSIM comparison | cheme run scripts/hand_checks.py; cheme process simulate --check (never --fill) | any stream, the refluxes, process/simulation.yaml; nothing in the flowsheet is read back from them |

## Core features used (core 1.13.0)

- `specs:` with five design specifications: a feed's flow for an annual product, a make-up for a
  stream's flow ratio to another (the solvent circulation), a make-up for a mass fraction, a
  make-up for a trace fraction, and a splitter's fraction for a mole fraction (ADR 0070)
- `recovery:` component separators on six steps, one with three outlets (ADR 0070)
- `tears:` on two streams of nested loops, converged with the specifications by Broyden (ADR 0060)
- energy streams between steps (the lean solvent's heat to two reboilers and a vaporiser)
- `ideal_gas` data for every component but TBC

## Core limits hit (each a candidate core issue)

- **L-1** No continuous column model: the six columns are component splits, their duties from the
  script at ASSUMED or sourced refluxes; core#400 asks for the condenser and reboiler duties of
  such a split (commented with this case).
- **L-2** No property package covers C3/C4 hydrocarbons in aqueous NMP (the non-ideality is the
  reason for the extractive distillation): the bubble and dew points and the enthalpies stay in
  the script, on Raoult's law and pure-component data, and the solvent's selectivities are not
  modelled at all, only its outcome as splits.
- **L-3** A design specification cannot vary a component separator's recovery share: four
  shares are set by hand for the recycle ratio, the off-gas compositions and the bottoms'
  butadiene (core#401, commented with this case).
- **L-4** `cheme process energy` cannot evaluate a block's energy balance without stream
  enthalpies (no property package, L-2); the script checks the plant's balance instead (0.7 %).

## Open inputs

- C-202's reflux: 1.9 is below the minimum for cis-2-butene (2.06 to 2.15) and for vinylacetylene (3.1 to 3.9); the
  vinylacetylene's vapour pressure and activity coefficient in butadiene (a measured value) and a feed
  of C-202 that holds its actual composition decide how far (D-014, ADR 0113). Not changed here.
- The propyne column, the degasser and the extractive columns in a simulator: need fitted NMP-hydrocarbon
  interaction parameters or an activity-coefficient package, and C-103's and C-201's energy streams
  merged to one reboiler stream (D-014).
- An open design of the NMP process with its solvent ratio and duties (SRC-15 not read); the
  heating medium of SRC-5's rectifier reboiler; the regeneration's NMP loss.
- The refluxes of C-201 and C-202 (D-008: probably low against SRC-4's dividing-wall column).
- C-104's operating pressure and the line to the fuel header: below about 440 kPa(a) for the
  washed gas to stay under SRC-6's 0.075 MPa vinylacetylene (D-009).
- The residues' destination (fuel, flare or back to the cracker) and with it their LCI role.
- Product storage temperature (D-009). Closed: the naphtha cracker entry for the crude C4
  (ethylene-naphtha-1, #1905, D-010), and with it the stale text that the crude C4's supplier
  allocates by mass (found in the review of #1893; D-010, lca/lca.yaml and the generated lca/
  files now name ethylene-naphtha-1's exergy allocation).
