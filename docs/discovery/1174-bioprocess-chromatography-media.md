---
stage: design-brief/v1
issue: 1174
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: bioprocess supplies
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Bioprocess chromatography media · Protein A affinity resin

[Issue #1174](https://github.com/ChemE-as-Code/process-library/issues/1174) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*

## Why the chapter is re-scoped to a product

The encyclopedia records behind this candidate describe chromatography as a **unit operation**,
not as a manufactured good, so there is no production route to source for the chapter title as it
stands (scope note in [#1174](https://github.com/ChemE-as-Code/process-library/issues/1174)).
The operation itself is already a core capability (`column:` steps, `cheme process columns`,
ChemE-as-Code/core#450, ADR 0083) and is exercised by `monoclonal-antibody-1`,
`cyanocobalamin-1` and `cocarboxylase-1`.

What the library is actually missing is the **medium** those columns are packed with: it is bought
in, it is the costliest consumable of the antibody process, and it has no inventory of its own.
This brief therefore scopes the candidate to a saleable **Protein A affinity chromatography
medium**. Closing the issue without a brief is not recommended; opening a process folder is not
recommended either until the gaps in *Open points* are closed.

## Product, route and scale

| Route | Demonstrated scale and limits |
| --- | --- |
| **Selected.** Cross-linked agarose beads by emulsion gelation in toluene, allyl/bromine activation, two cross-links, then bisepoxide activation and coupling of a recombinant Protein A ligand | Complete charge-by-charge examples at 0.1–1 L of gel [A, examples 1 and 3; B, §5.2]. [B] runs its 1 L coupling on a **named commercial base matrix** (epichlorohydrin-cross-linked agarose beads, Pharmacia Biotech). Plant scale, batch size and yields **OPEN**. |
| Porous polymethacrylate (glycidyl methacrylate) beads by suspension polymerisation, hydrolysed and functionalised | A route with worked examples exists, but the examples we located are in European patent texts, which carry no open reuse licence, so no numbers may be taken. Treated as a qualitative alternative only. |
| Ligand by **secreted** expression in a *Brevibacillus* host | About 2 g/L accumulated in the culture supernatant after 78 h at 30 °C on a 3 % glucose medium [C, example 6, col. 16]. Laboratory culture; working volume and plant recovery **OPEN**. |
| Ligand by **intracellular** expression in *E. coli* | Specific yield 148.3 ± 9.1 mg per g dry cell weight, purity > 90 % and protein recovery about 70 % after one anion-exchange step [D, §3.1 and §3.2]. Shake flask only: the paper gives no titre per litre of broth, so it cannot size a fermenter. |
| Membrane and monolith adsorbers | A different product with a different plant. Out of scope here. |

**Select the agarose route with a coupled recombinant Protein A ligand.** It is the only one for
which an openly licensed source gives both the bead recipe and a litre-scale coupling recipe, and
it is the chemistry the antibody process's consumable stands for.

**Grade.** Spherical cross-linked agarose beads sieved to 40–100 µm [A, example 1, col. 6] — a
*sieved cut*, not the size the emulsion itself makes (see *Bead size and the sieving yield*), with
Protein A carrying a C-terminal cysteine coupled through a 1,4-bis(2,3-epoxypropoxy)butane bridge
[B, §5.2]. The coupling experiment with the highest dynamic capacity gave a total capacity of
52.2 mg IgG and a breakthrough capacity of 31.3 mg IgG per mL of drained gel at c/c₀ = 1 %
[B, §5.4, col. 6]; the comparison table for that chemistry reports a substitution degree of
100 nmol per mL of gel and a total capacity of 35.2 mg IgG/mL [B, Table 1, col. 6]. Converting
the substitution degree to a ligand mass needs the ligand's molar mass, which [B] does not state,
so the **achieved** ligand density stays **OPEN**; only the charged amount is used below.

**Demand scale.** A 1,580 kg/a antibody plant consumes 2,613 L of Protein A medium a year at
$6,000/L and a replacement frequency of 60 cycles, 73 % of its consumables cost
[E, §2.5 and Table 5]. That is **1.65 L of medium per kg of antibody** (*calculated*,
2,613 / 1,580). The library's own `monoclonal-antibody-1` charges 0.684 kg of medium per kg of
antibody (*calculated*, 0.0290054 kg per kg of drug substance × 23.58), about 0.98 L at the
0.7 kg/L it assumes — the same order; the two differ in resin life (100 against 60 cycles) and
in the binding capacity each assumes.

**Deployment of the manufacturing route itself is unverified.** No producer, site, capacity or
plant-scale batch for making the medium was found in an openly licensed source.

## Functional unit and boundary

Deliver **1 L of drained, ligand-coupled medium**, sieved and packed. Packing in 20 vol % ethanol
is **ASSUMED** (the storage volume is **OPEN**; the comparable example in [F] ends its washes in buffered
saline with sodium azide, not in ethanol).

| | Limit |
| --- | --- |
| Start | Agarose, toluene, ethyl cellulose, the activating and cross-linking reagents (allyl glycidyl ether, epichlorohydrin, bromine water, the bisepoxide), caustic, sodium sulfate, borohydride, acetate and formate, acetic acid, thioglycerol, ethanol, buffer salts, process and wash water, and the ligand fermentation's medium, all delivered to the site |
| Inside | Dissolving and derivatising the agarose; emulsion gelation in toluene with an ethyl-cellulose emulsifier; solvent and water washing; bromination; the two cross-linking steps; sieving; bisepoxide activation; ligand coupling; blocking with thioglycerol; the buffer and water washes; and, as a sub-boundary, the **fermentation and recovery of the ligand** |
| Utilities | Steam or other heating for the 95 °C agarose solution, the 60 °C emulsion and the warm holds, cooling for the gelation, solvent recovery, agitation, pumping, and the fermenter's air, heating and cooling. Only the sensible heat of the holds is estimated here (*Screening energy*); solvent recovery, the wash temperature, agitation and the fermenter stay **OPEN** (see *Open points*) |
| End | 1 L of drained, ligand-coupled, sieved medium, packed (packing solution **ASSUMED**, above) |
| Out | Spent toluene phase; ethanol washes; alkaline sulfate-bearing liquors; the bromide-bearing liquor; buffer and water washes; spent fermentation broth and cell solids from the ligand sub-boundary — none of them treated inside the gate here (effluent treatment is **OPEN**) |
| Outside | Agarose manufacture from seaweed (no library entry, see *Library and LCI links*); manufacture of all purchased chemicals; column hardware, frits and packing of the column; the use phase (cycling, cleaning-in-place, buffer consumption, which belong to the consuming process); and disposal of the spent medium (already carried by `monoclonal-antibody-1` as an incineration route) |

**A note on the word "medium".** Throughout this brief *medium* without a qualifier means the
chromatography medium, the product. The ligand sub-boundary also consumes a **fermentation
medium** — the culture medium of [C], water with 3 wt % glucose — which is a different thing in a
different unit; it is always named as such below.

## Screening balance

All amounts are **per 1 L of finished medium**, except that the bead-stage table is per litre of
**unsieved** gel, which is a litre of product only if the sieve loses nothing (*Bead size and the
sieving yield*). The bead stage is scaled from [A], example 3 —
the only example whose chain of charges is complete and which prints a gel volume for a stated
agarose charge. Its chain is 355 mL of agarose gel from 28 g of agarose in 400 mL of water,
carried forward as 360 mL after allylation, 360 mL after bromination and 345 mL after the
first cross-link [A, cols. 6–7]. **ASSUMED** the gel leaves the second cross-link unchanged in
volume, so 345 mL of example 3 becomes **one litre of unsieved gel** and the scale
factor is *f* = 1000 / 345 = **2.899** (*calculated*). Example 1 of [A] is the patent's preferred
variant (the agarose is allylated *before* emulsification); it is not used here because it states
neither the gel volume obtained nor the bromine charge. Every bead-stage figure below is therefore
**per litre of unsieved gel** and is a **lower bound** per litre of saleable, sieved medium; the
next paragraph sets out by how much.

| Bead stage, per litre of unsieved gel | Calculation | Amount |
| --- | --- | ---: |
| Agarose | 28 g × *f* | 81.2 g |
| Dissolution water | 400 mL × *f* | 1.16 L |
| Toluene (continuous phase) | 470 mL × *f* | 1.36 L |
| Ethyl cellulose (emulsifier) | 35 g × *f* | 101 g |
| Allyl glycidyl ether | 25 mL × *f* | 72.5 mL |
| Epichlorohydrin | 34.5 mL × *f* | 100 mL |
| Caustic, as 45 wt % solution | (71 + 72 + 36.8) mL × *f* | 521 mL |
| Sodium sulfate | (33.5 + 18 + 156.4) g × *f* | 603 g |
| Sodium borohydride | (1.8 + 1.08 + 0.46) g × *f* | 9.68 g |
| Sodium acetate | 36 g × *f* | 104 g |
| Bromine water, strength not stated | 146 mL × *f* | 423 mL |
| Sodium formate | 0.5 g × *f* | 1.45 g |
| Acetic acid, as 60 wt % solution | 0.6 mL × *f* | 1.74 mL |
| Reaction water | (106.5 + 720 + 360 + 115) mL × *f* | 3.77 L |
| Ethanol, washing | 4 × 2 L × *f* | 23.2 L |
| Wash water | (8 + 6 + 2.16) L × *f* | 46.9 L |

The caustic and bromine charges cannot be converted to kilogrammes here: [A] prints a volume of
45 wt % solution and a volume of bromine water without its strength, and no open source for a
45 wt % caustic density was read. The caustic mass is therefore **OPEN**, and so is the net
bromine consumption. Two further washes ("until pH 7", "until pH 5–6") have no stated volume
and are **OPEN**, so the water figure is a lower bound for the stage as printed.

**Bead size and the sieving yield.** The grade above is a **sieved cut of 40–100 µm**; the
emulsion does not make it directly. The two examples of [A] size their beads differently, and the
brief uses one for the grade and the other for the charges:

| | How the size is set | What is sieved |
| --- | --- | --- |
| Example 1 (preferred variant, used for the **grade**) | The **maximal** particle size is held at 150 µm by the stirrer speed and extra emulsifier, checked under a microscope every 10 min [A, col. 5] | The finished gel is sieved to the stated interval of 40–100 µm [A, col. 6] |
| Example 3 (used for the **charges and the gel volume**) | After about 45 min of stirring an **average** particle size of 150 µm is obtained [A, col. 6] | The text says only that the gel is sieved and tested: no interval, and no yield, is printed [A, col. 7] |

An *average* of 150 µm and a *maximum* of 150 µm are not the same population: example 1 keeps
every bead at or below 150 µm, while example 3 centres its beads there, so a large part of
example 3's gel — how much depends on a spread the patent does not print — lies above the 100 µm
top of the grade and leaves as off-cut at the sieve. [A] prints no size distribution and no sieving
yield for either example, so the **sieving yield *Y* is OPEN**, and no figure here may be read as
a yield of sieved medium per litre of gel. Three consequences:

- The bead-stage table is **per litre of unsieved gel**. Per litre of saleable medium every bead-
  stage figure is divided by *Y*. At three **ASSUMED** illustrative yields (no source; shown to
  size the gap, not to bound it): *Y* = 1.0 → 81.2 g agarose and 51.8 L of water; *Y* = 0.5 →
  162 g and 104 L; *Y* = 0.25 → 325 g and 207 L (*calculated*, 81.2 / *Y* and 51.8 / *Y*).
- The **coupling stage is not affected**: [B] starts from one litre of an already-sieved
  commercial base matrix, so its charges are per litre of product whatever *Y* is.
- Running example 1's size control (maximum 150 µm) with example 3's charges would raise *Y*
  towards 1, but example 1 states neither a gel volume for its agarose charge nor a bromine
  charge, so it cannot carry the balance. Reconciling the two needs a source that prints a
  distribution and a cut yield together; until then the balance is a floor.

The coupling stage is taken from [B], §5.2, which already runs on **one litre** of drained gel,
so it needs no scaling. **ASSUMED** that activation, coupling and blocking leave the bed volume
unchanged, so 1 L of base gel gives 1 L of medium.

| Coupling stage, per functional unit | Source | Amount |
| --- | --- | ---: |
| Sodium hydroxide (activation) | [B], §5.2.1 | 55 g |
| Activation water | [B], §5.2.1 | 300 mL |
| 1,4-bis(2,3-epoxypropoxy)butane | [B], §5.2.1 | 390 mL |
| Recombinant Protein A ligand, charged | [B], §5.2.2 | 5.5 g |
| Sodium sulfate (coupling) | [B], §5.2.2 | 370 g |
| Thioglycerol (blocking) | [B], §5.2.3 | 100 mL |
| Wash water, before activation (filter funnel) | [B], §5.2.1 | **OPEN**, no volume printed |
| Wash water, after activation | [B], §5.2.1 | 15 L **ASSUMED unit** |
| Phosphate/EDTA buffer, before coupling | [B], §5.2.2 | 3 L (3 × 1 L) |
| Buffer carrying the dissolved ligand | [B], §5.2.2 | **OPEN**, no volume printed |
| Wash water, after coupling | [B], §5.2.2 | 3 L |
| Bicarbonate/NaCl/EDTA buffer, blocking solution | [B], §5.2.3 | 0.9 L |
| Tris and dilute acetic acid, three wash cycles | [B], §5.2.3 | 9 L (*calculated*, 3 cycles × 3 × 1 gel volume) |
| Wash water, final | [B], §5.2.3 | **OPEN**, no volume printed |

**How the washes are counted.** Water and buffer are kept apart, because a buffer carries salts
into the effluent that plain water does not: [B] washes with **water** before activation (volume
not printed), after activation (the 15 figure) and after coupling (3 L), and with **buffer**
before coupling (3 × 1 L of phosphate/EDTA), as the blocking solution (100 mL of thioglycerol
dissolved in 900 mL of bicarbonate buffer, so the buffer is 0.9 L, not 1.0 L) and in the three
closing cycles; the final wash is water again, with no volume.

**The closing cycles are read low.** [B, §5.2.3] prints three wash cycles, each of three times one gel volume, with
0.1 M Tris/0.15 M NaCl and with 0.05 M acetic acid. Read as three gel volumes **per cycle**
that is 9 L; read as three gel volumes of **each** of the two solutions per cycle it is 18 L. The
lower reading is carried in the table and the upper one in the totals as the alternative; the
split between the Tris buffer and the acid is not printed and stays **OPEN**. **Three washes in
this stage have no printed volume at all**, so the coupling-stage water is a lower bound in the
same sense as the bead stage.

The 15 figure reaches the text layer of [B] without its unit; litres are **ASSUMED**, because
the same column mishandles the litre symbol twice over — in the pre-coupling buffer wash it comes
through as a digit 1, in the post-coupling water wash correctly — so a dropped litre symbol after
the 15 is the reading that fits, and 15 mL would not wash a litre of gel. The run that gave the highest dynamic
capacity charged 7.1 mg of ligand per mL of gel rather than the 5.5 mg/mL of the worked example,
and comparable capacities were reached at 5–6 mg/mL [B, §5.4] — so 5.5 g per functional unit sits
at the bottom of the band the patent reports.

**Totals.** Sodium sulfate is the largest single reagent at 973 g per litre of medium
(*calculated*, 603 + 370). Water and buffer together come to about **83 L per litre of medium**:

| Aqueous stream | Bead stage | Coupling stage | Total |
| --- | ---: | ---: | ---: |
| Process and reaction water | 4.93 L (*calculated*, 1.16 dissolution + 3.77 reaction) | 0.3 L (activation) | 5.2 L |
| Wash water | 46.9 L | 18 L (*calculated*, 15 after activation + 3 after coupling) | 64.9 L |
| Buffers | none | 12.9 L (*calculated*, 3 phosphate + 0.9 blocking + 9 closing cycles) | 12.9 L |
| **Total** | **51.8 L** | **31.2 L** | **83.0 L** |

On the upper reading of the closing cycles (18 L rather than 9 L) the coupling stage is 40.2 L and
the total 92.0 L, so the whole span of the two readings is 83–92 L, all of it in the coupling
stage's buffer row. Beside the water go 23.2 L of ethanol and
1.36 L of toluene. The water of the 45 wt % caustic and of the bromine water is **not** counted,
because neither solution's water content can be fixed from [A] (see above). These are laboratory
wash ratios, not plant figures, and are expected to be high; the plant wash demand is **OPEN**.
Two bead-stage and three coupling-stage washes have no printed volume, and the bead-stage column
is per litre of *unsieved* gel (divide by the sieving yield *Y*), so 83 L is a floor in two
separate ways.

**Ligand sub-balance.** 5.5 g of ligand per functional unit, by the secreted route of [C]. **The
plant recovery is OPEN**: no source read states one. To show what it decides, two **illustrative
scenarios** — neither is a plant figure, and neither bounds one:

| Illustrative scenario (not a plant bound) | Broth per functional unit | Fermentation glucose per functional unit |
| --- | ---: | ---: |
| **Loss-free.** Every gramme present in the supernatant is recovered, at about 2 g/L [C, example 6] | 2.75 L (*calculated*) | 0.08 kg (*calculated*, 30 g/L × 2.75 L; 30 g/L from 3 wt % at an ASSUMED 1.0 kg/L medium density) |
| **Laboratory recovery.** The only recovery [C] prints: its three-column preparation yielded about 100 mg of single-band product from 1 L of supernatant [C, example 8], 5 % of what example 6 reports present (*calculated*) | 55 L (*calculated*) | 1.65 kg (*calculated*, 30 g/L × 55 L; same ASSUMED 1.0 kg/L density) |

The loss-free scenario is a 100 % recovery, which no plant achieves; the laboratory one is a
three-column analytical preparation that a plant would not run as it stands, and a purpose-built
recovery train could fall outside the pair in either direction (a lower titre would put it above,
and [C]'s example 8 is not optimised for yield). The two therefore frame the **factor of 20** that
the recovery is worth — the dominant uncertainty of this brief — rather than bracketing the
answer. At the fermentation medium's 3 wt % glucose [C, example 6] the glucose demand is the
column above; no value in it should be carried into an inventory. That column converts the
3 wt % to 30 g per litre of medium, which takes a medium density of **1.0 kg/L — ASSUMED**, for a
dilute aqueous salt-and-sugar medium; [C] states no density, and the broth volumes themselves rest
on the scenarios above, so the glucose figures are illustrative twice over. The
intracellular route of [D] cannot be used to size a fermenter at all, because it reports a yield
per gram of dry cells with no cell density. Fermenter utilities, fermentation medium components other
than glucose, lysis or clarification, and ligand losses on storage are all **OPEN**.

**Closure.** No independent closure is possible: not one of the sources states a step yield, a
coupling yield or the sieving yield, so the balance is a statement of charges, not of conversions.
The product's retained dry solids are **ASSUMED** to be the 81.2 g of agarose *that ends up in the
sieved cut* (the agarose charged is 81.2 / *Y* g, the difference leaving with the off-cut), its cross-linker
adducts (**OPEN**) and at most the 5.5 g of ligand charged — of the order of 0.09 kg per litre,
the rest water. A bulk density near 1.0 kg/L is therefore **ASSUMED** for a water-swollen gel,
about 1.4 times the 0.7 kg/L that `monoclonal-antibody-1` assumes (*calculated*, 1.0 / 0.7);
no open measurement of a drained medium's density or water content was read. Everything else
charged leaves in the toluene phase, the ethanol and water washes, the alkaline sulfate-bearing
liquors and the bromide-bearing liquor, each equal to its charge less what the gel retains, plus
the sieve off-cut.

## Screening energy

Nothing read states a plant energy figure, so this section **estimates** one from the temperatures
and hold times the two recipes print. It is a screening number for sizing the gap, not an
inventory: it counts only the sensible heat of charging the vessels to their stated temperatures.

**Method.** Each step's load is *m c*<sub>p</sub> Δ*T* on the charge of the *Screening balance*
above, per litre of medium, from an **ASSUMED** 20 °C feed. Water enthalpies and densities are
IAPWS-95 by `chemicals` 1.5.2 (module `iapws`; Wagner and Pruß 2002, not read here) [G]; the gel
and the aqueous reaction mixtures are **ASSUMED** to behave as water, which they are by more than
90 wt %; toluene density 848 kg/m³ and heat capacity 1.75 kJ/(kg·K) at 40 °C are `thermo` 0.6.1,
method `HEOS_FIT` (a fit to the REFPROP toluene equation of state, not read here) [G]. The
agarose (81.2 g), the ethyl cellulose (101 g) and the reagents are **ASSUMED** to add nothing: at
a polysaccharide heat capacity of about 1.5 kJ/(kg·K) the agarose would add some 9 kJ to step A,
under 3 % of it.

| Step | Charge heated | From → to | Heat, kJ |
| --- | --- | --- | ---: |
| A Dissolve the agarose, 2 h hold [A, col. 6] | 1.16 kg water | 20 → 95 °C | 364 |
| B Toluene phase with emulsifier [A, col. 6] | 1.16 kg toluene | 20 → 60 °C | 81 |
| D Allylation, 16 h at 30 °C [A, col. 6] | 1.34 kg | 20 → 30 °C | 56 |
| E Cross-link 1, 3 h then 16 h at 40 °C [A, cols. 6–7] | 2.08 kg | 20 → 40 °C | 174 |
| F Cross-link 2, 2 h then 16 h at 50 °C [A, col. 7] | 1.33 kg | 20 → 50 °C | 167 |
| G Activation, 2 h at 35 °C [B, §5.2.1] | 1.69 kg | 20 → 35 °C | 106 |
| H Coupling, 2 h at 37 °C [B, §5.2.2] | 2.00 kg | 20 → 37 °C | 142 |
| I Blocking, overnight at 37 °C [B, §5.2.3] | 2.00 kg | 20 → 37 °C | 142 |
| **Heating, total** | | | **1,230** |
| C Cool the emulsion in about 30 min [A, col. 6] | 2.31 kg (water + toluene) | 60 → 22 °C | −261 |

**On a boiler-heat basis** — the basis every steam term in this library is put on, so that loads
can be summed — 1,230 kJ is **0.51 kg of saturated steam at 6 bar absolute**: the enthalpy rise from 80 °C
feedwater to dry saturated steam at 158.8 °C is 2,421 kJ/kg (*calculated* from [G], 2,756.3 −
335.5), and 1,230 / 2,421 = 0.508. At an **ASSUMED** 85 % boiler efficiency that is **1.4 MJ of
fuel per litre of medium**, beside **0.26 MJ** of cooling duty.

**Why that figure is a floor, and what would dwarf it.**

| Term not in the table | Illustrative size per litre of medium | Why it is left out |
| --- | ---: | --- |
| Boil-up to recover the 23.2 L of ethanol and 1.36 L of toluene | 15.5 MJ ethanol + 0.4 MJ toluene (*calculated*, 23.2 L × 0.785 kg/L = 18.2 kg × 849.6 kJ/kg, and 1.36 L × 0.862 kg/L = 1.17 kg × 360.7 kJ/kg, at their normal boiling points, densities and latent heats from [G]) | An illustrative single-pass evaporation at the normal boiling point with **no reflux and no heat recovery**; a real column needs more. Whether the solvents are recovered at all is **OPEN** |
| Tempering any part of the 83 L of wash water | 3.5 MJ per 10 K (*calculated*, 83 kg × 4.18 kJ/(kg·K) × 10 K) | The washes are **ASSUMED** to run at ambient; [A] and [B] state no wash temperature |
| Agitation over the 76 h of holds the two recipes print (*calculated*, 2 + 0.75 + 0.5 + 16 + 3 + 16 + 2 + 16 + 2 + 2 + 16 = 76.25 h) | 0.14–0.69 MJ at an **ASSUMED** 0.2–1.0 kW/m³ in an **ASSUMED** 2.5 L working volume | No source read gives a specific power; the range is an illustration only, and 130 rpm [A, col. 5] cannot be converted to one |
| Vessel heat capacity, losses over the 76 h, the gelation enthalpy, drying, sieving, packing, and the ligand fermenter's air, heating and cooling | **OPEN** | Nothing read |

So the reaction heat proper is small — of the order of **1 MJ per litre** — and the energy of this
product is decided by the solvent recovery and the wash regime, neither of which any source read
fixes. The bead-stage rows (A, B, D, E and F: 842 kJ of the 1,230 kJ) are per litre of *unsieved* gel and
divide by the sieving yield *Y* in the same way as the mass figures; the coupling rows do not.

## Library and LCI links

**The LCI value this brief would create.** `processes/monoclonal-antibody-1/lca/mappings.yaml`
maps `consumable:protein-a-resin` to the generic `ion-exchange-resin` activity, whose own entry
(`lci/mappings.yaml`) is 1.0 kg of styrene per kg of resin and says in as many words that the
agarose bead and the ligand's fermentation are **not** counted. `consumable:polishing-resins`
uses the same activity.

**What exactly would be replaced.** One mapping line, in one file: the `use:` of
`consumable:protein-a-resin` in `processes/monoclonal-antibody-1/lca/mappings.yaml`, which would
point at this product's own dataset instead of the shared `ion-exchange-resin` proxy. What would
**not** change:

- the `ion-exchange-resin` activity in `lci/mappings.yaml` itself, which keeps its 1.0 kg of
  styrene and stays in place for its other consumers;
- `consumable:polishing-resins` in the same file, an ion-exchange medium and a different product
  (see the crosswalk with #1051), which keeps the proxy;
- the four other consumers of the activity (`cocarboxylase-1`, `cyanocobalamin-1`,
  `hydrogen-peroxide-1`, `co2-electrolysis-bpm-1`), none of which uses a Protein A medium;
- the disposal mappings, which are unaffected (`disposal:consumable.protein-a-resin` keeps its
  incineration route).

For that one line the per-litre charge list above — agarose, toluene, ethyl cellulose, allyl
glycidyl ether, epichlorohydrin, caustic, sodium sulfate, borohydride, bromine, the bisepoxide,
thioglycerol, ethanol, wash water, and the ligand's fermentation glucose — would stand in for the
proxy's single styrene term; a unit conversion comes with it, because the consumer charges the
medium in kilogrammes and this functional unit is a litre (see the density **ASSUMED** above).
**No file in `processes/` or `lci/` is edited by this brief.**

What would **stay** a gap: the plant's energy beyond the sensible heat of the holds (*Screening
energy*) — solvent recovery, the wash temperature, agitation, drying, sieving and packing; the
step and coupling yields, including the sieving yield *Y*; the wash volumes at plant scale; the agarose supply chain;
and the embodied burden of the polishing (ion-exchange) media, which are a different product and
keep the proxy until #1051 or a successor covers them.

| Stream or scope | Library connection |
| --- | --- |
| Agarose | **No entry.** No process, chemical or `lci/open` activity for agar or agarose; the seaweed extraction behind it is outside the library. The single largest gap for this product. |
| Epichlorohydrin, caustic, ethanol, toluene, acetic acid | `epichlorohydrin-1`, `chlor-alkali-1`, `ethanol-1`, `btx-1`, `acetic-acid-1`. |
| Bromine | `bromine-1`. The net consumption is **OPEN** (see above), so no amount can be linked yet. |
| Allyl glycidyl ether, bisepoxide, ethyl cellulose, borohydride, thioglycerol, sodium sulfate | No entries. Minor by mass except the sulfate (973 g/L), which has no library activity either. |
| Process and wash water | `demineralised-water-1`; water for injection is not needed for the medium itself. |
| Consumers of the `ion-exchange-resin` proxy | `monoclonal-antibody-1` (`consumable:protein-a-resin`, `consumable:polishing-resins`), `cocarboxylase-1`, `cyanocobalamin-1`, `hydrogen-peroxide-1`, `co2-electrolysis-bpm-1`. Only the first of those mappings would change (see *What exactly would be replaced*). |
| `penicillin-g-1` — not a consumer | Its **fermentation medium** (medium water and the medium steriliser, `process.yaml` D-005, D-010) is a culture medium, not a chromatography medium: the two share the word and nothing else. Penicillin G is recovered by solvent extraction and crystallisation, with no chromatography step and so no medium of this product's kind; it also has no `lca.yaml`. Nothing in it is affected. The fermentation medium it *does* charge is the analogue of this brief's ligand fermentation medium, not of its product. |
| Spent medium | Already routed by `monoclonal-antibody-1` to incineration at an ASSUMED 30 wt % carbon (ADR 0054). This brief does not change that. |

**Crosswalk with [#1051](1051-ion-exchange-resins.md).** That brief makes a **styrene–divinylbenzene
gel bead, sulfonated and converted to the sodium form**, for industrial water softening,
per litre of drained beads. This one makes a **polysaccharide bead carrying a protein ligand**
for bioprocess capture. Different backbone (suspension polymerisation of monomers versus emulsion
gelation of a dissolved biopolymer), different functionalisation (sulfonation versus bisepoxide
coupling of a fermented ligand) and a different plant. No like-for-like price pair was read — [E]
gives $6,000 per litre for a Protein A medium [E, §2.5], while no openly licensed price for a
water-softening resin was found — so no ratio between the two is claimed here. They overlap only
in that both would replace part of the same `ion-exchange-resin`
proxy, for different consumers; neither covers the other.

**Crosswalk with `coverage.yaml`.** There is no entry for chromatography media, adsorbents or
ion-exchange resins as products; the nearest entry is `monoclonal-antibody` (rank 144), which
*consumes* this medium. Adding an entry is a decision for the maintainers: the product is tiny by
mass, carries a large burden per kilogramme, and would be the library's first consumable-as-
product. No rank is claimed here.

## Open points

- **The ligand fermentation decides the answer.** Its glucose demand spans a factor of 20 on the
  recovery alone, and the two scenarios above are illustrations, not bounds: the plant figure may
  lie outside them. Find an openly licensed fed-batch run that states a titre per litre of broth,
  a working volume and an overall recovery for a Protein A ligand; until then no glucose figure
  for the ligand may be published, not even as a range. The candidate paper that matches this description exactly is CC BY-NC-ND and its
  numbers may not be used here.
- **No open cradle-to-gate inventory of chromatography resin was found.** Searches of Europe PMC
  and OpenAlex returned use-phase studies only; the published single-use and process-mass-intensity
  work on antibody manufacture is either closed or CC BY-NC-ND, and the one openly licensed
  bottom-up bill of materials for a drug-substance batch excludes pre-packed columns. Any embodied
  burden per litre stays an estimate until such an inventory exists.
- **Energy: estimated for the holds, open for everything that matters.** *Screening energy*
  above puts the sensible heat of the stated temperatures at about 1.2 MJ (0.51 kg of steam) and
  0.26 MJ of cooling per litre, from the recipes' own charges — no source read states a plant
  figure. The terms that decide the answer are not in it: solvent recovery (an illustrative
  single-pass boil-up of the ethanol alone is 15.5 MJ, twelve times the hold heat), the wash
  temperature (3.5 MJ per 10 K on 83 L), agitation over 76 h of holds, vessel losses, drying,
  sieving and packing. Measure or source those before any LCI is published, and treat the 1.2 MJ
  as a floor, not an estimate of the plant.
- **Solvent recovery.** 1.36 L of toluene and 23.2 L of ethanol per litre of medium are charged;
  what fraction is recovered and recycled is unstated and decides whether the solvent term is a
  consumption or a loss.
- **Achieved ligand density and coupling yield** are stated nowhere we read, only the charge and
  a substitution degree in nmol/mL without a molar mass. Both are needed before the ligand's
  fermentation can be sized honestly.
- **The sieving yield *Y* is open, and the bead stage scales with 1/*Y*.** [A]'s example 3 makes
  beads averaging 150 µm while the grade is the 40–100 µm cut, so a large part of that gel leaves
  as off-cut; no size distribution or cut yield is printed (see *Bead size and the sieving
  yield*). Find a source
  that prints a distribution with its cut yield, or a plant figure for agarose per litre of sold
  medium; until then the bead-stage charges, water and heat are floors, and the off-cut's fate
  (remelted, sold as a coarser grade, or waste) is itself **OPEN**.
- **Product definition.** Confirm bead size distribution, agarose concentration, pressure-flow
  behaviour, alkaline stability (the number of cleaning cycles the ligand survives) and the
  packing solution before treating the functional unit as a saleable grade.
- **Hazards: not assessed.** The route charges bromine water, epichlorohydrin, a bisepoxide and
  toluene, and runs long alkaline holds. No assessment of exposure, relief or waste classification
  was made here; nothing in this brief should be read as one.

## Source register

| Source | Licence and reuse limit |
| --- | --- |
| [A] [US 6,602,990 B1](https://patentimages.storage.googleapis.com/pdfs/US6602990.pdf), example 1 (cols. 5–6) and example 3 (cols. 6–7) | US patent text; usable for numbers. Charges, temperatures, washes and the gel volume of example 3 taken; nothing quoted. |
| [B] [US 6,399,750 B1](https://patentimages.storage.googleapis.com/pdfs/US6399750.pdf), §5.2.1–5.2.3 (col. 5), §5.4 and Table 1 (col. 6) | US patent text; usable for numbers. The 1 L activation, coupling and blocking charges and the capacity results. |
| [C] [US 8,597,908 B2](https://patentimages.storage.googleapis.com/pdfs/US8597908.pdf), examples 6 and 8 (col. 16) | US patent text; usable for numbers. Medium composition, culture time, supernatant concentration and the laboratory purification output. |
| [D] [Choudhury et al. (2022), *Fermentation* 8(4):150](https://doi.org/10.3390/fermentation8040150), §3.1 and §3.2 | CC BY 4.0 (stated on p. 1). Specific yields, purity and recovery; shake-flask scale, facts only. |
| [E] [Petrides et al. (2014), *Bioengineering* 1(4):154–187](https://doi.org/10.3390/bioengineering1040154), §2.5 and Table 5 | CC BY 4.0. Resin unit cost, replacement frequency, annual resin volume and plant output. Already `monoclonal-antibody-1`'s SRC-2. |
| [F] [US 7,833,723 B2](https://patentimages.storage.googleapis.com/pdfs/US7833723.pdf), example 6 (col. 15) | US patent text; usable for numbers. Cited here only for the final wash of an alternative coupling example. |
| [G] [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals) and [`thermo` 0.6.1](https://github.com/CalebBell/thermo) (Python, MIT licence). Values used: water enthalpy, density and heat capacity, and the steam and feedwater enthalpies, by the `iapws` module (IAPWS-95; Wagner and Pruß 2002, **not read here**); toluene density and heat capacity and the latent heats of ethanol and toluene at their boiling points by method `HEOS_FIT` (fitted to the REFPROP equations of state, **not read here**) | Open-source package queried; single values, facts only — not open data (ADR 0037). Each method was printed before its value was used. Used in *Screening energy* only. |
| [L] Library files: `processes/monoclonal-antibody-1/lca/{mappings.yaml,lca.yaml,inventory.csv}` and `lci/mappings.yaml` (`ion-exchange-resin`) | This repository, CC BY 4.0 / AGPL-3.0-or-later. Read only; not edited. |

Set aside, no values used: the European patent texts for the polymethacrylate bead route and for
alkali-stable ligand coupling (no open reuse licence established); vendor product pages and
vendor-published life-cycle material for chromatography resins; the CC BY-NC-ND process-mass-intensity
and single-use life-cycle papers on antibody manufacture; and closed-access papers on
Protein A expression.
