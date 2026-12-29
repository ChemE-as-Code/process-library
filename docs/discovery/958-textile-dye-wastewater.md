# Dyehouse wastewater treatment

[Issue #958](https://github.com/ChemE-as-Code/process-library/issues/958) · P3 · Discovery only, unreviewed. No process ID reserved.

**Select electrocoagulation followed by granular activated carbon for discharge screening.**
The salt-reuse pilot [3] used 40.0 kWh/m³ for a different treatment train.
That figure cannot be transferred to electrocoagulation, whose electricity
demand remains **OPEN**. The selection rests on discharge evidence.
The Medellín study [1] measures the same wastewater before and after each step.
Electrocoagulation alone brought COD below the selected limit. Carbon polishing
reduced the reported *Artemia salina* immobilisation from 45% to 0% [1].
That assay gives a reason to test polishing even when COD passes. It cannot
establish ecological safety. Neither route has industrial-scale evidence in
the sources reviewed here. Stand-alone adsorption deployment remains unverified.

## Feed and discharge decision

Use the homogenisation tank at the end of production at a Medellín, Colombia,
textile plant [1]. The indigo-bearing denim wastewater had pH 6.0, COD
840 mg O₂/L, colour 1,193 mg Pt-Co/L and chloride 625 mg/L at conductivity
2.5 mS/cm. Plant flow, recipe variability, individual dye concentrations,
counterions and total dissolved salt are **OPEN**. The batch volume below
says nothing about daily throughput.

**ASSUMED destination** is direct point discharge to surface water in Colombia.
Apply Resolution 631 of 2015, Article 13, textile manufacturing [2].
The following screen compares the final sample [1] with selected requirements.

| Check | Requirement [2] | After carbon [1] |
| --- | --- | --- |
| pH | 6–9 | 8 |
| COD, mg O₂/L | ≤400 | 235 |
| Five-day BOD, mg O₂/L | ≤200 | 61 |
| Chloride, mg Cl⁻/L | ≤1,200 | 590 |
| Adsorbable organic halogens (AOX), mg/L | Analyse and report | OPEN |
| Suspended solids, mg/L | ≤50 | OPEN. Total solids cannot establish this result. |
| True colour at 436, 525 and 620 nm | Analyse and report in inverse metres | 3.1, 2.0 and 1.3 respectively |

The cell treats chloride-bearing wastewater. Measure AOX after polishing
because the chloride result alone cannot quantify halogenated organics.

Use the wavelength results in [1, Table 1] because the conclusion's overall
colour reduction differs from the method-specific results. Confirm the actual
outfall, permit, salt constraints, remaining Article 13 parameters and
representative monitoring before claiming compliance.

## What has been demonstrated?

| Route | Actual dyehouse wastewater | Model dye only |
| --- | --- | --- |
| Electrocoagulation then adsorption | Bench reactor of 100 mL and stirred 100 mL polishing tests with coconut granular carbon [1]. Colour fell from 60 to 48 mg Pt-Co/L across carbon alone. | In a synthetic Reactive Black 5 test summarised in [1], electrocoagulation removed visible colour but left 61% of COD. Subsequent carbon treatment eliminated the reported toxicity response. Secondary evidence only. |
| Graphite electrooxidation, carbon column, then nanofiltration | The pilot [3] treated wastewater from five textile companies with 60 min of electrooxidation. The train used 40.0 kWh/m³ at an operating cost of 2.2 US$/m³. Mean colour removal was 99.37% across the train and recovered salt water went back to dyeing. Throughput and carbon's separate contribution are OPEN here. | Laboratory synthetic reactive dye baths [4] gave up to 98% dye removal on the H50 membrane. Filtration came first and the concentrate underwent electrochemical treatment. This reversed sequence cannot validate the pilot. |

The pilot addresses salt reuse. Its abstract gives insufficient matched
stream data for the Medellín balance. For a reuse case, assay both membrane
streams, confirm which salt fractions meet the dye recipe and quantify the
residual concentrate sent for treatment before crediting displaced salt.

## Screening balance

Functional unit **1 m³ of treated effluent** after carbon filtration.
Start at the homogenisation tank outlet and exclude dyeing. **ASSUMED**
constant liquid volume through both operations, negligible evaporation,
cake moisture and reagent volume, and zero added chloride for this calculation. The experiments used iron
electrodes, sulfuric acid or caustic for pH control and NaCl for conductivity
control [1]. Any added chloride increases the unresolved residual by its
full input mass. Check these assumptions
against conditioning records before scale-up. Multiply [1, Table 1] concentrations
in mg/L by 0.001 to obtain kg per functional unit.

| Quantity | Feed | After electrocoagulation | Final water | Feed less final water |
| --- | ---: | ---: | ---: | ---: |
| Liquid water volume proxy, m³ | 1 | 1 | 1 | 0 by assumption |
| COD, kg O₂ equivalent | 0.840 | 0.311 | 0.235 | 0.605 |
| Salt tracked as chloride, kg Cl⁻ | 0.625 | 0.595 | 0.590 | 0.035 |

The COD decrease splits into 0.529 kg before carbon and 0.076 kg across
polishing. Allocation between oxidation and transfer to solids remains OPEN.
COD measures oxygen demand and cannot give adsorbed dye mass. The outlet
carries 94.4% of inlet chloride (0.590/0.625). Leave the 0.035 kg chloride
residual unallocated pending measurements of other chlorine species, solids
and sampling error. No salt recovery credit. A total salt balance remains OPEN.

The selected batch charge of 20 g/L for 1 h [1] corresponds to 20 kg carbon
in contact per functional unit. Fresh makeup, electrode consumption, pH and
conductivity adjustment reagents, cell electricity, mixing and filtration
power are OPEN. The abstract of [1] reports electrocoagulation at pH 5.4,
conductivity 2 mS/cm and current density 14 mA/cm² for 11 min. The Figure 6
caption also gives 14 mA/cm², while the conclusions (section 4) give
15 mA/cm². Verify the applied current density before estimating power.

**ASSUMED handling** separates coagulation sludge from filtered carbon.
Collect drainage for retreatment and characterise both solids for contaminants
and leachability. Send segregated carbon to an off-site thermal reactivator
subject to acceptance. Track returned carbon, losses, off-gas treatment and
ash. Route rejected carbon and sludge to authorised disposal after waste
classification. No regeneration yield or avoided virgin carbon is credited.
Review cell gas evolution, electrical isolation, residual chlorine and
halogenated organics [1], carbon dust and heating during storage. Include
pressure isolation and cleaning waste in any membrane trial.

## Library fit and next evidence

The [coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
lists `activated-carbon-1` for steam-activated hard coal. Check capacity on
this liquor before substituting it for the coconut carbon.
Under wastewater treatment, `utility-wwtp` represents benchmark activated
sludge, while `wwtp-a2o` and `wwtp-mle` model biological nutrient removal.
`wwtp-adm1` digests municipal sludge and `anaerobic-wastewater-pretreatment-1`
uses brewery wastewater. None establishes indigo removal, chloride fate or
carbon demand on this feed. The synthesis briefs for
[Acid Orange 7](863-azo-dyes.md), [Disperse Blue 20](871-disperse-blue-20.md)
and [Disperse Yellow 42](1662-nitro-nitroso-dyes.md) describe different dyes.
Their production wastes cannot supply missing dyehouse measurements.

- **Tier 1** needs representative flow and composition, verified discharge
  quality, metered utilities and consumables, wet residue quantities and
  documented treatment destinations per functional unit.
- **Tier 2** also needs continuous trials across recipes, electrode loss and
  cell voltage, solids separation and water losses, carbon breakthrough and
  reactivation cycles, and closure of salt and chlorine species balances.

## Source register

1. GilPavas and Correa-Sanchez, [indigo wastewater experiments](https://www.sciencedirect.com/science/article/pii/S2214714420301859).
   Abstract and selected full text. Sections 2.1–2.3, 2.6 and 2.8, Table 1,
   discussion around Figures 5–6 and section 4. Experimental facts and own
   calculations only. The Reactive Black 5 comparison comes from their
   discussion of Chang et al., reference 25, whose original was not reviewed.
2. Colombian environment ministry, [Resolution 631 of 2015](https://cancilleria.gov.co/normograma/compilacion/docs/resolucion_minambienteds_0631_2015.htm),
   Article 13, textile products column. The [ministry PDF, page 16](https://www.minambiente.gov.co/wp-content/uploads/2021/11/resolucion-631-de-2015.pdf#page=16)
   shows the blank tobacco cell before the textile chloride limit and confirms
   the AOX reporting requirement. Public regulatory facts for screening only.
3. Yildirim et al., [Environmental Research 234, 116283](https://pubmed.ncbi.nlm.nih.gov/37286123/),
   abstract only. Pilot scope, operating conditions, energy, cost, performance and reuse.
4. [Materials 9, 490](https://www.mdpi.com/1996-1944/9/6/490),
   abstract, reuse experiments around Tables 3–5 and conclusions. Open paper
   read in part. Synthetic experiment facts only.
