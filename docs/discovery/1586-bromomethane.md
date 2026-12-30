# Bromomethane (methyl bromide) · defined brief for #1586

[Issue #1586](https://github.com/ChemE-as-Code/process-library/issues/1586) · P2 ·
Trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: keep the committed product and boundary — methanol with aqueous hydrogen bromide
in, liquefied bromomethane out — and treat the candidate as covered by `bromomethane-1`. Open no
second process ID.** The route question the issue asks is settled; what this brief adds is the
evidence for the three variants that folder could not source, and two findings that bear on
assumptions it had to make.

- **The route is confirmed, and for the first time there are open measured yields for it — from two
  reactors that disagree.** A 1941 Dow patent reports 73.8 to 92.9 % of the methanol charged converted
  to bromomethane in a vapour-phase column, depending on the reducing gas fed with the hydrogen
  bromide (3); the bench catalytic variant reports 99.5 % methanol conversion at 99 to 99.9 %
  selectivity, so 98.5 to 99.4 % yield, over an 11 g bed (7). `bromomethane-1` assumes 98.5 mol-%,
  which the thermal measurements put at optimistic and the catalytic bench point would just support
  ([below](#finding-1-the-assumed-yield-is-above-every-non-catalytic-measurement)).
- **The capacity assumption is larger than the market it serves.** World bromomethane use as a
  chemical feedstock was 3 052 t in 2024 (1). `bromomethane-1` is drawn at 4 000 t/a
  ([below](#finding-2-the-assumed-capacity-exceeds-world-feedstock-use)).
- **The catalytic variant is now sourced.** One open-access bench study gives the whole operating
  window (7). It remains a single bench point from one group, not a demonstrated plant.
- **Making the hydrogen bromide in the reactor is a choice of effluent, not of chemistry**
  ([below](#in-situ-hydrogen-bromide-the-reductant-decides-the-effluent)).
- **Co-production in other brominations is the TBBPA plant's by-product problem, not a route here.**
  It is already scoped in the [TBBPA brief](875-tetrabromobisphenol-a.md); this brief only quantifies
  how much that plant makes.

This is a discovery brief. It reserves no new process ID, claims no maturity or review, and
authorises no plant design. Numbers in parentheses point to the [source register](#sources).
**ASSUMED** marks our own choice; everything else is calculated here with the arithmetic shown, or
cited. Molar masses in g/mol, from `chemicals/chemicals.yaml`: bromomethane 94.939, methanol 32.042,
hydrogen bromide 80.912, bromine 159.808, water 18.015, TBBPA 543.875.

## What the library already has

| Library entry | State | Relation to this candidate |
|---|---|---|
| `bromomethane-1` | concept, unreviewed; `coverage.yaml` rank 209 names this issue | **covers the candidate**: methanol and 48 wt-% hydrobromic acid in a continuous reactive still, 0.5 t/h |
| `hydrogen-bromide-1` | makes 48 wt-% acid | the acid feed; the chain `bromine-1` → `hydrogen-bromide-1` → `bromomethane-1` is closed |
| `methanol-1` | — | the methanol feed |
| `bromine-1` | stops at liquid bromine, 30 kt/a | feed of the in-situ variants only |
| `methylmagnesium-bromide-1` | buys liquefied bromomethane, 0.288 kg/kg of 35 wt-% solution | consumer; 1 267 t/a at its assumed 4 398 t/a of solution |
| `methyltriphenylphosphonium-bromide-1` | buys it, 0.281 kg/kg of salt | consumer; 231 t/a at its assumed 820.9 t/a of salt |
| [TBBPA brief #875](875-tetrabromobisphenol-a.md) | brief only | rejects the methanol-solvent route *because* it co-produces bromomethane |

**The two consumers' LCI links are stale, and that is the one piece of library work this candidate
has not delivered.** Both still carry `feed:MEBR` as a gap whose text reads "no library process
makes it yet" (`lca/gaps.csv`, `lca/lca.yaml` in each folder), with the stoichiometric methanol and
hydrogen bromide inputs recorded as an unlinked proxy. `bromomethane-1` now makes it. Relinking is a
change inside those two folders, with their own design decisions and LCA records to rewrite, so it
belongs to #157 and #133, not here (**O-6**).

## Route comparison

The candidate's scope names purchased, recovered and in-reactor hydrogen bromide, a newer continuous
catalytic variant, and co-production in brominations that use methanol as solvent. Each is now
sourced.

| Route | Best open evidence | Scale shown | Verdict |
|---|---|---|---|
| **A. Methanol + aqueous HBr, continuous reactive still** | EP 0 446 537 A1 / US 5 138 110 A (2): reactor at 120–123 °C holding 43–46 wt-% HBr, product distilled off with the water, part of the water refluxed to hold the acid back | **pilot**: a 100 L glass-lined steam-jacketed reactor with a 12-plate bubble-cap column; methyl bromide at 99.1 to 99.9 % purity, 1.6 to 4.1 mol per litre of reactor per hour | **Selected**, and already built as `bromomethane-1` |
| **B. Methanol + HBr vapour phase with a reducing gas** | US 2 244 629 A (3): 50–125 °C, HBr:methanol 1 to 1.2, column at about 60 °C, no dehydrating agent; four runs with yields | bench/column; the only open **measured yields** for the methanol + HBr route without a catalyst | *Variant* worth keeping: it is the thermal yield benchmark route A lacks (**O-1**) |
| **C. Methanol + aqueous HBr over a solid catalyst, vapour phase** | Alekar et al. 2000 (7): 10–15 wt-% Keggin heteropolyacid on silica, 47 % aqueous HBr, methanol:HBr 1:1.05, 200–220 °C, LHSV about 1.25–1.5, 99.5 % methanol conversion, 99–99.9 % selectivity, more than 500 h without deactivation | **bench only**: an 11 g bed in a 2 cm downflow glass tube, syringe-pump feeds | *Variant*, the only one worth a future case (**O-2**) |
| **D. Bromine + a reductant, HBr made in the reactor** | US 2 717 911 A (4) sulfur/H₂S; US 2 173 133 A (5) SO₂; DE 703 835 C (6) methanol itself over a catalyst; US 3 682 805 A (8) photochemical | continuous bench and column units; (4) reports 99–100 % on bromine | *Rejected* as the library's reference, for the effluent it brings ([below](#in-situ-hydrogen-bromide-the-reductant-decides-the-effluent)) |
| E. Co-production in another bromination using methanol as solvent | US 5 446 212 A (9), US 5 059 726 A (10), US 4 990 321 A (11) | **commercial** in the 1990s, by its own patents' account | *Not a route*: it is a by-product of the other plant ([below](#co-production-how-much-a-methanol-solvent-bromination-makes)) |
| F. Bromomethane from methyl chloride and sodium bromide | US 6 489 525 B1, read by `bromomethane-1` (D-001) | laboratory, 30–36 % conversion in an hour | *Rejected*, as there |

Route A stays selected for the reason `bromomethane-1` gives: it is the only open route with a
continuous pilot and a quantified product purity, and both its feeds are library products. Nothing
found here unseats it.

### Finding 1: the assumed yield is above every non-catalytic measurement

`bromomethane-1` assumes a 98.5 mol-% overall yield on methanol (its D-005, ASSUMED) because
EP 0 446 537 A1 gives product purities but no methanol yield. Two other routes do give yields on the
same reaction — route B thermally in the vapour phase (3), and route C over a solid catalyst (7):

| Yield figure | Yield on methanol **charged** | Yield on methanol **consumed** | Methanol per kg of product at the charged yield |
|---|---:|---:|---:|
| B, none (HBr alone) (3) | 73.8 % | 88.0 % | 0.457 kg |
| B, 13 % hydrogen (3) | 86.0 % | 94.6 % | 0.392 kg |
| B, 0.2 vol-% sulfur dioxide (3) | 86.3 % | 96.0 % | 0.391 kg |
| B, about 15 % hydrogen, from bromine with excess hydrogen (3) | **92.9 %** | **97.2 %** | **0.363 kg** |
| C, 11 g catalytic bed, 200–220 °C (7) | **98.5 to 99.4 %** (99.5 % conversion × 99–99.9 % selectivity, our arithmetic) | 99 to 99.9 % | 0.340 to 0.343 kg |
| `bromomethane-1`, ASSUMED | 98.5 % | — | 0.343 kg |

The stoichiometric floor is 32.042/94.939 = **0.3375 kg of methanol per kg of bromomethane**; the
table divides it by the yield. US 2 173 133 A (5) independently reports about 90 % on alcohol for the
sulfur-dioxide route, which gives 0.375 kg.

Four qualifications keep this from being a correction:

1. **Neither is route A's reactor.** (3) is a 1941 vapour-phase column; `bromomethane-1` is a boiling
   aqueous reactive still, the mode of (2), where unconverted methanol is held in the pot rather
   than carried out. A yield on methanol *consumed* is the fairer comparison for a still with no
   purge, and there route B's range is 88.0 to 97.2 %.
2. **"Charged" in (3) includes methanol lost overhead**, which route A's water reflux is designed to
   recover.
3. **Route C's figures are higher than the assumption, but they are one bench point.** 99.5 %
   conversion at 99 to 99.9 % selectivity is 98.5 to 99.4 % on methanol charged, so the assumption
   sits at the bottom edge of what (7) claims rather than above it. That bed is 11 g, from a single
   group, on an unidentified catalyst, with the reservations
   [below](#the-catalytic-variant); it does not transfer to a boiling aqueous still without a
   catalyst, and it is not evidence *for* route A's yield so much as evidence that 98.5 % is
   achievable for this reaction somewhere.
4. (3) reports no dimethyl ether selectivity; (7) implies 0.1 to 1 % with dimethyl ether as the only
   by-product, which brackets the 0.5 mol-% in `bromomethane-1` D-005 rather than displacing it.

**What it does establish:** 98.5 mol-% is above every thermal measurement — above the top of route
B's range on methanol consumed (97.2 %) and well above every route B yield on methanol charged — and
is matched only by a catalytic bench point on a different reactor and catalyst (7). It should be
treated as optimistic for route A until a licensor or measured figure for a reactive still replaces
it, and the 1.5 % band in D-005's sensitivity note understates the span the evidence allows: 88 to
97 % on consumed methanol moves the **methanol** use per kg of product by about 10 %, from 0.348 to
0.384 kg/kg against the 0.343 kg/kg the folder carries. It does **not** move the hydrogen bromide
use, which follows the bromomethane made and not the methanol lost — unconverted methanol and the
dimethyl ether side reaction consume no bromide — so the acid stays at 0.852 kg/kg plus whatever
excess the still holds. This is evidence for the folder's open item I-02, not a value to overwrite it
with (**O-1**).

### Finding 2: the assumed capacity exceeds world feedstock use

Bromomethane as a chemical intermediate is exempt from the Montreal Protocol phase-out, and the
exemption carries a reporting duty, so the world figure is published annually. For 2024 (1):

| Reported for 2024 (1) | t |
|---|---:|
| Used as feedstock (produced for own feedstock use plus imported for it), 7 parties reporting | **3 052** |
| of which produced for own feedstock use | 2 978 |
| Exported for feedstock use | 61 |
| Produced for quarantine and pre-shipment use | 8 935 |
| Total reported production, all uses and exports, 6 parties | 12 106 |

Feedstock use has fallen from 7 411 t in 2010 to between 2 500 and 3 500 t a year since 2018 (1); the
May 2026 TEAP progress report carries the same 3 052 t figure (12). Against that:

- `bromomethane-1` at 0.5 t/h and 8 000 h/a is **4 000 t/a, which is 131 % of world feedstock use**
  and 33 % of all reported production.
- The library's own two consumers need 1 267 + 231 = **1 498 t/a**, 49 % of world feedstock use —
  and those capacities are themselves ASSUMED.

So the folder's reasoning in D-002 ("a plausible stand-alone fine-chemical unit that would cover both
with margin") holds inside the library but not against the world market. **ASSUMED: a merchant unit
for the intermediate grade of order 1 to 1.5 kt/a.** That band is our own inference from the reported
tonnage — no open source read here gives a plant capacity, a plant count or a producer's nameplate
for the feedstock grade, so 1.5 kt/a is a reasoned choice — it covers the library's own two consumers
(1 498 t/a) and is 49 % of world feedstock use, which a single merchant unit might plausibly hold —
and not a sourced figure. This does not
invalidate the design — the flowsheet is specific flows per kg, and the capacity is openly marked
ASSUMED with owner input requested (I-01) — but the brief recommends 1.5 kt/a (ASSUMED) as the basis
if that item is ever settled, and **no production figure for a fumigant-grade plant should be taken
from this brief**: the 8 935 t of quarantine and pre-shipment production is a different product, in a
different regulatory regime, and reported separately (**O-3**).

The three largest producing parties by the TEAP account are India, the United States and Israel, with
India and the United States above 75 % of production for quarantine use; the last United States
producer has said it will stop at the end of 2026 (12). No open source names which chemicals the
feedstock tonnage goes into, nor splits it by country (1, 12).

**What "a different plant" is and is not.** The feedstock and quarantine tonnages are reported
separately because the Montreal Protocol treats them differently (16), and the uses are different;
that much is sourced. **Nothing read here says the two grades come off separate plants, and this brief
does not assert it.** The reaction is the same, and a fumigant grade could in principle be a different
purification, specification and packaging train on the same reactor as the intermediate grade — no
open source consulted settles which. What the boundary in `bromomethane-1` excludes is therefore the *fumigant
grade and its uses*, a product-and-specification boundary, not a claim about plant topology; and the
reason not to read a fumigant capacity off this brief is that the published tonnage is for a
different product, not that it is necessarily made elsewhere (**O-7**).

### In-situ hydrogen bromide: the reductant decides the effluent

Every in-situ variant is the same substitution — buy bromine instead of hydrogen bromide, and reduce
it in the reactor — so they differ almost entirely in what leaves. Per kg of bromomethane, at full
conversion and with the balanced equations below:

| Reductant | Balanced reaction | Reductant in | Effluent out |
|---|---|---:|---|
| Sulfur dioxide (5) | 2 CH₃OH + Br₂ + SO₂ → 2 CH₃Br + H₂SO₄ | 0.337 kg SO₂ | **0.517 kg H₂SO₄** |
| Sulfur (4) | 6 CH₃OH + 3 Br₂ + S → 6 CH₃Br + H₂SO₄ + 2 H₂O | 0.056 kg S | 0.172 kg H₂SO₄, 0.063 kg water |
| Hydrogen sulfide (4) | 8 CH₃OH + 4 Br₂ + H₂S → 8 CH₃Br + H₂SO₄ + 4 H₂O | 0.045 kg H₂S | 0.129 kg H₂SO₄, 0.095 kg water |
| Hydrogen (3) | 2 CH₃OH + Br₂ + H₂ → 2 CH₃Br + 2 H₂O | 0.011 kg H₂ | 0.190 kg water, **no sulfur** |
| Methanol itself, catalytic (6) | — | methanol fed at 3 mol per mol Br₂ | carbon monoxide, some CO₂, water |
| Methanol itself, photochemical (8) | 5 CH₃OH + 2 Br₂ → 4 CH₃Br + CO + 4 H₂O | 0.422 kg methanol | 0.074 kg carbon monoxide, 0.190 kg water |

All six take 0.842 kg of bromine (159.808/2/94.939). Every equation closes on C, H, O, Br and S; the
sulfur rows are our own balances, consistent with the per-sulfur-atom productivities the patent
states (2, 6 and 8 mol of product per sulfur atom for SO₂, sulfur and H₂S respectively) (4).

Read across the table: the sulfur family converts a bromine purchase into a dilute sulfuric acid
disposal of up to half the product mass, and US 3 682 805 A records that the elemental-sulfur variant
sludges unreacted sulfur into that acid (8). The hydrogen variant has no sulfur stream at all and is
also the best-yielding run in (3) — but it buys bromine *and* hydrogen and runs a bromine–hydrogen
reaction, which the SO₂ patent singles out for its explosion hazard (5). The methanol-as-reductant
variants trade the sulfate for a carbon monoxide vent and, in the photochemical case, sacrifice one
methanol molecule in five: 0.422 kg/kg against the 0.337 kg floor, 25 % more methanol by design.

`bromomethane-1` rejected this family (its D-001a) for bringing "a sulfate effluent" and chemistry
the library does not model. The evidence supports that for the sulfur routes and refines it: the
hydrogen variant is rejected for the bromine–hydrogen step, not for an effluent, and the
methanol-reductant routes for the carbon monoxide vent and the methanol penalty. Where a site has
by-product hydrogen bromide rather than bromine, route A is the obvious answer and (2) says so
outright — its own background argues the route is attractive precisely because hydrogen bromide comes
out of other brominations more cheaply than bromine, and one of its claims covers hydrogen bromide
recovered from brominating bromomethane itself.

### The catalytic variant

Alekar et al. (7) is the only open quantified dataset for a continuous catalytic vapour-phase
methanol + hydrogen bromide reaction. Its attraction is that it takes the aqueous 47 % acid directly,
with no dehydrating agent and no anhydrous hydrogen bromide, and reports no deactivation over more
than 500 h. The window for bromomethane is 200 to 220 °C at LHSV about 1.25 to 1.5, where methanol
conversion is 99.5 % and selectivity 99 to 99.9 %, with dimethyl ether the only by-product, rising
with temperature above about 210 °C. Yields are stated as almost quantitative on methanol and above
95 % on the acid, with under 1 % free acid and under 2 % methanol in the aqueous bottoms.

Those numbers are better than anything route B measures and above what `bromomethane-1` assumes
([Finding 1](#finding-1-the-assumed-yield-is-above-every-non-catalytic-measurement)), which is reason
for caution, not for adoption. Before it could be sized (**O-2**):

- **The catalyst is not identified.** The paper names phosphotungstic and silicotungstic acid as
  reagents and never says which the runs used.
- **No pressure is stated.** The apparatus implies atmospheric; we will not write a number.
- **The space-velocity basis is undefined** and no LHSV or loading sweep is reported for bromine at
  all — those sweeps are for methyl chloride, and the paper's two methyl-chloride space-velocity
  tables disagree with each other at the same stated conditions.
- **It is 11 g of catalyst.** There is no pilot, no commercial reference, and no second group.
- Its one cited United States patent number is wrong, and the patent it appears to mean is about a
  different chemistry, so the patent family gives no independent support.

The nearest industrial precedent is for the chloride, not the bromide: US 5 183 797 A (13) puts
methanol and hydrogen chloride over zoned alumina beds at 220–280 °C, 300–3 000 h⁻¹ GHSV and
35–150 psig, with a 126-day production-reactor test, but every example is hydrogen chloride and
bromide appears only as an allowable counter-ion.

### Co-production: how much a methanol-solvent bromination makes

The issue asks about bromomethane co-produced where methanol is the bromination solvent. The
mechanism is fixed: each bromine atom put on the ring frees one hydrogen bromide, which attacks the
methanol. For TBBPA that is 4 mol per mol, so the ceiling is 4 × 94.939/543.875 = **0.698 kg of
bromomethane per kg of TBBPA** — the same ceiling the [TBBPA brief](875-tetrabromobisphenol-a.md)
computes. Measured fractions of that ceiling, converted here at 1 mol-% of the liberated hydrogen
bromide = 7.0 kg per t of TBBPA:

| Condition (10) | Bromomethane, mol-% of the HBr freed | kg per t TBBPA (our conversion) |
|---|---:|---:|
| dry methanol, aged at 40 °C | 21.1 | 147 |
| dry methanol, 20 °C | 4.3 | 30 |
| methanol with 7.3 % water, 20 °C | 1.4 | 10 |
| methanol with 10 % water, 20 °C | 1.1 | 8 |
| methanol with 20.5 % water, 20 °C | 0.3 | 2 |

Dropping from 30 to 20 °C cuts it to a quarter and to 5 °C to a tenth; diluting the bisphenol from 23
to 13 wt/vol-% halves it (10). A separate patent measured essentially the whole theoretical amount —
4.1 mol per mol of TBBPA, our 0.716 kg/kg — in a dry-methanol laboratory batch, and cut it about 15 %
by replacing part of the bromine with hydrogen peroxide (9). A third shows the work-up alone makes it:
distilling an undiluted mother liquor gave 7 g of bromomethane per kg of filtrate, and diluting the
filtrate to 10 wt-% hydrogen bromide first gave none detectable, with 98 % of the methanol and 99 % of
the hydrogen bromide recovered (11).

**Conclusion for this candidate: it is not a route.** Nobody in the open literature scrubs a
bromination off-gas with methanol to *make* bromomethane; the patents are all about suppressing or
recovering it, and the TBBPA brief rejects the methanol route for exactly this reason. Its value here
is the opposite direction: if the library ever models a methanol-solvent bromination, these numbers
size the ozone-depleting by-product it would have to destroy. A related by-product source, outside
this candidate, is aromatic oxidation on a cobalt–manganese–bromide catalyst, where up to a third of
the bromine fed can leave as bromomethane at about 500–750 ppm in the vent gas, recoverable as
hydrogen bromide at above 95 % over a palladium or platinum catalyst with a hydrogen source (14, 15).

## Basis and boundary

As committed in `bromomethane-1` (its D-001 to D-003), restated here as the candidate's agreed
boundary, with what each variant would change:

| Item | Committed basis | Status |
|---|---|---|
| Functional unit | 1 kg of liquefied bromomethane at the plant gate | settled |
| Product | 99.99 wt-% bromomethane, water-free, liquid under pressure | calculated in the folder |
| Capacity | 0.5 t/h, 4 000 t/a | **ASSUMED**; this brief recommends 1.5 kt/a, itself **ASSUMED** and not sourced (**O-3**) |
| In | methanol (`methanol-1`); 48 wt-% hydrobromic acid (`hydrogen-bromide-1`); 98 wt-% sulfuric acid | settled |
| Out | liquid bromomethane; dilute acid water; spent sulfuric acid | settled |
| Outside | hydrogen bromide generation, storage and loading, utilities generation, the fumigant grade and every fumigant use — a product boundary; no claim that the grade is made on another plant | settled |
| Geography | not fixed | open |

| Variant | What moves across the boundary instead |
|---|---|
| B, vapour phase with a reducing gas | hydrogen (or SO₂) in; no sulfuric acid drier if the gas is dry |
| C, catalytic | a catalyst charge in and a spent catalyst out; no sulfuric acid drier claimed |
| D, in-situ | **bromine** in place of the acid, plus the reductant; a sulfuric acid or carbon monoxide effluent |
| E, co-production | the whole boundary belongs to the other plant; bromomethane is a co-product to allocate or destroy |

The reaction is unchanged in A, B and C: **CH₃OH + HBr → CH₃Br + H₂O**, 0.3375 kg of methanol and
0.8523 kg of hydrogen bromide per kg of product at full conversion, with 0.1898 kg of water made. The
side reaction is 2 CH₃OH → CH₃OCH₃ + H₂O in all three; (7) and (13) both show it is the one that
grows with temperature.

## Simulation basis: what is known and what is still missing

| Item | State |
|---|---|
| Components | CH₃Br, CH₃OH, HBr, H₂O, dimethyl ether, H₂SO₄ — all in `chemicals/chemicals.yaml` |
| Reactor conditions, route A | 120–123 °C, 43–46 wt-% HBr in the pot (2); `bromomethane-1` runs 121 °C |
| Reactor conditions, route C | 200–220 °C, LHSV 1.25–1.5, pressure unknown (7) |
| Conversion and selectivity | route A: product purity only (2); route B: four measured yields (3); route C: 99.5 % and 99–99.9 % at bench scale (7) |
| Kinetics | route A: 99 mol-% in about 30 min at HBr:methanol 3:1 and about 3 min at 10:1, 118 °C, batch (2). Route C: none |
| Property model | **the gap that does not close.** The aqueous HBr stages are a concentrated electrolyte that the pinned toolchain refuses (`cheme.process-sim-electrolyte`); `bromomethane-1` therefore carries its balance in a script and simulates only the compressor and condenser (its D-006, I-07) |
| Vapour pressure | contested: 345.6 to 380.6 kPa bubble pressure at 313.15 K across three models (`bromomethane-1` D-006, D-016, I-08) |
| Utilities | 2.84 kg of steam per kg of product in the folder, dominated by boiling off the feed and reaction water; no open figure to check it against (its D-010, I-06) |
| Benchmarks | two KPIs recorded `no_open_reference` in `benchmarks/chlorinated-organics.yaml`. **(3) and (5) now give thermal yield-based methanol figures** (0.363 to 0.457 kg/kg) and **(7) a catalytic bench one** (0.340 to 0.343 kg/kg), none of them a plant consumption, but no longer nothing (**O-1**) |

## Open points

1. **O-1** Settle the methanol yield of route A against the open range — 88–97 % on methanol consumed
   thermally (3, 5), 99–99.9 % over the bench catalyst (7) — before the benchmark KPIs stay
   `no_open_reference`. Folder item I-02.
2. **O-2** The catalytic variant: identify the heteropolyacid, the pressure and the space-velocity
   basis, and find a second source, before anything is sized on (7).
3. **O-3** Capacity. 4 000 t/a is 131 % of world feedstock use; 1.5 kt/a (**ASSUMED** here, inferred
   from the reported tonnage, with no open plant capacity to check it against) covers the library's
   own consumers. Owner input, folder item I-01.
4. **O-4** Ozone-depleting-substance accounting for vent, storage, loading and fugitive losses. The
   issue asks for it and `bromomethane-1` does not estimate it (its I-04). **Still the most important
   gap in the entry**, and the one a reader of an LCA would most likely misread as zero.
5. **O-5** Fate of the spent sulfuric acid from the drier (folder I-09); routes B and C may avoid the
   drier altogether, which would remove 0.183 kg/kg of acid from the inventory.
6. **O-6** Relink `feed:MEBR` in `methylmagnesium-bromide-1` and
   `methyltriphenylphosphonium-bromide-1` to `bromomethane-1`; both still say no library process makes
   it. Belongs to #157 and #133.
7. **O-7** Whether the candidate should carry a volume band at all, given that the published tonnage
   is for the feedstock grade only. Whether the fumigant grade is made on separate plants or as a
   separate grade off the same reactor is unsourced, and this brief assumes nothing about it.

## Next deliverable

**None for a new process folder.** The candidate is covered; the next bounded pieces of work are the
open points above, and they sit in `bromomethane-1`, #157 and #133 rather than here. If a variant case
is ever wanted, the first is **route B as a yield benchmark against route A on the same basis** —
cheap, because it needs no new flowsheet, only the folder's balance script re-run at the open yields
of (3). The catalytic variant (**O-2**) is a second case and needs sourcing first. Nothing in this
brief authorises a new process ID, a new coverage entry or 3D work.

## Sources

All read on 2026-12-30 unless noted. Facts and figures are restated or recalculated in our own form;
no text, table or figure is reproduced. Patent examples report what the applicant claims, mostly at
laboratory scale, are not a licence to operate, and patent status was not checked.

| ID | Source | What was read | Reuse |
|---|---|---|---|
| 1 | [UNEP/OzL.Pro.38/6 – UNEP/OzL.Pro/ImpCom/77/2 (28 August 2026), data reported under Articles 7 and 9](https://ozone.unep.org/system/files/documents/MOP-38-6_IMPCOM-77-2E.pdf) | Annex XIII (feedstock use by substance, 2010–2024), Annex XII and Table 12 (production of phased-out substances, 2024), Annex XIV (reporting parties), Annex I §C (the reporting formulas) | UN official document; figures cited, nothing reproduced |
| 2 | [EP 0 446 537 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0446537NWA1/document.html) and its US member [US 5 138 110 A](https://patents.google.com/patent/US5138110A/en), Bromine Compounds Ltd. | claims, description, Examples 1–2 and 13–18; the background's statement on by-product hydrogen bromide; claim 11 | published patents; facts cited |
| 3 | [US 2 244 629 A (1941), Manufacture of methyl bromide, Dow Chemical](https://patents.google.com/patent/US2244629A/en) | description, the four-run yield table, claims 4–5 | as 2; the text is OCR with gaps, noted where it affects a value |
| 4 | [US 2 717 911 A (1955), Degussa](https://patents.google.com/patent/US2717911A/en) | description, Examples 1–4, claims 4–8; the per-sulfur-atom productivities | as 2 |
| 5 | [US 2 173 133 A (1939), Dow Chemical](https://patents.google.com/patent/US2173133A/en) | description and claims 8 and 10: the stated stoichiometry, the water-to-acid window, yields on alcohol and on bromine | as 2; it gives no temperature, pressure or time |
| 6 | [DE 703 835 C (1941), I.G. Farbenindustrie](https://patents.google.com/patent/DE703835C/en) | the claim and Examples 1–4, in machine translation | as 2; a 1941 German text read in translation |
| 7 | [N. A. Alekar, C. S. Sajanikumari, T. Joseph, I. R. Unny, S. Gopinathan, C. Gopinathan, *Catalysis by heteropoly acids: a convenient route for the production of methyl chloride and methyl bromide*, Indian J. Chem. Technol. 7 (2000) 79–81](https://nopr.niscpr.res.in/handle/123456789/18945) | the full 3-page communication: catalyst preparation, reactor, the temperature series for methyl bromide, selectivities, the 500 h statement, and the internal inconsistency between its two methyl-chloride space-velocity tables | open access on NOPR under **CC BY-NC-ND 2.5 India**: the non-derivative term means nothing is adapted or reproduced here; only single facts and values are cited, as CLAUDE.md allows |
| 8 | [US 3 682 805 A (1972), Dow Chemical](https://patents.google.com/patent/US3682805A/en) | abstract, claim 7, Examples 5–12, and its account of the prior art including the sulfur sludge | as 2 |
| 9 | [US 5 446 212 A (1995), Great Lakes Chemical](https://patents.google.com/patent/US5446212A/en) | Examples 1–2 (the measured moles of bromomethane) and the peroxide chemistry; the plant examples quantify product quality only | as 2 |
| 10 | [US 5 059 726 A (1991), Tosoh](https://patents.google.com/patent/US5059726A/en) | Tables 1 and 5 and claims 1–4: bromomethane as mol-% of the hydrogen bromide freed against water content, temperature and loading | as 2 |
| 11 | [US 4 990 321 A (1991), Tosoh](https://patents.google.com/patent/US4990321A/en) | Example 1 and Comparative Example 1 (methanol and hydrogen bromide recovery, and the bromomethane the undiluted work-up makes), claims 1–2 | as 2 |
| 12 | [UNEP TEAP, May 2026 Progress Report, Volume 1](https://ozone.unep.org/system/files/documents/TEAP-May2026-Progress-Report-vol1.docx) | §4.2–4.4 (producing parties, production for quarantine use, the end of United States production) and Table 5.1 with its note 1 (the 2023 and 2024 feedstock figures) | the report states it carries no copyright and may be freely cited with acknowledgement |
| 13 | [US 5 183 797 A (1993), Dow Chemical](https://patents.google.com/patent/US5183797A/en) | claims and Examples 1–3: the zoned-alumina window and the 126-day reactor test, all with hydrogen chloride | as 2; no bromide example |
| 14 | [US 4 317 919 A (1982), ICI](https://patents.google.com/patent/US4317919A/en) | description and Examples 8, 10 and 13–15: vent-gas bromomethane and its recovery | as 2 |
| 15 | [US 4 356 159 A (1982), ICI](https://patents.google.com/patent/US4356159A/en) | Examples 1–10 and the operating window for catalytic destruction back to hydrogen bromide | as 2 |
| 16 | [Montreal Protocol, Article 1 §5 and §6](https://ozone.unep.org/treaties/montreal-protocol/articles/article-1-definitions); [Article 2H §6](https://ozone.unep.org/treaties/montreal-protocol/articles/article-2h-methyl-bromide); [Decision VII/30](https://ozone.unep.org/node/1153) | the definition of production net of feedstock, the quarantine and pre-shipment exclusion, and the feedstock import/export rules | UN official documents |
| 17 | [USGS, Mineral Commodity Summaries 2026, Bromine](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-bromine.pdf) | both pages: world bromine production 430 kt (2025, estimated) and the end-use text | US government work, public domain |

**Not read, and so not used.** The Ullmann's Encyclopedia article indexed through this issue is a
pointer only; `bromomethane-1` cites it for its own facts, and no number is taken from it here. The
EP 0 575 915 A1 zirconia route (body text not extractable), the Albemarle/Great Lakes TBBPA patent
family that search snippets put at 400–500 kg of bromomethane per t of TBBPA, US 6 489 525 B1 (image
only), DE 1 206 415 B and an Iraqi Journal of Chemical and Petroleum Engineering kinetics paper
(DOI 10.31699/ijcpe.2000.1.8, open access but behind a challenge) could not be opened, and nothing is
claimed about their contents. The UNEP data access centre, which alone holds the feedstock figures by
party, was returning server errors.

Issue review and Project acceptance remain pending, and calculation maturity is not assessed.
