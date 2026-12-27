# High-purity aluminium (#1429)

P3 discovery brief for review under #306 and #174. `high-purity-aluminium-1` stays a candidate ID: this
page is no process folder, flowsheet or inventory. Calculation maturity and review are not assessed.

**Proposed decision (provisional).** Treat refining as a separate process that buys smelter-grade metal, not as
a variant of `aluminium-1`. Study one pass of three-layer electrolytic refining to 99.99 % (4N) first, and carry
fractional crystallisation as the alternative it must be compared with.

## Coverage and overlap

Checked on 2026-12-27 in `coverage.yaml`, the process folders and the chemicals registry. The content of the
issues is taken from the text of #1429; their live status was not checked.

| Item | What it covers | Consequence |
|---|---|---|
| Coverage entry `aluminium`, [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) (#658) | Alumina to unalloyed ingot by Hall-Héroult electrolysis | Upstream supplier. Its metal is modelled as pure Al, so it gives no Fe, Si, Ga, Ti or V for a refining feed |
| Coverage entry `alumina`, `alumina-1` | Bayer process | Upstream of the smelter only |
| `triethylaluminium-1` | An aluminium alkyl | Alkyl-based electrolysis is a different, small-volume route (S1 §4.3); outside this brief |
| #841 aluminium alloys | Alloying | Different product; no refining step to share is known |

No entry covers refining above smelter grade. Reasons for a separate entry:

- The input is metal, not alumina, and any smelter's metal can be used.
- Product, grade and functional unit differ. As a variant, refining would change what 1 kg of `aluminium-1` ingot means.
- The equipment, electrolyte and wastes are different, and no carbon anode is consumed.
- Linking the feed to `aluminium-1` keeps smelting burdens visible and counts them once.

A variant would only be the better choice if the reviewer wants an integrated smelter that sells both grades.
The chemicals registry has one `aluminium` slug: whether a refined grade needs its own is open.

## Boundary

**In:** smelter-grade metal at the refinery gate, solid or molten; electricity; electrolyte make-up; copper make-up
for the anode alloy; boron master alloy, holding-furnace heat and cooling where the route needs them.

**Out:** refined aluminium, cast; an impurity-enriched aluminium stream (spent anode alloy with copper, or the
crystalliser's residual melt); spent electrolyte, slags, dross and lining; fume and halide emissions.

**Outside:** bauxite to smelter metal, foil rolling, sputtering targets, and the use or remelting of the bleed.

| Basis | Proposal | Status |
|---|---|---|
| Reporting unit | 1 t of refined aluminium, cast, at the plant gate | ASSUMED |
| Product | At least 99.99 wt% Al; limits per element (Fe, Si, Cu, Zn, Mg, Ga) to be set with a use, e.g. capacitor foil | ASSUMED grade, limits unknown |
| Feed | 99.7 wt% Al, the anode feed S1 §4.1 describes | ASSUMED; impurity split unknown |
| Capacity | 15 kt/a, the size of one existing line in S2 Table 1 | ASSUMED for screening |
| Region, operating hours, feed state | none proposed | Unknown |

"By difference" purity depends on which elements are analysed. State the list of elements with every grade.

## Routes

| | Three-layer electrorefining | Fractional crystallisation | Zone refining |
|---|---|---|---|
| Principle | Al is oxidised out of a dense Al-Cu alloy, crosses a molten halide layer and is deposited in a lighter top layer | Purer crystals form first; impurities with k < 1 stay in the melt | A narrow molten zone sweeps impurities along a bar |
| Removes | More noble elements stay in the alloy (Fe, Si, Cu, Mn), more active ones in the salt (Na, Ca, Mg) (S1 §4.1); also Ti, Cr, Mn, V, Zr (S2 §3.1) | Eutectic elements such as Fe and Si. Peritectic Ti, V, Zr, Cr go to the crystals | As crystallisation |
| Pretreatment | None needed (S2 §3.4) | Boron addition and settling of the borides (S3 p. 2), usually 8-10 h (S2 §3.4). Does not remove Fe (S5) | High-purity feed |
| Finishing | Tapping, holding, casting | Draining or sawing off the impure part, remelting, casting | Cropping the bar ends |
| Role | Bulk refining, 4N to 4N8 | Bulk refining to about 4N6, or a further step after electrorefining | Final step for small lots, above 6N (S3) |

Industry has moved towards crystallisation: S2 (Table 2) puts three-layer cells at 66.5 of 303.5 kt/a of refined
capacity. The same paper's introduction says about 330 kt/a, so the total is uncertain.

Three-layer refining is still proposed first, for three reasons: it takes ordinary smelter metal in one pass, while
crystallisation to 4N is reported to need 3N feed (S2 §3.2); open sources give its electrolyte, voltage and current
efficiency; and the pinned core already has the electrochemical cell model that `aluminium-1` uses. Whether that
model can represent an Al-to-Al cell has not been tested. If the reviewer wants the present-day dominant technology,
crystallisation should be the base case instead.

Alternatives not pursued: vacuum distillation and electrolysis in organic or ionic liquids (S1 §4.2 and 4.3).

### Three-layer cell: values available

- Anode alloy: 30-40 % Cu (S3 p. 2); 33 ± 3 % Cu, replaced every two to three years as iron builds up (S1 §4.1).
- Densities, top to bottom: about 2.3, 2.7 and 3.0 g/cm³ (S3 p. 2). S1 §4.1 gives 3.4-3.7 g/cm³ for the alloy; unresolved.
- Electrolyte, two examples in wt%: chloride-fluoride 18 NaF, 18 AlF₃, 58 BaCl₂, 6 NaCl; all-fluoride 15 NaF,
  45 AlF₃, 7 CaF₂, 29 BaF₂, 4 LiF. Both run at 740 °C (S6, examples).
- Current efficiency 95-98 % (S1 §4.1).

Reactions: at the anode Al → Al³⁺ + 3 e⁻, at the cathode Al³⁺ + 3 e⁻ → Al. The net reaction is a transfer of aluminium,
so the energy goes almost entirely into resistance and heat loss. There is no process CO₂ from anode carbon by
stoichiometry; graphite cathode oxidation and electrolyte hydrolysis still need an emission estimate.

## Purity, recovery and electricity

Refining step only. Recovery is refined metal over metal fed to that step. Feed per t is 1/recovery, calculated here.

| Route and source | Feed | Product | Recovery | Feed, t/t refined |
|---|---|---|---|---|
| Three-layer (S2 §3.2, 3.3) | 2N | 4N to 4N6 | 95-98 % | 1.02-1.05 |
| Three-layer (S4, examples) | 99.6 or 99.92 % | not given for this step alone | 97 % | 1.03 |
| Crystallisation (S2 §3.2, 3.3) | 3N | 4N, rarely above 4N6 | 65-70 % | 1.43-1.54 |
| Crystallisation, 1 t test 1 (S7, table) | 839 ppm Fe, 258 ppm Si | 13 ppm Fe, 23 ppm Si | 64.3 % | 1.56 |
| Crystallisation, 1 t test 4 with heated draining (S7, table) | 804 ppm Fe, 316 ppm Si | 1 ppm Fe, 7 ppm Si | 53.7 % | 1.86 |
| Crystallisation, then three-layer (S4, first example) | 99.92 % | 99.999 % | 0.70 × 0.97 = 68 % | 1.47 |
| Zone refining, one pass, laboratory (S8 §2.1, 4) | 99.8 % Al doped with 0.1 % Fe and 0.1 % Si | Fe and Si cut by 50-75 % | not reported | unknown |

| Route and source | Electricity, kWh/t refined | Scope and caution |
|---|---|---|
| Three-layer, older cells (S9, background) | 17 000-18 000 | About 5.5 V at 95-97 % current efficiency |
| Three-layer, around 2000 (S2 §3.5) | 17 500-18 600 | Source says per t Al; AC or DC not stated |
| Three-layer, recent large cells (S2 §3.5) | 11 000-13 000 | As above |
| Three-layer (S1 §4.1) | 13 000 | DC |
| Three-layer (S6, examples) | 13 000-13 500 | DC, patent examples for 99.993-99.996 % |
| Crystallisation, derived from S2 §3.5 | about 1 400-1 900 | Not measured: 11 000-13 000 divided by the stated factor of 7-8 |
| Crystallisation, derived from S10 (background) | about 2 600-3 300 | Not measured: 13 000 divided by the stated factor of 4-5 |
| Zone refining | unknown | S8 gives 9.8 kW as the minimum heating power, but no metal mass was found in the text |

**Checks made here.** Faraday's law gives 2 980 Ah per kg Al. At 95-97 % efficiency, 5.5 V is 16 900-17 300 kWh/t, close to
S9's rounded range. At 95-98 %, 13 000 kWh/t DC means a cell voltage of about 4.1-4.3 V. The two derived
crystallisation ranges do not overlap. A crystalliser and remelting heat balance has to replace them.

**Primary smelting is separate.** `aluminium-1` uses 14.30 MWh AC per t of ingot, from its own `DESIGN.md`. This is carried
by the feed link and must not be added to the refining figures above. The feed needed per t refined carries 14.6-15.1 MWh
at 95-98 % recovery and 20.4-22.0 MWh at 65-70 %, before any treatment of the residual metal. The comparison of routes
therefore turns on how the enriched metal is used and allocated as much as on refining electricity.

## Impurity bleed

Balances per t of refined metal leaving the step, at steady state. `F` is metal fed, `M` make-up, `B` bleed (t/t refined);
`x` is a mass fraction of component *i* in feed (F), make-up (M), product (P) or bleed (B). `O` is what leaves by every
other outlet: slag and anode sludge, dross, spent electrolyte, lining and fume (t of *i* per t refined).

### Crystallisation residue

ASSUMED: the residue (drained melt plus sawn-off metal) is the only outlet besides the product, with no melt loss, dross
or pick-up from the crucible. With recovery `Y`, the residue is then `1/Y − 1` t/t and holds `(xF − Y·xP) / (1 − Y)` of *i*.

For S7's test 1 that gives 0.56 t per t refined with about 2 300 ppm Fe and 680 ppm Si. These are calculated, not
analysed, and S7 reports no other element. Fe and Si alone sum to about 0.30 %, so aluminium is at most about 99.7 %, and
lower by whatever else is present. Whether this metal can be sold, and as which grade, is **open**: it needs a full
analysis (at least Cu, Zn, Ga, Mg, Mn, Ti, V, Cr and boron from pretreatment) and a buyer's specification. Until then
treat it as a residual stream of undecided use, with no credit and no waste classification.

### Anode-alloy bleed and copper make-up

Net balance of each impurity *i* that stays in the alloy (Fe, Si and others):

```text
F·xF,i + M·xM,i = xP,i + B·xB,i + Oi
Bi = (F·xF,i + M·xM,i − xP,i − Oi) / xB,i
```

Set `xB,i` to the highest content the alloy tolerates. The largest `Bi` over all impurities fixes the bleed `B`; the other
impurities then settle below their limits.

Net balance of copper, with its content in the bleed set by the alloy density needed:

```text
M·xM,Cu = B·xB,Cu + xP,Cu + OCu − F·xF,Cu
```

Copper in the feed therefore reduces the make-up, and copper lost to the product or other outlets increases it. If the
right side is negative, no make-up is needed and copper builds up until the bleed is raised. The two equations are solved
together when the make-up copper carries impurities.

The aluminium balance closes the set and gives the feed, which must agree with the recovery in the table above.
ASSUMED: aluminium supplied or withdrawn by the electrolyte is neglected.

```text
F·xF,Al + M·xM,Al = xP,Al + B·xB,Al + OAl
```

A shorter estimate, `B = F·xF,i / xB,i` with copper make-up `B·xB,Cu`, holds only if the make-up is pure copper, the feed holds no
copper, and nothing leaves through the product or other outlets. It is not used here. Between alloy replacements (every two
to three years, S1 §4.1) a cell also accumulates impurities, so a steady state is a time average over the replacement cycle.

**Not found:** permitted Fe and Si contents of the alloy, the outlets `O`, and the feed's copper content. Bleed and copper
make-up therefore stay without a number. S2 §5.3 confirms that spent alloy and electrolyte arise and that impurities lower
the alloy's value. Its sale or reprocessing is as open as that of the crystallisation residue.

### What each step removes

S5's example shows what each step removes. The cell takes the feed from 282 to 15 ppm Fe, 20 to below 0.1 ppm Ti and
167 to 1 ppm Ga, but copper only from 33 to 25 ppm, so copper leaving
with the product cannot be neglected. Crystallisation then takes Fe from 15 to 1 ppm and Si from 20 to 3 ppm. Use the compositions only: its daily masses, as printed, do not close (the 68 kg fed to the cell and the 23 kg
recycled to the cell's product do not match the 68 kg sent to crystallisation).

## Reusable operations, hazards and gaps

**To reuse or build:** the electrochemical cell and rectifier approach, holding furnace and casting from `aluminium-1`; a
batch crystalliser with drain and remelt would be new. Boride settling is needed for the crystallisation route only.

**Property model:** components Al, Cu, Fe, Si, Ga, Ti, V, B and the salts NaF, AlF₃, BaF₂, BaCl₂, CaF₂, NaCl. A first
balance can use fixed splits and distribution coefficients (ranges in S1 Table 6). Vapour-liquid methods add little.
Activities in the alloy and salt, and kinetics, have no selected source.

**Hazards to assess:** molten metal and salt in contact with moisture, soluble barium salts, HF and HCl from electrolyte
hydrolysis, high DC current, and layer mixing on loss of current. **Materials:** magnesia side walls are attacked by the
salt and contaminate the product (S2 §4.2.1).

**Unknown, needed before a balance:**

1. Smelter metal analysis with Fe, Si, Ga, Zn, Ti and V, and the buyer's limits per element.
2. Permitted anode-alloy impurity content, copper content of feed and product, and what leaves with slag, sludge and
   spent electrolyte: together these fix bleed and copper make-up.
3. Electrolyte make-up per t, spent electrolyte, fume and cell life. No open figure was found.
4. AC consumption with rectifier and auxiliary loads; start-up energy.
5. Measured energy of crystallisation including remelting, with its boundary.
6. Boron dose and boride sludge for the crystallisation route.
7. Full analysis of the residual metal and spent alloy, and a buyer's specification; only then their use and allocation.

## Sources and reuse limits

Read on 2026-12-27. Only facts are used, in our own form; no text, table or figure is reproduced. Patents are evidence of
what was claimed, not of plant performance, and citing them gives no right to practise them.

| ID | Source | Sections used | Read status and reuse |
|---|---|---|---|
| S1 | Curtolo et al. (2021), *Metals* 11, 1407, [doi:10.3390/met11091407](https://doi.org/10.3390/met11091407) | §3, 4.1-4.4, 5; Tables 6 and 8 | Those sections read; CC BY 4.0. Review, so secondary for cell data |
| S2 | Su and Liu (2025), ICSOBA 2025, paper AL24, [doi:10.71659/icsoba2025-al024](https://doi.org/10.71659/icsoba2025-al024) | §1-5; Tables 1 and 2 | Those sections read, free PDF; no open licence seen, facts only. Authors work for a producer |
| S3 | Sumitomo Chemical (2013), [*Sumitomo Kagaku* 2013, high purity aluminium](https://www.sumitomo-chem.co.jp/english/rd/report/files/docs/2013E_2.pdf) | pp. 1-3, zone refining section | Those parts read, free PDF; no open licence seen, facts only |
| S4 | [US5573574A](https://patents.google.com/patent/US5573574A/en) | Description, both examples, claims | Text read; tables of examples not checked |
| S5 | [US4239606A](https://patents.google.com/patent/US4239606A/en) | Background, boron treatment, example and its table | Those parts read |
| S6 | [CN1664172A](https://patents.google.com/patent/CN1664172A/en) | Description, examples | Read with Google's machine translation |
| S7 | [US4744823A](https://patents.google.com/patent/US4744823A/en) | Four tests and their table | Those parts read |
| S8 | Zone refining of aluminium by infrared thermography (2018), *Materials* 11, 2039, [doi:10.3390/ma11102039](https://doi.org/10.3390/ma11102039) | §2.1, 3.3, 4 | Those sections read; CC BY 4.0. Laboratory, one pass |
| S9 | [US4552637A](https://patents.google.com/patent/US4552637A/en) | Background | Background read |
| S10 | [WO2013020339A1](https://patents.google.com/patent/WO2013020339A1/en) | Background | Background read, machine translation |
| S11 | *Aluminum*, Ullmann's Encyclopedia, [doi:10.1002/14356007.a01_459.pub3](https://doi.org/10.1002/14356007.a01_459.pub3) | §5, pp. 38-39 | Read as reported in #1429, not opened for this brief; pointer only, no values taken |

The EU non-ferrous metals BREF (2017) could not be downloaded in this run, so whether it covers refining above smelter
grade was not checked.

## Next deliverable

After review of the boundary and base route: a block flow diagram with a stream register for the three-layer route,
closing Al, Cu, Fe and Si around cell, bleed and casting, with crystallisation on the same feed and product basis.
Start it once unknowns 1 and 2 have a source or an agreed assumption. Benchmarks available now are the electricity
and recovery ranges above. No progression to a balanced PFD, inventory or 3D follows from this brief.
