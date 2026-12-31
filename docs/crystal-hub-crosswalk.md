# CRYSTAL hub chemicals: crosswalk to the library

> **Not verified against Table S9.** The preprint announces a Table S9 with the details of its 52
> hub chemicals but does not include it. The list below is our reading of the structure labels in
> Figure 4b. Checking it against Table S9 is **OPEN**
> ([#116](https://github.com/ChemE-as-Code/process-library/issues/116)).

Chen et al., *Life cycle assessment for all organic chemicals* (CRYSTAL),
[arXiv:2603.15686v1](https://arxiv.org/abs/2603.15686v1), 15 March 2026, names 52 *hub chemicals*
(section 5): intermediates whose footprint affects many downstream products in the authors' reaction
network. This page maps them to the library. Its state is that of 31 December 2026.

- 51 of the 52 hubs have a registry entry, a coverage entry and at least one process. All these
  processes are Tier 2 flowsheets at `concept` maturity, `unreviewed`.
- **Iodoethane is the one hub without any entry.** An earlier transcription read its label as
  chloromethane (see [Corrections](#corrections-to-the-earlier-transcription)).
- The hubs are not the paper's 50 environmental *hotspots*, a separate list that is not used here.
- Only chemical names are taken from the figure. No inventory, score or ranking of the paper is
  imported, and the table is in alphabetical order. The preprint's licence is CC BY-NC-ND 4.0, so
  its figures and tables cannot be reproduced here.

## Search for Table S9

All places were checked on 31 December 2026.

| Place | Version | Result |
| --- | --- | --- |
| [arXiv abstract page](https://arxiv.org/abs/2603.15686) | v1, the only version | No later version (v2 and v3 return 404); the page lists no ancillary files |
| [arXiv PDF](https://arxiv.org/pdf/2603.15686v1), 24 pages | v1 | Page 13 says that the Supplementary Text and Table S9 are left out and will come in a later version. No files are embedded in the PDF |
| [arXiv HTML](https://arxiv.org/html/2603.15686v1) | v1 | No link to a supplement or a data repository |
| arXiv TeX source | v1 | **OPEN**: not fetched, because arXiv's robots rules exclude it |
| Data repository | - | The paper names none: framework and database are to be released "as soon as possible" |
| DataCite, Crossref, OpenAlex | - | DataCite and OpenAlex list only the preprint; a Crossref title search found no journal version |
| Zenodo | - | No matching record for the framework's name or the first author |
| General web search | - | No release found |

A search that finds nothing does not prove that no release exists. The authors' own web pages were
not checked.

## Corrections to the earlier transcription

The first transcription (issue #116, 27 October 2026) was made by eye. In the figure's typeface a
capital I (iodine) and a small l (as in Cl) look almost the same, so `CI` and `Cl` are easily
confused. The labels are vector outlines, so the letters can be measured. In Figure 4b the upright
stroke is 0.451 pt wide in the iodine label `II` and 0.418-0.419 pt in labels that can only contain
chlorine, such as phosphorus oxychloride. Extended Data Figure 4 repeats the 52 labels at another
size and gives the same result (0.413 pt against 0.382-0.383 pt).

| Figure 4b row | Stroke, Fig. 4b / Ext. Data Fig. 4 | Earlier reading | Corrected reading |
| --- | --- | --- | --- |
| 13 | 0.451 / 0.413 pt | Hydrogen chloride | **Iodomethane** (`CI`) |
| 28 | 0.451 / 0.413 pt | Chloromethane | **Iodoethane** (`CCI`) |
| 42 | 0.419 / 0.382 pt | Iodomethane | **Hydrogen chloride** (`Cl`) |

Rows 13 and 42 only swap places. Row 28 changes the list: iodoethane is a hub and **chloromethane
is not**. The other 49 names of the earlier transcription are confirmed by a second reading.

## Crosswalk

- *Issue*: the number given in #116, confirmed by a citation in the process folder. Whether the
  issue is open or closed was not checked.
- *T2*: the tier credited in `coverage.yaml`.
- *Gap*: variants, routes or grades that `coverage.yaml` records as missing, and some grades that the
  process does not make. `-` means that `coverage.yaml` records none, not that every industrial route
  is covered; the open points in each `DESIGN.md` were not searched.

| Hub | Registry slug | Coverage entry | Routes covered | Process (tier) | Issue | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| Acetic acid | `acetic-acid` | `acetic-acid` | methanol carbonylation; acetaldehyde oxidation | `acetic-acid-1` (T2), `acetic-acid-oxidation-1` (T2) | [#128](https://github.com/ChemE-as-Code/process-library/issues/128) | butane or naphtha oxidation |
| Acetic anhydride | `acetic-anhydride` | `acetic-anhydride` | ketene from acetic acid | `acetic-anhydride-1` (T2) | [#131](https://github.com/ChemE-as-Code/process-library/issues/131) | - |
| Acetone | `acetone` | `cumene-phenol`, `acetone` | cumene hydroperoxide; isopropanol dehydrogenation | `acetone-1` (T2), `acetone-ipa-1` (T2) | [#132](https://github.com/ChemE-as-Code/process-library/issues/132) | - |
| Acetyl chloride | `acetyl-chloride` | `acetyl-chloride` | acetic acid and PCl3 | `acetyl-chloride-1` (T2) | [#142](https://github.com/ChemE-as-Code/process-library/issues/142) | - |
| Ammonia | `ammonia` | `ammonia` | natural-gas steam reforming | `ammonia-1` (T2) | [#304](https://github.com/ChemE-as-Code/process-library/issues/304) | reforming with capture, coal gasification and electrolytic hydrogen variants |
| Ammonium hydroxide | `ammonium-hydroxide` | `ammonium-hydroxide` | ammonia absorbed in water | `ammonium-hydroxide-1` (T2) | [#158](https://github.com/ChemE-as-Code/process-library/issues/158) | - |
| Aniline | `aniline` | `aniline` | nitrobenzene hydrogenation | `aniline-1` (T2) | [#148](https://github.com/ChemE-as-Code/process-library/issues/148) | - |
| Benzoyl chloride | `benzoyl-chloride` | `benzoyl-chloride` | benzotrichloride and benzoic acid | `benzoyl-chloride-1` (T2) | [#156](https://github.com/ChemE-as-Code/process-library/issues/156) | - |
| Benzyl alcohol | `benzyl-alcohol` | `benzyl-alcohol` | benzyl chloride hydrolysis | `benzyl-alcohol-1` (T2) | [#154](https://github.com/ChemE-as-Code/process-library/issues/154) | - |
| Benzyl bromide | `benzyl-bromide` | `benzyl-bromide` | light-driven toluene bromination | `benzyl-bromide-1` (T2) | [#139](https://github.com/ChemE-as-Code/process-library/issues/139) | - |
| Benzyl chloroformate | `benzyl-chloroformate` | `benzyl-chloroformate` | benzyl alcohol phosgenation | `benzyl-chloroformate-1` (T2) | [#153](https://github.com/ChemE-as-Code/process-library/issues/153) | - |
| Bromine | `bromine` | `bromine` | chlorine oxidation of brine | `bromine-1` (T2) | [#136](https://github.com/ChemE-as-Code/process-library/issues/136) | - |
| Carbon tetrabromide | `carbon-tetrabromide` | `carbon-tetrabromide` | haloform bromination of acetone | `carbon-tetrabromide-1` (T2) | [#152](https://github.com/ChemE-as-Code/process-library/issues/152) | - |
| Copper(I) chloride | `copper-i-chloride` | `copper-i-chloride` | copper chlorination in brine | `copper-i-chloride-1` (T2) | [#143](https://github.com/ChemE-as-Code/process-library/issues/143) | - |
| Di-tert-butyl dicarbonate | `di-tert-butyl-dicarbonate` | `di-tert-butyl-dicarbonate` | tert-butoxide, CO2 and phosgene | `di-tert-butyl-dicarbonate-1` (T2) | [#160](https://github.com/ChemE-as-Code/process-library/issues/160) | - |
| Dimethylamine | `dimethylamine` | `methylamines` | methanol and ammonia, joint plant | `methylamines-1` (T2) | [#166](https://github.com/ChemE-as-Code/process-library/issues/166) | - |
| N,N-Dimethylformamide | `dimethylformamide` | `dimethylformamide` | dimethylamine carbonylation | `dmf-1` (T2) | [#127](https://github.com/ChemE-as-Code/process-library/issues/127) | - |
| Ethanol | `ethanol` | `bioethanol`, `ethanol-synthetic` | corn, sugarcane and corn-stover fermentation; ethylene hydration | `bioethanol-1` (T2), `bioethanol-sugarcane-1` (T2), `cellulosic-ethanol-1` (T2), `ethanol-1` (T2) | [#129](https://github.com/ChemE-as-Code/process-library/issues/129) | molasses and annexed sugar mills |
| Ethylene glycol | `ethylene-glycol` | `ethylene-oxide` | oxygen-based ethylene oxide, hydrated on site | `ethylene-glycol-1` (T2) | [#172](https://github.com/ChemE-as-Code/process-library/issues/172) | air-based and OMEGA variants of the entry |
| Formaldehyde | `formaldehyde` | `formaldehyde` | metal oxide; silver | `formaldehyde-1` (T2), `formaldehyde-silver-1` (T2) | [#169](https://github.com/ChemE-as-Code/process-library/issues/169) | partial-conversion silver variant |
| Hydrazine | `hydrazine` | `hydrazine` | peroxide (ketazine), as hydrate | `hydrazine-1` (T2) | [#141](https://github.com/ChemE-as-Code/process-library/issues/141) | anhydrous grade |
| Hydrogen | `hydrogen` | `hydrogen` | steam reforming; PEM electrolysis | `hydrogen-1` (T2), `hydrogen-pem-electrolysis-1` (T2) | [#117](https://github.com/ChemE-as-Code/process-library/issues/117) | capture variants, coal gasification, alkaline and solid-oxide electrolysis |
| Hydrogen bromide | `hydrogen-bromide` | `hydrogen-bromide` | burner, 48 wt% acid | `hydrogen-bromide-1` (T2) | [#130](https://github.com/ChemE-as-Code/process-library/issues/130) | anhydrous grade |
| Hydrogen chloride | `hydrogen-chloride` | `hydrogen-chloride` | burner, 33 wt% acid | `hydrogen-chloride-1` (T2) | [#137](https://github.com/ChemE-as-Code/process-library/issues/137) | anhydrous grade |
| Hydrogen iodide | `hydrogen-iodide` | `hydrogen-iodide` | hydrogen and iodine over nickel | `hydrogen-iodide-1` (T2) | [#149](https://github.com/ChemE-as-Code/process-library/issues/149) | aqueous grade (hydriodic acid) |
| Hydrogen peroxide | `hydrogen-peroxide` | `hydrogen-peroxide` | anthraquinone autoxidation | `hydrogen-peroxide-1` (T2) | [#170](https://github.com/ChemE-as-Code/process-library/issues/170) | - |
| Iodine | `iodine` | `iodine` | chlorine oxidation of brine | `iodine-1` (T2) | [#145](https://github.com/ChemE-as-Code/process-library/issues/145) | - |
| **Iodoethane** | none | none | none | none | none known | **no registry entry, coverage entry or process** |
| Iodomethane | `iodomethane` | `iodomethane` | methanol, red phosphorus and iodine | `iodomethane-1` (T2) | [#163](https://github.com/ChemE-as-Code/process-library/issues/163) | - |
| Isobutene | `isobutene` | `isobutene`, `isobutene-tba` | MTBE cracking; tert-butanol dehydration | `isobutene-1` (T2), `isobutene-tba-1` (T2) | [#165](https://github.com/ChemE-as-Code/process-library/issues/165) | - |
| Methanesulfonyl chloride | `methanesulfonyl-chloride` | `methanesulfonyl-chloride` | methanesulfonic acid and thionyl chloride | `methanesulfonyl-chloride-1` (T2) | [#159](https://github.com/ChemE-as-Code/process-library/issues/159) | - |
| Methanol | `methanol` | `methanol` | natural gas, synthesis loop only | `methanol-1` (T2) | [#118](https://github.com/ChemE-as-Code/process-library/issues/118) | the reformer (syngas is ASSUMED); coal, e-methanol and biomass variants |
| Methylamine | `methylamine` | `methylamines` | methanol and ammonia, joint plant | `methylamines-1` (T2) | [#171](https://github.com/ChemE-as-Code/process-library/issues/171) | - |
| Methylmagnesium bromide | `methylmagnesium-bromide` | `methylmagnesium-bromide` | magnesium and methyl bromide | `methylmagnesium-bromide-1` (T2) | [#157](https://github.com/ChemE-as-Code/process-library/issues/157) | - |
| Methyltriphenylphosphonium bromide | `methyltriphenylphosphonium-bromide` | `methyltriphenylphosphonium-bromide` | triphenylphosphine and methyl bromide | `methyltriphenylphosphonium-bromide-1` (T2) | [#133](https://github.com/ChemE-as-Code/process-library/issues/133) | - |
| N-Bromosuccinimide | `n-bromosuccinimide` | `n-bromosuccinimide` | succinimide bromination | `n-bromosuccinimide-1` (T2) | [#140](https://github.com/ChemE-as-Code/process-library/issues/140) | - |
| Nitric acid | `nitric-acid` | `nitric-acid`, `nitric-acid-concentrated` | dual-pressure ammonia oxidation; concentration | `nitric-acid-1` (T2), `nitric-acid-concentrated-1` (T2) | [#119](https://github.com/ChemE-as-Code/process-library/issues/119) | mono-pressure variant; N2O abatement only as a lumped step in `nitric-acid-1`, with a design brief in `nox-n2o-abatement-1` ([#1554](https://github.com/ChemE-as-Code/process-library/issues/1554)) |
| Oxalyl chloride | `oxalyl-chloride` | `oxalyl-chloride` | oxalic acid and PCl5 | `oxalyl-chloride-1` (T2) | [#144](https://github.com/ChemE-as-Code/process-library/issues/144) | - |
| Phosgene | `phosgene` | `phosgene` | CO and chlorine | `phosgene-1` (T2) | [#164](https://github.com/ChemE-as-Code/process-library/issues/164) | - |
| Phosphorus oxychloride | `phosphorus-oxychloride` | `phosphorus-oxychloride` | phosphorus, chlorine and oxygen | `phosphorus-oxychloride-1` (T2) | [#135](https://github.com/ChemE-as-Code/process-library/issues/135) | - |
| Phosphorus tribromide | `phosphorus-tribromide` | `phosphorus-tribromide` | white phosphorus bromination | `phosphorus-tribromide-1` (T2) | [#134](https://github.com/ChemE-as-Code/process-library/issues/134) | - |
| Phthalimide | `phthalimide` | `phthalimide` | phthalic anhydride and ammonia, tube reactor | `phthalimide-1` (T2) | [#161](https://github.com/ChemE-as-Code/process-library/issues/161) | countercurrent-column and urea variants |
| Potassium permanganate | `potassium-permanganate` | `potassium-permanganate` | ore roasting and electrolysis | `potassium-permanganate-1` (T2) | [#146](https://github.com/ChemE-as-Code/process-library/issues/146) | - |
| Sodium azide | `sodium-azide` | `sodium-azide` | hydrazine and methyl nitrite | `sodium-azide-1` (T2) | [#167](https://github.com/ChemE-as-Code/process-library/issues/167) | - |
| Sodium cyanide | `sodium-cyanide` | `sodium-cyanide` | Andrussow HCN and caustic | `sodium-cyanide-1` (T2) | [#150](https://github.com/ChemE-as-Code/process-library/issues/150) | - |
| Sodium hydroxide | `sodium-hydroxide` | `chlor-alkali` | membrane cells, co-product | `chlor-alkali-1` (T2) | [#121](https://github.com/ChemE-as-Code/process-library/issues/121) | diaphragm and mercury variants |
| Sodium nitrite | `sodium-nitrite` | `sodium-nitrite` | ammonia oxidation and soda absorption | `sodium-nitrite-1` (T2) | [#168](https://github.com/ChemE-as-Code/process-library/issues/168) | - |
| tert-Butanol | `tert-butanol` | `tert-butanol` | isobutene hydration | `tert-butanol-1` (T2) | [#155](https://github.com/ChemE-as-Code/process-library/issues/155) | propylene oxide co-product variant |
| tert-Butyldimethylsilyl chloride | `tert-butyldimethylsilyl-chloride` | `tert-butyldimethylsilyl-chloride` | Grignard route | `tert-butyldimethylsilyl-chloride-1` (T2) | [#147](https://github.com/ChemE-as-Code/process-library/issues/147) | - |
| Tetrahydrofuran | `tetrahydrofuran` | `tetrahydrofuran` | 1,4-butanediol cyclodehydration | `thf-1` (T2) | [#126](https://github.com/ChemE-as-Code/process-library/issues/126) | - |
| Thionyl chloride | `thionyl-chloride` | `thionyl-chloride` | sulfur, chlorine and SO2 | `thionyl-chloride-1` (T2) | [#138](https://github.com/ChemE-as-Code/process-library/issues/138) | - |
| p-Toluenesulfonyl chloride | `p-toluenesulfonyl-chloride` | `p-toluenesulfonyl-chloride` | toluene chlorosulfonation | `p-toluenesulfonyl-chloride-1` (T2) | [#162](https://github.com/ChemE-as-Code/process-library/issues/162) | - |

## Proposed priorities

These are proposals for the maintainer. This page changes no rank in `coverage.yaml` and creates
no issue. Hub status alone does not decide: it describes a modelled reaction network, not
production volume.

### Hubs without a process

| Order | Hub | Production relevance | Open process references | Core support | Proposal |
| --- | --- | --- | --- | --- | --- |
| 1 (only one) | Iodoethane, CAS 75-03-6 | Low. US production was 14-26 t/a in 2020-2023 (EPA Chemical Data Reporting, as shown by [PubChem, CID 6340](https://pubchem.ncbi.nlm.nih.gov/compound/6340)). World production: not sourced | Weak. No process source for iodoethane itself was read (**OPEN**). [CN 114195616 B](https://patents.google.com/patent/CN114195616B/en), the basis of `iodomethane-1`, describes the methanol analogue | Likely sufficient (**ASSUMED**): `iodomethane-1` already models a comparable batch reaction and distillation with core. Properties and phase equilibria with ethanol are not checked | P3 candidate. Start with a design brief, once a process source for the ethanol route is found |

### Route gaps of hubs that have a process

All four products are hubs, but the reasons to extend them come from `coverage.yaml`. The order is
a judgement.

| Order | Gap | Reason | Open sources (in `coverage.yaml`) |
| --- | --- | --- | --- |
| 1 | Methanol: syngas production | `methanol-1` starts from an ASSUMED syngas, so its footprint lacks the reformer. `hydrogen-1` and `ammonia-1` already model steam reforming | LVOC BREF, IEA 2018 |
| 2 | Hydrogen, ammonia and methanol from coal | The coverage plan marks them as needed for market mixes | IEA 2021 and 2023, LVIC-AAF BREF |
| 3 | Nitric acid: N2O abatement as a designed step | Abatement is already included, but only as a lumped reactor: `nitric-acid-1` lowers N2O from 7.0 to 2.5 kg per t HNO3, the ratio of two IPCC default factors and not a catalyst performance. The dedicated brief `nox-n2o-abatement-1` ([#1554](https://github.com/ChemE-as-Code/process-library/issues/1554)) selects a tertiary iron-zeolite route, but has no flowsheet or dataset and no tier. Proposal: have the brief reviewed and develop it under #1554; no new issue | LVIC-AAF BREF, IPCC 2006 |

### Proposed roadmap changes

1. Open one `type:process` issue for iodoethane (P3, target *Defined brief*). Add its registry and
   coverage entries with that work. The coverage entry stays unranked
   ([ADR 0073](adr/0073-a-new-coverage-entry-is-unranked.md)).
2. Remove the label `source:crystal-hub` from the chloromethane issue #151. `chloromethane-1` and
   its coverage entry stay, since they do not depend on hub status.
3. Correct rows 13, 28 and 42 of the table in #116.
4. Rank the hub entries on the criteria of [Coverage](coverage.md) when ranks are next reviewed:
   42 of the coverage entries above still have a rank marked provisional. Hub status can support
   the *value-chain reach* criterion but does not replace it.
5. When Table S9 is released, compare it with this list, rows 13, 28 and 42 first.
