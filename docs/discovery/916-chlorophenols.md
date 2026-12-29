# Chlorophenols – 2,4-dichlorophenol for 2,4-D

**Priority P3 · Unreviewed discovery brief · Calculation maturity and review not assessed.**
[Issue #916](https://github.com/ChemE-as-Code/process-library/issues/916) under
[tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID reserved. Deployment of the selected configuration is unverified.

## Route screen

| Route | Demonstrated scale and relevance |
|---|---|
| Direct chlorination of molten phenol | [US4568777A, description, paragraph on industrial dichlorophenol production](https://patents.google.com/patent/US4568777A/en) describes successive substitution through ortho- and para-chlorophenol. [CN106883103B, second preparation example](https://patents.google.com/patent/CN106883103B/en) reports a phosphorus pentachloride catalysed batch with 14 t phenol and 24.251 t collected product. These are chemical stages in one kettle. The translated vessel volume appears inconsistent with the charge. Verify equipment size and sustained throughput separately. |
| Alkaline hydrolysis of 1,2,4-trichlorobenzene | [US2799714A, Example 7 and Table IV](https://patents.google.com/patent/US2799714A/en) reports laboratory pressure-vessel runs with aqueous NaOH and gram-scale dichlorophenol recovery. The total recovered mass does not establish a 2,4-isomer grade. Acid workup adds a salt stream. |
| Catalytic isomerisation | [US4568777A, Example 5 and Table 2](https://patents.google.com/patent/US4568777A/en) demonstrates a two-hour zeolite run at about 6 mL/h. It consumes the target isomer to make a mixture. Reverse enrichment of a reject stream remains unproven here. |

Select **direct chlorination for captive 2,4-D feed**. The second preparation in
[CN106883103B](https://patents.google.com/patent/CN106883103B/en) ties the feed to a
weighed outlet and an external-standard HPLC assay of **99.114 wt% 2,4-dichlorophenol**
after stripping. This is a demonstrated batch composition. A contractual minimum
and buyer acceptance limits remain **OPEN**.

## Battery limits

```text
Phenol melt + chlorine + PCl5
             |
             v
   mono- then dichlorination ---- gas ----+
             |                            |
             v                            v
N2 --> strip dissolved HCl and Cl2 --> water absorber --> aqueous HCl
             |                            |
             v                            v
   isolated technical melt          caustic scrubber <-- NaOH solution
   including residual isomers             |
                                   vent + spent liquor
```

The patent isolates the bulk product by nitrogen stripping and transfer to storage.
Selectivity sets the grade. Stripping leaves the 2,6-isomer in the melt.
There is no separate isomer sale, fractionation or intermediate recycle in this
case. The patent describes acid recovery followed by caustic polishing.
**ASSUMED** both gas sources share treatment. No acid revenue or reuse credit
is taken. Phenolate formation, etherification to the phenoxyalkanoic acid and
production of its salts and esters belong to
[#917](https://github.com/ChemE-as-Code/process-library/issues/917) and are excluded.

## Screening balance per tonne of isolated melt

Multiply the second example's final weight percentages by 10 to obtain kg/t
(*calculated*). Of the 994.54 kg of resolved dichlorophenols, 991.14 kg is
2,4 and 3.40 kg is 2,6, a **99.66 to 0.34** split within that pair.
The remaining 5.46 kg comprises 3.17 kg 2,4,6-trichlorophenol, 0.07 kg
free phenol and 2.22 kg unresolved impurities including mono- and
trichlorophenols. The intermediate ortho/para split is **OPEN**.

**ASSUMED** for a dry organic reaction balance only, represent the unresolved
pool as monochlorophenol, retain every phenol ring and consume one Cl₂ per
ring substitution, releasing one HCl. Ignore catalyst carryover and gas losses.
Using rounded formula masses in kg/kmol, the following are *calculated*.

- Mono, di and tri amounts are 2.22/128.555, 994.54/163.00 and
  3.17/197.445 kmol respectively.
- Phenol feed is their sum times 94.11 plus 0.07 kg unreacted, or **577.42 kg**.
- Substitution equivalents are mono + 2 × di + 3 × tri. Multiplication by
  70.90 gives **869.83 kg Cl₂ consumed**, and by 36.455 gives **447.24 kg HCl**
  before absorption. Inputs equal 1,000 kg melt plus HCl within rounding.

As a check, dividing the example's charges by 24.251 t gives *calculated*
577.30 kg commercial phenol, 0.383 kg catalyst and 305/24.251 kmol chlorine
per tonne (about 892 kg as Cl₂). The excess over stoichiometric consumption
cannot be assigned to the vent from these data. **OPEN** for full closure are
feed impurities, phosphorus residues, chlorine slip, acid recovery, water and
caustic demand, vent composition and chlorinated waste loads.

**OPEN before modelling** — establish downstream limits and analytical methods
for free phenol, positional isomers, higher chlorophenols, chlorinated dioxins
and furans in product and residues. A bulk assay cannot establish trace levels.
See [ATSDR, chapter 5, environmental fate](https://www.ncbi.nlm.nih.gov/books/NBK590733/)
for degradation pathways. No dioxin concentration or formation rate is assigned.

## Library overlap

No library process makes a chlorophenol.

| Record | Relationship |
|---|---|
| `chloronitrobenzenes-1` | Nitrates chlorobenzene to ortho and para nitro products. Neither is a phenol. |
| `ortho-phenylphenol-1` | Makes an unchlorinated biphenyl derivative from cyclohexanone. |
| `chloroacetic-acid-1` | Chlorinates acetic acid. Its product is a potential second feed for #917, outside this boundary. |
| `lci/mappings.yaml` | No chlorophenol mapping found. |
