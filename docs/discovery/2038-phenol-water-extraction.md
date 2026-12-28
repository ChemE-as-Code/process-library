# Phenol recovery from wastewater by extraction with MIBK

Discovery brief for [#2038](https://github.com/ChemE-as-Code/process-library/issues/2038), under #306 and #174. P3 candidate `phenol-water-extraction`, review pending. No process ID, tier or maturity is claimed.

**Proposed reference:** coal-gasification quench condensate with 15,800 ppm phenol, extracted countercurrently with methyl isobutyl ketone (MIBK). The extract is distilled to crude phenol and recycled solvent, and a vacuum steam stripper recovers the MIBK dissolved in the raffinate.

Numbers in brackets refer to the source register. **ASSUMED** marks an estimate, *calculated* marks our own arithmetic, and **OPEN** marks a value without a usable source. ppm and percentages are by mass. K is the mass fraction of a solute in the organic phase divided by that in the aqueous phase.

## Reference wastewater

| Candidate feed | Phenol | Other solutes | Decision |
| --- | --- | --- | --- |
| Gasification quench condensate, recycle design (1, pp. 36-37) | 15,800 ppm | Ammonia and CO2 (1, p. 14), polyhydric phenols (2, Introduction) | **Reference**: the only feed found with a complete published stream table |
| Gasification condensate, usual level (1, p. 36) | About 5,300 ppm phenols | As above | Sensitivity case |
| Measured slagging-gasifier condensate, four runs (3, Table 1) | 3,450-7,250 mg/L, plus 2,140-3,750 mg/L C1-phenols | Catechol 2-990 mg/L | Impurity data for the sensitivity case |
| Coke-oven wastewater (1, p. 37) | 1,500 ppm | Not read | Sensitivity case |
| Phenol-plant brine, `processes/acetone-1` stream S16 | 1.5 wt% | 11.2 wt% Na2SO4, 1 wt% acetone | Rejected as reference: 1.3 t/h, and the salt and acetone need their own equilibrium data |

The 15,800 ppm figure is a design premise. Source 1 bases it on preliminary pilot data for a gasifier that reuses its condensate, and it is two to five times the phenol measured in (3). A person must accept it, or choose the 5,300 ppm case, before modelling starts.

## Route decision

| Route | Use here | Reason |
| --- | --- | --- |
| MIBK extraction, vacuum steam stripping of the raffinate (1, 2) | **Reference** | High K for phenol and usable K for dihydric phenols; waste heat in the feed can drive the stripper |
| MIBK extraction, atmospheric steam stripping (Chem-Pro type; 1, pp. 10-11) | Variant | Simpler, but steam is 33.6% of gross operating cost against 13.9% for the reference (1, Table 4) |
| Diisopropyl ether (DIPE) extraction (Phenosolvan type; 1, pp. 8-10) | Comparison case | Industrial precedent and lower solubility in water, but weak on dihydric phenols |
| MIBK extraction, hexane extraction of the raffinate (4) | Variant | Adds a second solvent and its recovery; only the abstract was available |
| Steam stripping of phenol | Rejected | Phenol and water form an azeotrope at 9.2% phenol (2, Introduction) |
| Adsorption | Rejected at this concentration | (1, p. 11) reports it as the least economical option in one DOE comparison; it may suit very dilute water |
| Biological treatment alone | Downstream step | Destroys the phenol, and needs precautions above 50 ppm (1, p. 7) |
| Wet oxidation | Not selected | It destroys the phenol, so it does not meet the recovery purpose. No source was read, so cost and energy are **OPEN** |

### MIBK against DIPE

| Property | MIBK | DIPE | Source |
| --- | --- | --- | --- |
| K, phenol | About 100 (30 °C) | 36.5 (25 °C) | 2, Table 1 |
| K, catechol, 25 °C | 18.7 | 4.86 | 2, Table 1 |
| K, resorcinol, 25 °C | 17.9 | 2.06 | 2, Table 1 |
| K, hydroquinone, 25 °C | 9.92 | 1.03 | 2, Table 1 |
| Solubility in water | 1.82% (30 °C) | 1.04% (25 °C) | 1, Table D-1; 6 |
| Vapour pressure over water plus solvent, 40 °C | 12.5 kPa | About 45 kPa | *Calculated* (7) |

MIBK wins when the water carries dihydric phenols. With phenol alone the case is weaker, because both solvents extract it well and less DIPE dissolves in the water. DIPE's high vapour pressure forces a higher stripper pressure, which limits the use of waste heat (2, Vacuum Steam Stripping).

## Proposed basis and boundary

| Item | Proposal | Basis |
| --- | --- | --- |
| Functional unit | 1 t of phenolic wastewater treated, with crude phenol as co-product | **ASSUMED**; allocation is **OPEN** (see below) |
| Capacity | One train, 115,226 kg/h of feed (113,400 water and 1,826 phenol) | 1, Table 5 |
| Operating time | 7,884 h/y, giving 14,380 t/y of phenol | 90% on-stream (1, p. 38); *calculated* |
| Feed state | 70 °C, cooled to 45 °C for extraction | 1, Table 5 |
| Feed pH | At most 8 at the extractor | **ASSUMED**: 99% of the phenol is then un-ionised (*calculated* from its pKa). Condensates typically sit at 8 to 9.8 (2, Introduction); how to lower the pH is **OPEN** |
| Solvent | 8,647 kg/h MIBK, 0.075 kg/kg feed | 1, Table 5 |
| Extract | 6,972 MIBK, 1,824 phenol and 373 water, kg/h | 1, Table 5 |
| Raffinate to stripper | 1,675 kg/h MIBK and 2 kg/h phenol | 1, Table 5 |
| Phenol recovery | 99.9% | 1, p. 37 |
| Treated water | About 18 ppm each of phenol and MIBK | *Calculated* from 1, Table 5 (2 kg/h of each) |
| Stripper | 12.61 kPa(a) at the top, feed at 45 °C | 1, p. 33 |
| Stage efficiency | 85%, mixer-settlers | Premise in 1, p. 37, not a measurement |

**Inside:** feed cooling, extractor, solvent distillation, raffinate stripper with condenser and decanter, vacuum system, solvent make-up and vents. Raffinate stripping has to be inside, because the raffinate carries 1,675 of the 8,647 kg/h of MIBK, or 19% of the circulation (*calculated*).

**Outside:** gasifier, tar and oil removal, ammonia and acid-gas stripping, biological treatment of the raffinate, and refining of crude phenol to a sales grade. The crude would also hold cresols and dihydric phenols, so it is **not** equivalent to the phenol of `acetone-1`.

**Discharge.** The treated water is an intermediate stream, not a dischargeable one. The EU level for biologically treated coke-oven wastewater is below 0.5 mg/L phenols (8). The US organic-chemicals rule allows 26 µg/L phenol as a daily maximum and 15 µg/L as a monthly average with end-of-pipe biological treatment (9). Neither rule was written for gasification condensate, and no MIBK limit was found in either; both points are **OPEN**.

**Accounting.** Under [system model §3](../system-model.md#3-wastes-recyclables-and-energy-recovery) the raffinate goes to the wastewater treatment activity. The operation delivers both a treatment service and a material, counted in different units, so it needs a curated allocation rule. No avoided-phenol credit applies in the cut-off build.

## Independent checks (calculated)

**Stage count.** Source 1 gives flows but does not state the number of stages behind its design.

- Method: step from the raffinate end using the tie lines in Tables D-1 and D-2, interpolated linearly to 45 °C. The entering MIBK is phenol-free. The organic carrier is constant at 7,345 kg/h, after 1,675 kg/h MIBK dissolves in the raffinate. K is held at its lowest-loading measured value below that loading.
- Result: about **4.0 theoretical stages** at 45 °C, with 3.2 on the 30 °C data and 4.3 on the 50 °C data. Dividing by 85% gives 4.7, so **five real stages**.
- At pH 9, 90% of the phenol is un-ionised (pKa 9.98, equation 1 of 2). Scaling K by that factor gives 4.2 theoretical stages, so pH matters little for phenol itself.

**Minimum solvent.** The 19.9% phenol extract is in equilibrium with water at 0.33 to 0.48% phenol, far below the 1.58% feed. The design is therefore not close to a pinch at the feed end. The pinch itself lies beyond the measured tie lines, so no minimum is quoted for the reference feed. For the weaker feeds, using the 50 °C data:

- 5,300 ppm: the pinch extract holds at least 19.1% phenol, so the retained solvent is at most 0.0053 × 0.809 / 0.191 = 0.022 kg/kg feed.
- 1,500 ppm: the pinch extract holds 8.3% phenol, so the retained solvent is 0.0015 × 0.917 / 0.083 = 0.017 kg/kg feed.
- Both need about 0.0145 kg/kg more to saturate the raffinate. At coke-oven strength, dissolved MIBK is almost half of the minimum solvent.

**Where the sources disagree with the design:**

1. **Dihydric phenols.** Source 2 uses K × S/W of about 1.4 as its criterion for effective removal and derives a solvent ratio S/W of 0.14 for dihydric phenols. The design in (1) runs at 0.075. With an organic-to-water ratio of 0.065 and four stages, the Kremser equation gives 87% catechol removal at low pH and 76% at pH 9, but only 60% for hydroquinone and 25% for phloroglucinol. The design suits phenol, not full polyhydric removal. The abstract of (4) favours one part MIBK to five of water (0.2, mass or volume basis not stated) for a phenol and resorcinol feed.
2. **Catechol data.** Independent tie lines at 30 °C (5) give K mostly between 11 and 17, below the 18.7 reported at 25 °C in (2). With K = 14.3, catechol removal falls from 87% to 77%.
3. **Condenser pressure.** Source 1 (p. 31) equates 40 °C condensation with 9.56 kPa(a). Vapour pressures from (7), weighted by the mole fractions of the two saturated liquids, give 12.5 kPa at 40 °C, and 9.56 kPa would need about 35 °C. The final choice of 12.61 kPa(a) agrees with our value. Use it, not 9.56 kPa.
4. **Capacity.** Source 1 gives 227,000 kg/h on p. 37 and 115,290 kg/h under Tables 3 and 4, for the same gas output. Table 5 is stated to be one of two 50% trains. This brief uses the single-train balance only and quotes no specific cost.

**Heat balance of the stripper.** Cooling 115,226 kg/h of feed from 70 to 58 °C releases 1.61 MW. Vaporising the overhead (1,019 kg/h water, 1,731 kg/h MIBK) takes 0.87 MW and heating the water from 45 to 51 °C takes 0.79 MW, 1.66 MW in total. The two agree within 4%, which supports the claim that waste heat can drive the stripper. A feed that arrives cold loses this advantage.

**Solvent distillation.** Evaporating the 6,972 kg/h MIBK and 373 kg/h water in the extract once takes **1.78 GJ/t phenol**, using latent heats at the normal boiling points (7). Reflux, sensible heat and heat recovery are excluded, so this is not a reboiler duty.

**Solvent loss.** The 2 kg/h MIBK in the treated water is 1.1 kg/t phenol. Losses to vents, the vacuum system and the crude phenol are **OPEN**, so this is a lower bound.

## Overlap with the library

No entry in `coverage.yaml`, `processes/` or `lci/mappings.yaml` recovers phenol from wastewater, so there is no duplicate.

| Existing work | Relation |
| --- | --- |
| `acetone-1` (coverage entry `cumene-phenol`), #1142 | Makes phenol. Its brine is a possible later feed. `phenol-atlas` in `lci/mappings.yaml` is that product and must not stand in for the crude |
| `bisphenol-a-1` | Its wastewater (S28) is 1.28 t/h with 0.62% phenol, *calculated* from the flowsheet. (10) describes MIBK extraction of process water holding both phenol and bisphenol A |
| `coke-oven-1` | Does not carry phenols (its limitation L-2), so it cannot supply the coke-oven case yet |
| `phosphoric-acid-purified-1` | Uses MIBK as extractant and gives a layout precedent. Its equilibrium does not transfer |
| `acetic-acid-recovery-1`, #1459 | Closest flowsheet pattern: extraction, solvent distillation, raffinate stripping |
| `anaerobic-wastewater-pretreatment-1`, `utility-wwtp`, `wwtp-*` | Biological treatment. Possible destinations for the raffinate, with phenol tolerance to be checked |
| #1350 (MIBK), #1143 (phenolic resins), #823 (separation operations) | Solvent supply, another source of phenolic water, and the parent topic |

`chemicals/chemicals.yaml` already holds MIBK and DIPE. `lci/mappings.yaml` has no MIBK supply entry. The open background has a Tier-0 estimate, `methyl-isobutyl-ketone-acetone` in `lci/open/chemicals-organics-b3.yaml`, which a mapping for the make-up could use until #1350 provides a process.

## Hazards and residues

**Not assessed.** US workplace limits (8-hour averages) are 5 ppm phenol with a skin notation, 100 ppm MIBK and 500 ppm DIPE (11). Spent MIBK and the still bottoms from recovering it can fall under US hazardous-waste code F003 (12); whether that covers this crude or its residue is **OPEN**. Flammable vapour in the vacuum system, air ingress, peroxide formation in DIPE and skin contact with phenol need a hazard review before any design.

## Source register

| No. | Source | Read | Licence and use |
| --- | --- | --- | --- |
| 1 | Burns, *Energy Reduction in Phenol Recovery Systems*, LBL-9176, 1979. [OSTI record](https://www.osti.gov/biblio/5524176), [eScholarship](https://escholarship.org/uc/item/775466m4) | Main text pp. 1-42, Tables 3-5, Appendices D and E, Figures 4 and 5, from an archived copy of the eScholarship scan | US DOE contract report (W-7405-ENG-48). No open licence is printed on it. Facts only |
| 2 | Greminger et al., *Solvent Extraction of Phenols from Water*, LBL-10480, 1980. [OSTI 5522888](https://www.osti.gov/biblio/5522888) | In full | As above |
| 3 | Mohr, Senetar and King, *Characterization of GFETC Coal-Gasification Condensate Waters*, LBL-16160, 1983. [eScholarship](https://escholarship.org/uc/item/0495447j) | In full | US DOE contract report (DE-AC03-76SF00098). Facts only |
| 4 | Medzadourian et al., *Solvent Extraction for Treating Phenolic Wastewater*, ORNL/MIT-363, 1983. [OSTI 5953987](https://www.osti.gov/biblio/5953987) | Abstract only; OSTI offers no full text | US DOE contract report. Facts only |
| 5 | Montesantos et al., J. Chem. Eng. Data 63 (2018) 712-722. [DOI](https://doi.org/10.1021/acs.jced.7b00887), [ThermoML](https://trc.nist.gov/ThermoML/10.1021/acs.jced.7b00887.json) | NIST ThermoML data file, water + 1,2-benzenediol + MIBK set; article not read | NIST open data |
| 6 | Wu et al., J. Chem. Eng. Data 65 (2020) 5210-5217. [DOI](https://doi.org/10.1021/acs.jced.0c00354), [ThermoML](https://trc.nist.gov/ThermoML/10.1021/acs.jced.0c00354.json) | NIST ThermoML data file, DIPE + water set; article not read | NIST open data |
| 7 | Python packages `thermo` 0.6.1 and `chemicals` 1.5.2: vapour pressures, latent heats and water heat capacity | Run for this brief | MIT; single facts under [ADR 0037](../adr/0037-package-property-values-are-single-facts.md) |
| 8 | [Commission Implementing Decision 2012/135/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012D0135), iron and steel BAT conclusions | BAT 55 and 56 | EUR-Lex reuse terms |
| 9 | [40 CFR 414.91](https://www.ecfr.gov/current/title-40/section-414.91) | Phenol row of the table | US federal regulation, public domain |
| 10 | Aneja, [US 4,374,283](https://patents.google.com/patent/US4374283A/en), 1983 | In full | US patent; facts only |
| 11 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) | Table Z-1 | US federal regulation, public domain |
| 12 | [40 CFR 261.31](https://www.ecfr.gov/current/title-40/section-261.31) | F003 entry | US federal regulation, public domain |

**Leads from the issue that supply no numbers here.** [Yang et al. 2007](https://doi.org/10.1016/j.fluid.2007.05.026) and [Chen et al. 2020](https://doi.org/10.1021/acs.jced.0c00398) match their bibliographic records, but the articles were not read, and their ThermoML files hold no phenol tie lines. [Ullmann's Liquid-Liquid Extraction](https://doi.org/10.1002/14356007.b03_06) is a pointer only.

## Open questions

1. Does the reviewer accept the 15,800 ppm premise, or prefer the 5,300 ppm case with measured impurities?
2. What are the ammonia, CO2, cresol and dihydric phenol contents of one real feed, measured on the same sample? This fixes the pH step and the crude phenol assay.
3. Is dihydric removal a target? If so, the solvent ratio must rise above 0.075 and the distillation duty with it.
4. What stage efficiency, emulsion behaviour and solvent loss does an operating plant show? None of the sources read reports plant data for these.
5. What are the reflux, reboiler duty and residual MIBK of the solvent column? Vapour-liquid equilibrium data for MIBK, phenol and water are needed.
6. Which discharge rule and MIBK limit apply at the chosen site, and which biological treatment takes the raffinate?
7. Which allocation rule applies between water treatment and crude phenol?

## Issue checklist

- Overlap check: done above.
- References: sections, access and reuse limits recorded; (4) and the articles named above remain unread in full.
- Feed, product, capacity and boundary: proposed from cited sources, with the listed assumptions.
- Route comparison: done, with reasons.
- Review and acceptance: **pending**, to be done by a person.
