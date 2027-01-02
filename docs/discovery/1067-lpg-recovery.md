---
stage: design-brief/v1
issue: 1067
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: natural-gas-processing
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
acceptance:
  brief:
    document: 1067-lpg-recovery.md
    issue: 1067
    author: codex
  sha256: d2ac545c01b4e637cd38257fe5ba983ad079fc986d4b7b85dcb3135b168a729e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Route decision sets 1 kg of bulk liquid fuel propane at the depropaniser product line.
          The balance uses a 1,000 L feed batch.
      feeds:
        state: present
        evidence: Screening material balance assumes a Y-grade blend of 407 L C2, 310 L C3, 162 L C4 and
          121 L C5+, sweet and dry.
      product_grade_state:
        state: present
        evidence: Product is pressurised liquid propane for US HD-5 service with at least 90 liquid vol%
          propane. Other limits are OPEN.
      route:
        state: present
        evidence: Route decision selects fractionation of mixed NGL over refinery recovery and adsorption.
      boundary:
        state: present
        evidence: Battery limits hold deethaniser, depropaniser and debutaniser with reboilers, condensers
          and refrigeration. Treating, butane splitting and storage are outside.
      assumptions:
        state: present
        evidence: The blend, component densities, sharp splits and lossless operation are all ASSUMED.
      comparison:
        state: absent
        evidence: Agrees with the header. The 90 vol% limit is a product requirement met by construction.
          No reference is given for recovery, feed demand or energy.
      target:
        state: present
        evidence: Allocation and next work names a sourced train balance with measured feed, finite recoveries
          and a specification check.
    consistency:
      confirmed: true
      evidence: Recomputed the blend from the four EIA volumes (total 2,577,038), all component masses,
        472.92 kg closure and 3.051 kg feed per kg propane. All agree. The library confirms that natural-gas-processing-1
        sells an ethane-propane NGL and that refinery-distillation-1 sells stabiliser LPG, as the interfaces
        state.
    sources:
      confirmed: true
      evidence: 'Confirmed every source with a quantitative or scope-defining claim: [G] (2024 volumes
        for ethane, propane, both butanes, natural gasoline and the 2,577,038 total); [A] (99,800 thousand
        barrels of refinery propane in 2024); [B] (ninth Mont Belvieu fractionator, May 2018); [E] (HD-5,
        at least 90% propane by volume); [F] (Y-grade as ethane, propane, butane and natural gasolines,
        with free-water and hydrogen sulfide tests); [C] (ethane-propane NGL from natural-gas-processing-1,
        fractionation outside its boundary under D-001, and stabiliser LPG from refinery-distillation-1).
        [D], the adsorption abstract, is excluded by robots.txt and unread; the brief takes no value from
        it and leaves that route''s scale open.'
    open: []
    deferred:
    - Measured inlet assay with contaminants, and heavier cuts in the upstream library NGL stream.
    - Column pressures, reflux, refrigeration and utilities.
    - Exergy data for the proposed allocation.
---
# LPG recovery from mixed natural gas liquids

[Issue #1067](https://github.com/ChemE-as-Code/process-library/issues/1067) · discovery only · no ID reserved.

## Route decision

| Route | Evidence of operation | Implication |
| --- | --- | --- |
| Recover liquids from rich natural gas, then fractionate the mixed NGL | Commercial. EIA shows US gas plants supplying 798,376 thousand barrels of propane in 2024 [G]. Enterprise records the start of its Mont Belvieu ninth fractionator in May 2018 [B]. | Separate upstream gas recovery from downstream product finishing. Both production figures are national aggregates. |
| Recover refinery light ends by recontacting and stabilising naphtha | Commercial. US refinery and blender net propane production was 99,800 thousand barrels in 2024 [A]. The library models the stabiliser route [C]. | Crude-unit LPG needs its own impurity and light-end split. Cracker gas would also need an olefin assay. |
| Adsorb LPG components from raw gas | Comparative study [D]. Demonstrated throughput OPEN. The abstract does not establish pilot or commercial operation. | Require operating records, regeneration demand and recovered-liquid quality before selection. |

**Select mixed-NGL fractionation.** It fills the gap between a pipeline mixture and a separately saleable fuel. The proposed functional unit is **1 kg of bulk liquid fuel propane** at the pressurised depropaniser product line after condensation and reflux withdrawal. Target US HD-5 service, screening for at least **90 liquid vol% propane** [E]. Full acceptance including vapour pressure, propylene, heavy ends, sulfur and moisture limits and tests remains OPEN.

## Interfaces and battery limits

- Upstream [C], `natural-gas-processing-1` sells `product:NGL` from its demethaniser. This is the candidate connection, but its ethane–propane representation lacks the heavier cuts. Reconcile methane carryover and expand the upstream assay before linking inventories. Leave gas treating, expander recovery and residue compression upstream.
- [C] `refinery-distillation-1` already sells `product:lpg` from the stabiliser, with ethane accompanying the propane and butanes. It could feed a separate light-ends finishing case. Do not book that LPG again as gas-plant output.
- Admit sweet, dry liquid Y-grade [F]. Feed and product treating and drying are outside, conditional on inlet and outlet tests. Inside, the deethaniser takes ethane overhead, the depropaniser recovers propane overhead and the debutaniser separates mixed butanes from natural gasoline bottoms. Include reboilers, condensers, reflux, pumps and any required refrigeration through the outlet flanges. Exclude butane isomer separation, storage, loading and distribution.
- The [LNG brief](1645-natural-gas-liquefaction.md) starts with pretreated gas. Track any shared upstream liquids removal once. Propane circulating as LNG refrigerant is a separate inventory from saleable propane.

## Screening material balance

The pipeline definition [F] establishes the feed families. For a reproducible **ASSUMED** Y-grade blend use the US gas-plant product slate as a proxy for the components before fractionation. A site inlet assay remains OPEN. This reconstruction assumes no rejection or external blending between the chosen feed and products.

From [G], in thousand barrels for 2024, combine normal and iso butanes as
246,951 + 170,999 = 417,950. The denominator is
1,049,589 + 798,376 + 417,950 + 311,123 = 2,577,038.
Divide each term by the total and multiply by an ASSUMED 1,000 L of separate liquid equivalents.
Rounded to whole litres these give the feed column below. These are component reference volumes, with no claim about mixed volume.

All densities are **ASSUMED** screening factors. Multiply litres by kg/L for inlet mass.
Assume sharp splits, no losses and steady inventory. Each recovery is therefore **100% ASSUMED**
(target mass divided by inlet component mass). Residual is inlet less all exits. All mass columns are kg per batch equivalent.

| Family | Feed L | kg/L | In kg | Ethane | Fuel propane | Mixed butanes | Gasoline | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C2 | 407 | 0.36 | 146.52 | 146.52 | 0 | 0 | 0 | 0 |
| C3 | 310 | 0.50 | 155.00 | 0 | 155.00 | 0 | 0 | 0 |
| C4 | 162 | 0.58 | 93.96 | 0 | 0 | 93.96 | 0 | 0 |
| C5+ | 121 | 0.64 | 77.44 | 0 | 0 | 0 | 77.44 | 0 |
| Total | 1000 | — | 472.92 | 146.52 | 155.00 | 93.96 | 77.44 | 0 |

Overall closure is 472.92 − (146.52 + 155.00 + 93.96 + 77.44) = 0 kg.
Divide all masses by 155 for the functional unit, giving 472.92 / 155 ≈ 3.051 kg feed per kg propane.
The ideal overhead passes the composition screen (310/310 by volume) by construction. Closure provides no evidence of real column performance.

## Allocation and next work

Apply [system model §2](../system-model.md) by assigning dedicated finishing loads directly.
For shared separation with ethane exported as gas and propane, mixed butanes and natural gasoline as liquids (ASSUMED states), propose `physical-exergy`. Weight each stream by mass times specific exergy divided by the sum across all exports. State data, compositions and factors are OPEN. Revisit if all are delivered as comparable fuel liquids, where `physical-energy` would use lower heating values. Take no avoided-product credit in the cut-off case.

**Keep P3.** Next deliverable is a sourced train balance with a measured feed including trace contaminants, delivery conditions, finite cross-cut recoveries and a buyer specification check. Reboiler heat by column, refrigeration duty and electricity including compressor and pump loads are each **OPEN**. Obtain pressure, reflux and utility data to close the energy balance before proposing a dataset.

## Source register and reuse

- **[A]** US EIA, [US refinery and blender net production](https://www.eia.gov/dnav/pet/pet_pnp_refp_dc_nus_mbbl_a.htm), annual 2024 column, propane row.
- **[B]** Enterprise Products, [history](https://enterpriseproducts.com/about-us/our-history/), 2018 Mont Belvieu entry. Copyrighted operator page, commissioning fact only.
- **[C]** This library, `processes/natural-gas-processing-1/process.yaml` and `processes/refinery-distillation-1/process.yaml`, co-product notes and summaries, plus the former's `DESIGN.md` D-001. CC BY 4.0, ChemE-as-Code contributors.
- **[D]** [Raw-gas adsorption study](https://www.sciencedirect.com/science/article/pii/S1876610215009510), abstract, process comparison. Publisher terms, citation only, no design inputs.
- **[E]** US EIA, [HGL uses](https://www.eia.gov/energyexplained/hydrocarbon-gas-liquids/uses-of-hydrocarbon-gas-liquids.php), propane section, consumer fuel paragraph.
- **[F]** Energy Transfer GC NGL Pipelines, [Texas tariff](https://www.rrc.texas.gov/media/retlvr1c/270.pdf), p. 3, Y-grade composition. Carrier filing, no open licence presumed, qualitative identification only.
- **[G]** US EIA, [US natural gas plant field production](https://www.eia.gov/dnav/pet/pet_pnp_gp_dc_nus_mbbl_a.htm), annual 2024 column, ethane through natural gasoline and NGL total.

[A], [E] and [G] use US federal EIA public-domain facts with attribution. No third-party artwork or proprietary data are included.
