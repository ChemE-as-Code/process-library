# Welan gum

Unreviewed P3 discovery brief for [#718](https://github.com/ChemE-as-Code/process-library/issues/718)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity is unassessed. **ASSUMED** identifies modelling
choices and **OPEN** identifies missing evidence.

## Product and boundary

Select industrial welan powder for water-based drilling fluids. Opal Biogums lists
an off-white to tan powder with loss on drying at most 13% and viscosity at least
1,500 mPa·s for 1% gum in 1% KCl at 25 °C on a Brookfield LVT at 60 rpm
[1, Specifications and oil industry application]. **OPEN** confirm instrument
configuration, hydration protocol, particle size and residual solvent limits with
a buyer. Loss on drying alone cannot distinguish water from retained alcohol.

**ASSUMED** start at purchased glucose on a dry sugar basis. Specify 50 g/L
glucose in production medium [2, Materials and Methods, fermentation medium].
Incoming syrup solids, other sugars and impurities are **OPEN**. Include medium
preparation and sterilisation, seed preparation, aerobic fermentation, broth
clarification, ethanol precipitation, solids separation, drying, solvent recovery,
milling and screening. End at bulk powder. Exclude sugar manufacture, packaging,
drilling-fluid formulation and use.

## Routes and industrial evidence

| Route | Evidence and decision |
| --- | --- |
| Glucose batch with *Sphingomonas* sp. NX-3 | Screen the control culture [2, Fig. 1]. The supplier listing [1] establishes a market. The supplier's organism, process and capacity are **OPEN**. |
| Modified *Sphingomonas* | The pigment-reduction experiment changes alcohol demand [2, Table 2]. Keep separate pending scale and grade evidence. |
| Molasses with *Sphingomonas* sp. Y503 | Independent laboratory recovery evidence [3, Materials and Methods, Y503 culture and purification]. Agricultural test material does not establish drilling-grade performance. |

Compared with [xanthan gum](713-xanthan-gum.md) (Decision and recovery discussion),
the producer changes from *Xanthomonas campestris* to *Sphingomonas*. Both broths
challenge oxygen transfer. For welan, pigment removal also affects solvent demand
[2, Introduction and Table 2]. **OPEN** obtain apparent broth viscosity versus shear
rate and fermentation time before sizing agitators or clarifiers. Neither a viscosity
ranking against xanthan nor use of the powder acceptance test as broth viscosity is
justified. Screen clarified liquor and ethanol here, where the xanthan brief selects
pasteurised beer and isopropanol.

## Stoichiometry and yield

Use an empirical yield. Glucose also supports respiration and biomass, and yeast
extract supplies additional carbon [2, fermentation medium and Fig. 1]. The flask
protocol runs 66 h at 30 °C with no production feed described, hence batch
rather than fed-batch [2, Materials and Methods, flask cultivation]. Use the
control maximum of 19.23 ± 0.20 g/L at 30 °C [2, Fig. 1 and accompanying
thermal shock results]. The assay weighs dry isopropanol precipitate [2, analytical
methods]. **ASSUMED** equal initial and final liquid volumes and negligible seed
carryover. On the central values [2], apparent yield is 19.23 / 50 = 0.3846 g
dry precipitate/g glucose charged, or 50 / 19.23 = 2.60 kg glucose/kg gum.
Yield on consumed sugar and polymer purity are **OPEN**.

## Recovery and screening balance per dry tonne

Independently of [2], the Y503 study [3, Materials and Methods] takes cell-free
liquor through ethanol precipitation, redissolution, sonication, reprecipitation,
solvent washes and vacuum freeze-drying. **ASSUMED** test a shorter industrial
sequence with centrifugation, one precipitation, pressing and vacuum drying.
Exclude the polishing steps pending colour, purity and viscosity tests.
A separate study [4, p. 3080, Materials] confirms ethanol precipitation and
vacuum drying on redissolved commercial welan. Its dilute purification liquor
is a poor basis for dosing raw fermentation broth.

**ASSUMED** for screening only, let R be the fraction of assay dry mass retained
through milling, with no change in dry composition. The reference column assumes
complete retention and no dilution. All results are derived from [2].

| Quantity | Calculation at complete retention | Reference per dry tonne |
| --- | --- | ---: |
| Broth | 1,000 kg / 19.23 kg/m³ [2, Fig. 1] | 52.0 m³ |
| Production glucose | 52.0 m³ × 50 kg/m³ [2, fermentation medium] | 2,600 kg |
| Gross ethanol charge | 52.0 m³ × 3 L/L [2, Table 2, NX-3] | 156 m³ |

Divide each input by R for finite losses. The solvent row transfers a ratio
between experiments (**ASSUMED**). It gives 156 L/kg dry gum versus
3,000 / 21.34 = 141 L/kg using the matched NX-3 titre in [2, Table 2].
Alcohol strength and the split between precipitation and washing are **OPEN**.
Treat this as a gross allowance for precipitation, with no separate wash charge.

## Utilities and wastes

**OPEN** measure pressed cake dry mass fraction S and final powder dry fraction
P. On the same dry tonne basis, **ASSUMED** no solids loss after pressing,
dryer feed is 1/S tonnes, powder is 1/P tonnes and evaporation is
(1/S − 1/P) tonnes. Resolve water and ethanol separately before estimating heat
or condenser load. Neither [3] nor [4] establishes industrial cake solids.

**ASSUMED** distil mother liquor and dryer condensate and recycle alcohol at
controlled strength. At steady inventory fresh ethanol replaces losses in stillage,
purges, vents, discarded solids and powder. Recovery and losses are **OPEN**.
Include spent cells, dissolved organics and salts in stillage, cleaning water,
fermenter exhaust and mill fines in the waste inventory. Meter sterilisation steam,
air compression, agitation, cooling, separation, distillation, drying and milling
independently. Utility intensities are **OPEN**.

## Library links and open questions

Use the [xanthan brief](713-xanthan-gum.md) for shared glucose supply and
solvent-loop modelling questions. Before promotion, obtain a matched pilot run
with sugar assays, off-gas analysis, broth rheology, stage recoveries and a
powder release test. Can the proposed single precipitation meet the supplier
specification without polishing? Can recycled solvent maintain that recovery?

## Source register

1. Opal Biogums, [Welan Gum](https://www.opalbiotech.com/knowledge/welan-gum/),
   undated. Public supplier page, no open reuse licence identified. Facts only.
2. Frontiers, [Construction of a Robust Sphingomonas sp. Strain for Welan Gum Production via the Expression of Global Transcriptional Regulator IrrE](https://doi.org/10.3389/fbioe.2020.00674),
   2020, *Frontiers in Bioengineering and Biotechnology*. CC BY 4.0.
3. MDPI, [Welan Gum, a Bacterial Polysaccharide, Promotes Maize Seedling Growth Through TOR and MAPK Signaling Pathways](https://www.mdpi.com/2310-2861/12/8/724),
   2026, *Gels*. CC BY 4.0.
4. Tako and Kiriaki, [Rheological Properties of Welan Gum in Aqueous Media](https://www.jstage.jst.go.jp/article/bbb1961/54/12/54_12_3079/_article),
   1990, Japan Society for Bioscience, Biotechnology, and Agrochemistry,
   *Agricultural and Biological Chemistry*. Free access, facts only, no open
   reuse licence assumed.

**What remains open.** The screening ratios do not close carbon, water, solvent,
dry solids or energy balances. Commercial capacity and saleable yield remain unverified.
