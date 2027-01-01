# Future-process catalogue: Wikipedia and coverage crosswalk

[Issue #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[coverage plan #47](https://github.com/ChemE-as-Code/process-library/issues/47)

**Unreviewed.** State of 1 January 2027. This page sorts lists of names against the library. It adds no process,
no data and no coverage entry, and it changes no ranking.

**The catalogue is not complete.**

- **Wikipedia:** all 27 subcategories have a disposition, and so do 259 of "approximately 261" direct entries. We could not
  identify the last 2: **OPEN**.
- **Ullmann's topic indices:** **OPEN**. The publisher's site refused our request. Titles are sorted in
  [separate pages](#ullmanns-encyclopedia).
- **Coverage plan:** each of the 61 entries named in the issue now has at least one process folder. All folders are
  unreviewed, and many entries still lack a route.
- **New leads:** [seven](#new-leads) have no brief or process in the repository. A maintainer decides whether to open issues.

## Sources and access

All pages were read on 1 January 2027 with the library's own User-Agent, at most one request every two seconds per site.

| Source | Result |
| --- | --- |
| [Wikipedia, Category:Chemical processes](https://en.wikipedia.org/wiki/Category:Chemical_processes) | First page read: 200 of "approximately 261" entries, from A to *Raschig–Hooker process*, and all 27 subcategories |
| Second page of that category | **Not read.** Its links use `/w/`, which Wikipedia's robots rules exclude |
| [DBpedia](https://www.dbpedia.org/), an open copy of Wikipedia's category data | Gave 255 names for the category, 35 of them not seen before. Its date can differ from Wikipedia's |
| Wikipedia article pages | Open to slow bots. We opened about 270 titles, from DBpedia and from our own guesses, and kept the 59 that are not on the first page and whose own category list names Chemical processes |
| The 27 subcategory pages | First level read in full. Their own subcategories were not opened |
| [Ullmann's Encyclopedia](https://doi.org/10.1002/14356007), landing page | HTTP 403, not retried |

- **Only names were used.** Wikipedia and DBpedia text is CC BY-SA and was not copied. A few articles were opened to understand an
  unclear title.
- Dispositions are our reading of a title. They say nothing about current industrial use unless a linked page does.
- Library matches come from text searches of `processes/`, `docs/discovery/` and `coverage.yaml`. No match does not prove
  absence. GitHub issues were not searched, and whether an issue is still open was not checked.

## Dispositions

| Disposition | Meaning |
| --- | --- |
| linked issue | The product or process has an issue, a brief or a process folder |
| route under an existing issue | A variant to assess there. It is not covered unless the row says so |
| operation lead | A reusable operation. The link is an example, not a detailed model |
| deferred | Needs a named product, a use or a source first |
| historical | Replaced or old technique, kept for reference |
| out of scope | A concept, phenomenon, method or event without a plant |

| Disposition | Direct entries read on the page | Direct entries confirmed from their articles | Subcategories | Selected leads |
| --- | ---: | ---: | ---: | ---: |
| linked issue | 37 | 7 | 7 | 29 |
| route under an existing issue | 35 | 12 | 0 | 20 |
| operation lead | 47 | 13 | 10 | 10 |
| deferred | 9 | 5 | 1 | 11 |
| historical | 16 | 5 | 1 | 6 |
| out of scope | 56 | 17 | 8 | 0 |
| **Total** | **200** | **59** | **27** | **76** |

A number such as #1275 links to its discovery brief if there is one, otherwise to the GitHub issue.

## New leads

These names matched no brief, process folder or coverage entry as a product or service of their own. They start at P3 with
"Collect references". No source has been reviewed and no number is given.

| Lead | Proposed boundary | Keep separate from | First check |
| --- | --- | --- | --- |
| Hydrotreated vegetable oil (renewable diesel) | Refined oil or waste fat and hydrogen to paraffinic diesel, with propane and naphtha | [`biodiesel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biodiesel-1) (esters), [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) (fossil gas oil) | Open yield and hydrogen data for one feed |
| Synthetic rutile (Becher process) | Ilmenite to upgraded titanium feedstock, with the iron oxide residue | [`titanium-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1), which buys synthetic rutile, and [#1163](1163-titanium-sponge.md) | Operating plants and an open mass balance |
| Wet air oxidation | Strong liquor, such as spent caustic, to a biologically treatable effluent | [#124](https://github.com/ChemE-as-Code/process-library/issues/124) and [`anaerobic-wastewater-pretreatment-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/anaerobic-wastewater-pretreatment-1) | One named wastewater with measured removal |
| Gas to liquids | Natural gas to Fischer-Tropsch products | [`e-fuels-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-fuels-1), which starts from CO2 and hydrogen | Whether it is a variant of `e-fuels` or an entry |
| LNG import and regasification | LNG unloading, storage and send-out | [`lng-terminal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lng-terminal-1) (export) and [#1645](1645-natural-gas-liquefaction.md) | Vaporiser type and cold use |
| Torrefied biomass fuel | Wood chips to torrefied pellets | [#903](903-charcoal.md) (charcoal) and [#1283](1283-biomass-energy.md) | Evidence of a plant in commercial use |
| Solvent-based PVC recovery (VinyLoop type) | Sorted PVC waste to recovered PVC compound, with solvent recovery and the insoluble residue | [#1145](1145-mechanical-plastics-recycling.md), mechanical recycling of PE, PP and PET whose brief excludes PVC, and [`pvc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pvc-1) (virgin resin) | Whether any plant still operates, and an open solvent balance |

Two existing briefs look like duplicates: [#883](883-calcium-carbide.md) and [#887](887-calcium-carbide.md) both describe calcium carbide from lime and coke. We suggest
choosing one as the canonical issue.

## Coverage plan

The issue lists 61 entries, and 43 of them had no canonical issue when it was written. The Issue column gives the number cited
in the process folder or in #174. For two entries the folder cites only pull requests, so their issue is **not identified**.
Process folders are those credited in `coverage.yaml`.

| Coverage entry | Issue | Process folders | Not covered by these folders |
| --- | --- | --- | --- |
| `ammonia` | [#304](https://github.com/ChemE-as-Code/process-library/issues/304) | [`ammonia-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonia-1) | capture, coal and electrolytic variants |
| `hydrogen` | [#117](https://github.com/ChemE-as-Code/process-library/issues/117) | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1), [`hydrogen-pem-electrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-pem-electrolysis-1) | capture, coal, alkaline and solid-oxide variants |
| `air-separation` | [#173](https://github.com/ChemE-as-Code/process-library/issues/173) | [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | argon; PSA oxygen ([#1640](1640-oxygen-vpsa.md)) and nitrogen ([#1646](1646-on-site-nitrogen-generation.md)) have briefs |
| `ethylene` | [#176](https://github.com/ChemE-as-Code/process-library/issues/176) | [`ethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-1), [`ethylene-naphtha-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-naphtha-1), [`bio-ethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bio-ethylene-1), [`ethylene-odh-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-odh-1) | LPG cracking; the methanol variant is covered under `mto-olefins` |
| `methanol` | [#118](https://github.com/ChemE-as-Code/process-library/issues/118) | [`methanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanol-1) | make-up synthesis gas is ASSUMED; coal, CO2 and biomass variants |
| `nitric-acid` | [#119](https://github.com/ChemE-as-Code/process-library/issues/119) | [`nitric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nitric-acid-1) | mono-pressure; abatement is a design brief ([`nox-n2o-abatement-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nox-n2o-abatement-1)) |
| `urea` | [#120](https://github.com/ChemE-as-Code/process-library/issues/120) | [`urea-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/urea-1) | ammonia stripping |
| `chlor-alkali` | [#121](https://github.com/ChemE-as-Code/process-library/issues/121) | [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | diaphragm; mercury is legacy |
| `sulfuric-acid` | [#175](https://github.com/ChemE-as-Code/process-library/issues/175) | [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | smelter gas (metallurgical) |
| `cement-clinker` | [#626](https://github.com/ChemE-as-Code/process-library/issues/626) | [`cement-clinker-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cement-clinker-1) | kiln with carbon capture |
| `iron-steel` | [#659](https://github.com/ChemE-as-Code/process-library/issues/659) | [`iron-steel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-steel-1), [`electric-arc-furnace-steel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/electric-arc-furnace-steel-1) | direct reduction with gas or hydrogen; [#1054](1054-direct-reduced-iron.md) is a brief |
| `refinery-distillation` | not identified | [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | - |
| `steam-generation` | [#122](https://github.com/ChemE-as-Code/process-library/issues/122) | [`utility-steam-ng-boiler`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-steam-ng-boiler), [`utility-chp-gas`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-chp-gas) | electric boiler and heat pump |
| `ethylene-oxide` | [#172](https://github.com/ChemE-as-Code/process-library/issues/172), [#670](https://github.com/ChemE-as-Code/process-library/issues/670) | [`ethylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-glycol-1), [`ethylene-oxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-oxide-1) | air-based and OMEGA variants |
| `polyethylene` | [#614](https://github.com/ChemE-as-Code/process-library/issues/614) | [`polyethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyethylene-1), [`lldpe-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lldpe-1), [`ldpe-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ldpe-1) | - |
| `polypropylene` | [#616](https://github.com/ChemE-as-Code/process-library/issues/616) | [`polypropylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polypropylene-1) | gas phase |
| `propylene-pdh` | [#624](https://github.com/ChemE-as-Code/process-library/issues/624) | [`propylene-pdh-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-pdh-1) | metathesis; recovery from FCC gas has a brief ([#1673](1673-refinery-propylene-recovery.md)) |
| `btx` | [#648](https://github.com/ChemE-as-Code/process-library/issues/648) | [`btx-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/btx-1) | pygas and HDA variants have folders of their own ([`pygas-hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pygas-hydrotreating-1), [`hda-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hda-1)) |
| `soda-ash` | [#177](https://github.com/ChemE-as-Code/process-library/issues/177) | [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-1), [`soda-ash-trona-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-trona-1) | Hou process |
| `terephthalic-acid` | [#599](https://github.com/ChemE-as-Code/process-library/issues/599) | [`terephthalic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/terephthalic-acid-1) | - |
| `ammonium-nitrate` | [#609](https://github.com/ChemE-as-Code/process-library/issues/609) | [`ammonium-nitrate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonium-nitrate-1) | granulated ammonium nitrate |
| `wastewater-treatment` | [#124](https://github.com/ChemE-as-Code/process-library/issues/124) | [`utility-wwtp`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-wwtp), [`wwtp-a2o`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/wwtp-a2o), [`wwtp-mle`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/wwtp-mle) | - |
| `cooling-water` | [#123](https://github.com/ChemE-as-Code/process-library/issues/123) | [`utility-cooling-tower`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-cooling-tower) | - |
| `phosphoric-acid` | [#612](https://github.com/ChemE-as-Code/process-library/issues/612) | [`phosphoric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phosphoric-acid-1) | hemihydrate |
| `vcm` | [#603](https://github.com/ChemE-as-Code/process-library/issues/603) | [`vcm-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vcm-1) | - |
| `pvc` | [#461](https://github.com/ChemE-as-Code/process-library/issues/461) | [`pvc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pvc-1) | emulsion PVC has a brief ([#1666](1666-paste-pvc.md)) |
| `styrene` | [#313](https://github.com/ChemE-as-Code/process-library/issues/313) | [`styrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1), [`propylene-oxide-sm-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-oxide-sm-1) | - |
| `pet` | [#608](https://github.com/ChemE-as-Code/process-library/issues/608) | [`pet-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pet-1) | - |
| `catalytic-reforming` | [#637](https://github.com/ChemE-as-Code/process-library/issues/637) | [`catalytic-reforming-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/catalytic-reforming-1) | - |
| `hydrotreating` | not identified | [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | - |
| `fcc` | [#646](https://github.com/ChemE-as-Code/process-library/issues/646) | [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | - |
| `bioethanol` | [#129](https://github.com/ChemE-as-Code/process-library/issues/129), [#468](https://github.com/ChemE-as-Code/process-library/issues/468) | [`bioethanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bioethanol-1), [`bioethanol-sugarcane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bioethanol-sugarcane-1), [`cellulosic-ethanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cellulosic-ethanol-1) | molasses and annexed sugar mills |
| `adipic-acid` | [#600](https://github.com/ChemE-as-Code/process-library/issues/600) | [`adipic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/adipic-acid-1) | - |
| `acetic-acid` | [#128](https://github.com/ChemE-as-Code/process-library/issues/128) | [`acetic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-1), [`acetic-acid-oxidation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-oxidation-1) | butane or naphtha oxidation is not listed as a variant |
| `formaldehyde` | [#169](https://github.com/ChemE-as-Code/process-library/issues/169) | [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-1), [`formaldehyde-silver-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-silver-1) | - |
| `propylene-oxide` | [#604](https://github.com/ChemE-as-Code/process-library/issues/604) | [`propylene-oxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-oxide-1), [`propylene-oxide-sm-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-oxide-sm-1) | chlorohydrin |
| `butadiene` | [#615](https://github.com/ChemE-as-Code/process-library/issues/615) | [`butadiene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-1) | dehydrogenation is a design brief ([`butadiene-dehydrogenation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-dehydrogenation-1)) |
| `cumene-phenol` | [#132](https://github.com/ChemE-as-Code/process-library/issues/132) | [`acetone-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetone-1) | cumene is made in [`cumene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cumene-1), which this entry does not credit |
| `carbon-capture` | [#638](https://github.com/ChemE-as-Code/process-library/issues/638) | [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | high-purity sources ([#890](890-carbon-dioxide.md) is a brief); direct air capture has its own entry |
| `lime` | [#618](https://github.com/ChemE-as-Code/process-library/issues/618) | [`lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) | - |
| `aluminium` | [#658](https://github.com/ChemE-as-Code/process-library/issues/658) | [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) | - |
| `npk-fertilizers` | [#617](https://github.com/ChemE-as-Code/process-library/issues/617) | [`npk-fertilizers-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/npk-fertilizers-1) | mixed-acid route |
| `ammonium-sulfate` | [#613](https://github.com/ChemE-as-Code/process-library/issues/613) | [`ammonium-sulfate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonium-sulfate-1), [`caprolactam-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/caprolactam-1) | coke oven variant |
| `toluene-hda` | [#302](https://github.com/ChemE-as-Code/process-library/issues/302) | [`hda-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hda-1) | - |
| `e-fuels` | [#650](https://github.com/ChemE-as-Code/process-library/issues/650) | [`e-fuels-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-fuels-1) | methanol to jet fuel |
| `plastic-pyrolysis` | [#647](https://github.com/ChemE-as-Code/process-library/issues/647) | [`plastic-pyrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/plastic-pyrolysis-1) | - |
| `hydrocracking` | [#651](https://github.com/ChemE-as-Code/process-library/issues/651) | [`hydrocracking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrocracking-1) | - |
| `sulfur-recovery` | [#623](https://github.com/ChemE-as-Code/process-library/issues/623) | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) | tail gas treating has its own folder ([`claus-tail-gas-treating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/claus-tail-gas-treating-1)) |
| `bio-ethylene` | [#635](https://github.com/ChemE-as-Code/process-library/issues/635) | [`bio-ethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bio-ethylene-1) | - |
| `waste-incineration` | [#595](https://github.com/ChemE-as-Code/process-library/issues/595) | [`waste-incineration-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/waste-incineration-1) | - |
| `caprolactam` | [#464](https://github.com/ChemE-as-Code/process-library/issues/464) | [`caprolactam-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/caprolactam-1), [`caprolactam-pa6-recycling-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/caprolactam-pa6-recycling-1) | - |
| `acrylonitrile` | [#460](https://github.com/ChemE-as-Code/process-library/issues/460) | [`acrylonitrile-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylonitrile-1) | - |
| `mdi-tdi` | [#465](https://github.com/ChemE-as-Code/process-library/issues/465), [#1161](https://github.com/ChemE-as-Code/process-library/issues/1161) | [`mdi-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdi-1), [`tdi-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tdi-1) | - |
| `polystyrene` | [#467](https://github.com/ChemE-as-Code/process-library/issues/467) | [`polystyrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polystyrene-1) | - |
| `biogas` | [#462](https://github.com/ChemE-as-Code/process-library/issues/462) | [`biogas-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biogas-1) | - |
| `hydrogen-peroxide` | [#170](https://github.com/ChemE-as-Code/process-library/issues/170) | [`hydrogen-peroxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-peroxide-1) | - |
| `titanium-dioxide` | [#463](https://github.com/ChemE-as-Code/process-library/issues/463) | [`titanium-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1) | sulfate process |
| `power-generation` | [#469](https://github.com/ChemE-as-Code/process-library/issues/469), [#1819](https://github.com/ChemE-as-Code/process-library/issues/1819) | [`power-generation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-1), [`power-generation-coal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-coal-1) | other technologies are not listed as variants |
| `demineralised-water` | [#470](https://github.com/ChemE-as-Code/process-library/issues/470) | [`demineralised-water-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/demineralised-water-1) | - |
| `refrigeration` | [#45](https://github.com/ChemE-as-Code/process-library/issues/45) | [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-chiller), [`utility-instrument-air`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-instrument-air) | - |
| `mto-olefins` | [#466](https://github.com/ChemE-as-Code/process-library/issues/466) | [`mto-olefins-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mto-olefins-1) | - |

### Chain, utilities and co-products

- **Entries that feed it** come from `feeds:` in `coverage.yaml`. A dash means that none is recorded there.
- **Utilities and co-products** come from the `process.yaml` of the folders above. They are registry names and include every
  folder of the entry. A dash means that the manifest declares none.
- **Recycling routes** with a process folder are [`caprolactam-pa6-recycling-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/caprolactam-pa6-recycling-1), [`bhet-pet-glycolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bhet-pet-glycolysis-1),
  [`pet-mechanical-recycling-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pet-mechanical-recycling-1), [`plastic-pyrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/plastic-pyrolysis-1), [`electric-arc-furnace-steel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/electric-arc-furnace-steel-1) and [`chlorine-from-hcl-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-from-hcl-1).
  [`polyurethane-recycling-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyurethane-recycling-1) is a design brief.

| Coverage entry | Entries that feed it | Utilities | Co-products and by-products |
| --- | --- | --- | --- |
| `ammonia` | `hydrogen`, `air-separation`, `steam-generation`, `cooling-water` | electricity, cooling-water | steam |
| `hydrogen` | `chlor-alkali`, `biogas`, `power-generation`, `demineralised-water` | electricity, cooling-water | steam |
| `air-separation` | `cooling-water`, `power-generation` | electricity, cooling-water | nitrogen, oxygen |
| `ethylene` | `refinery-distillation`, `plastic-pyrolysis` | electricity, steam, cooling-water | propylene, crude-c4, pyrolysis-gasoline, steam, pyrolysis-fuel-oil, acetic-acid |
| `methanol` | `hydrogen`, `air-separation`, `steam-generation`, `cooling-water`, `carbon-capture`, `n-n-dimethylaniline`, `trimethylphenol` | electricity, steam, cooling-water | - |
| `nitric-acid` | `ammonia` | electricity, steam, cooling-water | steam |
| `urea` | `ammonia`, `carbon-capture` | electricity, steam, cooling-water | water |
| `chlor-alkali` | `power-generation`, `sodium-sulfite` | electricity, steam, cooling-water, chilled-water | sodium-hydroxide, hydrogen |
| `sulfuric-acid` | `sulfur-recovery` | electricity, steam, cooling-water | - |
| `cement-clinker` | - | electricity | - |
| `iron-steel` | `hydrogen`, `air-separation`, `lime`, `iron-ore-pellets`, `metallurgical-coke` | electricity | blast-furnace-slag, steelmaking-slag |
| `refinery-distillation` | - | electricity, cooling-water | liquefied-petroleum-gas, naphtha, kerosene, vacuum-gas-oil, vacuum-residue |
| `steam-generation` | `waste-incineration`, `biogas`, `demineralised-water` | electricity | electricity/medium-voltage |
| `ethylene-oxide` | `air-separation`, `ethylene`, `steam-generation` | electricity, steam, cooling-water | diethylene-glycol, triethylene-glycol |
| `polyethylene` | `ethylene`, `bio-ethylene`, `mto-olefins`, `linear-alpha-olefins`, `1-butene` | electricity, steam, cooling-water, chilled-water | steam |
| `polypropylene` | `ethylene`, `propylene-pdh`, `mto-olefins` | electricity, steam, cooling-water, nitrogen/gan-8barg-10ppm | propylene |
| `propylene-pdh` | `fcc` | electricity, cooling-water | hydrogen, steam |
| `btx` | `ethylene`, `catalytic-reforming`, `hydrotreated-pyrolysis-gasoline` | steam, electricity, cooling-water | toluene, xylenes, aromatics-raffinate, heavy-aromatics |
| `soda-ash` | `lime`, `metallurgical-coke` | electricity, steam, cooling-water, methane | - |
| `terephthalic-acid` | `btx`, `acetic-acid`, `p-xylene` | electricity, methane, cooling-water | steam |
| `ammonium-nitrate` | `ammonia`, `nitric-acid` | steam, electricity, cooling-water | - |
| `wastewater-treatment` | `ferric-chloride` | electricity | - |
| `cooling-water` | - | electricity | - |
| `phosphoric-acid` | `sulfuric-acid` | electricity, steam, cooling-water | fluosilicic-acid |
| `vcm` | `ethylene`, `chlor-alkali`, `ethylene-dichloride`, `ferric-chloride` | electricity, cooling-water, steam, methane | - |
| `pvc` | `vcm`, `polyvinyl-alcohol` | electricity, steam, chilled-water, cooling-water | - |
| `styrene` | `ethylene`, `steam-generation`, `btx` | electricity, steam, cooling-water, sodium-hydroxide, water | toluene, benzene, styrene |
| `pet` | `ethylene-oxide`, `terephthalic-acid`, `bhet`, `isophthalic-acid`, `pet-preform` | electricity, methane, steam, cooling-water | - |
| `catalytic-reforming` | `refinery-distillation` | electricity, methane, cooling-water | hydrogen/reformer-net-gas, liquefied-petroleum-gas, refinery-fuel-gas |
| `hydrotreating` | `hydrogen`, `refinery-distillation`, `catalytic-reforming` | electricity, cooling-water | naphtha, refinery-fuel-gas, hydrogen-sulfide |
| `fcc` | `refinery-distillation` | electricity, cooling-water | liquefied-petroleum-gas, refinery-fuel-gas, light-cycle-oil, heavy-cycle-oil, steam |
| `bioethanol` | `steam-generation` | electricity, steam, cooling-water | ddgs, electricity |
| `adipic-acid` | `nitric-acid`, `cyclohexanone` | steam, electricity, cooling-water, water | - |
| `acetic-acid` | `methanol` | electricity, steam, cooling-water | methyl-acetate |
| `formaldehyde` | `methanol` | electricity, steam, cooling-water | - |
| `propylene-oxide` | `ethylene`, `chlor-alkali`, `propylene-pdh`, `hydrogen-peroxide` | steam, electricity, cooling-water, chilled-water, sodium-hydroxide, water | styrene |
| `butadiene` | `ethylene`, `n-methyl-2-pyrrolidone` | steam, electricity, cooling-water | c4-raffinate, c4-acetylenes-purge |
| `cumene-phenol` | `propylene-pdh`, `btx` | electricity, steam, cooling-water | phenol |
| `carbon-capture` | `cement-clinker`, `bioethanol` | steam, electricity, cooling-water | - |
| `lime` | - | electricity | calcium-oxide |
| `aluminium` | `power-generation`, `alumina` | electricity, cooling-water | - |
| `npk-fertilizers` | `ammonia`, `nitric-acid`, `ammonium-nitrate`, `phosphoric-acid`, `potassium-chloride` | steam, electricity, cooling-water | ammonium-nitrate/solution-95, calcium-carbonate, silicon-dioxide |
| `ammonium-sulfate` | `ammonia`, `sulfuric-acid` | steam, electricity, cooling-water | ammonium-sulfate |
| `toluene-hda` | `hydrogen` | electricity, steam, cooling-water | biphenyl, hydrogen, methane |
| `e-fuels` | `hydrogen`, `air-separation`, `methanol`, `carbon-capture`, `direct-air-capture` | electricity, cooling-water | diesel, naphtha |
| `plastic-pyrolysis` | `polyethylene`, `polypropylene`, `pet` | electricity, cooling-water, water | plastic-pyrolysis-gas |
| `hydrocracking` | `hydrogen`, `refinery-distillation` | electricity, cooling-water | kerosene, naphtha, liquefied-petroleum-gas, refinery-fuel-gas, unconverted-oil, hydrogen-sulfide |
| `sulfur-recovery` | `hydrotreating` | electricity | steam |
| `bio-ethylene` | `bioethanol` | steam, electricity, cooling-water | - |
| `waste-incineration` | `ammonium-hydroxide` | water | steam |
| `caprolactam` | `ammonia`, `sulfuric-acid`, `btx`, `cyclohexanone`, `oleum` | electricity, steam, cooling-water | ammonium-sulfate |
| `acrylonitrile` | `ammonia`, `propylene-pdh` | electricity, steam, cooling-water | hydrogen-cyanide, acetonitrile |
| `mdi-tdi` | `chlor-alkali`, `btx`, `formaldehyde`, `chlorine-from-hcl` | electricity, steam, cooling-water, chilled-water, water | polymeric-mdi, hydrogen-chloride |
| `polystyrene` | `styrene` | electricity, methane, cooling-water | - |
| `biogas` | - | electricity | digestate |
| `hydrogen-peroxide` | - | electricity, steam, cooling-water | - |
| `titanium-dioxide` | `sulfuric-acid` | electricity, steam, cooling-water, chilled-water | - |
| `power-generation` | `ammonium-hydroxide` | - | gypsum |
| `demineralised-water` | - | electricity | - |
| `refrigeration` | - | electricity, cooling-water | - |
| `mto-olefins` | `methanol` | electricity, steam, cooling-water | propylene, c4-olefin-cut, c5-plus-cut, olefins-tail-gas, steam |

## Discovery queue of the issue

State of the additional leads listed in #174. "Process folders" can still include design briefs without a flowsheet.

| Lead in the issue | State | Library | Note |
| --- | --- | --- | --- |
| Hydrogen cyanide | process folders | [`hydrogen-cyanide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-cyanide-1) | Andrussow. BMA is open. |
| Calcium carbide and calcium cyanamide | briefs | [#883](883-calcium-carbide.md), [#887](887-calcium-carbide.md), [#935](935-cyanamides.md) | Two carbide briefs overlap: [#883](883-calcium-carbide.md) and [#887](887-calcium-carbide.md). |
| Magnesium metal | briefs | [#787](787-primary-magnesium.md) | Pidgeon route. |
| Titanium metal | briefs | [#1163](1163-titanium-sponge.md) | Kroll route. |
| Nickel refining | briefs | [#786](786-primary-nickel.md), [#1624](1624-nickel-carbonyl-refining.md) | Primary nickel and carbonyl refining. |
| Copper and cobalt | briefs | [#777](777-primary-copper-smelting.md), [`copper-sx-ew-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/copper-sx-ew-1), [#776](776-cobalt-refining.md) | Smelting, leaching and cobalt refining. |
| Sodium metal | briefs | [#1241](1241-sodium-metal.md) | Molten salt electrolysis. |
| Potassium sulfate | briefs | [#1670](1670-potassium-sulfate.md) | Mannheim, with hydrogen chloride. |
| Glass, mineral wool, ceramics, silicon | both | [#1019](1019-glass-manufacture.md), [#987](987-glass-fibre.md), [#1048](1048-insulation.md), [#781](781-fired-construction-ceramics.md), [#782](782-technical-ceramics.md), [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1), [#1148](1148-polysilicon.md) | Glass, stone wool, ceramics and silicon. |
| Higher olefins | both | [`linear-alpha-olefins-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/linear-alpha-olefins-1), [#1351](1351-higher-olefins.md) | SHOP type. The brief covers olefins from isobutene. |
| Butanols, 2-butanone, 1,4-butanediol, butyrolactone | both | [`oxo-butanols-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/oxo-butanols-1), [`butanone-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butanone-1), [`1-4-butanediol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/1-4-butanediol-1), [#880](880-butyrolactone.md) | Butyrolactone is a brief. |
| Ethanolamines, ethylbenzene and styrene, melamine | both | [`ethanolamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethanolamines-1), [`ethylbenzene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylbenzene-1), [`styrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1), [#1080](1080-melamine-guanamines.md) | Melamine is a brief. |
| Acrylic, methacrylic and maleic chemistry | both | [`acrylic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylic-acid-1), [`acrylate-esters-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylate-esters-1), [`methyl-methacrylate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methyl-methacrylate-1), [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1), [#1090](1090-methacrylic-acid.md) | Methacrylic acid is a brief. |
| Benzoic acid, benzaldehyde, chloroacetic acid, cyanuric chloride | both | [`benzoic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/benzoic-acid-1), [`chloroacetic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chloroacetic-acid-1), [#740](740-benzaldehyde.md), [#937](937-cyanuric-acid-cyanuric-chloride.md) | Benzaldehyde and cyanuric chloride are briefs. |
| Furfural, glyoxal, glyoxylic acid, oxalic acid | both | [`oxalic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/oxalic-acid-1), [#1014](1014-furfural.md), [#1021](1021-glyoxal.md), [#1022](1022-glyoxylic-acid.md) | Only oxalic acid has a flowsheet. |
| Hexamethylenediamine, adiponitrile, polyamides | process folders | [`hexamethylenediamine-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hexamethylenediamine-1), [`adiponitrile-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/adiponitrile-1), [`polyamide-66-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-66-1), [`polyamide-6-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-6-1) | Full chain. |
| Cyclododecanol, cyclododecanone, laurolactam | briefs | [#939](939-cyclododecatriene.md), [#938](938-cyclododecanol.md), [`polyamide-12-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-12-1) | No brief makes laurolactam as its product. |
| Cellulose derivatives, resins, elastomers, polyurethanes | both | [#731](731-cellulose-acetate.md), [#719](719-carboxymethylcellulose.md), [#972](972-epoxy-resins.md), [#1143](1143-phenolic-resins.md), [`polybutadiene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polybutadiene-1), [#1155](1155-styrene-butadiene-rubber.md), [#1149](1149-polyurethane-foam.md) | Only polybutadiene has a flowsheet here. |
| Sulfite, soda and organosolv pulp | briefs | [#1132](1132-mechanical-and-sulfite-pulping.md), [#874](874-biorefinery-multiproduct.md) | Soda pulping is open. |
| Sugar, starch, fermentation acids, enzymes | both | [#1160](1160-sugar.md), [#725](725-native-starch-extraction.md), [#923](923-citric-acid.md), [`lactic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lactic-acid-1), [#969](969-enzyme-production.md) | Lactic acid has a flowsheet. |
| Oilseeds, fats, soap, biodiesel, glycerol | both | [#977](977-edible-oil-refining.md), [#978](978-fatty-acids.md), [#979](979-fatty-alcohols.md), [#1688](1688-soap.md), [`biodiesel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biodiesel-1), [`glycerol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/glycerol-1) | The oil brief starts at crude oil, so oilseed extraction is open. |
| Pharmaceutical examples | process folders | [`paracetamol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/paracetamol-1), [`acetylsalicylic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetylsalicylic-acid-1), [`ibuprofen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ibuprofen-1), [`penicillin-g-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/penicillin-g-1) | Explicit product boundaries. |
| Gas treating and NGL recovery | process folders | [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1), [`acid-gas-removal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acid-gas-removal-1) | Physical solvents are a design brief. |
| LNG; PSA and membrane gases | both | [`lng-terminal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lng-terminal-1), [#1645](1645-natural-gas-liquefaction.md), [#1640](1640-oxygen-vpsa.md), [#1646](1646-on-site-nitrogen-generation.md) | Regasification is open: see [new leads](#new-leads). |
| Methanation, gasification, chemical looping | both | [`e-methane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-methane-1), [#1305](1305-coal-gasification.md), [#1392](1392-coal-conversion-processes.md) | Chemical looping is open. |
| Desalination, brine, water reuse, solvent recovery | briefs | [#1359](1359-reverse-osmosis-desalination.md), [#1370](1370-water-desalination.md), [#1301](1301-chemicals-from-brine.md), [#2034](2034-propanol-benzene-psd.md), [#2035](2035-ethanol-extractive-distillation.md) | Water reuse is open. |
| Sulfur recovery, tail gas, flue gas NOx and SOx | both | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1), [`claus-tail-gas-treating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/claus-tail-gas-treating-1), [`nox-n2o-abatement-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nox-n2o-abatement-1), [#1337](1337-air-emission-control.md) | Flue gas desulfurisation is a brief. |
| Battery, metal and polymer recycling | both | [#1108](1108-lithium-ion-battery-recycling.md), [#1357](1357-metals-recycling.md), [`bhet-pet-glycolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bhet-pet-glycolysis-1), [`caprolactam-pa6-recycling-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/caprolactam-pa6-recycling-1), [`pet-mechanical-recycling-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pet-mechanical-recycling-1) | Battery and metal recycling are briefs. |
| Wet oxidation and hydrothermal conversion | mostly open | [#822](822-microalgae-fuels.md) | Hydrothermal liquefaction appears as an alternative only. Wet oxidation: see [new leads](#new-leads). |

The reusable-operation queue of the issue is covered by the "operation lead" rows below and by
[separation operations (#823)](823-separation-operations-solids-handling.md),
[reaction methods (#828)](828-industrial-reaction-methods.md) and
[equipment and utilities (#860)](860-equipment-reactors-energy-utilities.md).

## Ullmann's Encyclopedia

The topic indices (inorganic and organic chemicals, polymers, metals, energy, biotechnology, renewables, food, environment,
process engineering) could not be read, so **no topic index is crosswalked here**. What exists is a sorting by title, made from
the lists in the child issues. It also covers Kirk-Othmer.

| Page | Records |
| --- | ---: |
| [Separation operations and solids handling](823-separation-operations-solids-handling.md) | 62 |
| [Plant design, operations and methods](824-plant-design-operations-methods.md) | 65 |
| [Industrial biology and biotechnology](825-industrial-biology-biotechnology.md) | 32 |
| [Measurement and characterization](827-measurement-analytical-characterization.md) | 108 |
| [Reaction methods and process equipment](828-industrial-reaction-methods.md) | 37 |
| [Cross-cutting sectors and materials](830-cross-cutting-sectors-materials.md) | 93 |
| [Engineering methods and supporting references](832-engineering-methods-supporting-references.md) | 103 |
| [Regulation, management and reference](833-regulation-management-reference.md) | 40 |
| [Pharmaceutical actives and dosage forms](838-pharmaceutical-actives-dosage-forms.md) | 84 |
| [Pharmaceutical ingredients and formulations](849-pharmaceutical-ingredients-formulations.md) | 9 |
| [Equipment, reactors and energy utilities](860-equipment-reactors-energy-utilities.md) | 45 |
| [Principles and design methods](1092-principles-and-design-methods-crosswalk.md) | 34 |

Product chapters have discovery briefs of their own. The issue counts 1,218 Ullmann and 927 Kirk-Othmer titles; this page does
not show which of them remain unsorted. To close the topic indices, a person with access can export the article list per topic,
titles and DOIs only.

## Wikipedia: direct entries

### Read on the category page

Names are in the order of the category page.

| Entry | Disposition | Library | Reason |
| --- | --- | --- | --- |
| Chemical process | out of scope | - | General concept. |
| Acheson process | linked issue | [#179](https://github.com/ChemE-as-Code/process-library/issues/179), [`silicon-carbide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-carbide-1) | Silicon carbide. |
| Adsorption | operation lead | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Pressure swing adsorption is the example. |
| Aeration | operation lead | [`utility-wwtp`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-wwtp) | Fine-pore aeration of the activated sludge tanks. |
| Alkali manufacture | route under an existing issue | [#121](https://github.com/ChemE-as-Code/process-library/issues/121), [#177](https://github.com/ChemE-as-Code/process-library/issues/177), [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1), [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-1) | Family title: caustic soda and soda ash have their own issues. |
| Alkaline water electrolysis | route under an existing issue | [#117](https://github.com/ChemE-as-Code/process-library/issues/117) | Variant `alkaline` of the hydrogen entry, without a process yet. |
| Alkylation | linked issue | [#1275](1275-isobutane-alkylation.md) | Isobutane alkylation is the brief; other alkylations belong to their products. |
| Aludel | historical | - | Alchemical vessel, not a process. |
| Ames process | out of scope | [#1166](1166-uranium-conversion.md) | Uranium metal by metallothermic reduction. The nearest brief stops at UF₆, and enrichment is out of scope there by maintainer decision. |
| Amine gas treating | operation lead | [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1), [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Operation in both folders. |
| Amine-boranes | out of scope | - | Compound class without a defined plant. |
| Ammonia production | linked issue | [#304](https://github.com/ChemE-as-Code/process-library/issues/304), [`ammonia-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonia-1) | Same product. |
| Anodic protection | out of scope | - | Corrosion protection method. |
| Anthraquinone process | linked issue | [#170](https://github.com/ChemE-as-Code/process-library/issues/170), [`hydrogen-peroxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-peroxide-1) | Hydrogen peroxide. |
| Asymmetric hydrogenation | operation lead | [#1186](1186-chiral-compounds.md) | Reaction class. Needs a named chiral product. |
| Atomic layer etching | operation lead | [#1235](1235-semiconductor-fabrication.md) | Step inside semiconductor fabrication. |
| Atomic vapor laser isotope separation | out of scope | [#1166](1166-uranium-conversion.md) | Uranium enrichment is out of scope by maintainer decision on [#1166](1166-uranium-conversion.md). |
| Ballotechnics | out of scope | - | Shock-induced reaction research. |
| Bayer process | linked issue | [#178](https://github.com/ChemE-as-Code/process-library/issues/178), [`alumina-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/alumina-1) | Alumina. |
| Becher process | deferred | [`titanium-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1) | Synthetic rutile from ilmenite. The folder buys it as a feed and nothing makes it: see [new leads](#new-leads). |
| Bioconversion | operation lead | [#1175](1175-biocatalysis.md) | Class of operations. |
| Birkeland–Eyde process | historical | [#119](https://github.com/ChemE-as-Code/process-library/issues/119) | Arc nitrogen fixation, replaced by ammonia oxidation. |
| Bleaching of wood pulp | operation lead | [`kraft-pulp-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/kraft-pulp-1), [`chlorine-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-dioxide-1) | Step of the pulp mill; the bleaching chemical has its own folder. |
| BMA process | route under an existing issue | [`hydrogen-cyanide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-cyanide-1) | Variant `bma` of the hydrogen cyanide entry. The folder is the Andrussow route. |
| Boiler blowdown | operation lead | [#122](https://github.com/ChemE-as-Code/process-library/issues/122), [`utility-steam-ng-boiler`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-steam-ng-boiler) | Continuous blowdown is part of the boiler. |
| Borax method | route under an existing issue | [#791](791-gold-recovery-refining.md) | Mercury-free gold smelting, a small-scale variant of gold recovery. |
| Brin process | historical | [#173](https://github.com/ChemE-as-Code/process-library/issues/173) | Oxygen by barium oxide cycling, replaced by air separation. |
| Burton process | historical | [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | Early thermal cracking, replaced by catalytic cracking. |
| Calcination | operation lead | [`lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1), [`cement-clinker-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cement-clinker-1) | Lime and clinker kilns are the examples. |
| Calcium looping | route under an existing issue | [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Possible capture variant. `coverage.yaml` does not list it. |
| Carbon dioxide reforming | route under an existing issue | [#117](https://github.com/ChemE-as-Code/process-library/issues/117), [#118](https://github.com/ChemE-as-Code/process-library/issues/118) | Synthesis gas variant. No separate product. |
| Carbonization | operation lead | [`coke-oven-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/coke-oven-1), [#903](903-charcoal.md) | Coke and charcoal are the examples. |
| Carbonyl metallurgy | linked issue | [#1624](1624-nickel-carbonyl-refining.md), [#1598](1598-iron-pentacarbonyl.md) | Nickel and iron carbonyl. |
| Castner process | historical | [#1241](1241-sodium-metal.md) | Older sodium route. The brief uses molten salt electrolysis of sodium chloride. |
| Castner–Kellner process | historical | [#121](https://github.com/ChemE-as-Code/process-library/issues/121) | Mercury cell. `coverage.yaml` keeps the variant `mercury` as legacy. |
| Catalytic chain transfer | out of scope | - | Polymerisation mechanism. |
| Catalytic combustion | operation lead | [`nox-n2o-abatement-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nox-n2o-abatement-1) | Gas treatment technique. The folder is the nearest catalytic tail-gas example. |
| Catalytic reforming | linked issue | [#637](https://github.com/ChemE-as-Code/process-library/issues/637), [`catalytic-reforming-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/catalytic-reforming-1) | Same process. |
| Catalytic resonance theory | out of scope | - | Theory. |
| Cathodic disbonding | out of scope | - | Coating failure mode. |
| Cathodic modification | out of scope | - | Alloying technique against corrosion. |
| Cathodic protection | out of scope | - | Corrosion protection method. |
| Charring | operation lead | [#903](903-charcoal.md), [#1187](1187-coal-pyrolysis.md) | Charcoal and coal char are the examples. |
| Chemical milling | operation lead | [#1089](1089-metal-surface-finishing.md) | Metal finishing step. |
| Chemical transformation | out of scope | - | General concept. |
| Chemical vapor deposition | linked issue | [#1302](1302-chemical-vapor-deposition.md) | Coated float glass is the reference case. |
| Chloralkali process | linked issue | [#121](https://github.com/ChemE-as-Code/process-library/issues/121), [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Same process. |
| Chloride process | linked issue | [#463](https://github.com/ChemE-as-Code/process-library/issues/463), [`titanium-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1) | Titanium dioxide, variant `chloride`. |
| Chlorine-free germanium processing | route under an existing issue | [#790](790-germanium-recovery.md), [#1018](1018-germanium-compounds.md) | Variant of germanium recovery and purification. |
| Clarifying agent | out of scope | [#925](925-coagulants-flocculants.md) | Auxiliary class. Flocculants have a brief. |
| Coalbed methane extraction | out of scope | [#181](https://github.com/ChemE-as-Code/process-library/issues/181) | Gas extraction. Treatment of the gas falls under natural gas processing. |
| Coal pollution mitigation | operation lead | [`power-generation-coal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-coal-1), [#1337](1337-air-emission-control.md) | Flue gas cleaning is modelled in the coal plant. |
| Coated fabrics | linked issue | [#1065](1065-synthetic-leather.md) | Synthetic leather is the nearest brief. |
| Coated paper | route under an existing issue | [#1136](1136-paper-paperboard.md) | Grade of paper and paperboard. |
| Cobalt extraction | linked issue | [#776](776-cobalt-refining.md) | The brief starts at purchased cobalt hydroxide. Ore processing stays **OPEN**. |
| Cohobation | historical | - | Repeated distillation, a historical technique. |
| Contact process | linked issue | [#175](https://github.com/ChemE-as-Code/process-library/issues/175), [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | Sulfuric acid. |
| Continuous foam separation | operation lead | - | No example found in the library. |
| Copper sweetening | route under an existing issue | [#858](858-motor-gasoline-blending.md), [#859](859-aviation-fuels.md) | Mercaptan removal from gasoline and kerosene. Historical status **OPEN**. |
| Coprecipitation | operation lead | [#1112](1112-cathode-active-materials.md) | Battery cathode precursors are the example. |
| Cracking (chemistry) | route under an existing issue | [#176](https://github.com/ChemE-as-Code/process-library/issues/176), [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1), [`hydrocracking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrocracking-1), [#1630](1630-visbreaking.md) | Family: steam, catalytic, hydro- and thermal cracking each have an issue. |
| Cronak process | operation lead | [#1335](1335-electroplating.md) | Chromate passivation after zinc plating. |
| Cryogenic gas plant | linked issue | [#173](https://github.com/ChemE-as-Code/process-library/issues/173), [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1), [#1126](1126-helium-recovery.md), [#1646](1646-on-site-nitrogen-generation.md) | Air separation, helium and on-site nitrogen. |
| Crystallization of polymers | out of scope | - | Physical phenomenon. |
| CrystaSulf | route under an existing issue | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) | Small-scale sulfur recovery from sour gas. |
| Cumene process | linked issue | [#132](https://github.com/ChemE-as-Code/process-library/issues/132), [`cumene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cumene-1), [`acetone-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetone-1) | Cumene, phenol and acetone. |
| Curing (chemistry) | operation lead | [#1260](1260-tire-manufacture.md) | Operation inside resin and rubber products. |
| Deacon process | route under an existing issue | [`chlorine-from-hcl-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-from-hcl-1) | Oxidation of hydrogen chloride, variant `catalytic-oxidation`. |
| Dealkylation | route under an existing issue | [#302](https://github.com/ChemE-as-Code/process-library/issues/302), [`hda-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hda-1) | Toluene hydrodealkylation is the library's example. |
| Decaffeination | route under an existing issue | [#1310](1310-coffee.md) | Outside the gate of the coffee brief, so it is an open variant. |
| Decrepitation | out of scope | - | Physical phenomenon. |
| Deicing | out of scope | [`formate-salts-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formate-salts-1) | Product use, not a production process. |
| Deposition (chemistry) | out of scope | - | General concept. |
| Deposition (phase transition) | out of scope | - | General concept. |
| Derivatization | out of scope | - | Analytical technique. |
| Desiccation | operation lead | [#1323](1323-desiccants.md) | Drying. Desiccants have a brief. |
| Detonation spraying | operation lead | - | Thermal spraying technique. No example found; [#1246](1246-steel-surface-coating.md) leaves thermal spraying out. |
| Dihydroxylation | out of scope | - | Laboratory reaction class. |
| Disproportionation | operation lead | [`toluene-disproportionation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/toluene-disproportionation-1) | Reaction class with one named example. |
| Dissociation (chemistry) | out of scope | - | General concept. |
| Dow process (bromine) | linked issue | [#136](https://github.com/ChemE-as-Code/process-library/issues/136), [`bromine-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bromine-1) | Bromine from brine. |
| Dow process (phenol) | historical | [#1142](1142-phenol.md) | Chlorobenzene hydrolysis. The phenol brief records it as no longer used in Europe. |
| Downs cell | linked issue | [#1241](1241-sodium-metal.md) | Sodium metal. |
| Downstream processing | operation lead | [`monoclonal-antibody-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/monoclonal-antibody-1), [`l-lysine-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/l-lysine-1) | Recovery section of a bioprocess. |
| Dust explosion | out of scope | - | Hazard. |
| Effervescence | out of scope | - | Phenomenon. |
| Efflorescence | out of scope | - | Phenomenon. |
| Electrochemical engineering | out of scope | - | Discipline. |
| Electrochemical fluorination | deferred | - | Route to perfluorinated compounds. Needs a named product first. |
| Electrodialysis | operation lead | [#1020](1020-gluconic-acid.md), [#1599](1599-pickling-acid-regeneration.md) | Mentioned in both briefs. No modelled example found. |
| Electrolysis | operation lead | [#117](https://github.com/ChemE-as-Code/process-library/issues/117), [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1), [`hydrogen-pem-electrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-pem-electrolysis-1) | Operation in both folders. |
| Electrolytic process | operation lead | [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1), [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Overlaps Electrolysis. |
| Electrometallurgy | operation lead | [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1), [`copper-sx-ew-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/copper-sx-ew-1) | Operation family. |
| Electropolishing | operation lead | [#1089](1089-metal-surface-finishing.md) | Metal finishing step. |
| Electrotyping | historical | [#1335](1335-electroplating.md) | Old plating technique for printing plates. |
| Electrowinning | operation lead | [`copper-sx-ew-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/copper-sx-ew-1) | Copper cathode, design brief only. |
| Emulsion polymerization | operation lead | [#1666](1666-paste-pvc.md), [#1155](1155-styrene-butadiene-rubber.md) | Paste PVC and styrene-butadiene rubber. |
| Emulsion stabilization using polyelectrolytes | out of scope | [#967](967-emulsions.md) | Formulation principle. |
| Equilibrium catalyst | out of scope | [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | State of a catalyst, not a process. |
| Etching | operation lead | [#1235](1235-semiconductor-fabrication.md) | Step inside semiconductor fabrication. |
| Ether cleavage | out of scope | - | Laboratory reaction class. |
| Exfoliation (chemistry) | deferred | [#1693](1693-expanded-perlite-vermiculite.md) | Needs a product. Expanded vermiculite is the nearest brief. |
| Fajans–Paneth–Hahn Law | out of scope | - | Physical law. |
| Fasil process | linked issue | [#169](https://github.com/ChemE-as-Code/process-library/issues/169), [`formaldehyde-silver-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-silver-1) | Silver catalyst route, variant `silver` of formaldehyde. |
| FFC Cambridge process | route under an existing issue | [#1163](1163-titanium-sponge.md) | Molten salt reduction of titanium oxide, beside the Kroll route. Industrial use **OPEN**. |
| Fischer assay | out of scope | [#1199](1199-oil-shale-processing.md) | Laboratory yield test for oil shale. |
| Flash vacuum pyrolysis | out of scope | - | Laboratory technique. |
| Flocculation | operation lead | [#925](925-coagulants-flocculants.md), [#1117](1117-drinking-water-treatment.md) | Flocculant product and its use in water treatment. |
| Fluid catalytic cracking | linked issue | [#646](https://github.com/ChemE-as-Code/process-library/issues/646), [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | Same process. |
| Fluidization | operation lead | [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1), [`acrylonitrile-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylonitrile-1) | Contacting principle used in both folders. |
| Fluidized bed combustion | operation lead | [#122](https://github.com/ChemE-as-Code/process-library/issues/122) | Combustion variant of steam raising. No example found. |
| Fluoroether E-1 | deferred | - | Single fluorinated compound. Current production **OPEN**. |
| 6:2-Fluorotelomersulfonic acid | deferred | - | Single PFAS compound. Current production **OPEN**. |
| Foam separation | operation lead | - | No example found in the library. |
| Formox process | linked issue | [#169](https://github.com/ChemE-as-Code/process-library/issues/169), [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-1) | Variant `metal-oxide` of formaldehyde. |
| Fowler process | deferred | - | Cobalt trifluoride route to perfluorocarbons. Needs a named product. |
| Frank–Caro process | route under an existing issue | [#935](935-cyanamides.md) | Calcium cyanamide, the brief's product. |
| Galvanization | linked issue | [#1246](1246-steel-surface-coating.md) | Hot-dip galvanising. |
| Chemical garden | out of scope | - | Demonstration experiment. |
| Glycol dehydration | operation lead | [#181](https://github.com/ChemE-as-Code/process-library/issues/181), [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1) | Triethylene glycol unit in the folder. |
| Haber–Bosch process | linked issue | [#304](https://github.com/ChemE-as-Code/process-library/issues/304), [`ammonia-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonia-1) | Ammonia. |
| Hall–Héroult process | linked issue | [#658](https://github.com/ChemE-as-Code/process-library/issues/658), [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) | Primary aluminium. |
| Haworth synthesis | out of scope | - | Laboratory synthesis. |
| Holt-Dern process | historical | [#798](798-silver-recovery-refining.md), [#791](791-gold-recovery-refining.md) | Silver and gold from low-grade ores. |
| Hou's process | route under an existing issue | [#177](https://github.com/ChemE-as-Code/process-library/issues/177), [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-1) | Variant `hou` of soda ash, without a process yet. |
| Hydrochloric acid regeneration | linked issue | [#1599](1599-pickling-acid-regeneration.md) | Spent pickling acid. |
| Hydrodenitrogenation | route under an existing issue | [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | Side reaction of hydrotreating. |
| Hydrodeoxygenation | deferred | [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | Key step of hydrotreated vegetable oil, which has no brief: see [new leads](#new-leads). |
| Hydrodesulfurization | linked issue | [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | Gas oil desulfurisation. |
| Hydrodimerization | operation lead | [`adiponitrile-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/adiponitrile-1) | Electrohydrodimerisation of acrylonitrile. |
| Hydrogen assisted magnesiothermic reduction | route under an existing issue | [#1163](1163-titanium-sponge.md) | Development route to titanium. Industrial use **OPEN**. |
| Hydrometallurgy | operation lead | [`copper-sx-ew-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/copper-sx-ew-1), [#776](776-cobalt-refining.md) | Operation family. |
| Hydrothermal liquefaction | route under an existing issue | [#822](822-microalgae-fuels.md) | Recorded as an alternative in the microalgae brief. Other feeds stay **OPEN**. |
| Integrated gasification combined cycle | route under an existing issue | [#469](https://github.com/ChemE-as-Code/process-library/issues/469), [#1305](1305-coal-gasification.md) | Variant of power generation. The gasification step has a brief. |
| Intramolecular vibrational energy redistribution | out of scope | - | Physical phenomenon. |
| Inverse vulcanization | out of scope | - | Research chemistry. |
| Ion beam mixing | out of scope | [#1050](1050-ion-beam-techniques.md) | Research technique. Ion beam methods have a brief. |
| Ion plating | operation lead | [#1367](1367-thin-film-deposition.md) | Thin-film deposition technique. |
| IsaKidd refining technology | route under an existing issue | [#777](777-primary-copper-smelting.md) | Cathode stripping in copper electrorefining, which the brief includes. |
| Isothermal microcalorimetry | out of scope | - | Measurement method. |
| Kraft process | linked issue | [#180](https://github.com/ChemE-as-Code/process-library/issues/180), [`kraft-pulp-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/kraft-pulp-1) | Bleached kraft pulp. |
| Kroll process | linked issue | [#1163](1163-titanium-sponge.md) | Titanium sponge. |
| Krupp–Renn process | historical | [#1054](1054-direct-reduced-iron.md) | Rotary kiln iron reduction. Direct reduced iron has a brief. |
| Kværner process | route under an existing issue | [#117](https://github.com/ChemE-as-Code/process-library/issues/117), [`carbon-black-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-black-1) | Hydrogen and carbon from methane. Not listed as a variant in `coverage.yaml`. |
| Leblanc process | historical | [#177](https://github.com/ChemE-as-Code/process-library/issues/177) | Replaced by the Solvay process. |
| Linde–Frank–Caro process | historical | [#117](https://github.com/ChemE-as-Code/process-library/issues/117) | Hydrogen from water gas by condensation. Historical. |
| List of purification methods in chemistry | out of scope | - | List page. |
| List of wastewater treatment technologies | out of scope | [#124](https://github.com/ChemE-as-Code/process-library/issues/124) | List page, used as a lead source only. |
| Chemical looping combustion | route under an existing issue | [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Possible capture variant. `coverage.yaml` does not list it. |
| Chemical looping reforming and gasification | route under an existing issue | [#117](https://github.com/ChemE-as-Code/process-library/issues/117), [#1305](1305-coal-gasification.md) | Possible hydrogen and syngas variant. |
| Mannheim process | linked issue | [#1670](1670-potassium-sulfate.md) | Potassium sulfate with hydrogen chloride. |
| Mass deacidification | out of scope | - | Paper conservation service. |
| Mercury silvering | historical | - | Old mirror making. |
| Merox | route under an existing issue | [#859](859-aviation-fuels.md), [#858](858-motor-gasoline-blending.md) | Mercaptan oxidation. The aviation fuel brief reviewed it and found no open capacity record. |
| Metal vapor synthesis | out of scope | - | Laboratory technique. |
| Metal-induced crystallization | out of scope | - | Thin-film research technique. |
| Methanation | operation lead | [`e-methane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-methane-1), [#1392](1392-coal-conversion-processes.md) | Synthetic natural gas in both. |
| Micro-compounding | out of scope | - | Laboratory-scale extrusion. |
| Micro-pulling-down | out of scope | - | Crystal growth for research samples. |
| Molecular laser isotope separation | out of scope | [#1166](1166-uranium-conversion.md) | Uranium enrichment is out of scope by maintainer decision on [#1166](1166-uranium-conversion.md). |
| Molecular layer deposition | out of scope | [#1367](1367-thin-film-deposition.md) | Thin-film technique without a bulk product. |
| Mond process | linked issue | [#1624](1624-nickel-carbonyl-refining.md) | Nickel carbonyl refining. |
| Monsanto process | route under an existing issue | [#128](https://github.com/ChemE-as-Code/process-library/issues/128), [`acetic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-1) | Rhodium carbonylation. The folder is the iridium variant. |
| Natural-gas processing | linked issue | [#181](https://github.com/ChemE-as-Code/process-library/issues/181), [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1) | Same process. |
| Newbery–Vautin chlorination process | historical | [#791](791-gold-recovery-refining.md) | Old gold extraction route. |
| Nitrophosphate process | linked issue | [#617](https://github.com/ChemE-as-Code/process-library/issues/617), [`npk-fertilizers-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/npk-fertilizers-1) | Variant `nitrophosphate`. |
| Oil refinery | linked issue | [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | Site, not one process. The units have separate entries. |
| Olin Raschig process | route under an existing issue | [#141](https://github.com/ChemE-as-Code/process-library/issues/141), [`hydrazine-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrazine-1) | Hydrazine with hypochlorite. Rejected in the folder's route choice. |
| OMEGA process | route under an existing issue | [#172](https://github.com/ChemE-as-Code/process-library/issues/172), [`ethylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-glycol-1) | Variant `omega`, without a process yet. |
| Organosolv | route under an existing issue | [#874](874-biorefinery-multiproduct.md), [#1132](1132-mechanical-and-sulfite-pulping.md) | The biorefinery brief contains an organosolv lignin step. |
| Osmotic dehydration | operation lead | - | Food drying step. No example found. |
| Ostwald process | linked issue | [#119](https://github.com/ChemE-as-Code/process-library/issues/119), [`nitric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nitric-acid-1) | Nitric acid. |
| OxFA process | route under an existing issue | [#185](https://github.com/ChemE-as-Code/process-library/issues/185), [`formic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formic-acid-1) | Formic acid from biomass. Industrial use **OPEN**. |
| Paper chemicals | deferred | [#1136](1136-paper-paperboard.md) | Product family. Needs a named product. |
| Paraffin oxidation | deferred | - | Route to synthetic fatty acids. Needs a named product and current plant. |
| Pechini process | out of scope | - | Laboratory oxide synthesis. |
| Pedersen process | route under an existing issue | [#178](https://github.com/ChemE-as-Code/process-library/issues/178) | Alumina through a smelted slag. Current use **OPEN**. |
| Penex | route under an existing issue | [#1633](1633-light-naphtha-isomerisation.md) | Light naphtha isomerisation. |
| Peroxide process | linked issue | [#141](https://github.com/ChemE-as-Code/process-library/issues/141), [`hydrazine-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrazine-1) | Hydrazine hydrate through the ketazine. |
| Petersen matrix | out of scope | [`wwtp-adm1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/wwtp-adm1) | Notation for biochemical models, not a process. |
| Phosphorolysis | out of scope | - | Biochemical reaction. |
| Photochlorination | operation lead | [`benzyl-chloride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/benzyl-chloride-1) | Side-chain chlorination of toluene. |
| Photoelectrochemical reduction of carbon dioxide | out of scope | [`co2-electrolysis-bpm-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/co2-electrolysis-bpm-1) | Research topic. The folder is an electrolysis cell. |
| Pidgeon process | linked issue | [#787](787-primary-magnesium.md) | Magnesium from dolomite. |
| Plasma electrolytic oxidation | operation lead | [#1089](1089-metal-surface-finishing.md) | Surface treatment beside anodising. |
| Plasma polymerization | out of scope | [#1367](1367-thin-film-deposition.md) | Thin-film technique without a bulk product. |
| Plastic-to-Liquid | route under an existing issue | [#647](https://github.com/ChemE-as-Code/process-library/issues/647), [`plastic-pyrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/plastic-pyrolysis-1) | Plastic waste to oil. |
| Post-combustion capture | linked issue | [#638](https://github.com/ChemE-as-Code/process-library/issues/638), [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Amine capture from flue gas. |
| Powder coating on glass | operation lead | [#1306](1306-powder-coating-process.md) | Powder coating. The brief coats steel. |
| Process | out of scope | - | General concept. |
| Process chemistry | out of scope | - | Discipline. |
| Process engineering | out of scope | - | Discipline. |
| Propane refrigeration | operation lead | [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-chiller) | Refrigeration duty. The chiller uses another refrigerant; no propane loop was found. |
| Chemical pulping process | linked issue | [#180](https://github.com/ChemE-as-Code/process-library/issues/180), [`kraft-pulp-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/kraft-pulp-1), [#1132](1132-mechanical-and-sulfite-pulping.md) | Kraft and sulfite pulping. |
| Pulse electrolysis | operation lead | [#117](https://github.com/ChemE-as-Code/process-library/issues/117) | Operating mode of electrolysis. |
| Pyrolysis | operation lead | [#647](https://github.com/ChemE-as-Code/process-library/issues/647), [`plastic-pyrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/plastic-pyrolysis-1), [#1187](1187-coal-pyrolysis.md) | Operation with two named examples. |
| Pyroprocessing | out of scope | [#1166](1166-uranium-conversion.md) | Hot metallurgical or nuclear processing. Nuclear fuel reprocessing has no entry. |
| Quenching (scrubber) | operation lead | [`titanium-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1) | Gas cooling step. |
| Raschig hydroxylamine process | route under an existing issue | [#182](https://github.com/ChemE-as-Code/process-library/issues/182), [`hydroxylamine-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydroxylamine-1) | Rejected in the folder's route choice. |
| Raschig–Hooker process | historical | [#1142](1142-phenol.md) | Phenol through chlorobenzene. Same basis as Dow process (phenol). |

### Confirmed from their articles

These belong to the second page of the category, which we could not open. Each is named in the category list of its own article.

| Entry | Disposition | Library | Reason |
| --- | --- | --- | --- |
| Reactive flash volatilization | out of scope | - | Research route from biomass to synthesis gas. |
| Recrystallization (chemistry) | operation lead | [`adipic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/adipic-acid-1) | Purification step. |
| Rectisol | route under an existing issue | [`acid-gas-removal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acid-gas-removal-1) | Cold methanol wash, the folder's reference type. Design brief only. |
| Redistribution (chemistry) | operation lead | [#1696](1696-monosilane-disilane.md) | Ligand exchange, used in silane production. |
| Refinery | out of scope | - | General term. See Oil refinery. |
| Reflux | out of scope | - | Operating technique inside distillation. |
| Refrigeration | linked issue | [#45](https://github.com/ChemE-as-Code/process-library/issues/45), [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-chiller), [`utility-brine-minus-30`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-brine-minus-30) | Site utility. |
| Rescue fusion hybridization | out of scope | - | Laboratory biology. |
| SNOX process | route under an existing issue | [#175](https://github.com/ChemE-as-Code/process-library/issues/175), [#1337](1337-air-emission-control.md) | Flue gas cleaning with sulfuric acid as the product. |
| Saponification | linked issue | [#1688](1688-soap.md) | Continuous soap making. |
| Selective catalytic reduction | operation lead | [`nox-n2o-abatement-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nox-n2o-abatement-1), [`power-generation-coal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-coal-1) | NOx removal from tail gas and flue gas. |
| Selexol | route under an existing issue | [`acid-gas-removal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acid-gas-removal-1) | Glycol ether wash, compared there but not covered. |
| Shell higher olefin process | linked issue | [#1131](https://github.com/ChemE-as-Code/process-library/issues/1131), [`linear-alpha-olefins-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/linear-alpha-olefins-1) | Variant `shop`. |
| Sherardising | operation lead | [#1246](1246-steel-surface-coating.md) | Zinc diffusion coating, not treated in the brief. |
| Shukhov cracking process | historical | [#1630](1630-visbreaking.md) | Early thermal cracking. |
| Silvering | deferred | - | Mirror and decorative coating. Needs a named product. |
| Silylation | out of scope | - | Reaction class. |
| Smart cosubstrate | out of scope | - | Research chemistry. |
| Snow bleaching | historical | - | Old textile practice. |
| Soda pulping | route under an existing issue | [#180](https://github.com/ChemE-as-Code/process-library/issues/180), [#1132](1132-mechanical-and-sulfite-pulping.md) | Sulfur-free alkaline pulping, not covered by either. |
| Solar air conditioning | route under an existing issue | [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-chiller) | Cooling variant driven by solar energy. |
| Solvated metal atom dispersion | out of scope | - | Laboratory technique. |
| Solvation | out of scope | - | Phenomenon. |
| Solvay process | linked issue | [#177](https://github.com/ChemE-as-Code/process-library/issues/177), [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-1) | Variant `solvay`. |
| Sorption enhanced water gas shift | route under an existing issue | [#117](https://github.com/ChemE-as-Code/process-library/issues/117), [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Hydrogen with CO2 capture. Industrial use **OPEN**. |
| Sponge iron reaction | historical | [#117](https://github.com/ChemE-as-Code/process-library/issues/117) | Steam-iron route to hydrogen. |
| Spontaneous process | out of scope | - | General concept. |
| Squalene | deferred | - | Single compound. Needs a source and a grade. |
| Staged reforming | route under an existing issue | [#117](https://github.com/ChemE-as-Code/process-library/issues/117), [#1305](1305-coal-gasification.md) | Possible syngas variant. |
| Starve-fed | out of scope | - | Feeding mode of an emulsion polymerisation. |
| Steam reforming | linked issue | [#117](https://github.com/ChemE-as-Code/process-library/issues/117), [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Variant `smr`. |
| Strontian process | historical | [#1160](1160-sugar.md) | Old recovery of sugar from molasses. |
| Sublimation | out of scope | - | Phenomenon. |
| Substrate (materials science) | out of scope | - | General concept. |
| Sulfite process | linked issue | [#1132](1132-mechanical-and-sulfite-pulping.md) | Magnesium sulfite market pulp. |
| Sulfur vulcanization | operation lead | [#1260](1260-tire-manufacture.md), [#1231](1231-rubber-compounding.md) | Curing step of tire making. |
| Syneresis (chemistry) | out of scope | - | Phenomenon. |
| Tank blanketing | operation lead | - | Storage practice inside a host process. |
| Telomerization | deferred | - | Reaction class. Needs a named product. |
| Thermal analysis | out of scope | - | Measurement method. |
| Thermal cleaning | operation lead | - | Equipment cleaning service. No example found. |
| Thermal dissolution | route under an existing issue | [#1199](1199-oil-shale-processing.md) | Solvent route to shale oil, not the brief's retort. |
| Thermal spraying | operation lead | - | Coating technique. No example found; [#1246](1246-steel-surface-coating.md) leaves it out. |
| Transfer hydrogenation | operation lead | [#1186](1186-chiral-compounds.md) | Reaction class. Needs a named product. |
| Trituration | out of scope | - | Laboratory technique. |
| Urea extraction crystallization | route under an existing issue | [`linear-paraffins-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/linear-paraffins-1) | Older route to normal paraffins. The folder uses a molecular sieve. |
| Vapor-compression evaporation | operation lead | [#1370](1370-water-desalination.md) | Evaporation driven by a compressor. |
| Vapor-compression refrigeration | operation lead | [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-chiller) | Cycle of the folder's chiller. |
| Vaporization | out of scope | - | Phenomenon. |
| Vapor–liquid–solid method | out of scope | - | Crystal growth for research. |
| Verneuil method | route under an existing issue | [#1578](1578-sapphire-ruby.md) | Flame fusion of sapphire and ruby. |
| VinyLoop | deferred | - | Solvent-based recovery of PVC from waste. Current operation **OPEN**: see [new leads](#new-leads). |
| Visbreaker | linked issue | [#1630](1630-visbreaking.md) | Visbreaking of vacuum residue. |
| Vulcanization | operation lead | [#1260](1260-tire-manufacture.md), [#1231](1231-rubber-compounding.md) | Curing step of tire making. |
| Water–gas shift reaction | operation lead | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Step of hydrogen production. |
| Weldon process | historical | [`chlorine-from-hcl-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-from-hcl-1) | Chlorine with manganese dioxide, a 19th-century route. |
| Wellman–Lord process | route under an existing issue | [#1337](1337-air-emission-control.md) | Regenerable sulfite scrubbing, beside the limestone route of the brief. |
| Wet oxidation | deferred | [#124](https://github.com/ChemE-as-Code/process-library/issues/124) | Treatment of strong liquors: see [new leads](#new-leads). |
| Ziegler process | route under an existing issue | [#979](979-fatty-alcohols.md), [`triethylaluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/triethylaluminium-1) | Fatty alcohols from ethylene through aluminium alkyls. |

## Wikipedia: subcategories

"Pages listed" is the number of pages on the subcategory page itself, redirects included.

| Subcategory | Pages listed | Disposition | Library | Reason |
| --- | ---: | --- | --- | --- |
| [Alchemical processes](https://en.wikipedia.org/wiki/Category:Alchemical_processes) | 26 | historical | - | Historical practice. Two members are also direct entries. |
| [Biodegradation](https://en.wikipedia.org/wiki/Category:Biodegradation) | 37 | operation lead | [#1285](1285-bioremediation.md), [#1399](1399-bioplastics.md) | Mostly biology. Soil treatment and bioplastics have briefs. |
| [Catalysis](https://en.wikipedia.org/wiki/Category:Catalysis) | 162 | operation lead | [#1294](1294-catalysis.md), [#960](960-spent-catalyst-regeneration.md) | Theory and catalyst classes. Catalyst manufacture and regeneration have briefs. |
| [Coatings](https://en.wikipedia.org/wiki/Category:Coatings) | 103 | operation lead | [#1246](1246-steel-surface-coating.md), [#1335](1335-electroplating.md), [#1334](1334-electroless-deposition.md) | Opened: see the leads below. |
| [Combustion](https://en.wikipedia.org/wiki/Category:Combustion) | 76 | operation lead | [#122](https://github.com/ChemE-as-Code/process-library/issues/122) | Phenomena and engines. Steam raising is the library's use. |
| [Corrosion](https://en.wikipedia.org/wiki/Category:Corrosion) | 99 | out of scope | [#931](931-corrosion.md) | Damage mechanisms. Corrosion inhibitors have a brief. |
| [Desulfurization](https://en.wikipedia.org/wiki/Category:Desulfurization) | 8 | linked issue | [#623](https://github.com/ChemE-as-Code/process-library/issues/623), [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1), [#1337](1337-air-emission-control.md) | Opened: see the leads below. |
| [Explosions](https://en.wikipedia.org/wiki/Category:Explosions) | 21 | out of scope | - | Events and hazards. |
| [Extraction (chemistry)](https://en.wikipedia.org/wiki/Category:Extraction_%28chemistry%29) | 11 | operation lead | [#2038](2038-phenol-water-extraction.md), [`acetic-acid-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-recovery-1) | Opened. Liquid-liquid extraction has examples; the other members are mostly laboratory methods. |
| [Fluidization](https://en.wikipedia.org/wiki/Category:Fluidization) | 10 | operation lead | [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | Opened. Equipment types only. |
| [Foams](https://en.wikipedia.org/wiki/Category:Foams) | 34 | out of scope | [#1006](1006-foamed-plastics.md), [#1007](1007-foams.md) | Opened by title. Foamed plastics and foams have briefs. |
| [Incineration](https://en.wikipedia.org/wiki/Category:Incineration) | 18 | linked issue | [#595](https://github.com/ChemE-as-Code/process-library/issues/595), [`waste-incineration-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/waste-incineration-1) | Opened: see the leads below. |
| [Ionization](https://en.wikipedia.org/wiki/Category:Ionization) | 14 | out of scope | - | Physics. |
| [Natural gas technology](https://en.wikipedia.org/wiki/Category:Natural_gas_technology) | 30 | linked issue | [#181](https://github.com/ChemE-as-Code/process-library/issues/181), [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1) | Opened: see the leads below. |
| [Oil refining](https://en.wikipedia.org/wiki/Category:Oil_refining) | 48 | linked issue | [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | Opened: see the leads below. |
| [Oil shale technology](https://en.wikipedia.org/wiki/Category:Oil_shale_technology) | 31 | linked issue | [#1199](1199-oil-shale-processing.md) | Opened: see the leads below. |
| [Petroleum technology](https://en.wikipedia.org/wiki/Category:Petroleum_technology) | 48 | out of scope | [#817](817-oil-sands.md) | Opened. Mostly drilling and production equipment; the exceptions are below. |
| [Phase transitions](https://en.wikipedia.org/wiki/Category:Phase_transitions) | 123 | out of scope | - | Physics. |
| [Process chemicals](https://en.wikipedia.org/wiki/Category:Process_chemicals) | 22 | deferred | [#955](955-dispersants.md), [#1322](1322-defoamers.md), [#969](969-enzyme-production.md) | Opened. Additive classes; most have a brief. |
| [Pyrolysis](https://en.wikipedia.org/wiki/Category:Pyrolysis) | 16 | operation lead | [#647](https://github.com/ChemE-as-Code/process-library/issues/647), [`plastic-pyrolysis-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/plastic-pyrolysis-1) | Opened: see the leads below. |
| [Chemical synthesis](https://en.wikipedia.org/wiki/Category:Chemical_synthesis) | 57 | out of scope | - | Opened. Laboratory strategy, with the exceptions below. |
| [Synthetic fuel technologies](https://en.wikipedia.org/wiki/Category:Synthetic_fuel_technologies) | 28 | linked issue | [#650](https://github.com/ChemE-as-Code/process-library/issues/650), [`e-fuels-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-fuels-1) | Opened: see the leads below. |
| [Thermal spraying techniques](https://en.wikipedia.org/wiki/Category:Thermal_spraying_techniques) | 2 | operation lead | - | Opened. Two techniques, no example found. |
| [Chemical vapor deposition](https://en.wikipedia.org/wiki/Category:Chemical_vapor_deposition) | 14 | linked issue | [#1302](1302-chemical-vapor-deposition.md) | Opened. The other members are variants for thin films and semiconductors. |
| [Water technology](https://en.wikipedia.org/wiki/Category:Water_technology) | 50 | operation lead | [#124](https://github.com/ChemE-as-Code/process-library/issues/124), [#1370](1370-water-desalination.md) | Opened: see the leads below. |
| [Water treatment](https://en.wikipedia.org/wiki/Category:Water_treatment) | 148 | operation lead | [#1117](1117-drinking-water-treatment.md), [#1370](1370-water-desalination.md) | Opened: see the leads below. |
| [Chemical process stubs](https://en.wikipedia.org/wiki/Category:Chemical_process_stubs) | 125 | out of scope | - | Opened. A maintenance category of short articles; the exceptions are below. |

### Selected leads from the subcategories

From the opened subcategories we list the pages that name an industrial process, product or service and are not direct entries
above. **Pages not listed** were judged by title to be equipment, phenomena, laboratory methods, companies, people, places or
events. They have no individual row.

| Subcategory | Pages | Disposition | Library | Reason |
| --- | --- | --- | --- | --- |
| Coatings | Anodizing | linked issue | [#1089](1089-metal-surface-finishing.md) | Anodised aluminium profiles. |
| Coatings | Hot-dip galvanization; Galvannealed; Prepainted metal | linked issue | [#1246](1246-steel-surface-coating.md) | Galvanising and coil coating. |
| Coatings | Electroless nickel-boron plating; Gold plating; Plating | operation lead | [#1334](1334-electroless-deposition.md), [#1335](1335-electroplating.md) | Plating operations. |
| Coatings | Physical vapor deposition; Sputtering | operation lead | [#1367](1367-thin-film-deposition.md) | Metallised film is the example. |
| Coatings | Phosphate conversion coating; Chromate conversion coating | operation lead | [#1306](1306-powder-coating-process.md) | Metal pretreatment. |
| Coatings | Vitreous enamel; Industrial porcelain enamel | deferred | - | Needs a named product. |
| Coatings | Tinplate; Tinning | deferred | [#1259](1259-tin-refining.md) | Packaging steel, a user of tin. No brief for the coating line. |
| Coatings | Alkyd; Polyurethane dispersion | linked issue | [#742](742-alkyd-resins.md), [#1517](1517-polyurethane-dispersions.md) | Resins with their own briefs. |
| Desulfurization | Claus process | linked issue | [#623](https://github.com/ChemE-as-Code/process-library/issues/623), [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) | Same process. |
| Desulfurization | Flue-gas desulfurization | linked issue | [#1337](1337-air-emission-control.md), [#1372](1372-air-pollution-control-methods.md) | Two briefs on limestone scrubbing. |
| Desulfurization | Wet sulfuric acid process | route under an existing issue | [#175](https://github.com/ChemE-as-Code/process-library/issues/175), [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | Excluded in the folder, which burns sulfur. |
| Desulfurization | Shell–Paques process; Biodesulfurization | route under an existing issue | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) | Biological sulfur removal. Industrial use of the second is **OPEN**. |
| Incineration | Incineration; Incinerator bottom ash | linked issue | [#595](https://github.com/ChemE-as-Code/process-library/issues/595), [`waste-incineration-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/waste-incineration-1) | Waste to energy. |
| Incineration | Refuse-derived fuel | route under an existing issue | [#1133](1133-material-recovery-facility.md) | Possible output of waste sorting. |
| Incineration | Cofiring | operation lead | [`power-generation-coal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-coal-1) | Fuel variant. The folder burns coal only. |
| Natural gas technology | Biogas upgrader | linked issue | [#462](https://github.com/ChemE-as-Code/process-library/issues/462), [`biogas-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biogas-1) | Membrane upgrading. |
| Natural gas technology | Floating liquefied natural gas | route under an existing issue | [#1645](1645-natural-gas-liquefaction.md) | Offshore variant of liquefaction. |
| Natural gas technology | Nitrogen rejection unit | route under an existing issue | [#1126](1126-helium-recovery.md) | Linked to helium recovery. |
| Natural gas technology | Gas to liquids | deferred | [#650](https://github.com/ChemE-as-Code/process-library/issues/650) | Fischer-Tropsch fuels from natural gas: see [new leads](#new-leads). |
| Natural gas technology | Methyldiethanolamine; Piperazine | linked issue | [`mdea-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdea-1), [`ethyleneamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethyleneamines-1) | Amine products. |
| Oil refining | Hydrotreated vegetable oil | deferred | - | See [new leads](#new-leads). |
| Oil refining | Petroleum coke | linked issue | [`delayed-coking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/delayed-coking-1) | Delayed coking. |
| Oil refining | Aromatization | route under an existing issue | [#637](https://github.com/ChemE-as-Code/process-library/issues/637), [`catalytic-reforming-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/catalytic-reforming-1) | Reaction inside reforming. |
| Oil refining | Gas flare | linked issue | [`utility-flare`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-flare) | Flaring service. |
| Oil refining | Edeleanu process | historical | [`lube-base-oils-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1) | Old solvent extraction; the folder uses hydroprocessing. |
| Oil refining | Millisecond furnace | route under an existing issue | [#176](https://github.com/ChemE-as-Code/process-library/issues/176) | Steam cracking furnace type. |
| Oil refining | Winterization of oil | operation lead | [#977](977-edible-oil-refining.md) | Step of edible oil refining. |
| Oil refining | Doctor sweetening process | historical | [#858](858-motor-gasoline-blending.md) | Old mercaptan removal. |
| Oil refining | Dissolved gas flotation; Induced gas flotation | operation lead | [#124](https://github.com/ChemE-as-Code/process-library/issues/124) | Oily water treatment. No example found. |
| Oil shale technology | Galoter process | linked issue | [#1199](1199-oil-shale-processing.md) | Route selected in the brief. |
| Oil shale technology | Alberta Taciuk, Fushun, Kiviter, Paraho, Petrosix, TOSCO II and other retorts | route under an existing issue | [#1199](1199-oil-shale-processing.md) | Retort variants. |
| Oil shale technology | Shell in situ conversion process; ExxonMobil Electrofrac; Chevron CRUSH | deferred | [#1199](1199-oil-shale-processing.md) | In-situ projects. Industrial use **OPEN**. |
| Petroleum technology | De-asphalter | linked issue | [#1631](1631-solvent-deasphalting.md) | Solvent deasphalting. |
| Petroleum technology | Steam-assisted gravity drainage; Upgrader; Froth treatment (Athabasca oil sands) | route under an existing issue | [#817](817-oil-sands.md) | Steps or follow-ups of the oil sands brief. |
| Petroleum technology | BTX (chemistry) | linked issue | [#648](https://github.com/ChemE-as-Code/process-library/issues/648), [`btx-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/btx-1) | Benzene, toluene and xylenes. |
| Process chemicals | Antistatic agent; Defoamer; Dispersant; Enzyme; Optical brightener | linked issue | [#1379](1379-antistatic-agents.md), [#1322](1322-defoamers.md), [#955](955-dispersants.md), [#969](969-enzyme-production.md), [#1200](1200-optical-brighteners.md) | One brief each. |
| Process chemicals | Sodium lignosulfonate | route under an existing issue | [#1066](1066-lignin-recovery.md), [#1132](1132-mechanical-and-sulfite-pulping.md) | Related to lignin recovery and sulfite pulping. |
| Process chemicals | Retention agent; Release agent; Detackifier | deferred | [#1136](1136-paper-paperboard.md) | Needs a named product. |
| Pyrolysis | Coal liquefaction | linked issue | [#926](926-coal-liquefaction.md) | Direct hydrogenation. |
| Pyrolysis | Gasification | linked issue | [#1305](1305-coal-gasification.md), [#1109](1109-bio-sng.md) | Coal and wood. |
| Pyrolysis | Torrefaction | deferred | [#903](903-charcoal.md) | Torrefied biomass fuel: see [new leads](#new-leads). |
| Chemical synthesis | Direct process | linked issue | [`methylchlorosilanes-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methylchlorosilanes-1) | Methylchlorosilanes. |
| Chemical synthesis | Peptide synthesis; Custom peptide synthesis; Solid-phase synthesis | linked issue | [#1206](1206-peptide-manufacture.md) | Peptide manufacturing. |
| Chemical synthesis | Artificial gene synthesis | route under an existing issue | [#1655](1655-oligonucleotides-mrna.md) | Oligonucleotides and mRNA. |
| Chemical synthesis | Hydrothermal synthesis | operation lead | [#1577](1577-hydrothermal-quartz.md) | Synthetic quartz. |
| Chemical synthesis | Synthesis of carbon nanotubes | route under an existing issue | [#1097](1097-nanostructured-materials.md) | Nanomaterials; the brief is fumed silica. |
| Chemical synthesis | Synthetic musk | deferred | [#998](998-flavours-fragrances.md) | Fragrance family. Needs a named product. |
| Synthetic fuel technologies | Fischer–Tropsch process | linked issue | [#650](https://github.com/ChemE-as-Code/process-library/issues/650), [`e-fuels-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-fuels-1) | Variant `rwgs-ft`. |
| Synthetic fuel technologies | Sabatier reaction; Substitute natural gas | linked issue | [`e-methane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-methane-1), [#1392](1392-coal-conversion-processes.md) | From CO2 and from coal. |
| Synthetic fuel technologies | Syngas to gasoline plus | route under an existing issue | [`methanol-to-gasoline-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanol-to-gasoline-1) | Related route. Design brief only. |
| Synthetic fuel technologies | Bergius process; Exxon donor solvent process | historical | [#926](926-coal-liquefaction.md) | Forerunners of direct coal liquefaction. |
| Synthetic fuel technologies | Biomass to liquid | route under an existing issue | [#650](https://github.com/ChemE-as-Code/process-library/issues/650), [#1109](1109-bio-sng.md) | Fischer-Tropsch fuels from wood gas. |
| Synthetic fuel technologies | Coal gas; Mond gas; Water gas; Blau gas; Karrick process | historical | [#1305](1305-coal-gasification.md), [#1187](1187-coal-pyrolysis.md) | Town gas era. |
| Synthetic fuel technologies | Blast furnace gas | linked issue | [#659](https://github.com/ChemE-as-Code/process-library/issues/659), [`iron-steel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-steel-1) | By-product gas, burned in the works' power plant. |
| Synthetic fuel technologies | Acetylene | linked issue | [#184](https://github.com/ChemE-as-Code/process-library/issues/184), [`acetylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetylene-1) | Same product. |
| Chemical vapor deposition | Metalorganic vapour-phase epitaxy | route under an existing issue | [#1346](1346-led-manufacture.md) | LED manufacture. |
| Chemical vapor deposition | Atomic layer deposition; Plasma-enhanced chemical vapor deposition | operation lead | [#1235](1235-semiconductor-fabrication.md) | Steps of device fabrication. |
| Water technology | Reverse osmosis; Solar desalination; Forward osmosis | linked issue | [#1359](1359-reverse-osmosis-desalination.md), [#1370](1370-water-desalination.md) | Seawater reverse osmosis. The other two are variants. |
| Water technology | Water softening | linked issue | [`water-softening-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/water-softening-1) | Sodium cycle ion exchange. |
| Water technology | Swimming pool sanitation | linked issue | [#1371](1371-pool-water-treatment.md) | Pool water treatment. |
| Water treatment | Ultrapure water; Electrodeionization | linked issue | [#815](815-ultrapure-water-semiconductor.md) | Semiconductor water. |
| Water treatment | Multi-stage flash distillation; Vapor-compression evaporation | route under an existing issue | [#1370](1370-water-desalination.md) | Thermal variants. |
| Water treatment | Water chlorination; Monochloramine; Chloramination | route under an existing issue | [#1324](1324-disinfection.md), [#1117](1117-drinking-water-treatment.md) | Disinfection. |
| Water treatment | Coagulation (water treatment); Sedimentation (water treatment); Lamella clarifier | operation lead | [#1117](1117-drinking-water-treatment.md), [#925](925-coagulants-flocculants.md) | Steps of drinking water treatment. |
| Water treatment | Aluminium sulfate | linked issue | [`aluminium-sulfate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-sulfate-1) | Same product. |
| Water treatment | PolyDADMAC; Sodium hexametaphosphate | deferred | [#925](925-coagulants-flocculants.md) | Water chemicals without a brief of their own. |
| Water treatment | Membrane bioreactor; Simultaneous nitrification–denitrification | route under an existing issue | [#124](https://github.com/ChemE-as-Code/process-library/issues/124) | Variants of activated sludge. |
| Water treatment | Anaerobic membrane bioreactor | route under an existing issue | [`anaerobic-wastewater-pretreatment-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/anaerobic-wastewater-pretreatment-1) | Variant of anaerobic pretreatment. |
| Water treatment | Advanced oxidation process; Electro-oxidation | operation lead | [#1202](1202-ozone-generation.md) | Ozone supply has a brief. Needs a named wastewater. |
| Water treatment | Reclaimed water; Western Corridor Recycled Water Scheme | deferred | [#124](https://github.com/ChemE-as-Code/process-library/issues/124), [#1359](1359-reverse-osmosis-desalination.md) | Water reuse. Needs a stated use and quality. |
| Water treatment | Recirculating aquaculture system | linked issue | [#1280](1280-aquaculture-salmon-ras.md) | Salmon farming. |
| Chemical process stubs | Halcon process | route under an existing issue | [#604](https://github.com/ChemE-as-Code/process-library/issues/604), [`propylene-oxide-sm-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-oxide-sm-1) | Propylene oxide through an organic peroxide. |
| Chemical process stubs | Deville process | historical | [#658](https://github.com/ChemE-as-Code/process-library/issues/658) | Aluminium before electrolysis. |
| Chemical process stubs | Bower–Barff process | historical | [#1246](1246-steel-surface-coating.md) | Old iron coating. |
| Chemical process stubs | Dithionite | linked issue | [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248) | Sulfite, thiosulfate and dithionite salts. |
| Chemical process stubs | Polyimide foam; Silicone foam | deferred | [#1216](1216-polyimides.md), [#1237](1237-silicone-polymers.md) | Product forms without a brief. |

## Completion checklist of the issue

| Item | State |
| --- | --- |
| Every direct Wikipedia entry and all 27 subcategories | **Nearly.** Subcategories done at the first level; about 2 direct entries not identified |
| Ullmann topic indices | **OPEN**, access refused |
| Canonical issue and route list per production family | **Partly.** Done for the 61 coverage entries, except two issue numbers |
| Each coverage entry with feeds, utilities, recycling and co-products | **Done** from the repository's own records, which may have gaps |
| Article-specific sources and boundaries for each new candidate | **OPEN** for the seven new leads |
| Exclusions and unresolved leads recorded | **Done** for the names read; grouped for the subcategories |
