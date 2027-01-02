---
stage: design-brief/v1
issue: 1058
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: oxygenates
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
acceptance:
  brief:
    document: 1058-ketones.md
    issue: 1058
    author: codex
  sha256: 387f06e58f05e4f0253f3c02ceb5fab5a0c1a1719212265c63c988686b2454bb
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: '''Mass balance per 1,000 kg of product'' states the rate basis and the balance is carried
          per tonne of distilled 3-pentanone. No capacity, no operating hours and no named installation:
          commercial scale is OPEN in the route table.'
      feeds:
        state: present
        evidence: 'Process and boundary starts at purchased propionic acid, water and nitrogen with the
          tested rates: 44 g/h acid, 6 g/h water, 3 L/h nitrogen over 100 mL of catalyst; the balance
          scales them to 1,737.46 kg acid and 236.93 kg water per tonne.'
      product_grade_state:
        state: present
        evidence: Product selects 3-pentanone, CAS 96-22-0, as a distilled liquid above 98.0% by gas chromatography,
          with buyer acceptance and water limits OPEN and the brief noting the assay is not a mass fraction.
      route:
        state: present
        evidence: Routes and demonstrated scale chooses propionic acid ketonisation over anatase with
          2 wt% potassium oxide at 360 C, rejecting the pentene/acetate/dehydrogenation sequence because
          it needs pentanol isomer separation.
      boundary:
        state: present
        evidence: Process and boundary runs from purchased acid to the tested liquid product tank, the
          vent treatment inlet, aqueous effluent and still residues; upstream acid manufacture, packaging
          and customer solvent reuse are excluded.
      assumptions:
        state: present
        evidence: 'Marked: the finishing steps themselves, selectivity counted on acid equivalents, pure
          feeds and product, complete ketone recovery, nitrogen passing through unchanged, and the rounded
          atomic masses as a calculation convention.'
      comparison:
        state: absent
        evidence: Checked the whole file. The route table sets two feeds side by side but the second has
          OPEN throughput and no comparable quantity, and no calculated value is put against a named reference
          process, plant or dataset.
      target:
        state: absent
        evidence: Read the whole file. Open points asks for a named installation, layer and vent analyses
          and a measured isolated recovery; no next output such as a BFD, stream table or run record is
          named.
    consistency:
      confirmed: true
      evidence: 'Recomputed: 2 C3H6O2 -> C5H10O + CO2 + H2O balances C, H and O; the acid requirement
        1,000 x 2 x 74.079 / (86.134 x 0.99) = 1,737.46 kg; the water feed 6/44 x 1,737.46 = 236.93; 1,000/86.134
        = 11.610 kmol of product giving 510.94 kg CO2 and 209.15 kg of reaction water, so 446.08 kg of
        water out; the 17.37 kg side-product lump as 1% of the acid; and both totals at 1,974.39 kg with
        a zero residual. The acid actually reacted, 1,720.09 kg, matches the product, CO2 and water to
        within rounding, so the 1% lump is consistent with the stated conversion and selectivity. The
        eight items agree: the feed rates, the reaction and the product grade all come from the same bench
        test, and the brief says plainly that the limiting case assumes complete recovery while isolated
        yield is OPEN.'
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 4 (propionic acid causes skin burns and eye irritation). Library
        links also hold: the thiamine process lists 3-pentanone make-up under the stated feed key, and
        the propionic acid brief names the same demand and reaction. Unreachable: 1 (TCI page, robots
        rule), 2 (US4950763A, host rate limit) and 3 (WO2016091058A1, host rate limit). Source 2 carries
        the whole reference case: acid, water and nitrogen feeds, catalyst, 360 °C, 100% conversion and
        99% selectivity. None of these figures could be checked.'
    open:
    - 'Sources not reached: 2 (US4950763A, host rate limit; carries the feeds, catalyst, temperature,
      conversion and selectivity on which the route and balance rest), 1 (TCI page, robots rule; carries
      the 98.0% assay and flammability) and 3 (WO2016091058A1, host rate limit; carries the rejected pentene
      route). Needed: read example 2 of source 2 first, then the other two.'
    deferred:
    - A named installation with sustained throughput and catalyst life is still missing; the case rests
      on one bench test.
    - Analyses of both liquid layers and the vent, and a measured isolated recovery at the buyer's water
      limit, decide whether aqueous recovery is worthwhile.
    - Reactor, reboiler and condenser duties and the catalyst replacement rate belong to later sizing
      work.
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
