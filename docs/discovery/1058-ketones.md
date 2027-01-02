---
stage: design-brief/v1
issue: 1058
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
---
# Ketones: 3-pentanone from propionic acid

**Unreviewed discovery brief for [#1058](https://github.com/ChemE-as-Code/process-library/issues/1058) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity is **not assessed**.

## Product

Select **3-pentanone (diethyl ketone, CAS 96-22-0)** for antisolvent service in thiamine manufacture. Target a distilled liquid above 98.0% by gas chromatography, as sold by TCI [1]. Buyer acceptance and water limits are **OPEN**. The assay alone does not establish a mass fraction.

**Overlap check.** Searches for 3-pentanone, pentan-3-one, diethyl ketone and the CAS number found no producer in `processes/` and no dedicated brief in `docs/discovery/`. The [propionic acid brief](895-propionic-acid.md) identifies the demand. No separate open issue surfaced in `coverage.yaml`, the #1058 cross-references or a public web search of repository issues. Index coverage is incomplete. MIBK already has [#1350](https://github.com/ChemE-as-Code/process-library/issues/1350).

## Routes and demonstrated scale

| Feed and route | Evidence | Commercial scale |
| --- | --- | --- |
| Propionic acid ketonisation | Bench test with 44 g/h of acid over 100 mL of catalyst [2, example 2] | **OPEN** |
| 2-Pentene and acetic acid to pentyl acetates, methanolysis, separation of 3-pentanol and dehydrogenation | Bench apparatus includes a 1 L glass reactor for the final step [3]. Integrated throughput **OPEN** | **OPEN** |

Choose **propionic acid**. One feed supplies all the carbon, the experiment reports both conversion and selectivity, and the route avoids separating pentanol isomers. Neither the catalogue listing nor the experiments verify commercial deployment of the selected route.

## Process and boundary

Start at purchased propionic acid, water and nitrogen. In [2], the evaporator takes 6 g/h of water alongside the acid. Nitrogen flows at 3 L/h. The vapours contact anatase containing 2 wt% potassium oxide at 360 °C. Cooling gives two liquid phases. The authors analyse the organic phase.

**ASSUMED finishing steps.** Separate the gas, decant the condensate and fractionate the organic layer. End at the tested liquid product tank, the vent treatment inlet, aqueous effluent and distillation residues. Exclude upstream acid manufacture, packaging and solvent reuse at the customer. Recovery of dissolved ketone from the aqueous layer remains **OPEN**.

## Mass balance per 1,000 kg of product

*Calculated* net reaction from the feed and product in [2], balancing C, H and O:

**2 C₃H₆O₂ → C₅H₁₀O + CO₂ + H₂O**

Use the reported 100% acid conversion and 99% ketone selectivity [2]. **ASSUMED** selectivity counts acid equivalents following this reaction. For a limiting case take pure feeds, pure product and complete ketone recovery (**ASSUMED**). Actual isolated yield is **OPEN**.

Using rounded atomic masses C 12.011, H 1.008 and O 15.999 (**ASSUMED** calculation convention), the acid requirement is 1,000 × 2 × 74.079 / (86.134 × 0.99). Scale the water feed by 6/44 of the acid mass [2].

| Component or lump | In, kg | Out, kg |
| --- | ---: | ---: |
| Propionic acid | 1,737.46 | |
| Added water | 236.93 | |
| Distilled 3-pentanone | | 1,000.00 |
| Reaction CO₂ | | 510.94 |
| Water including 209.15 kg formed | | 446.08 |
| Unresolved side products | | 17.37 |
| **Total, calculated** | **1,974.39** | **1,974.39** |

**Residual, calculated** = 1,974.39 − 1,974.39 = **0.00 kg**. The side product lump carries the remaining 1% of acid mass by construction. Its composition and distribution across outlets are **OPEN**. Nitrogen passes through unchanged (**ASSUMED**) and cancels on both sides. Its volume reference conditions are **OPEN**.

## Utilities, wastes and hazards

Allow for vaporisation, reactor temperature control, reboiler heat, condenser cooling and pumping. Duties and catalyst replacement rates are **OPEN**. Check the CO₂ and nitrogen vent for solvent carryover and the aqueous drain for dissolved organics before specifying treatment. Include spent catalyst and still residues in waste characterisation. Address ignition sources around flammable ketone vapour [1] and burns from acid contact [4].

## Links to the library

- Purchase acid pending [#895](895-propionic-acid.md). No propionic acid producer is present.
- Screen `asu-1` for pipeline nitrogen, `demineralised-water-1` for dilution water and `utility-steam-ng-boiler` for reboiler steam. Verify the steam temperature against the column duty separately from reactor heating.
- `thiamine-1/process.yaml` lists 3-pentanone make-up under `feed:DEKF`. Only fresh solvent demand would draw on this supply.

## Source register

1. [TCI America, P0061](https://www.tcichemicals.com/US/en/p/P0061), identity, assay and flammability. Public supplier page, proprietary content.
2. [US4950763A, example 2](https://patents.google.com/patent/US4950763A/en), acid feed, reactor test and performance. Public patent disclosure.
3. [WO2016091058A1](https://patents.google.com/patent/WO2016091058A1/en), pentene sequence and dehydrogenation apparatus. Public patent disclosure, English machine translation.
4. [NIOSH, propionic acid](https://www.cdc.gov/niosh/chemicals/pel88/pell-pages/79-09.html), health effects. US federal government work, public domain in the US except third-party material.

Only facts are used. No open reuse licence is assumed for the supplier or patent pages. Patent rights have not been assessed.

## Open points

Find a named installation with sustained throughput and catalyst life. Obtain analyses of both liquid layers and the vent, then measure isolated recovery at the buyer’s water limit. These data determine whether aqueous recovery is worthwhile and how much fresh acid the plant needs.

## Priority recommendation

**Keep P3.** A library consumer and a measured reaction justify further discovery. Commercial operation and recovery to saleable grade remain unverified.
