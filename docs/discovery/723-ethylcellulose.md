# Ethylcellulose from alkali cellulose and ethyl chloride

Discovery brief for [#723](https://github.com/ChemE-as-Code/process-library/issues/723) · P3 · Established commercial product · Maturity not assessed.

**Proposed first model:** dissolving pulp is converted to alkali cellulose with 76 wt% caustic soda, etherified under pressure in excess ethyl chloride with a second charge of solid caustic, and precipitated in hot water. The volatiles are flashed off and recovered, and the polymer is washed, dried and milled. The product is standard-ethoxyl ethylcellulose. Candidate name `ethylcellulose-1`; no process ID is reserved.

This is a brief, not a balance. Numbers carry a source, or are marked *calculated* (our arithmetic from sourced values), **ASSUMED** (our choice) or **OPEN** (no open source found). Bracketed numbers refer to the [source register](#source-register). In the 1937 to 1941 patents, "left" and "right" are the columns of the printed page.

## Target product

| Property | Target | Basis |
| --- | --- | --- |
| Ethoxyl content | **48.0–49.5 wt%** of dry polymer, the commercial N type | [1, col. 4, grade table, lines 7–16] |
| Degree of substitution (DS, ethoxyl groups per anhydroglucose unit) | 2.46–2.58 | [1, same table]; *calculated* below as 2.46–2.58 |
| Viscosity class | **10 mPa·s**: 5 wt% solution in toluene and ethanol (80:20 by weight) at 25 °C | Class **ASSUMED**. A commercial 48.4 % ethoxyl product measured 10.2 mPa·s [1, col. 12, lines 22–30]; method [1, col. 9, lines 1–50] |
| Loss on drying, sulfated ash, lead | ≤ 3 %, ≤ 0.4 %, ≤ 2 mg/kg | Food-additive specification, INS 462 [2] |
| Particle size | **OPEN** | Set with the buyer; it decides whether fine milling is needed |

The target sits inside the food-additive window of 44–50 % ethoxyl and at most 2.6 groups per unit [2, assay], and the same ceiling in 21 CFR 172.868(a) [3]. Other grades on sale are K (45.0–47.3 %), T (49.6–51.5 %) and X (50.5–52.5 %) [1, col. 4, grade table]. They change the caustic and ethyl chloride demand, so they are later variants.

Ethoxyl content *w* and DS are linked by the molar masses 162.141 (C6H10O5), 28.054 (C2H4 added per group) and 45.061 g/mol (OC2H5):

- *w* = 45.061 DS / (162.141 + 28.054 DS)
- At 48.0 %: DS = 2.463, unit mass 231.2 g/mol, **0.701 kg cellulose per kg product** (*calculated*, no polymer loss)

Viscosity follows the chain length of the cellulose, not the ethoxyl content. Ageing the warm alkali cellulose lowers it [4, claim 1 and opening description]. The ageing time that gives 10 mPa·s from a given pulp is **OPEN**.

## Route and operating conditions

Main reaction, per hydroxyl group: cellulose–OH + C2H5Cl + NaOH → cellulose–OC2H5 + NaCl + H2O.

Side reactions: C2H5Cl + NaOH → C2H5OH + NaCl, and 2 C2H5Cl + 2 NaOH → (C2H5)2O + 2 NaCl + H2O (*overall equations, ours*). The by-products ethanol and diethyl ether are reported in [5, p. 1 left, lines 37–43].

| Quantity | Value | Source |
| --- | --- | --- |
| Commercial envelope | NaOH ≥ 50 wt%, 90–150 °C, 828–965 kPa (120–140 psi), 6–12 h, nickel-clad reactors | [1, col. 4, lines 25–32]; gauge or absolute not stated |
| Pressure in excess ethyl chloride | 225–250 psig at 110–140 °C, about 1.65–1.83 MPa absolute (*converted*) | [6, p. 1 left, lines 39–42] |
| Steeping | 76.3 wt% NaOH, 88 °C, 4.3 s contact | [5, Example 1, p. 3 right, lines 46–53] |
| Alkali cellulose | 41.7 % NaOH, 14.8 % water, 43.5 % cellulose | [5, Example 1, p. 3 right, lines 55–58] |
| Stage 1 | 120 °C, 1.5 h, to 35 % ethoxyl | [5, p. 3 right, lines 59–66; p. 4 left, lines 1–5] |
| Stage 2 | solid NaOH added after cooling, 120 °C, 6.5 h, to **48.2 %** ethoxyl | [5, p. 3 right, lines 66–75; p. 4 left, lines 5–7] |
| Total NaOH charged | **1.85 kg/kg cellulose** (*calculated*); the patent rounds to 1.9 | [5, Example 1]: (47 × 0.417 + 18.25) / (47 × 0.435) |
| Minimum total NaOH for 48.5–49 % ethoxyl | 1.7 kg/kg cellulose | [5, Table 1, p. 2 right] |
| Ethyl chloride charged | **12.7 kg/kg cellulose** (*calculated*) | [5, Example 1]: 260 / (47 × 0.435) |
| Ethyl chloride consumed, two stages, no diluent | **2.7 kg/kg cellulose** at 48 % ethoxyl | [5, Table 6, p. 5 left] |
| The same, other two-stage runs | 3.09–3.21 kg/kg cellulose at 48.9–49.8 % ethoxyl | [5, Table 4, runs 5–11, p. 4] |
| The same, single stage | 3.1 kg/kg cellulose at 48 % ethoxyl | [5, Table 6] |
| The same, three stages in benzene | 1.80 kg/kg cellulose at 48.5 % ethoxyl, 22 h at 120 °C, 2.1 kg NaOH/kg cellulose | [5, Example 5, p. 5 left, lines 23–55] |

**The two pressure ranges disagree, and the medium probably explains it.** Pure ethyl chloride has a vapour pressure of about 1.6 MPa at 115 °C and 1.7 MPa at 120 °C (*calculated*: straight line in ln p against 1/T between the boiling and critical points in [7, §§ 9.3–9.6]). That matches [6]. The lower range fits a reactor with a less volatile diluent, which [1] mentions as an option. Design the undiluted case for the higher pressure.

**Water drives the losses.** High alkali-to-cellulose and, above all, high water-to-cellulose ratios convert ethyl chloride to ethanol and ether [5, p. 1 left, line 54 to right, line 6]. Hence the strong caustic and the second charge as a solid.

### Etherification efficiency

Efficiency here is the share of the *consumed* ethyl chloride that ends up as ethoxyl groups. The stoichiometric need at 48.0 % is 2.463 × 64.514 / 162.141 = 0.980 kg/kg cellulose.

| Case | Efficiency (*calculated* unless cited) |
| --- | --- |
| Two stages, no diluent (**proposed base**) | 0.980 / 2.7 = **36 %** |
| Two stages, Table 4 run 11 (48.9 %) | 1.007 / 3.13 = 32 % |
| Single stage | 0.980 / 3.1 = 32 % |
| Three stages in benzene (48.5 %) | 0.995 / 1.80 = 55 % |
| Conventional caustic, DS 2.35 | 26 %, stated in [8, Table 1, run 6] |
| 76 % caustic with zinc oxide, DS 2.25–3.0 | 47–58 %, stated in [8, Table 1, runs 1–5] |

Source [5] gives 2 to 3 mol ethyl chloride per ethoxyl group [5, p. 3 left, lines 38–42], or 33–50 %. The base case needs 2.75 mol, inside that range. Source [8] measures efficiency from the caustic consumed [8, col. 2, lines 1–7], so its values are comparable only if each mole of ethyl chloride consumes one mole of caustic, as in the equations above.

The base avoids benzene, a carcinogen, and needs one solvent loop fewer. It pays for this with about 50 % more ethyl chloride per kg product (1.89 against 1.26 kg). Whether toluene, named as an alternative in [1], achieves the benzene result is **OPEN** and is the most valuable variant to test.

## Ethyl chloride per kg product

Base case at 48.0 % ethoxyl, with no polymer or solvent loss:

1. Consumed: 2.7 kg/kg cellulose × 0.7012 kg cellulose/kg product = **1.89 kg/kg**
2. Bound in the product: 0.980 × 0.7012 = 0.69 kg/kg
3. Lost to by-products: 1.89 − 0.69 = **1.21 kg/kg**
4. Charged: 12.7 × 0.70 = 8.9 kg/kg, so about **7.0 kg/kg must be recovered and recycled**

Step 4 combines the charge of Example 1 with the consumption in Table 6 (**ASSUMED** to describe the same operation; both are two-stage, undiluted runs in [5]). The runs in Table 4 would raise the consumption to about 2.2 kg/kg. Purchased make-up is the consumption *plus* vent, purge and wastewater losses, which are **OPEN**. Each 1 % of the recycle that is lost adds 0.07 kg/kg.

Caustic soda: 1.85 × 0.70 = **1.30 kg NaOH charged per kg product**, of which 1.17 kg reacts (1.89 / 64.514 × 39.997). The rest leaves in the wash liquor.

## By-products and effluents

Per kg of dry product, base case. All amounts are *calculated* from the 2.7 kg/kg consumption and the equations above; no source reports measured by-product flows.

| Stream | Quantity | Destination |
| --- | --- | --- |
| Sodium chloride | 1.89 / 64.514 × 58.443 = **1.71 kg** | Dilute brine to wastewater treatment |
| Unreacted caustic soda | about 0.12 kg | Same brine; neutralise. Acid choice **OPEN** |
| Ethanol and diethyl ether | Upper bounds: 0.86 kg if all ethanol, *or* 0.69 kg if all ether. Actual split **OPEN** | First and second condensate; use, sale or fuel **OPEN** |
| Unreacted ethyl chloride | about 7.0 kg | Recycled to the reactor |
| Ethyl chloride vented | **OPEN** | Refrigerated vent condenser, then treatment |
| Precipitation water | about 55 kg, plus 6.1 kg steam (see below) | Brine; reuse **OPEN** |
| Wash water, chemical oxygen demand, polymer fines | **OPEN** | Wastewater treatment, dust collection |

Check at the all-ethanol bound: inputs of 0.701 cellulose, 1.893 ethyl chloride and 1.174 NaOH make 3.77 kg. Outputs of 1.000 product, 1.715 NaCl, 0.192 water and 0.861 ethanol also make 3.77 kg.

## Blocks of the first flowsheet

1. **Alkali cellulose.** Shred or unwind sheeted dissolving pulp, steep, age to the viscosity target, cool. Caustic concentration from 50 wt% to 76 wt% belongs inside the boundary.
2. **Etherification.** Batch, agitated, nickel-clad autoclave, two caustic stages. Exothermic; heat of reaction **OPEN**.
3. **Product isolation.**
    - *Precipitation:* discharge under pressure into a hot water and steam mixture (120 °C, 40 psig), which precipitates the polymer as fine threads [6, p. 1 right, lines 19–29].
    - *Flash:* expand to 5–15 psig; vapour leaves at 105–110 °C [6, p. 1 right, lines 29–35].
    - *Washing:* centrifuge or filter, wash salt out with hot water [6, p. 1 right, lines 44–48].
    - *Finishing:* dry, mill, screen, pack. Dryer type, final moisture and mill duty **OPEN**.
4. **Solvent recovery.**
    - *First condenser*, 75–85 °C: most of the ethanol and water [6, p. 1 right, lines 39–43].
    - *Second condenser:* the remaining ethyl chloride and ether [6, p. 1 right, lines 43–44].
    - *Ethyl chloride column* (**ASSUMED**): boiling points are 285.4 K for ethyl chloride [7, § 9.3], 307.7 K for diethyl ether and 351.5 K for ethanol [9]. Distillation looks feasible, but non-ideal behaviour is unchecked. The ether purge must match its formation, or ether accumulates.
    - *Drying* of the recycle (**ASSUMED**), because water lowers the efficiency.
5. **Effluent and vents.** Neutralise and strip the brine; collect reactor, condenser and dryer vents.

**Isolation demand.** The example uses about 700 US gal of water at 80 °C and 630 lb of steam for 71.3 lb of cellulose, ethoxyl 50.1 % [6, p. 1 right, lines 13–14, 35–39 and 48–52]. With 103.6 lb of product at full yield and water at 0.972 kg/L (**ASSUMED**), that is about 55 kg water and 6.1 kg steam per kg product. That run charged 14 kg ethyl chloride and 2.0 kg NaOH per kg cellulose, close to the base case. Treat it as a 1937 upper case: heat recovery and brine recycle are the first design questions.

**Alternative isolation.** Discharging into hot ethanol keeps the polymer dissolved while solid salt is filtered off [10, p. 1 right, line 41 onwards, and p. 2 left, lines 1–18]. It avoids most of the brine but adds a large ethanol loop. Keep it as a variant.

**Boundary.** Starts at purchased pulp, caustic soda and ethyl chloride; ends at packed powder, recovered by-products, treated wastewater and vent gas. Pulp and ethyl chloride manufacture, formulation and coating are outside.

## Comparison with the library's open estimates

The plan for this brief asks for a comparison with an existing Tier-0 estimate for ethylcellulose in `lci/open/chemicals-organics-b3.yaml`. **That entry does not exist.** On 2026-12-28 this search returned no match in `lci/`, `coverage.yaml`, `chemicals/` or `markets/`:

```sh
git grep -ilE '\bethyl[ -]?cellulose' -- lci coverage.yaml chemicals markets
```

The word boundary excludes methylcellulose and carboxymethylcellulose, which the file does contain. There is therefore nothing for a future `ethylcellulose-1` to replace; it would be the first entry. The nearest relative is `methyl-cellulose-chloromethane` in the same file. It is a different product, so the comparison shows only what copying its method would give:

| Input per kg product | Methylcellulose entry (DS 1.8) | Its method applied to ethylcellulose (48 %) | This brief |
| --- | --- | --- | --- |
| Cellulose | 0.865 kg | 0.701 kg | 0.701 kg |
| Etherifying agent | 0.970 kg chloromethane | 0.687 / 0.50 = 1.37 kg ethyl chloride | **1.89 kg** ethyl chloride |
| NaOH | 0.768 kg | 0.85 kg | **1.30 kg** |
| Reagent efficiency | 50 %, ASSUMED there | 50 % | 36 %, from [5] |
| Steam heat | 4.0 kWh, ASSUMED there | 4.0 kWh | About 3.6 kWh for precipitation steam alone (6.1 kg at 0.59 kWh/kg, **ASSUMED** latent heat); heating the water, recovery and drying are extra |
| Electricity | 0.5 kWh, ASSUMED there | 0.5 kWh | **OPEN** |

A copied estimate would understate ethyl chloride by about a quarter and caustic by about a third. It would also omit the ethanol, ether and solvent recovery.

## Library linkage

Checked on 2026-12-28 with `git grep` for the chemical slugs in `processes/*/process.yaml`, `coverage.yaml` and `lci/open/`.

| Need | Library source | Status |
| --- | --- | --- |
| Ethyl chloride | [`ethyl-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethyl-chloride-1/DESIGN.md) | The only process with `chloroethane` as an output. Design brief without a flowsheet or dataset; it already names #723 as a prospective customer |
| Ethyl chloride, inventory | `chloroethane-ethylene-hydrochlorination` in `lci/open/chemicals-feeds-c1.yaml` | Usable Tier-0 estimate until `ethyl-chloride-1` has a dataset |
| Caustic soda | `chlor-alkali-1` | Exports 50 wt% solution. Concentration to 76 wt% and solid caustic are not covered |
| Dissolving pulp | `pulp-dissolving` in `lci/open/pulp-paper.yaml` | No process makes it; `viscose-staple-1` buys it. The entry is an ASSUMED 1.35 × bleached kraft pulp from `kraft-pulp-1` |
| Ethylcellulose | none | No producer and no registry slug |

Siblings: [carboxymethylcellulose, #719](719-carboxymethylcellulose.md) and [methylcellulose ethers, #720](720-methylcellulose-ethers.md). The alkali cellulose block can be shared. The recovery loop cannot: ethylcellulose at this grade dissolves in organic solvents and its by-products are ethanol and ether.

## Hazards

**Not assessed.** No hazard study was made. Points for one:

- **Ethyl chloride:** flammable gas at ambient conditions, boiling at 12.2 °C, flammable between 3.6 and 12 % in air [7, §§ 4.2, 9.3]. The reactor holds a large inventory at up to about 1.8 MPa.
- **Solvent vapour:** diethyl ether and ethanol in the flash, condensers, centrifuge and dryer. Peroxide formation in stored ether. No open source was collected for limits.
- **Runaway and blocked agitation:** adding solid caustic too late gives a thick gel that cannot be stirred for 1 to 3 hours or more [5, p. 4 right, lines 14–23]. Consequences for heat removal not assessed.
- **Dust:** ethylcellulose and cellulose powders. Explosion data **OPEN**.
- **Caustic:** hot 76 wt% solution and solid handling.
- **Air permits:** the US rule for cellulose products names several cellulose ethers but not ethylcellulose [11, § 63.5610, "Cellulose ether"]. Applicability needs a check by a person.

## Source register

Open sources only, consulted 2026-12-28. Facts and numbers are used in our own form; no table, figure or passage is reproduced.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | [US 6,592,901 B2](https://patents.google.com/patent/US6592901B2/en) (Hercules, 2003) | Cols. 1–6 and 9–12 | Patent note |
| 2 | [FAO/WHO JECFA, Ethyl cellulose, Monographs 13 (2012)](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/monograph13/additive-178-m13.pdf) | Whole specification | FAO copyright; limits cited as facts only |
| 3 | [21 CFR 172.868](https://www.ecfr.gov/current/title-21/section-172.868), 2025-01-01 text | Whole section | US federal regulation, public domain |
| 4 | [US 2,149,310](https://patents.google.com/patent/US2149310A/en) (Dow, 1939) | Machine-read text: opening and claim 1 | Patent note |
| 5 | [US 2,254,249](https://patents.google.com/patent/US2254249A/en) (Dow, 1941) | Pages 1–5, on the scan | Patent note |
| 6 | [US 2,073,002](https://patents.google.com/patent/US2073002A/en) (Dow, 1937) | Page 1 on the scan, rest as text | Patent note |
| 7 | [US Coast Guard CHRIS sheet ECL, ethyl chloride](https://cameochemicals.noaa.gov/chris/ECL.pdf), via NOAA | Whole sheet | US government work; values cited as facts |
| 8 | [US 2,806,025](https://patents.google.com/patent/US2806025A/en) (Hercules, 1957) | Cols. 1–2 on the scan, rest as text | Patent note |
| 9 | NIST Chemistry WebBook, SRD 69: [diethyl ether](https://webbook.nist.gov/cgi/cbook.cgi?ID=C60297&Mask=4), [ethanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Mask=4) | Averaged boiling points | NIST Standard Reference Data, copyright reserved; single facts only |
| 10 | [US 2,121,732](https://patents.google.com/patent/US2121732A/en) (Dow, 1938) | Both pages, on the scan | Patent note |
| 11 | [40 CFR 63 subpart UUUU](https://www.ecfr.gov/current/title-40/part-63/subpart-UUUU), 2025-01-01 text | Definitions, § 63.5610 | US federal regulation, public domain |

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. This is no freedom-to-operate statement.

Scope pointers from the issue, **not accessed**, no value taken: [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0305121213011005.a01), [Ullmann's chapter](https://doi.org/10.1002/14356007.a05_461.pub2) and the [Chemical Economics Handbook abstract](https://www.spglobal.com/content/dam/spglobal/ci/en/documents/products/pdf/CI_0325_Global_CEH_Cellulose_Ethers_Abstract.pdf).

## Weakest points

1. The process data are from 1937 to 1957. Only the envelope in [1] is recent, and it gives no consumption.
2. Consumption varies between 2.7 and 3.2 kg/kg cellulose within one patent, for nearly the same product.
3. The ethanol-to-ether split, vent losses, wash water, drying heat and electricity have no open source. An energy balance is not possible yet.

## Next deliverable

A block flowsheet with a stream register for the undiluted two-stage base case, on 1 kg of product at 48.0 % ethoxyl. Before that:

1. Find an open source for the ethanol and ether split, or carry both bounds.
2. Check vapour–liquid equilibrium of ethyl chloride, diethyl ether, ethanol and water, and set the ether purge.
3. Size the isolation water and steam with brine recycle, against the 1937 case.
4. Compare the toluene-diluted variant for pressure and ethyl chloride use.
5. Obtain a pulp specification and buyer limits for viscosity, particle size, residual ethyl chloride and salt.

After review, open the process with its registry slug, `coverage.yaml` entry and `lci` mapping as CONTRIBUTING.md describes.
