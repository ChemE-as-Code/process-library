---
stage: design-brief/v1
issue: 1155
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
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
    document: 1155-styrene-butadiene-rubber.md
    issue: 1155
    author: codex
  sha256: 26ed8c6d5e5aa6e56631aa75b7fa758552ded6ea4c2e46b2c37ec92513a4b6d8
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1 t of dry rubber in packed bales. Scale is 60,000 t/y, half the
          historical Ravenna nameplate, taken as one line.
      feeds:
        state: present
        evidence: Dry bale balance buys 220.07 kg of styrene and 716.24 kg of butadiene per tonne. Soap,
          initiator, modifier, short-stop, antioxidant, acid, salt and 5,000 kg of water are listed.
      product_grade_state:
        state: present
        evidence: Target is Indiapol SBR-1502 with 23.5 ± 1.0 wt% bound styrene, Mooney viscosity 52 ±
          6 and no extender oil, as wrapped bales.
      route:
        state: present
        evidence: Cold emulsion polymerisation at 5 °C and 60% conversion, with monomer recovery, acid
          and salt coagulation, washing, drying and baling. Solution rubber is a separate case.
      boundary:
        state: present
        evidence: Reference case and boundary runs from purchased monomers to packed bales. Monomer production,
          compounding, vulcanisation and tyres are outside, and vents and aqueous residues leave to treatment.
      assumptions:
        state: present
        evidence: ASSUMED items include the bale composition (936 polymer, 54 acids, 10 antioxidant),
          99.95% monomer recovery, 5,000 kg of water and zero residual moisture.
      comparison:
        state: present
        evidence: Steam of 5.5 GJ/t and 0.033% monomer loss are set beside the library's Tier-0 estimate
          of 10.8 GJ/t and about 3%. Table 7.3 of [A] gives 3 to 8 GJ.
      target:
        state: present
        evidence: 'Open points asks to reconcile the library''s Tier-0 estimate with this balance, checking
          monomer loss and drying heat. Thin: it follows a list of data to obtain.'
    consistency:
      confirmed: true
      evidence: Recomputed the monomer table, 936.312 kg of purchases, the recipe rows, 2,192 kg of additional
        water, 111.1 kg of dryer vapour, 6,139.632 kg on both sides, 1.06 GJ/t of reaction heat and the
        two comparisons with the library estimate. All agree. The library entry has the 97% yield and
        3 kWh/kg quoted.
    sources:
      confirmed: false
      evidence: '[A] supports the Ravenna nameplate, line range, process steps, about 5.5% organic acid,
        0.5 to 2.0% antioxidant, about 10% water after the dewaterer and the steam, electricity and water
        ranges. [C] supports bound styrene, Mooney viscosity and the organic acid range. [D] supports
        both heats of polymerisation. The library links hold. Not read: [B], because the EPA link returned
        only a viewer title page. It carries the recipe and the 60% conversion.'
    open:
    - '[B] the EPA report was not readable (viewer title page only). It carries the cold recipe: 60% conversion
      at 5 °C, 28% styrene in the charge, 1.8 kg of water per kg of monomer, and the soap, initiator,
      activator and modifier doses. Every gross and recycle flow rests on it. Needed: a reading of printed
      page 39.'
    - 'Open points asks to verify one line''s grade, conversion and recycle purity together before the
      route is promoted. Needed: that matched evidence, or a decision that a concept entry may start on
      the combined sources.'
    deferred:
    - Short-stop and coagulation recipe, additive retention, fines and bale moisture.
    - Monomer split between purge, condensate, bale and vent, and wash water reuse.
    - Separate metering of refrigeration, stripping and drying.
---
# Styrene-butadiene rubber by cold emulsion polymerisation

**Unreviewed discovery brief** for
[#1155](https://github.com/ChemE-as-Code/process-library/issues/1155) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3.
No process ID reserved. Calculation maturity and review **not assessed**.

## Reference case and boundary

Choose **cold E-SBR without oil extension**. A public recipe gives both charge and
conversion [B], the producer specifies a cold grade [C], and six European plants
provide utility benchmarks [A]. This combination lets us distinguish monomer
circulation from purchases. Solution SBR would need a separate solvent balance.

The functional unit is **1 t dry rubber in packed bales**, excluding wrapper mass.
Target Indiapol SBR-1502 [C], with 23.5 ± 1.0 wt% bound styrene on polymer and
Mooney ML(1+4) at 100 °C of 52 ± 6. Extender oil is zero by design.
Use **60,000 t/y** (*calculated* as half the historical Ravenna, Italy, E-SBR
nameplate of 120,000 t/y [A], **ASSUMED** one line). This is within the line
range in [A]. Commercial E-SBR production is documented. The grade and recipe
at Ravenna are **OPEN**.

Buy styrene and 1,3-butadiene at the gate. Emulsify with aqueous soap, initiate
radical polymerisation in refrigerated stirred tanks and short-stop before full
conversion. Flash butadiene, steam-strip styrene and return both recovered
streams to feed preparation. Stabilise the latex, coagulate with acid and salt,
wash and squeeze the crumb, then dry, bale and pack [A]. Send vents and aqueous
residues to treatment at the boundary. Exclude upstream monomer production,
compounding, vulcanisation and tyre manufacture (#1260).

Solution SBR would use anionic chemistry in hydrocarbon solvent. Compare the
solvent recovery, steam coagulation, dewatering, drying and baling equipment in
`polybutadiene-1`. Its neodymium catalyst and high-cis product specification
do not transfer. Sequential block formation gives the separate thermoplastic
styrene-butadiene-styrene (SBS) variant (#1258), outside this balance.

## Dry bale balance

All masses are kg per functional unit. **ASSUMED** dry bale composition is
936 copolymer + 54 organic acids from soap + 10 antioxidant = 1,000.
The 5.4% acid fraction lies within [C]. For comparison, [A] §§7.2.1–7.2.2
report about 5.5% organic acid and 0.5–2.0% antioxidant.
Count no residual water or rubber fines
in this ideal closure. Apply the nominal bound styrene fraction only to
copolymer. This gives *calculated* incorporation of 936 × 0.235 = 219.96
styrene and 936 − 219.96 = 716.04 butadiene.

Use [B]'s 60% single-pass conversion at 5 °C and 28% styrene in the monomer
charge. Gross charge is *calculated* as 936 / 0.60 = 1,560. **ASSUMED**
recovery of each unreacted monomer is 99.95% for a sensitivity case.
All entries below are *calculated*. Recycle is internal.

| Monomer | Gross | Bound | Unreacted | Returned | Lost | Purchased |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Styrene | 436.8 | 219.96 | 216.84 | 216.73158 | 0.10842 | 220.06842 |
| Butadiene | 1123.2 | 716.04 | 407.16 | 406.95642 | 0.20358 | 716.24358 |

Gross = bound + returned + lost = 936 + 623.688 + 0.312 = 1,560.
Purchases = gross − returned = 936.312. At 99% recovery (**ASSUMED**
alternative), loss rises to 624 × 0.01 = 6.24 kg. Neither loss is an
atmospheric emission factor.

| Other inputs | kg | Basis and destination |
| --- | ---: | --- |
| Recipe water | 2808 | *Calculated* from [B] at 1.8 kg/kg gross monomer |
| Rosin soap | 62.4 | *Calculated* from [B], 4% of gross charge, partly retained after acidification |
| Hydroperoxide initiator | 1.248 | *Calculated* from [B], 0.08% of gross |
| Iron sulfate and potassium pyrophosphate | 4.992 | *Calculated* from [B], combined 0.32% |
| Mercaptan modifier | 3.12 | *Calculated* from [B], 0.2% |
| Short-stop | 1.56 | **ASSUMED** 0.1% of gross |
| Antioxidant | 10 | **ASSUMED** retained in bale |
| Sulfuric acid and salt | 120 | **ASSUMED** 20 acid and 100 NaCl to coagulation |
| Additional water | 2192 | *Calculated* remainder for washing and net direct steam condensate at **ASSUMED** 5,000 total water, low end of [A] at 1 t/m³ |
| Oil and hydrocarbon solvent | 0 | Excluded by route, zero solvent loss |

The dewaterer leaves about 10% water by wet crumb mass [A] §7.2.1.
With zero residual bale moisture, dryer exhaust water is *calculated* as
1,000 × 0.10 / 0.90 ≈ 111.111 kg. This leaves 5,000 − 111.111 = 4,888.889 kg
of water for aqueous treatment.

**ASSUMED** lumped outlets send all lost monomer to vent control and all
remaining non-product residues, including entrained solids, to aqueous treatment.
Treat initiator and modifier residues
as aqueous equivalents pending data on chain ends. Wrapper enters and leaves
unchanged (**OPEN** mass). Indirect utility circuits cancel.

- *Calculated* fresh input = 936.312 + 5,000 + 203.32 = **6,139.632 kg**.
- *Calculated* effluent = 4,888.889 water + (203.32 − 54 − 10) residues = 5,028.209 kg.
- *Calculated* output = 1,000 kg of baled rubber + 111.111 vapour + 0.312 vent + 5,028.209 effluent = **6,139.632 kg**.

## Energy per tonne

[A] Table 7.3 reports 3–8 GJ steam and 1–2 GJ electricity per tonne of product.
The ranges exclude the lowest and highest reported plant values.
Use *calculated* range midpoints of **5.5 GJ steam** for the site including
stripping and dryer air heating, and **1.5 GJ electricity** (417 kWh)
including refrigeration (**ASSUMED** utility allocation). The split between
stripper and dryer and the steam pressure are **OPEN**.

At the 5 °C reaction temperature [B], allow **ASSUMED** 0 °C circulating
coolant. Using homopolymer heats [D] as an **ASSUMED** additive approximation,
reaction cooling is *calculated* as (716.04 × 1.28 + 219.96 × 0.645) MJ
= **1.06 GJ/t**. This thermal load excludes feed chilling and condenser
loads. Do not add it to electrical consumption.

## Library links

| Entry | Relationship |
| --- | --- |
| `styrene-1` | Fresh styrene supply |
| `butadiene-1` / `butadiene-dehydrogenation-1` | Alternative fresh butadiene supplies |
| `polybutadiene-1` | Solution rubber equipment comparison above |
| `high-impact-polystyrene-1` | Rubber-modified polystyrene. Its coverage note explicitly excludes styrene-butadiene block copolymers |
| `lci/open/chemicals-organics-b3.yaml` | `styrene-butadiene-rubber-emulsion` is the current Tier-0 SBR estimate used for compound screening |
| `lci/open/polymers.yaml` | `thermoplastic-elastomer-sbs` represents SBS separately |

## Open points

**Retain P3.** Before promoting the route, verify a single line's grade,
conversion and recycle purity together. Obtain the short-stop and coagulation
recipe, measured additive retention, fines, moisture and monomer partition
between purge, condensate, bale and vent. Reconcile wash recycle and steam
condensate with water intake, then meter refrigeration and drying separately.
The balance cannot predict Mooney viscosity.

Reconcile the `lci/open` Tier-0 SBR estimate with this balance. Its 97% yield
implies about 3% loss of purchased monomer, compared with 0.312 / 936.312
≈ 0.033% here. It assumes 3 kWh/kg (10.8 GJ/t) of steam heat, nearly twice
the 5.5 GJ/t used here. Check the drying load in particular, since the entry
assumes about 2 kg of water per kg of rubber.

## Source register

| Key | Evidence and reuse |
| --- | --- |
| A | European Commission, [Production of Polymers BREF](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf), October 2006, chapter 7, Tables 7.1–7.3 and process description. Commission reuse with acknowledgement under Decision 2011/833/EU, factual inputs only |
| B | US EPA, [Investigation of Selected Potential Environmental Contaminants, Butadiene and its Oligomers](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=910036J7.TXT), printed p. 39, cold formulation and solution route. Public report, no contractor or third-party reuse rights presumed, facts only |
| C | Indian Synthetic Rubber, [Indiapol SBR-1502 data sheet](https://isrpl.co.in/Pdf/Products/Datasheet/SBR-1502.pdf), product specification. Producer copyright, factual targets only |
| D | NOAA CAMEO, CHRIS sheets for [butadiene](https://cameochemicals.noaa.gov/chris/BDI.pdf) and [styrene](https://cameochemicals.noaa.gov/chris/STY.pdf), §9.16 each. US federal publications, numerical facts only, no third-party rights assumed |

Discovery leads from #1155, **not opened** here, are ecoinvent (SBR),
Carbon Minds and USLCI (both SBS). No licensed inventory or encyclopaedia
values were used. All calculations and wording are original.
