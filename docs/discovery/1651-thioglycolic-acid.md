# Thioglycolic acid (mercaptoacetic acid)

[Issue #1651](https://github.com/ChemE-as-Code/process-library/issues/1651) · Proposed discovery brief. No process ID is reserved. Calculation maturity and review are unassessed. Acceptance remains open.

## Route decision

**Direct substitution.** US 5023371 A [1] describes commercial aqueous monochloroacetic acid (MCA) conversion with sodium hydrosulfide, acidification, extraction and distillation. Its own continuous tubular experiment uses mixed chloroacids. Claim 1 requires at least 2.1 mol NaHS per mol free MCA and 3.1 per mol dichloroacetic acid under H₂S at a total reactor pressure of at least 250 psig. The description suggests ambient to 60 °C and about 20–40 min as a screening range. Flash gas is rich in H₂S. The authors assay both thiodiglycolic acid (TDGA, sulfide bridge) and dithiodiglycolic acid (DTDGA, disulfide bridge). They propose methyl isobutyl ketone (MIBK) extraction followed by distillation. Isolated yield remains unknown.

**Pressure and selectivity.** A back-pressure regulator controlled total reactor pressure, attributed primarily to H₂S [1]. At 25 °C, Table II of [1] shows that raising total reactor pressure under H₂S from 0 to 150 psig increased TGA yield from 57% to 88% in 70 min. At 40 min, yields reached 92% at 250 psig and 95% at 400 psig. In a separate series at 400 psig and 40 min across 25–80 °C, Table I reports 87–91% TGA and 4.5–8.6% TDGA. Recycling TDGA in Example III improved overall yield by about 3.5–5%. The initial balance takes no recycle credit.

**Bunte salt.** In [2], Example I charges about 2.12 kg technical crystalline sodium thiosulfate per kg active sodium chloroacetate (2275 / (1340 × 0.80)). The substitution consumes one mole of thiosulfate per mole of chloroacetate theoretically. If the crystals are sodium thiosulfate pentahydrate, the charge matches this ratio at about 1.0 mol/mol. Dissolution takes place at 50 °C. The Bunte-salt reaction then proceeds at 70–75 °C for at least 1 h. Sulfuric hydrolysis at 80–85 °C takes about two hours. Zinc reduces the disulfide before ether extraction. Reduced-pressure fractionation can recover free acid instead of transferring it to ammonia solution. The patent claims TGA yields rarely fall below 90% and are typically around 95%. TDGA formation is unquantified here. Carry it as an analytical check alongside DTDGA. Chloride, sulfate and zinc residues complicate disposal.

**Recommend aqueous NaHS with pre-neutralised MCA under H₂S at a total reactor pressure of at least 250 psig** for the first comparison basis. It uses the library feed and avoids the Bunte hydrolysis and zinc waste. The pressure basis follows the higher yields in Table II. The patents do not establish a yield advantage over the Bunte route. Stop at free acid because ammonium and ethanolammonium salts require separate neutralisation specifications and isooctyl ester production adds alcohol recovery and water removal. These downstream grades need independent demand and purity bases.

## Proposed basis and boundary

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1,000 kg liquid aqueous product at 80 wt% free thioglycolic acid (TGA), balance water | **ASSUMED** |
| Capacity | Unset pending demand by grade | **ASSUMED** tonne basis only |
| Operating hours | Unset pending batch versus continuous selection | **ASSUMED** no annualisation |
| Geography | Generic site, no regional utility mix | **ASSUMED** |
| MCA | 75 wt% aqueous | [3] |
| Other feeds | Aqueous NaHS 30 wt%, NaOH 50 wt%, HCl 32 wt%, H₂S for initial charge and makeup, separate clean dilution water, all solute assays on mass basis | **ASSUMED** |
| Battery limits | Feed receipt, neutralisation, substitution, acidification, closed gas collection, conditioning and recompression for recycle, MIBK extraction and solvent recovery, vacuum finishing, dilution and waste segregation. External gas and waste treatment excluded | **ASSUMED**, adapted from [1, 2] |

HCl replaces the sulfuric acid of [1] for a chloride-only salt screen. No catalyst is specified for substitution. Solvent purity, makeup and purge are open.

With free MCA, about one of the 2.1 equivalents of NaHS neutralises the acid and releases H₂S, which can generate reactor pressure autogenously. Patent [1] also allows supplemental H₂S. NaOH pre-neutralisation removes that source. **ASSUMED** external H₂S charges the reactor at startup and replaces losses. Recover H₂S from reactor effluent flashing and downstream acidification, condition and recompress it for return to the reactor, and send any purge to external treatment.

For MCA supplied as sodium chloroacetate, [1] specifies at least 1.1 mol NaHS per mol MCA. At that minimum, the excess over the ideal balance below is 0.10 × 8.6843 ≈ 0.87 kmol, or about 49 kg active NaHS per tonne of 80% product. If all the excess reaches acidification, it can release up to about 30 kg H₂S in addition to the reactor flash gas.

## Ideal mass check per tonne

**ASSUMED** complete selective conversion, quantitative recovery, closed solvent circulation and no excess reagents. This is a lower bound on reactive feeds. The H₂S inventory circulates with zero net makeup at ideal steady state. The initial charge lies outside the per-tonne balance. The neutralised route needs one equivalent of NaHS for substitution. The excess and acid neutralisation by NaHS in the free-acid patent basis are excluded.

- ClCH₂COOH + NaOH → ClCH₂COONa + H₂O
- ClCH₂COONa + NaHS → HSCH₂COONa + NaCl
- HSCH₂COONa + HCl → HSCH₂COOH + NaCl

Using rounded formula masses in kg/kmol, n = 800 / 92.12 = 8.6843 kmol TGA. Gross solution input equals n × formula mass / assay.

| Inlet | kg | Outlet | kg |
| --- | ---: | --- | ---: |
| MCA, n × 94.50 / 0.75 | 1094.22 | Product including dilution water | 1000.00 |
| NaOH, n × 40.00 / 0.50 | 694.75 | NaCl, 2n × 58.44 | 1015.02 |
| NaHS, n × 56.06 / 0.30 | 1622.81 | Raffinate water | 2586.23 |
| HCl, n × 36.46 / 0.32 | 989.47 | Sulfur residues and gas, ideal only | 0.00 |
| Dilution water | 200.00 | | |
| Total | 4601.25 | Total | 4601.25 |

Raffinate water = 4401.25 − n × (94.50 + 40.00 + 56.06 + 36.46) + n × 18.02 ≈ 2586.23 kg. Residual at displayed totals = 0.00 kg (0.00%). The 3601.25 kg brine represents combined liquor and any crystals. Check salt saturation before specifying a liquid-only extractor feed.

For real losses, secondary substitution (TGA + MCA → TDGA + HCl, free-acid equivalents) or oxidation (2 TGA + ½ O₂ → DTDGA + H₂O) each diverts two C₂ units per mole of diacid. Send extracted diacids to still-bottoms treatment and unextracted fractions out with segregated brine, with no credit. Residual NaHS + HCl → NaCl + H₂S adds a gas-treatment load. Measure all three sulfur losses before scaling the balance.

## Interfaces, risks and next evidence

The coverage.yaml check [3] found no dedicated TGA entry. Chloroacetic acid (#911) maps to `chloroacetic-acid-1`. Hair preparations (#1026) and organotin stabilisers (#1390) are downstream per #1651. Check `methanethiol-1` for H₂S handling and `carbon-disulfide-1` for sulfur recovery interfaces. Neither supplies aqueous NaHS. Verify sulfide removal, salinity and organic loading before considering `utility-wwtp`, whose activated sludge basis does not establish brine compatibility.

Contain thiol stench and corrosive acid streams [4]. Review metallurgy in wet chloride service. Provide for closed vent treatment and H₂S detection during acidification and flashing. Include the reactor and recycle loop in detection coverage. Smell can fail as a warning [5].

Pure H₂S saturation pressures are about 245 psig at 20 °C and 280 psig at 25 °C (NIST Antoine fit [7], subtracting one atmosphere). At 25 °C pure H₂S cannot remain a gas at 400 psig. Before testing, establish whether liquid H₂S forms a second liquid phase in the mixture and quantify the maximum H₂S inventory across vapour, dissolved and separate liquid phases in the reactor and recycle loop. Assess rapid flashing of trapped liquid and toxic releases during depressurisation.

No open per-tonne steam, cooling, fuel or electricity figures were found in [1, 2]. Estimate reboiler steam, condenser cooling, agitation, pumping and vacuum power after measuring solvent circulation and water carryover. The short encyclopedia pointer [6] supplies no design numbers here. Conditions and the reactor benchmark come from patents, feed strength from [3].

**Next deliverable after review** is a block flow diagram with separate gas, brine, solids and solvent loops. The largest uncertainties are how well the mixed-feed selectivity data apply to pre-neutralised MCA and how much TGA survives isolation. Measure per-pass conversion and both diacid yields on the salt feed under H₂S at total reactor pressures of 250 and 400 psig, initially at 25 °C and 40 min, subject to phase and hazard review. Record phase compositions and H₂S holdup at each pressure. Obtain neutralised-feed kinetics, overall isolated yield, product limits for diacids and residual solvent, and salt-dependent partition data. Screen electrolyte NRTL for aqueous speciation and precipitation, then validate liquid equilibria and vacuum VLE for water, MIBK (C₆H₁₂O), TGA (C₂H₄O₂S), TDGA (C₄H₆O₄S) and DTDGA (C₄H₆O₄S₂). No equipment design or 3D progression is proposed.

## Source register

Public sources below are used for facts and original calculations only. No third-party text or graphics are reproduced.

1. [US 5023371 A](https://patents.google.com/patent/US5023371A/en), background, reaction conditions and recovery, Tables I and II, Example III and claim 1. Public patent text read in relevant parts.
2. [US 2594030 A](https://patents.google.com/patent/US2594030A/en), description steps (a)–(e) and Example I steps 1–4. Public patent transcription read in part. Check scan before using detailed charges.
3. [Library coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml), local entries named above inspected for interfaces only.
4. [ILO/WHO ICSC 0915](https://www.ilo.org/dyn/icsc/showcard.display?p_card_id=0915&p_lang=en&p_version=2), November 1998, acute hazards and physical properties. Public index excerpt only.
5. [NIOSH Pocket Guide, hydrogen sulfide](https://www.cdc.gov/niosh/npg/npgd0337.html), physical description and symptoms. Public excerpt read.
6. [Ullmann’s, Mercaptoacetic Acid and Derivatives](https://doi.org/10.1002/14356007.a16_265), original edition, §4 and §6 p. 556, §8 p. 557. Issue author reports reading production sections. Licensed chapter not independently consulted, citation only.
7. [NIST Chemistry WebBook, hydrogen sulfide](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7783064&Mask=4#Thermo-Phase), Stull (1947) Antoine coefficients for 212.8–349.5 K, pressure in absolute bar.
