---
stage: design-brief/v1
issue: 1074
author: codex
gate: accepted
reviewed: false
process_id_reserved: null
process_id: null
family: inorganic-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1074-magnesium-compounds.md
    issue: 1074
    author: codex
  sha256: c838c3f60161f876b9d5b572e476f86926336dd8a61e89fb07ade18e6482f1c0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Route evidence and selection sets one tonne of dry run-of-kiln briquettes at the plant
          gate as functional unit. Annual output is left open; Veendam's 155 kt/y (2002) is context only.
      feeds:
        state: present
        evidence: 'Plant boundary and operations lists raw MgCl2 brine, solid dolime, water, flocculant,
          regeneration HCl, gas, air and power. Calculated material check assumes 30 wt% MgCl2 and equimolar
          dolime: 3918.75 kg brine and 1198 kg dolime per tonne.'
      product_grade_state:
        state: present
        evidence: 'Route evidence and selection targets dead-burned magnesia briquettes of the Nedmag99
          grade: MgO above 98 wt%, boron below 0.02 wt%, CaO/SiO2 above 3.'
      route:
        state: present
        evidence: Veendam-type brine plus dolime is selected over magnesite and seawater. Plant boundary
          steps 1-3 run boron removal, desulphation, precipitation, multiple-hearth calcining to 1100
          °C and shaft-kiln sintering to 2200 °C.
      boundary:
        state: present
        evidence: Plant boundary and operations starts at raw brine and dolime and ends at cooled briquettes,
          exhaust and split liquors. Solution mining, dolomite burning, chloride flaking, CaCl2 concentration,
          classification and bricks are outside.
      assumptions:
        state: present
        evidence: Calculated material check marks as ASSUMED steady state, complete recovery, equimolar
          dolime, 30 wt% brine, a 99 wt% MgO product with inert balance, and rounded atomic masses.
      comparison:
        state: present
        evidence: Calculated material check sets its 1198 kg dolime against the 1.2 t/t reported in [A].
          Utilities names 11.5 GJ/t, 570 kg CO2/t and about 20 m3 wastewater/t as benchmarks.
      target:
        state: present
        evidence: 'Library implications and priority closes with the next work: after paired feed assays,
          reconcile site energy and coproduct allocation across the magnesia, hydroxide and chloride sales.
          This is brief, but it is more than a list of gaps.'
    consistency:
      confirmed: true
      evidence: Recomputed extent 12.375 kmol, the 5116.75 kg overall balance, 594 kg Mg, 1373.625 kg
        CaCl2, filter moisture 1231.35 kg, the 1676.85/1066.27 kg water split and 1089 kg carbonate CO2.
        All agree. The reported 1.2 t brine per tonne cannot be a 30 wt% solution (360 kg MgCl2 against
        1175.6 kg needed); the brief says so and does not use it.
    sources:
      confirmed: true
      evidence: '[A] pp. 423-433 and 491 read: capacities of 250, 90, 150 and 155 kt/y, the process steps,
        54 wt% cake, both temperatures, 1.2 t dolime, 1.2 t brine, 11.5 GJ, 570 kg CO2 and about 20 m3
        are supported. [B] supports the three grade limits and briquette form. The four named library
        activities exist. The lime-1 web link is excluded by robots rules, but the folder is present locally
        and carries no figure here.'
    open: []
    deferred:
    - Basis of the reported 1.2 t brine per tonne, real brine and dolime assays, precipitation conditions,
      wash ratio and Mg losses belong to the later balance.
    - Fuel and power split, furnace duties, effluent sizing and allocation to CaCl2 and other magnesium
      sales follow in utilities and inventory work.
---
# Magnesium compounds from brine and dolime

**Proposed, unreviewed** · [Issue #1074](https://github.com/ChemE-as-Code/process-library/issues/1074) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174)

## Route evidence and selection

Historical installed capacities from the European Commission [A, pp. 423–424, Tables 7.45 and 7.47 and accompanying text] establish commercial deployment. Actual output and current capacities remain OPEN.

- **Mined magnesite.** Austrian plants using solid MgCO₃ had 250 kt/y of dead-burned magnesia (DBM) capacity. This dry route releases carbonate CO₂ during calcination before final sintering.
- **Seawater.** Ireland had 90 kt/y of DBM capacity. A seawater precipitation case needs its own intake, reagent and discharge balances.
- **Solution-mined brine plus burnt dolomite.** Veendam in the Netherlands had 155 kt/y of combined caustic and dead-burned MgO capacity in 2002. The separate European survey lists 150 kt/y of Dutch DBM capacity. These figures overlap.

Select **Veendam-type DBM** because the same source documents both the wet and thermal sections and the producer identifies a saleable refractory grade. The proposed functional unit is **one metric tonne of dry run-of-kiln briquettes at the plant gate** targeting Nedmag99 [B], with MgO above 98 wt%, boron below 0.02 wt% and CaO/SiO₂ above 3. Confirm the analytical basis and individual impurities before predicting compliance.

## Plant boundary and operations

Follow [A, pp. 425–431]. Take in raw MgCl₂ brine, solid dolime, water, flocculant, hydrochloric acid for resin regeneration, natural gas, air and electricity. Leave solution mining and dolomite burning upstream. Exclude chloride evaporation and flaking, CaCl₂ concentration, classification and brick production. Route all intermediate hydroxide and caustic oxide to DBM.

1. Remove boron by ion exchange. Recycle calcium chloride liquor to precipitate sulphate, separate gypsum and send it back to the mine. Account separately for spent regenerant.
2. Slake dolime. CaO hydrates fully while MgO hydration continues through washing. Mix with treated brine to precipitate Mg(OH)₂. Thicken, flocculate, wash and vacuum-filter to about 54 wt% solids [A, p. 427].
3. Dry and calcine in a gas-fired multiple-hearth furnace up to 1100 °C. Compact the oxide into briquettes and sinter in a shaft kiln up to 2200 °C [A, pp. 427–428]. Include gas cleaning and discharge the briquettes, treated exhaust and captured residues.
4. Split spent liquor between internal sulphate removal, export to CaCl₂ recovery and residual saline discharge. Meter these separately before assigning any coproduct credit [A, pp. 427, 430–431, 491].

## Calculated material check

ASSUMED ideal steady state with complete recovery, equimolar CaO and MgO in dolime, 30 wt% MgCl₂ in water, and 99 wt% MgO product with the balance carried through from dolime as inert solids. ASSUMED rounded atomic masses in kg/kmol are Mg 24, Ca 40, O 16, H 1 and Cl 35.5. All quantities below are calculated per functional unit. This check covers the main process streams. Trace treatment, additional wash water, dust losses and combustion streams remain OPEN and are omitted on both sides.

The net wet reaction combines slaking and precipitation [A, p. 427].

    CaO + MgO + MgCl₂ + 2 H₂O → 2 Mg(OH)₂ + CaCl₂
    2 Mg(OH)₂ → 2 MgO + 2 H₂O

Reaction extent = 990 / (2 × 40) = 12.375 kmol. Water released on calcining equals water consumed in hydration.

| Stream | Calculation | kg |
| --- | --- | ---: |
| Dolime in | 12.375 × (56 + 40) + 10 | 1198 |
| Brine in | 12.375 × 95 / 0.30 | 3918.75 |
| DBM out | 990 + 10 | 1000 |
| Dissolved CaCl₂ out | 12.375 × 111 | 1373.625 |
| Water out across liquor and exhaust | 3918.75 × 0.70 | 2743.125 |

**Overall** 1198 + 3918.75 = 1000 + 1373.625 + 2743.125 = 5116.75 kg. **Mg** from dolime and brine = 297 + 297 = 594 kg = 990 × 24 / 40 in DBM.

For the water split, dry cake solids = 12.375 × 116 + 10 = 1445.5 kg. Free moisture = 1445.5 × (1 / 0.54 − 1) ≈ 1231.35 kg. With 445.5 kg of reaction water, exhaust carries about 1676.85 kg and liquor carries the remaining 1066.27 kg before additional dilution. This simplified split cannot size the effluent system.

[A, pp. 428, 433] gives 1.2 t each of dolime and brine per tonne DBM. Dolime agrees closely. The calculated MgCl₂ alone weighs 1175.625 kg, whereas 1200 kg of assumed solution supplies only 360 kg. Resolve the reported basis before using it as a liquid flow.

## Utilities, releases and hazards

- Use 11.5 GJ/t DBM as a historical energy benchmark [A, p. 433]. Fuel versus power, furnace duties, pumping, filtration, pressing and water makeup remain OPEN. Compare the eventual purge with the roughly 20 m³/t MgO wastewater benchmark [A, p. 430].
- Calculated carbonate CO₂ inside this boundary is zero for fully burnt feed. Upstream, ideal CaMg(CO₃)₂ decomposition releases 12.375 × 2 × 44 = 1089 kg CO₂ (ASSUMED C = 12 kg/kmol). A separate magnesite case would release 990 × 44 / 40 = 1089 kg directly for the same oxide content. These are alternative burdens.
- Track fuel CO₂ separately. [A, p. 429] indicates 570 kg CO₂/t MgO across calcining and sintering. Use this as a check pending fuel metering and confirmation of residual carbonate. Monitor CO, NOₓ, sulphur compounds and dust [A, pp. 429–431].
- Review alkaline dust exposure, heat release and splashing during slaking, acid handling during regeneration, chloride corrosion, burner failures and hot solids. Check scrubber sludge disposal and chloride loading before selecting a discharge route.

## Library implications and priority

The [open screening inventory](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml) contains the following activities.

- `magnesium-oxide-magnesite-calcination`
- `magnesium-hydroxide-magnesia-hydration`
- `magnesium-chloride-magnesia-hydrochloric-acid`
- `magnesium-sulfate-magnesia-sulfuric-acid`

A reviewed DBM entry could replace generic oxide estimates where consumers require sintered refractory material. Retain calcined magnesite for reactive oxide uses and the separate hydration and acid routes. [Flame retardants #997](997-flame-retardants.md) identifies hydroxide demand. A precipitated hydroxide grade would need separate finishing and qualification. [Primary magnesium #787](787-primary-magnesium.md) excludes these compounds. Compare [lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) for kiln accounting, allowing for the magnesium supplied by dolime.

**Keep P2.** First obtain paired brine and dolime assays, precipitation temperature, residence time, reagent ratio, resin and acid demand, wash ratio and Mg losses. Then reconcile site energy and coproduct allocation across DBM, caustic oxide, hydroxide and chloride sales.

## Source register

- **[A]** European Commission, [Large Volume Inorganic Chemicals – Solids and Others BREF](https://eipie.eu/wp-content/uploads/2025/06/lvic-s_bref_0907.pdf#page=468), 2007, printed pp. 423–433 and 491. Historical plant and sector evidence.
- **[B]** Nedmag, [Magnesium oxide](https://www.nedmag.com/products/magnesium-oxide), Nedmag99 properties and Product availability. Grade and delivery form.
