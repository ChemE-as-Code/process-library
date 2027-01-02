---
stage: design-brief/v1
issue: 1205
gate: unaccepted
reviewed: false
process_id_reserved: null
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
  comparison: present
  target: present
---
# 1-Pentanol from mixed butenes

**Proposed brief, unreviewed** · Library priority **P3**. Maturity and review status are not assessed. Discovery priority awaits qualification. Integrated deployment is unverified.

[Candidate #1205](https://github.com/ChemE-as-Code/process-library/issues/1205) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

## Product and choice of route

Deliver **1,000 kg of contained 1-pentanol** at the finishing column outlet. This linear primary alcohol (CAS 71-41-0, C5H12O, 88.148 g/mol rounded, N) has a commercial benchmark of ≥99% assay (S). The balance uses 100% linear and zero branched alcohol on a pure equivalent basis. Assay method, individual isomer limits, water, carbonyls and gross shipment mass remain OPEN.

- Select mixed-butene hydroformylation followed by selective routing of isolated n-pentanal to hydrogenation. A 20 L continuous pilot gives a measured linear preference (A). A separate fixed-bed example on n-pentanal reports 99.3% product purity (B). Its throughput and comparability to S's assay are OPEN.
- Fusel oil fractionation (F) starts from a wet ethanol side stream rich in isoamyl alcohol. Recoverable linear content and demonstrated scale for this grade are OPEN.
- Pentane chlorination, alkaline hydrolysis and fractionation (S) also yield the target but require resolving mixed alcohols and managing chloride waste. Linear yield and demonstrated scale are OPEN.

## Battery limits and operating evidence

Start with vaporizer feed, synthesis gas, separate hydrogen and catalyst makeup. Use A's Example 1 cut, approximated as 35 wt% 2-butenes, 1 wt% 1-butene and 64 wt% n-butane. Syngas is equal volumes CO and H2. Separate hydrogen and isolated n-pentanal are ASSUMED pure. Feed contaminant tolerances and cis/trans split are OPEN.

1. A uses Rh(acac)(CO)2 with bisphosphite (4) and amine (5) in biphenyl/diphenyl ether at 120 °C and 1.7 MPa. At 0.3 kg/h cut and 75 standard L/h syngas, cycle gas carries product to partial condensation at 50 °C. Separate liquid, bleed gas and recompress the remainder. The catalyst stays in the reactor with ligand and stabilizer replenishment.
2. ASSUMED strip residual C4 and fractionate the condensate. Keep n-pentanal internal. Export 2-methylbutanal as an unresolved side stream without co-product credit. No mixed-aldehyde hydrogenation is assumed.
3. B's Example 2 preheats to 60 °C and uses a nickel precursor on ZSM-5 with sodium carbonate in a liquid-phase fixed bed at 130 °C and 0.5 MPa absolute, followed by preliminary and final rectification. Verify column conditions independently before use. ASSUMED separate excess hydrogen for recycle with a bleed.

The balance below uses A's comparative Example 1 with non-inventive ligand (4). The 1,200 h run reached steady state only after about 1,000 h. At shutdown the reactor contained a precipitate of degradation products from ligand (4) and amine (5).

A's Example 4 offers an alternative basis. With ligands (1) and (2), the reactor ran for over 8,000 h without solids and gave a 92:8 n/iso aldehyde ratio. Aldehyde yield fell from 80–90% initially to about 65% after 8,000 h. The authors attribute the decline to rhodium lost during sampling.

Include finishing, offgas, side cuts and waste outlets. Exclude upstream C4 production, gas preparation, catalyst manufacture, external waste treatment, packaging and downstream use.

## Ideal balance and heat

For either straight-chain butene position the target path is

- C4H8 + CO + H2 → C5H10O (n-pentanal)
- C5H10O + H2 → C5H12O (1-pentanol)

Use rounded molecular masses in kg/kmol (N), with H2 taken as 2.016 and aldehyde by difference. With N = 1,000 / 88.148 = 11.34456 kmol, multiply by 56.106 for butene, 28.010 for CO and 2 × 2.016 for hydrogen. Thus 636.498 + 317.761 + 45.741 = 1,000.000 kg. Internal aldehyde is 86.132N = 977.129 kg. In kmol of atoms, C = (4 + 1)N = 5N, H = (8 + 2 + 2)N = 12N and O = N on both sides. All residuals are zero before rounding.

At 298.15 K take gaseous reactants and liquid product. ASSUMED proportional consumption and equal cis/trans fractions give mean butene formation enthalpy [−0.63 + 17.5(−7.7 − 10.8)] / 36 = −9.01 kJ/mol (N). With CO −110.53, elemental H2 zero by convention and alcohol −351.62, net reaction enthalpy is −351.62 − (−9.01 − 110.53) = −232.08 kJ/mol. **Heat released** is about 2.63 GJ per functional unit. Steam recovery, individual reactor duties, compression, cooling and reboiler energy are OPEN.

## Connecting two independent examples

This screening calculation does not establish an integrated plant. Work backwards in kmol per functional unit.

- B reports 96.2% yield after separation. ASSUMED molar yield on aldehyde, already corrected for purity. Charge a = N / 0.962 = 11.7927 kmol (1,015.73 kg) n-pentanal and 2.2a = 25.9439 kmol H2. Yield alone cannot distinguish conversion from recovery.
- A reports 65–70% butene conversion across the reactor and 95:5 linear to branched aldehydes. ASSUMED complete aldehyde recovery and all converted olefin going to these two species. Require b = a / 0.95 = 12.4133 kmol converted, hence b each of CO and H2 consumed and b − a = 0.6207 kmol (53.46 kg) branched aldehyde out.
- At the lower conversion endpoint, reactor inlet needs b / 0.65 = 19.0975 kmol olefin. That corresponds to 19.0975 × 56.106 / 0.36 ≈ 2,976 kg of cut **if** inlet composition equals fresh composition. About 1,905 kg is carrier butane and 6.6841 kmol olefin remains. Recycle composition is unknown, so this cannot size fresh purchases or purge.
- For closure only, ASSUMED the yield deficit leaves as unchanged aldehyde (a − N = 0.4481 kmol, 38.60 kg) and excess H2 leaves unchanged (2.2a − N = 14.5993 kmol). With carrier and unreacted olefin passing through, residual in kg is b(56.106 + 28.010 + 2.016 − 86.132) + N(86.132 + 2.016 − 88.148) = 0 before rounding. Experimental closure is OPEN.

## Library interfaces and qualification gaps

Checked local process manifests at `0570e20f2` (summary and product entries).

- `1-butene-1` supplies `1-butene/polymer`, a comonomer with 21.5 ppm mass residual ethylene. It cannot alone reproduce A's internal-olefin cut.
- `hydrogen-1` supplies PSA hydrogen with an assumed 99.9 mol% at 2,850 kPa absolute. Check impurities and letdown. `syngas-residue-pox-1` supplies `synthesis-gas/residue-pox` at 58.5 bar absolute with 50.0 mol% CO, 46.4% H2, 2.9% CO2, 0.4% methane and about 4 ppm H2S. Qualify sulfur polishing, inert removal and hydrogen trim.
- Reuse the aldehyde split concept from `n-butyraldehyde-1`, recalculating C5 volatility and replacing aqueous Rh/TPPTS. Reuse gas handling and reaction sequencing from `oxo-butanols-1`. Its propylene feed, mixed C4 aldehyde vapour hydrogenation over Cu/ZnO and two alcohol products differ from this upstream split.

[Shared oxo work #1201](https://github.com/ChemE-as-Code/process-library/issues/1201) covers generic reaction and recycle modelling. [835](835-propionaldehyde.md) covers ethylene to C3 aldehyde and [895](895-propionic-acid.md) its oxidation. [878](878-butanols.md) selects merchant sec-butanol from raffinate-2 by indirect hydration with sulfuric acid. Direct hydration produces sec-butanol as an intermediate in `butanone-1`. [1181](1181-homogeneous-catalyst.md) covers Rh/triphenylphosphine solution preparation. This candidate owns C4-specific regioselectivity, bisphosphite service, C5 separation and finishing.

Solids handling and long-term catalyst stability remain OPEN. Determine whether filtration is needed and measure activity and selectivity over time while accounting for rhodium losses.

Before starting a folder, close the OPEN specifications and utility gaps above, verify deployment and obtain matched continuous balances including catalyst carrier solvent and aldehyde in makeup. Quantify newly formed butane, isomerised butenes, C10 aldol heavies, gas purges, catalyst losses and wastewater (all OPEN). Measure split recoveries, establish side-stream destinations and validate vapour–liquid and liquid–liquid equilibrium including water azeotropes.

## Source register

All external records accessed 2026-12-30. Use individual facts and independent calculations only. No rights to republish source material assumed. A and B are published patent disclosures (B via machine translation), S is vendor copyright, F is publisher copyright and N is the freely accessible NIST WebBook (US Secretary of Commerce copyright).

- A · [Stable long-term method for producing C5-aldehydes](https://patents.google.com/patent/US20150224488A1/en) (2015), comparative Example 1 for the balance and shutdown findings, Example 4 for long-term performance and solids formation.
- B · [Green method for preparing alkane alcohols by liquid phase hydrogenation](https://patents.google.com/patent/CN111001360A/en) (2020), Example 2, catalyst preparation and n-valeraldehyde run, for charge ratio, conditions, finishing and yield.
- S · [Sigma-Aldrich 138975, 1-Pentanol](https://www.sigmaaldrich.com/US/en/product/sigald/138975) (undated), assay and general description for commercial target and pentane route.
- F · [Recovery of alcohol industry wastes: Revaluation of fusel oil through intensified processes](https://doi.org/10.1016/j.cep.2021.108329) (2021), abstract and introduction for feed and separation.
- N · NIST Chemistry WebBook, species headers and standard formation enthalpy entries. [1-Pentanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C71410&Mask=3) identity and liquid value (Mosselman and Dekker, 1975), gas values for [1-butene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C106989&Mask=3), [cis-2-butene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C590181&Mask=1), [trans-2-butene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C624646&Mask=1) (Prosen et al., 1951) and [CO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Mask=3) (Cox et al., 1984). [Hydrogen](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Mask=3) species header (undated) for molecular mass.
