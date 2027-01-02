# Technical malononitrile (propanedinitrile)

Unreviewed discovery brief for [#1462](https://github.com/ChemE-as-Code/process-library/issues/1462)
under #306 and #174. The proposed scale tests supply compatibility. It carries no demand
forecast or approval for plant design.

## Scope and overlap

The existing coverage list and process directories had no malononitrile producer.
The issue links distinguish malonates (#1076), upstream cyanogen chloride (#937)
and downstream thiamine (#1408). No new child or coverage tier is needed.

- [Thiamine D-001](../thiamine-1/DESIGN.md) makes Grewe diamine internally via
  acrylonitrile and 3-aminopropionitrile. Its [README](../thiamine-1/README.md)
  gives 0.60 kg diamine/kg at 250 kg/h for 8,000 h/a, hence about 150 kg/h or
  1,200 t/a diamine throughput. Current external malononitrile demand is **zero**.
  The alternative pyrimidine synthesis needs its own yield chain before sizing supply.
- [Acrylonitrile](../acrylonitrile-1/process.yaml) reports 0.039 kg acetonitrile/kg
  at 120 kt/a, approximately 4,680 t/a. [Stream S22](../acrylonitrile-1/process/flowsheet.yaml)
  gives 585.678 kg/h with mole fractions 0.988663 acetonitrile and 0.0113367 water.
  With the registry masses this is about 583 kg/h contained acetonitrile
  (585.678 × 0.988663 × 41.053 / (0.988663 × 41.053 + 0.0113367 × 18.015)).
  This covers the ideal 77.7 kg/h below with substantial margin. Check drying,
  competing uses, losses and site availability before assigning supply.
- [Hydrogen cyanide](../hydrogen-cyanide-1/process.yaml) and
  [membrane chlor-alkali](../chlor-alkali-1/process.yaml) are potential upstream
  HCN and chlorine sources for #937. [Sodium cyanide](../sodium-cyanide-1/process.yaml)
  consumes its own HCN and offers no demonstrated spare cyanogen chloride.
  [Chlorine from HCl](../chlorine-from-hcl-1/process.yaml) offers an oxidation
  comparison for recovered HCl gas. Aqueous export would require conditioning
  and a contaminant agreement before such integration.

## Evidence register

Open records consulted in part as indicated. Use factual observations and independent
calculations only. Patent examples establish feasibility at their stated scale only.

- L — Lonza [GB1426848A](https://patents.google.com/patent/GB1426848A/en),
  abstract read. Gas-phase range, direct quench and solvent recycle.
- P — [US3867422A](https://patents.google.com/patent/US3867422A/en),
  reactor example and purification claim excerpts read. Tube feed ratio 4.4 mol
  acetonitrile/mol cyanogen chloride is a circulation benchmark. Fumaronitrile
  affects quality. The crystallisation claim does not validate the proposed finishing train.
- A — Asahi Kasei [US4456563A](https://patents.google.com/patent/US4456563A/en),
  front-page abstract and claim 1 excerpts read. Alternative chemistry and catalyst scope.
- V — Balice, Montagut and Kleebauer, [Arxada white paper](https://www.arxada.com/content/dam/arxada/SPS/CDMO/white-papers/2024_07_CDMO_WP_MALONODINITRILE_RGB_d1.pdf),
  July 2024, pp. 2–3 synthesis comparison and later hazard discussion read.
  The producer identifies its Visp plant with route L and describes dehydration
  elsewhere. This supports industrial use without establishing market share,
  site capacity or a waste balance.
- H — [NIOSH Pocket Guide, cyanogen chloride](https://www.cdc.gov/niosh/npg/npgd0162.html),
  exposure routes and incompatibilities read. Water contact can produce HCN.
- Registry identity checks from [NIST SRD 69](https://webbook.nist.gov/cgi/cbook.cgi?ID=506-77-4)
  identification block, [FDA UNII EBL1KKS93J](https://precision.fda.gov/uniisearch/srs/unii/EBL1KKS93J)
  and Thermo Fisher A15046.22 p. 1 identification excerpts. No independent journal study or
  operating plant balance verified for this route.

Ullmann pointers from #1462 only, no independent access or data reuse here.
[Vitamin, 6. Vitamin B1](https://doi.org/10.1002/14356007.o27_o09.pub2), pub2,
§7.2 pp. 11–12 and [Malonic Acid and Derivatives](https://doi.org/10.1002/14356007.a16_063.pub2),
pub2, §5 pp. 166–170. *Cyano Compounds, Inorganic*, §4.4 remains an unverified
cross-reference (edition, DOI and pages unresolved).

## Route decision and proposed battery limits

Select L for continuous production given the industrial precedent (V), documented reaction and recovery
operations and the library acetonitrile source.

    CH3CN + ClCN → CH2(CN)2 + HCl

A instead oxidises β-aminopropionitrile over an oxide catalyst (e.g. Mo-based)
with oxygen in the gas phase at 350–550 °C without added ammonia.

    H2NCH2CH2CN + O2 → CH2(CN)2 + 2 H2O

A avoids ClCN and acid export and could reuse the first thiamine synthesis step.
It adds oxygen service and water separation. Catalyst life, selectivity and evidence
for continuous product recovery remain insufficient to prefer it. Cyanoacetamide
dehydration (V) would add phosphorus-bearing waste with the phosphoryl chloride
variant and is excluded from this boundary.

Compare L with A per tonne of contained malononitrile at the solid grade below.
Track fresh nitrile and ClCN or oxygen, acid or water leaving the gate and
solvent recycle. Exclude manufacture of the purchased feeds on both sides.

**ASSUMED** generic European integrated site, 1,000 t/a contained product over
8,000 h/a (125 kg/h), technical solid at least 99 wt% by assay. Use a captive
gas transfer from the proposed #937 site upstream of trimerisation to avoid
merchant transport and bulk storage. ClCN manufacture stays outside the gate.
No operating supplier or available diversion capacity is established.

**ASSUMED** liquid acetonitrile at least 99.5 wt%, dry ClCN gas at least 99 wt%
and demineralised liquid water. Water and trace contaminant limits need agreement.
Vaporise and heat fresh plus recovered acetonitrile. Screen a thermal tube (P)
within L's 700–1,200 °C disclosure, with no catalyst assumed. Quench directly
with circulating condensate (L gives 55–78 °C as an example). These ranges
are research bounds, without a selected operating point.

**ASSUMED** separate gas for dedicated treatment before water absorption of HCl.
Export dilute hydrochloric acid to site users subject to assay, otherwise retain
for treatment with no sales credit. Require closed transfer, detection, isolation
and evaluation of ClCN breakthrough and HCN formation before any wet treatment (H).
Recover acetonitrile by vacuum stripping with film evaporation, recycle with
a purge, then test chemical conversion of unsaturated impurities to less volatile
material before vacuum fractionation and solidification. Keep the conversion
step explicit until impurity rejection is demonstrated. Given product toxicity and water solubility (V), segregate heavy residues,
purges, contaminated water and vents for site treatment. Include heat supply,
steam, cooling, vacuum and pump power at the gate. Exclude utility generation,
external disposal and downstream synthesis.

## Hand check per tonne of contained product

Using IUPAC 2021 abridged atomic weights as in the registry, in kg/kmol,
C 12.011, H 1.008, N 14.007 and Cl 35.45 give

- C2H3N = 2 × 12.011 + 3 × 1.008 + 14.007 = 41.053
- ClCN = 35.45 + 12.011 + 14.007 = 61.468
- C3H2N2 = 3 × 12.011 + 2 × 1.008 + 2 × 14.007 = 66.063
- HCl = 1.008 + 35.45 = 36.458

At ideal conversion, selectivity and recovery each coefficient is unity.
For 1,000 / 66.063 kmol, multiply by 41.053, 61.468 and 36.458 respectively
to obtain **621.4 kg acetonitrile, 930.4 kg ClCN and 551.9 kg HCl** on a dry basis.
Closure before rounding is 41.053 + 61.468 = 66.063 + 36.458.
Hourly acetonitrile is 621.4 × 0.125 kg/h. Excess circulating solvent in P
does not multiply net stoichiometric consumption.

## Open points before a block flow diagram

1. Obtain human review of scale, site, feed limits, solid specification, acid
   customer and #937 interface. Confirm a downstream variant or independent demand.
2. Extract a consistent patent run with pressure, residence time, side reactions,
   per-pass conversion, isolated yield and overall recycle losses. Check patent
   families against the original bibliography and seek independent plant evidence.
3. Test NRTL for organic recovery and an electrolyte model for acid absorption
   (ASSUMED candidates). Obtain VLE/LLE, reaction kinetics, impurity treatment
   chemistry, split data and product thermal stability before modelling.
4. Quantify quench duty, specific fuel, steam, electricity and cooling, vent
   destruction, effluent loads and residue fate. Review corrosion, materials,
   containment and decomposition risks with specialists.

After acceptance, the next bounded deliverable is a BFD showing the recycle,
purge and acid interfaces. No calculated flowsheet, inventory or 3D work is authorised.
