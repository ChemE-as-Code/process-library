# Design decisions: hydrogen-iodide-1

Anhydrous hydrogen iodide from hydrogen and iodine vapour over nickel on alumina, with iodine and
hydrogen recycle. Concept stage, issue ChemE-as-Code/process-library#149. This entry replaces the
Tier 0 screening of the same id (a manifest and a hand-written LCI dataset): what it kept and what
changed is in D-010. Every number below is taken from a source in the register (with its locator),
calculated by core from the files, or marked ASSUMED. Nothing is copied from the sources: no
tables, figures or text, only single facts in our own words. The numbers live in `process/*.yaml`
and `scripts/balance.py`; the stream table is generated (`cheme process streams --md`).

Run record (2026-12-02): branch `process/hydrogen-iodide-1-concept` from main `ef715ff0`;
cheme-as-code 1.13.0 (pyDEXPI 2.1.0); chemicals 1.5.2 and thermo 0.6.1 for property values.

## Source register

| id | source | access | used for |
|---|---|---|---|
| SRC-1 | Yang, T. et al. (Honeywell International), *Integrated process and catalysts for manufacturing hydrogen iodide from hydrogen and iodine*, US 11 554 956 B2 (priority 2019, granted 2023), <https://patents.google.com/patent/US11554956B2/en> | open, read (description, examples, Tables 1 and 2), 2026-12-02 | the layout: solid iodine fed to a heated liquefier above its melting point, molten iodine pumped (or pushed by inert gas) to a vaporiser, hydrogen bubbled through it; heated fixed-bed tubular or multitubular reactor in stainless steel or nickel alloys; product gas cooled in iodine removal vessels in two alternating trains (condensing, then freezing the iodine; the other train melted and drained back); hydrogen recovered by compression and one-stage flash cooling or distillation and recycled; heavies column, iodine recycle column and product column; a purge for non-condensables. Ranges: H2/I2 1:1 to 10:1, most preferred 2.5 to 3; reaction 300-400 C, most preferred 300-350 C; reactor 10-200 kPag most preferred; contact time 60-80 s most preferred; separation pressure 600-1000 kPag most preferred; 15-35 wt% Ni on alumina, 1-7 mm pellets; water below 500 ppm (most preferred below 1-10 ppm) in HI, hydrogen and iodine. Example 1 (Table 1): vaporiser 150-170 C, reactor 0-5 psig, per-pass iodine conversion 76.9-95.8 % (the patent's 'HI conversion', read as the iodine converted) at 280-380 C and 7.3-17.7 s; Example 2 (Table 2): the HI collected stayed above 90 % at H2/I2 2.7 and fell at higher ratios |
| SRC-2 | Kanbe, S., Hosono, K., Wada, M. (Nippoh Chemicals), *System and method for producing iodine compound*, US 8 268 284 B2 (priority 2008, granted 2012), <https://patents.google.com/patent/US8268284B2/en> | open, read for the Tier 0 entry (2026-11-05), not re-read | iodine melted at about 120 C; Pt on alumina at 350 C, hydrogen 6 mol per mol iodine, 98.0 % at the start and 97.9 % after 100 h continuous (Example 1); the unreacted iodine scrubbed out with saturated aqueous HI (not used here, D-001) |
| SRC-3 | Wikipedia, "Iodine", <https://en.wikipedia.org/wiki/Iodine> | open, read (solubility sentence), 2026-12-02; CC BY-SA, facts only | solubility of iodine in water: 1 g in 3450 mL at 20 C, in 1280 mL at 50 C (D-006) |
| SRC-4 | NIST-JANAF Thermochemical Tables (Chase, M. W. 1998, J. Phys. Chem. Ref. Data Monograph 9), HI(g), table H-005 (1961, 1 bar), <https://janaf.nist.gov/tables/H-005.html> | open (US government data), read 2026-12-02 | log Kf of HI(g) from H2 and I2(g) at 500, 600, 700 and 800 K: 1.054, 0.953, 0.877, 0.818; dHf(HI, g, 298.15 K) 26.359 kJ/mol (D-005) |
| SRC-5 | `chemicals` 1.5.2 and `thermo` 0.6.1 Python packages (C. Bell et al.) | open-source packages queried, 2026-12-02; single values, facts only (library ADR 0037) | ideal-gas data of I2, HI, H2, N2 and water through `cheme chemistry thermo` (formation enthalpies ATCT_G: the Active Thermochemical Tables; entropies CRC: the CRC Handbook; heat capacities: Poling, *The Properties of Gases and Liquids*, 5th ed.); iodine: melting point 386.7 K, boiling point 457.55 K, heat of fusion 15.52 kJ/mol (CRC), heat of vaporization 45.05 kJ/mol at the melting point and 42.61 kJ/mol at 443 K (VDI_PPDS: the VDI Heat Atlas' PPDS equations), vapour pressure 70.34 kPa at 443.15 K and 0.436 kPa (subcooled) at 313.15 K (VDI_PPDS), sublimation pressure 0.004004 kPa at 273.15 K and 1.66 kPa at 350 K (LANDOLT: Landolt-Bornstein), liquid heat capacity 80.67 J/(mol K) and the solid's (WEBBOOK_SHOMATE: the NIST WebBook's Shomate fits), liquid density 3959 kg/m3 at 393 K (VDI_PPDS); HI: boiling point 237.6 K, melting point 222.4 K, vapour pressure 103.1 kPa at 238.15 K, 380.7 kPa at 273.15 K, 1157.4 kPa at 313.15 K, boiling point 318.06 K at 1300 kPa(a) (VDI_PPDS), heat of vaporization 20.24 to 16.11 kJ/mol over 238-323 K (VDI_PPDS), liquid density 2798 kg/m3 at 238 K (VDI_PPDS); water: heat of vaporization (HEOS_FIT), saturation temperatures 421.05 K at 450 kPa and 464.75 K at 1300 kPa (IAPWS_PSAT). None of the underlying works was read here |
| SRC-6 | iodine-1 and hydrogen-1 (this library), `process/flowsheet.yaml` streams S21 and S17 | read | the feeds' states (D-003) |

Looked for and not found in open sources: a plant's or pilot's energy use for HI; the solubility of
hydrogen in liquid HI; the vapour-liquid equilibrium of HI with dissolved iodine; the life of the
nickel catalyst. Ullmann's chapter *Iodine and Iodine Compounds* (doi:10.1002/14356007.a14_381.pub2)
is licensed and was not read. Each gap is an assumption below.

## Decisions

### D-001 Route and product

**Chosen: hydrogen and iodine vapour over nickel on alumina, close to equilibrium, with the
iodine frozen out and recycled, the loop gas compressed, the HI condensed by refrigeration and
distilled, and the hydrogen recycled with a purge (SRC-1).** It is the one open description of a
plant-scale layout for the direct synthesis, and it is the route of the Tier 0 entry, so the
comparison in D-010 is like for like.

**Product: anhydrous HI (liquefied), not hydriodic acid.** Reasons: (1) the open sources describe
the direct synthesis for anhydrous HI (SRC-1 aims at it, for iodine compounds such as CF3I);
hydriodic acid is usually made by other, aqueous routes (iodine reduced in water by hydrazine,
hydrogen sulfide or red phosphorus), which no open source here quantifies; (2) aqueous acid from
this plant would only add an absorber after C-101, and HI-water (an electrolyte with an azeotrope
near 57 wt%) has no model in core (L-2), so its heat of solution would be one more assumption;
(3) no library process consumes either form yet (D-010), so nothing asks for the acid; (4) the
Tier 0 entry's functional unit is anhydrous HI. A 57 wt% acid entry would absorb S20 in water
(about 0.75 kg of water per kg HI) and is left to a later issue.

**Rejected:** scrubbing the unreacted iodine out with saturated aqueous HI (SRC-2): it puts water
into the product loop and makes hydriodic acid, not dry HI; the routes via hydrazine, hydrogen
sulfide, red phosphorus or phosphoric acid with an iodide (wet, with by-products such as sulfur,
nitrogen or phosphoric acid); a platinum catalyst (SRC-2; nickel is the plant catalyst of SRC-1 and
a base metal); a once-through reactor without recycle (the Tier 0 reading, which loses 2 % of the
iodine).

### D-002 Capacity and basis

1000 t/a of anhydrous HI, 125 kg/h in 8000 h (ASSUMED). No open source gives a plant size; the
per-kg inventory does not depend on it. At 124.4 kg/h of flakes the plant takes nearly all of
iodine-1's 125 kg/h, which is a coincidence of the two normalisation bases, not a design link.
The design specification `rate` solves the iodine feed for the product.

### D-003 Feeds

Iodine flakes as iodine-1's product S21: 99.8 wt% I2, 0.2 wt% water, 313.15 K. Hydrogen as
hydrogen-1's product S17: 99.9 mol% H2, 0.1 mol% N2, 2850 kPa(a), 313.15 K, let down to the
vaporiser; it is the only dry, high-purity grade among the library's hydrogen producers (as the
Tier 0 entry found). Caustic soda 50 wt% (chlor-alkali-1) and process water for the purge
scrubber. The nitrogen is the only inert and sets the purge (D-008).

### D-004 Vaporiser and hydrogen ratio

2.7 mol H2 per mol I2 at the reactor inlet (design specification `ratio`, SRC-1: most preferred
2.5-3; Example 2 collected more than 90 % of the HI at 2.7 and less at higher ratios). The ratio
counts the recycle hydrogen; the fresh hydrogen follows from it. The vaporiser V-101 runs at
443.15 K and 230 kPa(a) (SRC-1: 150-170 C): the gas holds 24.9 mol% iodine, 57.3 kPa against
iodine's 70.3 kPa vapour pressure (81 % of saturation). R-101's outlet is at 210 kPa(a) (110 kPag,
inside SRC-1's most preferred 10-200 kPag).

### D-005 Reactor at equilibrium; the equilibrium constant

R-101 is an equilibrium reactor (core's ideal gas, `reactor: equilibrium`) at its outlet, 623.15 K
(SRC-1's most preferred 300-350 C, at its top end, where the rate is highest). The constant is the
reaction's own, fitted to the NIST-JANAF formation data of HI(g) (SRC-4) over 500-800 K: ln K =
1.9664 + 1447.19/T, within 0.011 of the four tabulated points; K = 72.9 at 623.15 K. Core's
ideal-gas data (SRC-5) give K 3-5 % lower (70.4 at 623 K); the JANAF fit is used because it is the
tabulated equilibrium itself. Dn = 0, so pressure does not move it. `cheme process reactors`:
ln(Q/K) below 1e-6 at the outlet.

Per pass 96.4 % of the iodine fed reacts (with the 5.3 mol% HI the recycle brings into the feed).
Check against the patents (SRC-1's Table 1 column is 'HI conversion', read here as the iodine
converted): every run lies below this equilibrium, as it must. At their own ratios
and temperatures the equilibrium conversions are 96.6-97.5 % (SRC-1, Table 1, runs 3-10) and
98.9 % (SRC-2); the runs reached 92-99 % of them: 95.8 % (run 10, 350 C, 8.4 s, 99.1 % of
equilibrium), 89.9 % (run 5, 350 C, 7.9 s, 92.7 %) and 97.9 % (SRC-2, 99.0 %). The plant's contact
time is SRC-1's most preferred 60 s, eight times those runs', so equilibrium is taken as reached
(ASSUMED; no rate law is used or invented). Should the bed reach only 93 % of equilibrium, more
iodine would circulate through the traps and the vaporiser (energy, D-009), but the feeds would not
change: the unreacted iodine is recycled.

The catalyst volume follows from the contact time: 0.82 m3 for 60 s at the outlet's 623 K and
215 kPa(a) mean (ASSUMED bulk density 1000 kg/m3, about 0.8 t). The reaction is mildly exothermic
(-11.8 kJ/mol at 623 K); the feed enters at 593 K and R-101's shell hot oil removes 1.07 kW
(D-009).

### D-006 Iodine melting, drying and freeze-out

**Melter M-101** at 393.15 K (SRC-2: about 120 C) melts the flakes and the iodine drained from
the traps under a nitrogen blanket. The flakes' water (0.25 kg/h) boils off and is condensed in a
vent condenser on cooling water, where the iodine vapour it carries desublimes and drops back; the
condensate leaves saturated with iodine, about 0.5 g/kg (SRC-3: 0.29 g/kg at 20 C, 0.78 g/kg at
50 C), a share of 1e-6 of the iodine (ASSUMED). This keeps water out of the HI loop (SRC-1 asks
below 500 ppm, better below 10).

**Traps X-101.** E-102 cools the effluent to 363 K, above its iodine frost point (the effluent
holds 1.8 kPa of iodine, the sublimation pressure at about 351 K, SRC-5), so no iodine deposits in
the exchanger. Two trains alternate (SRC-1): one desublimes the iodine on brine-cooled surfaces;
its gas leaves at 273.15 K with iodine at its sublimation pressure, 0.004 kPa (2.1e-5 mol/mol);
the other is melted out with LP steam and drained to M-101. The share of iodine that passes,
0.0023, is set so (checked by `tests/test_hydrogen_iodide_1.py`); that iodine is caught in the
liquid HI and returns through C-101's bottoms. HI (partial pressure about 102 kPa against 381 kPa
at 273 K) does not condense; that HI does not dissolve in the solid iodine is ASSUMED. The cyclic
operation is modelled as its average (L-5).

### D-007 Compression, HI condensation and distillation

K-101 compresses the loop gas from 190 to 1110 kPa(a) in two stages with intercooling (SRC-1:
separation pressure most preferred 600-1000 kPag), E-103 cools it to 308 K (above its HI dew point)
and E-104 to 238.15 K, 15 K above HI's melting point. In V-102 the liquid is nearly pure HI, so the
gas holds HI at its vapour pressure, 103.1 kPa at 238 K (Raoult, 9.5 mol% at 1090 kPa(a)): the HI
share to the gas, 0.0896, is set so. 0.1 % of the hydrogen and nitrogen dissolve in the liquid
(ASSUMED; no solubility data found). The recycle gas (10.1 mol% HI after mixing with C-101's vent)
returns to V-101 (SRC-1); its HI lowers the per-pass conversion a little and is counted in D-005.

C-101 distils the liquid at 1300 kPa(a), where HI boils at 318.1 K, so its partial condenser runs
on cooling water. Its vent at 313 K takes the dissolved hydrogen and nitrogen with HI at its vapour
pressure there (1157 kPa, 89 mol%; share 0.0077) to the recycle; the product is the liquid
distillate at 313 K; 0.5 % of the HI leaves in the bottoms with the iodine traces back to V-101,
and 0.1 % of the iodine goes overhead (ASSUMED; iodine's vapour pressure at the top is about
0.44 kPa against HI's 1157 kPa): 0.09 ppm(wt) I2 in the product. Reflux ratio 0.5 (ASSUMED; the
split is easy, L-3). SRC-1's separate heavies and iodine recycle columns are one column here: the
iodine reaching C-101 is 0.01 kg/h.

### D-008 Purge and caustic scrubber

The hydrogen's 0.1 mol% nitrogen must leave the loop. The design specification `purge` sets the
split X-102 for 5 mol% N2 in the recycle gas (ASSUMED): 0.92 % of the recycle gas, 0.16 kg/h with
0.13 kg/h of HI. A higher nitrogen level would cut the purge but dilute the reactor feed. The purge
is scrubbed with caustic soda (spec `caustic`: 1.5 mol NaOH per mol HI, ASSUMED; 99.99 % of the HI
neutralised, ASSUMED) with process water for about 20 wt% NaI; the liquor (6.0 g per kg HI) goes to
waste-water treatment, the hydrogen and nitrogen (0.25 g per kg HI) to atmosphere. The scrubber is
adiabatic (`process/simulation.yaml`; its heat, about 0.07 kW, warms the liquor). The iodide could
be recovered (iodine-1 recovers iodine from iodide brine), which is not credited.

### D-009 Energy

Duties are hand balances in `scripts/balance.py` on one enthalpy basis (its docstring) with the
single property values of SRC-5. Utilities (ASSUMED levels): LP steam 450 kPa(a) (421 K), MP steam
1300 kPa(a) (465 K), cooling water 298/308 K, electricity.

| duty | kW | to/from | basis |
|---|---|---|---|
| Q1 iodine melter | 2.94 | LP steam | flakes from 313 K solid to 393 K liquid, the traps' iodine, the water boiled off |
| Q2 melter vent condenser | 0.18 | cooling water | the water condensed |
| Q3 vaporiser V-101 | 7.74 | MP steam | 8.82 kW less R-101's Q4 |
| Q4 R-101 to V-101 | 1.07 | hot-oil loop | reaction heat less the gas's heating 593 to 623 K; core's reactor model gives the same 1.073 kW (L-1) |
| Q5 feed/effluent E-101 | 2.67 | internal | feed 443 to 593 K; effluent 623 to 465 K |
| Q6 effluent cooler E-102 | 1.70 | cooling water | 465 to 363 K |
| Q7 traps X-101 | 1.80 | refrigeration (U-101) | gas 363 to 273 K, iodine desublimed |
| Q8 trap melt-out | 0.12 | LP steam | solid iodine 273 K to liquid 393 K |
| P1 compressor K-101 | 3.82 | electricity | two stages, isentropic efficiency 0.75, drive 0.95 (ASSUMED) |
| Q9 intercooler and aftercooler E-103 | 3.06 | cooling water | to 308 K |
| Q10 HI condenser E-104 | 6.70 | refrigeration (U-101) | 308 to 238 K, HI condensed |
| Q11 / Q12 C-101 reboiler / condenser | 8.47 / 6.85 | LP steam / cooling water | reflux 0.5; the subcooled feed heated to the boiling point |
| P4 / Q13 refrigeration U-101 | 5.68 / 14.18 | electricity / cooling water | half the Carnot COP (ASSUMED): 2.63 at 263 K brine, 1.34 at 228 K, condensing at 313 K |
| P2, P3 pumps | 0.01 | electricity | efficiency 0.5 |

Per kg HI: LP steam 0.092 kWh, MP steam 0.062 kWh, electricity 0.076 kWh, cooling water
0.208 kWh. The hot-oil loop between R-101's shell and V-101 is a heat integration of this concept
(ASSUMED; SRC-1 heats its reactor). Refrigeration is the largest power user: a recuperator between
the cold flash gas (239 K) and E-104's inlet would save part of Q10 (not designed). Heat losses of
the hot equipment and the heat tracing of the iodine lines are not counted.

### D-010 LCA, and what changed against the Tier 0 entry

`lca/lca.yaml` gives a preliminary gate-to-gate inventory from the flowsheet's design case, all
burdens to the HI (one product; the wastewaters and the vent are wastes and emissions). It
replaces the hand-written Tier 0 dataset `lca/datasets/hydrogen-iodide-catalytic-gas-phase.yaml`,
which is removed (no process keeps both, as styrene-1 did). Linked for the Atlas build
(`lca/mappings.yaml`): iodine to iodine-1, hydrogen to hydrogen-1 (as before), caustic to
chlor-alkali-1, process water, LP and MP steam (heat delivered) and both wastewaters to shared
entries; electricity and cooling water through the shared utility entries. Gaps: hydrogen to air
(no factor in the screening set) and the scrubber liquor's iodide load. Cut off with amounts: the
nickel catalyst (0.27 g per kg HI at an ASSUMED 3-year life), the hot-oil and refrigerant
make-up and the nitrogen for blanketing and purges (ASSUMED 0.25 kg/h; asu-1 makes it).

| per t HI | Tier 0 (removed) | Tier 2 (this flowsheet) | why it changed |
|---|---|---|---|
| iodine | 1013.4 kg I2 | 995.1 kg flakes = 993.1 kg I2 (stoichiometric 992.1) | the unreacted iodine is recycled; only the purge's HI (1.0 kg I/t) and traces are lost |
| hydrogen | 8.05 kg | 8.14 kg gas = 8.02 kg H2 | the purge takes 1.8 % of the hydrogen with the nitrogen; Tier 0 took a full recycle for granted |
| electricity | 333 kWh (core's Tier 0 default) | 76 kWh | compressor and refrigeration from the balance |
| heat | 556 kWh (default, fossil heat) | 154 kWh as steam (92 LP, 62 MP) | melting, vaporisation and the reboiler from the balance |
| cooling water | not counted | 208 kWh | new |
| caustic 50 wt%, process water | not counted | 0.97 kg, 4.0 kg | purge scrubber |
| iodine to water / air | 19.3 / 2.0 kg (Hischier defaults) | 1.0 kg iodine as NaI in the liquor / 0 | the iodine stays in the loop |
| hydrogen to air | 0.17 kg | 0.14 kg | the scrubbed purge |

What the Tier 0 entry got right and is kept: the route and its two patents, the links to iodine-1
and hydrogen-1, the observation that the Pt and Ni runs are single passes and that a plant recycles
the iodine, the catalyst as an open item, and the HI melting and vaporisation duties' order of
magnitude (it estimated about 63 kWh/t to melt and vaporise the iodine; the balance gives 24 kWh/t
for the melter and 70 kWh/t for the vaporiser, which also heats the hydrogen and the recycle).

**Consumers.** No library process consumes HI or hydriodic acid yet: iodomethane-1 makes methyl
iodide from methanol and iodine with red phosphorus (its D-001 rejected methanol with aqueous HI
because HI had no library process; that variant could now link here), and acetic-acid-1's methyl iodide make-up names iodomethane, not HI. So no
consumer's mapping is relinked.

**Benchmarks** (`benchmarks/inorganic-chemicals.yaml`, rebound to the new dataset): the iodine
efficiency stays bound to SRC-1's per-pass conversions and is out of range by construction (99.9 %
with recycle against 89.5-95.8 % per pass; the reason is stated); electricity and heat keep
`no_open_reference`, now per kg.

### D-011 Hazards (reasoned; no HAZOP at this stage)

- **Hydrogen iodide**: toxic and corrosive gas (causes severe burns), liquefied at 1300 kPa(a)
  in C-101, V-102 and the product line. Dry HI is handled in stainless steel or nickel alloys
  (SRC-1); any water makes hydriodic acid, which attacks steel: the melter drying (D-006) and a dry
  nitrogen purge before start-up are part of the design. A release of liquid HI flashes; the
  hold-up in V-102 and C-101 is of the order of tens of kilograms (10-20 minutes at 127 kg/h,
  ASSUMED); the product storage is outside the boundary.
- **Iodine**: corrosive and toxic vapour, sublimes; molten iodine at 120 C. Lines heat-traced
  above 387 K; a cold spot freezes iodine and blocks a line (E-102 is kept above the frost point;
  the traps are switched before they block). Iodine stains and corrodes; the melter and traps vent
  through the vent condenser.
- **Hydrogen**: flammable, in the loop at up to 1110 kPa(a) and 2850 kPa(a) at the fresh feed;
  the purge vent (0.03 kg/h of H2 and N2) goes to a safe location; hazardous-area classification at
  basic engineering. Oxygen must be kept out of the loop (SRC-1 asks below 1-500 ppm in the
  hydrogen).
- **Caustic soda** in the scrubber; **hot oil** at about 600 K between R-101 and V-101.
- The reaction heat is small (-11.8 kJ/mol, an adiabatic rise of about 100 K from 593 K at full
  conversion) and equilibrium-limited; no runaway mechanism is known. `cheme process
  reactor-hazards` was not run for this gas-phase equilibrium step without kinetics.

## Core features used

`cheme process propagate` with one tear (S6) and four design specifications (core ADR 0060, ADR
0070); an equilibrium reactor on the reaction's own `equilibrium_constant`; component separators
(`recovery:`); conversion reactor R401 with `mode: adiabatic`; `cheme process reactors` for the
distance from equilibrium and the reactor duty; `cheme assess lca` for the inventory.

## Core limits (L-n)

- **L-1** Propagate writes no duty for an equilibrium step (only for a conversion step), so the
  hot-oil stream Q4 is the script's (`energy_port` is refused on an equilibrium step). `cheme
  process reactors` gives the same 1.073 kW. Opened ChemE-as-Code/core#403.
- **L-2** No property package covers HI, iodine or their mixtures with hydrogen (`cheme process
  props --coverage`), and no phase model is available for HI-I2-H2: the traps, flash and column
  are component splits set by hand from sublimation and vapour pressures (Raoult, pure HI liquid),
  iterated to the converged streams; the duties are hand balances. A general limit, as in
  hydrogen-fluoride-1 (its L-2); no new issue.
- **L-3** No condenser or reboiler duty for a column that is a component separator: C-101's
  duties come from an ASSUMED reflux in the script. Commented on ChemE-as-Code/core#400.
- **L-4** Propagate derives no outlet temperature of a heat exchanger pair, a compressor or an
  adiabatic mixer: S9, S13 and S22 (S23, S24) are the script's (as vinyl-acetate-1's L-4; core#399
  covers mixers on a liquid basis).
- **L-5** The iodine traps work in cycles (collect, melt out); the flowsheet holds their average.

## Open items

Solubility of hydrogen in liquid HI and the column's real split (a phase model); the catalyst's
life and charge (vendor); a plant's energy figures (none open); the refrigeration and heat
recovery layout (D-009); start-up, shutdown and trap switching; materials of construction at
basic engineering; an aqueous hydriodic acid entry if a consumer needs it (D-001).
