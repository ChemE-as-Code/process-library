# Triphenylphosphine and tertiary phosphines · defined brief for #1656

**Proposed reference route:** chlorobenzene and phosphorus trichloride are dosed together into a
sodium dispersion in toluene at about 50 °C, the sodium chloride is filtered off, the toluene is
recovered and the triphenylphosphine (TPP, CAS 603-35-0) is distilled and flaked.

This is a P3 candidate ([#1656](https://github.com/ChemE-as-Code/process-library/issues/1656),
parents #306 and #174). It is a sourcing brief, not a design. No process ID is reserved, no
calculation maturity is claimed and nobody has reviewed it. Numbers in square brackets refer to the
[source register](#source-register). **ASSUMED** marks a value chosen here without a source.

## Product and boundary

| Material | Decision |
|---|---|
| Triphenylphosphine | Reference product |
| Sulfonated TPP (TPPTS, the water-soluble ligand) | Named variant that starts from finished TPP. The older method uses oleum at 18–40 °C for 15–63 h; the patent read here uses anhydrous sulfuric and orthoboric acid to limit oxidation [8] |
| Trialkylphosphines | Named variant with a different feed (phosphine gas) and no salt. It would need its own process folder |
| Phosphine oxides as products | **Outside**. TPP oxide appears here only as an impurity |
| Recycling TPP oxide to TPP | **Outside**, and worth its own candidate: a different feed, phosgene and aluminium |
| Quaternary phosphonium salts | **Outside**. `methyltriphenylphosphonium-bromide-1` already covers one, starting from TPP |

The boundary starts at delivered phosphorus trichloride, chlorobenzene, sodium and toluene, and ends
at packed flakes, sodium chloride brine, organic residue and treated vent gas. Making the three
reactants, using the TPP and treating the waste off site are outside.

## Route comparison

| Route | Published conditions and result | Salt and by-products | Assessment |
|---|---|---|---|
| **A. One pot: chlorobenzene and PCl3 into sodium in toluene** [1, 2] | 4 m³ vessel, 50 °C, 2–3 h dosing and 1–2 h hold, 91 % yield on PCl3 as stated, 99.2 % purity [1]. Laboratory runs with TPP dichloride as initiator: 93.5–96.2 % [2] | 1.34 kg NaCl per kg TPP; biphenyl | **Reference** |
| B. Two steps: phenylsodium first, then PCl3 [3] | Laboratory, 25 ± 5 °C, sodium of about 15 µm, 96.2 % yield at 97.5 % purity (Example 6) | Same salt as A | Main variant: starts in about 30 s and separates the two heat releases |
| C. Grignard: phenylmagnesium chloride and PCl3 [4, 5] | Reagent made from chlorobenzene at 130–135 °C, typically 77–95 % yield over some 15–20 h [4]. Reaction of organomagnesium chlorides with phosphorus halides is described in [5], but no yield for TPP was found | 0.278 kg Mg used and 1.089 kg MgCl2 formed per kg TPP | Not chosen: slow reagent step and no open TPP example |
| D. Reduction of TPP oxide [6, 7] | Phosgene to TPP dichloride, then aluminium powder at about 130 °C, 96 % yield [6]. BASF described its industrial use to OSPAR [7, Annex 2] | Aluminium chloride solution, CO2 | Recycling, not primary production |

The salt figures for A and C are stoichiometric. For trialkylphosphines, one open example adds
phosphine to ethylene at 90–110 °C and up to about 22 bar with an azo initiator, giving
triethylphosphine in 90 % yield on phosphine [9]. This radical addition does not give aryl
phosphines, so it cannot replace route A.

**Why route A.** It is the only route found with an open example at production scale (about 340 kg of
TPP per batch), which gives all three reactant quantities. It needs one reaction vessel, one solvent
and no ether. Its weakness is control. Comparative tests in [3] found a 45 min delay before reaction
and 87.3 % yield when both reactants were added together at 50 °C, and older practice ranged from 64
to 82 %. The initiator chosen therefore matters as much as the yield: [1] disperses the sodium with a
little TPP, while [2] reports a violent start with TPP and prefers TPP dichloride.

## Basis

| Item | Value | Basis |
|---|---|---|
| Functional unit | 1 t of distilled, flaked TPP at 99.7 wt%, at the plant gate | Purity from one supplier's specification: assay ≥ 99.7 %, chloride ≤ 15 ppm, melting point 79–82 °C [10]. That product is a powder; flakes at this purity are **ASSUMED**. A flake listing guarantees only ≥ 98.5 % by GC [11] |
| Capacity | 1500 t/a | **ASSUMED**. Europe made 3000–5000 t/a at three producers around 2000 [7, §2.1], so this is about one average producer. No current capacity was found |
| Operating time | 8000 h/a | **ASSUMED** |
| Geography | Western Europe | **ASSUMED**; the three producers in [7] were in Germany, Switzerland and the Netherlands |
| Phosphorus trichloride | Liquid, taken as pure | **ASSUMED** |
| Chlorobenzene | Liquid, dry, taken as pure | **ASSUMED**; water and dichlorobenzene limits open |
| Sodium | Delivered molten or as ingots, taken as pure | **ASSUMED**; calcium and oxide limits open |
| Toluene | Dry, recycled | Solvent from [1]; dryness limit open |

**Scale check.** One batch of [1] gives 336 kg of finished product on the balance below, so 1500 t/a
needs about 4460 batches, or one every 1.8 h. A cycle must exceed the 3–5 h of dosing and hold, so a
single 4 m³ vessel is not enough. The choice is several vessels, larger ones, or the continuous mode
that [1] demonstrates for a related phosphine.

## Process sequence

1. Melt and disperse sodium in toluene at about 100 °C under nitrogen, with a little TPP [1].
2. Cool to 50 °C. Dose PCl3 and chlorobenzene over 2–3 h, at a rate limited by cooling and only once
   the reaction has been shown to start. Hold for 1–2 h [1].
3. Filter off the sodium chloride and wash the cake with toluene [1].
4. Strip toluene from the cake, then destroy the remaining sodium and dissolve the salt in a separate,
   inerted water step (**ASSUMED**; [1] does not say what happens to the cake).
5. Evaporate and recycle the toluene [1].
6. Distil off light material including biphenyl (normal boiling point 527 K [12]), then distil the TPP
   (195–205 °C at 7 hPa [7, Annex 1]) from the heavy residue. Flake under nitrogen. This finishing
   step is **ASSUMED**; [1] sells the evaporated product at 99.2 %.

## Mass balance per tonne of product

Main reaction: `PCl3 + 3 C6H5Cl + 6 Na -> (C6H5)3P + 6 NaCl`

Side reaction: `2 C6H5Cl + 2 Na -> C12H10 + 2 NaCl`

Molar masses (kg/kmol): PCl3 137.324, C6H5Cl 112.556, Na 22.990, TPP 262.292, NaCl 58.440.

**Read from Example 1 of [1].** 200 kg PCl3, 490 kg chlorobenzene and 205 kg sodium are 1.4564, 4.3534
and 8.9169 kmol, so the charge is 1 : 2.989 : 6.123. The product, 345 kg at 99.2 %, holds
342.24 / 262.292 = 1.3048 kmol of TPP. That is a yield of 1.3048 / 1.4564 = **89.6 %** on PCl3. The
patent states 91 %; the gross 345 kg gives 90.3 %. This brief uses 89.6 %.

**Assumptions.** Distillation recovers 98 % of the TPP (**ASSUMED**). All chlorine ends as NaCl
(**ASSUMED**; the sodium is in 2.2 % excess over total chlorine, so this is possible). The excess
sodium reacts with water to NaOH and hydrogen.

**Arithmetic.**

- TPP in product: 997.0 / 262.292 = 3.8011 kmol; formed: 3.8011 / 0.98 = 3.8787 kmol
- PCl3: 3.8787 / 0.8959 = 4.3293 kmol
- Chlorobenzene: 4.3293 × 2.9891 = 12.9409 kmol; sodium: 4.3293 × 6.1225 = 26.5066 kmol
- NaCl: 3 × 4.3293 + 12.9409 = 25.9290 kmol; excess sodium: 0.5776 kmol

| In | kg | Out | kg |
|---|---:|---|---:|
| Phosphorus trichloride | 594.5 | TPP in product | 997.0 |
| Chlorobenzene | 1456.6 | Impurities in product | 3.0 |
| Sodium | 609.4 | Sodium chloride | 1515.3 |
| Water reacting with excess sodium | 10.4 | Sodium hydroxide | 23.1 |
| | | Hydrogen | 0.6 |
| | | TPP lost in distillation | 20.3 |
| | | Other organic by-products | 111.6 |
| **Total** | **2670.9** | **Total** | **2670.9** |

The residual is 0.0 kg (0.00 %), within the 0.5 % limit. **This closure is not evidence about the
by-products.** Their line is the phosphorus (0.451 kmol) and phenyl groups (1.305 kmol) that
[1] does not account for, less the 3.0 kg counted in the product. The phenyl to phosphorus ratio is
2.9, so much of it may simply be TPP lost with the cake. If every one of those phenyl groups formed
biphenyl it would be 101 kg, which is an upper bound. The only biphenyl measurements found are 0.1
and 0.2 wt% in crude TPP [2].

**Salt load.** 1515 kg of NaCl per tonne, against 1337 kg from the main reaction at full yield. As a
25 wt% brine (**ASSUMED**) it is 6.1 t and takes about 4.5 t of water, outside the table. The brine
also carries the caustic, toluene and organic phosphorus, so its outlet is a design issue.

**Solvent inventory.** Example 1 uses 1400 L of toluene. At 0.867 kg/L (**ASSUMED**) that is 3.61 t
per tonne of product. It is 1.36 times the reactant mass, slightly below the 1.5–5 times that the
same patent gives as its general range. The amount of wash is not stated; 25 % of the charge, the ratio
of [3], adds 0.90 t for **4.51 t circulating**. A 1 % loss (**ASSUMED**) is 45 kg of make-up per tonne.
Toluene enters and leaves unchanged and is not in the table.

## Utilities

**No open source for the steam, power, cooling or nitrogen use of a TPP plant was found.** Two
estimates from physical data show the scale; neither is a plant figure.

- **Toluene evaporation:** 4.51 t at 37 kJ/mol [12] is 1.8 GJ, or about 500 kWh of heat per tonne of
  product, before sensible heat, reflux, heat recovery and TPP distillation.
- **Reaction heat:** no open formation enthalpy for solid TPP was found, so the main reaction is not
  calculated. As a stand-in, the biphenyl side reaction releases about 370 kJ per mol of sodium, from
  the formation enthalpies in [12]. Applied to all the reacting sodium (**ASSUMED**), that is about
  9.7 GJ per tonne, or 300–450 kW for one 4 m³ batch over 3–2 h. Cooling is likely to set the dosing time.

## Overlap with the library

| Entry | What it supplies, and what it does not |
|---|---|
| `coverage.yaml` | No entry for TPP, phosphorus trichloride, chlorobenzene or sodium metal as products. TPP appears only inside other entries, for example as the ligand of the low-pressure oxo variant of n-butyraldehyde |
| `methyltriphenylphosphonium-bromide-1` | Consumes 0.744 kg TPP per kg of salt. Its own LCA study lists TPP as an unmapped gap (`lca/gaps.csv`) |
| `lci/mappings.yaml`, entry `triphenylphosphine` | The shared library build does map TPP: to an unverified background activity by default, and in the open variant to the Tier 0 estimate in `lci/open/chemicals-feeds-b.yaml` |
| That Tier 0 estimate | Same chemistry as route A at 100 % yield, with **ASSUMED** energy (5.56 kWh electricity, mostly for sodium, and 2.0 kWh steam heat per kg). It omits solvent and salt disposal. Against it, this brief needs 14 % more PCl3, 13 % more chlorobenzene and 16 % more sodium |
| `ibuprofen-1`, `oxo-butanols-1` | Use TPP as catalyst ligand. The make-up rate of `oxo-butanols-1` is unsourced and not in its inventory |
| `phosphorus-oxychloride-1` | Makes PCl3 as an internal stream only. It shows the chemistry but exports no PCl3 (#1138) |
| `phosphorus-tribromide-1` | Makes PBr3. It worked in place of PCl3 with phenylsodium (Example 4 of [3]), but it would replace cheap chlorine with bromine. Not a feed here |
| `phosphorus-pentasulfide-1`, `phosphorus-pentoxide-1` | Share white phosphorus as raw material (#1167). Neither product is a feed for TPP |
| `biphenyl-1` | Makes biphenyl from benzene. No credit is taken for the impure biphenyl here |
| `btx-1`, `asu-1` | Can supply toluene and nitrogen |

Two points for the owners of existing files, not changed here:

- `methyltriphenylphosphonium-bromide-1` (DESIGN.md SRC-9 and its LCA notes) names US 5,527,966 A,
  marked there as not read, as the lead for the sodium route. That patent is about reducing TPP
  dichloride made from TPP oxide [6]. Source [1] supports the sodium route.
- The comment in its `lca/mappings.yaml` says that TPP stays a gap, while the shared mapping names its
  `feed:PPH3` as a user.

## Hazards

- **Delayed start and runaway.** In a comparative test of [2], reactants accumulated for about an hour,
  then reacted violently. Part of the mixture was forced out through the condenser and ignited.
  Dosing must stop unless the start of reaction is confirmed.
- **Sodium** may ignite in air and reacts violently with water, giving hydrogen that ignites [13]. Hot
  sodium in toluene adds a flammable solvent. Water-based cooling of this vessel needs a specific review.
- **The filter cake** holds unreacted sodium and toluene. The water step produces about 0.6 kg of
  hydrogen per tonne of product and needs its own inerted vent.
- **Phosphorus trichloride** reacts violently with water and releases hydrogen chloride [14]. It must be
  kept apart from the water step.
- **Phosphine** is among the products when TPP is heated to decomposition [7, §3.2.2]. This matters for
  the hot distillation residue and for fires. Whether phosphine forms in normal operation is unknown.
- **TPP** is a skin sensitiser in animal tests, harmful if swallowed and not readily biodegradable
  [7, §§3.2.2–3.2.6]. Solids and dust need containment.

## Weakest numbers

1. By-products, 112 kg per tonne: found by difference, composition unknown.
2. Distillation recovery of 98 %, and whether distillation is needed at all.
3. Yield: one patent example, with a stated value 1.4 points above the recalculated one.
4. Reaction heat: based on a different reaction.
5. Solvent loss of 1 %, wash quantity and brine strength.
6. Production volume: more than twenty years old.

## Open questions

- Which route and initiator do present producers use, and do they run in batch or continuously?
- What are the reaction heat, start-up delay and safe accumulation limit? This needs calorimetry.
- What is in the residue, and how much TPP stays in the salt cake?
- What limits on oxide, chloride, sodium and metals do ligand and Wittig customers set?
- Can the brine go to chlor-alkali or sodium production, given its organic phosphorus?
- Which property data exist? Vapour pressures of TPP, its oxide and biphenyl under vacuum and TPP
  solubility in toluene are needed. An activity coefficient method for toluene, chlorobenzene and
  biphenyl is a reasonable start (**ASSUMED**), with the salt as an inert solid.

## Next deliverable

After a person accepts the route, boundary and basis: a block flow diagram with the mass balance above,
showing the toluene loop, the salt and sodium step, and the vent system. A balanced PFD should wait for
the reaction heat and by-product data. Phosphorus trichloride (#1138), chlorobenzene and sodium metal
have no producing process in the library and stay purchased feeds. No benchmark for energy use was found.

## Source register

All sources were accessed on 2026-12-28. Only facts are used, restated in our own words. Patent
documents are free to read; no open content licence is assumed for any source unless noted.

1. [US 3,723,536 A](https://patents.google.com/patent/US3723536A/en), BASF, 1973, columns 2–4 and
   Example 1. Full text read from the patent PDF. Main source for quantities.
2. [US 4,036,889 A](https://patents.google.com/patent/US4036889A/en), 1977, description, Examples 1–2
   and results table. Read in full text.
3. [US 4,212,831 A](https://patents.google.com/patent/US4212831A/en), Ihara Chemical, 1980, background,
   Examples 1, 4 and 6 and the reference example. Read in full text.
4. [US 2,795,628 A](https://patents.google.com/patent/US2795628A/en), Metal & Thermit, 1957, examples and
   claims 1–3. Read as machine-recognised text with errors; yield range approximate.
5. [US 2,912,465 A](https://patents.google.com/patent/US2912465A/en), Metal & Thermit, 1959, description.
   Partly read, as machine-recognised text. A text search found no TPP example.
6. [US 5,527,966 A](https://patents.google.com/patent/US5527966A/en), 1996, description and Example.
   Read in full text.
7. [OSPAR Commission, Background Document on triphenylphosphine](https://www.ospar.org/documents?v=6976),
   2003 (2005 update), publication 2005/169, §2.1 (p. 6), §§3.2.2–3.2.6 (pp. 8–12), Annex 1 (p. 17),
   Annex 2 (p. 19). Free to read. Copyright OSPAR; reproduction needs permission, so facts only.
8. [US 5,684,181 A](https://patents.google.com/patent/US5684181A/en), 1997, background and summary only.
9. [US 4,324,919 A](https://patents.google.com/patent/US4324919A/en), 1982, Example 1 (comparative).
   Examples partly read.
10. [Molekula, specification 23253991](https://molekula.com/specification/23253991.pdf), v1,
    6 October 2026. Read in full. Supplier copyright, facts only.
11. [Thermo Scientific, triphenylphosphine flake 99 %, A14089](https://www.thermofisher.com/order/catalog/product/A14089.30),
    specification block on the product page. Supplier copyright, facts only.
12. NIST Chemistry WebBook: [toluene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108883),
    [biphenyl](https://webbook.nist.gov/cgi/cbook.cgi?ID=C92524),
    [chlorobenzene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108907) and
    [sodium chloride](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7647145), phase change and formation
    enthalpy data. Free to read; single values only, NIST standard reference data terms apply.
13. [NOAA CAMEO Chemicals, sodium](https://cameochemicals.noaa.gov/chemical/7794), air and water
    reactions. Free to read, facts only.
14. [NOAA CAMEO Chemicals, phosphorus trichloride](https://cameochemicals.noaa.gov/chemical/4249), air and
    water reactions. Free to read, facts only.
15. [Phosphorus Compounds, Organic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a19_545.pub2),
    pub2, Sections 2, 4 and 5. Wiley, proprietary. Not opened for this brief; only the route summary in
    #1656 was used, as a pointer. **No number here comes from it.**
