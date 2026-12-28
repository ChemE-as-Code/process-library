# Polysulfide rubbers

**First model proposed for [#1550](https://github.com/ChemE-as-Code/process-library/issues/1550)**: the liquid, thiol-terminated grade used in sealants. Bis(2-chloroethyl) formal reacts with aqueous sodium polysulfide of rank 2.25 in a magnesium hydroxide dispersion. The high polymer is washed as a latex, split with sodium hydrosulfide and sodium sulfite, coagulated with acid, washed and dried under vacuum. Solid gum and aqueous dispersion are variants of the same plant.

This is an unreviewed brief. No process ID is reserved; maturity and review are *not assessed*. Numbers in parentheses such as (1) point to the source register. Column and line references are to the patents. Values without a source are marked **ASSUMED** or left **OPEN**.

**Main finding:** the brine decides this process, not the drying. One tonne of polymer comes with about 0.77 t of sodium chloride and 0.31 t of sulfur in dissolved salts, in several tens of tonnes of water. Drying the polymer evaporates only about 0.1 t of water.

## Product and route decision

| Form | Decision | How it differs |
| --- | --- | --- |
| Liquid, thiol-terminated | **Reference case** | Full sequence, with splitting down to a molecular weight of about 500–12,000 (1, col. 9, ll. 43–48) |
| Solid gum, thiol-terminated | Variant | Same train with less splitting agent; molecular weight 15,000–75,000 (1, col. 18, ll. 32–36) |
| Solid gum, hydroxyl-terminated | Variant, **OPEN** | Named in #1550. None of the patents read here describes it. The unsplit polymer of (1) is a tough, hard-to-process rubber (col. 17, ll. 41–50), so this grade needs its own source |
| Aqueous dispersion | Variant | Stop after splitting and washing; do not acidify or dry. (1) states that the split latex can be kept and used as a coating (col. 17, ll. 58–64). Solids content and stabiliser OPEN |

The liquid grade is the reference for three reasons:

1. It feeds the main outlet, sealants ([#1360](https://github.com/ChemE-as-Code/process-library/issues/1360)).
2. It uses every operation, so the other forms follow by removing steps.
3. It has the best open evidence: a recipe in (1) that the patent says comes from plant practice (col. 11, ll. 62–70), and a laboratory batch in (2) with measured yield and chloride.

### Alternative chemistry

| Route | Status | Trade-off |
| --- | --- | --- |
| Polysulfide, then splitting with NaHS + Na2SO3 | **Reference case** | (3) calls this the more common reagent pair (col. 2, ll. 11–14). High salt and water use |
| The same, splitting with sodium dithionite | Variant | (2) prefers it (col. 5, ll. 26–32). Dithionite belongs to [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248) |
| NaHS + sulfur with a phase-transfer catalyst | Variant | Makes the liquid directly, with no solid polymer and no splitting step (3, col. 2, ll. 32–47). Uses a large NaHS excess and gives off hydrogen sulfide |
| Longer chlorinated formals mixed into the monomer | Variant | Chloride per kg of polymer fell by 25 and 41% in (2, col. 7, ll. 49–54). The polymer changes too: more oxygen, less sulfur |

## Overlap with the library

`coverage.yaml`, `chemicals/chemicals.yaml` and `processes/` hold no polysulfide rubber, bis(2-chloroethyl) formal, ethylene chlorohydrin, sodium polysulfide or sodium hydrosulfide.

| Feed or neighbour | Library position |
| --- | --- |
| Bis(2-chloroethyl) formal | **No producer.** Buy it in. It is made from ethylene chlorohydrin and formaldehyde: `formaldehyde-1` exists, ethylene chlorohydrin is the gap |
| Sodium polysulfide, rank 2.25 | **Only partly covered** by the [#1707 brief](1707-sodium-hydrosulfide-polysulfides.md); see below |
| Sodium hydrosulfide, for splitting | Covered by the reference case of #1707. A brief, not a process |
| Sulfur | `sulfur-recovery-1` |
| Caustic soda | `chlor-alkali-1` |
| Sodium sulfite | `sodium-sulfite-1` |
| Sodium sulfide | [#1364](https://github.com/ChemE-as-Code/process-library/issues/1364) |
| Acetic acid | `acetic-acid-1` |
| 1,2,3-Trichloropropane | By-product of `epichlorohydrin-1`, in an impure organic phase sent to oxidation there. Purity for this use OPEN |
| Magnesium chloride | Chemical entry only, no producer |
| Polyphenylene sulfide [#1151](https://github.com/ChemE-as-Code/process-library/issues/1151) | Similar chemistry with a salt by-product, but a separate process |
| Silicones [#1237](https://github.com/ChemE-as-Code/process-library/issues/1237) | Competing sealant binder, no process link |
| [Rubber finishing brief](1524-rubber-finishing.md) | Not reusable for the liquid grade: no crumb, no solvent. It may help the gum |

Sealant compounding (#1360) and making the monomers are out of scope. Parent trackers: [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174).

**Where the polysulfide comes from.** #1707 describes a sulfur-and-caustic solution of average formula Na2S4. That is the wrong rank for this recipe and it brings thiosulfate with it. The 6.71 kmol of Na2S2.25 needed per tonne of polymer could be made on site in three ways (calculated, ideal reactions):

| On-site route | Feeds per tonne of polymer | Thiosulfate formed |
| --- | --- | ---: |
| Na2S + 1.25 S | 524 kg Na2S, 269 kg S | 0 |
| NaHS + NaOH + 1.25 S (**proposed**) | 376 kg NaHS (836 kg at 45 wt%), 268 kg NaOH, 269 kg S | 0 |
| 3 NaOH + 3.25 S | 805 kg NaOH, 699 kg S | 530 kg |

The second route is proposed because #1707 supplies its feed. The third would add 530 kg of thiosulfate to the brine.

## Boundary and basis

| Item | Basis |
| --- | --- |
| Functional unit | 1 t of dry liquid polymer, loaded |
| Product | Repeat unit C5H10O2S2 (166.26 g/mol) with –SH chain ends, number-average molecular weight 4,500, 0.5 mol% branching agent on formal. The recipe in (1) gives 4,000–5,000 (col. 19, ll. 7–10). Viscosity, thiol and water limits OPEN |
| Monomer | Balance uses pure formal. The laboratory product in (2) held 80% formal and 20% homologues (col. 6, ll. 36–38) |
| Capacity, hours, site | OPEN, for the maintainer to agree |
| Inside | Polysulfide make-up, dispersion, batch reactors, latex settling and washing, splitting, coagulation, polymer washing, vacuum drying, vent scrubbing, brine segregation and pretreatment |
| Outside | Monomers, other bought chemicals, compounding, final brine disposal, central utilities |

## Chemistry

1. **Dispersant:** MgCl2 + 2 NaOH → Mg(OH)2 + 2 NaCl
2. **Growth:** n ClC2H4OCH2OC2H4Cl + n Na2Sx → (–C2H4OCH2OC2H4–Sx–)n + 2n NaCl
3. **Removing labile sulfur:** chain links longer than two sulfur atoms lose the extra atoms to a wash with sodium disulfide.
4. **Splitting** (1, col. 10, ll. 39–42): –RSSR– + NaHS → –RSH + NaSR– + S, then S + Na2SO3 → Na2S2O3
5. **Acidification:** –RSNa + acetic acid → –RSH + sodium acetate; Mg(OH)2 dissolves as magnesium acetate

**Rank.** Rank x is the average number of sulfur atoms per sodium polysulfide unit. The liquid recipe uses **x = 2.25** (1, col. 18, ll. 39–41). Patent (2) most prefers 2.2–2.5 (col. 4, ll. 3–6) and its batches used 2.4 (col. 6, l. 42). The finished polymer keeps two sulfur atoms per link, so everything above two leaves in the brine. At rank 2.25 the polymer first formed carries 52 kg of such sulfur per tonne of product. At rank 4, used for the solid-grade recipe in (1, col. 16, ll. 70–71), it would carry 413 kg.

**Polysulfide excess.** The recipe charges 8.4 mol of polysulfide for 8.06 mol needed by the chlorine: **4.2% excess** (calculated). The solid-grade recipe works out at 19%.

**Molecular weight.** Each split makes one more chain. The least NaHS needed is 1/n mol per repeat unit for chains of n units (1, col. 10, ll. 65–72). At 4,500 g/mol, n is 27, so the minimum is 0.037 mol. The recipe uses 0.10 mol, with 0.55 mol sulfite. (1) explains that open vessels let in air, which consumes reagent, so plants overdose (col. 11, ll. 48–62). Doubling the NaHS at the same sulfite lowered the molecular weight to about 1,200 (col. 19, ll. 23–50).

## Operating evidence

Reported values, not design values. Temperatures in (1) are converted from °F.

| Step | (1) Example XII, plant practice | (2) Examples B1 and B3, laboratory |
| --- | --- | --- |
| Start of reaction | 85 °C | 88 °C |
| Halide addition | About 1 h; reaction heat raises the batch to 99 °C | 1 h at 88–92 °C |
| Hold | 60 min at 100 °C | 30 min at 88–92 °C |
| Removing labile sulfur | Na2S2 solution, 30 min at 85 °C, after a wash | Na2S solution, 2 h at 100 °C |
| Splitting | NaHS + Na2SO3, 60 min at 82 °C | Dithionite, caustic and bisulfite, 30 min at 98 °C |
| Washing | Repeated settling and decanting | Several times at 50 °C |
| Coagulation | Acid to pH 4–5, then cold water washes | Acetic acid to pH 4–5 |
| Drying | Not given | 90 °C, 20 mbar |
| Molecular weight | 4,000–5,000 | 1,800–2,700 |
| Polymer yield | Not given | 93.7% of theory (B3) |
| Locator | Col. 18, l. 39 to col. 19, l. 10 | Col. 6, l. 41 to col. 7, l. 46 |

Reaction, sulfur removal and splitting take about 3.5 h in (1). Heating, settling and washing times are not given, so the **batch cycle is OPEN**. Washing by settling probably sets it.

## Screening balance per tonne of polymer

Based on the charges of Example XII in (1): 8 mol formal, 0.04 mol trichloropropane, 8.4 mol Na2S2.25, 2 mol Na2S2, 0.8 mol NaHS, 4.4 mol Na2SO3, and hydrated magnesium chloride at 48 lb per 8 lb-mol of formal.

**ASSUMED:**

- All chlorine reacts, and the yield of 93.7% from (2) applies. The lost 6.3% leaves as polymer in the washings.
- NaOH is the exact amount for the magnesium. The recipe's own 15 lb is 79% of that, the rest coming from the alkaline liquor.
- All labile sulfur goes into the disulfide wash, raising it to rank 3.0.
- Splitting stops at n = 27; the unused NaHS and sulfite stay unchanged. In practice air turns part of them into thiosulfate and sulfate.
- Acetic acid is the exact amount for the mercaptide ends and the magnesium. All dispersant is still present at that point.

| In | kg | of which S, kg |
| --- | ---: | ---: |
| Bis(2-chloroethyl) formal | 1,105.7 | – |
| 1,2,3-Trichloropropane | 4.7 | – |
| Na2S2.25 | 792.5 | 484.0 |
| Na2S2 | 175.9 | 102.4 |
| NaHS | 35.8 | 20.5 |
| Na2SO3 | 443.0 | 112.7 |
| MgCl2·6H2O | 38.3 | – |
| NaOH | 15.1 | – |
| Acetic acid | 36.9 | – |
| **Total, without process water** | **2,647.9** | **719.7** |

| Out | kg | of which S, kg |
| --- | ---: | ---: |
| Polymer product | 1,000.0 | 386.8 |
| Polymer lost to washings | 67.2 | 26.0 |
| NaCl | 774.5 | – |
| Excess Na2S2.25 | 32.1 | 19.6 |
| Spent disulfide wash, as Na2S3.0 | 227.5 | 154.1 |
| Na2S2O3 | 37.6 | 15.3 |
| Unused NaHS | 22.5 | 12.9 |
| Unused Na2SO3 | 413.0 | 105.1 |
| Sodium and magnesium acetates | 46.4 | – |
| Water from hydrate and neutralisation | 27.2 | – |
| **Total** | **2,647.9** | **719.7** |

Mass, sulfur and sodium close to 0.0 kg on unrounded values. This checks the arithmetic, not plant performance.

**Independent check on salt.** Patent (2) measured 461.2 g of chloride in the waste water per kg of polymer (Table B3), equal to 760 kg NaCl per tonne. The balance gives 774 kg. The two agree within 2%, though they share the same yield.

**Salt per kg of polymer.** The reaction alone releases 2 mol NaCl per repeat unit: 0.70 kg NaCl per kg of polymer formed, or 0.75 kg per kg of product after the yield loss.

### Water and brine

| Stream | Water, t/t | Basis |
| --- | ---: | --- |
| Reaction water | 3.6 | Calculated from the 540 US gal in (1) |
| Disulfide solution | 0.8 | 2 molar in (1) |
| Washes | 33 | **ASSUMED**: 11 washes of 3 t each (3 after reaction, 3 after sulfur removal, 3 after splitting, 2 after coagulation) |
| **Total** | **about 37** | Average NaCl 2.1 wt% |

The wash total is the weakest number here. For comparison, the laboratory batch of the direct route in (3) used 13 L per kg of polymer in three washes (col. 10, ll. 13–21), with one salt-removal stage instead of four.

**Keep the first liquor separate.** Before washing, the latex holds about 19 wt% polymer in a liquor of 17.5 wt% NaCl. If it settles to 50 wt% polymer (**ASSUMED**), decanting removes 3.4 t of liquor with **76% of the salt**. Three washes then leave 0.4% of it. So about 0.6 t of the salt can leave in less than a tenth of the water. Countercurrent reuse of the later washes would cut the rest.

**Sulfur in the brine.** The brines carry 307 kg of dissolved sulfur per tonne of polymer:

| Species group | Sulfur, kg/t | Oxygen to reach sulfate, kg O2/t |
| --- | ---: | ---: |
| Polysulfides (reaction excess and disulfide wash) | 174 | 290 |
| Unused NaHS | 13 | 26 |
| Thiosulfate | 15 | 15 |
| Unused sulfite | 105 | 52 |
| **Total** | **307** | **383** |

Acetate, lost polymer and soluble organics add to this oxygen demand.

## Energy

| Duty | MJ/t | Basis |
| --- | ---: | --- |
| Evaporating water from the coagulated polymer | 254 | 111 kg water at 90 °C, 2,282 kJ/kg (6). Polymer enters the dryer at 10 wt% water, **ASSUMED** |
| Heating polymer and water from 20 to 90 °C | 138 | Polymer heat capacity 1.5 kJ/(kg K), **ASSUMED** |
| **Dryer, before losses** | **about 390** | |
| Heating reaction water from 20 to 85 °C | 980 | Before heat recovery |
| Heating nine washes from 20 to 50 °C | 3,400 | 27 t; the last two washes are cold. 50 °C from (2, col. 6, ll. 54–56) |

Warm wash water takes far more heat than drying, so washing also sets the energy use. If a latex at 50 wt% solids were evaporated instead of coagulated, the drying duty would rise to about 2,280 MJ/t. This is the reason to coagulate first.

At 20 mbar water condenses at 17.5 °C (6), so the dryer needs chilled water or a steam ejector ahead of the condenser. Vapour must go to the odour system.

The reaction is exothermic. In (1) it alone raises the batch from 85 to 99 °C during the feed. Ignoring heat losses and the cold feed, that is about 40 kJ per mole of formal, a rough indication only. A measured heat of reaction is **OPEN**. Agitation, vacuum and pumping power are OPEN too.

## Plant sequence and models

Polysulfide make-up → dispersant precipitation → halide feed to a stirred, cooled batch reactor → settling and washing → sulfur removal → washing → splitting → washing → coagulation → polymer washing → vacuum dryer → filter and storage.

- **Reusable operations:** stirred dispersion reactor, settling and decanting washer, acid coagulator, vacuum dryer, caustic scrubber.
- **Model form:** a batch recipe with stoichiometric reactors and set splits. Carry the polymer as a nonvolatile pseudo-component based on C5H10O2S2, with end groups counted separately.
- **Properties:** steam tables for the dryer. An electrolyte method is needed for the brine and for H2S release with pH. No kinetics, latex settling data or liquid–liquid data were found.
- **Construction materials:** OPEN. The service combines hot chloride brine, sulfide and acid at pH 4–5.

## Hazards and vents

- **Acid and sulfide must never meet.** The sulfide-bearing brines could release about 77 kg of hydrogen sulfide per tonne of polymer if acidified, and about 114 kg of solid sulfur (calculated). Wash the latex before adding acid, as Example XII does, and keep acid drains apart. Example XIII acidifies without that wash, so its vent must also handle the unused NaHS and sulfite.
- **Hydrogen sulfide.** The US general industry ceiling is 20 ppm (4). It can also form while polysulfide is made from NaHS; (3) reports bubbles believed to be H2S in both examples (col. 9–10) and advises a scrubber (col. 8, ll. 24–28).
- **Mercaptan odour.** (5) attributes the smell to low-molecular-weight thiols made from small dihalides (col. 1, ll. 45–51; col. 2, l. 65 to col. 3, l. 5). Dihalide purity therefore matters. Collect vents from splitting, coagulation, washing and drying; caustic scrubbing followed by oxidation is an **ASSUMED** starting point.
- **Chlorinated feeds.** Discarded bis(2-chloroethyl) formal is US hazardous waste U024 (7). The US workplace limit for 1,2,3-trichloropropane is 50 ppm (4), a legal limit and not a judgement of safety. Treat both as toxic until an owner reviews current classifications.
- **Runaway.** Unreacted halide that builds up in the batch can react at once. Feed rate must follow cooling and conversion.

## Open points

1. **Brine treatment, the main environmental item.** Options to compare: oxidation of sulfide and thiosulfate before discharge, recovery of a sulfur salt, and evaporation to solid salt. Discharge limits depend on the site. The BREF for polymers (8) names no polysulfide rubber process, so it gives no benchmark. A Russian patent on recycling waste water from this industry, RU 2437846 C1, turned up in a search but could not be opened. It is the first source to try next.
2. **Wash water:** number of washes, settled solids and countercurrent reuse. These drive water, heat and brine volume.
3. **Excess reagents.** Sulfite is charged at 15 times the splitting minimum. How much is needed with nitrogen blanketing?
4. **Batch time**, vessel size, heat of reaction and cooling limit.
5. **Solids content** of the working latex and of the dispersion product.
6. **Dispersant.** Acid turns the magnesium into a soluble salt that leaves with the brine. No recovery method was found. The amount is small, about 11 kg Mg(OH)2 per tonne.
7. **Molecular-weight control:** the effect of air, and the test that ends the split.
8. **Monomer supply:** purity of the technical formal, and whether ethylene chlorohydrin deserves its own candidate. The balance needs about 1.03 t of chlorohydrin and 0.19 t of formaldehyde per tonne of polymer at complete conversion.
9. **Hydroxyl-terminated gum:** route and demand.
10. **Patents.** (2) was granted in 2019 and may be in force. No legal review was made.

## Next deliverable

After the maintainer agrees the liquid grade, a capacity and a site: a block flow diagram with a batch schedule and the brines kept as separate streams, then a balanced PFD. The first number to improve is the wash water. No 3D work is proposed.

## Source register

Patent facts are restated in our own words. Patents (1), (2) and (3) were read as page scans from the USPTO; (5) as a PDF from Google. US patent text is generally free of copyright. Read status is given for each.

1. Patrick and Ferguson, Thiokol, [US 2,466,963 A, Polysulfide polymer](https://patents.google.com/patent/US2466963A/en), 1949. Columns 7–20 read. Main source for the recipe.
2. [US 10,179,838 B2, Low-salt process for the preparation of a polysulfide](https://patents.google.com/patent/US10179838B2/en), 2019. Description and examples read. Examples A3 and B3 are its comparison case, the conventional route.
3. [US 6,939,941 B2, Preparation of polysulfide compositions](https://patents.google.com/patent/US6939941B2/en), 2005. Columns 1–2 and 5–10 read.
4. US OSHA, [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Tables Z-1 and Z-2. US federal regulation, public domain.
5. Formosa Plastics, [US 5,432,257 A, Process for manufacturing a polysulfide polymer from the heavy ends waste of chlorinated hydrocarbon production](https://patents.google.com/patent/US5432257A/en), 1995. Columns 1–4 read. Used for odour only.
6. [CoolProp](https://github.com/CoolProp/CoolProp), water properties. MIT licence. Atomic masses are from [`chemicals`](https://github.com/CalebBell/chemicals), MIT licence.
7. US EPA, [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33), entry U024, CAS 111-91-1. Public domain.
8. European Commission, [Reference Document on Best Available Techniques in the Production of Polymers](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf), August 2007. Searched in full for polysulfide; the only match is a shortstop in styrene-butadiene rubber (PDF p. 151). No values used.
9. [Rubber, 7. Synthesis by Polyaddition, Polycondensation, and Other Mechanisms](https://doi.org/10.1002/14356007.o23_o04), Ullmann's Encyclopedia of Industrial Chemistry. Pointer from #1550, which cites sections 3.1–3.3 (pp. 705–708). Not accessed for this brief; no values used.

The Kirk-Othmer chapter named in #1550 was not accessed.

