# Design decisions — sodium hypophosphite, design brief (library issue #1458)

One entry per decision: what was decided, why, what was rejected and what it assumes. This folder
is a **brief**: there is no flowsheet, no balance model and no LCI dataset, so every number below
either carries its source or is marked ASSUMED. The only computed numbers come from
`scripts/p_balance.py` (a declared check script, library ADR 0069), which CI runs.

Work done on 2026-12-27 by an AI coding agent under human direction, from open sources only.

---

## D-000 What already exists in the library, and the related issues (2026-12-27)

Checked on 2026-12-27 in this repository:

| checked | result |
|---|---|
| `coverage.yaml` | no entry for sodium hypophosphite, hypophosphorous acid or phosphine; the phosphorus entries are phosphoric acid, purified phosphoric acid, P2O5, P4S10, PCl3/POCl3 and PBr3. A brief reaches no coverage tier, so this change adds none. |
| `processes/` | no entry makes hypophosphite. `phosphorus-pentoxide-1`, `phosphorus-pentasulfide-1`, `phosphorus-tribromide-1` and `phosphorus-oxychloride-1` buy the same white phosphorus (registry slug `phosphorus`), so the feed and its hazards are already familiar to the library. |
| `chemicals/chemicals.yaml` | `sodium-hypophosphite-solution` exists as a **mixture**, noted as "36.8 parts monohydrate in 40 parts water" (47.92 wt%), after US 5,216,099 A Example 1. There is **no** entry for the crystalline monohydrate, for hypophosphorous (phosphinic) acid, for phosphine or for calcium or sodium phosphite. `phosphorous-acid` (the phosphonic tautomer) exists. |
| consumers | `polyacrylic-acid-1` feeds `feed:CTA`, "Sodium hypophosphite monohydrate", as the chain-transfer agent, counted **at the 36.8/76.8 mass fraction of the solution** (`lca/inventory.csv`, 76.8 kg/h of solution carrying 36.8 kg/h of monohydrate). Its `lca/gaps.csv` lists that feed as `missing`: there is no producer in the library, so the feed is an open gap today. This brief is the first step towards closing it. |
| issue forms | the four engineering forms list every process folder in their Process dropdown; this change adds `sodium-hypophosphite-1` at its alphabetical place. |

Related issues named by #1458 — #1334 (electroless nickel plating, the main consumer), #1138, #612
(phosphoric acid, already covered by `phosphoric-acid-1` and `phosphoric-acid-purified-1`) and
#1167 (the white phosphorus feed, no library entry) — **were not read**: this unattended run has no
GitHub access. They are taken as the issue body describes them, and the route overlap was checked
against the files above instead. #1167 remains the open upstream: every phosphorus entry in the
library buys its white phosphorus.

## D-001 Route selected: alkaline disproportionation in caustic soda with hydrated lime (2026-12-27)

**Decision.** Model the mixed-alkali batch route: molten white phosphorus dosed into a stirred
aqueous slurry of 50 wt% caustic soda and hydrated lime at 95-100 C and atmospheric pressure. The
hypophosphite ends as the sodium salt in solution; the phosphite is precipitated by the lime as
calcium phosphite as it forms and filtered off; the dissolved calcium is removed with sodium
bicarbonate and soda ash; phosphine and hydrogen leave the reactor and are burnt.

**Why.** It is the only one of the candidates for which an open source states a full commercial
recipe *and* a measured phosphorus split, so a later flowsheet can be built without inventing the
chemistry: US 4,552,737 A and US 4,521,391 A both describe the batch process as commercially
practised (their "related art" sections) with the recipe P4/NaOH/Ca(OH)₂/H₂O = 1/1.99/1.43/35.4 and
a 50-55 wt% hypophosphite yield, and both give laboratory runs of the improved recipes with
assayed hypophosphite, calcium phosphite and phosphine. US 4,379,132 A independently writes the
same disproportionation chemistry and the same reason for the lime (calcium phosphite is sparingly
soluble, calcium hypophosphite is not). The recipe chosen here is Example 1 of US 4,552,737 A
(1/2.43/1.43/40): the highest-yield recipe with a complete three-way split.

**Rejected, with reasons.**

| route | source read | why not selected |
|---|---|---|
| caustic soda alone, no lime | US 5,225,052 A; US 4,379,132 A | faster, but the phosphite reaches up to 50 % of the phosphorus and must then be separated from the hypophosphite in solution. US 5,225,052 A does this by two-stage electrodialysis with univalent-anion-permselective membranes, which needs membrane area, current density and stack data that no open source gives per tonne. It is the attractive *variant* (it makes sodium phosphite as a saleable co-product instead of a cake) and is kept as open item O-7. |
| lime alone (calcium hypophosphite), acidified to phosphinic acid | US 2,976,117 A (its prior-art discussion); US 4,379,132 A | gives calcium hypophosphite, which must then be converted with sodium sulfate or sulfuric acid, adding a calcium sulfate waste and a second filtration — more steps and a larger solid waste for the same product. The phosphinic-acid variant of issue #1458 hangs on this route and stays out of the brief. |
| phosphorus emulsion at 40-50 C | US 2,976,117 A | over 70 % of the phosphorus as hypophosphite, the best yield read anywhere, by emulsifying the phosphorus and so lowering the reaction temperature. But below 60 C it also makes a **solid phosphine polymer** that stays in the product and makes it, in the patent's own words, extremely toxic; it has to be destroyed by heating to about 85 C. An emulsifier for molten white phosphorus and that extra step are a plant risk no open source quantifies. Kept as the yield upside, open item O-8. |
| alcohol-modified alkaline route, phosphine as the product | US 4,258,022 A | this is the inverse process: phosphorus, 70 % caustic soda and a C5-C10 alcohol with a surfactant give a continuous stream of 87-95 vol% phosphine with sodium **phosphite** (not hypophosphite) as the salt, 27-34 % of the phosphorus as PH₃. It is the route to pick if phosphine is the wanted product, not hypophosphite. |
| acid disproportionation to phosphine and phosphoric acid | US 3,371,994 A | phosphorus refluxed with water in boiling phosphoric acid at 275-285 C in a graphite reactor; 94-95 vol% phosphine in the gas and up to the theoretical 62.5 % of the phosphorus as PH₃, the rest as orthophosphoric acid. It makes **no hypophosphite at all**, so it is a route to phosphine, not to this product. The reactor and the stirrer of its examples are graphite and carbon, which says enough about what boiling concentrated phosphoric acid does to metals. Out of scope here; if the library ever wants merchant phosphine, this is the entry point. |

**Assumptions.** That a laboratory batch of US 4,552,737 A represents the industrial batch
(ASSUMED); the patent itself says its examples "contain minor variations from the commercial
process". No continuous version of this route was found in an open source.

## D-002 Capacity and operating time (2026-12-27)

**Decision.** No capacity is fixed by this brief. For sizing a later flowsheet the placeholder is
**5 kt/a of NaH2PO2·H2O contained (about 10.4 kt/a of the 47.9 wt% solution) in 8000 h/a, ASSUMED**.

**Why.** No open production statistic for sodium hypophosphite was found in this round (the issue's
encyclopedia chapter is a pointer, not a source, and was not read). The recipe is a batch recipe
and is capacity-independent, so the brief loses nothing by leaving the number open; stating it as
ASSUMED keeps the later entry honest. Open item O-6.

## D-003 Product form, grade and process boundary (2026-12-27)

**Decision.** The product of the brief is a **purified sodium hypophosphite solution at 47.9 wt%
NaH2PO2·H2O** (36.8 parts monohydrate in 40 parts water). The boundary runs from white phosphorus,
caustic soda, hydrated lime, soda ash, sodium bicarbonate and water at the battery limit to that
solution, plus the filter cake, the incinerated off-gas and the evaporated water. Crystallisation,
centrifuging and drying to the solid monohydrate are **outside**, and so is the phosphorus furnace.

**Why.** Three reasons. (1) It is the only grade the library can name today: the registry has
`sodium-hypophosphite-solution` at exactly this composition and no entry for the crystalline salt,
and this change may not touch `chemicals/chemicals.yaml`. (2) It is the form the library's one
consumer, `polyacrylic-acid-1`, actually counts (its `feed:CTA` is this solution at 36.8/76.8), so
a later dataset links straight onto an existing gap. (3) It stops the brief exactly where the
sourced evidence stops: the patents describe the reaction and the calcium removal in detail and the
crystallisation only in a clause ("concentrated by evaporation under vacuum, crystallized,
separated from the liquor and dried").

**Rejected.** The crystalline monohydrate as the product: the main commercial form, and the form
the plating trade buys, but it needs a registry entry and grade first (open item O-1) and an
evaporation, crystallisation and drying train that no open source quantifies.

**Assumptions.** That the solution leaves at the consumer's concentration (ASSUMED; the patents
state no product concentration); that the mother liquor of a later crystallisation would be
recycled (not modelled here).

## D-004 Fate of the phosphine: burnt (2026-12-27)

**Decision.** The phosphine and hydrogen leaving the reactor go to an **incinerator with a
scrubber**; the brief books them as an off-gas, not as products. Recovery of merchant phosphine is
a variant, not the base case.

**Why.** It is what the sourced route does: US 4,521,391 A and US 4,552,737 A both say the
by-product gases are "vented and burned", describe a burner tower and a burner-scrubber, and assay
the scrubber liquor **as P₂O₅** to close the phosphorus balance — that assay is the measurement
this brief's split rests on. Burning phosphine gives phosphoric acid, so the scrubber liquor is a
dilute phosphoric acid or phosphate effluent: 98.6 g of PH₃ per kg of monohydrate is 284 g of
H₃PO₄ (D-006), a stream worth recovering but not sized here.

**Rejected.** Recovering the phosphine as a product (US 4,258,022 A shows it can be made at
87-95 vol% when that is the aim, but on a different, alcohol-based recipe; here it would have to be
separated from the hydrogen and the water vapour, and purified, with no open data for either) and
recycling it to hypophosphite with hydrogen peroxide, a route a web search attributes to
US 4,374,816 A; that patent was **not read**, so nothing of its content is stated here. Both stay
as open item O-4.

**Assumptions.** That the whole off-gas is burnt with no slip, that the scrubber takes up all the
P₂O₅, and that nothing of the hydrogen is recovered as fuel — ASSUMED, none is quantified here.

## D-005 Reactions and the phosphorus split (2026-12-27)

**Decision.** The brief uses four balanced reactions (own numbering; `scripts/p_balance.py` checks
each elementwise):

```
R1   P4 + 4 NaOH + 4 H2O   -> 4 NaH2PO2 + 2 H2
R2   P4 + 2 Ca(OH)2 + 4 H2O -> 2 Ca(H2PO2)2 + 2 H2
R3   P4 + 2 Ca(OH)2 + 5 H2O -> 2 CaHPO3·1.5H2O + 2 PH3
R7   Ca(H2PO2)2 + Na2CO3   -> CaCO3 + 2 NaH2PO2
```

The phosphorus split is **sourced**: US 4,552,737 A, Example 1 assays 61.9 % of the charged
phosphorus as sodium hypophosphite, 18.79 % as calcium phosphite and 19.25 % as phosphine, at a
reported mass balance of 99.95 %. The balance script reconciles these three to 61.94 / 19.03 /
19.03 % (ASSUMED reconciliation) and prints both.

**Why the reconciliation.** Every stated reaction that makes phosphine makes exactly one phosphite
per phosphine, so a split with 0.46 points more phosphine than phosphite cannot be reproduced by
any combination of them. The difference, and the 0.06 points the assay leaves open, are inside the
patent's own mass-balance error. Taking the measured numbers and declaring the gap would be the
alternative; closing it makes the later element balance meaningful.

**Why R3 and not the sodium phosphite route.** US 4,379,132 A and US 4,552,737 A also write
`P4 + 4 NaOH + 2 H2O -> 2 Na2HPO3 + 2 PH3` and the hypophosphite-to-phosphite reaction
`NaH2PO2 + NaOH -> Na2HPO3 + H2`. In the mixed-alkali recipe the excess lime precipitates any
sodium phosphite as calcium phosphite and gives the caustic back
(`Na2HPO3 + Ca(OH)2 -> CaHPO3 + 2 NaOH`), so the net result is R3 with the caustic untouched. The
measured split supports treating the caustic-consuming phosphite route as negligible: it shows
*more* phosphine than phosphite, while that route and the hypophosphite decomposition both make
phosphite without phosphine.

**Why the alkali split is what it is.** All the caustic is taken to end as sodium hypophosphite
(R1). That fixes 2.43/4 = **60.75 %** of the phosphorus, against the **61.9 %** the patent measures
as hypophosphite — a 1.2-point difference that the brief books as calcium hypophosphite (R2),
converted to the sodium salt with soda ash (R7), exactly the step the patent describes. That the
recipe's caustic-to-phosphorus ratio lands within 1.2 points of the measured hypophosphite yield is
an independent consistency check of the recipe and the split; it was not built in.

**Assumptions (ASSUMED).** The reconciled split; that no caustic is lost to the phosphite route or
to free alkali in the filtrate; that R7 converts all the calcium hypophosphite; that the phosphite
hydrate is the sesquihydrate CaHPO₃·1.5H₂O the patents write.

## D-006 Hand balance per kg of product, and what closes (2026-12-27)

**Decision.** `scripts/p_balance.py` carries the brief's numbers. Basis: 1 kg of NaH2PO2·H2O
contained in the product solution. Run it with `cheme run scripts/p_balance.py`.

| in | g | out | g |
|---|---|---|---|
| white phosphorus (P₄) | 471.8 | product solution (47.9 wt%) | 2087.0 |
| caustic soda, 100 % | 370.1 | filter cake | 617.4 |
| hydrated lime, 100 % | 403.5 | phosphine | 98.6 |
| soda ash | 9.6 | hydrogen | 9.5 |
| water (incl. the caustic's and the slurry's) | 2744.1 | water evaporated | 1186.7 |
| **total** | **3999.1** | **total** | **3999.1** |

The cake is 426.4 g of CaHPO₃·1.5H₂O, 182.0 g of unreacted lime and 9.0 g of calcium carbonate,
dry basis. Extents per mole of P₄ charged: R1 0.6075, R2 0.0119, R3 0.3806, R7 0.0237; 0.785 mol of
the 1.43 mol of lime is consumed and 0.645 mol is excess.

**What the closure means.** Mass and the elements P, Na, Ca and C close to better than 1e-9 — a
real check, because each of those streams is fixed independently by the recipe, the split and the
reactions. **H and O close by construction**: the evaporated water is defined as what the water
balance leaves over. The brief says so rather than claiming a five-element check it has not earned.

**Assumptions (ASSUMED).** The excess lime leaves undissolved with the filter cake (it is
sparingly soluble; the patents remove only the *dissolved* calcium with bicarbonate), so no sodium
bicarbonate appears in the table — the dissolved calcium, and with it the bicarbonate use and the
residual carbonate in the product, is open item O-3. No cake wash, no filtrate recycle, no
mother liquor, no vent losses and no water with the solids. The product concentration (D-003). The
water in is the recipe's H₂O/P₄ = 40 and is read as the *total* water of the charge, including the
water of the 50 wt% caustic and of the lime slurry.

**Sensitivity worth knowing.** US 4,521,391 A reports the hypophosphite yield against dilution at a
fixed alkali ratio: 55.6 % at H₂O/P₄ = 35.4, 60.1 % at 38.5, 60.8 % at 40, 58.6 % at 47, 60.9 % at
50 and 56.6 % at 76. A 5-point change in yield moves the phosphorus feed by about 8 %, so dilution
and recipe are first-order for any later inventory.

## D-007 Block outline, reusable library units and utilities (2026-12-27)

Own work, in words; no flowsheet exists.

| block | what happens | state |
|---|---|---|
| B-1 phosphorus receipt and melting | white phosphorus stored and handled under water, melted, dosed hot and under an inert blanket | sourced in kind (US 4,552,737 A: molten phosphorus dosed over 0.5-0.75 h, nitrogen purge, steam sparge) |
| B-2 reaction | stirred, jacketed batch reactor, caustic/lime/water charged hot (80-100 C), phosphorus dosed, then about 2 h hold at 90-100 C, cooled to about 50 C | sourced |
| B-3 off-gas | phosphine and hydrogen to a burner and a scrubber; scrubber liquor a dilute phosphate/phosphoric acid effluent | sourced in kind (D-004), nothing sized |
| B-4 filtration | hot filtration (90-95 C) of calcium phosphite and excess lime, wash | sourced in kind; wash water not quantified |
| B-5 calcium removal | sodium bicarbonate on the dissolved lime, soda ash on the calcium hypophosphite, second filtration of calcium carbonate | sourced in kind; only the soda ash is quantified (D-006) |
| B-6 concentration | vacuum evaporation to the product concentration; 1.19 kg of water per kg of monohydrate | evaporation sourced in kind, the amount ASSUMED from the product spec |
| B-7 (outside) | crystallisation, centrifuging, drying, packing | outside the boundary (D-003) |

**Reusable from this library** when a flowsheet is built: `chlor-alkali-1` for the 50 wt% caustic,
`hydrated-lime-1` and `lime-1` for the lime, `soda-ash-1` for the soda ash,
`sodium-bicarbonate-1` for the bicarbonate, `waste-incineration-1` as the pattern for the off-gas
burner and `utility-wwtp` for the scrubber effluent; `phosphorus-pentoxide-1` and
`phosphorus-pentasulfide-1` as the precedent for handling molten white phosphorus and for an
entry whose phosphorus feed has no producer. Utilities needed but **not quantified**: steam
(reactor heating and the evaporator), electricity (agitation, filtration, vacuum), cooling water,
and nitrogen for the inert blanket.

## D-008 Hazards named for the later safety screen (2026-12-27)

Named, not assessed; no HAZOP, no consequence modelling, no exposure limits are quoted here because
none were read from an open source in this round.

- **White phosphorus** ignites in air by itself and is very toxic; the library already carries this
  feed in `phosphorus-pentoxide-1` and `phosphorus-pentasulfide-1`, whose notes say the same.
- **Phosphine** is very toxic. US 2,976,117 A records that the solid phosphine polymer formed below
  60 C decomposes slowly in air to the monomer and makes the product "extremely toxic"; the route
  chosen here runs at 95-100 C, above the window in which that polymer forms, which is one more
  reason to prefer it (D-001).
- **Hydrogen** leaves with the phosphine and is flammable; the off-gas line runs from a reactor at
  atmospheric pressure to a burner, so flashback and oxygen ingress are design questions.
- **The reaction itself**: US 4,552,737 A warns that higher caustic levels give a "potentially
  dangerous vigorous reaction" when the water-to-phosphorus ratio is below 40:1 — the dilution is a
  safety parameter, not only a yield parameter.
- **Solids**: the filter cake carries unreacted lime and phosphite and may hold occluded
  phosphorus; its route to disposal or recovery is unknown (O-3).

## D-009 Sources: what was read, and what may be reused (2026-12-27)

All sources are patents, read in full text at the URL given, on 2026-12-27. Patent text is not
copied into this repository: the facts below are restated in our own words with the source, as
CLAUDE.md and CONTRIBUTING.md require. The encyclopedia article named in issue #1458
(doi:10.1002/14356007.a19_527) is **not read and not used**; it stays a pointer, and no number in
this folder comes from it.

| source | read | what it gives this brief | reuse |
|---|---|---|---|
| US 4,552,737 A, Stauffer Chemical, W. E. Estes, filed 1984-01-13, granted 1985-11-12 | full text, 2026-12-27 | the commercial batch process in words; the prior-art recipe 1/1.99/1.43/35.4 and its 50-55 wt% yield; Example 1's recipe 1/2.43/1.43/40 at 95-100 C and its split 61.9 / 18.79 / 19.25 % at a 99.95 % mass balance; the workup with bicarbonate and soda ash; the dilution safety warning | facts and numbers restated, cited; no text, table or figure copied |
| US 4,521,391 A, Stauffer Chemical, W. E. Estes, filed 1984-01-13, granted 1985-06-04 | full text, 2026-12-27 | the five main reactions as the patent writes them; the same commercial description; the yield-against-dilution series (55.6 to 60.9 %); Example 1's split 65.3 / 16.4 / 20.2 %; the burner-scrubber assay as P₂O₅ | same |
| US 4,379,132 A, FMC, D. C. Annarelli and R. E. Hall, filed 1982-08-05, granted 1983-04-05 | full text, 2026-12-27 | the three disproportionation equations and the hypophosphite-to-phosphite reaction above 85 C; why the lime is there; the Piesteritz/German route through CO₂; calcium removal by phosphoric acid and sodium-form ion exchange; yields 33-42 % from sludge or yellow phosphorus at low Na/P | same |
| US 5,225,052 A, Rinkagaku Kogyo, T. Takeuti et al., filed 1991-05-29, granted 1993-07-06 | full text, 2026-12-27 | the caustic-only route and that the phosphite can reach 50 % of the phosphorus; a continuous reactor-ageing-decanter train with the unreacted phosphorus settled and recycled; electrodialysis with univalent-anion-permselective membranes at 1-3 A/dm², which separates hypophosphite from phosphite and makes sodium phosphite a saleable co-product; that 0.01-0.2 mol of lime per gram-atom of phosphorus already raises the hypophosphite yield | same |
| US 2,976,117 A, La Fonte Electrique, R. Pahud, filed 1956-07-23, granted 1961-03-21 | full text, 2026-12-27 | the emulsion route at 40-50 C with over 70 % of the phosphorus as hypophosphite; the solid phosphine polymer formed below 60 C and its destruction at 85 C; why mixed alkali separates the phosphite in situ; organic acids as solution stabilisers | same |
| US 2,938,770 A, La Fonte Electrique, R. Pahud, filed 1958-06-02, granted 1960-05-31 | full text, 2026-12-27 | purification by adding calcium hypophosphite made on a cation exchanger, so no foreign anion enters; that calcium hypophosphite cost about twice sodium hypophosphite then | same |
| US 4,258,022 A, Hoechst, G. Heymer et al., filed 1979-09-12, granted 1981-03-24 | full text, 2026-12-27 | the alcohol-modified alkaline route: phosphorus, 70 % caustic and C5-C10 alcohols with a surfactant give 87-95 vol% phosphine and sodium phosphite, 27-34 % of the phosphorus as PH₃, in a two-reactor continuous pilot plant | same |
| US 3,371,994 A, Hooker Chemical, E. J. Lowe and F. A. Ridgway, filed 1963-04-01, granted 1968-03-05 | full text, 2026-12-27 | the acid route: phosphorus and water refluxed in phosphoric acid at 275-285 C in a graphite reactor; 94-95 vol% phosphine; up to the theoretical 62.5 % of the phosphorus as PH₃, the rest as orthophosphoric acid; white phosphorus converts in situ to a reactive red phosphorus | same |
| US 5,216,099 A, National Starch, 1993 | not read for this brief | named only because `chemicals/chemicals.yaml` and `polyacrylic-acid-1` take the solution composition 36.8 : 40 from its Example 1 | cited as the registry's source, no new fact taken |
| Ullmann's *Phosphorus Compounds, Inorganic*, doi:10.1002/14356007.a19_527 | **not read** | nothing | not used; a pointer in issue #1458 only |

## Open items (what a later entry must close)

| id | open item | why it is open |
|---|---|---|
| O-1 | registry entries and grades for crystalline sodium hypophosphite monohydrate, and for phosphinic (hypophosphorous) acid | only the solution mixture exists; adding them is a registry change, out of scope for this brief |
| O-2 | a registry entry for phosphine, and for calcium and sodium phosphite | the cake and the off-gas cannot be named as flows until then; they appear in the text only |
| O-3 | dissolved calcium after filtration: sodium bicarbonate use, the residual carbonate in the product, and the route of the filter cake (disposal, lime recovery or a phosphite product) | no open source read gives a quantity; the balance therefore stops at the soda ash |
| O-4 | the phosphine: burnt with heat and acid recovery, purified to a product, or recycled to hypophosphite with hydrogen peroxide (a route to check in US 4,374,816 A, not read) | 19 % of the phosphorus and the largest single lever on the inventory |
| O-5 | utilities: steam for the reaction and the 1.19 kg of evaporation, electricity, cooling water, nitrogen | nothing was read that gives any of them; a later entry must compute them |
| O-6 | capacity and a production figure from an open source | none found; D-002's 5 kt/a is ASSUMED |
| O-7 | the caustic-only route with electrodialysis (US 5,225,052 A) as the variant that sells the phosphite | needs membrane area, current and stack data no open source gives per tonne |
| O-8 | the emulsion route's >70 % yield (US 2,976,117 A) against its phosphine-polymer risk | would change the phosphorus feed by about 15 % |
| O-9 | a safety screen for white phosphorus, phosphine and hydrogen, with sourced properties and limits | no open safety source was read in this round |
| O-10 | coverage, benchmarks and `REFERENCE.md` | a brief reaches no coverage tier and has no KPI, so it is registered nowhere outside the issue forms; the entry that builds the flowsheet does that |

## Next bounded step

**One step, Tier 2 target:** a balanced concept PFD of blocks B-2 to B-6 at the capacity of D-002,
built on the recipe and split of D-005, with the filter cake and the off-gas as explicit streams
and with O-3 and O-5 closed (or kept as declared gaps). That needs, first, the registry entries of
O-1 and O-2, because the flowsheet cannot name phosphine or the phosphite cake today; and it needs
a decision on O-4, because the phosphine's fate sets both the off-gas treatment and whether the
plant has one product or two. A later step, not this one, would add crystallisation and drying and
so serve the plating trade's solid grade.
