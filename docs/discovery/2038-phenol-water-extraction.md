# Phenol recovery from wastewater by extraction with MIBK

Discovery brief for [#2038](https://github.com/ChemE-as-Code/process-library/issues/2038), under #306 and #174. P3 candidate `phenol-water-extraction`, review pending. No process ID, tier or maturity is claimed.

**Proposed reference:** coal-gasification quench condensate with 15,800 ppm phenol, extracted countercurrently with methyl isobutyl ketone (MIBK). The extract is distilled to crude phenol and recycled solvent, and a vacuum steam stripper recovers the MIBK dissolved in the raffinate.

Numbers in brackets refer to the source register. **ASSUMED** marks an estimate, *calculated* marks our own arithmetic, and **OPEN** marks a value without a usable source. For liquid streams, ppm and percentage compositions are by mass. Airborne exposure limits are by volume and are written ppmv. K is the mass fraction of a solute in the organic phase divided by that in the aqueous phase.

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
| Vapour pressure over water plus solvent, 40 °C | 12.5 kPa | 7.4 + 37.2 = 45 kPa, an upper bound (plain sum) | *Calculated* (7); MIBK shown under the checks |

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

Every input below carries its source number or is marked **ASSUMED**. Flows are those of one train (1, Table 5).

### Stage count

Source 1 gives flows but does not state the number of stages behind its design.

**Equilibrium inputs.** The K values are read by linear interpolation at round phenol contents from the measured tie lines in (1, Tables D-1 and D-2). The 45 °C row is 0.25 × K(30 °C) + 0.75 × K(50 °C).

| Phenol in organic phase | 5% | 10% | 15% | 20% |
| --- | --- | --- | --- | --- |
| K at 30 °C | 128.8 | 89.8 | 71.5 | 60.8 |
| K at 50 °C | 71.9 | 52.6 | 43.1 | 37.0 |
| **K at 45 °C** | 86.1 | 61.9 | 50.2 | 43.0 |

Source 1 (p. 135) considers its highest 50 °C point inaccurate and replaces it with 20.00% phenol in the organic phase against 0.54% in the water. The table uses that replacement.

**ASSUMED:** linear interpolation in temperature and loading, K constant below 5% and above 20%, phenol-free entering MIBK, constant carrier flows, and dissolved MIBK left out of the aqueous phenol fraction. The water carrier is 113,400 kg/h. The organic carrier is 6,972 kg/h MIBK + 373 kg/h water = 7,345 kg/h, the phenol-free extract.

**Equations**, counting stages from the raffinate end, with a and o the phenol flows leaving a stage in water and solvent (kg/h):

- a₁ = (1 − 0.999) × 1,826 = 1.826, from the 99.9% recovery (1, p. 37)
- x = a / (113,400 + a)
- w = K(w) × x, solved by iteration
- o = 7,345 × w / (1 − w)
- a for the next stage = 1.826 + o. Stop when it reaches the feed, 1,826.

| Stage | a, kg/h | x | K | w | o, kg/h | Next a, kg/h |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.8 | 0.0016% | 86.1 | 0.14% | 10.2 | 12.0 |
| 2 | 12.0 | 0.0106% | 86.1 | 0.91% | 67.7 | 69.5 |
| 3 | 69.5 | 0.0612% | 85.1 | 5.21% | 403.7 | 405.6 |
| 4 | 405.6 | 0.3564% | 47.5 | 16.91% | 1,494.7 | 1,496.6 |
| 5 | 1,496.6 | 1.3025% | 43.0 | 56.0% | 9,352 | 9,354 |

The fifth step overshoots the feed, so only a fraction of it is needed: (1,826 − 1,496.6) / (9,354 − 1,496.6) = 0.04. That step lies far outside the measured loadings, but it adds only this 0.04.

- **Result:** 4.04 theoretical stages at 45 °C. The same steps give 3.15 with the 30 °C row and 4.44 with the 50 °C row.
- **Real stages:** 4.04 / 0.85 = 4.75, so **five**, using the 85% efficiency premise of (1, p. 37).
- **At pH 9 (ASSUMED case):** the un-ionised fraction is 1 / (1 + 10^(9 − 9.98)) = 0.905, from equation 1 and the pKa in Table 1 of (2). Multiplying every K by 0.905 gives 4.21 stages, so pH matters little for phenol itself.

### Minimum solvent

The design extract holds 1,824 / (1,824 + 6,972 + 373) = 19.9% phenol. It is in equilibrium with water at 0.199 / 61.0 = 0.33% phenol (30 °C) to 0.199 / 37.1 = 0.54% (50 °C), far below the 1.58% feed. The design is therefore not close to a pinch at the feed end. The pinch itself lies beyond the measured tie lines, so no minimum is quoted for the reference feed.

For the weaker feeds, the pinch extract w comes from interpolating between two 50 °C tie lines. The retained solvent is x × (1 − w) / w per kg of feed:

- 5,300 ppm: w = 0.1412 + (0.0053 − 0.0032) / (0.0054 − 0.0032) × (0.2000 − 0.1412) = 0.197. Retained solvent is 0.0053 × 0.803 / 0.197 = 0.022 kg/kg.
- 1,500 ppm: w = 0.0483 + (0.0015 − 0.0007) / (0.0018 − 0.0007) × (0.0957 − 0.0483) = 0.083. Retained solvent is 0.0015 × 0.917 / 0.083 = 0.017 kg/kg.
- Both need about 0.0145 kg/kg more to saturate the raffinate, the MIBK solubility at 50 °C in (1, Table D-2). At coke-oven strength that is 0.0145 / (0.0145 + 0.017) = 46% of the minimum solvent.

### Dihydric and trihydric phenols

The Kremser equation gives the fraction extracted in N equal stages with solute-free solvent:

- R = (E^(N+1) − E) / (E^(N+1) − 1), with E = K × α × 7,345 / 113,400 = 0.0648 × K × α
- α = 1 / (1 + 10^(pH − pKa)) is the un-ionised fraction. At low pH, α = 1.

**ASSUMED:** N = 4 (rounded from the stage count), constant K and flows, each solute independent of the phenol, and K at 25 °C or 30 °C applied to an extraction at 45 °C. The last point probably flatters the result, because K for phenol falls with temperature. K and pKa come from (2, Table 1), except the second catechol row. pH 9 is an **ASSUMED** case inside the 8 to 9.8 range of (2, Introduction).

| Solute | K | pKa | E, low pH | R, low pH | α, pH 9 | E, pH 9 | R, pH 9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Catechol | 18.7 | 9.48 | 1.21 | 87% | 0.751 | 0.910 | 76% |
| Catechol, K from (5) | 14.2 | 9.48 | 0.920 | 77% | 0.751 | 0.691 | 63% |
| Resorcinol | 17.9 | 9.47 | 1.16 | 85% | 0.747 | 0.866 | 74% |
| Hydroquinone | 9.92 | 10.1 | 0.643 | 60% | 0.926 | 0.595 | 56% |
| Phloroglucinol | 3.92 | 8.44 | 0.254 | 25% | 0.216 | 0.055 | 5% |

Worked example, catechol at low pH: E = 0.0648 × 18.7 = 1.21, E⁵ = 2.61, and R = (2.61 − 1.21) / (2.61 − 1) = 0.87.

The K of 14.2 is the median of the 14 catechol tie lines at 30 °C in (5), each taken as organic over aqueous mass fraction. They run from 7.5 to 16.5, and the two lowest belong to dilute points.

### Heat balance of the stripper

Flows and temperatures are from (1, Table 5). Water enthalpies are from (7) and the MIBK latent heat from (13). **ASSUMED:** the feed has the enthalpy of water, the overhead leaves at 40 °C, and heat losses, the sensible heat of MIBK and the reheating of decanter water are ignored.

| Item | Arithmetic | MW |
| --- | --- | --- |
| Heat released by the feed, 70 to 58 °C | 115,226 kg/h × (293.07 − 242.81) kJ/kg / 3.6×10⁶ | **1.61** |
| Heating the water, 45 to 51 °C | 113,400 × (213.52 − 188.43) / 3.6×10⁶ | 0.79 |
| Vaporising overhead water | 1,019 × 2,406.0 / 3.6×10⁶ | 0.68 |
| Vaporising overhead MIBK | 1,731 × 396.6 / 3.6×10⁶ | 0.19 |
| Total demand | 0.79 + 0.68 + 0.19 | **1.66** |

The demand exceeds the supply by 3%, which is within the accuracy of these assumptions. This supports the claim that waste heat can drive the stripper. A feed that arrives cold loses this advantage.

The MIBK value is interpolated from 40.1 kJ/mol at 308 K and 39.0 kJ/mol at 323 K (13): 40.1 − 1.1 × (313.15 − 308) / 15 = 39.72 kJ/mol, divided by 100.161 g/mol (`chemicals/chemicals.yaml`).

### Solvent distillation and loss

- **Distillation.** Evaporating the extract's MIBK and water once takes (6,972 × 344.3 + 373 × 2,256.5) / 1,824 = 1,778 MJ, or **1.78 GJ/t phenol**. The latent heats are 34.49 kJ/mol for MIBK at 389.4 K (13) and 2,256.5 kJ/kg for water at 100 °C (7). Reflux, sensible heat and heat recovery are excluded, so this is not a reboiler duty.
- **Loss.** The 2 kg/h MIBK in the treated water (1, Table 5) is 2 / 1.824 = 1.1 kg/t phenol. Losses to vents, the vacuum system and the crude phenol are **OPEN**, so this is a lower bound.

### Where the sources disagree with the design

1. **Dihydric phenols.** Source 2 uses K × S/W of about 1.4 as its criterion for effective removal and derives a solvent ratio S/W of 0.14 for dihydric phenols. The design in (1) runs at 8,647 / 115,226 = 0.075. The Kremser table shows the effect: the design suits phenol, not full polyhydric removal. The abstract of (4) favours one part MIBK to five of water (0.2, mass or volume basis not stated) for a phenol and resorcinol feed.
2. **Catechol data.** The median K of 14.2 at 30 °C from (5) is below the 18.7 at 25 °C in (2). It lowers the calculated catechol removal from 87% to 77%.
3. **Condenser pressure.** Source 1 (p. 31) equates 40 °C condensation with 9.56 kPa(a). **ASSUMED** ideal vapour and each solvent-rich or water-rich liquid following Raoult's law for its main component, the pressure over both liquids is 0.997 × P(water) + 0.896 × P(MIBK). The mole fractions follow from the mutual solubilities at 30 °C (1, Table D-1). With vapour pressures from (7) this gives 0.997 × 7.385 + 0.896 × 5.778 = **12.5 kPa** at 40 °C, and 0.997 × 5.629 + 0.896 × 4.492 = 9.6 kPa at 35 °C. So 9.56 kPa needs condensation at about 35 °C. The final choice of 12.61 kPa(a) agrees with our value. Use it, not 9.56 kPa.
4. **Capacity.** Source 1 gives 227,000 kg/h on p. 37 and 115,290 kg/h under Tables 3 and 4, for the same gas output. Table 5 is stated to be one of two 50% trains. This brief uses the single-train balance only and quotes no specific cost.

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

**Not assessed.** US workplace limits for vapour in air (8-hour averages) are 5 ppmv phenol with a skin notation, 100 ppmv MIBK and 500 ppmv DIPE (11). Table Z-1, footnote (a), defines these as parts per million by volume at 25 °C and 760 torr. Spent MIBK and the still bottoms from recovering it can fall under US hazardous-waste code F003 (12); whether that covers this crude or its residue is **OPEN**. Flammable vapour in the vacuum system, air ingress, peroxide formation in DIPE and skin contact with phenol need a hazard review before any design.

## Source register

| No. | Source | Read | Licence and use |
| --- | --- | --- | --- |
| 1 | Burns, *Energy Reduction in Phenol Recovery Systems*, LBL-9176, 1979. [OSTI record](https://www.osti.gov/biblio/5524176), [eScholarship](https://escholarship.org/uc/item/775466m4) | Main text pp. 1-42, Tables 3-5, Appendices D and E, Figures 4 and 5, from an archived copy of the eScholarship scan | US DOE contract report (W-7405-ENG-48). No open licence is printed on it. Facts only |
| 2 | Greminger et al., *Solvent Extraction of Phenols from Water*, LBL-10480, 1980. [OSTI 5522888](https://www.osti.gov/biblio/5522888) | In full | As above |
| 3 | Mohr, Senetar and King, *Characterization of GFETC Coal-Gasification Condensate Waters*, LBL-16160, 1983. [eScholarship](https://escholarship.org/uc/item/0495447j) | In full | US DOE contract report (DE-AC03-76SF00098). Facts only |
| 4 | Medzadourian et al., *Solvent Extraction for Treating Phenolic Wastewater*, ORNL/MIT-363, 1983. [OSTI 5953987](https://www.osti.gov/biblio/5953987) | Abstract only; OSTI offers no full text | US DOE contract report. Facts only |
| 5 | Montesantos et al., J. Chem. Eng. Data 63 (2018) 712-722. [DOI](https://doi.org/10.1021/acs.jced.7b00887), [ThermoML](https://trc.nist.gov/ThermoML/10.1021/acs.jced.7b00887.json) | NIST ThermoML data file, water + 1,2-benzenediol + MIBK set; article not read | NIST open data |
| 6 | Wu et al., J. Chem. Eng. Data 65 (2020) 5210-5217. [DOI](https://doi.org/10.1021/acs.jced.0c00354), [ThermoML](https://trc.nist.gov/ThermoML/10.1021/acs.jced.0c00354.json) | NIST ThermoML data file, DIPE + water set; article not read | NIST open data |
| 7 | Python packages `thermo` 0.6.1 and `chemicals` 1.5.2. **Water:** `chemicals.iapws`, functions `iapws95_Psat` and `iapws95_properties`; underlying work: the IAPWS-95 formulation, [Wagner and Pruß, J. Phys. Chem. Ref. Data 31 (2002) 387](https://doi.org/10.1063/1.1461829). **MIBK and DIPE vapour pressure:** `thermo` `VaporPressure`, method `WAGNER_MCGARRY`; underlying work: [McGarry, Ind. Eng. Chem. Process Des. Dev. 22 (1983) 313-322](https://doi.org/10.1021/i200021a023) | Packages run for this brief; neither underlying work was read. Values used: water 5.629 kPa (35 °C) and 7.385 kPa (40 °C), saturated-liquid enthalpies at 45, 51, 58 and 70 °C, latent heats at 40 and 100 °C; MIBK 4.492 and 5.778 kPa (35 and 40 °C); DIPE 37.25 kPa (40 °C) | Open-source package queried (code MIT); single values, facts only, under [ADR 0037](../adr/0037-package-property-values-are-single-facts.md). The methods were set explicitly, so no value comes from Perry's or DIPPR |
| 8 | [Commission Implementing Decision 2012/135/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012D0135), iron and steel BAT conclusions | BAT 55 and 56 | EUR-Lex reuse terms |
| 9 | [40 CFR 414.91](https://www.ecfr.gov/current/title-40/section-414.91) | Phenol row of the table | US federal regulation, public domain |
| 10 | Aneja, [US 4,374,283](https://patents.google.com/patent/US4374283A/en), 1983 | In full | US patent; facts only |
| 11 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) | Table Z-1, with footnote (a) for the volume basis | US federal regulation, public domain |
| 12 | [40 CFR 261.31](https://www.ecfr.gov/current/title-40/section-261.31) | F003 entry | US federal regulation, public domain |
| 13 | [NIST Chemistry WebBook, SRD 69, MIBK](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108101&Units=SI&Mask=4). It attributes the 308 K and 323 K values to Svoboda, Kubes et al. (1992) and the 389.4 K value to Majer and Svoboda (1985) | Enthalpy of vaporization table; the underlying works were not read | Free to read, US Department of Commerce copyright; three single values, facts only |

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
