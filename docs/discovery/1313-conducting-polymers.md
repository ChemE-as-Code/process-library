# Conducting polymers — polyaniline hydrochloride powder

[Issue #1313](https://github.com/ChemE-as-Code/process-library/issues/1313) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3

**Proposed brief, unreviewed.** Discovery priority pending qualification. Deployment
of this route is unverified. No process ID is reserved or calculation maturity assessed.

## Product and evidence

Select **dry, acid-doped polyaniline (PANI) in the emeraldine hydrochloride form**
for sale as a conductive additive. Stop at isolated powder before compounding,
dispersion or pressing. The main scale question is washing. The laboratory method
uses about **141 L each of acid solution and acetone per kg of powder**.

- [DakenChem](https://www.dakenchem.com/polyaniline-formula-and-properties/)
  identifies the hydrochloride in its supplier overview. [Aldrich 428329](https://www.sigmaaldrich.com/US/en/product/aldrich/428329)
  establishes a market for conductive emeraldine salt powder for blends, but uses
  an organic sulfonic acid. **OPEN** — obtain a hydrochloride powder sales specification
  and evidence linking a producer to the selected process.
- [Stejskal and Gilbert, IUPAC technical report (2002), experimental section and Table 3](https://publications.iupac.org/publications/pac/2002/pdf/7405x0857.pdf)
  give a reproducible laboratory route. Standard preparations averaged 4.37 S/cm
  on pressed pellets across 59 samples. This is a comparison point for qualification,
  with no guaranteed minimum for loose powder.
- The [issue's encyclopedia notes](https://github.com/ChemE-as-Code/process-library/issues/1313)
  point to [Ullmann, original edition, §5.8](https://doi.org/10.1002/14356007.a21_429)
  for aniline oxidation. [Kirk-Othmer](https://doi.org/10.1002/0471238961)
  supplies the topic title *Conducting Polymers* only. Chapter edition, DOI and
  sections remain **OPEN** for Kirk-Othmer. Neither encyclopedia supplies design values here.

## Batch boundary and gross purchases

Buy the monomer as aniline hydrochloride and the oxidant as ammonium
peroxydisulfate. Make separate aqueous solutions with distilled water, equilibrate
at room temperature, mix briefly and allow oxidative polymerisation to proceed
without further stirring. Filter the precipitate the next day. Wash first with
aqueous HCl to remove soluble residues and maintain protonation with chloride
counterions, then with acetone to extract oligomers. Air dry and finish under
vacuum at 60 °C. Omit alkaline conversion to the poorly conducting free base.

**Basis — 1 kg of powder as dried**, including retained dopant and any residual
moisture. The [IUPAC report](https://publications.iupac.org/publications/pac/2002/pdf/7405x0857.pdf)
(Fig. 2, standard preparation, Table 3 and polymerization yield discussion)
gives 0.840 g theoretical salt per gram of monomer salt and a mean isolated
yield of 97.9% in 12 determinations. Thus 2.59 × 0.840 × 0.979 = 2.130 g
per preparation, or 469.5 preparation equivalents per kg using unrounded mass.

| Input or operation | Calculation per kg of dried salt |
| --- | --- |
| Aniline hydrochloride | 2.59 g × 469.5 = 1.216 kg |
| Ammonium peroxydisulfate | 5.71 g × 469.5 = 2.681 kg (25/20 = 1.25 mol per mol monomer) |
| Aqueous reaction solutions | 2 × 0.050 L × 469.5 = 46.95 L including solutes |
| Hydrochloric acid wash | 3 × 0.100 L × 469.5 = 140.85 L at 0.2 mol/L, carrying 28.17 mol HCl |
| Acetone wash | 3 × 0.100 L × 469.5 = 140.85 L |

The acid charge does not measure doping. Table 5 gives 0.111 kg elemental
chlorine and 0.010 kg sulfur per kg of standard powder (11.1% and 1.0% by mass).
Sulfate can share the counterion role and some chlorine can be covalently bound.
**OPEN** — ionic dopant fraction, moisture, residual solvent and polymer-only solids.

## Outlets and scale gaps

**ASSUMED** once-through accounting with segregated wash collections and no
recovery credit. No saleable co-product is identified.

- Route acidic mother liquor and aqueous washes to treatment. Expect ammonium
  sulfate, sulfuric acid, chloride, residual aniline species and possible remaining
  oxidant (IUPAC Fig. 2 and washing discussion). No isolated salt is credited.
- Collect spent acetone with displaced water and soluble organics for solvent
  treatment. Account for acetone and water vapour from drying and vacuum exhaust,
  and powder losses at discharge. Condensate reuse, vent capture and disposal
  of fines remain **OPEN**.
- **OPEN** — measure cake holdup, filtrate volumes and assays, actual water
  makeup, solvent recovery and purge before closing the balance. The report's
  500 mL trials (Table 2) still leave plant heat removal, mixing, filtration
  rate, drying duty and batch throughput unresolved. Verify conductivity and
  particle size after any reduction in wash volume before scaling the recipe.
