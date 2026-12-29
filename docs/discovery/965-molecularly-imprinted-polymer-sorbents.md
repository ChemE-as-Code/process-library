# Molecularly imprinted polymer sorbents for chloramphenicol extraction

[Issue #965](https://github.com/ChemE-as-Code/process-library/issues/965) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Keep P3.** Supelco markets the SupelMIP chloramphenicol solid-phase extraction
(SPE) tube 53210-U with a 25 mg bed in a 10 mL large-reservoir cartridge (1).
Commercial scale for this particular polymer and packing line is **OPEN**.
The listing establishes the product geometry and fill, while the published
manufacturing examples below leave its formulation and production rate unknown.

Unreviewed discovery brief. No process ID selected or reserved. Calculation
maturity and review are **not assessed**. Numbers in parentheses refer to the
[sources](#sources). **ASSUMED** identifies screening choices, *calculated*
identifies derived quantities and **OPEN** identifies missing evidence.

## What has been demonstrated?

| Route or product | Demonstrated scale | Evidence and limits |
|---|---|---|
| Packed separation media | Commercial products | Lowdon et al. (2) describe early separation sales and the suitability of bulk particles for columns. The listing (1) gives no batch size or synthesis route. |
| Bulk imprinting followed by milling | Bench, 100 mL flask | Patent paragraph 0180 (3) reports a hard polymer after 24 h under 365 nm light on ice following an argon purge. Hand grinding gave 25–50 µm particles. The template was cholic acid, so this example supports the operations only. |
| Precipitation imprinting for chloramphenicol | Bench, 500 mg portion for subsequent treatment | Zhao et al. (4) used chloramphenicol itself, a different functional monomer and acetonitrile, with additional surface chemistry. The portion treated gives no isolated batch yield or evidence of supply to Supelco. |

No pilot run linking either route to this cartridge was identified. For the
bulk example, the authors refluxed powder in tetrahydrofuran (THF) for
30 minutes, then washed and filtered four times with ethanol/THF (75:25)
and dried overnight (3). This documents an extraction sequence. The fraction
removed, mass isolated for reuse and residual template are each **OPEN**.
Analytical recovery from samples cannot establish any of these quantities.

## Boundary and functional units

Screen bulk polymerisation (**ASSUMED**) because (3) follows the material from
charge to dry powder. Purchase functional monomer, cross-linker, initiator,
template, porogen, purge gas, wash solvents and cartridge parts. Include
mixing, degassing, curing, grinding, sieving to 25–50 µm (**ASSUMED** transfer
of the patent size range), solvent extraction, filtration, drying and packing.
Send rejects, spent liquor and dryer vapour out separately. Exclude feed and
hardware manufacture, external solvent regeneration, sample preparation and
analytical performance.

Use **1 kg dry accepted sorbent** and **one filled cartridge**. At nominal fill
and zero packing loss (**ASSUMED**), 1,000,000 mg / 25 mg = *40,000 cartridges*
per kg (*calculated*). Multiply each per-kg flow by 0.000025 for one unit
and add one body and its frits. Hardware mass, packing losses and reject rate
are **OPEN**. Reservoir volume does not set bed volume.

## Screening balance

Use the bulk example as a **proxy for material demand only**. The cholic acid
charge below would produce a different imprint. The commercial template,
its molar loading and the suitability of this network for chloramphenicol
remain **OPEN**.

For transparent arithmetic take both liquid monomer densities as 1 g/mL
(**ASSUMED** rounded basis), complete monomer conversion, no retained
initiator mass and no drying loss of polymer (**ASSUMED**). Let y be the
dry polymer fraction accepted after sieving (**OPEN**). A 10.9 g network
charge then requires *1000/(10.9 y)* flask equivalents per kg (*calculated*).
The illustration at y = 0.50 is an **ASSUMED** sensitivity case, with no
recycle of rejected sizes.

| Material | Flask basis (3) or screening rule | Per kg accepted at y = 0.50 (*calculated*) |
|---|---|---|
| Methacrylic acid | 1.4 mL | 0.257 kg |
| Ethylene glycol dimethacrylate (EGDMA) | 9.5 mL | 1.743 kg |
| Template | 2 g cholic acid | 0.367 kg |
| Azobisisobutyronitrile (AIBN) | 0.2 g | 0.0367 kg |
| THF porogen | 12 mL | 2.202 L |
| Extraction and washes | R L reflux charge and W L per wash per kg, both **OPEN**, equal fresh washes **ASSUMED** | R + 4W L |
| Dry size rejects | (1 − y)/y | 1.000 kg |

The functional monomer to cross-linker ratio is *1:6.79 by volume* and
template loading is *0.183 kg/kg network* (*calculated*). At y = 1 the
flask-derived inputs halve. Wash demand per accepted kg need not follow
that change because classification precedes extraction.

**Solvent demand dominates the uncertainty.** Reading the wash ratio by
volume (**ASSUMED**), gross THF is *2.202 + R + W* L and ethanol *3W* L
per kg (*calculated*). Washing alone exceeds porogen volume when W exceeds
*0.551 L* per contact. Neither the actual dominant flow nor net makeup
can be established from the wash count.

**Closure.** Assume uniform template distribution before sieving, complete
removal from accepted solids and zero reuse (**ASSUMED**). Half the template
leaves with rejects and half in liquor (*0.1835 kg each*, rounded). Count
all initiator-derived mass in combined waste and gas. Let S be total solvent
mass and G purge mass in kg per kg, both **OPEN**, with all of each leaving
in waste or vents. Excluding hardware on both sides, the *calculated*
residual in kg per kg using the rounded flows is

```text
(2.000 + 0.367 + 0.0367 + S + G)
− (1.000 product + 1.000 rejected network + 0.367 template
   + 0.0367 initiator-derived material + S + G) = 0
```

Closure follows from the assumed partitions. It gives no measured yield.

## Overlap with the library

| Library records | Relevance |
|---|---|
| `activated-carbon-1`, `activated-alumina-1` | Other sorbents with different pore formation chemistry. |
| `pmma-1`, `polyacrylic-acid-1` | Radical polymerisation analogues. Neither establishes imprinting or particle yield. |
| `divinylbenzene-1` | Possible alternative cross-linker requiring a separate formulation. |
| `methyl-methacrylate-1` | Produces the methyl ester. The proxy needs methacrylic acid. |
| `aibn-1`, `thf-1`, `ethanol-1` | Candidate initiator and solvent supplies, grades **OPEN**. |
| No dedicated producer identified | Methacrylic acid, EGDMA, cholic acid, chloramphenicol, cartridge bodies and frits. `asu-1` vents argon. The actual template supply depends on disclosure. |

## Evidence needed to raise priority

- Obtain a formulation and batch record tied to 53210-U, including conversion,
  size distribution, saleable mass after sieving and packing rejects across lots.
- Identify the template or surrogate and review its toxicity before specifying
  containment and disposal. Assay rejects, wash fractions and dry solids,
  then measure reusable template isolated from liquor separately.
- Measure solvent charge and recovery by component, drying losses and impurity
  buildup on recycle. Set release limits for residual solvent and template
  leaching and verify them on packed lots.

## Sources

1. Supelco, [53210-U product listing](https://www.sigmaaldrich.com/US/en/product/supelco/53210u), bed weight and tube format.
2. Lowdon et al. (2020), [review of MIP commercialisation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7525251/), discussion of separation products.
3. Mipsalus, [US 8287908 B2](https://patents.google.com/patent/US8287908B2/en), description paragraphs 0176 and 0180, extraction purpose and first cholic acid preparation.
4. Zhao et al. (2019), [restricted-access chloramphenicol polymers](https://doi.org/10.1155/2019/7930102), preparation and surface treatment.
