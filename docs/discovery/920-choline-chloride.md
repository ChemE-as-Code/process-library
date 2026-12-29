# Choline chloride, 75 wt% aqueous solution, from trimethylamine hydrochloride and ethylene oxide

[Issue #920](https://github.com/ChemE-as-Code/process-library/issues/920) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: take the 75 wt% aqueous solution of choline chloride as the reference product and make it continuously
from an aqueous trimethylamine hydrochloride solution and liquid ethylene oxide.** It is the traded feed-additive grade,
all three feeds have library producers, and two patents give a complete continuous charge-to-product account that closes
in mass and in water. **A person should decide whether the entry is worth building** before any flowsheet work.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed
discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). US patents are cited as column:line, read from the
page images. **ASSUMED** marks a choice without a source, **OPEN** a gap, and *calculated* a value derived here. t is a
metric tonne. Abbreviations: TMA trimethylamine, TMA·HCl trimethylamine hydrochloride (trimethylammonium chloride),
EO ethylene oxide, CC choline chloride.

## Product and grade

Choline is sold as its salts, not as the free base. Choline chloride, CAS 67-48-1, C<sub>5</sub>H<sub>14</sub>ClNO (6, Annex),
is the volume salt. Two forms are traded:

| Form | Specification read | Reference case? |
| --- | --- | --- |
| **Aqueous solution** | EU feed additive **3a890i**: aqueous solution with **at least 74 % choline chloride**; active substance at least 99 % on the anhydrous basis; sum of ethylene oxide and 2-chloroethanol, expressed as ethylene oxide, **at most 40 mg/kg** of the active substance (6, Annex, as replaced by 7, Annex). One producer's feed-grade sheets name 70–72 % and **75–76 %** products, clear to light amber, pH 6.5–9.0, declared as choline chloride and water only (5, pp. 58 and 59) | **Yes, the 75 wt% grade** |
| **Solid on a carrier** | EU feed additive **3a890ii**: preparation with at least 50 % choline chloride, solid, same active-substance criteria (6, Annex; 7, Annex). The same producer's sheets give 60 ± 1 % and 70 % products on a vegetable carrier, at most 2.5 % water and at most 0.04 % trimethylamine (5, pp. 60 and 62) | No. Drying and carrier blending are **outside** the boundary below |

**Why the solution and not the dry grade.** The solution is what the reaction section delivers; the dry grade is the same
liquid plus an evaporation, a carrier and a dryer, which would be a second, separable unit. Fixing the boundary at the
graded solution keeps the chemistry and its water in one place. Which of the two forms sells more is **OPEN**: no split of
the market by form was found.

**Uses.** The reported uses are feed (the EU authorisation covers all animal species, 6) and, in the US reporting below,
petroleum-production processing aids and a fertiliser soil amendment (8, *Industrial Processing and Use*). Electronics and
drilling uses belong to the hydroxide and are not in scope here.

## Route screen

| Route | Demonstrated scale | Open data | Verdict |
| --- | --- | --- | --- |
| **A. TMA·HCl + EO, continuous, in water** | **Pilot to small plant for the continuous form; the feed combination is industrial.** (1, 1:20–31) calls trimethylamine + ethylene oxide + hydrochloric acid, at the time, the only economical way to choline chloride, but explicitly as **either** variant — TMA + EO to the base, then hydrochloric acid (route B), **or** TMA·HCl + EO (this route) — and adds that, as far as was known, **none of them had been carried out continuously**; (2, 1:8–11) calls TMA·HCl + EO the best way. The industrial evidence is for the shared feeds, not for a variant: the Verona, Missouri plant is described as using ethylene oxide, trimethylamine, hydrochloric acid and other materials to make choline chloride, choline bitartrate and choline dihydrogen citrate (9, p. 3), which names feeds and products only; the St. Gabriel, Louisiana "aqueous choline chloride plant", a joint venture operating since 1 July 2016 (10, p. 55), is the only site reporting **manufacture** of 67-48-1 to EPA (8, *Manufacture-Import*). The demonstrated scale of the selected continuous route is therefore the two patent plants below | Two complete continuous runs: a 250 L + 100 L two-zone pressure plant at 45 kg/h EO (1, 4:15–75) and a 10 L stirred vessel with a falling-film stripper at 0.855 kg/h EO (2, 4:28 – 5:43) | **Reference case** |
| **B. TMA + EO to choline base, then neutralise with an acid** | **Industrial for the feed combination, laboratory for the published examples.** It is the other variant (1, 1:24–29) covered by the same "only economical method" statement, so it shares A's industrial evidence and A's gap: which variant the operating plants use is not stated anywhere read. The worked examples read here are parts-by-weight laboratory ones (3, 3:17–45), used for the salts that have no hydrogen halide: citrate, bitartrate, phosphate, stearate, folate (3, 3:17 – 4:30) | Choline base at 40–45 % after vacuum removal of the excess TMA (3, 3:42–43); a 5–15 % EO excess is needed to consume the TMA (3, 2:25–27) | Alternative, and the way to the **bitartrate**. For the chloride it adds a neutralisation without removing a step |
| **C. TMA + ethylene chlorohydrin** | **Pilot or small plant.** A 42.5 lb (19.3 kg) chlorohydrin batch (4, 4:62) and a continuous proportionator (4, 5:36–60). Named in (1) as a known synthesis, not as the economical one (1, 1:14–24) | 1.05–1.2 mol TMA per mol chlorohydrin (4, 3:41); product 40–45 %, concentrated to 70 % (4, 2:39–40 and 2:54); yield 99.2 % of theory (4, 5:10–11) | Not pursued: it needs ethylene chlorohydrin, which the library does not make, and the chlorohydrin is the toxic impurity route A has to destroy. [Brief 914](914-chlorohydrins.md) covers the chlorohydrins and rejects the ethylene chlorohydrin route to ethylene oxide as obsolete |
| **D. Monochloroacetic acid + TMA + EO to betaine and choline chloride together** | **Industrial batch.** A 2,000 gallon reactor (5,095 lb MCAA, 5,155 lb TMA, 1,735 lb EO, 830 lb NaOH; 11, 5:30–54) and a 6,000 gallon glass-lined reactor (14,900 lb of 80 % MCAA, 15,020 lb TMA, 5,856 lb EO, 277 lb of 32 % HCl, cycle time 18 h; 11, 5:55 – 6:18) | Glass-lined vessels to keep iron out (11, 4:6–9), pH and temperature windows per step (11, 4:10–30), TMA/MCAA molar ratio 2.05–2.1 : 1 (11, 3:55–60) | Alternative **co-production**. Not the reference: it makes two products at once and its own numbers do not close, see below |

**Route D does not close on ethylene oxide.** Every choline chloride molecule needs one EO. In Example 2 the charge is
1,735 lb EO = 17.86 kmol, while the stripped product is 15,005 lb at 44.7 wt% choline chloride = 6,707 lb = 21.79 kmol
(*calculated* from 11, 5:30–54): **22 % more choline chloride than the EO allows**. Example 1 is 6 % over on the same test
(127 lb EO against 36.2 wt% of a 1,182 lb charge, 11, 5:1–27). Either the reported weight percentages include other
quaternary salts, or a charge is misprinted; the cause was not resolved. **Use route D for scale and conditions only, not
for a balance. OPEN.**

**What the industrial evidence covers, and what it does not.** Routes A and B share the feed combination TMA + EO + HCl,
and that combination is what the operating-plant sources show: (9, p. 3) lists the Verona site's feeds and its three
choline products, nothing about which variant is run or whether the chloride is made continuously, and (10, p. 55) gives
only the existence of an aqueous choline chloride plant. The 1968 statement that none of these methods had yet been run
continuously (1, 1:29–31) applies to both variants alike. So: **industrial scale is established for the shared feed
combination; the demonstrated scale of the selected continuous TMA·HCl route is the 250 L + 100 L plant of (1) and the
10 L unit of (2); which variant and which mode — batch or continuous — today's plants use is OPEN.**

**Scale of route A.** US reporting under TSCA gives a national production plus import volume for 67-48-1 of
5,000,000 – <10,000,000 lb (**2.27–4.54 kt**, *calculated* at 1 lb = 0.45359237 kg) for each of 2021, 2022 and 2023, and
10,000,000 – <50,000,000 lb (4.54–22.7 kt) for 2020 (8, *Nationally Aggregated Production Volumes*). **This band is not the
feed market**: the only reported industrial functions are petroleum-production processing aids and soil amendments, and the
one manufacturing site reports its own volume as confidential (8, *Industrial Processing and Use*, *Manufacture-Import*).
Feed-grade volumes are not visible in this data set. The plant inventories below are the better scale evidence.

**Plant inventories, Verona.** The site's risk management plan lists, for the single process "Choline, Salts",
**2,200,000 lb of ethylene oxide (998 t) and 1,400,000 lb of trimethylamine (635 t)** (9, p. 3, table; t *calculated*).
Those are inventories, not capacities, but they fix the order of magnitude of the site. **No capacity in t/a was found for
any choline chloride plant. OPEN.**

## Process of the reference case

Conditions are those of (1) unless marked. The two patents differ in pressure and in how the excess EO is recovered; both
are drawn here, because the choice is open.

```text
  hydrochloric acid --+
                      v
  TMA gas --------->[1 TMA.HCl make-up ]<---- recovered EO in TMA.HCl solution, from 4 (route 2)
                      |  aqueous TMA.HCl, pH about 5.5
                      v
  liquid EO ------->[2 Reactor ]   route (1): liquid full, no gas space, 60 C, 9-15 atm, 30-120 min
                      |            route (2): stirred, with a gas space, 50-70 C, about 1 atm, 60-90 min
                      v
                   [3 Finishing zone ]   route (1): unstirred tube, no back-mixing, 80-120 C, 20-30 min
                      |      |           route (2): falling-film column swept with N2, 40-90 C, <30 min
                      |      +-- strip gas (EO, TMA) -->[4 Absorber, washed with ]--> vent
                      |                                 [   fresh TMA.HCl solution]--+ (back to 1)
                      v
                   [5 Thin-film evaporator ]--> water vapour with the last excess EO, to recovery
                      |   (route 2 can omit it: it starts from a concentrated TMA.HCl solution)
                      v
                75 wt% choline chloride solution to storage
                      |
                      + - - - (outside this boundary) - - -> dryer, carrier blending, packing
```

1. **Trimethylamine hydrochloride.** Made in the usual way from aqueous hydrochloric acid and gaseous TMA (1, 2:57–60).
   The acid should be colourless, 15–38 wt% HCl, with at most 0.005 wt% iron, and the TMA more than 99 % pure (1, 2:61–64).
   (2) starts from a 50–75 wt%, preferably 68–72 wt%, TMA·HCl solution (2, 2:28–29).
2. **Reactor.** (1): a stirred vertical reactor kept **liquid full, with no gas phase anywhere**, 60–120 °C, preferably
   60–80 °C, at 5–20 atm, preferably 9–15 atm, 30–120 min (1, 3:5–9 and 3:17–18). The EO is fed as a liquid in slight
   excess, 0.1–10 wt%, preferably **1–2 wt%** over stoichiometry (1, 3:13–14). (2) runs the same chemistry at essentially
   atmospheric pressure in a stirred vessel **with** a gas space, 30–100 °C, preferably 50–70 °C, 60–90 min, at an EO
   partial pressure of 0.5–2 atm and a 2–18 mol%, preferably 4–10 mol%, EO excess (2, 2:28–41 and 3:11–14); the walls above
   the liquid must be wetted at least every 10 s, or a brown condensate forms there and discolours the product
   (2, 2:21–25). The reaction is exothermic and the reactor is cooled (1, 3:1–5).
3. **Finishing.** (1) passes the mixture through a second, unstirred, gas-free zone at 80–120 °C for at most 40 min,
   normally 20–30 min, which completes the reaction and destroys the ethylene chlorohydrin (1, 3:53–57). (2) uses a packed
   falling-film column at 40–90 °C and at most 30 min, swept with nitrogen, which does the same and strips out the EO and
   residual TMA in one operation (2, 2:5–11 and 3:46–55).
4. **Recovery.** (2) washes the strip gas with fresh TMA·HCl solution, which then becomes feed, and deliberately recovers
   only 40–80 % of the EO so that trace by-products do not build up in the loop (2, 3:57–65).
5. **Concentration.** (1) evaporates part of the water and the last of the excess EO in a thin-film evaporator heated with
   steam, and sets the product strength by the evaporation temperature (1, 3:60 – 4:10). (2) leaves the column with a
   60–80 % solution directly, because it starts from a concentrated TMA·HCl solution (2, 4:1–5).

**Design tensions the sources state.**

- **Colour against chlorohydrin.** Ethylene chlorohydrin forms from EO and hydrochloric acid and is toxic, so it must be
  kept low; hot hydrolysis removes it but darkens the product, and colour rises with both temperature and EO excess
  (1, 2:9–28). Steps 2 and 3 exist to break that trade-off.
- **Over-ethoxylation.** Several moles of EO can add to one mole of TMA or of water, giving polyoxyethylene compounds
  (1, 2:26–29).
- **Iron.** The acid specification limits iron to 0.005 wt% (1, 2:62); the betaine/choline patent requires glass or
  glass-lined reactors to keep iron out (11, 4:6–9).
- **Gas space.** (1) removes it to stop by-product formation; (2) keeps it and wets the walls instead, to avoid pressure
  equipment (2, 1:30–40 and 2:21–25). **Which is better for a new plant is OPEN.**

## Boundary

| | Streams |
| --- | --- |
| **In** | Hydrochloric acid, gaseous trimethylamine, liquid ethylene oxide; nitrogen if route (2) is chosen; steam, cooling water, power |
| **Product** | One stream: 75 wt% aqueous choline chloride solution to storage |
| **Waste and emissions** | Evaporator overhead (water vapour with EO), absorber or scrubber vent, condensate, equipment leaks |
| **Inside** | TMA·HCl make-up, reactor, finishing zone, EO recovery, evaporation, product storage |
| **Outside, counted later** | Making the acid, the amine and the ethylene oxide; utilities; treatment of the aqueous overhead |
| **Excluded** | Drying, carrier blending, the dry 60 % grade, packaging, distribution |

## Screening balance, per tonne of 75 wt% solution

**Molar masses** (g/mol, *calculated* from the atomic masses of `chemicals` 1.5.2, `chemicals.elements.periodic_table`:
C 12.0107, H 1.00794, N 14.0067, O 15.9994, Cl 35.453): choline chloride 139.624, TMA 59.110, HCl 36.461, EO 44.053,
water 18.015, 2-chloroethanol 80.514, ethylene glycol 62.068.

**Chemistry.** One reaction, no by-product at the ideal limit:

```text
(CH3)3N.HCl + C2H4O  ->  (CH3)3N(C2H4OH)Cl        and, upstream, (CH3)3N + HCl -> (CH3)3N.HCl

per t of dry choline chloride (calculated):
  TMA 423.4 + HCl 261.1 + EO 315.5 = 1000.0 kg      no by-product at the ideal limit
```

**Basis** (all *calculated*): 1 t of solution = 750 kg choline chloride = 5.3716 kmol; **ASSUMED** quantitative conversion
of the amine, as both patents report (see the checks below); **ASSUMED** 1.5 wt% EO excess, the middle of (1)'s preferred
1–2 wt%; **ASSUMED** the hydrochloric acid is `hydrogen-chloride-1`'s 33 wt%, which is inside (1)'s 15–38 wt% window
(1, 2:61–62); **ASSUMED** the excess EO leaves with the evaporator overhead and is not credited.

| In | kg/t solution | Out | kg/t solution |
| --- | ---: | --- | ---: |
| Trimethylamine | 317.5 | **Choline chloride solution, 75 wt%** | **1000.0** |
| Hydrochloric acid, 33 wt% | 593.5 | — of which choline chloride | 750.0 |
| — of which HCl | 195.9 | — of which water | 250.0 |
| — of which water | 397.6 | Water evaporated | 147.6 |
| Ethylene oxide (236.6 stoichiometric + 3.5 excess) | 240.2 | Ethylene oxide, excess, in the overhead | 3.5 |
| **Total** | **1151.2** | **Total** | **1151.2** |

**The water is what the acid strength decides.** The reaction makes no water and consumes none. All the water in the
product comes in with the acid, so the evaporation load is fixed by the acid: 147.6 kg/t at 33 wt%, 207.0 kg/t at 30 wt%,
69.5 kg/t at 38 wt% (*calculated*). At **43.9 wt% HCl the evaporator would not be needed at all** (*calculated*) — which is
how (2) avoids it, by starting from a 68–72 wt% TMA·HCl solution (2, 2:28–29) rather than from acid of library strength.
**Whether a 38 wt% acid feed is worth the extra absorption duty in `hydrogen-chloride-1` is OPEN.**

### How far to trust it

**Check 1, the 250 L plant of (1)** (charges at 1, 4:49–57; products at 4:73–75; analysis at 5:1–12). All results *calculated*:

| Quantity | From the patent | Molar amount |
| --- | ---: | ---: |
| HCl, in 122 kg of 30 % acid | 36.6 kg/h | 1.0039 kmol/h |
| Trimethylamine, >99 % | 59.5 kg/h | 1.0066 kmol/h |
| Ethylene oxide | 45 kg/h | 1.0215 kmol/h |
| Choline chloride | 140 kg/h | 1.0027 kmol/h |

- **Yield** 99.9 % on HCl and 99.6 % on TMA, which is the practically quantitative yield the patent claims (1, 4:74–75).
- **EO excess** 1.8 % over the HCl and 1.5 % over the TMA. The patent states its excess as a weight percentage of the
  stoichiometric ethylene oxide, which for ethylene oxide against itself is the same number as the molar excess, so this
  run sits inside its own preferred 1–2 % (1, 3:13–14).
- **Water closes independently.** In: 122 × 0.70 = 85.4 kg/h. Out: 200 kg/h of 70 % solution carries 60.0 kg/h, and the
  evaporator removes 25 kg/h (1, 4:73): 85.0 kg/h. Residual **0.4 kg/h, 0.5 % of the water**.
- **Mass closes to 0.3 %.** In 45 + 181.5 = 226.5 kg/h; out 200 (solution) + 25 (water) + 0.83 (excess EO) = 225.8 kg/h;
  open residual **−0.7 kg/h**.
- The 140 kg/h is read here as the **choline chloride**, so the solution is 200 kg/h. The patent's wording — 140 kg per
  hour of choline chloride, in the form of a 70 % solution — would also allow reading it as 140 kg/h of solution, but that
  reading breaks both the water and the mass closure, so it is rejected.
- **Product analysis** (1, 5:1–12): 25 APHA, density 1.096 at 15 °C, pH 7.6, 0.02 % ethylene chlorohydrin, 0.004 % ethylene
  oxide, 0.036 % TMA·HCl, and choline chloride 69.05 % by nitrogen against 69 % by chlorine — the two agree to 0.05 points.

**Check 2, the 10 L plant of (2)** (2, 5:19–43). All *calculated*: 2.56 kg/h of 70 wt% TMA·HCl = 1.792 kg/h = 18.75 mol/h;
EO 0.855 kg/h = 19.41 mol/h, a **3.5 % molar excess**, inside the patent's 2–18 % (2, 3:12–14); product 3.39 kg/h of
77 wt% = 2.610 kg/h = 18.69 mol/h, a **99.7 % yield** on the amine salt. Water in 0.768 kg/h against 0.780 kg/h in the
product: **12 g/h more water out than in (0.4 %)**, which the rounding of "77 %" covers. Mass in 3.415 kg/h against
3.39 kg/h of product plus the stripped volatiles, so this run is consistent but not an independent closure, because the
strip-gas stream is not weighed.

**Two patents, one answer.** The two plants differ by a factor of 50 in EO rate, run at 12 atm and at 1 atm, and recover the
excess EO differently, yet both report conversion of the amine salt above 99.5 %. That is the strongest support for the
quantitative-conversion assumption in the table.

**Not in the table, because no source gives them: OPEN.**

- **By-products.** Ethylene chlorohydrin reaches 1–3 wt% at the first reactor's outlet and is then destroyed (1, 3:25–26);
  (2) reports 0.1–0.5 wt% chlorohydrin and under 0.1 wt% glycol leaving the stirred vessel (2, 3:42–45). Neither gives a
  yield loss. An upper bound on glycol: if the entire 1.5 % EO excess hydrolysed, it would be **5.0 kg/t** (*calculated*).
  Polyoxyethylene heavies (1, 2:26–29) are not quantified anywhere.
- **Energy.** The latent heat of the 147.6 kg of evaporated water is **333 MJ/t (92.5 kWh/t)**: 2,256.5 kJ/kg at
  101.325 kPa and 99.97 °C, from `chemicals` 1.5.2, module `iapws`, `iapws95_Tsat` and `iapws95_properties`, i.e. IAPWS-95
  (R6-95(2018), Wagner and Pruß 2002, neither read here). **ASSUMED**: atmospheric pressure, no boiling-point rise from the
  salt, no feed preheating, no losses, no vapour recompression. Steam demand will be higher than this and is **OPEN**; so
  are the reaction heat and the cooling duty, the strip-gas rate, and all electricity.
- **Losses.** Both sources are patents reporting their own best runs. Vent, drain, start-up and off-grade losses are
  **OPEN, not zero**.

### Does the product meet today's specification?

The 1968 product analysis gives 0.02 wt% ethylene chlorohydrin in a 69.05 % solution = **290 mg/kg of active substance**,
or 159 mg/kg expressed as ethylene oxide (*calculated* from 1, 5:1–12, with the mass ratio EO/2-chloroethanol). The EU
limit is **40 mg/kg of the active substance** for the sum of ethylene oxide and 2-chloroethanol expressed as ethylene oxide
(7, Annex, footnote 1). The patent product is therefore about four times today's limit. (2)'s product reports both
chlorohydrin and glycol below its 0.1 wt% detection limit (2, 6:1–5), which is **not tight enough to decide**. A new design
must treat the chlorohydrin specification as a design constraint on the finishing zone, not as a given. **No open source
read here reports a modern plant's chlorohydrin figure. OPEN.**

**pH: route (2)'s product is off-specification as reported.** The chosen grade is pH **6.5–9.0** (5, p. 59). (2)'s
77 wt% product is reported at 15 APHA and a **corrected pH of 10.0** (2, 6:1–8; the electrode in the reactor reads 11.5,
corrected to 10.0, 2, 5:30–33), i.e. **above the grade window**, which is consistent with its deliberately alkaline
operation — it holds the reaction chamber at pH 11–12 to reach 99–100 % conversion (2, 2:60–64). (1)'s product is
pH 7.6 (1, 5:1–12), inside the window. So route (2) probably needs a small acid trim — hydrochloric acid, already on
site — before storage, a step neither patent describes and which is not in the boundary or the balance above:
**ASSUMED, and how much acid and where it goes is OPEN.** Whether acid added downstream of the stripper could re-form
ethylene chlorohydrin, with whatever ethylene oxide is left, is **OPEN** too, so the trim is not independent of the limit
above. (1)'s route raises no such question, which is one more argument in the choice of open decision 2.

## Hazards

**Not assessed.** What the sources do show:

- Ethylene oxide forms explosive mixtures with air, which is why the batch route had to purge the equipment with an inert
  gas every cycle (1, 1:31–36).
- Ethylene oxide and trimethylamine are both regulated substances with a 10,000 lb threshold under 40 CFR 68.130, and the
  Verona plant holds far more of each (9, p. 3). The plant's own worst-case scenarios in that plan are a release of
  190,000 lb of ethylene oxide from the largest vessel and an explosion of 160,000 lb of trimethylamine (9, p. 8).
- A real release occurred: about **1,290 lb (585 kg)** of ethylene oxide escaped on 8 April 2022 while a railcar was being
  emptied into storage (9, p. 6; kg *calculated*).
- Ethylene oxide is a hazardous air pollutant; the settlement that followed required a scrubber system, and a 2026
  performance test measured **99.95 % average destruction** over three runs on the two scrubber inlets (12, pp. 7–8).
- Ethylene chlorohydrin is toxic and its content in the product must be as low as possible (1, 2:17–20).
- The EU authorisation calls the active substance a potential skin and respiratory sensitiser, considers any skin or
  respiratory exposure a risk, and reaches no conclusion on eye irritation above 70 % strength (6, recital 4).

Relief design, the EO feed system, the gas space question of step 2 and the handling of trimethylamine are **not assessed**.

## Library links

| Entry | Link |
| --- | --- |
| [methylamines-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methylamines-1) | **Feed, and the binding one.** 0.318 t TMA per t of solution. Its 1.6 t/h of anhydrous TMA would carry **5.04 t/h of 75 % solution, 40.3 kt/a at its own 8000 h** (*calculated*). TMA is its smallest co-product, so a choline plant is a natural outlet for it |
| [hydrogen-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-chloride-1) | **Feed.** 0.593 t of 33 wt% acid per t of solution; 2.99 t/h at the scale above, **30 % of its 10 t/h** (*calculated*). Its acid strength is what sets the 147.6 kg/t evaporation load. Its iron content must be compared with the 0.005 wt% of (1, 2:62) |
| [ethylene-oxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-oxide-1) | **Feed.** 0.240 t per t of solution; 1.21 t/h, **6 % of its 20 t/h** (*calculated*). Its product is 99.998 wt% EO, well above the 99.5 % with at most 0.1 % aldehyde that (1, 2:53–54) asks for |
| [ethanolamines-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethanolamines-1) | **Closest neighbour.** Same chemistry class (EO added to an amine in water, liquid-full cooled reactor, excess amine) and the same EO supplier. Its reactor and its EO dosing rules are the ones to reuse |
| `lci/open/chemicals-feeds-c1.yaml`, `betaine-chloroacetic-acid-trimethylamine` | The library's **betaine** estimate already quaternises `methylamines-1`'s TMA with chloroacetic acid. Route D above makes betaine and choline chloride in one vessel, so a choline entry and that estimate would overlap if route D were ever chosen |
| `lci/mappings.yaml` | **No `choline` or `choline-chloride` entry**, and none for 2-chloroethanol. No library process makes or buys choline chloride, so this closes a downstream gap rather than duplicating one |
| `chemicals/chemicals.yaml` | No choline entry. A process would need one for choline chloride, and probably for TMA·HCl |

This brief changes none of those files.

## Open points and next step

**For a person to decide**

1. Is a choline chloride entry worth building? The case for it is that it would be a large, sourced industrial outlet for
   `methylamines-1`'s trimethylamine — not the only one the brief names, since route D's betaine co-production also
   quaternises TMA and the library already carries a betaine Tier-0 estimate on that chemistry — and that all three feeds
   are already in the library.
2. Pressure and liquid-full (1), or atmospheric with a wetted gas space (2)? Part of the same choice is the product pH:
   (1) reports 7.6, inside the 6.5–9.0 grade window, while (2) reports a corrected 10.0 and so would need an acid trim
   (ASSUMED, see the specification check).
3. Buy 38 wt% acid and shrink the evaporator, or take the library's 33 wt% and pay the 147.6 kg/t evaporation?
4. Stop at the solution, or include drying and the 60 % carrier grade as a second case?

**Data to find**

5. A capacity in t/a for any choline chloride plant, and a route-by-route share of world production.
6. The heat of reaction, the cooling duty, the steam and the power — none were found.
7. A modern 2-chloroethanol figure for a graded product, and what finishing conditions reach 40 mg/kg as EO.
8. Yields of the glycols and the polyoxyethylene heavies, and where they leave.
9. Vapour–liquid equilibrium and boiling-point rise for the choline chloride – water system, which the evaporator needs,
   and an electrolyte activity model for the quaternary salt solution.
10. Whether route D's published examples can be reconciled, and what the betaine/choline co-production costs or saves.

**Next deliverable, if point 1 is answered yes:** a block flow diagram of route A with a closed C, H, N, O and Cl balance,
the evaporator duty from a real property model, and one named sink for the evaporator overhead. Capacity, site and
operating hours are not set here.

## Sources

Opened 29 December 2026. The patents were read as page images and line numbers were taken from the printed margin markers.
Facts are restated in our own form; no text, table or figure is reproduced, and the diagram is our own. Citing a patent
implies no right to practise it.

| No. | Source | Read | Access and reuse |
| --- | --- | --- | --- |
| 1 | [US 3,373,201 A](https://patentimages.storage.googleapis.com/pdfs/US3373201.pdf), *Continuous process for the production of choline chloride*, C. Van Eygen, UCB S.A., granted 12 March 1968 | Whole patent, columns 1–6 | USPTO: text and drawings of US patents are typically free of copyright |
| 2 | [US 3,872,170 A](https://patentimages.storage.googleapis.com/pdfs/US3872170.pdf), *Continuous manufacture of an aqueous choline chloride solution*, H. Bosche and U. Soenksen, BASF AG, granted 18 March 1975 | Whole patent, columns 1–6 | As above |
| 3 | [US 2,774,759 A](https://patentimages.storage.googleapis.com/pdfs/US2774759.pdf), *Preparation of choline base and choline salts*, E. G. Blackett and A. J. Soliday, American Cyanamid, granted 18 December 1956 | Columns 1–4 | As above |
| 4 | [US 2,623,901 A](https://patentimages.storage.googleapis.com/pdfs/US2623901.pdf), *Production of choline chloride*, H. G. Klein and R. Kapp, Nopco Chemical, granted 30 December 1952 | Columns 1–6 | As above |
| 5 | [Petition to include choline as its salts, choline bitartrate and choline chloride](https://www.ams.usda.gov/sites/default/files/media/Choline%20Balchem%20Corp%20Petition.pdf), Balchem Corporation to the USDA National Organic Program, CBI-deleted copy, dated January 2011 | Item B.5 (p. 9) and the product specification sheets on pp. 58, 59, 60 and 62 | Published by USDA AMS, free to read. Used for product grades only; the manufacturing description in it is generic |
| 6 | [Commission Implementing Regulation (EU) 2026/164](https://eur-lex.europa.eu/eli/reg_impl/2026/164/oj) of 26 January 2026, renewal of the authorisation of an aqueous solution of choline chloride and a preparation of choline chloride | Recitals 2, 4 and 6, Articles 1–3, Annex | EUR-Lex, reusable under Decision 2011/833/EU with acknowledgement |
| 7 | [Commission Implementing Regulation (EU) 2026/2070](https://eur-lex.europa.eu/eli/reg_impl/2026/2070/oj) of 17 September 2026, correcting 2026/164 as regards 2-chloroethanol | Recital 2 and the replacement Annex with its footnote 1 | As above. **This Annex, not 6's, is the one in force** |
| 8 | [EPA TSCA Chemical Data Reporting, 2024 public CSV data](https://www.epa.gov/chemical-data-reporting/access-cdr-data) | The four CSV files, rows for CAS 67-48-1 | US federal work, no copyright asserted |
| 9 | [BCP Ingredients CAA 112(r) inspection report](https://www.epa.gov/system/files/documents/2022-09/BCP-Ingredients-CAA112r-Inspection-Redacted.pdf), US EPA Region 7, inspection 22MO0607, redacted | Pp. 3 (history of business and the RMP table), 6 (accident history) and 8 (worst-case scenarios) | As above |
| 10 | [Balchem Corporation Form 10-K for 2024](https://balchem.com/wp-content/uploads/2025/02/BCPC-2024-12.31-10-K-final.pdf) | P. 5 (Animal Nutrition and Health) and p. 55 (Note 7, the St. Gabriel joint venture) | Filed with the SEC and published by the company; facts restated only |
| 11 | [US 5,684,191 A](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5684191), *Process for the combined synthesis of betaine and choline chloride*, H. E. Bellis and others, DuCoa L.P., granted 4 November 1997 | Columns 1–6, with Examples 1 to 3 | USPTO, as above |
| 12 | [Ethylene oxide scrubber performance test report](https://www.epa.gov/system/files/documents/2026-08/ethylene-oxide-scrubber-test-report.pdf), LCH Consulting and Picarro for BCP Ingredients, test of 11 February 2026 | Pp. 7–8 (introduction and Table 1) | Published by US EPA, free to read. The report itself is a contractor document; only its measured destruction efficiency is used |

**Not read:** Ullmann, [Choline](https://doi.org/10.1002/14356007.a07_039), licensed; no value here comes from it. The EFSA
opinion behind 6 (doi:10.2903/j.efsa.2025.9264) is CC BY-ND, so no value is taken from it either; the Regulation states the
same specification. Library facts come from the `process.yaml` and `DESIGN.md` files of the entries named and from
`lci/mappings.yaml` and `lci/open/chemicals-feeds-c1.yaml`.
