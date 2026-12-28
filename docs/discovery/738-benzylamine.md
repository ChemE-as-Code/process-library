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
| Product boundary | **Isolated primary amine**: vacuum-rectified benzylamine, 99.2 wt% in the reference example [1], at the plant gate |
| Secondary amine | **Suppressed by the co-fed ammonia and then isolated as a saleable co-product**; see the section below. Not purged, not recycled |
| Accounting basis | 1 t of distilled benzylamine product at the stated assay. Ammonia and methanol are recovered and recycled; only the net make-up crosses the boundary |
| Variants kept | Solvent-free continuous trickle bed [2]; benzyl chloride ammonolysis [3, 4]; reductive amination of benzaldehyde [5] |
| Capacity, hours, site, utilities | **OPEN** |

Benzonitrile hydrogenation is selected because the library already models the feed
(`benzonitrile-1`), because it is the only one of the three routes for which an open
source gives a **complete train from feed to isolated, assayed amine** — reaction,
catalyst filtration, ammonia and methanol stripping, vacuum rectification with a
stated reflux ratio and an overall yield [1] — and because it makes no salt and no
chloride-bearing wastewater. None of the sources below is plant data; all are patent
examples at laboratory or pilot scale.

## How the secondary and tertiary amines are handled

This is the question the issue asks, and the selected route answers it without
deferral.

Nitrile hydrogenation goes through the imine; the imine condenses with the primary
amine already formed to a Schiff's base, which hydrogenates on to the secondary
amine, releasing ammonia [2, col. 1 l. 25–40]:

```
PhC≡N + 2 H₂  →  PhCH₂NH₂                        (primary amine)
2 PhC≡N + 3 H₂  →  (PhCH₂)₂NH + NH₃              (secondary amine, net)
```

The second reaction liberates ammonia, so **adding ammonia pushes it back**. Both
selected sources use this, by two different means:

| Measure | Evidence | Effect on dibenzylamine |
| --- | --- | --- |
| Co-feed ammonia with the benzonitrile (ammoniacal methanol, NH₃/benzonitrile 2.06 mol/mol) | [1] Example 1 against its Comparative Example, same catalyst, 100 °C, 100 kg/cm²G, 2 h | Crude goes from 20.4 wt% to **1.78 wt%** dibenzylamine; benzylamine from 61.1 to **92.9 wt%** |
| Raney cobalt instead of Raney nickel, ammonia unchanged | [1] Example 3 | 2.26 wt% dibenzylamine, 92.7 wt% benzylamine: no material difference |
| Hold the reaction-borne ammonia in the column instead of importing it: high pressure and a *low* hydrogen-to-nitrile ratio, so the ammonia is not swept out | [2] col. 2 l. 55 – col. 3 l. 2, Example 1A | 5.4 wt% dibenzylamine at 215 psia; the same column at low pressure and high hydrogen flow sweeps the ammonia out and makes **95.3 wt% dibenzylamine** instead [2, Ex. 1B] |

So the secondary amine is a **steerable** product of the same reactor, not an
unavoidable impurity: the same equipment makes either amine [2].

**Decision for the boundary.** Co-feed ammonia at the ratio of [1], accept about
2 wt% dibenzylamine in the crude, separate it in the vacuum rectification and
**sell it** — it is a chemical in its own right (synthetic penicillins, rubber
vulcanisation [2, col. 1 l. 5–12]). It is therefore a co-product line in the
balance and an allocation question for any later LCI, not a purge. Recycling it
to extinction is not proposed: no source shows dibenzylamine being converted back,
and the reactor would have to be run at conditions that *favour* it.

**Tertiary amine.** Tribenzylamine does not appear at all in the benzylamine cases
of [2]; it appears at 1.0–2.0 wt% only in that patent's dibenzylamine cases
[2, Ex. 1B and 2], where ammonia has been stripped out. It is a real concern on the
**chloride route** instead, where benzylamine and dibenzylamine each react on with
benzyl chloride faster than ammonia does [4, col. 1 l. 38–55]. On the selected route
it is modelled as part of the heavy ends, **ASSUMED** zero in the balance below.

**Catalyst modification is an open alternative, not part of the boundary.** Treating
Raney nickel with formaldehyde, benzaldehyde or carbon dioxide before use raises the
primary-amine selectivity of the same methanol/ammonia system: in [6] the same
baseline run (84.0% benzylamine, 15.4% dibenzylamine) reaches 94.2% primary amine
with 4.8% dibenzylamine after a benzaldehyde pre-treatment [6, Ex. 9] and 94.1% with
5.3% after a formaldehyde pre-treatment [6, Ex. 7]. That baseline is worse than [1]'s
92.9/1.78, which uses no modifier — the two sources differ in ammonia charge,
catalyst loading and time, so **the numbers are not comparable** and no gain can be
claimed for the selected case. Recorded as an open item.

## Route comparison

| Route | By-product pattern | Position |
| --- | --- | --- |
| **Benzonitrile + H₂ + NH₃, Raney Ni in methanol, batch slurry** [1] | Dibenzylamine 1.78 wt% of crude, 5.32 wt% unidentified others; no salt, no water of reaction | **Reference.** Only source with an isolated yield (91.9%) and a stated product purity |
| Benzonitrile + H₂, Raney Ni trickle bed, countercurrent, undiluted | 5.2–5.4 wt% dibenzylamine, 1.6 wt% unknown [2, Ex. 1A]; zirconium-promoted nickel gives 5.5% dibenzylamine with 0.8% unconverted nitrile [2, Ex. 3] | **Continuous variant.** No solvent and no imported ammonia, but more secondary amine and no reported isolation step |
| Benzyl chloride + aqueous NH₃, two-phase with a hydrocarbon | Dibenzylamine and tribenzylamine; 82% benzylamine with ≥15:1 NH₃, practical 25:1–35:1 [4, Ex. 1, col. 2 l. 5–10]. Earlier single-phase practice: about 60% at 20:1 [3 via 4, col. 1 l. 12–22] | Variant. Links `benzyl-chloride-1` (#590) but brings a chloride salt and a large ammonia circulation |
| Benzyl chloride + aqueous NH₃ with benzaldehyde as a side-reaction inhibitor | Claims >70% where the plain reaction stayed below 50%; the aldehyde is regenerated by the mineral-acid split and recycled [7]. Examples are ring-substituted benzylamines, not benzylamine itself | Variant of the above; adds an acid/alkali cycle and its salt |
| Benzaldehyde + NH₃ + H₂, Raney Ni | With a **deficiency** of ammonia (2 aldehyde : 1 NH₃) the product is principally the secondary amine: 80.8% dibenzylamine against 16.8% benzylamine [5, Table I, run 1] | Not selected for the primary amine. It is the route to dibenzylamine, and the mirror image of the selectivity argument above |

The benzaldehyde route is kept on record because the discovery source names it as the
one with a plant-scale worked example; its charges and conditions are not reproduced
here. A benzaldehyde feed would also need #740, for which the library has no process.

## Reference case to reproduce

[1] Example 1 and its Comparative Example, one catalyst charge, everything else equal:

| Quantity | Value | Locator |
| --- | --- | --- |
| Charge | 110 g benzonitrile in 287 g ammoniacal methanol, 12.9 wt% NH₃ (NH₃/benzonitrile 2.06 mol/mol) | Example 1 |
| Catalyst | 10 g Raney nickel, slurry, 1 L magnetically stirred autoclave | Example 1 |
| Conditions | 100 °C, hydrogen 100 kg/cm²G (≈ 9.9 MPa gauge), 2 h | Example 1 |
| Crude, GC, methanol excluded | benzylamine 92.9%, dibenzylamine 1.78%, others 5.32%; benzonitrile completely gone | Example 1 |
| Recovery | catalyst filtered; methanol and ammonia stripped at atmospheric pressure in a 20-tray perforated-plate column; bottoms rectified at 100 Torr, reflux ratio 5 | Example 1 |
| Product | 105 g from 350 g of filtered crude, main cut 108–114 °C at 100 Torr, purity 99.2%; overall yield 91.9% | Example 1 |
| Without ammonia | benzylamine 61.1%, dibenzylamine 20.4%, benzonitrile conversion 99.2% | Comparative Example |
| Raney cobalt, ammonia unchanged | benzylamine 92.7%, dibenzylamine 2.26%, conversion 100% | Example 3 |
| Declared windows | NH₃/nitrile 0.2–2.0 (preferred 0.5–1.5) mol/mol; catalyst 2–12 wt% (preferred 5–10) on nitrile; solvent 1–5 times the nitrile by weight; 50–150 °C (preferred 80–120); 50–150 kg/cm²G (preferred 80–120) | Description |

Two readings are **ASSUMED**: that the GC percentages are mass fractions of the
solvent-free crude (the patent calls them percentages excluding methanol), and that
the 350 g of crude taken to the column is representative of the whole batch. Note
that the charge of Example 1 sits *above* the patent's own preferred ammonia window.

## Basis and battery limits

Per **1 t of distilled benzylamine product**, 99.2 wt% benzylamine (**ASSUMED** to be
the saleable grade; a purchaser specification for assay, water and colour is **OPEN**).

| Item | Inside the boundary | Outside |
| --- | --- | --- |
| Benzonitrile | Received as liquid at the limit; charge metering | Its manufacture (`benzonitrile-1`, #1591) |
| Hydrogen | Make-up to the autoclave, headspace handling | Generation (`hydrogen-1`), compression beyond delivery pressure (**OPEN**) |
| Ammonia | Dissolved in the methanol charge; stripped overhead and absorbed in cooled methanol in a scrubber, recycled to the reaction [1] | Production (`ammonia-1`). Only the net make-up is a feed; the figure is **OPEN** |
| Methanol | Solvent charge, atmospheric strip, recycle | Production (`methanol-1`). Make-up for losses is **OPEN** |
| Catalyst | Raney nickel charge, filtration, reuse | Catalyst manufacture, activation, nickel reclamation, spent-catalyst disposal |
| Benzylamine | Vacuum rectification to the product cut, cooling, storage under an inert blanket | Packing, distribution |
| Dibenzylamine | Separated in the same rectification, sold as a co-product | Its own purification to a sales grade (**OPEN**) |
| Heavy ends | Purged from the column bottoms | Incineration or recovery |
| No chloride, no salt, no aqueous effluent from the reaction itself | — | Scrubber and vent treatment |

There is **no HCl or brine line on this route**; that line exists only on the benzyl
chloride variant and is quantified below for comparison.

## Stoichiometric balance per tonne

Molar masses are the library's own (IUPAC 2021). The crude composition is [1]'s
Example 1 GC; the isolated yield of 91.9 mol% on benzonitrile is the same example's.
The unidentified 5.32 wt% is modelled as N-benzylidenebenzylamine (the Schiff's base
named as the intermediate in [2]), **ASSUMED**, which is what makes the benzyl
balance close; see the residual discussion below.

| kg per t of product | In | Out |
| --- | ---: | ---: |
| Benzonitrile | 1,038.8 | — |
| Hydrogen (consumed) | 39.8 | — |
| **Benzylamine product (992.0 kg benzylamine + 8.0 kg others)** | — | **1,000.0** |
| Dibenzylamine co-product | — | 19.1 |
| Heavy ends, modelled as the Schiff's base (**ASSUMED**) | — | 57.0 |
| Benzylamine lost in filtration and distillation | — | 4.1 |
| Ammonia released by the condensation reactions | — | 6.6 |
| **Total** | **1,078.6** | **1,086.8** |

**Closure.** Ammonia and methanol circulate and are not in the table as feeds. The
reaction-borne ammonia, 6.6 kg, is produced *inside* the boundary, which is why the
out column exceeds the in column by 8.2 kg; take the nitrogen of that ammonia from
the benzonitrile and the mass residual on the elemental balance is **−0.2 kg, or
−0.02% of the feed** — rounding only. That closure is not independent evidence: the
heavy-ends line was fitted by assuming the benzyl balance closes. Read it instead as
a consistency check, and it is a strong one: 96.9 g of benzonitrile plus 3.7 g of
hydrogen per 100 g of crude is within 0.6% of the crude mass the example implies.

**At full selectivity**, 1 t of pure benzylamine would need 962.4 kg benzonitrile and
37.6 kg hydrogen. The reference case therefore spends **about 8% more benzonitrile**
than the ideal, of which the dibenzylamine accounts for a fifth and the unidentified
heavy ends four fifths. **The heavy ends, not the secondary amine, are where this
route loses its feed** — and they are the least sourced line in the table.

**Benzyl accounting of the crude** (mol% of benzyl groups, from the same GC):

| Case | Primary amine | Secondary amine | Others |
| --- | ---: | ---: | ---: |
| [1] Ex. 1, NH₃/nitrile 2.06 | 92.3 | 1.9 | 5.8 |
| [1] Comparative, no NH₃ | 73 | 27 | not reported separately |
| [2] Ex. 1A, trickle bed, 215 psia | 94.2 | 5.8 | — |

**Chloride variant, for comparison only** (per t of the same product, at [4]'s 82%
yield and its practical 25:1 ammonia ratio): 1,429 kg benzyl chloride, about 4,807 kg
of ammonia in circulation, 452 kg of sodium hydroxide to neutralise the hydrogen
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
   cooled methanol and returned [1]. Column duty, losses and the net ammonia and
   methanol make-up are **OPEN**.
5. **Vacuum rectification** at 100 Torr: light ends, the benzylamine cut, the
   dibenzylamine cut, heavy-ends purge. Only the reference example's product cut is
   sourced; the dibenzylamine cut and the purge are our modelling choice. The
   benzylamine/dibenzylamine split is wide (normal boiling points about 185 °C and
   270 °C), so this separation should be cheap, but no stage count or duty is sourced.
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
- **The unidentified 5.32 wt%.** Four fifths of the feed loss sits in a line that
  [1] does not identify. Candidates: the Schiff's base (used above), toluene and
  ammonia from hydrogenolysis, and the ring-hydrogenated species that [2] reports as
  cyclohexanemethylbenzylamine in its dibenzylamine cases. Get an analysis before any
  balance is entered in the library; the choice moves both the benzonitrile demand
  and the hydrogen demand.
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
recycles torn, reproducing [1]'s Example 1 crude composition and its 91.9% isolated
yield, with the heavy-ends identity carried as an explicit assumption. Do not enter
utility or make-up estimates in the library until a source supports them. Only then
is a `coverage.yaml` entry, a chemicals registry entry for benzylamine and
dibenzylamine, and an ID worth proposing.

## Source register

Read for this brief; the numbers above were taken from these only. Patent texts are
public documents; nothing is reproduced here as text, table or figure.

1. [JP 2811065 B2](https://patents.google.com/patent/JP2811065B2/en), Daicel Chemical
   Industries, filed 1985-12-02, granted 1998: method for producing benzylamine with
   a low dibenzylamine content. Description, Example 1, Comparative Example,
   Example 3 and claims, read in the English machine translation on Google Patents;
   the Japanese original was used for the Example 1 figures. Expired.
2. [US 4,163,025](https://patents.google.com/patent/US4163025A/en), Miles
   Laboratories, 1979: benzylamine and dibenzylamine by countercurrent trickle-bed
   hydrogenation of benzonitrile. Cols. 1–4, Examples 1–4. Expired.
3. [US 2,608,584](https://patents.google.com/patent/US2608584A/en), Sprules and Bell
   (Nopco Chemical), 1952: benzyl-type amines from aralkyl halides and aqueous
   ammonia, with steam distillation and ammonia reuse. Cited here only as the prior
   art that [4] quantifies. Expired.
4. [US 2,987,548](https://patents.google.com/patent/US2987548A/en), Magee (California
   Research), 1961: ammonolysis of benzyl chloride in a two-phase system with a
   nonpolar solvent. Cols. 1–2, Examples 1–4 and Table I. Expired.
5. [US 2,217,630](https://patents.google.com/patent/US2217630A/en), Winans
   (Wingfoot), 1940: secondary amines from aldehydes with a deficiency of ammonia.
   P. 2 and Table I, run 1 (benzaldehyde). Expired.
6. [US 6,521,564 B2](https://patents.google.com/patent/US6521564B2/en), Degischer and
   Roessler (Roche Vitamins), 2003: modification of Raney nickel and cobalt catalysts
   before nitrile hydrogenation. Examples 6, 7 and 9 (benzonitrile). Expired.
7. [US 5,210,303](https://patents.google.com/patent/US5210303A/en), Sugiyama (Ihara
   Chemical), 1993: benzylamines from benzyl halides and aqueous ammonia with an
   aromatic aldehyde as a side-reaction inhibitor, the aldehyde recovered and
   recycled. Cols. 1–2 and Examples 1–3 (ring-substituted benzylamines). Expired.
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
