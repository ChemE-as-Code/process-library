# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values
are in `process/flowsheet.yaml` (design case) and `process/design-basis.yaml`; this file keeps
the reasons, not a second copy of the numbers. Every value marked ASSUMED is an engineering
choice of this concept study.

Sources (open only):

- **Rotterdam dataset.** Tan M., Ibarra-Gonzalez P., Nikolic I., Ramirez Ramirez A. (2024),
  "Representative model of the Port of Rotterdam input data" (data of "Understanding the Level
  of Integration in Existing Chemical Clusters: Case Study in the Port of Rotterdam"),
  4TU.ResearchData, DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0 (`NOTICE.md`).
  Paper: same authors and title, Circular Economy and Sustainability 5(1):125-146, DOI
  10.1007/s43615-024-00410-5. Node A1 is the cluster's aromatics complex (pygas and reformate
  to benzene and xylenes with sulfolane extraction); this entry models only the pygas
  hydrotreating part of it and takes the node's pygas feed and one of its four hydrogen feeds
  (D-003, D-006). Library tracker #1887.
- **LVOC BREF.** Falcke H. et al. (2017), Best Available Techniques Reference Document for the
  Production of Large Volume Organic Chemicals, JRC, EUR 28882 EN, doi:10.2760/77304.
  Section 4.2.2.1 (process) and Table 4.3 (utilities of pygas units).
- **Patent.** US 4,098,683 A (Google Patents): two-stage hydrotreating of pyrolysis gasoline.
- **Packages.** The `chemicals` 1.5.2 and `thermo` 0.6.1 packages: component properties,
  `process/materials.yaml`.

Library issue ChemE-as-Code/process-library#1906, first half: this hydrotreater. Toluene
disproportionation, the other half, is a separate entry.

## D-001 Route: two-stage hydrotreating with predistillation (2026-12-17)

**Decision.** The plant follows the LVOC BREF 2017 configuration of section 4.2.2.1:

1. Predistillation that takes off the C9+ in two columns, the second under vacuum (C-101,
   C-102).
2. First-stage selective hydrogenation of the dienes and styrene in a liquid-phase trickle bed
   with product recycle (R-201).
3. Second-stage vapour-phase hydrogenation of the mono-olefins and the sulfur species, with a
   feed/effluent exchanger, a fired heater and recycle gas (E-301, H-301, R-301, V-302).
4. A depentaniser (stabiliser) that takes the C5- and the dissolved gas off the C6-C8 heart cut
   (C-401).

**Reason.**
- The issue asks for the two-stage route that makes an extraction feed.
- The BREF and US 4,098,683 A describe it in the open literature.

**Rejected.**
- *Single-stage hydrogenation:* the dienes polymerise at the temperatures the HDS needs.
- *Full-range hydrotreating to a gasoline blend:* this is not an extraction feed.
- *The BREF's variants* (depentanising first; C7+/C9+ removal between the two stages): its
  typical scheme cuts the C9+ first, which keeps the DCPD, and the hydrogen it would take, out of
  both reactors.

## D-002 Capacity: 100 t/h raw pygas (2026-12-17)

**Decision.** 100 t/h of raw pygas (800 kt/a in 8000 h), one train, ASSUMED.

**Reason.**
- It is a round, world-scale figure.
- The Rotterdam aromatics complex (node A1) takes 2220.7 kt/a of pygas (FS-PYGAS), about 2.8
  such trains. That is a cluster total, not one unit.
- The intensive results (per tonne) do not depend on the scale chosen.

## D-003 Feed: the Rotterdam node A1 composition as pure-component lumps (2026-12-17)

**Decision.** S1 takes the mass fractions of the dataset's feed FS-PYGAS into node A1 (the link
from the market to A1; a second, smaller FS-PYGAS link goes to node O1 and is not used),
together with its temperature and pressure.

The dataset gives 24 components for this stream. Eighteen are kept as they are, and the pure
component standing for each one is ASSUMED (`process/materials.yaml`):

- the C5 olefin lump (C5E) is 1-pentene;
- DMP is 2,4-dimethylpentane;
- TMB is 1,2,4-trimethylbenzene and also stands for the C9 aromatics;
- DCYPD is dicyclopentadiene;
- the others are the named compounds.

The other six, 0.22 wt% together, are handled as follows (ASSUMED):

- thiophene (THIO, 375 ppm(wt)), methylthiophene (MTP, 219 ppm(wt); the identity follows from the
  molar mass the dataset implies) and dimethyl disulfide (DMDS, 5 ppm(wt)) are lumped as one
  thiophene component with the same sulfur: 218 ppm(wt) S in all, 573 ppm(wt) as thiophene
  (D-004);
- cyclopentadiene (CYPD, 90 ppm(wt)) is added to the isoprene lump, the other C5 diene;
- pyridine (PY, 0.10 wt%) and benzoic acid (BZAC, 0.05 wt%) are dropped. The hydrogen their
  denitrogenation and deoxygenation would take, about 0.015 wt% of the pygas (5 H2 per
  pyridine, 3 per benzoic acid), and the ammonia and water they would make are not counted
  (L-3).

The fractions are then renormalised to 1 (factor 1.00153).

**How the dataset is used.** Taken from node A1, each cited per field as "Tan et al. 2024, 4TU
dataset DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node A1, \<stream/field\>":

- the FS-PYGAS composition, temperature and pressure (S1);
- the FS-PYGAS flow (2220.7 kt/a) and the FS-H2-1 flow and purity (23.188 kt/a, 99.87 wt% H2),
  which give the hydrogen-to-pygas ratio of S7 (D-006); the pygas flow is also quoted as scale
  context (D-002);
- the hydrogen in the node's outlets WS-PRG and WS-OFFGA, used only as a cross-check of the
  hydrogen consumption (D-006).

The node's table is not reproduced. Its product split and its other feeds (reformate, sulfolane,
the other hydrogen feeds) are not used, and the cuts here follow the BREF configuration with their
own ASSUMED splits (D-005).

**Deviations from the dataset.**
- Six minor components are lumped or dropped, as above.
- The lump identities are ASSUMED.
- The 100 t/h scale differs (D-002).

**Rejected.**
- *A pygas composition from a licensed encyclopedia.* Not allowed.
- *Waiting for ethylene-naphtha-1's pygas.* That entry is being built in parallel and is not on
  main. When it lands, its pygas composition can replace this one (open item I-01).

## D-004 Reactions and conversions; sulfur as thiophene (2026-12-17)

**Decision.** Eight hydrogenations, each with a specified conversion (`process/reactions.yaml`):

| Stage | Reaction | Conversion |
|---|---|---|
| First (R-201) | butadiene → 1-butene | 99 %, ASSUMED |
| First (R-201) | isoprene → 2-methyl-2-butene | 99 %, ASSUMED |
| First (R-201) | styrene → ethylbenzene | 95 %, ASSUMED |
| Second (R-301) | the rest of the dienes and styrene | ASSUMED |
| Second (R-301) | each mono-olefin → its paraffin | 99.8 %, ASSUMED |
| Second (R-301) | thiophene + 4 H2 → n-butane + H2S | 99.9 % |

The thiophene conversion is set so that the heart cut stays below 1 ppm(wt) S (0.35 ppm in the
model); US 4,098,683 A reports below 1 ppm from 600 ppm in its feed. No aromatics are
hydrogenated.

**Reason.**
- The BREF names the first stage's catalyst as palladium- or nickel-based and its purpose as
  the selective saturation of dienes and styrene.
- It names nickel/molybdenum for the olefins and cobalt/molybdenum for the sulfur species in the
  second stage.
- The patent gives the product sulfur.
- Kinetics are not needed at the concept stage, and none were sourced.

**Sulfur basis: the dataset's own.** The Rotterdam feed carries three sulfur species:
thiophene, methylthiophene and a trace of dimethyl disulfide, 218 ppm(wt) S in all. The model
keeps that level and lumps the three as thiophene of the same sulfur (D-003). It is about a third
of the 600 ppm in the patent's example feed; the patent is used for the conditions and the
product sulfur only. The DMDS in the feed fits the BREF's note that dimethyl disulfide is injected
to keep the sulfided second-stage catalysts sulfided when the feed is short of sulfur.

**Assumptions.**
- The three sulfur species react as thiophene does (lumped on equal sulfur).
- Ring opening and aromatics saturation are nil.
- The DCPD and naphthalene leave with the C9+ cut (D-005), so their hydrogen use is not counted;
  the cyclopentadiene that cracking of DCPD in C-101 would send to the reactors is not counted
  either (L-5).
- Pyridine and benzoic acid are dropped (D-003), so no hydrogen goes to denitrogenation or
  deoxygenation.
- These are reasons the model's hydrogen consumption lies at or below the range the dataset
  implies (D-006).

## D-005 Separations: specified recoveries (2026-12-17)

**Decision.** Each column and the cold separator is a component-recovery step with ASSUMED
recoveries (the `recovery:` of each step).

| Column | Recovery |
|---|---|
| C-101, atmospheric | all C8- overhead except a C8 tail (EB 95 %, xylenes 94 %, o-xylene and styrene 88 %), 2 % of the TMB |
| C-102, vacuum 30 kPa(a) | that tail overhead (o-xylene 99 %, styrene 98 %), 3 % of the TMB; DCPD and naphthalene stay in the bottoms |
| C-401, depentaniser | C4 and C5 to the vent and the C5 cut, 0.5 % of the pentanes and 0.1 % of the benzene left on the wrong side |

**Reason.** The BREF names the purpose of each column. Recoveries of that order give a heart cut
with about 79 wt% aromatics and recover about 99.7 % of the benzene.

**DCPD.** No DCPD or cyclopentadiene goes overhead in either column (ASSUMED). C-101's bottoms,
at 467 K with about 10 mol% DCPD, are hot enough for DCPD to crack back to cyclopentadiene, which
would go overhead to the reactors; that is not modelled (L-5, I-06).

**Rejected.** Rigorous columns. There is no DWSIM here, and the hand model (D-008) is a
shortcut.

**Product uses.**
- The C4/C5 cut goes back to the cracker; the BREF notes that the depentaniser's C5- distillate
  holds very little benzene and may be reprocessed there.
- The C9+ cut goes to fuel oil or resin feed, ASSUMED.

## D-006 Pressures, temperatures and hydrogen (2026-12-17)

**Decision.**

*First stage.*
- 6000 kPa(a) at the charge pump and 5900 kPa(a) at the R-201 outlet. US 4,098,683 A runs its
  first zone at about 840 psig.
- R-201 outlet at 413 K, ASSUMED inside the patent's first-zone range.
- Product recycle of 2.5 : 1, inside the BREF's 2 : 1 to 3 : 1.

*Second stage.*
- Inlet at 558 K and 5650 kPa(a): the patent's second zone, about 545 °F and 790 psig.
- 1500 scf of recycle gas per barrel of liquid feed (patent).

*Hydrogen.*
- Make-up hydrogen from hydrogen-1 (99.9 mol%, 2850 kPa(a)) at 0.0104 kg per kg of pygas. This
  is the ratio of the Rotterdam node's first hydrogen feed FS-H2-1 to FS-PYGAS.
- Node A1 is the whole aromatics complex: it also takes reformate and three more hydrogen
  feeds (FS-H2-2 to -4, together about a fifth of FS-H2-1). Assigning FS-H2-1 to the pygas
  hydrotreating is ASSUMED, so the ratio is indicative only.
- 20 % of the make-up goes to the first stage, ASSUMED.

**Cross-check.** In the model:
- 0.482 wt% of the pygas is consumed as hydrogen;
- 46 % of the make-up is used;
- the rest leaves with the purge to fuel gas.

The dataset's consumption depends on which outlets of A1 are read as the hydrotreater's, which is
ASSUMED either way:

- FS-H2-1 minus the hydrogen in the purge WS-PRG (0.49 wt% of the pygas; the purge also carries
  H2S and C4/C5) gives 0.55 wt%;
- also subtracting the hydrogen dissolved in the sour off-gas WS-OFFGA (0.05 wt%) gives
  0.50 wt%.

The model's 0.482 wt% lies 3 to 12 % below that range of 0.50 to 0.55 wt%. The hydrogen not
counted (DCPD, naphthalene and cracked cyclopentadiene, pyridine, benzoic acid; D-004) points the
same way. This is within the accuracy of a concept model and is kept as a known deviation.

## D-007 Recycle loops inside the duties; cold separator split (2026-12-17)

**Decision.** The first stage's product recycle and the second stage's recycle-gas loop are not
streams. Their effect is counted in the duties and powers of `scripts/balance.py`: the recycle
pump, the recycle compressor K-301, the bed temperature rise and the exchanger loads.

The net split of the cold separator V-302 is ASSUMED. Of the hydrogen not consumed, 95 % leaves
with the purge; light hydrocarbons and H2S partly with the purge, the rest with the liquid to
C-401.

**Reason.** The net flows to the battery limit do not depend on the recycle rate. A recycle
stream would need a tear and a solver that this hand model does not have (L-1).

**Off-gas.** The off-gas carries the H2S. The model assumes it goes to the site fuel gas system
after amine treating outside the boundary.

## D-008 Energy balance: scripts/balance.py (2026-12-17)

**Decision.** Temperatures, duties and powers come from `scripts/balance.py`. The flowsheet
cites them with provenance `assumed` and source `scripts/balance.py`; the balance-output contract
(ADR 0027) checks them.

*Thermodynamics.*
- Enthalpies on the ideal-gas formation basis, minus the vaporisation enthalpy for a liquid.
- Raoult flashes and bubble points.

*Columns.*
- Underwood minimum reflux, 1.3 times that reflux, total condensers.
- Steam reboilers at 1500 kPa(a); cooling water 25/35 °C.

*Reactors and exchangers.*
- Both reactors are adiabatic.
- E-201 heats the first-stage feed so that R-201 leaves at 413 K.
- E-301 heats the second-stage feed to 523 K, ASSUMED 35 K below the reactor inlet so that H-301
  controls the final temperature.
- The effluent leaves E-302 at the temperature its energy balance gives, and E-303 cools it to
  313 K.

*Machines.*
- Pumps at 65 % efficiency, compressors at 75 % isentropic, ASSUMED.
- Recycle-loop pressure drop of 500 kPa, ASSUMED.

**What the script reports as checks.** Energy closure of the whole plant is within about 1 %.

**Cross-checks against the sources.**
- R-301's adiabatic rise is 73 K, against about 42 K (545 to 620 °F) in US 4,098,683 A's
  second zone. The feed does not explain the gap. The patent's pygas has a bromine number of 45
  and a diene value of 25.5; this feed works out to a bromine number of about 42 (C=C counted
  from S1's dienes, olefins, styrene and DCPD), and the olefin load left for the second stage
  is about the same per kg in both. Both use 1500 scf of recycle gas per barrel. The cause is
  left open. Candidates:
  - the patent's liquid diluent recycle (2475 bbl/d), which passes both zones and is not in this
    model;
  - the heat capacity and composition of the recycle gas in `scripts/balance.py`, and its ideal
    gas enthalpies;
  - partly liquid-phase operation in the patent;
  - the patent's example figures themselves, which do not agree with each other (33,000 bbl/d of
    fresh feed against 40,120 lb/h, a factor of about 10).

  The 73 K rise stays an open item (I-03): it would need more recycle gas, a quench or a split
  bed. It is not a fault of the balance.
- The Raoult flash finds the second-stage feed fully vaporised at E-301's outlet, while the BREF
  describes it as partly vaporised there. The ideal model overstates the volatility at 5.75 MPa
  (L-2).

## D-009 Energy compared with the LVOC BREF (2026-12-17)

**Decision.** The utilities per tonne of heart cut are compared with Table 4.3 of the LVOC BREF
(BB1 pygas hydrotreaters) and recorded as KPIs in `benchmarks/aromatics.yaml`.

| Utility | Model, kWh/t heart cut | BREF Table 4.3 range, kWh/t | Comparison |
|---|---|---|---|
| Steam | 420 | 182 to 363 | above the range |
| Fuel | 39 absorbed; 44 to 46 fired | 40 to 226 | fired: inside the range, at the low end |
| Electricity | 15.0 | 15 to 54 | at the low end |
| Total | 474 absorbed; 478 to 481 fired | 418 to 462 | above the range |

**Basis of the fuel row.** The BREF gives the fuel consumed per tonne of product. The model's
H-301 duty Q7 is the heat absorbed by the process (39.3 kWh/t), and the LCA counts it so
(`lca/lca.yaml`, as hda-1 and btx-1). At an ASSUMED heater efficiency of 0.85 to 0.90 the fuel
fired is 44 to 46 kWh/t, inside the BREF range. The KPIs in `benchmarks/aromatics.yaml` use the
absorbed heat, so their total is about 5 kWh/t lower than on the BREF's basis. Only the steam,
and with it the total, are out of range.

**Why the steam is high.** C-101 vaporises the cold raw feed with no feed preheat and no heat
integration: its reboiler is about half of all steam. The first-stage effluent, the depentaniser
bottoms and the second-stage effluent after E-301 could all preheat that feed.

**Pinch at C-101's reboiler.** The bottoms at 467 K are only 4 K below the steam's saturation
temperature. A real plant would use a fired or HP-steam reboiler, or a lower column pressure. The
same temperature cracks DCPD (L-5, I-06), which also argues for a lower bottom temperature.

**Status.** Kept as an honest result: no heat integration is designed at the concept stage
(open item I-02).

## D-010 LCA: energy allocation, pygas feed a gap (2026-12-17)

**Decision.** The functional unit is 1 kg of heart cut (HCUT). Allocation is by energy (LHV)
between the four hydrocarbon products: heart cut, C4/C5 cut, C9+ cut and off-gas. The LHVs come
from the formation enthalpies of their compositions (`scripts/balance.py`, reported in
`lca/lca.yaml`).

**Reason.**
- All four products are fuels or fuel-range hydrocarbons, and two of them (the off-gas and the
  C9+) are burnt.
- Energy is the physical relationship, as for the library's other refining-type entries
  (hydrotreating-1, catalytic-reforming-1).

**Links.**

| Exchange | Linked to |
|---|---|
| Make-up hydrogen | hydrogen-1 |
| MP steam | heat from steam |
| Fired heat | heat from natural gas |
| Power and cooling water | the shared mappings |

**The pygas feed stays a gap.**
- The library's naphtha cracker, ethylene-naphtha-1, is being built in parallel and is not on
  main.
- `process.yaml` names the feed by a note, not an `inventory_key`, so the Atlas build does not
  link the registry slug `pyrolysis-gasoline` to ethylene-1's minor PYGAS stream. That stream is
  from another feedstock and another grade.
- A correct gap beats a doubtful link (open item I-01).

## D-011 Registry and consumers (2026-12-17)

**Decision.** New registry mixtures:

- `hydrotreated-pyrolysis-gasoline` (the heart cut);
- `hydrogenated-pyrolysis-c5-cut`;
- `pyrolysis-c9-plus-cut`.

The off-gas is `refinery-fuel-gas`. The market file `markets/hydrotreated-pyrolysis-gasoline.yaml`
names this entry as the single, ASSUMED supplier.

**Consumers.** No existing process consumes the heart cut yet. btx-1, the library's aromatics
extraction, takes catalytic reformate and is being changed by another contributor. btx-1 could
later take this heart cut as a second feed, or a pygas extraction variant could. That change
belongs to btx-1's own review (open item I-04).

## D-012 The pygas feed links ethylene-naphtha-1 (2026-12-24)

**Decision.** `feed:PYG` links the raw pyrolysis gasoline of ethylene-naphtha-1
(`product:PYGAS`), kg for kg, in `lca/mappings.yaml`. This supersedes the gap of D-010. The feed
composition of the flowsheet stays the Rotterdam node's (D-003).

**Reason.** D-010 kept the gap only until the library's naphtha cracker existed. It is on main
now and makes the product this feed names. ethylene-1's ethane-cracker cut is still not used.

**Mismatch.** The cracker models its pygas as five lumps up to C8 (benzene 37 wt%, C5 dienes
25 wt%). This feed has benzene 25 wt%, C9+, dicyclopentadiene and thiophene. The link therefore
stands for the burden of a kg of naphtha-cracker pygas, allocated there by exergy, not for this
exact cut.

## Limits

- **L-1.** The recycles (first-stage product recycle, second-stage recycle gas) are not streams;
  they act only through the duties (D-007).
- **L-2.** Ideal thermodynamics: Raoult's law and ideal gas at up to 6 MPa. The phase split at
  E-301 and the column temperatures are indicative.
- **L-3.** Not modelled:
  - the water drained at the drum boots and from steaming, to wastewater treatment (the BREF
    reports 0.01 to 0.2 m3 per t of product for pygas units, section 4.3.2.1);
  - the vacuum system of C-102;
  - catalyst regeneration and spent catalyst (BREF 0.0015 to 0.04 kg/t and 0.009 to 0.12
    kg/t; not in the inventory);
  - the green oil and gums formed in the first stage;
  - the pyridine and benzoic acid of the dataset's feed, their hydrogen use (about 0.015 wt%
    of the pygas) and the ammonia and water they would form (D-003).
- **L-4.** The off-gas H2S goes to amine treating and sulfur recovery outside the boundary.
- **L-5.** DCPD cracking is not modelled. C-101 runs above atmospheric pressure, and its bottoms
  hold about 10 mol% DCPD at 467 K (194 °C). That is well above the roughly 150 °C at which DCPD
  splits back to cyclopentadiene at an appreciable rate. The cyclopentadiene would go overhead
  to the reactors: it would take hydrogen and load the first stage, and it forms gum and polymer.
  The LVOC BREF (4.2.2.1.1) asks for little DCPD overhead for this reason, because DCPD and
  cyclopentadiene would be hydrogenated too. The model assumes none goes overhead (D-005), so
  that hydrogen and first-stage load are not counted.

## Open items

- **I-01.** Decide whether ethylene-naphtha-1's pygas composition replaces the Rotterdam lumps in
  the flowsheet. The LCA link is made (D-012).
- **I-02.** Heat integration: feed preheat of C-101 from the hot product streams; a fired or HP
  reboiler at C-101 (D-009).
- **I-03.** R-301's temperature rise of 73 K, against the patent's 42 K with a feed of about the
  same unsaturation. The cause is open (D-008). Fix the rise with more recycle gas, a quench or a
  split bed.
- **I-04.** A consumer of the heart cut (btx-1 or a pygas extraction entry), in that entry's own
  review (D-011).
- **I-05.** The sulfur species modelled apart rather than lumped as thiophene, the nitrogen and
  oxygen species (pyridine, benzoic acid), the green-oil make, and catalyst consumption (L-3).
- **I-06.** DCPD cracking in C-101 (L-5). Either lower the bottom temperature (C-101 at or below
  atmospheric pressure, or more of the C8 tail left in its bottoms), or count the
  cyclopentadiene sent to the reactors and its hydrogen.
