# Benzylamine from benzonitrile

**Unreviewed discovery brief for [#738](https://github.com/ChemE-as-Code/process-library/issues/738)**
under #174 and #306. No process ID is reserved, no `coverage.yaml` entry is added
and no tier is assigned. Calculation maturity and review are *not assessed*.
Numbers in brackets refer to the source register at the end.

## Decision

| Item | Proposal |
| --- | --- |
| Route | Catalytic hydrogenation of benzonitrile with co-fed ammonia over Raney nickel in methanol, batch slurry [1] |
| Feed boundary | Benzonitrile at the battery limit (`benzonitrile-1`, #1591), hydrogen (`hydrogen-1`), ammonia (`ammonia-1`), methanol as solvent (`methanol-1`). Benzonitrile manufacture stays outside |
| Product boundary | **Isolated primary amine**: vacuum-rectified benzylamine, 99.2 wt% in the reference example [1, Ex. 1, para. 3], at the plant gate |
| Secondary amine | **Suppressed by the co-fed ammonia and then isolated as a saleable co-product**; see the section below. Not purged, not recycled |
| Accounting basis | 1 t of distilled benzylamine product at the stated assay. Ammonia and methanol are recovered and recycled; only the net make-up crosses the boundary |
| Variants kept | Solvent-free continuous trickle bed [2]; benzyl chloride ammonolysis [3, 4]; reductive amination of benzaldehyde [5] |
| Capacity, hours, site, utilities | **OPEN** |

Benzonitrile hydrogenation is selected because the library already models the feed
(`benzonitrile-1`), because it is the only one of the three routes for which an open
source gives a **complete train from feed to isolated, assayed amine** — reaction,
catalyst filtration, ammonia and methanol stripping, vacuum rectification with a
stated reflux ratio and an overall yield [1, Ex. 1] — and because it makes no salt and no
chloride-bearing wastewater. None of the sources below is plant data; all are patent
examples at laboratory or pilot scale.

## How the secondary and tertiary amines are handled

This is the question the issue asks, and the selected route answers it without
deferral.

Nitrile hydrogenation goes through the imine; the imine condenses with the primary
amine already formed to a Schiff's base, which hydrogenates on to the secondary
amine [2, col. 1 l. 24–39]. The ammonia leaves in the condensation step:

```
PhC≡N + 2 H₂  →  PhCH₂NH₂                        (primary amine)
2 PhC≡N + 3 H₂  →  PhCH₂N=CHPh + NH₃             (Schiff's base, net)
2 PhC≡N + 4 H₂  →  (PhCH₂)₂NH + NH₃              (secondary amine, net)
```

Both amines take 2 H₂ per nitrile group; the Schiff's base, one hydrogenation
short of the secondary amine, takes 1.5.

The condensation liberates ammonia, so **adding ammonia pushes it back**. Both
selected sources use this, by two different means:

| Measure | Evidence | Effect on dibenzylamine |
| --- | --- | --- |
| Co-feed ammonia with the benzonitrile (ammoniacal methanol, NH₃/benzonitrile 2.06 mol/mol) | [1] Ex. 1, para. 1–2, against its Comparative Example, same catalyst, 100 °C, 100 kg/cm²G, 2 h | Crude goes from 20.4 wt% to **1.78 wt%** dibenzylamine; benzylamine from 61.1 to **92.9 wt%** |
| Raney cobalt instead of Raney nickel, ammonia unchanged | [1] Example 3 | 2.26 wt% dibenzylamine, 92.7 wt% benzylamine: no material difference |
| Hold the reaction-borne ammonia in the column instead of importing it: high pressure and a *low* hydrogen-to-nitrile ratio, so the ammonia is not swept out | [2, col. 2 l. 55 – col. 3 l. 2; Ex. 1A, col. 3 l. 56–61] | 5.4 wt% dibenzylamine at 215 psia; the same column at low pressure and high hydrogen flow sweeps the ammonia out and makes **95.3 wt% dibenzylamine** instead [2, col. 3 l. 7–15; Ex. 1B, col. 4 l. 8–11] |

So the secondary amine is a **steerable** product of the same reactor, not an
unavoidable impurity: the same equipment makes either amine [2, Ex. 1A and 1B].

**Decision for the boundary.** Co-feed ammonia at the ratio of [1], accept about
2 wt% dibenzylamine in the crude, separate it in the vacuum rectification and
**sell it** — it is a chemical in its own right (synthetic penicillins, rubber
vulcanisation [2, col. 1 l. 9–11]). It is therefore a co-product line in the
balance and an allocation question for any later LCI, not a purge. Recycling it
to extinction is not proposed: no source shows dibenzylamine being converted back,
and the reactor would have to be run at conditions that *favour* it.

**Tertiary amine.** In the benzylamine cases of [2] tribenzylamine is either not
reported (Raney nickel, Ex. 1A, col. 3 l. 53–61) or 0.1 wt% (zirconium-promoted
nickel, Ex. 3, col. 5 l. 2–4). It reaches 1.0–2.0 wt% in that patent's dibenzylamine
cases over nickel [2, Ex. 1B, col. 4 l. 8–11 and 20–24; Ex. 2, col. 4 l. 45–49],
where ammonia has been stripped out. It is a real concern on the
**chloride route** instead, where benzylamine and dibenzylamine each react on with
benzyl chloride faster than ammonia does [4, col. 1 l. 33–51]. On the selected route
[1] does not report it. The balance below gives it no line of its own (**ASSUMED**
zero); any that is present sits in the unidentified part of the crude.

**Catalyst modification is an open alternative, not part of the boundary.** Treating
Raney nickel with formaldehyde, benzaldehyde or carbon dioxide before use raises the
primary-amine selectivity of the same methanol/ammonia system: in [6] the same
baseline run (84.0% benzylamine, 15.4% dibenzylamine; col. 6 l. 62–67 and
col. 7 l. 31–36) reaches 94.2% primary amine with 4.8% dibenzylamine after a
benzaldehyde pre-treatment [6, Ex. 9, col. 7 l. 37–43] and 94.1% with 5.3% after a
formaldehyde pre-treatment [6, Ex. 7, col. 7 l. 1–7]. That baseline is worse than [1]'s
92.9/1.78, which uses no modifier — the two sources differ in ammonia charge,
catalyst loading and time, so **the numbers are not comparable** and no gain can be
claimed for the selected case. Recorded as an open item.

## Route comparison

| Route | By-product pattern | Position |
| --- | --- | --- |
| **Benzonitrile + H₂ + NH₃, Raney Ni in methanol, batch slurry** [1] | Dibenzylamine 1.78 wt% of crude, 5.32 wt% unidentified others; no salt, no water of reaction | **Reference.** Only benzonitrile source with an isolated yield (91.9% gross, 91.1% assay-corrected, see below) and a stated product purity |
| Benzonitrile + H₂, Raney Ni trickle bed, countercurrent, undiluted | 5.2–5.4 wt% dibenzylamine, up to 1.6 wt% unknown [2, Ex. 1A, col. 3 l. 53–61]; zirconium-promoted nickel gives 5.5% dibenzylamine with 0.8% unconverted nitrile [2, Ex. 3, col. 5 l. 2–4] | **Continuous variant.** No solvent and no imported ammonia, but more secondary amine and no reported isolation step |
| Benzyl chloride + aqueous NH₃, two-phase with a hydrocarbon | Dibenzylamine and tribenzylamine; 82% benzylamine [4, Ex. 1, col. 2 l. 60–71]; NH₃ from 15:1, practical 25:1–35:1 [4, col. 2 l. 4–8]. Earlier practice: about 60% at 20:1 [3 via 4, col. 1 l. 13–23] | Variant. Links `benzyl-chloride-1` (#590) but brings a chloride salt and a large ammonia circulation |
| Benzyl chloride + aqueous NH₃ with benzaldehyde as a side-reaction inhibitor | Claims at least 70% where the plain reaction stayed below 50% [7, col. 3 l. 37–44]; the aldehyde is regenerated by the mineral-acid split and recycled [7, col. 2 l. 63–68, col. 3 l. 15–19]. Examples are ring-substituted benzylamines, not benzylamine itself | Variant of the above; adds an acid/alkali cycle and its salt |
| Benzaldehyde + NH₃ + H₂, Raney Ni | With a **deficiency** of ammonia (2 aldehyde : 1 NH₃) the product is principally the secondary amine: 80.8% dibenzylamine against 16.8% benzylamine [5, p. 2, right col. l. 52–57 and Table I, run 1] | Not selected for the primary amine. It is the route to dibenzylamine, and the mirror image of the selectivity argument above |

The benzaldehyde route is kept on record because the discovery source names it as the
one with a plant-scale worked example; its charges and conditions are not reproduced
here. A benzaldehyde feed would also need #740, for which the library has no process.

## Reference case to reproduce

[1] Example 1 and its Comparative Example, one catalyst charge, everything else equal.
Locators give the section heading of [1] and the paragraph (para.) under it; the
register says why there is no page or column:

| Quantity | Value | Locator |
| --- | --- | --- |
| Charge | 110 g benzonitrile in 287 g ammoniacal methanol, 12.9 wt% NH₃ (NH₃/benzonitrile 2.06 mol/mol) | Example 1, para. 1 |
| Catalyst | 10 g Raney nickel, slurry, 1 L magnetically stirred autoclave | Example 1, para. 1 |
| Conditions | 100 °C, hydrogen 100 kg/cm²G (≈ 9.8 MPa gauge), 2 h | Example 1, para. 1–2 |
| Crude, GC, methanol excluded | benzylamine 92.9%, dibenzylamine 1.78%, others 5.32%; benzonitrile completely gone | Example 1, para. 2 and note 1 |
| Recovery | catalyst filtered; methanol and ammonia stripped at atmospheric pressure in a 20-tray perforated-plate column; bottoms rectified at 100 Torr, reflux ratio 5 | Example 1, para. 3 |
| Product | 105 g from 350 g of filtered crude, main cut 108–114 °C at 100 Torr, purity 99.2%; overall yield 91.9%, which is the **gross** yield (next section) | Example 1, para. 3 |
| Without ammonia | benzylamine 61.1%, dibenzylamine 20.4%, benzonitrile conversion 99.2% | Comparative Example |
| Raney cobalt, ammonia unchanged | benzylamine 92.7%, dibenzylamine 2.26%, conversion 100% | Example 3 |
| Declared windows | NH₃/nitrile 0.2–2.0 (preferred 0.5–1.5) mol/mol; catalyst 2–12 wt% (preferred 5–10) on nitrile; solvent 1–5 times the nitrile by weight; 50–150 °C (preferred 80–120); 50–150 kg/cm²G (preferred 80–120) | “Means for solving the problems”, para. 4 (ammonia), 5 (catalyst), 6 (solvent), 7 (temperature, pressure) |

The GC percentages are **ASSUMED** to be mass fractions of the solvent-free crude;
the patent only calls them percentages excluding methanol. Note that the charge of
Example 1 sits just *above* even the patent's broad ammonia window.

### Gross and assay-corrected yield

The patent does not say how its 91.9% is defined. Its own masses settle it:

| Step | Calculation | Result |
| --- | --- | ---: |
| Benzonitrile charged | 110 g ÷ 103.124 g/mol | 1.0667 mol |
| Theoretical benzylamine | 1.0667 mol × 107.156 g/mol | 114.30 g |
| **Gross yield**: distillate counted as pure | 105 ÷ 114.30 | **91.9%**, the patent's figure |
| **Assay-corrected yield**: benzylamine in the distillate | 105 × 0.992 ÷ 114.30 | **91.1%** |
| Benzylamine selectivity in the crude, from the GC (benzyl accounting below) | — | 92.3% |

So 91.9% is a gross yield and must not be combined with the 99.2% assay as if it
were moles of benzylamine. The balance uses 91.1%. The order is consistent: the
isolated yield lies 1.2 points below the crude selectivity, as it should after a
distillation.

Both yields refer to the **whole** 110 g charge, although 350 g of filtered crude
went to the column and the charge (110 g + 287 g, plus about 4 g of hydrogen) is
about 401 g. Were the 350 g a proportional aliquot, the assay-corrected yield would be
104%, which is impossible. The 350 g is therefore **ASSUMED** to hold all the
reaction products, the missing 51 g being ammonia and methanol lost on venting and
handling; [1] does not say so.

## Basis and battery limits

Per **1 t of distilled benzylamine product**, 99.2 wt% benzylamine (**ASSUMED** to be
the saleable grade; a purchaser specification for assay, water and colour is **OPEN**).

| Item | Inside the boundary | Outside |
| --- | --- | --- |
| Benzonitrile | Received as liquid at the limit; charge metering | Its manufacture (`benzonitrile-1`, #1591) |
| Hydrogen | Make-up to the autoclave, headspace handling | Generation (`hydrogen-1`), compression beyond delivery pressure (**OPEN**) |
| Ammonia | Dissolved in the methanol charge; stripped overhead and absorbed in cooled methanol in a scrubber, recycled to the reaction [1, “Means for solving the problems”, para. 8] | Production (`ammonia-1`). Only the net make-up is a feed; the figure is **OPEN** |
| Methanol | Solvent charge, atmospheric strip, recycle | Production (`methanol-1`). Make-up for losses is **OPEN** |
| Catalyst | Raney nickel charge, filtration, reuse | Catalyst manufacture, activation, nickel reclamation, spent-catalyst disposal |
| Benzylamine | Vacuum rectification to the product cut, cooling, storage under an inert blanket | Packing, distribution |
| Dibenzylamine | Separated in the same rectification, sold as a co-product | Its own purification to a sales grade (**OPEN**) |
| Heavy ends | Purged from the column bottoms | Incineration or recovery |
| No chloride, no salt, no aqueous effluent from the reaction itself | — | Scrubber and vent treatment |

There is **no HCl or brine line on this route**; that line exists only on the benzyl
chloride variant and is quantified below for comparison.

## Stoichiometric balance per tonne

Molar masses are the library's own (IUPAC 2021). No line is fitted to close the
balance:

- **Benzonitrile**: 110 g charged per 105 g of distillate [1, Ex. 1], × 1,000 kg.
- **Product**: 1,000 kg at 99.2 wt%, split into benzylamine and impurity.
- **By-products**: the 992.0 kg of benzylamine is taken as the 92.9 wt% of the crude
  [1, Ex. 1], which makes 1,067.8 kg of solvent-free crude with 19.0 kg of
  dibenzylamine (1.78 wt%) and 56.8 kg of unidentified others (5.32 wt%).
- **Product impurity**: [1] does not identify it. The 8.0 kg is **ASSUMED** to come out
  of the 56.8 kg of others, which leaves 48.8 kg of heavy ends, so it is counted once.
- **Others**: modelled as N-benzylidenebenzylamine, the Schiff's base (**ASSUMED**).
- **Hydrogen and ammonia**: from the three net reactions above, for the products in
  the table only. Hydrogen: 37.3 kg to benzylamine, 0.8 kg to dibenzylamine
  (4 H₂ each), 1.8 kg to the Schiff's base (3 H₂ each).

| kg per t of product | In | Out |
| --- | ---: | ---: |
| Benzonitrile | 1,047.6 | — |
| Hydrogen (consumed) | 39.9 | — |
| Product: benzylamine | — | 992.0 |
| Product: impurity, unidentified (**ASSUMED** from the others) | — | 8.0 |
| *Product, subtotal* | — | *1,000.0* |
| Dibenzylamine co-product | — | 19.0 |
| Heavy ends, rest of the others, as the Schiff's base (**ASSUMED**) | — | 48.8 |
| Ammonia released by the condensation (1.6 + 5.0 kg) | — | 6.6 |
| **Total** | **1,087.5** | **1,074.4** |
| **Closure residual, in − out** | | **+13.1 (1.2% of the feed)** |

**What the residual is.** Ammonia and methanol circulate and are not feeds in the
table; the 6.6 kg of ammonia is formed from the benzonitrile and is a true output.
The remaining 13.1 kg is converted benzonitrile (0.127 of 10.159 kmol) for which [1]
reports no product. It is left open and not booked as a loss. Benzylamine left behind
in the column or on the catalyst would explain it: a distillation recovery of 98.8%
closes the table, but [1] reports no recovery. GC calibration error is not reported
either. The identity of the product impurity does not move the residual in the two
alternatives tested; the identity of the others does. Methanol that leaves with the
product has to be made up, so it enters on both sides:

| Changed assumption | Residual, kg/t |
| --- | ---: |
| Reference table | +13.1 |
| Product impurity is dibenzylamine (co-product 11.0 kg, heavy ends 56.8 kg) | +13.1 |
| Product impurity is methanol, outside the GC basis (heavy ends 56.8 kg out, 8.0 kg methanol make-up in; totals 1,095.5 in, 1,082.4 out) | +13.1 |
| Others are toluene from hydrogenolysis (PhC≡N + 3 H₂ → PhCH₃ + NH₃) | +9.5 |

**Against full selectivity**, 992.0 kg of benzylamine needs 954.7 kg of benzonitrile
(962.4 kg, with 37.6 kg of hydrogen, per tonne of pure benzylamine). The reference
case spends **9.7% more**, 92.9 kg: 60.0 kg in the unidentified others, 19.9 kg in the
dibenzylamine and 13.1 kg in the residual (rounded). **The unidentified others, not the
secondary amine, are where this route loses most of its feed** — and they are the
least sourced line in the table.

**Benzyl accounting of the crude** (mol% of the benzyl groups found by the same GC):

| Case | Primary amine | Secondary amine | Others |
| --- | ---: | ---: | ---: |
| [1] Ex. 1, NH₃/nitrile 2.06 | 92.3 | 1.9 | 5.8, as the Schiff's base (**ASSUMED**) |
| [1] Comparative, no NH₃ | 73 | 27 | excluded: 18.5 wt% of the crude is not itemised |
| [2] Ex. 1A, trickle bed, 215 psia, col. 3 l. 56–61 | 94.2 | 5.8 | — |

**Chloride variant, for comparison only** (per t of the same product, combining [4]'s 82%
yield, col. 2 l. 60–71, with the low end of its practical ammonia range, 25:1, col. 2
l. 4–8; Example 1 itself ran nearer 30:1, so the pairing is **ASSUMED**): 1,429 kg
benzyl chloride, about 4,807 kg of ammonia in circulation, 452 kg of sodium hydroxide to neutralise the hydrogen
chloride and **660 kg of sodium chloride** in the aqueous effluent, plus the
hydrocarbon solvent inventory. The ammonia is recovered in practice but the salt is
not. This is the quantitative reason the chloride route is a variant and not the
reference.

## Boundary and steps

1. **Charge.** Dissolve ammonia in methanol to the reaction ratio; charge
   benzonitrile and the filtered-catalyst slurry. Catalyst handling under liquid
   (activated Raney nickel is pyrophoric). Charge sequence, inerting and the
   catalyst reuse count are **OPEN**.
2. **Hydrogenation.** 100 °C, hydrogen on pressure control. The heat of reaction
   is not reported by any source used here; from NIST liquid formation enthalpies
   (benzonitrile 163.2, benzylamine 34.2 kJ/mol, both ±1.5–1.7, [8]) the primary
   reaction releases about **129 kJ per mol of benzylamine**, i.e. roughly
   1.2 GJ per tonne of product — enough that heat removal, not kinetics, is likely
   to set the batch time. The value is a screening figure from formation enthalpies,
   not a measured heat of reaction, and the secondary reaction is **OPEN**.
3. **Catalyst filtration** and return of the cake to the next batch.
4. **Ammonia and methanol strip** at atmospheric pressure; ammonia absorbed in
   cooled methanol and returned [1, “Means for solving the problems”, para. 8].
   Column duty, losses and the net ammonia and methanol make-up are **OPEN**.
5. **Vacuum rectification** at 100 Torr: light ends, the benzylamine cut, the
   dibenzylamine cut, heavy-ends purge. Only the reference example's product cut is
   sourced: 108–114 °C at 100 Torr [1, Ex. 1, para. 3]. The dibenzylamine cut and the
   purge are our modelling choice. The dibenzylamine boiling point, the
   benzylamine/dibenzylamine relative volatility, the stage count and the duty are
   **OPEN**, so the ease of this separation is not claimed.
6. **Storage** under an inert blanket: benzylamine takes up carbon dioxide and air,
   which the discovery source treats under storage.

Outside: benzonitrile, hydrogen, ammonia and methanol manufacture, nickel
reclamation, vent and wastewater treatment, and the downstream amine derivatives.

## Overlap in the library

| Item | Finding |
| --- | --- |
| `coverage.yaml` | No benzylamine entry, and none for dibenzylamine. This brief adds none; a coverage entry belongs with a process, after review |
| `chemicals/chemicals.yaml` | No `benzylamine` or `dibenzylamine` slug. `benzonitrile`, `ammonia`, `hydrogen`, `methanol`, `toluene`, `benzyl-chloride` and `sodium-hydroxide` all exist. A process would add benzylamine (CAS 100-46-9) and, as a co-product, dibenzylamine (CAS 103-49-1) |
| `benzonitrile-1` (#1591) | The feed. Today a design brief only, `maturity: concept`, no inventory key on its product, so it can name a consumer but cannot yet supply a sourced benzonitrile burden. Its own brief already names #738 as a downstream use |
| `benzyl-chloride-1` (#590) | Would feed the chloride variant. It models 99.86 wt% benzyl chloride, so feed quality is not the obstacle; the salt and the ammonia circulation are |
| `hexamethylenediamine-1`, `fatty-amines-1`, `isophorone-diamine-1` | **Closest precedents in the library**: all three hydrogenate a nitrile to a primary amine over Raney nickel with ammonia present. Read their DESIGN.md decisions on ammonia recycle and on secondary-amine suppression before writing this one, and keep the vocabulary consistent |
| `cyclohexylamine-1` | Aromatic-amine hydrogenation with an ammonia recycle; a precedent for the recycle accounting, not for the chemistry |
| #1452 hydrogenation sections | The slurry/batch case. This process is batch, so its continuous gas-loop and purge accounting does not transfer; its catalyst and make-up bookkeeping does |
| `lci/` | No benzylamine flow or activity, and no open Tier-0 estimate to correct. Nothing in this brief changes `lci/mappings.yaml` |
| #740 benzaldehyde | No library process. Needed only if the reductive-amination variant is ever taken up |

## Open points

- **Industrial evidence.** Every number here is from a patent example at laboratory
  or pilot scale. Conversion, selectivity and yield at plant scale, reactor type
  (batch slurry against the continuous bed of [2]) and campaign length are unknown.
  The deployment note on the issue confirms a commercial market but gives no site,
  capacity or route.
- **The unidentified 5.32 wt%.** About two thirds of the feed loss sits in a line that
  [1] does not identify. Candidates: the Schiff's base (used above), toluene and
  ammonia from hydrogenolysis, and the ring-hydrogenated species that [2] reports as
  cyclohexanemethylbenzylamine in its dibenzylamine cases (col. 4 l. 8–11). Get an analysis before any
  balance is entered in the library; the choice moves both the benzonitrile demand
  and the hydrogen demand.
- **Closure.** The 13.1 kg/t residual needs a measured distillation recovery, the
  crude mass of the batch and the identity of the unidentified others. The identity of
  the 0.8 wt% product impurity is also unknown; if it is methanol, it adds 8.0 kg/t
  to the methanol make-up but does not change the residual.
- **Hydrogen.** Only the consumed hydrogen is calculated. Charge, headspace,
  dissolved loss, vent and the delivery pressure are **OPEN**, so no hydrogen
  inventory line can be written yet.
- **Ammonia and methanol make-up.** [1] describes the recovery but reports no
  recovery efficiency. Until measured, the net consumption of both is **OPEN**, and
  with it the largest uncertainty in a future LCI.
- **Distillation train.** Column count, stages, reflux, pressures and duties beyond
  the single reference cut; the dibenzylamine cut specification; the heavy-ends rate.
- **Catalyst.** Loading per batch is sourced (2–12 wt% on nitrile), consumption after
  reuse is not. Nickel in the product and in the heavy ends, reuse count, activation
  chemicals and reclamation are all **OPEN**.
- **Catalyst modification** [6]: whether a formaldehyde or benzaldehyde pre-treatment
  adds anything on top of [1]'s ammonia, on [1]'s own conditions. A pre-treatment
  step would also add a reagent and a wash to the boundary.
- **Grade.** Whether the pharmaceutical users named in the discovery source accept a
  methanol-processed product, and what the solvent-free grades imply for the strip.
- **Hazards: not assessed.** High-pressure hydrogen (about 10 MPa in the reference
  example), pyrophoric activated nickel, ammonia, methanol, and a corrosive volatile
  amine. Relief, thermal runaway, exposure and the batch charge sequence need review.

## Next deliverable

After review: a block flow diagram of the batch recipe with the ammonia and methanol
recycles torn, reproducing [1]'s Example 1 crude composition and its isolated yield
(91.9% gross, 91.1% assay-corrected), with the heavy-ends identity carried as an
explicit assumption. Do not enter utility or make-up estimates in the library until
a source supports them. Only then is a `coverage.yaml` entry, a chemicals registry
entry for benzylamine and dibenzylamine, and an ID worth proposing.

## Source register

Read for this brief; the numbers above were taken from these only. Patent texts are
public documents; nothing is reproduced here as text, table or figure.

1. [JP 2811065 B2](https://patents.google.com/patent/JP2811065B2/en), Daicel Chemical
   Industries, filed 1985-12-02, granted 1998: method for producing benzylamine with
   a low dibenzylamine content. Description, Example 1, Comparative Example,
   Example 3 and claims, read in the English machine translation on Google Patents;
   the Japanese original was used for the Example 1 figures. Expired. The text there
   carries no page, column or line numbers and no scan was available, so locators are
   section and paragraph; page and column are **OPEN**. That text prints the methanol
   charge as “2879”, read here as 287 g: this gives 2.04 mol/mol of ammonia at
   12.9 wt%, against the 2.06 stated.
2. [US 4,163,025](https://patents.google.com/patent/US4163025A/en), Miles
   Laboratories, 1979: benzylamine and dibenzylamine by countercurrent trickle-bed
   hydrogenation of benzonitrile. Cols. 1–5, Examples 1–3. Expired.
3. [US 2,608,584](https://patents.google.com/patent/US2608584A/en), Sprules and Bell
   (Nopco Chemical), 1952: benzyl-type amines from aralkyl halides and aqueous
   ammonia, with steam distillation and ammonia reuse. Cited here only as the prior
   art that [4] quantifies. Expired.
4. [US 2,987,548](https://patents.google.com/patent/US2987548A/en), Magee (California
   Research), 1961: ammonolysis of benzyl chloride in a two-phase system with a
   nonpolar solvent. Cols. 1–2 and Example 1. Expired.
5. [US 2,217,630](https://patents.google.com/patent/US2217630A/en), Winans
   (Wingfoot), 1940: secondary amines from aldehydes with a deficiency of ammonia.
   P. 2 and Table I, run 1 (benzaldehyde). Expired.
6. [US 6,521,564 B2](https://patents.google.com/patent/US6521564B2/en), Degischer and
   Roessler (Roche Vitamins), 2003: modification of Raney nickel and cobalt catalysts
   before nitrile hydrogenation. Examples 7 and 9 (benzonitrile), cols. 6–7. Expired.
7. [US 5,210,303](https://patents.google.com/patent/US5210303A/en), Sugiyama (Ihara
   Chemical), 1993: benzylamines from benzyl halides and aqueous ammonia with an
   aromatic aldehyde as a side-reaction inhibitor, the aldehyde recovered and
   recycled. Cols. 1–3 and Examples 1–3 (ring-substituted benzylamines). Expired.
8. [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C100469&Mask=2),
   benzylamine (C100469) and benzonitrile (C100470), condensed-phase thermochemistry:
   enthalpies of formation of the liquids, 34.2 ± 1.7 and 163.2 ± 1.5 kJ/mol, from
   Carson, Laye et al. (1977) and Lebedev, Bykova et al. (1985) / Evans and Skinner
   (1959) respectively. US Government work.
9. [BASF product page, benzylamine](https://products.basf.com/global/en/ci/benzylamine),
   read 2026-12-28: confirms a commercial product (CAS 100-46-9, drummed and bulk,
   coatings and API building block). No assay, no capacity and no route.

Pointer only, not consulted, no numbers used: the issue's discovery source,
[Benzylamine, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_009.pub2),
known here through the scope note on #738.
