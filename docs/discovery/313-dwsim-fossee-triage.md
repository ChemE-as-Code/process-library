# DWSIM/FOSSEE flowsheets: triage of 275 entries

[Issue #313](https://github.com/ChemE-as-Code/process-library/issues/313) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[coverage plan #47](https://github.com/ChemE-as-Code/process-library/issues/47)

**Unreviewed.** This page uses the titles and stated references of a public flowsheet collection as leads. It adds no
process, no data and no coverage entry.

## Verdict

**Use the collection as a list of names, not as a starting point for designs.** We recommend closing #313.

- **Most reaction leads are already covered.** 75 of 103 reaction entries match a process folder or a discovery brief
  that the library has today.
- **The pilot files saved little.** All three pilot processes were built from open sources, and the files could not check
  their main assumptions ([pilot outcome](#pilot-outcome)).
- **Four new routes are worth an issue:** methanol from CO₂, vinyl chloride from acetylene, *p*-xylene from toluene and methanol, and *n*-butyl
  acetate from methyl acetate. Each now has an [independent open source](#candidates).
- **The optional rerun in DWSIM 9.0.5 is not worthwhile.** It would test files that we do not use.

**OPEN** marks what we could not establish.

## Source and limits of use

- **List:** [completed flowsheets](https://dwsim.fossee.in/flowsheeting-project/completed-flowsheet), FOSSEE, IIT Bombay, read on
  2027-01-01. It still has 275 entries, as in November 2026.
- **Read:** all 275 titles. Stated references come from the issue for 47 entries, and from the entry pages for the others
  where the reference could change the decision. Where we read no reference, the match rests on the title alone.
- **Files:** only the three pilot files were downloaded. They stay outside the repository.
- **Licence:** the entry pages state CC BY-SA 4.0. Following the decision in #313, no file, abstract, figure, topology or stream
  value is used here.
- **Not searched:** GitHub issues. The check used the files in this repository, so look for an existing issue before filing one.

The issue lists 120 production and gas entries, but our copy of that table was cut off. We sorted the whole list again instead
and found 163 entries that are not plain separations, including power and cooling cycles.

## Pilot outcome

The folders were built in November 2026, and the files were compared with them on 2027-01-01.

| Process | Entry | Built from | What the comparison showed |
| --- | --- | --- | --- |
| [`ethylbenzene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylbenzene-1) | [557](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/557) | EU LVOC BREF, a patent | Feed use agrees within about 2 %, which is a weak check. The file has no by-products and no transalkylation (D-022) |
| [`styrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1) | [231](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/231) | EU LVOC BREF | Conversion is similar. Styrene selectivity is about ten points lower in the file, and its recycle is not closed (D-019) |
| [`cumene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cumene-1) | [44](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/44) | Licensor brochure, patents | A different route: gas phase, without transalkylation (D-021) |

- **Level reached:** each folder has a PFD, a balance, an LCI and a DWSIM run. The runs are recorded as unqualified, because core has no
  qualified property package for these mixtures. Design maturity stays at concept and the review status at unreviewed.
- **Were the primary papers sufficient?** **OPEN.** None was read. All three are by Luyben, and OpenAlex lists no open copy:
  ethylbenzene [10.1002/aic.12289](https://doi.org/10.1002/aic.12289), styrene
  [10.1021/ie100023s](https://doi.org/10.1021/ie100023s), cumene [10.1021/ie9011535](https://doi.org/10.1021/ie9011535).
- **The cumene reference is identified.** `Cumene_iecr49p719` is the third paper, Ind. Eng. Chem. Res. 49 (2010) 719–734. Crossref confirms
  volume and pages.
- **What the leads saved:** the choice of three connected processes and the names of three papers. No number came from them.

## Result

| Decision | Reactions | Gas, cycles and utilities | Separations | Total |
| --- | ---: | ---: | ---: | ---: |
| reuse | 75 | 23 | 0 | 98 |
| candidate | 7 | 0 | 0 | 7 |
| not now | 15 | 0 | 0 | 15 |
| operation | 0 | 32 | 67 | 99 |
| reject | 6 | 5 | 45 | 56 |
| **Total** | **103** | **60** | **112** | **275** |

- **reuse:** a folder or brief has the same product or operation. Work continues there.
- **candidate:** a route the library lacks, proposed below or already proposed elsewhere.
- **not now:** not covered as such, with the reason in the note. This is a rejection that may be reopened.
- **operation:** useful only if the named folder or brief needs that step.
- **reject:** teaching example, or no link to the library found.

"Reuse" says that the scope matches. It does not say that the folder is validated or that the entry is correct.

## Reactions

Numbers link to the entries.

| Product and route | Entries | Decision | Folder or brief | Note |
| --- | --- | --- | --- | --- |
| Acetaldehyde from ethanol | [329](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/329) | candidate | [`acetaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetaldehyde-1) | Already proposed in the [#115 crosswalk](115-text-to-flowsheet-crosswalk.md#acetaldehyde-from-ethanol); nothing new to file |
| Acetic acid from acetaldehyde | [121](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/121), [212](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/212) | reuse | [`acetic-acid-oxidation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-oxidation-1) | Same feed and product |
| Acetic acid from methyl acetate | [469](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/469) | not now | [`polyvinyl-alcohol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyvinyl-alcohol-1), [`acetic-acid-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-recovery-1) | Alternative use of the same by-product; compare it with n-butyl acetate |
| Acetone from isopropanol | [67](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/67), [164](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/164) | reuse | [`acetone-ipa-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetone-ipa-1) | Same route |
| Acrylonitrile | [495](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/495) | reuse | [`acrylonitrile-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylonitrile-1) | Same route. The issue's audit suspects a unit error in the file's feeds |
| Alkylate from butene | [211](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/211) | reuse | [#1275](1275-isobutane-alkylation.md) | The brief covers motor-fuel alkylate |
| Allyl chloride | [143](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/143) | reuse | [`allyl-chloride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/allyl-chloride-1) | Same feeds |
| Ammonia | [29](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/29), [332](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/332), [765](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/765) | reuse | [`ammonia-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonia-1) | 332 is a reforming front end, 765 a cryogenic variant |
| Aniline from nitrobenzene | [206](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/206), [280](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/280) | reuse | [`aniline-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aniline-1) | Same route |
| Benzene by toluene hydrodealkylation | [47](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/47), [173](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/173), [181](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/181) | reuse | [`hda-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hda-1) | Same route |
| Biodiesel | [7](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/7), [563](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/563) | reuse | [`biodiesel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biodiesel-1) | 563 makes ethyl esters from canola oil, a variant |
| 1,4-Butanediol | [560](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/560) | reuse | [`1-4-butanediol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/1-4-butanediol-1) | The cited patent, US 7,759,531 B2, is the same acetylene and formaldehyde route |
| 2-Butene and 3-hexene by self-metathesis of 2-pentene | [602](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/602) | reject | [#1373](1373-olefin-metathesis.md) | Model reaction for reactive distillation. The brief covers propylene from ethylene and 2-butene |
| n-Butyl acetate from acetic acid | [48](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/48) | reuse | [#973](973-esters.md) | Same reaction as the brief |
| n-Butyl acetate from methyl acetate | [452](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/452) | candidate | [#973](973-esters.md), [`polyvinyl-alcohol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyvinyl-alcohol-1) | Add as a second route to #973. See [candidates](#n-butyl-acetate-from-methyl-acetate) |
| Carbon disulfide | [540](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/540) | reuse | [`carbon-disulfide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-disulfide-1) | Methane and sulfur in both |
| Chlorobenzene | [474](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/474) | reuse | [#906](906-chlorobenzenes.md) | Same feeds |
| CO₂ capture with amine | [1146](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1146) | reuse | [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | MEA in both |
| Cumene | [44](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/44), [95](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/95) | reuse | [`cumene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cumene-1) | Pilot. 44 is a gas-phase route, the folder is liquid-phase |
| Cyclohexane | [80](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/80), [617](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/617) | reuse | [`cyclohexane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cyclohexane-1) | Benzene hydrogenation in both |
| Diethyl ether from ethanol | [167](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/167) | not now | none | No producer in the library, and no folder lists it as a feed in `process.yaml`. The reference is another simulator’s sample |
| Diethylene glycol | [1118](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1118) | reuse | [`ethylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-glycol-1) | By-product of the folder |
| Dimethyl carbonate | [434](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/434), [651](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/651), [755](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/755) | reuse | [#894](894-dimethyl-carbonate.md) | The brief starts from ethylene carbonate. 755 is oxidative carbonylation of methanol, a variant |
| Dimethyl ether | [210](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/210), [311](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/311), [658](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/658) | reuse | [`dimethyl-ether-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/dimethyl-ether-1) | Same route |
| Dimethylformamide | [794](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/794), [953](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/953) | not now | [`dmf-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/dmf-1) | Product covered by another route. Methyl formate and methanol dehydrogenation are variants without a second open reference |
| Dinitrotoluene, mononitrotoluenes | [334](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/334), [343](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/343) | reuse | [`tdi-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tdi-1), [#1261](1261-toluidines.md) | Nitration step inside the folder (334) and the toluidines brief (343) |
| Ethanolamines | [161](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/161) | reuse | [`ethanolamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethanolamines-1) | Same route |
| Ethers for fuel: ETBE, TAME | [330](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/330), [754](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/754) | reuse | [#1647](1647-etbe-and-tert-amyl-ethers.md) | Both are in the brief |
| Ethyl acetate | [257](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/257), [276](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/276) | reuse | [`ethyl-acetate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethyl-acetate-1) | Esterification in both |
| Ethyl chloride | [200](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/200) | reuse | [`ethyl-chloride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethyl-chloride-1) | Hydrochlorination of ethylene, as far as the title says |
| Ethyl lactate | [364](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/364) | not now | [`lactic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lactic-acid-1) | Already an internal step of the folder. Merchant solvent grade would be an add-on |
| Ethylbenzene | [54](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/54), [480](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/480), [557](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/557) | reuse | [`ethylbenzene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylbenzene-1) | 557 is the pilot. 480 is the vapour-phase variant |
| Ethylene glycol | [64](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/64), [255](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/255), [746](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/746) | reuse | [`ethylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-glycol-1) | Hydration of ethylene oxide |
| Ethylene oxide | [153](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/153), [1117](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1117) | reuse | [`ethylene-oxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-oxide-1) | 153 is the air-based variant, listed in `coverage.yaml` and not covered. The title of 1117 names styrene as the feed, but its reference is a textbook; the feed is **OPEN** |
| Formaldehyde | [61](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/61) | reuse | [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-1), [`formaldehyde-silver-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-silver-1) | The title does not name the catalyst |
| Heptenes from propylene and butenes | [843](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/843) | not now | [#1351](1351-higher-olefins.md) | No user in the library. Textbook case only |
| Hydrogen from biogas or glycerol | [1054](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1054), [1104](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1104) | not now | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1), [`biogas-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biogas-1), [`glycerol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/glycerol-1) | Not listed as hydrogen variants in `coverage.yaml`. Each rests on a simulation paper only |
| Hydrogen from natural gas, water-gas shift | [9](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/9), [203](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/203), [305](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/305), [518](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/518), [558](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/558) | reuse | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Single steps or parts of the folder |
| Isobutane from n-butane | [454](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/454) | reuse | [`butane-isomerisation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butane-isomerisation-1) | Same step |
| Isobutene from MTBE | [600](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/600) | reuse | [`isobutene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isobutene-1) | The folder cracks MTBE in the gas phase, the entry in a reactive column |
| Isopropanol | [778](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/778) | reuse | [`isopropanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isopropanol-1) | Propylene and water in both |
| Isopropyl acetate | [373](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/373) | not now | [`polyvinyl-alcohol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyvinyl-alcohol-1) | Could also use methyl acetate by-product. n-Butyl acetate has the better open sources |
| Nitric acid | [175](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/175), [335](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/335) | reuse | [`nitric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nitric-acid-1) | 335 is also dual pressure. Needs the electrolyte route in core |
| Maleic anhydride from benzene | [83](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/83) | not now | [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1) | Product covered by another route. Textbook case only |
| Maleic anhydride from n-butane | [367](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/367) | reuse | [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1) | Same feed |
| Methane from carbon monoxide | [5](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/5) | reject | [`e-methane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-methane-1) | Material balance exercise. Methanation is in the folder and in [#1109](1109-bio-sng.md) |
| Methanol from CO₂ | [408](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/408), [479](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/479), [497](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/497) | candidate | [`methanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanol-1) | Variant `e-methanol` in `coverage.yaml`, not covered. See [candidates](#methanol-from-co2-and-hydrogen) |
| Methanol from syngas | [41](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/41), [98](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/98) | reuse | [`methanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanol-1) | Synthesis loop in both |
| Methoxy-methyl-heptane | [319](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/319) | reject | none | Control study. We found no library use |
| Methyl acetate | [37](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/37), [287](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/287) | not now | [`polyvinyl-alcohol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyvinyl-alcohol-1), [`acetic-acid-oxidation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-oxidation-1) | The library already has it as a by-product in search of a use |
| Methyl ethyl ketone | [681](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/681) | reuse | [`butanone-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butanone-1) | Product match; the title names no route |
| Methyl isobutyl ketone | [616](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/616) | reuse | [#1350](1350-methyl-isobutyl-ketone.md) | Same product; one step in both |
| Octane from ethylene and isobutane | [163](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/163) | reject | none | Teaching example |
| n-Propyl acetate | [853](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/853) | not now | [#973](973-esters.md) | Used as an entrainer in [#2036](2036-propanol-water-heteroazeotropic.md). Small solvent, one paper |
| Propylene glycol | [38](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/38) | reuse | [`propylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-glycol-1) | Same route |
| Propylene glycol methyl ether | [45](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/45) | reuse | [`propylene-glycol-methyl-ether-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-glycol-methyl-ether-1) | Same product |
| Propylene oxide | [272](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/272) | reuse | [`propylene-oxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-oxide-1) | Hydrogen peroxide route in both |
| Solid carbon combustion | [8](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/8) | reject | none | Exercise |
| Styrene from ethylbenzene | [205](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/205), [231](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/231), [344](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/344) | reuse | [`styrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1) | 231 is the pilot. 205 includes the ethylbenzene step |
| Styrene from toluene and methanol | [447](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/447) | not now | [`styrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1) | Product covered by another route. The sources we found are catalyst patents, not a plant basis |
| Sulfur trioxide | [209](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/209) | reuse | [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | One step of the folder |
| Synthesis gas by dry reforming | [197](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/197) | not now | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1), [#893](893-carbon-monoxide.md) | Control study. Industrial use as a stand-alone route is **OPEN** |
| Toluene from n-heptane | [534](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/534) | reject | [`catalytic-reforming-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/catalytic-reforming-1) | Simulator tutorial. The reaction is part of reforming |
| Urea | [342](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/342) | reuse | [`urea-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/urea-1) | Another stripping variant of the same product |
| Vinyl chloride from acetylene | [410](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/410) | candidate | [`vcm-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vcm-1), [`acetylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetylene-1) | Route named as not covered in `coverage.yaml`. See [candidates](#vinyl-chloride-from-acetylene) |
| Vinyl chloride from ethylene | [73](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/73), [169](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/169) | reuse | [`vcm-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vcm-1) | 169 covers direct chlorination only |
| p-Xylene from toluene and methanol | [235](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/235) | candidate | [`p-xylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/p-xylene-1), [`toluene-disproportionation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/toluene-disproportionation-1) | New variant. See [candidates](#p-xylene-from-toluene-and-methanol) |

## Gas treatment, cycles and utilities

| Operation | Entries | Decision | Folder or brief | Note |
| --- | --- | --- | --- | --- |
| Cold methanol wash | [819](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/819), [1045](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1045) | reuse | [`acid-gas-removal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acid-gas-removal-1) | The folder is a brief without a flowsheet, so the cited papers are useful leads |
| Natural gas processing and NGL | [11](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/11), [40](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/40), [122](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/122), [403](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/403), [477](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/477) | reuse | [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1), [#1067](1067-lpg-recovery.md) | Same scope, or part of it |
| Gas dehydration and hydrate control | [236](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/236), [461](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/461), [487](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/487), [514](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/514) | operation | [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1), [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Glycol drying is inside both folders |
| H₂S removal with amine, Claus | [407](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/407), [510](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/510) | reuse | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1), [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | Claus plant, and amine scrubbing of a gas |
| Gas oil hydrotreating | [401](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/401) | reuse | [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | Vacuum gas oil is a heavier feed than the folder’s |
| Ammonia removal from a hydrogen and methane gas | [664](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/664) | operation | none | Contest problem. No user today |
| Sour water stripping | [13](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/13) | operation | [`claus-tail-gas-treating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/claus-tail-gas-treating-1) | Named in several refinery folders, and no folder or brief of its own was found |
| Refinery light ends | [32](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/32) | operation | [#1067](1067-lpg-recovery.md), [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | LPG fractionation |
| CO₂ liquefaction | [556](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/556) | reuse | [#890](890-carbon-dioxide.md) | Merchant liquid CO₂ in both |
| CO₂ and ethane azeotrope | [569](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/569), [1044](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1044) | operation | [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1) | Only for enhanced oil recovery gas |
| Evaporation | [404](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/404), [473](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/473), [808](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/808) | reuse | [#1157](1157-sodium-chloride.md), [#729](729-glucose-syrup-dextrose.md) | Vacuum salt (404) and glucose syrup (473). 808 is a saline exercise |
| Cryogenic air separation | [62](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/62) | reuse | [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Same operation |
| Liquefaction of air and nitrogen | [4](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/4), [810](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/810), [1047](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1047) | operation | [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | The folder already holds liquid storage |
| Helium liquefaction | [539](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/539), [766](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/766) | operation | [#1126](1126-helium-recovery.md) | Cold end of the brief |
| Liquefaction of natural gas, methane, biogas | [12](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/12), [56](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/56), [101](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/101), [171](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/171), [515](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/515), [598](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/598), [675](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/675), [773](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/773) | reuse | [#1645](1645-natural-gas-liquefaction.md) | 101 and 171 are named industrial cycles |
| Steam, combined, CO₂ and Kalina power cycles | [19](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/19), [20](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/20), [459](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/459), [463](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/463), [490](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/490), [498](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/498), [740](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/740), [858](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/858), [1084](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1084) | operation | [`power-generation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-1), [`power-generation-coal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-coal-1) | Teaching cycles, except for the working fluid |
| Geothermal, solar, waste heat and LNG cold power | [268](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/268), [824](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/824), [926](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/926) | operation | [#1342](1342-geothermal-power.md), [`lng-terminal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lng-terminal-1) | LNG cold recovery (824) could serve the terminal |
| Refrigeration and heat pumps | [23](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/23), [25](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/25), [365](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/365), [440](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/440), [444](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/444), [1077](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1077) | operation | [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-chiller), [`utility-brine-minus-30`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-brine-minus-30) | Absorption chilling (1077) is not in the library |
| Other exercises | [15](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/15), [22](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/22), [24](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/24), [165](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/165), [676](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/676) | reject | none | Carnot engine, dehumidifier, lungs and similar |

## Separations

These 67 entries are operation leads. They matter only if the named folder or brief revisits that separation.

| Mixture | Entries | Folder or brief |
| --- | --- | --- |
| Acetic acid and water | [107](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/107), [647](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/647) | [`acetic-acid-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-recovery-1) |
| Acetone and water | [16](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/16), [250](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/250) | [`acetone-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetone-1), [`acetone-ipa-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetone-ipa-1) |
| Acetonitrile and water | [151](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/151), [366](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/366), [370](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/370), [406](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/406) | [`acrylonitrile-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylonitrile-1) |
| Aromatics: fractionation and divided wall | [26](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/26), [34](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/34), [105](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/105), [214](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/214), [234](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/234) | [`btx-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/btx-1) |
| Aromatics from paraffins and naphthenes | [43](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/43), [191](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/191), [601](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/601) | [`btx-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/btx-1), [`cyclohexane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cyclohexane-1) |
| Butanol and water | [31](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/31) | [`oxo-butanols-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/oxo-butanols-1) |
| 1-Butene and n-butane | [567](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/567) | [`1-butene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/1-butene-1) |
| Chlorobenzenes | [788](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/788), [793](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/793) | [#906](906-chlorobenzenes.md) |
| Dimethyl carbonate from methanol or ethanol | [270](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/270), [457](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/457) | [#894](894-dimethyl-carbonate.md) |
| 1,4-Dioxane and water | [150](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/150) | [#2037](2037-dioxane-water-separation.md) |
| Ethanol and water | [52](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/52), [91](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/91), [194](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/194), [207](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/207), [328](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/328), [577](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/577), [809](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/809) | [#2035](2035-ethanol-extractive-distillation.md), [`bioethanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bioethanol-1) |
| Ethyl acetate, ethanol and water | [228](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/228), [323](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/323), [390](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/390), [530](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/530), [912](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/912) | [`ethyl-acetate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethyl-acetate-1) |
| Ethylenediamine and water | [221](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/221), [776](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/776) | [`ethyleneamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethyleneamines-1) |
| Isopropanol and water, diisopropyl ether | [42](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/42), [172](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/172), [374](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/374), [544](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/544), [555](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/555), [661](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/661), [848](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/848) | [`isopropanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isopropanol-1) |
| Methanol and water | [21](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/21), [155](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/155), [256](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/256) | [`methanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanol-1) |
| Methyl acetate and methanol | [283](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/283), [799](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/799) | [`polyvinyl-alcohol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyvinyl-alcohol-1), [`acetic-acid-oxidation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-oxidation-1) |
| Methyl methacrylate, methanol and water | [159](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/159) | [`methyl-methacrylate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methyl-methacrylate-1) |
| Methylal and methanol | [33](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/33), [193](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/193), [266](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/266) | [#808](808-polyoxymethylene.md) |
| Methanol from C5 and tert-amyl ether | [466](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/466), [699](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/699) | [#1647](1647-etbe-and-tert-amyl-ethers.md) |
| n-Propanol and water | [710](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/710) | [#2036](2036-propanol-water-heteroazeotropic.md) |
| Propylene and propane | [58](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/58), [787](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/787) | [#1673](1673-refinery-propylene-recovery.md) |
| Propylene oxide, methanol and water | [643](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/643) | [`propylene-oxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-oxide-1) |
| Pyridine and water | [430](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/430), [533](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/533) | [#1225](1225-pyridine-bases.md) |
| tert-Butanol and water | [220](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/220), [493](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/493), [822](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/822) | [`tert-butanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tert-butanol-1) |
| Tetrahydrofuran and water | [102](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/102), [160](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/160) | [`thf-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/thf-1) |
| Xylene isomers | [455](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/455) | [`p-xylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/p-xylene-1) |

The other 45 separation entries are rejected, because we found no process in the library that needs that separation:
[10](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/10), [14](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/14), [65](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/65), [99](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/99), [113](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/113), [123](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/123), [166](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/166), [196](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/196), [208](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/208), [215](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/215), [216](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/216), [219](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/219), [225](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/225), [289](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/289), [339](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/339), [357](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/357), [378](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/378), [385](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/385), [405](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/405), [421](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/421), [425](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/425), [436](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/436), [438](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/438), [448](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/448), [449](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/449), [460](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/460), [476](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/476), [575](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/575), [584](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/584), [589](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/589), [624](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/624), [653](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/653), [657](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/657), [711](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/711), [724](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/724), [738](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/738), [774](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/774), [880](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/880), [891](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/891), [904](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/904), [906](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/906), [931](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/931), [1048](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1048), [1079](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1079), [1122](https://dwsim.fossee.in/flowsheeting-project/dwsim-flowsheet-run/1122).

## Candidates

The sources below were opened on 2027-01-01, unless marked as not read. "Core support" is a judgement from similar folders; no model was run.
The collection is not a design or benchmark source for any of them.

| Order | Route | Why |
| ---: | --- | --- |
| 1 | Methanol from CO₂ and hydrogen | Listed variant without a process, and the best open source |
| 2 | *n*-Butyl acetate from methyl acetate | Gives a library by-product a use. Extend #973 instead of filing a new issue |
| 3 | *p*-Xylene from toluene and methanol | Direct comparison with two existing folders |
| 4 | Vinyl chloride from acetylene | Industrially important, but without an open plant balance |

### Methanol from CO2 and hydrogen

- **Industrial relevance:** operating. An [EU project page](https://cordis.europa.eu/project/id/791632) gives 4,000 t/a for an existing plant by Carbon
  Recycling International.
- **Library links:** `carbon-capture-1` and `hydrogen-pem-electrolysis-1` supply the feeds. `dimethyl-ether-1` and
  `formaldehyde-1` use methanol.
- **Open source:** Lacerda de Oliveira Campos et al. (2022), Processes 10, 1535,
  [doi:10.3390/pr10081535](https://doi.org/10.3390/pr10081535), CC BY 4.0. It has rate equations with parameters and compares one reactor stage
  with three stages and condensation in between. Overall CO₂ conversion is 94.3 % and 97.7 %.
- **Benchmark lead:** Pérez-Fortes et al. (2016), [doi:10.1016/j.apenergy.2015.07.067](https://doi.org/10.1016/j.apenergy.2015.07.067).
  OpenAlex lists it as open. Not read.
- **Core support:** likely, with the loop of `methanol-1` as the pattern.

### n-Butyl acetate from methyl acetate

- **Industrial relevance:** plausible. Current plants are **OPEN**.
- **Library links:** `polyvinyl-alcohol-1` makes 1.7 kg of wet methyl acetate per kg of polymer, and no folder uses it.
  `oxo-butanols-1` supplies *n*-butanol. The methanol formed could return to the polymer plant.
- **Open source:** a 2025 study in ACS Omega, [doi:10.1021/acsomega.5c07614](https://doi.org/10.1021/acsomega.5c07614), CC BY 4.0. It models reactive
  distillation for a waste stream of polyvinyl alcohol production with 30.7 wt% methyl acetate. The library's stream has 94.4 wt%, so the
  feed basis must be worked out again. [US 7,399,881 B1](https://patents.google.com/patent/US7399881B1/en) describes two reactive
  columns.
- **Benchmark lead:** **OPEN**. The study is a simulation.
- **Core support:** partial. `mtbe-1` and `ethyl-acetate-1` already use reactive distillation.

### p-Xylene from toluene and methanol

- **Industrial relevance:** **OPEN**. We found patents, but did not confirm a running plant.
- **Library links:** `btx-1` supplies toluene and `methanol-1` methanol. Compare with `toluene-disproportionation-1`, which also
  turns toluene into xylenes but makes benzene as well, and with `p-xylene-1`.
- **Open sources:** [US 5,939,597 A](https://patents.google.com/patent/US5939597A/en) has fluidised-bed examples with conversion and
  selectivity. [US 8,399,727 B2](https://patents.google.com/patent/US8399727B2/en), Table 1, has a simulated stream table for the reactor effluent and its
  condensation.
- **Benchmark lead:** **OPEN**.
- **Core support:** partial. The conversion reactor and columns exist. Aromatics have no qualified property package yet.

### Vinyl chloride from acetylene

- **Industrial relevance:** high. A 2019 paper names mercury chloride on carbon as the frequently used industrial catalyst
  ([doi:10.1039/c9ra04082j](https://doi.org/10.1039/c9ra04082j), introduction). Production share by route is **OPEN**.
- **Library links:** `acetylene-1` and `hydrogen-chloride-1` supply the feeds, and `pvc-1` uses the product. Compare with `vcm-1`.
- **Open sources:** the same paper reports 90 % acetylene conversion at 170 °C on a mercury-free gold catalyst (CC BY-NC: cite facts only).
  [US 5,254,777 A](https://patents.google.com/patent/US5254777A/en), Table I, has yields for a mercury-free liquid system.
- **Benchmark lead:** **OPEN**. No plant balance was found.
- **To decide first:** mercury catalyst, as in existing plants, or mercury-free. The first needs a mercury balance in the LCI.
- **Core support:** likely for reaction and distillation. Catalyst ageing would be an assumption.

## Issues ready to file

A maintainer still has to file these. Each should be a `type:process` issue linked to #306 that cites the sources above.

1. **Title:** `[candidate] Methanol by CO2 hydrogenation with electrolytic hydrogen`
   **Scope:** feed compression, synthesis loop with recycle and purge, condensation and distillation. Use the published rate equations, and compare
   one stage with three. Variant `e-methanol` of the `methanol` entry.
2. **Title:** `[candidate] p-Xylene by toluene methylation`
   **Scope:** fluidised-bed reactor with catalyst regeneration, water removal, toluene recycle and xylene recovery. Compare with
   `toluene-disproportionation-1`. Source the industrial status first.
3. **Title:** `[candidate] Vinyl chloride by acetylene hydrochlorination`
   **Scope:** feed drying, fixed-bed reaction, hydrogen chloride removal and distillation. Decide the catalyst basis first. Compare with
   `vcm-1`.
4. **Comment on #973:** add transesterification of methyl acetate as a second route to *n*-butyl acetate, fed by
   `polyvinyl-alcohol-1`.

## Proposed coverage changes

None is made here. Each needs its own reviewed pull request, after the issue is accepted.

- `methanol`: credit the existing variant `e-methanol` once a process covers it.
- `p-xylene`: add a variant for toluene methylation. The title is limited to mixed xylenes today.
- `vcm`: add variants for the balanced process and the acetylene route. The title is limited to the balanced process today.

## Still open

- **Overlap with Vogel et al. (2023)** ([arXiv:2208.00859](https://arxiv.org/abs/2208.00859)): **OPEN**. Section 4.2 says only that
  223 Aspen and DWSIM files came from the public domain, and the text never names FOSSEE. The authors could settle it, but the triage no longer
  depends on it.
- **The three Luyben papers:** someone with access could check the assumed selectivities in `styrene-1` (open input I-02) and
  `ethylbenzene-1` (I-02) against them.
