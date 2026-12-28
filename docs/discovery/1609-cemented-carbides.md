# Cemented carbides (hard metals) · defined brief for #1609

[Issue #1609](https://github.com/ChemE-as-Code/process-library/issues/1609) · P3 · parents
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · `cemented-carbides` is a candidate name,
not a reserved process ID. No maturity is claimed. **Acceptance of this brief by a person is still open.**

**Boundary.** The process starts with purchased tungsten carbide (WC) and cobalt powders and ends with sintered parts.
Grinding and coating are options after that gate. Making the powders is out of scope:
carburisation to WC belongs to [#887](https://github.com/ChemE-as-Code/process-library/issues/887) and
[#1263](https://github.com/ChemE-as-Code/process-library/issues/1263), cobalt powder to
[#776](https://github.com/ChemE-as-Code/process-library/issues/776).

**Proposal.** Take one fine-grained grade with 6 wt% cobalt. Wet mill it in ethanol with polyethylene glycol (PEG),
spray dry in a closed nitrogen loop, press in dies, and sinter with liquid phase in a vacuum furnace with an argon
overpressure step. A patent example fixes the grade, the ethanol charge and the PEG charge [3]. Scrap rates and
plant energy have no equally good source.

Numbers in brackets refer to the source register at the end. "Calculated" values are our own arithmetic.

## Basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of accepted, as-sintered, uncoated parts at the plant gate | proposed |
| Grade | 6 wt% Co, 0.3 wt% Cr (added as Cr₃C₂), balance WC, WC grain about 0.8 µm | composition from [3], Example 1; carbide form of the Cr ASSUMED, as used in [4] |
| Capacity | 500 t/a of sintered parts | ASSUMED; for scale, US hard-metal output was about 5 500 t in 2004 [9] |
| Operating time | 6 000 h/a | ASSUMED |
| Geography | generic European site | ASSUMED; sets the cobalt exposure limit used below |
| Feeds | dry, sub-micrometre WC and cobalt powders, Cr₃C₂ powder, ethanol, PEG, nitrogen, argon | purity, oxygen and carbon limits open |
| Product state | dense solid parts at room temperature; porosity, hardness and grain limits not set | open |

**Inside:** weighing, wet milling, ethanol recovery, spray drying, pressing, green machining, pressing-aid removal,
sintering, dust filters and off-gas treatment. **Options, each its own case:** grinding, then coating.

**Outside, but linked:** powders, solvent, pressing aid, gases, electricity, and treatment of scrap, swarf and
filter dust. Titanium, tantalum and niobium carbide grades and nickel binders are later grades. Mixed carbides made
in a molten nickel bath are an upstream powder route. Melted hard-metal alloys and cermets
([#962](https://github.com/ChemE-as-Code/process-library/issues/962)) are other products.

## Route alternatives

| Choice | What the open sources show | Decision |
|---|---|---|
| **A. Ethanol and PEG, spray drying** | Producer patents name PEG as the general pressing agent, spray drying as the general drying method, and use ethanol in their examples [3, 4] | **Reference** |
| B. Hydrocarbon and paraffin wax | Heptane and hexane are called the most common liquids in [1]. Paraffin can be drained from the furnace as a liquid and collected [6] | Main variant: the wax can be recovered |
| C. Water with an oxidation inhibitor and wax | Batches up to 250 kg milled and sintered to specification [5] | Variant without solvent vapour. Water can oxidise the powder, so carbon and oxygen control are the test |
| D. Extrusion or isostatic pressing | Same powder line and furnace, other shaping step | Shape-dependent option for rods and large parts |

Milling can use ball mills or attritors; [5] gives recipes for both. We found no open comparison of A, B and C
for one plant, so the choice rests on the quality of the worked example, not on cost or energy.

## Process blocks

| Block | Conditions from open sources | Note |
|---|---|---|
| 1. Wet milling | 0.3 L ethanol per kg powder and 2 wt% PEG [3]. For a similar submicron grade: 3 h without WC, then 10 h with it, at 6 kg carbide balls per kg powder [4] | Batch. [3] mills 2 kg and [4] 20 kg, so scale-up is open |
| 2. Spray drying | 100 to 130 °C, nitrogen as the gas; 120 to 180 kg/h for a 2 m dryer [1] | Granules of about 0.1 mm [17] |
| 3. Solvent recovery | Condensation from the nitrogen loop; 95 % recovery is an assumption of [1], not a measurement | Ethanol and water form an azeotrope, so moisture build-up needs a purge or drying |
| 4. Pressing | 155 MPa with PEG alone in Example 1 of [3]; 18 % linear shrinkage is the usual tool design [3] | Calculated: (1 − 0.18)³ = 0.55, which matches the relative green density in Example 3 of [3] |
| 5. Pre-sintering, green machining | Optional | Green scrap can return to the mill |
| 6. Pressing-aid removal | 200 to 450 °C in flowing hydrogen for a paraffin grade [7] | Ramp, hold and gas demand for PEG are open |
| 7. Liquid-phase sintering | 1325 to 1475 °C is the usual range [8]. Example cycle: 75 to 100 min at 1400 °C under 250 psi (17 bar) argon [7] | Same furnace as block 6 |
| 8. Grinding (option) | On average 30 % of the carbide is removed for round tools [2] | Less for pressed inserts; no figure found |
| 9. Coating (option) | CVD example on a 6 wt% Co grade: 5 µm Ti(C,N) at 850 to 880 °C, then alumina at 1000 °C, from TiCl₄, CH₃CN, AlCl₃, CO₂, N₂ and H₂ [10] | HCl off-gas needs a scrubber. PVD belongs with [#1367](https://github.com/ChemE-as-Code/process-library/issues/1367) |

**Carbon balance is the key control.** Too little carbon gives brittle eta carbides, too much gives free graphite.
For 10.9 wt% Co the window between them is only about 0.16 wt% C [11]. Scaled with the cobalt content, our grade would
have about 0.09 wt% (ASSUMED scaling, to be checked with a W-C-Co phase calculation). Removing 0.1 wt% oxygen as CO
takes 0.1 × 12.011 / 15.999 = 0.075 wt% C, which is most of that window. So the oxygen content of the
powders must be a feed specification.

**Reaction.** Forming is physical. The main side reaction is oxide reduction, for example CoO + C → Co + CO.
There is no catalyst, conversion or selectivity to report.

## Mass balance per tonne of sintered parts

These rates decide the result, and only the first has a source:

- 2.5 % of the dried powder is not granulated and returns to the mill. [1] gives 0 to 5 %.
- 3 % of the pressed feed is green scrap and returns to the mill. ASSUMED.
- 2 % of the sintered parts are rejected and leave for recycling. ASSUMED.
- 0.5 % of the mill discharge is caught as dust and leaves for recycling. ASSUMED.
- The carbide balls add 1 kg of wear with the same composition as the grade. ASSUMED.

**Metal and carbide loop, kg** (calculated backwards from the product)

| Step | Arithmetic | Result |
|---|---|---:|
| Sintered parts before inspection | 1000 / 0.98 | 1020.41 |
| Feed to pressing | 1020.41 / 0.97 | 1051.97 |
| Dried powder | 1051.97 / 0.975 | 1078.94 |
| Mill discharge | 1078.94 / 0.995 | 1084.36 |
| Returned green scrap and fines | 31.56 + 26.97 | 58.53 |
| Fresh powder | 1084.36 − 58.53 − 1.00 | 1024.83 |

**Pressing aid.** 2 wt% on powder leaves 0.02 × 1020.41 = 20.41 kg in the furnace, plus 0.11 kg with the dust. The
returned scrap brings its own PEG back, so the fresh PEG is 20.52 kg.

**Ethanol.** The charge is 1084.36 × 0.3 = 325 L, or 256.7 kg at 0.789 kg/L (density ASSUMED). With 1 % lost at the
mill and 95 % of the rest recovered, both assumptions of [1], the loss is 2.57 + 12.71 = 15.27 kg. The inventory in
[1] has 59 kg/t of solvent loss, because it assumes a slurry with equal masses of solids and liquid mixture.

**Overall balance, kg per 1000 kg of accepted parts**

| In | kg | Out | kg |
|---|---:|---|---:|
| WC powder | 959.79 | Accepted sintered parts | 1000.00 |
| Cobalt powder | 61.49 | Sintered rejects, to recycling | 20.41 |
| Cr₃C₂ powder | 3.55 | Filter dust (metal and carbide), to recycling | 5.42 |
| Wear of the milling balls | 1.00 | PEG with the dust | 0.11 |
| Fresh PEG | 20.52 | PEG vapour and fragments from the furnace | 20.41 |
| Ethanol make-up | 15.27 | Ethanol to air or off-gas treatment | 15.27 |
| **Sum** | **1061.62** | **Sum** | **1061.62** |

It closes to 0.00 %, because it is built from its own loss rates. That shows consistent arithmetic, not a
measured plant yield. Left out: nitrogen, argon, hydrogen, and the CO from oxide reduction (1.75 kg per tonne if the
powder holds 0.1 wt% oxygen, ASSUMED). [1] finds about 130 kg/t of nitrogen make-up with an assumed 0.5 % loss.

**With grinding,** 1000 kg of blanks for round tools give about 700 kg of tools and 300 kg of carbide in the swarf [2],
so 1 t of ground tools needs about 1.43 t of blanks. This loss outweighs all the others.

**Sizing check (calculated).** 500 t/a needs 539 t/a of dried powder, or about 3 600 h/a on one 150 kg/h dryer. At
16 h per mill batch (13 h milling, 3 h turnaround ASSUMED) about 1.4 t of powder is in the mills at any time, with
about 8.7 t of balls.

## Screening energy

| Step | kWh/kg [2] | kWh per tonne |
|---|---:|---:|
| Powder milling | 2.00 | 2 000 |
| Forming (extrusion) | 0.30 | 300 |
| Sintering | 4.01 | 4 010 |
| **To the sintered blank** | **6.31** | **6 310** |
| Cylindrical and tool grinding | 0.28 + 8.53 | 8 810 |
| Blasting and coating | 0.59 + 1.69 | 2 280 |

These figures are for solid milling tools made in Germany. Use them only for screening, for four reasons:

- **Electricity or primary energy?** The paper states a primary energy factor of 1.8 for its calculations, but does
  not say whether the step table uses it. If it does, sintering is 4.01 / 1.8 = 2.2 kWh/kg of electricity.
- **They do not agree with the rest of the paper.** Its text gives 19.8 kWh/kg for sintering, with [1] and a general
  powder metallurgy paper as sources. For tool grinding it uses 6.98 kWh/kg in the final comparison, not 8.53.
- **The cycle is not given.** We found no open source that joins a sintering energy figure with its cycle and charge.
- **Drying is not listed.** Evaporating the 254 kg of ethanol takes 65 kWh/t from its heat of vaporisation of
  42.3 kJ/mol [12], without gas heating, fans or the condenser.

As a cross-check, [1] uses 11 kWh/kg (2 to 20) for the whole powder metallurgy phase. That range comes from powder
metallurgy in general, not from hard metals.

**Cycle length.** A semi-industrial vacuum furnace was run at 10 °C/min to 1250 °C, 3 °C/min to 1450 °C, 1 h hold,
and 15 to 20 °C/min down to 1200 °C [11]. That adds up to about 4.4 h (calculated), without pressing-aid removal or
final cooling. The cycle in [7] adds a hold of 200 to 250 min at 1000 °C. A total production cycle remains a gap.

Heating the solids to 1400 °C needs only about 0.11 kWh/kg (at 0.3 kJ/(kg K), ASSUMED). Most furnace energy
therefore goes to furnace parts, losses, cooling and pumps, and depends on how full the furnace is.

## Emissions, hazards and end of life

- **Cobalt and hard-metal dust.** The US National Toxicology Program lists cobalt-tungsten carbide powders and hard
  metals as reasonably anticipated to be human carcinogens. Powder handling has the highest airborne levels: weighing
  and mixing in one US plant averaged 32.7 mg/m³ of cobalt [9]. Weighing, mill charging, dryer discharge, pressing,
  green machining and grinding need enclosure and extraction.
- **Exposure limit.** Directive (EU) 2026/2450 sets 0.01 mg/m³ of cobalt for the inhalable and 0.0025 mg/m³ for the
  respirable fraction. Until 20 November 2032 the limits are 0.02 and 0.0042 mg/m³ [13].
- **Stack dust.** The 2001 EU reference document (BREF) considers 1 to 4 mg/Nm³ achievable with modern filters in
  hard-metal powder and carbide production [14]. The 2017 edition was not available to us.
- **Solvent.** Ethanol vapour is flammable. The dryer must stay inert, with oxygen monitoring. Mill filling and
  venting, the condenser purge and filter changes are the emission points.
- **Furnace off-gas.** PEG is expected to break down rather than distil (our judgement, no source read), so it goes to
  a thermal oxidiser. Burning 20.41 kg gives about 41 kg CO₂ (as C₂H₄O units, calculated). In variant B a wax trap
  comes first. Hydrogen, CO and pressurised argon are further furnace hazards.
- **Swarf.** Oily grinding sludge normally goes to chemical recycling, not back to the powder line [15].

**Recycling is the main end-of-life route.** A US study for the year 2000 reports that 35 % of cemented carbide scrap
was recycled chemically, 25 % by the zinc process, 5 % by other methods, and 35 % not at all [16]. The data are old
and national.

- **Zinc process:** molten zinc loosens the cobalt binder, vacuum distillation removes the zinc, and the powder goes
  back to milling with its cobalt. It needs clean, sorted scrap. Yield 97 to 98 % and 1.5 to 4 kWh/kg in [1];
  1.5 to 2.5 kWh/kg in [14].
- **Chemical route:** returns tungsten through ammonium paratungstate, at 2 to 11 kWh per kg tungsten in [1]. It
  accepts sludge. [1] says cobalt is typically not recovered.

The brief sends rejects and dust out at the gate without credit. A zinc unit would be a separate process.

## Overlap with the library

- [`coverage.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no cemented carbide,
  tungsten carbide or tungsten entry, and no process folder makes one.
- The open background has screening activities for
  [tungsten](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/feeds-w8c.yaml),
  [cobalt](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/consumables-w7.yaml) and
  [argon](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-feeds.yaml). None is WC powder, so
  carburisation must be added before a life cycle result. `asu-1` can supply nitrogen.
- [#1027](https://github.com/ChemE-as-Code/process-library/issues/1027) is the umbrella for hard materials.
  [#1220](https://github.com/ChemE-as-Code/process-library/issues/1220) (powder metallurgy) shares pressing and sintering,
  but has no reference part yet. [#1184](https://github.com/ChemE-as-Code/process-library/issues/1184) covers
  ceramic-metal systems.
- No duplicate was found among these, and no child issue is proposed.

## Next deliverable and gaps

**Next: one block flow diagram with this balance as its stream table,** plus a batch schedule for mills, dryer and
furnaces. A full inventory should wait for the first three gaps.

| Gap | Needed for |
|---|---|
| Plant scrap rates: green scrap, rejects, dust, ball wear | mass balance |
| Metered furnace energy with charge, cycle and gas use | energy, furnace count |
| Milling and drying energy on a stated basis, with measured solvent recovery | energy, emissions |
| Grinding loss for pressed inserts | finished-part case |
| W-C-Co phase calculation at 6 wt% Co, and powder oxygen data | carbon control, feed specification |
| PEG breakdown products and burnout rate | off-gas treatment |
| Coating gas use, yield and HCl load per tonne of parts | coating case |

**Property model.** Track solids by component (WC, Co, Cr₃C₂, C, oxygen) and use heat capacities for the furnace.
Drying and condensation need ethanol-water vapour-liquid data with nitrogen as a non-condensable gas; an activity
model such as NRTL is suggested. No liquid-liquid split occurs in route A. Dryer and furnace steelwork,
graphite hot zone and pump oil contamination need a materials review.

**Questions for the reviewer:** route A or B; as-sintered blanks or ground tools as the functional unit; the grade; 500 t/a
and a European site.

## Source register

All sources were read online on 2026-12-27 in the parts named. Only facts are used, in our own words, with no text,
table or figure copied. Patents are used as technical literature; freedom to operate was not assessed.

1. A. Furberg, R. Arvidsson, S. Molander,
   [Environmental life cycle assessment of cemented carbide (WC-Co) production](https://research.chalmers.se/publication/507067/file/507067_Fulltext.pdf),
   *J. Clean. Prod.* 209 (2019) 1126-1138, with its
   [supplement](https://research.chalmers.se/publication/507067/file/507067_AdditionalFile_2aa9acca.pdf). Read: sections
   3.5, 3.6 and 4.1, Tables 3 and 4; supplement tables on parameters, powder metallurgy and zinc recycling.
   Article CC BY-NC-ND 4.0, facts only. Many values come from handbooks we did not read.
2. B. Denkena, B. Bergmann, T. Geschwind, L. Luthe,
   [Advancing Sustainable Manufacturing for Cutting Tools](https://doi.org/10.3390/jmmp10040140),
   *J. Manuf. Mater. Process.* 10 (2026) 140. Read: sections 1, 4.1, 4.2 and 4.4, Table 1. CC BY.
3. Sandvik, [EP 1 749 601 B1](https://patents.google.com/patent/EP1749601B1/en) (2008). Read: description, Examples 1
   to 3. Laboratory scale.
4. Sandvik, [US RE40,717 E1](https://patents.google.com/patent/USRE40717E1/en) (2009). Read: description, Example 1.
   20 kg batch.
5. Kennametal India, [US 10,538,829 B2](https://patents.google.com/patent/US10538829B2/en) (2020). Read: abstract,
   milling, drying and sintering passages, Table D, discussion of the batches.
6. Sumitomo Electric, [US 4,401,297 A](https://patents.google.com/patent/US4401297A/en) (1983). Read: description of the
   furnace.
7. Kennametal, [US 10,336,654 B2](https://patents.google.com/patent/US10336654B2/en) (2019). Read: the example with
   dewaxing and sintering conditions, for a grade with a cobalt-molybdenum binder.
8. Allomet, [US 7,736,582 B2](https://patents.google.com/patent/US7736582B2/en) (2010). Read: the background passage on
   sintering temperature.
9. US National Toxicology Program, Report on Carcinogens,
   [Cobalt-Tungsten Carbide: Powders and Hard Metals](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/cobalttungstencarbide.pdf).
   Read: production, exposure, regulations. US government document.
10. Sandvik, [US 10,286,453 B2](https://patents.google.com/patent/US10286453B2/en) (2019). Read: coating passages of the
    examples.
11. W. D. Schubert, R. Steinlechner, R. de Oro Calderon,
    [On the constitution and cobalt alloy formation in WC-1.4 wt% Ru-9.5 wt% Co cemented carbides](https://repositum.tuwien.at/bitstream/20.500.12708/192187/1/Schubert-2023-INTERNATIONAL%20JOURNAL%20OF%20REFRACTORY%20METALS%20%20HARD%20MATERIALS-vor.pdf),
    *Int. J. Refract. Met. Hard Mater.* 116 (2023) 106346. Read: abstract, sample preparation. CC BY 4.0. We use its
    ruthenium-free value for the carbon window.
12. NIST Chemistry WebBook, SRD 69,
    [ethanol, phase change data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Mask=4). Copyrighted compilation, single
    value cited.
13. [Directive (EU) 2026/2450](https://eur-lex.europa.eu/eli/dir/2026/2450/oj/eng). Read: recitals and annex entry on
    cobalt.
14. European Commission, BREF for the Non Ferrous Metals Industries, December 2001,
    [archived copy](https://web.archive.org/web/2012id_/http://eippcb.jrc.ec.europa.eu/reference/BREF/nfm_bref_1201.pdf).
    Read: the tungsten and hard-metal parts of chapter 8 (consumption, dust, gas cleaning). Superseded edition.
15. A. Pacini, F. Lupi, A. Rossi, M. Seggiani, M. Lanzetta,
    [Direct Recycling of WC-Co Grinding Chip](https://doi.org/10.3390/ma16041347), *Materials* 16 (2023) 1347. Read:
    abstract, sections 1 and 2. CC BY 4.0.
16. K. B. Shedd, [Tungsten Recycling in the United States in 2000](https://pubs.usgs.gov/circ/circ1196-R/pdf/circular_1196-R.pdf),
    USGS Circular 1196-R (2011). Read: sections on new scrap, old scrap and cemented carbide scrap. US government
    document.
17. Sandvik, [US 7,036,748 B2](https://patents.google.com/patent/US7036748B2/en) (2006), drying of cemented carbide
    powder. Read: background.

**Pointer, not read here:** [Hard Materials](https://doi.org/10.1002/14356007.a12_603.pub2), Ullmann's Encyclopedia,
known only through the notes in the issue. It supplies no number here.
