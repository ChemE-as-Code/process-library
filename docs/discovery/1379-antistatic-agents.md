# Antistatic agents via direct esterification

P3 discovery candidate [#1379](https://github.com/ChemE-as-Code/process-library/issues/1379) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

## Product decision

Use **1 kg net of released glycerol monostearate (GMS) 90% powder at the additive factory gate** as the functional unit. This measures additive supply. Comparing static control in finished articles would also require resin, dose, conditioning humidity and a common electrical performance test.

[TRIGON Chemie’s GMS powder](https://www.trigon-chemie.com/en/produkte/glycerol-monostearate-gms-90-powder/) is a C16–C18 glyceride mixture. Its minimum 90% applies to total monoester, so monopalmitate can contribute alongside monostearate. The supplier limits free glycerol to 1.2% and free acid expressed as stearic acid to 2.5% of product. **ASSUMED** mass percentages for screening pending confirmation of assay methods. [Polymer Add, SDS §1.2](https://polymeradd.co.th/wp-content/uploads/2024/03/GLYCEROL-MONOSTEARATE-90-MSDS.pdf) independently identifies antistatic use of GMS 90 in polypropylene caps.

An alternative family, ethoxylated amines, is sold in polyethylene concentrate as [Cargill Atmer 7105](https://www.cargill.com/bioindustrial/polymer-additives/atmer-7105). That choice would require carrier production and compounding in the supply inventory. GMS offers both a powder specification and a matching mixed-acid synthesis example. Exclude masterbatch preparation, resin blending, moulding, use and disposal of caps.

## Route comparison

The usual industrial route to high-monoester grades combines triglyceride glycerolysis or fatty acid esterification with molecular (short-path) distillation. [US 5,434,280](https://patents.google.com/patent/US5434280A/en) gives an esterification example with 60% mono-, 35% di- and 5% triglycerides after glycerol removal. [US 6,153,773](https://patents.google.com/patent/US6153773A/en) reports the same split by mass as one typical crude glycerolysis composition and generally over 90% monoester in the distillate. The first patent describes purity above 95% as uneconomic at the time.

The cited GMS 90 grades may be distilled. That route would add high-vacuum distillation heat, cooling and power duties to the gate balance and require tracking di- and triglyceride residue recycled to the reactor or purged from the site. Retain single-pass direct esterification with added water and steam stripping for screening because example 9 specifies both the C16–C18 feed split and batch charges and reports an assay for comparison with the powder specification.

## Batch route and evidence

[US20100148117A1, example 9](https://patents.google.com/patent/US20100148117A1/en) gives the following batch basis and operating sequence. Purchase technical stearic acid (70% C18 and 30% C16), 99% glycerol and water. On a basis of 1 kg acid blend, gross charges are **0.714 kg glycerol solution and 0.357 kg water**, calculated by dividing the example's 1,000 and 500 parts by 1,400 acid parts (**ASSUMED** parts by mass). No added catalyst is listed. These ratios cannot establish purchases per kg powder without isolated yield and recycle data.

1. Charge at 80 °C and heat the stirred pressure vessel to 255–260 °C. Reduce pressure from 150–175 psig to 80 psig over two hours, then hold at 10 psig and 250 °C for one hour. All three pressures are gauge. Fatty acid reacts with glycerol to form monoester and one mole of water per mole of ester bonds formed. Further esterification can produce di- and triglycerides.
2. Return to atmospheric pressure and cool rapidly to 170 °C. Strip excess glycerol with dry steam under vacuum below 5 torr absolute. The patent reports over 90% monoester by hydroxyl-value inference and 0.5% free glycerol in the stripped material. Its acid value cannot be compared directly with a free-acid percentage.
3. **ASSUMED** spray-chill the melt in cooled air, collect and sieve powder, check composition and particle size, then bag it. [US3034897A](https://patents.google.com/patent/US3034897A/en) describes spray chilling mixed partial esters including GMS. Applicability to this unmixed additive grade, particle stability and assay after cooling remain **OPEN**.

## Gate balance and supply links

The following recovery and waste dispositions are **ASSUMED** for scoping. The only credited output is released powder. No saleable co-product has been established.

- Condense reactor vapours and collect vacuum condensate separately. Concentrate the glycerol-rich stream for assay and possible return to the next batch. Count only make-up as purchased once recovery is demonstrated. Send aqueous condensate, purge and wash water to treatment with their organic loads.
- Filter chilling air and account for escaped fines, vacuum exhaust and organic mist after condensation. Remelt clean screen rejects internally. Send contaminated fines, spent filters and unrecoverable off-spec material to waste management.
- Include purchased bags outside net product mass, high-temperature heat for reaction, dry stripping steam, cooling water, chilled air and electricity for agitation, vacuum, pumping and solids handling. Include heat and condensate from any glycerol reconcentration. Feed manufacture and external waste treatment sit upstream and downstream of the gate balance respectively.

Screen library suppliers `glycerol-1` for refined glycerol, `demineralised-water-1` for charge water and `utility-steam-ng-boiler` for stripping steam. Check glycerol concentration, steam quality and available conditions before linking. **OPEN** life-cycle inventory needs include the fatty acid blend's feedstock origin, splitting and fractionation burdens, site heat and power, packaging and waste treatment factors. Obtain a closed batch balance covering acid conversion, glyceride distribution, condensate assays, recycle losses and released powder mass, plus measured utility duties and vent loads.

The [shoe polish brief](821-shoe-polish.md) lists 90% glycerol monostearate as a supply gap. Confirm whether its purity requirement accepts total monoester including monopalmitate.

**Deployment remains unverified.** Neither commercial listing ties a plant to the patent sequence. Qualification needs operating-site evidence and finished powder tests against the supplier limits. The [Kirk-Othmer encyclopedia](https://doi.org/10.1002/0471238961) title *Antistatic Agents* is a discovery lead only. Chapter edition, chapter DOI and relevant sections remain **OPEN**. No licensed chapter material or design values were used.
