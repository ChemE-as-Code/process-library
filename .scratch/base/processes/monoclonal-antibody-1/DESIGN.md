# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. A
monoclonal antibody (generic IgG1) by CHO fed-batch culture and a Protein A platform
purification, issue ChemE-as-Code/process-library#572, the library's first biopharmaceutical
entry. Concept stage: design basis, batch recipe, balanced BFD/PFD, a preliminary gate-to-gate
LCI with the single-use consumables, benchmarks and the hazards. Out of scope here: P&IDs,
layout, HAZOP, TEA, datasheets, fill and finish, cell-line and medium development, and
everything a GMP licence file contains (D-001, D-012).

Starting point (2026-12-02): library `main` with core 1.13.0 (the pin the library's CI uses).
Core models none of this process's unit operations: there is no cell-culture, chromatography,
membrane or virus-filtration model (L-1 to L-4). What core does supply, and what this entry
uses: the conversion reactor over declared reactions (core ADR 0059 for its duty), component
separators with specified recoveries (`recovery:`, ADR 0070), mixers and splitters,
`cheme process propagate --fill`, the batch recipe (ADRs 0051, 0052, 0070), the generated
BFD/PFD, the LCA with per-batch consumables (ADR 0053) and the library's balance-script
contract (library ADR 0027). Library ADR 0035: one dedicated train, campaigns of other products
out of scope (D-013). Templates: `lactic-acid-1` (a batch fermentation with component
separators and lumped components) and `paracetamol-1` (a batch entry with a balance script).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (the open-access PDFs, PubChem and ChEBI pages, the values the `thermo` and
`chemicals` Python packages return).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Brechmann, N. A.; Stamatis, C.; Farid, S. S.; Chotteau, V.; Eriksson, K. (2024) Side-by-Side Economic Process Model for the Comparison and Evaluation of Magnetic Bead-Based Processes and Legacy Process for the Manufacturing of Monoclonal Antibodies. Processes 12, 2563, doi:10.3390/pr12112563 | Section 2.1 and 2.2 and Table 1 for the legacy (CHROM) route: 500 L production bioreactors, harvest titre 6.6 g/L (and 10.8 g/L), four reactors in staggered mode, 15 batches per reactor, 60 batches a year in 335 days of operation, seed train 15 d, production culture 14 d, downstream batch 2 d, total batch time 31 d; biomass content 10 % at 6.6 g/L, solid carry-over 5 %, centrifugation yield 92 %, depth-filter capacity 250 L/m2, flux 200 L/(m2 h), depth-filtration yield 95 %, resin life 100 cycles, overall process yield 62 %; Table 2: output 123 kg per 60 batches | read (MDPI PDF); CC BY 4.0, facts only, no table or figure reproduced | D-001 to D-003, D-005, D-007, D-012, benchmarks |
| SRC-2 | Petrides, D.; Carmichael, D.; Siletti, C.; Koulouris, A. (2014) Biopharmaceutical Process Optimization with Simulation and Scheduling Tools. Bioengineering 1(4), 154-187, doi:10.3390/bioengineering1040154 | Section 2.2 and Table 1 of a 15 000 L platform process at about 2 g/L: medium powder 448.52 kg per batch (29.9 g per L of culture) and 17 g/L in the initial charge, fermentation 12 d; centrifuge yield 96 %; Protein A binding capacity 15 g/L, elution 5 column volumes of 0.6 wt% acetic acid with the product in 2 of them, 14 column volumes for equilibration, wash and regeneration, step yield 90 %, resin replaced after 60 cycles; UF/DF yield 97 %; ion exchange 40 g/L, 16 column volumes plus 5 of elution, yield 90 %; water for injection 2617.62 kg and serum-free medium 23.00 kg per kg of purified antibody; overall downstream yield 64.4 % | read (MDPI PDF); CC BY 4.0, facts only | D-004, D-007, D-008, benchmarks |
| SRC-3 | PubChem compound records 5988 (sucrose), 6274 (L-histidine), 6503 (tromethamine), 23672064 (sodium dihydrogen phosphate) and the EBI OLS ChEBI entries for them and for polysorbate 80 | identity: formula, molar mass, InChIKey, CAS and ChEBI id of the buffer and formulation chemicals | read (PUG REST and OLS, 2026-12-02) | chemicals registry, materials |
| SRC-4 | The `thermo` 0.6.1 and `chemicals` 1.5.2 packages (core's environment) | liquid heat capacity of water at 310.15 K (method HEOS_FIT) and of acetic acid (VDI_TABULAR); ideal-gas heat capacities of O2, N2 and CO2 at 310.15 K (HEOS_FIT); the formation enthalpy of L-lactic acid (`Hfs`, method WEBBOOK) | open-source packages queried 2026-12-02; single values, facts only, with their source and method; not open data (library ADR 0037) | materials, D-009 |
| SRC-5 | The oxycaloric equivalent of aerobic metabolism, about -460 kJ per mol of oxygen consumed (Thornton's rule), a textbook relation of bioprocess thermodynamics | method only; no data taken | D-005, D-009 |
| SRC-6 | processes/lactic-acid-1, paracetamol-1, chlor-alkali-1, acetic-acid-1 (this library) | the pattern of a batch entry with lumped components and component separators; the sodium hydroxide and acetic acid producers the LCI links to | library, internal | D-006, D-012 |

Searched and not used: an open inventory of a chemically defined cell-culture medium (none
read; the medium's composition is ASSUMED, D-004); open per-batch masses of single-use bags,
filter capsules or chromatography media (none read; ASSUMED, D-012); an open figure for the
energy of a biopharmaceutical plant's process equipment or its clean rooms (none read; the
process drives are ASSUMED, the HVAC is an open input, D-009); open kinetics or a metabolic
model of a CHO fed batch at this titre (none read; the culture is lumped conversions, D-005);
open virus-clearance or host-cell-protein clearance figures per step (none read; ASSUMED,
D-007, D-008).

## D-001 Route and boundary (2026-12-02)

**Decision.** The platform route of SRC-1's CHROM case, which is also SRC-2's: fed-batch CHO
culture, harvest by centrifuge and depth filtration, Protein A capture, low-pH virus
inactivation, cation-exchange bind-and-elute and anion-exchange flow-through polishing, virus
filtration, UF/DF against the formulation buffer, sterile filtration and filling into
drug-substance containers.

**Why.** It is the route both open sources model, it is the industry's platform for IgG, and it
is the one the issue asks for. It is also the hardest test of the library's files: a batch
plant whose unit operations core does not model at all.

**Rejected and recorded.**
- **Magnetic-bead capture (SRC-1's MAG-1 and MAG-2).** Integrates clarification and capture in
  one step, and SRC-1 models it as cheaper and higher-yielding (72 to 75 % overall against
  62 %). Not taken: it is a single-supplier technology at pilot and early manufacturing scale,
  and the library's first entry should be the platform everyone else is compared against.
  A second entry could take it, reusing this one's upstream.
- **Perfusion or intensified fed batch.** Higher volumetric productivity and a smaller
  bioreactor, but a continuous downstream and a cell-retention device, neither of which core
  can model any better and for which no open per-batch data were read.
- **Microbial expression (E. coli).** Cheaper and faster, but not for a glycosylated full-length
  IgG; a different product.
- **A larger stainless plant (2000 L and above).** SRC-1's 500 L single-use case keeps every
  number inside one coherent, citable source; the yields SRC-1 models do not depend on scale, so
  a larger version of this entry is an arithmetic change of the batch size, not a new design.
- **Protein A with a modern high-capacity resin (50 to 80 g/L).** It would shrink the column
  about fourfold and with it most of the buffer volume, which is this process's dominant flow.
  Not taken because no open source read here states a capacity: SRC-2's 15 g/L is the one open
  figure, and taking it keeps the buffer volumes traceable. The sensitivity is stated in D-007.

**Boundary.** From the bought medium powder, water for injection, buffer and formulation
chemicals and sterile air to the formulated bulk drug substance at the filling station; the cell
concentrate and the spent filters to inactivation and disposal, the spent buffers to the site's
wastewater treatment. Outside: cell-line and medium development, the vial thaw and flask stages
(lumped into the seed train, L-8), fill and finish into vials or syringes, frozen storage and
cold-chain transport, the generation of the water for injection and the clean steam, and the
classified rooms' air handling (D-009, D-012).

## D-002 Capacity, product and operating hours (2026-12-02)

SRC-1's campaign, taken as it stands: four 500 L production bioreactors, 15 batches each, 60
batches in 335 days of operation (8040 h). At the harvest titre of 6.6 g/L, each batch holds
3300 g of antibody and, at the overall yield of D-007 and D-008, 2047 g leave as drug substance:
122.8 kg a year, against the 123 kg SRC-1 models for this route. The agreement is a check, not a
fit: the inputs are the step yields, not the output.

The product is 48.27 kg per batch of formulated solution at 42.4 g of antibody per kg
(about 45 g/L), in 20 mM histidine, 8 wt% sucrose and 0.02 wt% polysorbate 80. The LCA's
functional unit is 1 kg of that solution; 1 kg of antibody is 23.58 kg of it.

## D-003 Batch basis, recipe and the campaign (2026-12-02)

`process/recipe.yaml`: one batch is one production bioreactor's harvest. The cycle is 134 h
(8040 h / 60 batches) with the production bioreactors as the bottleneck, so the flowsheet's
year averages and the recipe agree (no `cheme.recipe-basis` finding).

- **Seed train** (`SEED`, four trains in parallel, one per production bioreactor): fill 4 h,
  expansion 360 h (SRC-1's 15 d), transfer 2 h, changeover 8 h; 374 h per batch, 93.5 h per
  batch over the four trains. The vial thaw, flask and N-2 stages run inside those 15 days in
  their own vessels and are not modelled separately (L-8).
- **Production bioreactor** (`CULTURE`, four in parallel): fill 6 h, culture 336 h (SRC-1's
  14 d), harvest 6 h, single-use changeover 84 h and campaign stand-by 104 h; 536 h per batch,
  134 h over the four units. The last two are ASSUMED and are what SRC-1's plan implies: 15
  batches per reactor in a year at a 14 d culture leave about 24 d of reactor occupancy per
  batch, of which 14.8 d are fill, culture and harvest; SRC-1's own words for the rest are a
  ten-day break after each group of four batches. The split between changeover and stand-by is
  ours.
- **Downstream train** (`DSP`, one train over ten steps): harvest 4 h, capture 14 h, hold 3 h,
  cation exchange 10 h, anion exchange 4 h, virus filtration 3 h, UF/DF 6 h, formulation and
  filling 4 h: 48 h, SRC-1's two-day downstream batch. The split between the steps is ASSUMED;
  SRC-2's step times at 30 times the scale (capture 26 h, ion exchange 22 h, virus filtration
  2.8 h, UF/DF 5 and 8 h) are the sanity check.

One batch takes 760 h (31.7 d) from the seed train's start to the filled drug substance, which
is SRC-1's 31 d total batch time; `cheme process recipe` reports 900 h because it counts the
production bioreactor's changeover and stand-by after the harvest as part of the same batch.
SRC-1 states that batch time twice and not alike: 31 d in its Table 1 and 29 d in its text,
against the same 15 d seed train, 14 d culture and 2 d downstream, which sum to 31. This entry
follows Table 1; the difference is the source's, not a reading error, and issue #572 recorded it
when the sources were first read.

**The cycle and the source's words.** SRC-1 also describes the staggering as giving "a harvest
every second day", which four 14 d cultures cannot sustain on their own (four reactors on a 14 d
culture harvest about every 3.5 d, and on SRC-1's own 15 batches per reactor and year about
every 6 d). This entry takes the campaign table instead (60 batches in 335 operating days, one
every 134 h), because the plant's output, the batch size, the flowsheet's year averages and the
LCI per kg must all share one basis; the quoted phrase describes how closely the harvests follow
one another inside a group of four, not the year's plan.

The inoculum is 10 vol% of the production volume (50 L), ASSUMED.

## D-004 Medium, water for injection and the charge (2026-12-02)

- **Medium powder 29.9 g per L of culture** (SRC-2's 448.52 kg per 15 000 L batch), for the seed
  train and the production bioreactor alike: 14.95 kg per batch. The basal charge and the
  fed-batch feed are one charge in this model; the feeding profile is a kinetic question core
  cannot ask (L-1).
- **Composition ASSUMED** (no open inventory of a chemically defined medium was read): 35 wt%
  glucose, 40 wt% amino acids and peptides (the lump AAM), 12 wt% glutamine, 13 wt% salts,
  vitamins and trace elements (the spectator lump SALT). The split carries the culture's
  stoichiometry (D-005) and nothing else; it is the entry's weakest input and an open one.
- **The medium charge is a lower bound, not a consumption.** SRC-2 measures its 29.9 g/L on a
  process that reaches about 2 g/L, and a culture that reaches 6.6 g/L cannot run on it. With
  the split above it would mean 59 % of all the amino acids fed ending up in secreted protein
  (6.6 g/L of antibody and 0.5 g/L of host-cell protein out of 11.96 g/L), with nothing left for
  biomass protein, maintenance or catabolism, and 10.5 g/L of glucose supporting 4.6 g/L of dry
  cell mass; a real high-titre fed batch feeds several times that, mostly through the feed
  medium. So the medium powder (7.30 kg per kg of antibody), the glucose, the oxygen uptake
  (D-005) and the off-gas carbon dioxide of this entry are all low, and the wastewater's organic
  load with them. The balance closes on what is fed; the feed itself is under-specified. A
  measured medium consumption per gram of antibody is the one open input that would raise all
  four together (D-012, benchmarks/biopharmaceuticals.yaml).
- **Water for injection**: 490 L for the medium, 10.5 L for the base, 5305 L for the process
  buffer and 502 L for the formulation buffer, 6308 kg per batch and 3082 kg per kg of antibody.
  It is generated outside the battery limit (D-009, D-012).
- The broth leaves the bioreactor at 514.5 kg (about 509 L at an ASSUMED 1010 kg/m3): the
  500 L working volume with what the base, the dissolved oxygen and the reactions add. Inside a
  750 L bag's headroom.

## D-005 The culture: lumped reactions, conversions and the gas (2026-12-02)

Core has no cell-growth, substrate-uptake or product-formation model (L-1), so the culture is
six conversion reactions over the medium (`process/reactions.yaml`), the same in the seed train
and the production bioreactor, with only the two protein syntheses in the production reactor:

| reaction | what | conversion of its key | basis |
|---|---|---|---|
| GROW | glucose + 0.5 glutamine + 3.25 O2 -> biomass (C5H7NO2) + 3.5 CO2 + 5 H2O | 0.70 of the glucose | ASSUMED, gives 4.6 g/L of dry cell mass |
| LACT | glucose -> 2 lactate | 0.18 | ASSUMED, gives 1.9 g/L of lactate |
| RESP | glucose + 6 O2 -> 6 CO2 + 6 H2O | 0.12 | ASSUMED; the three sum to 1, a glucose-limited end of the fed batch |
| GLNM | glutamine + 4.5 O2 -> 2 NH3 + 5 CO2 + 2 H2O | 0.09 of the glutamine | ASSUMED, gives 0.08 g/L of ammonia |
| MABF | 1345.4545 amino-acid residues -> 1 antibody | 0.5518 of the amino-acid lump | calibrated to SRC-1's titre of 6.6 g/L |
| HCPF | 454.5455 residues -> 1 host-cell protein | 0.0418 | ASSUMED 0.5 g/L of host-cell protein and DNA |

- GROW, LACT, RESP and GLNM balance their elements (`cheme validate` checks them). MABF and HCPF
  use lumps without a formula, so no element balance is evaluated for them (L-5); their
  coefficients conserve mass exactly, because the lump's 110 kg/kmol mean residue times 1345.4545
  is the antibody's 148 000 kg/kmol and times 454.5455 the host-cell protein's 50 000.
- The implied use of 55 % of the medium's amino acids for the product is high. It follows from
  the assumed medium composition (D-004), not from data, and both are open inputs: a measured
  medium consumption per gram of antibody would replace them.
- **The cells are not modelled.** No viable cell density, no growth rate, no feeding profile, no
  dissolved oxygen or pH dynamics, no cell-specific productivity. The biomass is a mass of
  C5H7NO2; the "10 % biomass content" of SRC-1 is a packed-cell volume, and the 4.6 g/L of dry
  mass taken here is an ASSUMED equivalent of it.
- **Air** at 0.01 vvm over the seed train and the culture, ASSUMED: 132 kg per batch, of which
  3.1 kg of oxygen is consumed. That is an oxygen uptake of about 0.58 mmol/(L h), which is not
  merely the low end of the range but three to five times below a real high-titre CHO culture's;
  it is the consequence of the under-specified medium (D-004), since the uptake here follows the
  assumed conversions instead of a measured demand, and the off-gas carbon dioxide (4.3 kg per
  batch) is low with it. A real plant also sizes its sparger and agitation from the uptake and
  kLa, which core cannot model (L-1). Oxygen enrichment and carbon-dioxide stripping control,
  which every real bioreactor needs, are not modelled. The vents SV101 and BV101 take every gas component out of
  the liquid; the off-gas carries no water vapour in this model (about 0.5 kg per batch if
  saturated, L-7).
- **pH control** with 10.5 L of 1 M sodium hydroxide per batch, as much base as the lactate the
  culture forms (ASSUMED). The base is carried unreacted in the broth, an inventory basis, not a
  speciation (as lactic-acid-1 does with its salts).

## D-006 What core calculates and what the script does (2026-12-02)

`cheme process propagate --fill` writes every interior stream: the two reactors from their
conversions, the vents and the nine separations from their `recovery:` fractions, the mixers and
the two splitters, and the two jacket duties (core ADR 0059). Every block and step balance
closes (`cheme process streams`), and there is no recycle.

`scripts/balance.py` (library ADR 0027) holds what core cannot do and what the flowsheet's
boundary streams cite: the medium charge and its composition, the air, the base, the column
volumes, cycles and buffer volumes, each buffer's recipe and the averaged process buffer, the
water and excipient recoveries that give each eluate's and the retentate's volume, the year
averages (per batch x 60 / 8040 h) and the duties Q1, P1, P2 and P3. It also repeats the whole
train independently of core (the same conversions and recoveries) and prints the titre, the
yields, the drug substance and the annual output; its product rate, 0.360201 kg/h, is
propagate's. `scripts/check_balance_scripts.py` of the library re-runs it and compares the 20
values the flowsheet cites.

No design specification is declared: the design input is the batch (500 L at 6.6 g/L), not an
annual rate, so no feed is solved for a target.

## D-007 Harvest and capture (2026-12-02)

- **Centrifuge CF101**: 92 % of the antibody to the centrate at SRC-1's 10 % biomass content,
  95 % of the cell mass removed (SRC-1's 5 % solid carry-over goes forward), and ASSUMED 5 wt%
  of the liquor and 8 % of the host-cell protein with the concentrate. The concentrate is 27 kg
  per batch at about 8 wt% solids.
- **Depth filtration DF101** (with a 0.2 um filter after it): 95 % of the antibody (SRC-1), the
  carried-over cells retained, ASSUMED 10 % of the host-cell protein and 1 wt% of the liquid as
  hold-up. Area 1.9 m2 from SRC-1's capacity of 250 L/m2, which passes the 480 L in 1.3 h at its
  200 L/(m2 h) flux.
- **Protein A PA201**: 2884 g of antibody are loaded. At SRC-2's dynamic binding capacity of
  15 g/L, a 50 L column (ASSUMED) and four cycles (ASSUMED) give 3000 g of capacity. Per cycle
  19 column volumes of buffer: 12 of phosphate-buffered saline for equilibration, wash and
  re-equilibration, 2 of 0.1 M sodium hydroxide for regeneration and 5 of 0.6 wt% acetic acid
  for elution (the 14 + 5 of SRC-2, split by us), 3800 L per batch. The product leaves in 2 of
  the 5 elution volumes (SRC-2), 400 L, at 90 % (SRC-2). ASSUMED: 1 % of the host-cell protein
  lump stays with the product (a 2-log clearance, which is conservative: 2.5 to 3.5 log is usual
  for this step, so the 22 ppm of host-cell protein the entry ends with is if anything
  pessimistic) and 2 % of the phosphate and sodium chloride.
  **The loading is aggressive.** 2884 g against the 3000 g the four cycles can bind is 96 % of
  the dynamic binding capacity, where a plant loads about 70 to 80 % of it to keep breakthrough
  off the product. A fifth cycle (3750 g of capacity, 77 % loaded) or a 65 L column would be the
  real answer; both add buffer volume, which is this process's dominant flow, so the decision
  belongs with the resin capacity above.
  **Sensitivity**: a modern 50 g/L resin at the same four cycles would need a 15 L column and
  about 1140 L of buffer, a quarter of this step's, and would cut the plant's water by about a
  half. Not taken (D-001), and the number to challenge first in a review.
- **Virus inactivation VI201 and filtration FI201**: the eluate is held at pH 3.5 for 60 min and
  neutralised with 20 L of 1 M Tris (5 vol% of the eluate, ASSUMED), then filtered: 99 % of the
  antibody, ASSUMED, the 1 % lost with the precipitate the neutralisation forms, with 20 % of
  the host-cell protein lump. The virus log-reduction the hold is there for is not modelled:
  core carries no virus titre (L-4).

## D-008 Polishing, virus filtration, UF/DF, formulation and the buffers (2026-12-02)

- **Cation exchange CX301** (bind and elute, 65 L, one cycle): 21 column volumes of buffer
  (SRC-2's 16 + 5), 1365 L; the product in 2 column volumes, 130 L, at 90 % (SRC-2); ASSUMED
  10 % of the host-cell protein lump through.
- **Anion exchange AX302** (flow-through, 10 L, 10 column volumes, 100 L): ASSUMED 95 % of the
  antibody and 30 % of the remaining host-cell protein through, the product in the load plus
  half the buffer as a chase. A membrane adsorber would do the same job in a single-use plant.
- **Virus filtration VF401**: a 20 nm filter with a 20 L buffer flush, ASSUMED 98 % of the
  antibody and 1 wt% of the liquid held up.
- **UF/DF UF401**: 7 diavolumes (ASSUMED) of formulation buffer at 30 g/L, 502 L, then
  concentration to 43.5 L (about 48 g/L); 97 % of the antibody (SRC-2). The excipients leave at
  the buffer's concentration, which is what a complete diafiltration does, and 99 % of the
  upstream buffer salts are washed out (ASSUMED).
- **Formulation and sterile filtration FM401**: ASSUMED 2 % of the batch lost in the filtration,
  the release samples and the line's hold-up.
- **Buffer recipes, all ASSUMED** (none was read in an open source): phosphate-buffered saline
  20 mM phosphate and 150 mM sodium chloride; 0.1 M sodium hydroxide; 0.6 wt% acetic acid
  (SRC-2); 25 mM acetate for the cation exchanger with 100 mM sodium chloride in its elution
  (SRC-2's gradient end) and 0.5 M for its regeneration; 25 mM Tris with 50 mM sodium chloride
  for the anion exchanger; 1 M Tris for the hold; 20 mM histidine, 8 wt% sucrose and 0.02 wt%
  polysorbate 80 for the formulation.
- **One averaged process buffer.** The flowsheet carries the seven chromatography buffers as one
  stream of 5305 L whose composition is their volume-weighted average, split to the steps that
  use them (L-9). The script computes each buffer separately; the mass balance, the salt
  amounts and the LCI (which is per feed, not per stream) are the same either way, and the
  flowsheet stays readable. What is lost is which salt is in which step's waste.

## D-009 Utilities and heat (2026-12-02)

| stream | what | from | year average |
|---|---|---|---|
| Q1 | medium warmed from 293.15 to 310.15 K in T-101, LP steam through the tank's hot-water loop | scripts/balance.py (515 kg x 4.181 kJ/(kg K) x 17 K) | 0.074 kW |
| Q2 | seed bioreactor jacket, cooling water | core's conversion duty | 0.009 kW |
| Q3 | production bioreactor jacket, cooling water | core's conversion duty | 2.67 kW |
| P1 | bioreactor agitators, blowers and medium pumps, 0.5 kW over 696 h | ASSUMED | 2.60 kW |
| P2 | disc-stack centrifuge and depth-filter pump, 8 kW over 2 h | ASSUMED | 0.119 kW |
| P3 | chromatography, virus-filtration and UF/DF skids and the buffer pumps, 3 kW over 48 h | ASSUMED | 1.07 kW |

Per kg of antibody: 248 kWh of electricity, 4.9 kWh of LP steam, 5.8 kWh removed by cooling
water. The metabolic heat alone is 0.080 kW (Q3 without P1): the culture of 500 L releases about
45 MJ over 14 days, less than the agitator work, which core adds to the jacket's duty (ADR
0059). Crediting all of P1 to the broth is an upper bound: the blower's work does not all end in
the liquid.

**What is not here, and is larger.** The classified rooms' air handling, the generation of the
6.3 t of water for injection per batch (a multiple-effect still at an ASSUMED 0.1 kWh/kg would
be about 630 kWh per batch, more than every drive in the table) and the clean steam of the
sterilisation in place are site utilities outside this battery limit. In published
biopharmaceutical assessments they dominate. They are recorded as open inputs and as LCI gaps
(D-012), never as zero.

No heat integration: nothing in this plant is hot.

## D-010 Wastes and emissions (2026-12-02)

- **Spent buffers, filtrates and permeates**, 6.33 t per batch (3093 kg per kg of antibody): a
  dilute salt solution (about 0.7 wt% dissolved salts, mostly sodium chloride and sucrose) with
  the medium's residues, the lost antibody and the host-cell protein. Cell-culture effluent is
  inactivated before it leaves a GMP plant; the inactivation's heat or chemicals are not counted
  (an open input). Then to the site's biological treatment.
- **Cell concentrate and spent depth-filter solids**, 33 kg per batch, to inactivation and
  disposal or anaerobic digestion.
- **Off-gas**, 133 kg per batch of sparged air carrying 4.3 kg of carbon dioxide from the
  culture: biogenic carbon (the medium's sugar), through the exhaust filters.
- The single-use bags, filter capsules, resins and membranes leave as solid waste every batch
  and are consumables of `lca/lca.yaml` with their disposal (D-012), not streams.
- The buffer and medium tanks' breathing is declared negligible (the solutions are aqueous salts
  and sugars at ambient temperature); the exhaust filters' water vapour and the cleaning and
  sterilisation utilities are declared exclusions in `lca/lca.yaml`.

## D-011 Hazards (2026-12-02)

This plant has no reaction hazard in the usual sense: no exothermic chemistry, no flammable
solvent, no pressure beyond 300 kPa(a), nothing above 310 K. `cheme process reactor-hazards`
would screen the culture's heat (45 MJ per batch, an adiabatic rise of about 20 K over 14 days),
which is not a runaway scenario. What matters instead:

- **Biological containment.** CHO cells are not pathogens, but the broth and every effluent are
  inactivated before disposal (D-010) and the plant is a classified, closed, single-use train.
  A bag failure is a spill of 500 L of broth into a clean room: a containment and cleanup case,
  not a toxic one.
- **Contamination.** The real hazard to the product is a contaminated or mycoplasma-positive
  culture, lost after the 29 to 31 days of occupancy the source states (D-003). The answers are
  sterile boundaries, single-use
  assemblies with integrity tests, filter integrity testing and the seed train's release
  testing; none of them is in this concept.
- **Sodium hydroxide** (0.1 M to 32 wt% as delivered) and **acetic acid** (glacial as delivered)
  in the buffer preparation: corrosive, the usual handling and eye-wash provisions.
- **Low-pH hold and neutralisation**: pH 3.5 to 7 in one vessel, an exotherm of no consequence
  at these concentrations, but a product-quality step (hold time and temperature) that a GMP
  plant controls and records.
- **Oxygen-deficient atmosphere** around a carbon-dioxide-sparged bioreactor room and the
  exhaust filters, if the room ventilation fails.
- **Operator exposure** to the product: a therapeutic antibody is a potent biological; the
  filling station is the exposure point and needs containment and occupational limits that this
  concept does not set.

## D-012 Preliminary gate-to-gate LCI (2026-12-02)

`lca/lca.yaml`, written by `cheme assess lca --write`: every exchange per kg of formulated drug
substance (x 23.58 for a kg of antibody), from the flowsheet's year averages, plus six
consumables per batch (the single-use bioreactor bags, the mixer and hold-bag assemblies, the
depth and sterilising filters, the Protein A resin, the polishing resins, the virus and UF/DF
membranes), each with its disposal. The resins follow SRC-1's resin life of 100 cycles: 2 L of
Protein A per batch; the plastic masses are ASSUMED (no open per-batch figure was read) and are
the entry's crudest LCI input.

Linked in the Atlas build (`scripts/build_lci.py`): the sodium hydroxide to chlor-alkali-1, the
acetic acid to acetic-acid-1, the LP steam as heat (`lca/mappings.yaml`); the water for
injection, the electricity, the cooling water and the wastewater through the shared
`lci/mappings.yaml`. Gaps, as the build reports them (21 of them): the medium powder, the
sodium chloride, the phosphate, the Tris, the histidine, the sucrose, the polysorbate 80, the
compressed air, the cell cake and every consumable with its disposal. The off-gas is no longer
a gap (2026-12-13, library ADR 0056): it is written as released (`emission: true`), its carbon
dioxide as a biogenic emission to air (2.10 kg per kg of antibody, from the medium's glucose), the
nitrogen and the oxygen of the sparged air as free, and the components its template lists at 0 kg
as declared zeros. The water for
injection links as deionised water, which understates it: water for injection is distilled from
purified water and carries that energy. No impact results (`lca/results.md`: every contribution
is a gap).

The LCI's shape is the point: by mass it is water and buffer salts; by burden it is probably the
consumables, the medium and the facility, none of which has a background yet.

## D-013 Dedicated train (2026-12-02)

Library ADR 0035: the four bioreactors and the one downstream train make only this antibody.
Real multi-product biopharmaceutical plants campaign several products through the same suite
with changeovers and cleaning validation between them; that is out of scope here.

## Core features used (core 1.13.0)

- `reactions:` on a conversion reactor with six reactions and their heats (ADR 0059 writes the
  duty); `recovery:` component separators on nine steps (ADR 0070); mixers and `split:`
  splitters; `cheme process propagate --fill` for every interior stream.
- `process/recipe.yaml` with parallel unit procedures, a multi-unit procedure and the
  `cheme.recipe-basis` agreement (ADRs 0051, 0052, 0070).
- `cheme process build` for the BFD and PFD; `cheme assess lca` with per-batch consumables and
  their disposal (ADR 0053); `cheme check` gates.

## Core limits hit (each a candidate core issue; listed on core#388)

- **L-1** No cell-culture model: no growth, substrate-uptake or product-formation kinetics, no
  viable-cell density, no fed-batch feeding profile, no oxygen transfer (kLa), no pH or
  dissolved-oxygen dynamics. The culture is six conversion reactions whose conversions are
  assumed or calibrated to the titre (D-005), and the bioreactor's oxygen demand follows from
  them instead of from a transfer rate.
- **L-2** No chromatography model: no isotherm, no breakthrough, no gradient, no cycle. Every
  column is a component separator whose recoveries carry the sourced step yield, the eluate's
  volume as a water share and the impurity clearance as an assumption; the column volumes,
  cycle counts and buffer volumes are computed in `scripts/balance.py` from binding capacities
  and column volumes (D-007, D-008).
- **L-3** No membrane model: ultrafiltration and diafiltration are a component separator with a
  water share and an excipient share that encode the concentration factor and the diavolumes
  (D-008); no flux, no transmembrane pressure, no rejection coefficient, no fouling.
- **L-4** No virus or biological-impurity model: no virus titre, no log-reduction value, no
  host-cell protein or DNA as modelled quantities (they are a lump with assumed clearances), no
  product-quality attributes (aggregates, charge and glycan variants, leached Protein A,
  endotoxin). A biopharmaceutical design is judged on exactly these, and none of them is in the
  files.
- **L-5** A reaction whose components carry no formula gets no element balance
  (`element-balance-not-evaluable`, info). The antibody, the host-cell protein and the
  amino-acid lump have none, so MABF and HCPF are checked only on mass, by construction of their
  coefficients (D-005). A protein pseudo-component with an elemental composition would close
  this.
- **L-6** No property package covers a cell-culture broth, a protein solution or these buffers
  (`cheme process props --coverage`: no package), so no density, enthalpy or phase is
  calculated and the heat capacities are water-equivalents (materials.yaml).
- **L-7** A bioreactor's vent carries no water vapour in a component separator: the off-gas
  would be saturated at 310 K (about 0.5 kg per batch), which the model leaves in the broth.
- **L-8** A recipe's unit procedure is one vessel or a declared list of steps; a seed train of
  four expansions in four vessels is one lumped procedure here, so its individual stages, their
  volumes and their media are not sized (D-003).
- **L-9** A buffer kitchen is not modelled: seven buffer recipes, their preparation vessels,
  hold times and transfer panels are one averaged buffer stream (D-008). Core has no notion of
  a solution recipe made from solids and water with a stated molarity, which is how every buffer
  in this industry is specified.

## Open inputs

A measured medium consumption and composition per gram of antibody, which also sets the glucose,
the oxygen uptake and the off-gas carbon dioxide (D-004, D-005); open per-batch masses of the
single-use assemblies, filters and chromatography media; the energy of the clean rooms, the
water-for-injection plant and the clean steam; a modern Protein A binding capacity from an open
source (D-007); per-step host-cell-protein and virus clearances; the inactivation duty of the
effluent; and a review by a bioprocess engineer before this entry is presented as a reference
process.
