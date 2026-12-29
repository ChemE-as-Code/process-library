# Vaccine manufacture (inactivated poliovirus vaccine on Vero cells as the reference case)

[Issue #1611](https://github.com/ChemE-as-Code/process-library/issues/1611) ·
[Tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**P3 · Defined brief for review.** **No process ID is reserved.** There is no process folder, no
`coverage.yaml` entry, no `chemicals/chemicals.yaml` entry and no reserved slug for this
candidate. Calculation maturity and review are both **not assessed**. The brief is
**unreviewed**. Capacity, site and geography are **OPEN**.

Numbers in parentheses such as (1) point to the source register at the end, which states the
reuse basis of every source. Values without a source are marked **ASSUMED**; questions left open
are marked **OPEN**; arithmetic done here from sourced inputs is marked **calculated** and is a
screening figure, never a design value. The Ullmann chapter named in #1611 is a reading pointer:
**no value, table, figure or sentence of it is used or restated here.**

## Which of the two cases, and why

#1611 offers two candidate reference cases: **(a)** a bacterial toxoid and **(b)** an inactivated
viral vaccine propagated on a cell substrate or in eggs. **Take case (b), on a cell substrate,
and specifically inactivated poliovirus vaccine from Sabin strains (sIPV) grown on Vero cells on
microcarriers.** The other cases stay as named variants.

The reason is evidence, not preference. sIPV is the only vaccine route found for which an open,
CC BY source publishes a **complete per-step balance at manufacturing scale**, in antigen
units: bioreactor
volumes, microcarrier loading, harvest antigen titres, a per-unit-operation recovery table for
two batches of each of three serotypes, the inactivation conditions and the formulation ratios
(3, 4). Every other candidate examined fails on exactly the gap #1611 predicts.

| candidate route | dose and antigen content | per-step yields | plant-scale volumes | verdict |
|---|---|---|---|---|
| **sIPV on Vero microcarriers** | 40/8/32 D-antigen units per dose, WHO (1); sIPV levels in (3) | **yes, full table** (3) | **yes**, twin 350 L (3) | **reference case** |
| Egg-based inactivated influenza | ≥15 µg HA per strain per dose, WHO (6) | **none found** | 1–2 eggs per dose (9, 10) | named variant |
| Bacterial toxoid | — | **not sourced in this brief** | — | named variant, unscoped |
| Vero-cell rabies, Japanese encephalitis | — | none reached | none reached | not pursued |

The egg route is the better-known one and the one #1611 names first for case (b), but its open
record is a dose specification without a balance: the WHO recommendation fixes the antigen per
dose and the residual limits (6) and the open literature gives the egg-to-dose ratio (9, 10),
while **no step yield, no clarification or purification recovery and no egg-waste figure could be
sourced at all**. It cannot close. sIPV can, so sIPV is the case that earns a flowsheet.

**Explicitly out of scope for this brief**, as #1611 anticipates: whole-cell bacterial,
polysaccharide and conjugate, live attenuated viral, recombinant subunit, and the nucleic-acid
platforms. The last of these is already partly held by
[#1655](https://github.com/ChemE-as-Code/process-library/issues/1655)
(`docs/discovery/1655-oligonucleotides-mrna.md`).

## Boundary

**Start at the characterised cell bank and seed lot, and at the medium supply.** The boundary
opens at the battery limit with: one vial of the Vero working cell bank, the poliovirus working
seed lot of each serotype, growth medium and its serum, virus-culture medium, microcarriers,
process gases and sterile air, buffer salts, water for injection, the inactivating reagent and
the formulation excipients. It closes at the **released trivalent final bulk**, sterile filtered,
held at 2–8 °C, before filling.

The cell substrate itself is a sourced item and not a free input: WHO names the **Vero reference
cell bank 10-87** as suitable as a cell seed for generating a master cell bank, available to
manufacturers on application (1, A.3.2.1), and the open sIPV work used exactly that bank, derived
from ATCC CCL-81, with at most four passages in flasks before the bioreactors (5).

**In** the boundary: the pre-culture train, the twin production bioreactors, the sieve harvest,
normal-flow clarification, tangential-flow concentration, size-exclusion and ion-exchange
chromatography, the formaldehyde inactivation hold with its intermediate filtration, the
monovalent bulks, the trivalent blend and the final-bulk formulation.

**Out** of the boundary, each named as #1611 asks:

- **Fill and finish: OUT.** It is a separate plant with its own published cost model: PATH's
  open-access study takes IPV as its parenteral example at a **125 L batch filled at 0.5 mL per
  dose**, a 50 million dose-per-year dedicated line, overfill of at most **20 %** for
  a single-dose and **6 %** for a ten-dose vial, and a cost of goods sold from **$0.22 per dose**
  (ten-dose glass vial) to $0.60 (8). Those are the numbers a later entry would use if the
  boundary were ever extended; they are not in this one.
- **Cold chain: OUT.** But the duty it implies is recorded, because it is a product property and
  not a logistics choice: this product is stored and shipped at **2–8 °C and must not be frozen**
  (2, 7). It therefore needs **no deep refrigeration** — which removes the largest single
  cold-chain burden, the one an ultra-cold product carries, where ultra-cooling at −70 °C has
  been estimated to add about **0.1 kg CO₂-equivalent per dose** and a 600–700 L −80 °C freezer
  to draw **14–18 Wh per litre per day** (18). Deep refrigeration in this plant is confined to
  the cell-bank and seed-lot store, whose duty is **OPEN**.
- **Final-lot release testing: OUT** as a laboratory activity.
- **But the in-process inactivation tests are IN**, because they are not laboratory overhead:
  they set a reactor occupancy and a real product loss. WHO requires **two samples, each
  equivalent to at least 1500 human doses**, from every inactivated purified monovalent pool, one
  at the end of the hold and one no later than three quarters of the way through (1, A.4.5.2),
  plus at least **1500 human-dose equivalents of each trivalent bulk** (1, A.4.6.1). On the
  type-1 batch computed below that is a loss of about 0.09 %; on the **type-2 batch it is about
  1.8 %** — small, but a good illustration that in this process a fixed-size sample is a
  different thing for each serotype. (3) notes that its overall recovery column already contains
  the sampling losses.

**Not in the boundary and not in the library:** the generation of water for injection, purified
water and clean steam, counted as purchased utilities; medium and buffer make-up, which
[#1460](https://github.com/ChemE-as-Code/process-library/issues/1460) scopes; cell-line and
seed-lot development.

## Functional unit

**One million released human doses of trivalent final bulk**, 0.5 mL per single human dose, with
the batch reported alongside.

A dose basis is the right one here and a mass basis is not, which is the opposite of the choice
`docs/discovery/1613-recombinant-protein-microbial.md` makes for a recombinant protein. The
reason is that the product is specified, released and sold in **antigen units**, and the mass of
antigen is not measured at all — it is only bounded. But the bound is sourced and tight enough to
state the mass, which is what #1611 asks for:

| basis | value | how |
|---|---|---|
| D-antigen per dose, licensed wild-type IPV | **40, 8 and 32 DU** for types 1, 2 and 3 | WHO records vaccines so formulated as effective (1, A.4.7.2 and B.3) |
| D-antigen per dose, the sIPV middle level used below | **10, 16 and 32 DU**, total 58 DU | the middle of three clinical levels in (3) |
| protein per D-antigen unit, purified monovalent pool | **≤ 0.1 µg** | WHO purity limit (1, A.4.4.2.5), and the same figure is the sIPV release spec (3, Table 2) |
| **antigenic protein per dose** | **≤ 5.8 µg** | **calculated**: 58 DU × 0.1 µg/DU |
| **antigenic protein per million doses** | **≤ 5.8 g** | **calculated** |
| total protein per dose, final-lot limit | **≤ 10 µg** (WHO, 1, A.6.6); **≤ 20 µg/mL** = ≤ 10 µg/dose (sIPV spec, 3, Table 2) | the two agree |
| final-bulk volume per million doses | **500 L** | **calculated**: 10⁶ × 0.5 mL |

So **the product of a million doses is about six grams of protein dissolved in half a cubic metre
of buffer**, around 12 µg per mL. That single line is the whole engineering character of this
process, and it is why the balance has to be kept per dose: see "What the burden actually is"
below.

The wild-type and Sabin unit are **not interchangeable**. WHO's amendment to the IPV
recommendations introduces a separate **Sabin D-antigen unit (SDU)**, defined by the 1st WHO
International Standard for Sabin IPV, 17/160, at 100 SDU/mL for each type, and states that it is
independent of the DU used for wild-type IPV (2, A.1.3). The arithmetic below is carried out
entirely within the Sabin assay of (3) and (4) — titres, yields and dose levels all from the same
source and the same assay — and the 40/8/32 wild-type figure is quoted only as the licensed
reference point. **Do not convert between them.**

## The balance, calculated

**Batch = two 350 L (working volume) bioreactors in parallel, 700 L of virus culture** (3). One
serotype per campaign.

### Upstream, sourced

| item | value | source |
|---|---|---|
| cell substrate | Vero, WHO 10-87 bank, ex ATCC CCL-81, ≤4 flask passages before the bioreactors | (1, A.3.2.1), (5) |
| pre-culture train | thaw → **15 L fed-batch pre-culture** → trypsinisation → 2nd pre-culture by the recirculation method → inoculate the twin 350 L | (3) |
| microcarrier | **Cytodex 1 at 3 g/L** | (3, 4, 5) |
| inoculation density | **0.1 × 10⁶ cells/mL** | (3) |
| cell culture | EMEM + bovine serum, **37 °C, pH 7.2, DO 50 %** by headspace, glucose added when below 5 mM | (3) |
| growth | average growth rate **0.025 h⁻¹** to **1.1 × 10⁶ cells/mL in 4 days**, confluent on the carriers | (3) |
| medium exchange | serum medium exchanged for **M199**, serum free, before infection | (3) |
| virus culture | **MOI 0.01, 32.5 °C, pH 7.4, DO 25 %**; complete in **4 days** at >90 % cytopathic effect | (3) |
| harvest | through a **75 µm sieve**, to leave the microcarriers behind | (3) |
| **harvest D-antigen at 350 L scale** | **120, 25 and 56 DU/mL** for types 1, 2 and 3 | (4), citing (3) |

The temperature choice is a deliberate yield sacrifice and should be carried as such: at 5 L
scale, dropping the virus culture from 33.5 to 32.5 °C took the type-2 titre from 7.7 to
7.2 log₁₀ CCID₅₀/mL and the D-antigen from **25 ± 3 to 11 ± 5 DU/mL**, and 32.5 °C was chosen
anyway, to minimise the risk of revertants of the attenuated strain (3). A base case that
"optimises" this temperature would be optimising away the product's safety basis.

### Downstream, sourced per-step recovery

Train: normal-flow clarification → tangential-flow concentration **from about 700 L to 1 L** →
size exclusion (Sepharose CL-6B) → ion exchange (DEAE-Sephadex A50), both eluted in **20 mM
phosphate pH 7.0** → stabilisation with concentrated M199 and glycine to **5 g/L** →
**0.025 % formaldehyde for 13 days at 37 °C** with an intermediate 0.22 µm filtration at day 6–8
→ monovalent bulk at 2–8 °C (3).

D-antigen recovery, two batches of each serotype (3, Table 3):

| serotype | clarification | concentration | size exclusion | ion exchange | inactivation | **overall** |
|---|---|---|---|---|---|---|
| Sabin type 1 | 86 % / 89 % | 82 % / 73 % | 62 % / 67 % | 90 % / 107 % | 84 % / 85 % | **38 % / 41 %** |
| Sabin type 2 | 92 % / 96 % | 77 % / 54 % | 69 % / 51 % | **20 % / 35 %** | **50 % / 64 %** | **< 15 %** |
| Sabin type 3 | 91 % / 88 % | 75 % / 70 % | 75 % / 83 % | 87 % / 114 % | **36 % / 72 %** | **18 % / 24 %** |

Two recoveries above 100 % appear in the table, which is a reminder that these are
immunoassay recoveries and not mass closures. (3) also reports that the ion-exchange step is a
flow-through for types 1 and 3, collected at 99.5 % recovery, and that type 2 interacts with the
matrix; that host-cell protein after ion exchange is **below 0.3 µg/mL**, over 1000-fold removal,
and host-cell DNA below the 78.13 pg/mL detection limit; and that the virus is undetectable
**within 4 days** of a 13-day hold.

### Doses per batch and per million doses

**Calculated**, taking 40 % for type 1, 15 % for type 2 (the stated upper bound) and 21 % for
type 3 from the table above, at the middle sIPV dose level of 10-16-32 DU per single human dose
(3):

| | type 1 | type 2 | type 3 |
|---|---|---|---|
| D-antigen in the 700 L harvest | 84.0 × 10⁶ DU | 17.5 × 10⁶ DU | 39.2 × 10⁶ DU |
| overall downstream yield taken | 40 % | 15 % | 21 % |
| D-antigen in the monovalent bulk | 33.6 × 10⁶ DU | 2.63 × 10⁶ DU | 8.23 × 10⁶ DU |
| D-antigen per dose | 10 DU | 16 DU | 32 DU |
| **doses of that serotype per batch** | **3.36 × 10⁶** | **0.164 × 10⁶** | **0.257 × 10⁶** |
| **batches of 700 L per million trivalent doses** | **0.30** | **6.1** | **3.9** |

**Total 10.3 batches, that is about 7200 L of virus culture, per million trivalent doses.**

**The plant is a type-2 plant.** One batch makes twenty times more type-1 doses than type-2 doses,
so type 2 sets the bioreactor count, the campaign calendar and the medium bill, and types 1 and 3
are made in the gaps. The cause is cumulative and every term of it is in the sourced table: type
2 has the **lowest harvest titre** (25 against 120 DU/mL), by far the **worst ion-exchange
recovery** (20 and 35 % against 99.5 % for the others, because it binds the DEAE matrix instead
of flowing through), the **worst inactivation recovery** (50 and 64 %), and the **second-highest
dose requirement** (16 DU against 10 for type 1).

**And one additive moves it.** The animal-component-free development work reports that the base
case's type-2 overall downstream yield of **about 5 %** was caused by virus self-aggregation, and
that adding **L-arginine** to the chromatography elution buffers raised it to **about 40 %** — at
50–100 mM for size exclusion, giving an 80–100 % step yield, and 25–170 mM for anion exchange,
giving above 65 %, with enough overlap that one buffer serves both steps (5). On the arithmetic
above that is a factor of between three and eight on the number of type-2 batches, and therefore
on the size of the whole plant. **This is the single largest open decision in the brief.**

It also comes with a constraint that must not be dropped: **arginine inhibits the formaldehyde
inactivation**, so it has to be removed by a diafiltration step on a 100 kDa membrane before the
hold (5). An additive that multiplies recovery several-fold and must then be stripped out again
because it interferes with the safety-critical step is precisely the kind of coupling a flowsheet
is for.

### Consumables and excipients per million doses

**Calculated** from the sourced unit figures. Where the volume entering a step is not published,
the figure is a **lower bound** and is labelled so.

| item | per batch | **per million doses** | basis |
|---|---|---|---|
| virus culture volume | 700 L | **7200 L** | (3) and the batch count above |
| growth + virus medium | ≈ 1400 L | **≈ 14 400 L** | **ASSUMED** one full medium exchange and no wash volume; (3) states the exchange but not its volume |
| pre-culture medium | 15 L stated + 2nd pre-culture | **OPEN** | (3) gives the 15 L only |
| bovine serum | **OPEN** share of the growth medium | **OPEN** | (3) records that the medium is supplemented with serum, with no concentration |
| Cytodex 1 microcarriers | 2.1 kg | **21.6 kg** | 3 g/L × 700 L (3) |
| glycine stabiliser | ≥ 5 g | **≥ 52 g** | 5 g/L (3) on the ≈1 L after concentration |
| formaldehyde, inactivation | ≥ 0.25 g | **≥ 2.6 g** | 0.025 % w/v (3) on the ≈1 L after concentration; **lower bound**, the columns dilute |
| 20 mM phosphate elution buffer | **OPEN** | **OPEN** | (3) gives the buffer, not the column volumes |
| trivalent bulk at 60-96-192 DU/mL | — | **167 L** | **calculated** from (3); see the check below |
| dilution buffer (phosphate, phenoxyethanol, formaldehyde) | — | **333 L** | **calculated**: 500 − 167 L |
| 2-phenoxyethanol | — | **2.1–2.9 kg** | 31–42 mM in the final bulk (3, Table 2) × 138.17 g/mol × 500 L |
| residual formaldehyde in the final bulk | — | **10–36 g** | 0.7–2.4 mM plain (3, Table 2) × 30.03 g/mol × 500 L |
| aluminium, adjuvanted variant only | — | **130–180 g Al**, ≈ 290–400 g as AlOOH | 0.26–0.36 mg Al/mL release spec (3, Table 2); 1 mg Al ≡ 2.2 mg aluminium hydroxide adjuvant (12) |
| water for injection | **OPEN** | **OPEN** | no open source; see below |

Two checks that the arithmetic is self-consistent, and one cross-check against a licensed product:

- The trivalent bulk is blended at **60-96-192 DU/mL** (3), and the middle dose level of
  10-16-32 DU per 0.5 mL dose is **20-32-64 DU/mL**. The ratio is exactly **3** in all three
  serotypes, so the blend is diluted threefold into the final bulk, 167 L into 500 L. That is why
  the dilution-buffer line above can be stated at all.
- 167 L of trivalent bulk at 60 DU/mL carries 10.0 × 10⁶ DU of type 1, and a million doses at
  10 DU need 10 × 10⁶ DU. The two agree, as they must.
- **2-phenoxyethanol at 31–42 mM is 4.3–5.8 g/L.** A WHO-prequalified licensed IPV states
  **2.5 mg per 0.5 mL dose**, that is 5.0 g/L (7) — inside the range, at 36 mM. The same leaflet
  gives **12.5 µg of formaldehyde per dose**, 25 mg/L, that is 0.83 mM, inside the sIPV
  specification's 0.7–2.4 mM. **Two independent sources on two different products agree on both
  excipients**, which is the strongest confirmation in this brief that the formulation arithmetic
  is right.

## Cycle time is where the process is unusual

Not the mass. **The inactivation hold is 13 days at 37 °C** (1, 3) while the cell culture is
4 days and the virus culture is 4 days. WHO explains why it cannot simply be shortened: the hold
must exceed the time to reduce the live virus titre to undetectable by **a factor of at least 2**,
a second filtration must be made during the hold after the titre falls below detection but before
the first safety sample is drawn, inactivation must begin **no later than 72 h** after the
pre-inactivation 0.22 µm filtration and preferably within 24 h, and a consistency record of **at
least five consecutive lots** is needed (1, A.4.4.2.6 and A.4.5.1). The virus is in fact
undetectable within 4 days (3), so roughly nine of the thirteen days are the safety factor and
the test schedule, not the chemistry.

For a library entry this means the train's occupancy, not its throughput, is the thing to model,
and it is also the reason the entry would sit under
[ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md): a 13-day hold on a one-litre
pool is an item of equipment doing nothing measurable for nine days and it has to appear in the
recipe honestly.

## Utilities

| utility | what is sourced | quantity |
|---|---|---|
| **Clean steam** | required for sterilisation in place of the vessels, lines and gas filters | **OPEN** — no open source gives a consumption figure for a vaccine or biologics plant |
| **Chilled water** | the 37 °C cell culture, 32.5 °C virus culture and 37 °C inactivation hold all need trim control; monovalent and final bulks held at 2–8 °C | **OPEN** |
| **Deep refrigeration** | **not needed for the product** (2–8 °C, do not freeze; 2, 7); needed only for the cell-bank and seed-lot store | **OPEN** |
| **HVAC, containment envelope** | at least **20 air changes per hour** for an ISO 8 supporting room, significantly more for cleaner classes; critical-area airflow **0.45 m/s ± 20 %**; **at least 10–15 Pa** between rooms of different classification, with doors closed (11) | **OPEN** for the energy. The only open per-area figures found, **1710–10 200 kWh/m²/yr** of cleanroom electricity in California (13), are for ISO 4–5 semiconductor space at 100–480 air changes per hour and must **not** be carried over to an ISO 7/8 pharmaceutical envelope |
| **Water for injection and purified water** | WHO's monograph sets **endotoxin not more than 0.25 IU/mL** and allows production by distillation or a method shown equal or superior (14). The numeric conductivity and total-organic-carbon limits are pharmacopoeial and paywalled, so they are **not quoted here** | **OPEN** |
| **Freeze-drying** | **does not apply to this product** — it is a liquid at 2–8 °C. Named for the lyophilised vaccine classes only, where an openly licensed industrial cycle exists: freeze to −50 °C in 7 h, primary drying 28 h at 10 Pa with the shelf at −20 °C, secondary drying 9 h at 2 Pa and +10 °C, **condenser at −70 °C**, 6000 vials on each of 17 shelves, primary drying **67 %** of the operational cost (15) | not applicable |

## What the burden actually is, and why it cannot be stated per kilogramme

The honest answer is: **not known for this process, and the per-mass basis must not be used.**

The only openly licensed biologics plant model with both water and energy is a mammalian antibody
plant: at 28 kg of antibody a year it consumes **1.1 × 10⁶ kg of water and 1.3 × 10⁶ MJ a year**
in fed-batch mode, that is about **39 t of water and 46 GJ per kg of antibody**, and the paper's
central finding is structural — **the production of purified water and water for injection is
about 50 % of the plant's whole energy demand and liquid waste treatment another 20 %**, with the
production bioreactor about 90 % of the unit-operation energy (16). That is the same conclusion
`processes/monoclonal-antibody-1` and `docs/discovery/1613-recombinant-protein-microbial.md`
reach: the inventory is water, and the water is energy.

But transferring the *number* would be nonsense here. The antibody plant makes 2.05 kg of product
from 500 L of culture, about 0.24 L of culture per gram. This process, on the arithmetic above,
takes about **1240 L of culture per gram of antigenic protein** — five thousand times more — so a
"water per kg of product" figure would come out at the order of 10⁸ kg/kg and would tell a reader
nothing except that the basis is wrong. **The usable bases are per dose, per million doses and
per batch**, and on those the utility figures are OPEN. A later entry should report them that way
and should not publish a mass intensity at all.

## Wastes

| stream | per million doses | treatment |
|---|---|---|
| spent medium with lysed Vero cells, bovine serum and the microcarrier fines | **≈ 7200 L** of culture, **calculated** | the whole upstream stream carries live attenuated poliovirus until inactivation; it must be inactivated by a validated heat or chemical procedure before release (see containment below), then to `utility-wwtp` on a confirmed composition |
| microcarriers retained on the 75 µm sieve, with cell debris | **≈ 21.6 kg** of Cytodex 1, **calculated** | solid waste; a dextran bead, so in principle digestible, but no open source gives the route — **OPEN** |
| spent chromatography media | **OPEN** | Sepharose CL-6B and DEAE-Sephadex A50; lifetime not published. The one sourced membrane lifetime found is a **100 kDa regenerated-cellulose cassette cleanable with sodium hydroxide for up to 25 cycles** (5) |
| formaldehyde-bearing effluent | grams, **calculated** above | the mass is trivial; the hazard classification is not |
| spent buffers and the dilution buffer | **OPEN** | `utility-wwtp` |
| single-use plastics, filters and packaging | **not quantified** | see the closing section |

## Containment, as a plant-design input

This is the item that most distinguishes a vaccine plant from the library's other bioprocesses,
and it is also the one left most deliberately open here.

Poliovirus manufacture is governed by the WHO global action plan for poliovirus containment, and
by **WHO TRS 1016 Annex 4**, the guidelines for the safe production and quality control of
poliomyelitis vaccines, which requires compliance with that plan and its certification scheme and
states that any quality-control test using live poliovirus is to be done inside containment unless
the strains have been approved by WHO's Containment Advisory Group for handling outside it (17).

**The current edition of the action plan is the fourth, in force since 1 July 2022, replacing the
2015 third edition** — a fact taken from the eradication initiative's own containment pages and
**not** from a copy of either edition read for this brief. The specific safeguard list — whether a
dedicated effluent treatment plant
and HEPA filtration of exhaust air are required, the siting conditions, and the inactivation
requirement for waste that may contain live virus — **differs between the two editions and is
recorded here as OPEN.** It must be read from the current edition, by a person, before any layout
or air-handling work. Quoting the superseded edition's table would be worse than leaving the
question open, so it is left open.

What can be said from a source that was read, and what matters for the choice of reference case:
the entire purpose of the Sabin route in (3) is to lower the containment burden of IPV
manufacture after eradication — that is the paper's stated goal, and it is the reason the
attenuated route, not the wild-type one, is the base case here. (3) also records that its Sabin
clinical lots were made in a physically separated area inside an existing conventional-IPV GMP
plant, and that the **master and working seed lots** — not the harvests — carried the genetic
stability tests: the monkey neurovirulence test, RCT40 and MAPREC, to WHO's oral-polio-vaccine
requirements, with only the working seed lots taken through neurovirulence because global test
capacity is limited and the working seed is the worst case for the master (3). Those are release
tests with no analogue anywhere else in the library, and the risk they police is what holds the
virus-culture temperature at 32.5 °C.

## The named variants

**Egg-based inactivated influenza vaccine.** The closest thing to a second reference case, and
well enough sourced to specify but not to balance.

- Dose: **at least 15 µg of haemagglutinin of each strain per human dose**, measured by single
  radial immunodiffusion (6, A.5.3), which is 45 µg for a trivalent and 60 µg for a quadrivalent
  0.5 mL dose. Adjuvanted pandemic formulations have shown an adequate response at **3.75 or
  7.5 µg** (19).
- Eggs: the open literature puts the yield at **one dose per one to two eggs** (9, 10).
- Inactivation: where formalin (40 % formaldehyde) or β-propiolactone is the inactivating agent,
  WHO holds its concentration to **0.1 % by volume at most, at every point of the hold**; for an
  egg-derived vaccine the process must also be shown capable of inactivating avian leukosis
  viruses and mycoplasmas, with those and avian adenovirus named as model agents (6, A.3.3.2).
  Eggs come from **closed, specific-pathogen-free flocks** monitored for a named list of agents
  (6, A.3.1.1).
- Residuals: **ovalbumin not more than 5 µg per dose**, with below 1 µg attainable (6, A.3.5.4);
  **total protein not more than six times the haemagglutinin content**, and in any case not more
  than 100 µg per strain and 300 µg per dose, or 40 and 120 µg for a subunit vaccine (6,
  A.3.5.3).
- Capacity: WHO's surveys put seasonal capacity at **1.48 billion doses** in 2019 and **1.53
  billion** in 2023, with embryonated eggs carrying **84.5 %** and then **88.8 %** of it, across
  about 40 bulk facilities in 18 to 19 countries and **none in a low-income country** (19, 20).
- **Why it is not the reference case**: no step yield, no purification recovery, and no
  egg-waste quantity could be sourced. The egg-waste stream — shell, embryo and the residue after
  8 to 10 mL of allantoic fluid is drawn — would have to be computed from a whole-egg mass and
  marked ASSUMED throughout, which is exactly what a brief is supposed to avoid.

**A bacterial toxoid.** #1611's case (a). **Not sourced in this brief.** Named as a variant with
its structure only, from #1611's own scope note: culture of a toxigenic strain, a cell-free
filtrate, chemical detoxification, purification, and adsorption on an aluminium-salt adjuvant.
The governing WHO recommendations for diphtheria and tetanus vaccines exist in the Technical
Report Series but **their number, annex and contents were not established here and must not be
guessed**; the potency, the flocculation-unit limit per dose, the specific purity and the
aluminium limit are all **OPEN**. Scoping it is a separate task. The one figure that does carry
across is WHO's aluminium ceiling, which the IPV recommendation states as **not more than 1.25 mg
of aluminium per single human dose** (1, A.4.7.4 and A.6.11) and which US regulation sets at
0.85 mg by assay or 1.14 mg by calculation, raisable to 1.25 mg on data, with licensed products
typically at 0.2 to 0.8 mg (12).

**Higher-cell-density upstream.** Four cultivation modes are published for this exact system at
small scale, with their harvest antigen titres (4, Tables 1 and 2):

| mode | cells/mL at infection | culture days | type 1 | type 2 | type 3 (DU/mL) |
|---|---|---|---|---|---|
| batch | 1.02 ± 0.07 × 10⁶ | 4 | 175 | 44 | 78 ± 6 |
| semi-batch | 1.75 ± 0.32 × 10⁶ | 6 | 356 | 72 | 137 |
| perfusion | 2.72 ± 0.10 × 10⁶ | 7 | 320 | 65 | 115 |
| recirculation | 5.01 ± 0.40 × 10⁶ | 4 | 508 | 115 | 185 |

The antigen-per-cell yield is a factor of two **lower** in perfusion and recirculation, so the
gain is volumetric and not metabolic (4). Note also that these are small-scale figures in a
serum-free medium, that the virus cultures in that work were run on spent medium, and that the
type-2 titre of 44 DU/mL in batch mode is already nearly twice the 25 DU/mL of the 350 L
manufacturing runs — part of which is the medium, since the animal-component-free combination
alone took type 2 from **25 to 48 DU/mL** (5). Any of these would change the plant's size
substantially and none has been demonstrated at 350 L.

**Animal-component-free.** Replace the serum growth medium with VP-SFM, porcine trypsin with a
non-animal detachment reagent, and the trypsin-based membrane cleaning with sodium hydroxide (5).
It removes the bovine-serum-albumin release test and its 50 ng per dose limit (1, A.6.6), the
bovine-serum sourcing controls, and the risk line that goes with them. It is probably where a
base case should start.

**Adjuvanted.** Sterile **aluminium hydroxide gel added directly to the final bulk and mixed for
10 minutes before the pH is set**, to a release range of **0.26–0.36 mg Al/mL**, with free
D-antigen below 1 % — that is, at least 99 % of the antigen adsorbed (3, Table 2). The adjuvanted
clinical formulations were made at **two-fold lower D-antigen levels** than the plain ones, at
2.5-4-8, 5-8-16 and 10-16-32 DU per dose against 5-8-16, 10-16-32 and 20-32-64 (3). If a halved
antigen level survives the clinic it halves the batch count, which makes the adjuvant the
second-largest lever in this brief after the arginine question — but **(3) formulated both for
testing and does not establish that the halved levels are equivalent**, so the lever is a
hypothesis, not a result.

## Overlap with the library

`coverage.yaml` has **no entry** for a vaccine of any kind, for poliovirus vaccine, or for any
member of the `biopharmaceuticals` family other than `monoclonal-antibody` (rank 144, covered by
`monoclonal-antibody-1` at tier 2). `chemicals/chemicals.yaml` has no vaccine, no antigen and no
generic biologic slug. No process folder covers this route. **No overlap, and no child issue is
proposed.**

Already in the library and reusable as feeds or utilities: `formaldehyde-1` and
`paraformaldehyde-1`, `glycine-1`, `chlor-alkali-1` for the sodium hydroxide of the cleaning and
sanitisation, `demineralised-water-1` and `water-softening-1` upstream of the pharmaceutical
water plant, `utility-chiller`, `utility-ice-water`, `utility-steam-ng-boiler`, `utility-wwtp`.
In `chemicals/chemicals.yaml`: `formaldehyde`, `glycine`, `glucose`, `sodium-chloride`,
`sucrose`, `polysorbate-80`, `aluminium-hydroxide`. **Not in the library at all**:
2-phenoxyethanol, L-arginine, dextran microcarriers, chromatography media of any kind, cell
culture media and their amino acids, bovine serum, water for injection as a produced utility, and
clean steam — the same list `docs/discovery/1613-recombinant-protein-microbial.md` ends on,
which is itself an argument for scoping the media and buffer block once rather than three times
(#1460).

Bioprocess precedents whose conventions this candidate would follow: `monoclonal-antibody-1`
(below), `penicillin-g-1` and `cyanocobalamin-1` for aerobic culture checked against core's
fermenter model, and the briefs `docs/discovery/1460-bioprocess-medium-cip-sip.md`,
`docs/discovery/1613-recombinant-protein-microbial.md` and
`docs/discovery/1655-oligonucleotides-mrna.md`.

Related issues as recorded in #1611: #1178, #1460, #1297, #572, #849, #838, #174, #306.

## Beside `processes/monoclonal-antibody-1`

| | monoclonal antibody (entry exists) | this candidate |
|---|---|---|
| host and format | CHO fed batch, 500 L, single-use, secreted into the supernatant | Vero on microcarriers, twin 350 L, stainless and cleaned, virus released by lysing the cells |
| the product is | a 150 kDa protein, assayed by mass | a virus particle, assayed by an **antigen unit** — mass only bounded, never measured |
| titre | 6.6 g/L, sourced | **25 to 120 DU/mL**, sourced (3, 4); 0.1 µg protein per DU at most (1) |
| product per batch | 2.05 kg | **≤ 6 g per million doses**, calculated above |
| capture | Protein A affinity, 15 g/L | **no affinity step exists** — size exclusion then ion exchange, and in one serotype the ion exchanger binds the product it is meant to pass |
| overall yield | 62.0 %, sourced | **38–41 % (type 1), < 15 % (type 2), 18–24 % (type 3)**, sourced (3) |
| viral safety | clearance of adventitious virus: low pH plus a 20 nm filter | the opposite problem — **the product is the virus**, and the critical quality event is the completeness of its inactivation (1, A.4.5) |
| the longest step | 14 d fed batch | **13 d inactivation hold** on about 1 L |
| storage | frozen | **2–8 °C, must not be frozen** (2, 7) |
| campaign | one product, 60 batches a year | **three serotypes in separate campaigns**, in a ratio of about 0.3 : 6.1 : 3.9 |
| water per kg of product | 3082 kg | **do not state it on this basis** — see above |

**Reusable as they stand**: the dedicated-train batch recipe of ADR 0035; the chromatography step
as a component separator carrying a sourced step yield; the ultrafiltration and diafiltration
step as a component separator with a water share and a concentration factor; the averaged-buffer
convention and its known loss (which salt sits in which step's waste); and the LCI habit of
recording an unmapped feed as a gap with the activity it should connect to, never as zero.

**Different, and needing new decisions**: an **antigen-unit basis** that cannot be
element-balanced, added across steps or mapped to an LCI flow, and that has to be carried
alongside a bounded mass; **three parallel product grades** with different yields sharing one
train; a **13-day hold whose duration is set by a test schedule**, not by kinetics; and a
containment envelope that is a regulated plant feature rather than a design choice.

## Weakest numbers

1. **The whole plant size rides on type 2's "< 15 %"** — a censored value, reported twice as a
   bound rather than a number (3), against which the same group later reports about 5 % for the
   base case and about 40 % with arginine (5). The spread on the single most load-bearing figure
   in the brief is a factor of eight.
2. **The 350 L harvest titres of 120, 25 and 56 DU/mL are reported at second hand**: they appear
   in the 2014 paper's discussion, citing the 2013 paper, which does not print them itself (3, 4).
   They are the right numbers from the right group about the right campaign, and they are still a
   secondary citation.
3. **The medium volume is ASSUMED**, at one full exchange with no wash. (3) states that the
   exchange happens and nothing about its volume. Everything in the feed column scales on it.
4. **The buffer and water figures do not exist.** No column volume, no cycle count, no buffer
   volume and no water-for-injection quantity is published for this process by anyone. The brief
   therefore cannot state the one thing that dominates a biologics plant's burden (16).
5. **D-antigen recoveries above 100 % appear in the source table** (3), so the per-step figures
   are assay recoveries, not mass closures, and a flowsheet built on them will not close on mass
   without a stated convention for the discrepancy.
6. **The Sabin and wild-type antigen units are not interchangeable** (2), so the arithmetic here
   and the licensed 40/8/32 specification live in different currencies and must not be mixed.
7. **The containment safeguards are OPEN** because the governing edition changed in 2022 and the
   current text was not read here.

## Open questions for the reviewer

1. **Arginine or not** — the base case is a 5 % or a 40 % type-2 yield, and therefore a plant
   between one and eight times a given size. With it comes the diafiltration step needed to
   remove it before inactivation (5).
2. **Plain or adjuvanted** — (3) formulates the adjuvanted product at half the D-antigen level,
   which would halve the batch count, but does not show the halved level to be equivalent.
3. **Serum-containing or animal-component-free** upstream, which changes the type-2 harvest titre
   from 25 to 48 DU/mL and removes the bovine-serum-albumin control (5).
4. **Batch, semi-batch, perfusion or recirculation** upstream (4), none of it demonstrated at
   350 L.
5. **Capacity and campaign**: doses a year, the serotype campaign order, and whether the three
   serotypes share one downstream train or have their own, given that type 2 needs a different
   ion-exchange medium from types 1 and 3 (5).
6. **Site and geography**, which decide the grid factor and therefore most of the result once the
   utilities are known.
7. **The current containment edition's safeguards**, which a person has to read.

## What this brief does not close, honestly

- **The mass balance does not close**, and cannot on this evidence. The product's mass is a
  bound, not a measurement; two per-step recoveries exceed 100 %; the harvest's non-product mass
  (cell debris, serum protein, spent medium solutes) is nowhere quantified. What this brief
  establishes is the **antigen balance** from harvest to dose, which is a different and weaker
  thing, and the volume balance of the formulation, which does close and was checked twice.
- **The water and energy balance does not exist.** Not one figure for water for injection, clean
  steam, chilled water or HVAC energy for a vaccine plant was found in any openly licensed
  source. The structural finding of (16) — water production about half the energy, waste
  treatment a fifth — is the only thing carried forward, and it comes from an antibody plant.
- **The GMP-driven consumables are not quantified.** Single-use bags and tubing, depth and
  sterilising filters, chromatography media and their replacement, cleaning and sanitisation
  solutions and the water that rinses them: none is costed here. The only open-ish figures found
  are from an antibody plant and a trade publication — of the order of several hundred kilogrammes
  of plastic per batch for a 2000 L single-use process, with packaging about a third of the waste
  (21) — and they are recorded as an order of magnitude for a different process, not adopted.
  `monoclonal-antibody-1` carries its single-use consumables per batch in `lca/lca.yaml`; this
  entry would have to do the same from vessel volumes, marked ASSUMED, and #1460 owns the
  cleaning block.
- **The cleaning and sterilisation masses do not exist in any open source**, which is the same
  gap `docs/discovery/1613-recombinant-protein-microbial.md` records.

## Next deliverable

A **block flow diagram with an antigen-and-volume inventory sketch** on the boundary and
functional unit above: the pre-culture train, the twin 350 L bioreactors, the sieve harvest,
clarification, concentration, the two columns, the inactivation hold, the monovalent bulks, the
trivalent blend and the final bulk, with the per-step recoveries of (3) carried through to one
million doses for all three serotypes, and the buffer, water-for-injection and waste lines named
with their OPEN flags visible. **Not a balanced PFD**: questions 1 to 3 above have to be settled
by a person first, and the water and energy lines do not exist to be balanced. No 3D work, no
plant approval, no `coverage.yaml` entry and no reserved ID until the brief is accepted.

## Source register

All links accessed 2026-12-28. Facts are restated in our own words; **nothing is copied**. Where
a source's licence does not allow reuse in this library, that is stated and only the fact and the
citation are taken.

**Openly licensed, values used**

1. World Health Organization, [*Recommendations to assure the quality, safety and efficacy of
   poliomyelitis vaccines (inactivated)*, TRS No. 993, Annex 3](https://cdn.who.int/media/docs/default-source/biologicals/vaccine-standardization/poliomyelitis/annex3_ipv_recommendations_eng.pdf),
   2015, pp. 89–168. **Read in full.** Sections used: A.3.2.1 (the WHO Vero 10-87 reference cell
   bank, p. 106); A.4.4.1 (the clarify–concentrate–gel-filtration–ion-exchange train);
   A.4.4.2.1 (residual cellular DNA below 10 ng per dose, below 100 pg in some countries);
   A.4.4.2.5 (not more than 0.1 µg of protein per D-antigen unit in the purified monovalent pool);
   A.4.4.2.6 (0.22 µm filtration before inactivation, inactivation within 72 h and preferably
   24 h); A.4.5.1 (formaldehyde as the historical method, the hold exceeding the time to
   undetectable titre by a factor of at least 2, the second filtration during the hold, five
   consecutive consistency lots); A.4.5.2 (two samples of at least 1500 human-dose equivalents,
   p. 116); A.4.6.1 (at least 1500 human-dose equivalents of the trivalent bulk); A.4.7.2 and B.3
   (40, 8 and 32 D-antigen units per human dose); A.4.7.4 and A.6.11 (aluminium not more than
   1.25 mg per single human dose, p. 121); A.6.6 (protein not more than 10 µg per human dose,
   bovine serum albumin not more than 50 ng per dose, p. 123); A.6.8 (endotoxin limits set by the
   national regulatory authority, with no WHO number). © World Health Organization; facts citable
   with attribution, **no text or table reproduced**.
2. World Health Organization, [*…(inactivated): amendment to Annex 3 of TRS No. 993*, TRS No.
   1024, Annex 3](https://cdn.who.int/media/docs/default-source/biologicals/vaccine-standardization/poliomyelitis/annex_3_polio_vaccines_trs_1024.pdf),
   2020. Section A.1.3: the 1st WHO International Standard for Sabin IPV, 17/160, the Sabin
   D-antigen unit and its independence from the wild-type D-antigen unit. © World Health
   Organization; facts only.
3. Y. E. Thomassen, A. G. van 't Oever, M. G. C. T. van Oijen, R. H. Wijffels, L. A. van der Pol
   and W. A. M. Bakker, *Next generation inactivated polio vaccine manufacturing to support
   post polio-eradication biosafety goals*, PLoS ONE 8(12):e83374, 2013,
   [doi:10.1371/journal.pone.0083374](https://doi.org/10.1371/journal.pone.0083374). **Read in
   full, including Tables 2 and 3, from the Europe PMC full text.** The reference case: the
   pre-culture train and twin 350 L bioreactors, Cytodex 1 at 3 g/L, inoculation and growth,
   37 °C/pH 7.2/DO 50 % cell culture and 32.5 °C/pH 7.4/DO 25 % virus culture at MOI 0.01, the
   75 µm sieve harvest, the temperature-versus-yield result, the 700 L to 1 L concentration, the
   two columns and their buffer, the glycine stabilisation, the 0.025 % formaldehyde 13-day hold
   at 37 °C with the day 6–8 filtration, the host-cell protein and DNA clearance, the whole
   per-step recovery table, the 60-96-192 DU/mL trivalent blend, the three dose levels, the
   aluminium release range and free-D-antigen limit, and the full release specification of Table
   2. **CC BY 4.0.**
4. Y. E. Thomassen, G. van Eikenhorst, L. A. van der Pol and W. A. M. Bakker, *Improved
   poliovirus d-antigen yields by application of different Vero cell cultivation methods*,
   Vaccine 32(24):2782–2788, 2014,
   [doi:10.1016/j.vaccine.2014.02.022](https://doi.org/10.1016/j.vaccine.2014.02.022). **Read in
   full, including Tables 1 and 2.** The four cultivation modes with their cell densities, culture
   times and harvest antigen titres; the halved antigen-per-cell yield in perfusion and
   recirculation; and the statement of the 350 L harvest titres of 120, 25 and 56 DU/mL, cited
   there to source (3). **CC BY 3.0.**
5. D. A. Suarez-Zuluaga, L. A. van der Pol, A. G. van 't Oever, W. A. M. Bakker and
   Y. E. Thomassen, *Development of an animal component free production process for Sabin
   inactivated polio vaccine*, Vaccine: X 12:100223, 2022,
   [doi:10.1016/j.jvacx.2022.100223](https://doi.org/10.1016/j.jvacx.2022.100223). **Read in
   full.** The L-arginine finding (overall downstream yield from about 5 % to about 40 %, 50–100 mM
   for size exclusion at 80–100 % step yield, 25–170 mM for anion exchange above 65 %, one shared
   elution buffer) and its consequence (arginine inhibits formaldehyde inactivation, so a 100 kDa
   diafiltration is needed before the hold); the animal-component-free medium change and the
   type-2 harvest titre moving from 25 to 48 DU/mL; the Vero 10-87 origin and the four-passage
   limit; the 100 kDa regenerated-cellulose membrane cleanable with sodium hydroxide for up to 25
   cycles; the 0.9 NTU clarified-harvest limit and the 325 ± 25 concentration factor; and the
   DoE robustness result of above 49 % after anion exchange. **CC BY 4.0.**
6. World Health Organization, [*Recommendations for the production and control of influenza
   vaccine (inactivated)*, TRS No. 927, Annex 3](https://cdn.who.int/media/docs/default-source/biologicals/vaccine-quality/recommendations-for-the-production-and-control-of-influenza-vaccine-\(inactivated\)b0ed4c58-8154-496d-bf91-624734826500.pdf),
   2005, 36 pp. **Read in full.** Sections used: A.3.1.1 (closed specific-pathogen-free flocks and
   the monitored agent list); A.3.3.2 (formalin or β-propiolactone not exceeding 0.1 % by volume
   at any time, the avian leukosis and mycoplasma inactivation requirement and the model agents);
   A.3.5.3 (total protein not more than six times the haemagglutinin content, and not more than
   100 µg per strain and 300 µg per dose, or 40 and 120 µg for a subunit vaccine); A.3.5.4
   (ovalbumin not more than 5 µg per human dose, below 1 µg attainable); A.5.3 (at least 15 µg of
   haemagglutinin of each strain per human dose). © World Health Organization; facts only. The
   premise in #1611's planning comment that a later TRS annex governs seasonal inactivated
   influenza vaccine did not survive checking: TRS 1016 Annex 3 covers pandemic influenza
   vaccines, and this 2005 annex is the one that carries the numbers above.
7. World Health Organization Prequalification, [IPV Bilthoven product information,
   FVP-P-230/283/464](https://extranet.who.int/prequal/sites/default/files/vwa_vaccine/FVP-P-230_283_464_IPV_Bilthoven_PI_2025.pdf),
   2025. **Read.** 40, 8 and 32 D-antigen units, 2-phenoxyethanol 2.5 mg and formaldehyde 12.5 µg
   per 0.5 mL dose, medium 199, storage at 2–8 °C and do not freeze. Used here only as the
   independent cross-check on the excipient arithmetic. WHO-hosted label text; facts only.
8. C. Rodriguez-Hernandez and others (PATH), *Cost of goods sold and total cost of delivery for
   oral and parenteral vaccine packaging formats*, Vaccine 36(12):1575–1584, 2018,
   [doi:10.1016/j.vaccine.2018.02.013](https://doi.org/10.1016/j.vaccine.2018.02.013). The
   fill-and-finish boundary: the 125 L IPV batch, 0.5 mL per dose, the overfill allowances, the
   50 million dose-per-year basis and the cost of goods per dose by presentation. **CC BY 4.0.**
   Fill and finish only; no upstream quantity.
9. E. Milián and A. A. Kamen, *Current and emerging cell culture manufacturing technologies for
   influenza vaccines*, BioMed Research International 2015:504831,
   [doi:10.1155/2015/504831](https://doi.org/10.1155/2015/504831). The egg-based yield of one
   vaccine dose per one to two eggs. **CC BY 3.0.**
10. I. Manini and others, *Egg-independent influenza vaccines and vaccine candidates*, Vaccines
    5(3):18, 2017, [doi:10.3390/vaccines5030018](https://doi.org/10.3390/vaccines5030018). The
    same one-to-two-eggs-per-dose figure, independently stated. **CC BY 4.0.**
11. US Food and Drug Administration, [*Sterile drug products produced by aseptic processing —
    current good manufacturing practice*](https://www.fda.gov/media/71026/download), September
    2004, section IV.B. **Read.** At least 20 air changes per hour for an ISO 8 supporting room
    with significantly higher rates for cleaner classes; critical-area airflow of 0.45 m/s with a
    range of ±20 %; at least 10–15 Pa between adjacent rooms of differing classification with
    doors closed. **US federal government work, public domain.**
12. H. HogenEsch, D. T. O'Hagan and C. B. Fox, *Optimizing the utilization of aluminum adjuvants
    in vaccines: you might just get what you want*, npj Vaccines 3:51, 2018,
    [doi:10.1038/s41541-018-0089-x](https://doi.org/10.1038/s41541-018-0089-x). The
    aluminium-to-adjuvant stoichiometry (1 mg Al ≡ 2.2 mg aluminium hydroxide adjuvant ≡ about
    4.5 mg aluminium phosphate), how both are precipitated, their surface areas and points of zero
    charge, and the US regulatory ceilings and typical per-dose contents. **CC BY 4.0.**
13. T. Xu, [*Airflow design for cleanrooms and its economic implications*,
    LBNL-51549](https://www.osti.gov/servlets/purl/832942), Lawrence Berkeley National
    Laboratory. Cleanroom annual electricity of about 1710 to 10 200 kWh/m² in California at
    measured recirculation rates of 100 to 480 air changes per hour. **US Department of Energy
    national-laboratory report, public access.** Semiconductor-class cleanrooms; cited here as the
    only open figure, and explicitly **not** carried over to a pharmaceutical ISO 7/8 envelope.
14. World Health Organization, [*The International Pharmacopoeia*, 12th edition, monograph
    "Water for injections"](https://digicollections.net/phint/en/d/Jb/6.1.370.html), 2020.
    Bacterial endotoxins not more than 0.25 IU/mL; production by distillation or a technology
    shown to be equal or superior. © World Health Organization, freely published; facts only.
15. L. Stratta, L. C. Capozzi, S. Franzino and R. Pisano, *Economic analysis of a freeze-drying
    cycle*, Processes 8(11):1399, 2020,
    [doi:10.3390/pr8111399](https://doi.org/10.3390/pr8111399). The industrial lyophilisation
    cycle (freeze to −50 °C in 7 h; primary drying 28 h at 10 Pa with the shelf at −20 °C;
    secondary drying 9 h at 2 Pa and +10 °C; condenser −70 °C; 6000 vials on each of 17 shelves)
    and the cost split with primary drying at 67 %. **CC BY 4.0.** Cited for the variants only;
    the reference product is not lyophilised.
16. P. Bunnak, R. Allmendinger, S. V. Ramasamy, P. Lettieri and N. J. Titchener-Hooker,
    *Life-cycle and cost of goods assessment of fed-batch and perfusion-based manufacturing
    processes for mAbs*, Biotechnology Progress 32(5):1324–1335, 2016,
    [doi:10.1002/btpr.2323](https://doi.org/10.1002/btpr.2323). **Read in full.** Basis 28 kg of
    antibody a year: 1.1 × 10⁶ kg of water and 1.3 × 10⁶ MJ a year in fed-batch mode, 35 % more
    water and 17 % more energy in perfusion, and the structural finding that the production of
    purified water and water for injection is about 50 % of the plant's energy demand and liquid
    waste treatment about 20 %, with the production bioreactor about 90 % of unit-operation
    energy. **CC BY.** A mammalian antibody plant: the structure is carried over, the numbers
    are not.

**Pointers and context, no value taken**

17. World Health Organization, [*Guidelines for the safe production and quality control of
    poliomyelitis vaccines*, TRS No. 1016, Annex 4](https://cdn.who.int/media/docs/default-source/biologicals/vaccine-standardization/poliomyelitis/annex_4_who_trs_1016_web4.pdf),
    2019, with its amendment TRS No. 1028, Annex 3, 2020. The requirement to comply with the WHO
    global action plan for poliovirus containment and its certification scheme, and that
    quality-control tests using live poliovirus belong inside containment unless the strains are
    approved by the Containment Advisory Group. © World Health Organization. **The containment
    safeguards themselves are not quoted**: the action plan's fourth edition came into force on
    1 July 2022 and replaced the 2015 third edition, and the current text was not read for this
    brief. Recorded as **OPEN**, to be read by a person against the current edition.
18. P. Kurzweil and W. Scheuerpflug, *The ecological footprint of COVID-19 mRNA vaccines:
    estimating greenhouse gas emissions in Germany*, International Journal of Environmental
    Research and Public Health 18(14):7425, 2021,
    [doi:10.3390/ijerph18147425](https://doi.org/10.3390/ijerph18147425). Ultra-cooling at −70 °C
    adding about 0.1 kg CO₂-equivalent per dose, and the 14–18 Wh per litre per day of a
    600–700 L −80 °C freezer. **CC BY 4.0.** Cited only to show what this product's 2–8 °C
    specification avoids; nothing from it enters the balance.
19. E. Sparrow, J. G. Wood, C. Chadwick, A. T. Newall, S. Torvaldsen, A. Moen and G. Torelli,
    *Global production capacity of seasonal and pandemic influenza vaccines in 2019*, Vaccine
    39(3):512–520, 2021,
    [doi:10.1016/j.vaccine.2020.12.018](https://doi.org/10.1016/j.vaccine.2020.12.018). Seasonal
    capacity of 1.48 billion doses with eggs at 84.5 % of it, the facility count by country
    income, the 15 µg per strain dosing convention and the 3.75–7.5 µg adjuvanted dose-sparing
    figures. **CC BY.**
20. J. Taaffe, S. Goldin, P. Lambach and E. Sparrow, *Global production capacity of seasonal and
    pandemic influenza vaccines in 2023*, Vaccine 51:126839, 2025,
    [doi:10.1016/j.vaccine.2025.126839](https://doi.org/10.1016/j.vaccine.2025.126839). Seasonal
    capacity of 1.53 billion doses, embryonated eggs at 88.8 % of it, 41 bulk facilities in 19
    countries and none in a low-income country. **CC BY-NC-ND**: the non-commercial and
    no-derivatives terms are incompatible with this library's licences, so the facts are restated
    with attribution and no text is reused.
21. A. Sinclair, C. Van Loy, A. Goldstein and P. Perrone, *Plastic process waste in
    biopharmaceutical manufacturing*, Pharmaceutical Engineering, November/December 2024 (ISPE).
    The order of magnitude of single-use plastic per batch and the share that is packaging, for a
    mammalian antibody process. ISPE copyright, freely readable but **not openly licensed**: cited
    as an order of magnitude for a different process, with no table or figure reproduced and no
    value adopted into this brief's inventory.
22. [Immunotherapy and Vaccines, Ullmann's Encyclopedia of Industrial
    Chemistry](https://doi.org/10.1002/14356007.a14_049), the chapter #1611 records as read by
    its author. **Not accessed for this brief.** The two-case framing, the list of further vaccine
    classes, the named reusable operations and the hazard list are taken from the scope note of
    #1611 itself, not from the chapter. All rights reserved.
23. Ph. Eur. and USP monographs for water for injections and purified water, named as the source
    of the numeric conductivity and total-organic-carbon limits. Paywalled, **not consulted**; no
    limit is taken from them. © EDQM and © USP, all rights reserved.
24. The WHO recommendations for diphtheria and tetanus vaccines, which would govern the bacterial
    toxoid case of #1611. **Not identified or read in this brief.** Recorded as a gap, not as an
    absence of data: no potency, flocculation-unit, purity or detoxification figure is stated
    anywhere above, and none should be inferred.

**Library records consulted**, as of this brief: `coverage.yaml`, `chemicals/chemicals.yaml`,
`.github/workflows/validate.yml`, `docs/adr/0035-batch-processes-on-a-dedicated-train.md`, the
files of `processes/monoclonal-antibody-1` (`README.md` and `lca/`), and the discovery briefs
`docs/discovery/1613-recombinant-protein-microbial.md`,
`docs/discovery/1460-bioprocess-medium-cip-sip.md` and
`docs/discovery/1655-oligonucleotides-mrna.md`. Data under CC BY 4.0.
