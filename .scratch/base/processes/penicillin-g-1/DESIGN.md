# Design decisions, limits and sources

Benzylpenicillin potassium by aerobic fed-batch fermentation, 2000 t/a of non-sterile bulk
crystalline salt. Concept stage, carried to basic engineering with a HAZOP.

This file records **why** the design is what it is. It does not repeat the numbers: those live in
`process/*.yaml`, `equipment/`, `piping/`, `control/` and `layout/`, each with its own
`provenance:` and `source:`. Where a decision and a file disagree, the file is the design and this
note is out of date; say so in `PROGRESS.md` and fix one of them.

A value is **ASSUMED** when no source was found for it. Every such value says so where it lives.
Nothing here is client data, licensor data or a vendor quotation: there is no client.

---

## 1. What this plant is, and what it is not

**D-001 Route.** Aerobic fed-batch fermentation of *Penicillium chrysogenum* on glucose, soybean
oil and a phenylacetic acid side-chain precursor; mycelium filtered off; the filtrate acidified to
pH 2.5 and extracted into n-butyl acetate; the extract concentrated under vacuum and the potassium
salt crystallised by metathesis with potassium acetate in methanol; filtered and vacuum dried;
solvent and methanol recovered by distillation and recirculated. This is the classical industrial
route and the one the open sources describe. No enzymatic or solvent-free variant is considered.

**D-002 Product and capacity.** 2000 t/a of benzylpenicillin potassium, non-sterile bulk
crystalline, at 8064 h/a (336 days, ASSUMED). The user set the product and the capacity.
*Not in scope:* sterile grades, sterile crystallisation, aseptic filling, the clean-room
classification and the qualification a sterile product needs; conversion to 6-APA or to
semi-synthetic penicillins; formulation. The plant ends at a dry bulk solid going to packing.

**D-020 Tagging.** Area 100 medium, 200 air and fermentation, 300 filtration, 400 acidification,
500 extraction, 600 crystallisation and drying, 700 solvent recovery. Letters run A, B, C … J,
skipping I. Five P&ID sheets, one per block of the flowsheet, with the air supply and the seed
train on the fermentation sheet because they serve nothing else.

**D-021 Materials of construction.** Broth-contact and product-contact metal is 316L: the broth
carries chloride, it is at pH 2.5 after acidification, and the product is an API. Non-contact
storage is 304. Air upstream of the sterile filters is carbon steel, downstream of them 316L.
93 wt% sulfuric acid is carbon steel, which is right at that strength and wrong when diluted
(D-030). No corrosion study was done; these are the usual choices for the service.

---

## 2. The fermentation

**D-003 Scale and the number of fermenters.** Nine production fermenters of about 337 m3, each
holding 242.5 m3 of broth at harvest, on a 271.8 h cycle. The arithmetic that fixes this is in
`process/recipe.yaml` and is worth repeating, because only one of its terms is free:

- the plant must make 267.0 batches a year to reach 2000 t/a at 7760 kg of penicillin a batch, so
  **a batch must be harvested every 30.2 h** whatever the vessel count;
- the fermentation is 230 h, which the records give;
- therefore the vessel count is (230 h + turnaround) / 30.2 h, and **every 30.2 h of turnaround
  costs one 337 m3 fermenter**.

The turnaround is 41.8 h: fill 7, inoculate 1, harvest 10, clean 16, sterilise 3.5, hold 4.3.
An earlier draft assumed 72 h and so ten vessels; it did not survive being written out as
operations, because the sterilisation in place, once core computes it from the vessel's metal and
its jacket instead of being guessed at, is 3.5 h and not the 18 h assumed, and 34 h of the
turnaround had nothing in it. The whole turnaround is ASSUMED (L-16).

**The scale-up is the weakest load-bearing assumption in the design.** The industrial records are
of a 100 m3 vessel; 242.5 m3 is ASSUMED. It was not taken on faith: `cheme process fermenter`
checks it against the oxygen transfer and the heat removal, and it passes both with margin
(required kLa 112 1/h against a declared 350; peak duty 1846 kW against a cooling UA·dT of
5460 kW). That the vessel is feasible does not make it the right size; a larger or smaller vessel
would change the count and the capital.

**D-004 Lumps.** The mycelium X is the average microbial lump CH1.8O0.5N0.2 per C-mol with an
ASSUMED 5 % ash: no elemental analysis of *P. chrysogenum* was found, and the industrial records do
not measure biomass at all (L-2). NUT is the complex nitrogen source's solids, a spectator with an
ASSUMED protein-like formula that exists only so the component balances can be evaluated (L-14).
OIL is soybean oil carried as triolein (L-3).

**D-005 Feed rates and the medium.** Calibrated to reproduce the records' consumption per kg of
penicillin: 5.63 kg of glucose (records 4.2 to 7.2) and 2.00 kg of oil (records 1.6 to 2.4). The
syrup strength, the nitrogen source and its strength, the broth density of 1050 kg/m3 and the
2 % of the glucose left unconsumed are all ASSUMED (L-6, L-12, L-14).

**D-006 Reaction model.** Four net conversions of the glucose plus the precursor's oxidation, not
kinetics: core carries no growth or product-formation kinetics and none was taken from a source
(L-4). The conversions are set from the records' feed ratios and the simulator's own yield
parameters, and they reproduce its maintenance coefficient to about 4 %. `cheme process fermenter`
solves the same batch from the yields instead of the conversions, and the two agree to 3.5 % on
growth and product but differ by 18 % on maintenance, because that command carries glucose as the
only substrate while the flowsheet also burns the oil. The arithmetic is in
`process/reactions.yaml`. The 18 % is the slack in the assumption that every mole of the oil goes
to maintenance and none of its carbon to cells or product (L-3), and it is the largest single
uncertainty in the fermentation balance. The design takes the higher substrate demand of the two.

**D-007 The precursor, and a published number that cannot be right.** One mole of phenylacetic
acid per mole of penicillin is the stoichiometric minimum, 0.4072 kg per kg. **Both open per-kg
figures for the precursor lie below that minimum** (about 0.30 for penicillin G, 0.36 for
penicillin V), so neither can hold as stated for a 1:1 incorporation; they must be on a different
basis, or on a salt, or wrong. Rather than copy a number that does not balance, the design takes
an ASSUMED 85 % incorporation, 0.479 kg per kg, with the remaining 15 % oxidised by the mould
(L-5). The sulfur of the beta-lactam ring comes from the medium's ammonium sulfate.

**D-008 Air and sterility.** 0.6 vvm, the records' average, compressed to 350 kPa(a), cooled and
filtered through 0.2 micrometre sterile filters. The compressors K-201 are three at 50 % and the
sterile filters two at 100 %: a fermentation cannot be restarted, so losing the air for more than
a few minutes loses every batch in progress, and the spares are bought for the batches, not for
the machines. The compression is modelled as one adiabatic stage, which overstates the power an
intercooled machine would need by roughly 8 % (L-19). The exhaust filters F-201 are containment as
much as sterility: the plant must not vent viable spores, and a wetted hydrophobic filter blocks
and can over-pressure the vessels, which is a HAZOP node.

**D-009 Heat.** No formation enthalpy of benzylpenicillin or of the biomass lump is published, so
the usual route to a heat of reaction is closed (L-7). Instead **every aerobic reaction carries the
metabolic heat on its own oxygen at 460 kJ/mol** (SRC-11). The flowsheet's energy balance then
gives the fermenters' duty directly, 13 456 kW, and `cheme process fermenter` is an independent
check of the same quantity rather than its only source. Two sanity checks that the correlation is
the right magnitude: it reproduces the standard heat of combustion of glucose to 2 % and the
calorific value of a vegetable oil to 5 %. The fermenter check gives 10 845 kW from the batch's own
oxygen uptake, which excludes the oil's; the design takes the higher.

The agitation power enters the broth and the cooling duty; the air compression does not, because
the aftercooler rejects it to cooling water before the air reaches the vessel. That is why the
compressors are drawn as their own step K201 with their own aftercooler E202, and not left inside
the fermenter's power as an earlier draft had them.

**D-059 A dynamic model of the batch, in Python and as an FMU.** The four net conversions of
D-005 give the right quantities per batch and no time in them (L-4), so the oxygen uptake, the
metabolic heat and the chilled-water duty are averages over 230 h. The chiller, the air plant and
the fermenter coil are sized by the peak. The `fermenter:` block of D-012 does give a peak
(`cheme process fermenter`, ADR 0082: OUR peak 43.9 against mean 33.8 mmol/(L·h), a ratio of
1.30, and a peak cooling duty of 1846 kW), but it reads that peak off the **declared** growth
profile — the segments and the growth share this design wrote down — so it is an input restated,
not a result. What no file of this design held is a peak that follows from kinetics.
`process/workers/penicillin_fermenter.py` integrates the batch: five states (biomass, carbon
source in glucose equivalents, penicillin, dissolved oxygen, volume), the structure Bajpai and
Reuss published in 1980 (SRC-16) — Contois growth, substrate-inhibited production, the
Herbert–Pirt substrate split, first-order hydrolysis of the penicillin formed — written here from
that structure, not copied. `process/workers/fermenter_fmu.py` is the same model as an FMI 2.0
co-simulation slave, built by `scripts/build_fmu.py`; the FMU itself is a build artefact and is
not committed (it carries a platform binary nobody can review, and PythonFMU builds `win64` and
`linux64` only, so the one built on this machine does not run on it).

**Where the numbers come from, and the one that is fitted.** Seven parameters are published
values of the same model (SRC-17: μ_x 0.11 1/h, the Contois constant 0.006 kg/kg, K_p, K_i, the
hydrolysis constant 0.01 1/h, Y_x/s 0.47 kg/kg and the maintenance coefficient 0.029 kg/(kg·h)).
Five are ASSUMED here with their reason in the file (the oxygen half-saturation, Y_p/s, Y_p/o,
kLa, the feed policy). **One is calibrated to this design: μ_p = 0.01442 1/h**, the value that
ends the batch at the design's 32 kg/m³.

**What it says about the design.** Run twice, which is the whole point of having it:

| | published μ_p (0.00506) | fitted μ_p (0.01442) | design (D-005, `cheme process fermenter`) |
|---|---|---|---|
| titre | 13.4 kg/m³, 3253 kg | **32.0 kg/m³, 7760 kg** | 32 kg/m³, 7760 kg |
| dry cells at harvest | **42.8 kg/m³, 10 380 kg** | 35.0 kg/m³, 8479 kg | 45 kg/m³, 10 402 kg |
| carbon source fed | 75 260 kg | 75 260 kg | 75 260 kg |
| oxygen taken up | 63 460 kg | 63 264 kg | 54 097 kg |
| oxygen uptake rate, peak / mean | 49.3 / 42.4 | 49.2 / 42.3 mol/(m³·h) | 43.9 / 33.8 |
| metabolic heat per batch | 912 GJ | 909 GJ | 778 GJ |

With the **published** parameters and this design's own carbon, the model reproduces the design's
biomass to 0.2 % — 10 380 kg against 10 402 — and reaches 42 % of its titre. Nothing was fitted to
get that; the growth side of the design and the published model agree. The titre does not: the
design's 32 kg/m³ needs a specific productivity **2.85 times** the published laboratory one, which
is the single number this whole model exists to expose. Whether the industrial strains behind
SRC-1 and SRC-2 are that productive is not published, and it is the first thing a trial would
measure. Fitting μ_p to the titre then buys the penicillin with biomass, 22 % of it, because the
carbon is fixed: the same 75 260 kg makes the design's cells or its penicillin, not both, at
published yields.

The oxygen is 17 % above the design's in both runs, and so is the metabolic heat, because both
follow the maintenance term — whose published coefficient the
design's own substrate split independently supports (0.034 against 0.029 kg/(kg·h)). That
agreement is what the 17 % costs; one of the two oxygen figures is wrong and the model says the
design's is the low one.

**The peak-to-mean ratio is 1.16, against the 1.30 the `fermenter:` block reads off the declared
profile**: the kinetics make the demand flatter than the profile this design assumed, and the
peak is what the chiller and the air plant are sized on, so the 12 % between the two is a real
difference and the one this model was written to settle. It is the reassuring direction — a
vessel's oxygen demand is nearly flat once the biomass is grown, so sizing the chiller and the
air plant on a batch average is not the error it might have been — for one
vessel. Nine vessels staggered at 30.2 h is a different question (OI-33). Dissolved oxygen stays
above 72 % of saturation throughout at the declared kLa of 350 1/h, consistent with the 112 1/h
the fermenter check requires.

**What it is not.** No morphology, no pH or temperature dynamics, no viscosity effect on kLa, no
contamination or strain degeneration, no oil hydrolysis: the oil's carbon enters as a glucose
equivalent in the same feed, which is why the effective feed is 1038 kg/m³ and not the 615 kg/m³
of a 50 wt% syrup. Nothing here is measured on this plant, no value in `process/flowsheet.yaml`
comes from it, and `cheme maturity` is unchanged by it: it is a representation of the design's own
quantities in time, which is worth exactly as much as the structure and the eight sourced numbers
behind it. It does not close L-4.

---

## 3. Recovery

**D-010 Mycelium filtration.** Two rotary vacuum drum filters with wash at 50 % each, both
running. Recoveries ASSUMED. The cake carries 0.5 % of the penicillin away, the largest single
loss of the recovery train after the extraction (L-10). The cake holds live mould and must be
inactivated before it leaves the site; that treatment is outside the battery limit.

**D-011 Acidification and extraction.** The filtrate is acidified to pH 2.5, because the free acid
partitions into butyl acetate and the salt does not, and chilled to 277 K, because benzylpenicillin
hydrolyses in acid. **The residence time between the acid and the extract is the design variable
that governs the loss**, which is why the mixer is in-line, the chiller is immediately after it and
the contactors are centrifugal rather than a column: the contact time is seconds, not minutes.
The extraction recovery is ASSUMED (L-1: no benchmarked property package of core covers this
partition, so no distribution coefficient and no stage count are calculated).

**D-012 Crystallisation and drying.** Metathesis with potassium acetate in methanol, cooled to
291 K, then filtered, washed and vacuum dried at 318 K in one agitated filter-dryer, so the product
is never exposed. 318 K is below the range the patent dries at, because the salt is heat labile.
The carry-over of solvent into the cake was **not** taken from a source: it was set by what the
product must meet. At 0.05 % of the slurry's butyl acetate and 0.1 % of its methanol the dried cake
holds about 2240 ppm and 960 ppm, against the 5000 and 3000 ppm that ICH Q3C allows a class 3 and a
class 2 solvent by default, and the volatiles sum to 0.35 wt%, inside the pharmacopoeial loss on
drying. An earlier draft carried 0.2 % of each and so 8500 ppm of butyl acetate, which would have
failed. The crystal habit and size distribution are not designed (L-15, L-17) and they decide
whether the filter-dryer works at all.

**D-013 Solvent recovery.** Two columns return butyl acetate to the contactors and methanol to the
crystalliser, both at ASSUMED recoveries, with a purge that bleeds the metathesis's acetic acid out
of the loop: it is the only way out for it. Neither column is sized. Butyl acetate, methanol and
water are an azeotropic system no benchmarked package covers (L-1, L-11), so the stage counts are
ASSUMED and the duties are hand estimates.

**D-014 Cleaning.** 2 wt% caustic then 1 wt% nitric acid, a tenth of each vessel's working volume,
three rinses. Entirely ASSUMED (L-16): the regime a real plant validates comes from its soil and
its own cleaning study. Over 267 batches a year the plant uses about 143 t of sodium hydroxide and
70 t of nitric acid, which the LCA wants.

**D-016 Sterilisation.** Continuous for the medium, with an ASSUMED 72 % regenerative recovery;
in place for the vessels at 394 K for 30 minutes, the usual moist-heat condition. **Neither the
holding time of the continuous steriliser nor the Del factor of any vessel is computed** (L-16).
The sterilisation of a fermenter is the one operation whose failure loses a batch outright, and
this design does not yet demonstrate it; sizing it is an open item.

---

## 4. Utilities, layout and safety

**D-019 Utilities.** LP steam at 450 kPa(a), 1811 kW. Chilled water 280/286 K, 13 784 kW, almost
all of it the fermenters: the service is chilled water and not cooling water because the records'
model takes its fermenter coolant in at 285 K. Cooling water 298/308 K, 5200 kW. Electricity
8600 kW, of which the air compressors and the fermenter agitators are 95 %. No heat integration
(L-11): the plant has 1811 kW of heating against 19 000 kW of cooling, so there is little to
integrate, but the air aftercooler's 3950 kW at 465 K is the one stream worth a second look.

**D-022 Storage.** Seven days of each bought-in feed. The phenylacetic acid tank is vented to a
carbon bed: the acid has a strong and persistent odour and it is the usual neighbour complaint
against a penicillin plant. The ammonia bullet is the single largest acute hazard on the site.

**D-023 Exchangers.** All areas are screening values at ASSUMED overall coefficients. The air
aftercooler E-202 comes out at about 1300 m2 as a shell and tube, which is large enough that a
finned or plate-fin design should be looked at.

**D-029 Hazardous areas.** Butyl acetate and methanol make the solvent yard and the recovery train
a hazardous area; their tanks, bunds and vents set it. The air intake filter must be sited away
from both of them and from the fermenter vents.

**D-030 The hazards this plant has.** Ammonia under pressure; 93 wt% sulfuric acid, with carbon
steel that is only right while the acid is strong; methanol, toxic by every route; butyl acetate,
flammable; caustic and acid that must not meet; and benzylpenicillin dust, a potent sensitiser,
which is why the packing room is segregated and held under negative pressure. The containment of
viable organism at the fermenter vents is a hazard of a different kind and is treated as one.

**D-031 What the HAZOP must cover.** The nodes the design points at: the ammonia bullet; the
sterile air path and its filters; a fermenter under sterilisation and under vacuum on cool-down;
the acid system; the solvent loop and its columns; the filter-dryer and the packing room.

**D-032 The plot.** 300 m by 220 m, laid out anticlockwise round a central crossroads: raw
materials and medium preparation in the south-west, process air and the seed train in the
north-west, the nine fermenters in the north-east, and the downstream train in the south-east.
Two things drive that order. Sterile medium, sterile air and inoculum all have to reach the
fermenters without a long run of sterile pipe, so the three areas that make them sit next to the
fermentation area rather than across the plot from it; and the flammable inventory — the butyl
acetate, methanol and recovered solvent tanks — is put in the corner farthest from the ammonia
bullet, the compressor house and the substation, which are the three places with either an
ignition source or a toxic inventory of their own. The fermenters stand in two rows at 12 m
centres, the rows 30 m apart with the rack between them; the north row is offset by 6 m so no two
vessels face each other across the rack. 12 m centres on a 5.9 m shell leaves 6.1 m between
shells: enough to walk round a skirt and to get a lift line past, and deliberately **not** a
toppling separation — nothing 19 m tall on this plot stands 19 m from its neighbour, which is
normal for a vessel farm and is recorded here rather than left to be read off the coordinates.
The racks stop short of every road instead of running through it, so the spine is three racks and
not one; each gap is crossed by a pipe bridge whose steel this concept does not model (OI below).
Every dimension and every separation distance is ASSUMED: there is no site, no survey and no wind
rose, and the separations are screening rules of thumb, not consequence modelling.

**D-033 Steel, lifting and laydown.** Only two frames carry equipment. ST-201 is a tower between
the fermenter rows whose top deck at 20 m holds the two exhaust filters, a metre above the vessel
top heads so the common exhaust header never has a low point to collect condensate; changing and
steam-sterilising a filter is regular work at 20 m, so the deck gets a stair at each end rather
than a ladder. ST-701 straddles both recovery columns and their exchangers; its first level at
6.5 m carries the reflux drums, which is where their elevation gives the reflux pumps on grade a
flooded suction — a layout choice, not a calculated one, and `cheme datasheets fill` has to
confirm it against a real pump curve. Every level of ST-701 gets a stair at each end, because a
single way down from 13 or 19.5 m over a flammable inventory is the wrong place to save steel.
Access platforms for the fermenter manways, the column manholes and the high valves are left for
`cheme layout build` to propose, so that what is proposed and what has been reviewed stay apart.
Each area gets one crane pad — a lane kept clear of equipment, 25 m working radius — and one
laydown at least as large as the biggest footprint it will take. The 25 m radius is ASSUMED:
no crane chart has been read, no ground bearing pressure checked and no lift planned. A pad here
says the space was kept, not that the lift works.

**D-034 Area classification.** `layout/zones.yaml` is not an area classification; it records
where one will be needed and what releases it has to answer. Every zone is graded on the argument
that the plant has no continuous flammable release in normal operation, which is a judgement read
off the flowsheet rather than a measurement. Tank breathers and the batch vents of the
crystalliser, filter-dryer and evaporator are primary releases and zone 1; pump seals on
flammable liquid are secondary and zone 2; the solvent bund is drawn zone 2 by hand to 3 m,
because cheme's release-radius table has a row for a breather outlet and none for the bund
around it. Two substitutions are deliberate and flagged in the file: the reflux drums' relief
outlets are sized as if they were tank breathers, the nearest row the table has for a
flammable-liquid relief; and the ammonia bullet's zone answers only flammability, not toxicity.

**D-035 The fermenter exhaust stack.** Declaring the two exhaust filter outlets as release
sources put a 5 m oxygen-deficient sphere at 21.8 m — which swallowed the ST-201 deck at 20 m and
both of its stair heads. A man changing a filter would have been standing in 4.4 t/h of
carbon-dioxide-rich discharge. The answer is not to move the filters but to carry their common
outlet up a stack: 7.5 m of riser above the deck puts the discharge at 27.5 m and leaves 2.5 m
between the bottom of the zone and the grating. The stack is a line, not an equipment item, so
until the P&IDs and the line list exist the zone box in `layout/zones.yaml` is the only place the
design records it, and the box carries the argument rather than a bare coordinate.

**D-036 Clean-in-place gets its own sheet, P-06.** Revision A of the sheet plan put the CIP set
(X-102 with its caustic and acid tanks T-105 and T-106) on P-01, because the CIP tanks stand in
the medium preparation area. Drawing P-01 showed that this was a mistake twice over. The skid
serves every one of the five process sheets, so it belongs to none of them; and on P-01 its ten
items and eleven lines ran the full height of the frame through the raw material storage row,
crossing the lines they were drawn beside. Moving it to its own sheet took P-01 from 181 drawing
findings to 46 — the same level as the library's reference sheet — without changing a single
process decision. The plot plan is unchanged: the CIP set stays where it is in area A-100.

**D-037 What drawing P-01 added to the equipment list.** Three items were missing from revision A
of `equipment/equipment-list.yaml`, and each was found by having to draw a connection that had
nowhere to start. **P-103A/B**, the medium raw material transfer pumps: nothing moved the glucose
syrup or the ammonium sulfate solution into V-101, and neither can go by gravity, because both
storage tanks stand on a 0.3 m plinth and V-101 is 8 m tall. **M-101 and M-103**, the agitators of
V-101 and V-103: the list called both vessels "agitated" without listing the agitator, which left
two motors off the motor list, two items off the lifting study, and no cause for the HAZOP
deviation "no agitation during make-up". All five are ASSUMED sizes.

**D-038 Area 200 is drawn on three sheets, not one.** Revision A of the sheet plan gave the whole
fermentation area one sheet, P-02. Drawing P-01 established what an A3 frame holds: 20 items and
37 lines filled it, and the result needed every one of the layout tricks above to stay readable.
Area 200 has 32 items — the air plant, six seed fermenters, nine production fermenters and the
harvest set — and each production fermenter carries its own air, oil and precursor feeds, its
exhaust filter and seven control loops. On one sheet nothing of that would be legible. It is split
by what an operator does with it: **P-02** the process air plant (F-200, K-201A/B/C, E-202, V-202,
F-202A/B), which runs continuously and serves all nine fermenters; **P-07** the seed train
(V-211/212/213 A and B), which is a batch escalation an operator follows vessel by vessel; **P-08**
the production fermenters and harvest (R-201A–J, F-201A/B, V-203 and the pumps), where R-201A is
drawn in full and B to J are declared typical of it. The alternative — one fermenter per sheet —
would give nine nearly identical drawings to keep in step with each other, which is how a revision
gets lost. The numbering runs P-06 before P-07 and P-08 because that is the order the sheets were
decided, not the order of the process; the area each belongs to is 200 regardless.

**D-039 Nominal diameters are to ISO 6708.** P-01 was drawn with the drafting tool's default,
DIN 2448, which was adequate because nothing on it is larger than DN 200. The process air plant
is: 66 480 normal m³/h at atmospheric suction is about 20 m³/s, which at 20 m/s is a DN 1200
intake and a DN 600 sterile air header. DEXPI's `NominalDiameterStandard` enumeration carries
DIN 2448 only up to DN 200, so a sheet drawn in it would silently lose the standard on every
large line. ISO 6708 runs from DN 15 to DN 1600, covers every size on this plant, and is the
general standard rather than one tube series. Every sheet, P-01 included, now names it. The
diameters themselves are unchanged.

**D-040 Chilled water and cooling water get different fluid codes.** P-01 was drawn with CWS and
CWR on its 280/286 K chilled water. The plant also has a 298/308 K cooling water system — the
solvent columns' condensers and the air aftercooler E-202 — and on the sheets drawn after P-01
that system would have taken the same two codes. Two utility systems at different temperatures,
on different pumps, with different design pressures, sharing a line code is how a cooling water
line gets tied into a chilled water header during construction. The chilled water system is now
CHS and CHR (four lines on P-01), and CWS and CWR are reserved for cooling water. Nothing moved;
only the codes and the four line numbers changed.

**D-041 The seed train's exhaust goes to the fermenters' sterile filters, not to new ones.** Each
seed vessel is aerated at the same 0.6 vvm as the production fermenters (D-008), so the six seed
vessels together ask for at most 0.6 × (25 + 2.5 + 0.25) × 60 ≈ 1 000 normal m³/h per train. Both
trains are not normally aerated at the same stage (D-003), but a late transfer can overlap two
third-stage vessels, so the worst case taken is both V-213 plus one second stage: about
1 900 normal m³/h, roughly 3 % of the 66 480 normal m³/h the production fermenters take. A 3 %
addition does not justify a second pair of 0.2 µm exhaust filters with their own steam, drain and
differential-pressure instruments; the seed exhaust header `200-VT-7091` therefore runs to F-201A/B,
which D-044 puts on P-09. The consequence is recorded rather than hidden: F-201A/B are sized for the fermenters'
exhaust *and* this margin, and the filter datasheet must carry it. ASSUMED: that the seed vessels
run at the production aeration rate — the records do not give a separate seed aeration rate (L-9).

**D-042 The seed stages control temperature and nothing else.** A production fermenter on P-08
carries temperature, pH, dissolved oxygen, pressure, level, foam and off-gas control. The seed
stages carry one loop each: broth temperature on the chilled-water jacket valve (TIC-7107 and its
five siblings), which fails open so that a lost signal cools rather than cooks a seed. pH is
corrected by hand between stages, from the laboratory sample that releases the seed anyway, and
dissolved oxygen is held by an air rate set for the stage and not controlled. The reason is that a
seed stage is short, is inoculated from a known starting point and is released on a sample, not on
a trend: the controllers would not change a decision anyone makes. This is a decision about the
basic design, not a limitation of the drawing, and it is what note 3 on P-07 says. If the HAZOP
finds that an uncontrolled seed can poison a production fermenter, this is the decision to reopen.

**D-043 P-07's drawing findings are accepted by rule, not item by item.** P-01 and P-02 have their
drawing findings accepted one at a time, each with its own reason, which is the practice this plant
should keep. P-07 is accepted by four globs instead. The reason is arithmetic, not fatigue: six
vessels in one row, each with five services, three headers above and two below, cannot be drawn on
one A3 without parallel risers crossing the headers they pass. Every arrangement was costed — two
rows of three roughly trebles the crossings, because the lower row's risers must pass the upper
row's vessels as well as the headers — and the one drawn is the cheapest of them at 91 findings
(50 crossings, 23 lines through labels, 7 label overlaps, 11 labels far from their owner; four of
the overlaps are the agitator tags, which sit inside their own vessel because nothing outside the
two smallest symbols is free). All 91 are the same few facts repeated six times, and 91 individual
reasons would say the same sentence 91 times while hiding any new finding among them. The globs are scoped to P-07 alone and each names
what it covers, so a finding of another kind on this sheet still appears. The risk accepted is that
a genuinely wrong crossing on P-07 would not be flagged; the mitigation is that the sheet is
generated from a script whose geometry is explicit, and that the design review reads the rendered
sheet.

**D-044 Fermentation is drawn on two sheets, P-08 and P-09.** D-038 split area 200 three ways and
gave fermentation one sheet, "Fermenters and harvest", with 18 items on it. Counting its lines
before drawing it settled the question: six service headers, four connections to each of nine
fermenters, R-201A's own instrumented services, and the exhaust filters, the harvest tank and six
pumps with their suctions, discharges and dosing lines come to about seventy lines. P-01, the
densest sheet drawn, carries 37 on 20 items; P-07 carries 41 and is already accepted by rule
(D-043). Seventy would not be read. The split is by function, not by item count, and both halves
come out at nine items each:

- **P-08 Production fermenters** — R-201A to R-201J, the sterile air, off-gas, chilled water
  supply and return, dosing and harvest headers, and the fermenters' own connections. R-201A is
  drawn fully instrumented and R-201B to R-201J carry the note *typical of R-201A*: they are
  identical vessels on a staggered cycle, and nine copies of ten instrument bubbles would say
  nothing the first one does not.
- **P-09 Off-gas, dosing and harvest** — F-201A/B on the off-gas header, the harvest tank V-203
  with its agitator, the harvest pumps P-201A/B to the filters on P-03, and the dosing pumps
  P-202A/B (oil) and P-203A/B (precursor) feeding the dosing headers back to P-08.

The dosing pumps sit on P-09 rather than beside the vessels they dose because what the sheets have
to show about them is their own suction, relief and sterile barrier, and that is one drawing of
each; which fermenter a dose goes to is a header and a control valve on P-08. The consequence of
the split is one more pair of off-page connectors per service, which is cheap, and it is recorded
here so that the HAZOP nodes are drawn around the systems rather than around the sheets.

**D-045 Sixteen agitators were missing from the equipment list.** Drawing P-01 had already found
two (D-037: V-101 and V-103 were called agitated and had no agitator). Drawing the seed train and
the fermenters found the rest: M-211A/B, M-212A/B and M-213A/B on the six seed vessels, M-201A to
M-201J on the nine production fermenters, and M-203 on the harvest tank. They matter beyond
tidiness. Nine times 485 kW is about half the plant's motor load, so the electrical design cannot
start without them; a fermenter that loses agitation loses oxygen transfer and then the batch,
which is a HAZOP cause the study needs as an item; and the impeller choice is not free, because a
mycelial broth is shear sensitive (D-025) — the same argument that sizes the harvest pumps. Power
is ASSUMED at 2 kW/m³ gassed on the broth volume for the fermenters, the figure R-201A's cooling
duty was already calculated from, and 0.2 kW/m³ for the harvest tank, which only keeps mycelium in
suspension. No impeller type, speed or seal is chosen; that belongs to the detail stage. The plant
now has 112 tagged items.

**D-046 The equipment list names DEXPI classes, not convenient words.** Revision A of the list typed
the fermenters and the crystalliser `Reactor`, the exchangers `ShellAndTubeHeatExchanger` and the
air compressors `Compressor`. DEXPI 2.0.1 has none of the first two and uses the third only as an
abstract parent, so every one of those items was reported as `equipment-type-mismatch` the moment
it was drawn. The list now says `PressureVessel` (15 items: six seed fermenters, nine production
fermenters and the crystalliser R-601 — each is a vessel with a design pressure, which is what the
code case will be written against), `TubularHeatExchanger` (7) and `CentrifugalCompressor` (3).
Nothing about the equipment changed; the words did. Where a DEXPI class is genuinely missing, as it
is for a fermenter, the description and the note carry what the class cannot.

**D-047 P-08 draws one fermenter in full and eight as typical.** Nine identical vessels on a
staggered cycle pose the question every bank of parallel trains poses: draw them all, or draw one
and say the rest are the same. The sheet does both, split by what the drawing has to establish.

- **Drawn for every vessel:** the five services that run continuously and therefore size the
  headers — sterile air in, off-gas out, chilled water in and out, harvest out. All nine breathe
  and are cooled at once and only one is harvested at a time, and that asymmetry is the whole
  argument for a DN 1000 off-gas header and a DN 150 harvest header. It cannot be read off one
  vessel.
- **Drawn for R-201A only:** the charge manifold (medium, seed, oil, precursor, ammonia) and the
  eight loops. Each of these serves one vessel at a time or is replicated unchanged; nine copies
  would add about eighty lines and seventy instrument bubbles to an A3 and say nothing the first
  set does not. R-201B to R-201J carry note 2: *typical of R-201A*.

What this costs is counted, not hidden. The line list carries the five manifold lines once and
the instrument list the eight loops once, each with "nine off" in its note, so the drawing and the
lists agree and `cheme validate` stays meaningful. But every tool that counts rather than reads —
the take-off, the estimate, the instrument index, the motor and cable schedules — will see one
ninth of the real quantity. OI-15 records that, and it must be closed before the basic-stage
estimate is believed. The alternative, listing all forty-five lines and seventy-two instruments
while drawing five and eight, would have traded a silent under-count for a hundred and twelve
`not-on-pid` warnings accepted by glob, which hides a real one just as effectively.

Also drawn on P-08: the charge manifold brings medium, seed and the three doses into one nozzle
through one sterile barrier, rather than five nozzles with five barriers. A fermenter top with
five sterile breaks is five times the risk of losing a batch to contamination, and the barrier is
steamed with the vessel between batches either way. Whether the ammonia and the precursor need
their own sub-surface dip pipes instead — they are dosed into a live culture, and surface dosing
of ammonia raises the local pH where it lands — is a detail-stage question the HAZOP should ask.

**D-048 P-09 draws the plant's batch-to-continuous boundary, and it is one control loop wide.**
The other half of D-044's split carries the two sterile exhaust filters, the harvest tank V-203
with its pumps, and the two dosing pairs. Three things about it were decided while drawing it.

- **The harvest tank is the boundary, and FIC-9006 is the boundary condition.** Nine fermenters
  deliver 254.6 t in about ten hours, every 30.2 h (`process/recipe.yaml`); everything downstream
  of V-203 runs at the year-average 8429.82 kg/h of stream S11. V-203 is what turns the one into
  the other, so the only controller on the sheet is the let-down, and LI-9005 is the measurement
  that shows when the set point is wrong. A reviewer who reads one thing on this sheet should
  read those two together.
- **The let-down has no pump.** The drum filters on P-03 run under vacuum and V-203 sits above
  them. That makes the elevation a load-bearing layout decision rather than a drawing one, which
  is why note 4 points at OI-14 instead of adding a pump that the hydraulics may not need.
- **The dosing pumps are reciprocating, and their stroke is the fed-batch profile.** The valves
  on P-08 are blocks, not control valves, except AV-8109 and AV-8110 (D-027). Writing that down
  changed the equipment list too: `PositiveDisplacementPump` is not a DEXPI class, so the six
  dosing pumps are now `ReciprocatingPump` — the same defect D-046 found, in the four entries
  D-046 did not reach because nothing had drawn them yet.

The four crossings left on the sheet are accepted by rule for one reason: both the clean steam
and the filtered off-gas leave the top of a filter housing, and both their headers run above it,
so one must cross the other whichever order the bands are in. Putting the steam header below the
outlet header moves the crossings onto the outlet risers and does not remove them.

**D-049 Every drawn sheet prints its valve tags.** P-01, P-02, P-07, P-08 and P-09 were all drawn
without one visible valve tag. The tags were in the model from the start — `cheme show HV-9006`
finds the valve, `cheme validate` reconciles it against the lists and the 3D model carries it —
but nothing printed them, because the authoring API's `valve()` builder attaches no label and no
script asked for one. That is not a cosmetic gap: a P&ID whose valves cannot be named is not an
operating document, because an operator cannot be told to shut HV-9006 from it. All five sheets
print them now, 114 tags in total, added in one change rather than sheet by sheet: one sheet with
valve tags among four without is worse than five without, because it teaches a reader that an
untagged valve has no tag.

- **The attribute is `PipingComponentNumber`, not `TagName`.** `TagName` belongs to equipment;
  asking for it on a `GlobeValve` fails `cheme validate` with `label-stale`. The one safety valve
  drawn so far, PSV-2028, is a `SpringLoadedGlobeSafetyValve` and carries `PositionNumber`
  instead. The builder is `label(sheet, id, attribute, at=...)`, and it must be called *after*
  the `line()` that creates the valve, or the object does not exist yet.
- **Each sheet keeps one tag position per valve class per column**, so a reader finds the tag in
  the same place on every drop and the typical sheets stay typical: the loops that draw P-07's
  six vessels and P-08's nine trains place their tags from the same offsets as their valves.
- **The drawing stayed as clean as it was.** P-02, P-07 and P-08 come back at their exact previous
  finding counts (8, 91, 57). P-01 gains three `line-through-label`, all of them a tag crossed by
  the line its own valve sits on, which its existing `line-through-label:*` accept already covers;
  the accept's reason now names the valve tags and the two legibility cases checked in crops
  (NRV-1003A, NRV-1022B).
- **Two valves moved rather than their tags.** HV-8107 and HV-8108 on P-08 sit on short drops with
  no clear band beside them; both were moved along their own lines instead of hanging their tags
  somewhere a reader would mis-attribute them.

**D-050 P-03 draws the recovery train's first and largest loss, and it is a filter.** The sheet
carries the two drum filters S-301A/B with their receiver and vacuum, the acidification to pH 2.5
and the chilling to 277 K: everything between the harvest tank on P-09 and the contactors on
P-04. Five things were settled while drawing it.

- **The cake leaves sideways and the filtrate leaves downwards, so one of the four runs must
  cross.** The conveyor is to the left of the pair and the receiver is below and to the right of
  it, and that is the right way round: cake goes to grade and filtrate goes to a vessel under
  vacuum. S-301B's chute therefore crosses S-301A's filtrate drop. Reversing the two bands moves
  the crossing, it does not remove it.
- **The wash crosses the broth for the same reason.** Both enter the top of each filter and both
  headers run above it, which is D-048's argument about P-09's filters applied to these. Two
  crossings, one per filter.
- **The acid rises over the filtrate it is dosed into.** T-301 and the dosing pumps stand below
  the process line, because an acid tank belongs at grade in a bund, and the injection point is
  the top of M-401. The alternative — injecting from below — puts AIC-3003's bubble and its
  signal on the far side of the same line and costs the same crossing plus a congested corner.
  One crossing, and it is the only line on the sheet that crosses the stream it serves.
- **The pH loop is a control valve, not a pump stroke.** AIC-3003 trims AV-3019; the pumps run at
  a fixed stroke. That is the honest drawing of what the tool can express — `signal_to` reaches a
  valve or another instrument, never a motor — and it is also what the plant already does on P-08
  (AV-8109, AV-8110, D-027). It has a consequence the drawing does not yet answer: a
  positive-displacement pump against a fail-closed valve is a deadhead, and nothing on this sheet
  relieves it (OI-21).
- **`VacuumPump` and `Hopper` are not DEXPI classes.** Drawing P-301A/B found the third instance
  of D-046's defect. A liquid-ring vacuum pump is a rotary machine that compresses gas, so the
  four vacuum sets (P-301A/B here, P-504A/B on P-04) are `RotaryCompressor`, and the packing
  hopper V-603 on P-05 is a `Silo`; M-401 is a `StaticMixer`, not the vaguer `Mixer`. The
  equipment descriptions still say what each machine is. Every remaining `type:` in the list has
  now been checked against `cheme fragment equipment --class`.

The one thing P-03 does not draw is the cake conveyor C-301, because no conveyor symbol exists to
draw it with (OI-20).

**D-051 P-04 is drawn as two countercurrent bands and a train, and the crossings follow from
that.** The sheet carries the two centrifugal contactors X-501A/B with their feed and solvent
pumps, the solvent make-up tank T-501, and the vacuum evaporation E-601 / V-601 / E-602 with its
vacuum sets P-504A/B. Six things were settled while drawing it.

- **The aqueous runs left to right and the solvent right to left, as two straight lines.** Each
  contactor takes the aqueous at an upper pair of nozzles and the solvent at a lower pair, so
  both phases cross the sheet without a bend between the machines and a reviewer can see which
  phase is which without following a route. Countercurrent is the reason the bands point
  opposite ways, and it is also the reason for two of the three accepted crossings: whatever
  feeds the solvent side comes from a header drawn above the aqueous band and must cross it.
  50-SV-4012 and FIC-4012's signal both do. Reversing the two bands moves the crossing onto the
  feed; it does not remove it.
- **The third crossing is the steam-side controller reaching the product.** TIC-4091 reads the
  evaporator outlet 80-EX-4016 and trims TV-4091 on the steam. The extract enters E-601 at the
  top right and the steam at the left, so the measuring line crosses the extract inlet from
  whichever side the controller stands. Three crossings in all, each written into
  `checks/checks.yaml` with its reason.
- **320 K at 20 kPa(a) is a product specification, not a convenience.** PIC-4019 holds the
  vacuum on the whole train and TIC-4091 holds the outlet temperature; both fail closed. The
  evaporator exists because the free acid is heat labile (D-012, D-024), so the vacuum set is
  process equipment, not a utility, and it is drawn on the process sheet with its spare.
- **No distribution coefficient is calculated anywhere on this sheet.** No benchmarked property
  package covers the partition of benzylpenicillin into n-butyl acetate, so the 95 % recovery
  over two stages is specified and marked ASSUMED, not predicted (limit L-1). The 4:1 broth to
  solvent ratio is the one design variable, and FIC-4003 and FIC-4012 are the two halves of it.
- **The notes band limits what the bottom edge of a sheet can carry.** The drawing area reaches
  down to the title block, so the notes are drawn inside it, and an off-page connector placed on
  the bottom edge lands in the first note. P-04 needs four bottom and side connectors, so its
  notes are set at a 5 mm pitch starting at y = 252 rather than the 6 mm pitch starting at
  y = 248 that the earlier sheets use, which leaves the strip the connectors need. An incoming
  connector sits about 7 mm higher than an outgoing one at the same anchor, which is why the
  chilled water supply and return are not drawn at the same height. This is a drafting rule the
  other sheets will need when they are reworked, not a design decision.
- **The concentrate leaves V-601 under vacuum through a level valve and no pump.** That is drawn
  as it is specified, and whether it works is an elevation question the layout must answer
  (OI-22).

**D-052 Areas 600 and 700 are two sheets, P-05 and P-10.** They were one, "Crystallisation and
recovery", with 21 items on it — one more than P-01, which filled an A3, and P-01 carries no
distillation. They are also two different plants: area 600 is the batch product train, where the
metathesis, the filtration, the wash and the vacuum drying all happen in two vessels and the
product leaves as a solid; area 700 is two continuous columns with their reboilers, condensers,
reflux drums and pumps, which is a sheet's worth of equipment on its own and shares nothing with
the product train but the mother liquor that feeds it. Splitting them is D-038 and D-044 applied
a third time, and it is the last split: the plant is ten P&IDs, and with the BFD and the PFD
twelve sheets, which is the number OI-18's frame refresh must now write. The two sheets meet at
three battery-limit lines — the mother liquor out of S-601, the recovered methanol back to
R-601, and the recovered butyl acetate, which goes to P-04 and not back to P-05 at all.

**D-053 P-05 is drawn as four machines in a row with the two tanks in the corners.** The
crystallisation sheet has one thing to say and the layout says it: the extract comes in at the
top left, drops into R-601, and from there the product runs left to right through S-601 and V-603
and off the bottom edge, while everything that is not product — the mother liquor, the condensed
solvent, the vapour — leaves to the right, to P-10. The decisions behind the drawing:

- **The potassium acetate is made here and used two sheets away.** T-601 and P-603A/B stand on
  P-05 because the crystallisation is the reason they exist, but 25-KA-5021 goes to the extract
  line on P-04, which is where `process/flowsheet.yaml` puts the metathesis (step E601). Nothing
  T-601 makes enters a vessel on P-05. That is the one thing about this sheet that will mislead a
  reader who skims it, so it is note 1 on the drawing as well as here.
- **Two crossings, both from the filter-dryer's position.** S-601 sits above the slurry pumps and
  below the vacuum set, and all four of its faces are taken: the slurry, the wash and the vapour
  on top, the steam, the filtrate and the thermowell on the right, the jacket condensate on the
  left, the product underneath. The dryer's vapour riser therefore crosses the steam that heats
  its own jacket, and its condensate drain crosses the slurry it is drying — once at the riser
  and once at the pumps' discharge header. Bringing the steam from another edge puts it across
  the chilled water or the mother liquor instead, and no side of the dryer is free for the
  condensate. Both are accepted in `checks/checks.yaml` with that reason.
- **The vapour band runs at y = 112, above the dryer and below the methanol header.** It was at
  122 first, which left the dryer's temperature controller no room: the bubble has to stand above
  its valve for the signal to reach the actuator from the side it comes from, and between the
  vapour at 122 and the steam at 142 there was nowhere to stand. Moving the band ten millimetres
  up removed a crossing and a line through the valve at once. The general rule, worth the sheet
  it cost: place the controller before the band, not after it.
- **The crystalliser's temperature controller fails open, alone on this plant.** TIC-5091 holds
  291 K with chilled water, and a lost signal that leaves the cooling on is the safe way to be
  wrong: the batch may grow the wrong crystals, but it does not warm up. Every other loop on the
  plant fails closed because every other loop adds heat or adds a reagent.
- **The agitators are drawn inside their vessels.** M-601 in R-601 and M-602 in S-601, tags
  inside the symbol, as P-08 draws the fermenters' (D-045). Every band outside both vessels is
  taken by a line.
- **D-601 is one symbol for a package.** The condenser, the receiver and the vacuum pump of the
  filter-dryer's solvent recovery set are drawn as a single liquid-ring symbol, as P-03 draws
  P-301A/B, because the equipment list buys them as one item and DEXPI has no class for a
  package (D-046, D-050).
- **Nothing on the sheet is inerted and nothing holds the drying vacuum.** Both are gaps, not
  choices: OI-25 and OI-26.

**D-054 P-06 is drawn as two tanks, one skid and two headers, and it crosses nowhere.** The
clean-in-place sheet is the simplest on the plant and it is drawn to stay that way: T-105 (caustic)
top left, T-106 (acid) bottom left, X-102 in the middle, the supply and the return headers off the
right edge to the five sheets they serve, and the utilities — water, steam, condensate, effluent —
on the edges around them. Three things make it the first sheet of this entry with no crossings at
all:

- **One face of the skid per service.** X-102 is drawn at scale 3.2, a 48 mm circle, which is the
  largest symbol on any sheet of this plant. That is not decoration: it buys ten nozzles on four
  faces, so the caustic pair, the acid pair, the two headers and the four utilities each arrive on
  the face they come from and nothing has to cross the symbol to reach a free nozzle. S-601 on P-05
  is the same drawing problem solved the other way — a small symbol with every face taken, and two
  crossings as the price (D-053).
- **The lower tank's supply runs along the bottom.** T-106 is below the skid, so its supply and its
  return would cross if both took the direct diagonal. The supply goes down to y = 240, across, and
  up the riser at x = 250 into the skid's underside; the return comes back on its own band at
  y = 202 and drops at x = 234. The two never meet.
- **The caustic and the acid share nothing.** Separate tanks, separate fills, separate vents,
  separate supply and return lines; the only place on the plant where they can meet is inside the
  skid, which is what makes it a HAZOP node (D-030). AI-6006 on the return header is the only
  instrument that would see it happen.

**D-055 The cleaning solutions are two strengths, one temperature and one bought package.** What
the sheet asserts about the cleaning itself, all of it ASSUMED and none of it sized:

- **2 wt% caustic and 1 wt% nitric acid at 353 K.** The strengths are the usual industrial ones for
  a caustic-then-acid regime and the temperature is what makes dilute caustic clean; they are
  consistent with the annual chemical consumption already in the equipment list for X-102 (143 t of
  sodium hydroxide and 70 t of nitric acid a year) but they are not derived from it, and no cleaning
  trial, no soil loading and no contact time stands behind any of them (L-16). TIC-6091 is the one
  control loop on the sheet because the temperature is the one of the three a drawing can hold.
- **Both tanks are made up through their return lines.** Neither T-105 nor T-106 has a water line of
  its own. The skid's water valve charges them back down 100-CS-6002 and 100-CA-6004, which is why
  those two lines carry a return and a fill and why both tanks have an indicating level and no level
  control: the operator watches LI-6001 or LI-6002 while the skid makes the charge up. This saves
  two lines and a connection into each tank; it also means a tank cannot be filled while its loop is
  running, which the sequence must respect (OI-16).
- **X-102 is one symbol for a package, as D-601 and P-301A/B are.** The tanks, pumps, heater,
  strainer and the valve manifold of a clean-in-place set are bought as a skid, the equipment list
  buys it as one item, and DEXPI has no class for a package (D-046, D-050). The two tanks are drawn
  separately only because they are the plant's chemical inventory and the HAZOP needs them as
  nodes; everything inside the circle is the vendor's.
- **The spent solutions are reused and the rinses are not.** Each loop returns its solution to its
  own tank and uses it again; only the rinse water and a dumped charge go to effluent on
  100-EF-6008. How often a charge is dumped is not decided here, which leaves the effluent load from
  this sheet open (D-028).

**D-056 The methanol column runs first, although its tag reads second.** The two recovery columns
were listed as C-701 "n-butyl acetate recovery" and C-702 "methanol recovery" before either was
drawn, and the equipment list said C-701 took the mother liquor. Drawing the sheet showed that
cannot be: methanol boils at 338 K, below the butyl acetate (399 K), below water and below acetic
acid, so it is what leaves a column first whatever the tag on the shell says. The order on P-10 is
therefore the mother liquor into **C-702**, methanol overhead back to the crystalliser, its bottoms
into **C-701**, butyl acetate overhead back to the contactors, and the heavies out of C-701's
bottom as the purge. The flowsheet's own purge composition is the evidence: S29 is 51 mol% acetic
acid, 5.5 mol% potassium acetate and 2.7 mol% penicillin — a heavies bottom, which can only be the
*last* column's, not a methanol column's. The two equipment-list notes that said otherwise were
corrected with this commit; the tags were not, because renumbering an item on five other files to
make a drawing read left to right is the wrong trade.

The rest of the sheet:

- **Five-digit line numbers.** Every sheet takes its numbers from its own leading digit — P-05 is
  5xxx, P-07 reaches 7906 — and P-10 has no digit left. Its lines are 100xx and its utilities
  100 9x. It is the only sheet on the plant with five-digit numbers, and the alternative, squeezing
  it into a digit another sheet already uses, would be worse.
- **One line crosses, twice, and it is the only one.** 50-ML-10011 carries C-702's bottoms across
  the sheet to C-701's feed nozzle. It crosses the methanol product dropping to the bottom edge,
  and the riser of C-701's own reboiler. Both are accepted in `checks/checks.yaml` with the
  geometry that forces them. One crossing of the pair was removed by moving C-701's feed nozzle
  *below* its riser return — the two columns' feed nozzles are at different heights for that
  reason alone, which is the kind of thing only drawing the sheet finds.
- **Neither column has a thermowell.** Both bottoms temperatures are read on the line down to the
  reboiler. It is the vessel's own liquid, it is where a thermosiphon's temperature actually means
  something, and it leaves the bottom head — already carrying the reboiler's draw, the bottoms
  product and the level — alone.
- **The drum level sets the reflux, not the distillate.** At the ASSUMED reflux ratio of 2 the
  reflux is the larger and steadier of the two flows, so it is the one the level rides on; the
  methanol distillate is then metered on FIC-10005, which is what P-05's antisolvent ratio depends
  on. The butyl acetate distillate is metered nowhere: it runs into T-701, which is the surge the
  whole loop is built around.
- **Nothing on this sheet is calculated.** 20 and 18 theoretical stages, the reflux ratio, the
  recoveries, every temperature, every diameter and every DN are ASSUMED (D-013, limits L-1 and
  L-11). The sheet is drawn so a reviewer can see what the two columns do, not what they cost.
- **V-701 is drawn as a plain reflux drum**, although butyl acetate and water come over as a
  heteroazeotrope and a real design would decant the aqueous layer there. The flowsheet carries no
  water draw either, so drawing a decanter would have invented a stream (limit L-11).
- **Two gaps, both written down rather than drawn away:** T-701 has no transfer pump (OI-28) and
  neither column has pressure control (OI-29).

**D-057 The routing intent: where every line runs in three dimensions.** With all ten sheets drawn
the model held 486 pipe segments and routed 273 of them. The 213 it would not route were not a
drawing fault: they were the header-fed sheets, P-03, P-07, P-08 and P-09, where a header runs
from a battery limit to a blind flange, teeing off to its vessels on the way, and so has equipment
at neither end. `piping/routing.yaml` answers that, and three things in it are design decisions
rather than defaults.

- **Which service runs on which tier.** Without a rule the router hangs everything of DN 300 and
  above on the lowest tier and everything else on the top one, which puts the DN 1000 off-gas
  header and the DN 25 precursor line on the same steel. The general rule here is process and
  large gas lines at 6 m, water services at 8 m, steam, condensate, water and small dosing lines
  at 10 m on the three-level racks. PR-2, which carries the whole fermenter farm — ten headers and
  thirty-six branches, more pipe than any other rack on the plot — gets its own allocation by
  service: off-gas and harvest low, chilled water in the middle, sterile air and the five charge
  headers on top, where they have to be to drop into a charge manifold at a vessel's top head. The
  three tiers then fill to 53, 52 and 44 % of the rack's 8 m width, which is a rack that works.
- **A sixth rack, PR-6, through the seed train.** The six seed vessels sit 32 to 44 m from both
  PR-5 and the spine, further than a branch may be carried (`rack_reach`, 30 m), and their five
  headers have to pass every vessel anyway. PR-6 runs between the V-213 row and the V-212 row and
  starts just east of the sterile air filters F-202A/B, so the sterile air enters it without a
  detour over the spine. It crosses the seed train's crane lane, so that lane is now two pads,
  CP-210A and CP-210B, either side of it: a crane does not stand under a rack, for the same reason
  it does not stand in a carriageway.
- **The fermenter off-gas header does not run on the rack.** Routed on PR-2 it fell 17 m from each
  vessel's top nozzle to the tier and rose 14 m again at the exhaust tower — the low point that
  D-033 put the filter deck at 20 m to avoid. A sterile exhaust that pools condensate blinds the
  filter, and a blinded filter is the fermenters' governing relief case (D-026), so the header
  runs level at 20.6 m, a little above the vessel nozzles at 19.9 m, from its blind flange west of
  R-201A to the foot of the deck. Every branch now rises into it and the header falls nowhere. Its
  supports are not modelled, which is the same gap as the pipe bridges (OI-7).

Two more things the file records rather than decides. Every utility header starts at the end of the
rack on which its sheet's piping arrives, because the plant imports LP steam, chilled water,
cooling water, process water and air across the battery limit and has no utility station on the
plot to start from; and the dead-end stub of each header — the one segment between its last tee and
its blind flange — is pinned, because the router reads a blind flange as an open end and an open
end gives the battery limit at the other end of the same header nothing to start from (OI-30). Only
those twenty stubs are pinned; every run between them is generated, so what was reviewed and what
was proposed stay apart. With the file in place the model routes **486 of 486 segments**, and the
`vents` rule OI-6 asked for could finally be written, because it needs lines to act on.

What this does not establish: the clashes. 89 pipe-to-pipe, 29 pipe-to-equipment and 42
pipe-to-steel clashes, 108 headroom findings and 88 free spans remain, and they are accepted in
`checks/checks.yaml` as a first routing pass rather than resolved. Each is a deterministic
router's first guess at 0.1 m spacing with no stress, no support design and no pipe-way
discipline; resolving them is detail engineering and needs a model of the supports, which this
study does not have (OI-31).

**D-058 The HAZOP: what it is, and what an agent may not write in one.** The study `safety/hazop/H-01` works through all ten sheets in 22 nodes, in the order the plant
runs: medium make-up and continuous sterilisation, air compression and the sterile filters, the
seed train, the fermenter in normal fed-batch and again under sterilisation, the charge headers,
the off-gas path, the harvest vessel, the drum filters, acidification, extraction, evaporation,
crystallisation, the filter-dryer, the two recovery columns, the CIP skid, the ammonia bullet and
the two tank farms. It is drafted from the plant **as drawn**: 91 scenarios, each with the tags
the sheets carry, and the node spine is the one D-031 asked for before any sheet existed.

Three things in it are deliberate and a reviewer should check them first.

- **Nothing is rated.** No scenario carries a severity, a likelihood or a band. The repository's
  risk matrix is the example `cheme init` writes (`example: true`), no team has sat, and a risk
  rating is a company's criteria applied by the people who carry the risk. Writing bands from an
  example matrix would make the study look assessed when it is not, so the study's state is
  `draft` and 91 scenarios are reported unrated. The team rates them.
- **A safeguard is only what a sheet draws.** The register holds 45 of them, and the plant's
  whole protection is: 24 control loops, **two** alarms (LSH-2005 and LSH-8106), four entries
  covering its check valves, four indications that are read and not acted on, two procedures,
  eight mechanical arrangements (spare filters, breathers, jackets, separations) and **one**
  relief device, PSV-2028 on the air discharge. Everything a
  competent team would expect and that is not on a sheet — a trip, an overfill protection, a
  relief device, an integrity test — is written as an **action**, never as a safeguard. There are
  67 of them, and that asymmetry is the study's main result.
- **`control/cause-effect.yaml` is empty, so the plant as drawn has no interlock anywhere.** Not
  one scenario can credit a trip, because none exists to credit. This is recorded in the study's
  assessment basis and carried by action A1: the safeguarding philosophy and the cause-and-effect
  have to be written before the study can be assessed at all, and before any SIL screening has
  something to work on.

Everything in the file is `status: proposed`, which is what an agent may write. The team accepts,
changes or deletes each entry; this design does not pretend the HAZOP has been held.

---

## 5. Limits — what this design does **not** establish

These are the things a reader must not take from this study. Each is referenced from the file that
depends on it.

- **L-1** No benchmarked property package of core covers a mycelial broth, an aqueous beta-lactam
  solution or its partition into butyl acetate. Every separation runs on a specified component
  recovery, not on thermodynamics. No distribution coefficient, no stage count, no flash.
- **L-2** No elemental analysis of *P. chrysogenum*; the biomass is an average microbial lump, and
  the industrial records do not measure biomass at all.
- **L-3** The split of the soybean oil's carbon between energy, cells and product is not published.
  All of it is assumed burnt for maintenance, which is an 18 % effect on the substrate demand.
- **L-4** No kinetics. The fed-batch run is four net conversions, calibrated, not predicted.
- **L-5** The precursor's incorporation efficiency at industrial scale is not published; 85 % is
  ASSUMED, chosen so the consumption clears the stoichiometric minimum the open figures do not.
- **L-6** The broth density of 1050 kg/m3 is ASSUMED and the titre specification rests on it.
- **L-7** No formation enthalpy of the product or the biomass. Heats of reaction come from the
  oxygen correlation. The crystalliser's heat of crystallisation is left out, so its duty is
  understated rather than overstated.
- **L-8** The kLa, the agitation power per volume, the cooling UA and the vessel geometry are all
  ASSUMED, scaled from a 54 m3 correlation to a 242.5 m3 vessel. No measured industrial kLa.
- **L-9** The records do not state the air's reference state, so 0.6 vvm is read as normal m3.
- **L-10** Filtration and extraction losses are ASSUMED. The hydrolysis loss between acidification
  and extraction is not modelled at all, only designed against.
- **L-11** No heat integration, and no column sizing.
- **L-12** The glucose syrup's strength is not published.
- **L-13** The industrial acid and base are not published; so are their rates.
- **L-14** No elemental analysis of the nitrogen source, and the records do not say which one is
  fed. NUT's formula is a placeholder that closes the balance.
- **L-15** The product is a mass balance, not a specification. Assay by the pharmacopoeial method,
  related substances, degradation products, endotoxin, particle size and crystal habit are not
  modelled.
- **L-16** Everything about the batch operations is ASSUMED: the turnaround and its split, the seed
  train's stages, volumes and times, the cleaning regime, the sterile hold tank's size, **and the
  sterilisation hold time and Del factor, which are not computed at all**.
- **L-17** The crystalliser's and the dryer's times are not sized, and the crystal size
  distribution that governs both is not designed.
- **L-18** The aerosol the exhaust filter catches is not carried in the balance.
- **L-19** The air compression is one adiabatic stage; an intercooled machine would need about 8 %
  less power. The site's elevation is not fixed, so the suction pressure is ASSUMED.

---

## 6. Sources

**The source register is incomplete, and that is an open item (OI-1 below).** This entry was built
across a long session; part of the bibliographic record was lost before it was written down here,
and it has not been fully reconstructed. What follows separates what is verified from what is not.
**No citation below should be reproduced elsewhere until it has been checked against the source.**

### Verified

- **SRC-1** — Goldrick, S. *et al.* (2015), *J. Biotechnol.* **193**, 70–82,
  doi:10.1016/j.jbiotec.2014.10.029, and Goldrick *et al.* (2019), *Comput. Chem. Eng.* **130**,
  106471: the IndPenSim industrial penicillin fed-batch simulator and its released batch data
  (BSD licence; the code's `Parameter_list.m` carries the yield parameters Y_sx = 1.85,
  Y_sP = 0.9 and m_s = 0.029 used in D-006). Its paper states that predictions were compared with
  records of ten 100 m3 batches. **It is a simulator calibrated to industrial data, not a plant
  data set**, and every parameter taken from it is a model constant.
- **SRC-10** — Harding, K. G., PhD thesis, University of Cape Town, 2008 (open access): a life
  cycle study of penicillin **V** with a design basis in its chapter 3 tables. Used for the final
  biomass, the agitation power per volume and the filtration and drying recoveries. **It is
  penicillin V, not G, and its figures are model assumptions from literature, not plant data.**
- **SRC-11** — Cooney, C. L.; Wang, D. I. C.; Mateles, R. I. (1969), "Measurement of heat evolution
  and correlation with oxygen consumption during microbial growth", *Biotechnol. Bioeng.* **11**(3),
  269–281, doi:10.1002/bit.260110302. The 460 kJ per mol of O2 that carries every heat of reaction
  in this design. Independently corroborated: Luong and Volesky report 0.461 MJ/mol O2 for several
  aerobic fermentations.
- **SRC-7** — WO 2007/063107: the potassium donor, its mol-equivalents and the crystallisation
  yield band. **SRC-8** — US 3,502,655: potassium acetate in methanol, the classic salt route.
  Patent numbers are self-identifying; the readings taken from them are in `process/flowsheet.yaml`.
- **SRC-16** — Bajpai, R. K.; Reuss, M. (1980), "A mechanistic model for penicillin production",
  *J. Chem. Technol. Biotechnol.* **30**, 332, doi:10.1002/jctb.503300140. The **structure** of the
  dynamic model of D-059 — Contois growth limited by the carbon source and by oxygen,
  substrate-inhibited penicillin formation, the Herbert–Pirt split of the substrate over growth,
  product and maintenance, first-order hydrolysis — and nothing else: the equations in
  `process/workers/penicillin_fermenter.py` are written here from that structure. The paper itself
  was not read for this design (its abstract and several reproductions of it were); the end page is
  not recorded.
- **SRC-17** — Rodrigues, J. A. D.; Zaiat, M.; Maciel Filho, R. (1999), "State estimation and
  parameter identification in a fed-batch penicillin production process", *Braz. J. Chem. Eng.*
  **16**(1), doi:10.1590/S0104-66321999000100005 (open access). The **parameter values** of D-059
  taken from its Table 1 and nomenclature. Two cautions, both recorded at the parameter in the
  model file: its inhibition constant is printed with the unit g²/L², which cannot be right in the
  denominator it appears in, and its product yield of 1.20 g/g is not a mass yield of penicillin
  on glucose (the paper carries penicillin in International Units), so D-059 does not use it. Its
  equations are images in the HTML version and were not read; only the tabulated values were.

### Cited but not re-verified

These labels appear in the YAML and carry real claims, but their full citations were not recovered
and must be restored before anyone relies on them:

- **SRC-2** — a table of the industrial control windows: dissolved oxygen above 10 % of saturation,
  residual nitrogen above 300 mg/L, the precursor held in a narrow band. Probably the IndPenSim
  description (SRC-1), but not confirmed.
- **SRC-5** — the average microbial lump CH1.8O0.5N0.2 (Roels 1983; Doran, *Bioprocess Engineering
  Principles*, §4.6.1; also core's own `chemistry/data/biomass-and-media.yaml`).
- **SRC-6** — **cited for two unrelated claims, which cannot both be right**: (a) a kLa correlation
  from a CFD study of a 54 m3 industrial penicillin fermenter, and (b) a measurement of
  benzylpenicillin stability at pH 2.5 (95.8 % remaining after 60 min at 277 K against 71.4 % at
  285 K). One of these is mis-numbered. The likely home of (a) is the TU Delft work on a 54 m3
  *P. chrysogenum* fermentation (Haringa *et al.*, 2016, and the later CFD–CRD papers); (b) is
  unidentified. **Both numbers are load-bearing** — (a) underpins the oxygen-transfer check and
  (b) the choice to chill the extraction — so both must be re-sourced.
- **SRC-12** — an extraction recovery of 98 % for filtered broth in two countercurrent contactors
  at a 4:1 broth-to-solvent ratio; recorded at the time as a **vendor source, indicative only**.
- **SRC-13** — names sulfuric or phosphoric acid for the acidification.
- **SRC-14, SRC-15** — pharmacopoeial monographs for benzylpenicillin potassium: the loss on drying
  of at most 1.0 to 1.5 wt%. The specific pharmacopoeias and editions were not recorded.

SRC-3, SRC-4 and SRC-9 were numbers given to sources the design does not in the end rest on; the
numbering has gaps rather than being renumbered, so that the citations already written stay valid.

### Sources deliberately not used

Ullmann's and other paywalled encyclopaedias were not used as value sources. Nothing in this
library may copy third-party tables, figures or text; facts and numbers are used in our own words
with the source recorded.

---

## 7. Open items

- **OI-1 (before the basic-stage sign-off): rebuild the source register.** Re-verify every SRC
  label above, resolve the SRC-6 collision, and either confirm or replace the two load-bearing
  numbers it covers. Until this closes, the design's traceability is incomplete, and that is a
  defect in the deliverable whatever the engineering says.
- **OI-2 (before the basic-stage sign-off): size the sterilisation.** The continuous steriliser's
  holding time and the vessels' Del factors are not computed (L-16). This is the one operation
  whose failure loses a batch outright.
- **OI-3:** set the crystal size distribution and with it the crystalliser's and the dryer's
  residence times (L-17); the filter-dryer's feasibility rests on them.
- **OI-4:** test the fermenter size. 242.5 m3 passes the oxygen-transfer and heat-removal checks
  with large margin, which suggests a bigger vessel and fewer of them may be cheaper; the capital
  estimate should be run against at least one alternative.
- **OI-5:** look at an intercooled air compressor (L-19) and at the aftercooler's 3950 kW.
- **OI-6 (before the basic-stage sign-off): give every atmospheric vent and relief outlet a
  riser.** `cheme layout build` reports nine outlets — the three solvent tank breathers, the
  crystalliser, filter-dryer and evaporator vents, the two reflux drum reliefs and the ammonia
  bullet's relief — whose hazardous zone reaches the walking level beside or below them. Each
  needs 1 to 3 m more rise than the item's own top gives it. The fix belongs in
  `piping/routing.yaml` as a `vents` rule once the lines exist, which is why it is open rather
  than done: there is no line to put the rule on until the P&IDs are drawn. D-035 is the same
  problem solved for the one outlet that could not wait.
- **OI-7: model the pipe bridges.** The racks stop either side of each road (D-032) and nothing
  spans the gaps. Four crossings need a bridge; their steel is not in `layout/structures.yaml`
  and so not in the take-off.
- **OI-8: plan the lift of C-702.** The methanol column's top at 18.8 m is below the ST-701 L3
  platform at 19.5 m, so it cannot be drawn out sideways; it comes out vertically through
  removable grating and handrail, which is ordinary practice and which the layout model cannot
  express. `cheme layout lifting` reports it as an unaccepted finding until the lifting plan
  says so in writing.
- **OI-10 (before the basic-stage sign-off): give the P-01 valves and transmitters their
  access.** With P-01's lines in the model, `cheme layout build` reports nine valves and four
  transmitters out of reach: HV-1011, HV-1015, HV-1032, LV-1007, TV-1015, TV-1019 and TV-1020 are
  between 2.1 m and 6.6 m above the floor below them, and HV-1022, HV-1030 and the T-104 and
  V-101 transmitters have no standing space in front of them. Each wants a platform, a step, a
  chainwheel or an extension spindle, or the route moved; the answer belongs in
  `piping/routing.yaml` `operators:` and in the placement's `access:` platforms, and it has to be
  decided for the other sheets at the same time rather than piecemeal.
- **OI-11: clear the V-101 lifting lane.** With M-101 placed on V-101's top head, the lane from
  crane pad CP-100 to V-101 is blocked by the agitator the crane would be lifting past. This is
  the ordinary case of a drive that comes off before the vessel does, and the lifting plan has to
  say so (as OI-8 does for C-702).
- **OI-12: route 50-PW-1007 and 50-PW-1008 clear of V-101's and V-103's access.** The water
  make-up lines as routed pass 0.73 m over V-101's roof platform and 0.17 m from V-103's ladder
  rails. Both are routing findings, not placement findings, and both close with the same
  `piping/routing.yaml` work as OI-6 and OI-10.
- **OI-9: classify the ammonia bullet's toxic envelope.** `HZ-120` answers flammability only.
  The 30 m separation to the control room in `layout/site-plan.yaml` is a rule of thumb standing
  in for a dispersion assessment that has not been done.
- **OI-13 (before the basic-stage sign-off): settle what the compressor packages carry, and
  size the relief.** P-02 draws K-201A/B/C as package boundaries: the stages, intercoolers, lube
  and seal systems and the anti-surge control are inside them and are not on the sheet. That is
  a legitimate convention, but it is also where a plant loses an interface — the anti-surge
  valve's recycle has to go somewhere, and if it goes to atmosphere it is a second blow-off this
  sheet does not show. The relief is the other half of the same question: PSV-2028 is drawn on
  the common discharge on a blocked-outlet case, and whether V-202 and the two filter housings
  need their own devices has not been established. Both close with the vendor's package scope
  and a relief study, and neither can be answered from the flowsheet.
- **OI-14: the air plant's routes.** With P-02 drawn, the layout model routes 92 of 92 segments
  and reports 33 pipe clashes, 18 free spans and a blocked lifting lane at E-202, where the three
  DN 500 discharge branches and the two vent risers cross the lane from crane pad CP-220. None of
  that is a drawing error and none is specific to one line: the plant has no `piping/routing.yaml`
  yet, so every route is the router's first guess. It closes with OI-6, OI-10 and OI-12, once
  enough sheets exist for the rack tiers and battery limits to be written once.
  With P-07 and P-08 drawn the model holds 280 segments and routes 94. The 186 it cannot route
  are nearly all of one kind, and the kind matters: a header that runs from a battery limit to a
  blind flange, teeing off to its vessels on the way, has equipment at neither end, and the
  router reports "no other end to start from". Every branch hanging off such a header is
  unroutable with it. Header-fed sheets therefore cannot be routed at all until the routing
  intent exists — which rack each service runs on, at which tier, and where it enters the area.
  That is not a defect in the sheets; it is the one file this plant has not written yet.
  **Superseded by D-057 and OI-31**: `piping/routing.yaml` now exists, every segment routes, and
  the clashes it left are carried as one item for the whole plant instead of one per area.
- **OI-15 (before the basic-stage estimate): multiply the typical items by nine.** P-08 draws
  R-201A's charge manifold, its dosing and its eight loops once, typical of all nine fermenters
  (D-047). The line list carries those five lines once and the instrument list those eight loops
  once, each with the multiplier in its note. Everything that counts rather than reads — the
  material take-off, the instrument index, the motor and cable schedules, the estimate — must
  apply the multiplier, and nothing does it automatically: `cheme assess mto` counts what the
  3D model holds, and the model is built from the sheets. Either the eight copies are drawn
  before the estimate, or the estimate carries an explicit correction with this item quoted. The
  same question will come back on P-09 for the nine harvest connections to V-203.
- **OI-16: the off-page convention when a line changes number.** `cheme validate` reports
  `offpage-mismatch` on every connector whose text names a sheet that does not carry that line
  number — eight of them now: P-01's medium, oil, precursor and ammonia, P-07's two seed outlets
  and P-08's two. In each case the line really does change number at the boundary, because it
  merges into a header on the other sheet. The convention to settle is whether the text should
  then name the line it becomes, and whether the number should instead be carried across. It is
  a drafting standard, not a design question, so it is settled once for every sheet and not
  sheet by sheet.
- **OI-17 (before the basic-stage sign-off): relieve the off-gas path and V-203.** P-09 draws no
  relief device. D-026 names the blinded exhaust filter as the fermenters' governing relief case,
  and the sheet shows why — two housings, each 100 %, with a manual changeover — but it does not
  show what opens if both block, or what protects V-203 against the 25.5 t/h a harvest pump can
  deliver into it on a closed let-down. Nor is there a vacuum case on V-203, which is emptied by
  gravity into a vacuum filter. The three belong in one relief study with OI-13's, and the answer
  will add devices to this sheet, not only to a datasheet.
- **OI-18 (before the basic-stage sign-off): refresh the sheet frames to eleven sheets.** The
  title block's `TotalNumberOfSheets` is baked into each frame when the frame is created, and the
  frames were created at three different times: P-01 says 8, P-02, P-07 and P-08 say 10 and P-09
  says 11. Twelve is right since D-052 split area 700 onto P-10 (ten P&IDs, the BFD and the PFD)
  and the count is now final. It closes with one commit that recreates every empty frame and one
  that rebuilds the generated sheets from it, and it should be done after P-05, P-06 and P-10 are
  drawn so the frames are recreated once rather than twice.
- **OI-19: print the valve tags. Closed by D-049.**
- **OI-20 (before the basic-stage sign-off): the cake conveyor C-301 is on no sheet.** The shape
  catalogue that `cheme` ships carries no conveyor symbol, and ISO 10628-2 numbers may not be
  invented or borrowed from a symbol of another name, so P-03 draws the cake leaving through an
  off-page connector that names C-301 and leaves the machine itself undrawn. The consequence is
  real and not only cosmetic: the one piece of solids handling on the plant has no drawn
  isolation, no drive, and nothing a HAZOP node can be hung on, and `cheme status` will keep
  reporting one listed item not drawn for P-03. It closes either by adding a conveyor shape to
  the catalogue upstream, with its ISO number checked, or by a drafting decision to show solids
  handling some other way — not by drawing a conveyor as a vessel.
- **OI-21 (before the basic-stage sign-off): the acid dosing pumps have no relief.** P-303A/B are
  positive-displacement pumps dosing into a line whose control valve AV-3019 fails closed, which
  is a deadhead by design, and the same is true of the four dosing pumps on P-09. A dosing pump
  needs a relief back to its suction or its tank; none is drawn on either sheet. This is OI-17's
  question asked of a second system, and the two should be answered in one relief study.
- **OI-22 (before the basic-stage sign-off): V-601 lets down to P-05 with no pump.** The
  separator runs at 20 kPa(a) and the concentrated extract leaves it through LV-4017 straight to
  the crystallisation on P-05. For that to work V-601 must stand high enough above the
  crystalliser that the static head beats the pressure difference and the line's own loss, with
  margin for the control valve. Nothing on P-04 says it does, and `layout/equipment-placement.yaml`
  places V-601 at grade. It closes either with an elevation in the layout that is checked against
  the head, or with a transfer pump added to the sheet and the equipment list.
- **OI-23 (before the basic-stage sign-off): T-501's vent is drawn open to atmosphere.** The
  butyl acetate storage tank breathes to atmosphere through 50-VT-4015, and D-029 and
  `layout/zones.yaml` treat that outlet as the source of the solvent yard's hazardous zone. A
  solvent tank filled from road tankers would normally have vapour balancing to the tanker and,
  depending on the site's permit, a vent condenser or carbon bed; none is drawn, and the loss is
  not in the emissions of D-028. It closes with an emissions and permit decision, which also
  sizes the zone.
- **OI-24 (before the basic-stage sign-off): no steam traps are drawn.** E-601's condensate
  leaves on 50-CD-4092 to the condensate system with no trap, and the same is true of the other
  steam-heated items on P-01 and P-02. A trap, its isolation and its bypass are P&ID items, not
  datasheet items. It closes with one drafting decision applied to every steam user at once,
  since the plant has no trap on any sheet.
- **OI-25 (before the basic-stage sign-off): the plant has no inert gas system, and the sheet
  that needs one most is P-05.** R-601 is charged with methanol and agitated, S-601 dries a
  methanol- and butyl-acetate-wetted cake under vacuum and is then broken back to atmosphere,
  V-603 holds the dry powder, and T-602 breathes through its vent. Every one of those is a
  flammable atmosphere inside a vessel at some point in the batch, and nitrogen — blanketing,
  breaking the vacuum, purging before opening — is the normal answer. Nothing in the design
  basis, the utility summary, the LCA or the estimate knows about a nitrogen supply, so drawing
  one on P-05 alone would have invented a utility the rest of the plant does not have; note 6 on
  the sheet says so instead. It closes with a decision on inerting for the whole plant, which
  adds a nitrogen header to P-01, a consumption to the utility summary and a cost, and it is a
  HAZOP input, not an output: the study must be told the vessels are air-filled as drawn.
- **OI-26 (before the basic-stage sign-off): nothing controls the drying vacuum.** PI-5006 reads
  it and D-601 pulls whatever it pulls. The pressure over the cake sets the temperature the
  product really sees at a given jacket duty, so the drying condition is held by two loops of
  which only one — TIC-5093 — exists. P-04's evaporator has PIC-4019 for exactly this reason;
  the filter-dryer should have its equivalent. It closes by adding a pressure controller and its
  valve to the vacuum set, or by a written argument that the set's own capacity control suffices.
- **OI-27 (before the detail-stage sign-off): LP steam on a jacket drying at 318 K.** 50-LS-5093
  brings 393 K steam to S-601 and TV-5093 throttles it down to a jacket that must not take the
  product past 318 K. The valve does all the work, the jacket wall runs far hotter than the cake
  wherever the control lags, and the salt is heat labile. A tempered-water or hot-water skid is
  the usual answer for a product this sensitive. It closes with a heating-medium decision for
  S-601, which is a datasheet and a utility change, not a drafting one.
- **OI-28 (before the basic-stage sign-off): T-701 has no transfer pump.** 1103 kg/h of recovered
  butyl acetate leaves the surge tank on P-10 and arrives on P-04 as part of P-502A/B's suction
  header, about 80 m and two sheets away, on nothing but T-701's static head. A suction line that
  long, carrying a solvent that flashes at 399 K but sits in a tank that may be warm, is how a
  pump loses its NPSH. It closes with either a transfer pump on P-10 — a new equipment item, a new
  datasheet and a line on this sheet — or a layout and an NPSH calculation that show the head is
  there. It is the same question OI-22 asks of V-601 and should be answered with it.
- **OI-29 (before the basic-stage sign-off): neither recovery column has pressure control.** P-10
  draws C-701 and C-702 running at atmospheric pressure with PI-10007 and PI-10008 indicating only.
  The equipment list rates C-701, V-701 and their lines for full vacuum because its bottoms carry
  acetic acid and the penicillin residues, and keeping them cool may need the column run under
  vacuum — but no vacuum source, no pressure controller and no hot-vapour bypass is drawn, so as
  the sheet stands the option is a rating and not a design. It closes with the column pressures
  fixed in the design basis and the control added, or with the full-vacuum rating withdrawn.
- **OI-30: the router cannot place a header's blind flange, and twenty stubs are pinned because of
  it.** A distribution header on this plant ends at a blind flange just past its last branch, which
  is how a header that may be extended is drawn. `cheme layout build` reads a blind flange as an
  open end, and its battery-limit rules place an end only relative to an end already placed, so a
  header with a battery limit at one end and a blind flange at the other is unroutable: "no other
  end to start from" (it was 115 lines and every branch hanging off them). The workaround in
  `piping/routing.yaml` is to pin the one segment between the last tee and the blind flange, which
  fixes where the header stops and lets the router generate the rest; twenty of the plant's pipes
  are pinned for no other reason, and three of them are reported as vent outlets discharging onto
  the ST-201 filter deck, which is the same artefact seen from the other side. It closes in the
  tool, not here: either a `battery_limits` rule with an explicit `point` should place an end
  without needing the other one, or a blind-flange end should take the line list's own end text.
  Until then the pins have to be checked whenever a header's tees change, because a pinned route is
  not regenerated.
- **OI-31 (before the detail-stage sign-off): resolve the 3D clashes, spans and supports.** With
  every line routed the model reports 89 pipe-to-pipe, 29 pipe-to-equipment and 42 pipe-to-steel
  clashes, 108 headroom findings, 88 free spans over the unsupported length and 201 missing
  supports. They are accepted in `checks/checks.yaml` with that reason and not resolved. Three
  things have to exist before they can be: a support and sleeper model (there is none, which is
  why 201 runs have no support and why the off-gas header hangs at 20.6 m on nothing), a pipe-way
  discipline inside each area (the router spaces pipes 0.1 m apart and otherwise takes the
  shortest path it can find), and the stress and flexibility work that decides where a line may
  actually be held. It replaces OI-14, which asked the same question of the air plant alone before
  the routing intent existed, and it is the largest single piece of work left on the layout.
- **OI-32 (before the basic-stage sign-off): two control loops on P-01 do not work as drawn.**
  Writing `control/loops.yaml` off the sheets found them, and neither is visible in a drawing
  check because both are about what a signal line means rather than where it is.
  **FIC-1012** — the steriliser feed rate, which with the holding temperature is the whole of the
  sterilisation — has its controller and the control valve FV-1012 drawn in line 150-MD-1012, and
  no signal line between them: the valve has no actuating system and the loop has no final
  element. The flow element's sensing tap is also placed at the valve's own position. Until this
  is fixed the HAZOP may not credit the loop (safeguard SG5 names it).
  **LIC-1018** — the sterile hold tank's level — is signalled to HV-1022, the hand ball valve on
  V-102's outlet into the transfer pumps' suction. A level controller cannot act on a hand valve,
  and a pump suction block is the wrong element in any case. The usual arrangement is for the
  hold tank's level to cascade to the steriliser feed, which would give FIC-1012 something to
  follow and V-102 a level that is actually held; the alternative is a control valve of its own
  on the discharge. It is a design change to a drawn sheet, so it is raised here rather than
  made: `scripts/draft_P-01.py` is the source of that sheet and the authoring helper signals a
  controller to a valve only, so a cascade needs either a tool change or hand-written XML.
  A third, smaller thing belongs with them: `cheme validate` reports `decision-unknown` for every
  decision a YAML file cites, because the rule looks for a `## D-xxx` heading and this document
  writes its decisions as bold run-in headings. Either the document adopts the tool's heading or
  the rule learns this form; today no decision citation in any list file resolves.
- **OI-33 (before the basic-stage sign-off): run the nine fermenters together, not one of them.**
  D-059 models one vessel and finds its oxygen demand nearly flat (peak over mean 1.16), which is
  why a batch average sizes it. The plant is nine vessels inoculated 30.2 h apart
  (`process/recipe.yaml`), and the chiller, the air compressors and the clean-steam header see
  their sum: nine flat profiles out of phase stay flat only if each really is flat and the
  turnarounds — the sterilisation-in-place steam peak, the harvest, the CIP — do not fall
  together. The design's utility sizes (13 456 kW of chilled water, 4046 kW of air compression)
  are averages over that sum, and nothing has checked the envelope. The FMU of D-059 exists for
  this: nine instances and the utility systems in one co-simulation (core#553 keeps the tooling
  side of the same question). Until it is run, every utility size in this design is a mean, and
  the fermenter's own 1.16 says nothing about the plant's.
- **OI-34: the dynamic model cannot fill a stream.** `process/simulation.yaml` can only name a
  simulator core registers a backend for (dwsim, idaes, qsdsan, aspen-plus), so the model of D-059
  runs beside the flowsheet and not into it: its results are not `calculated` values, they carry no
  provenance in `process/flowsheet.yaml`, and `cheme maturity` neither sees nor credits them.
  core#552 asks for an adapter that accepts a project-defined dynamic model of this kind through
  the `worker:` configuration that already exists. Until then the model is read by people, which is
  also why its disagreements with D-005 are written out in D-059 rather than left in a run record.
