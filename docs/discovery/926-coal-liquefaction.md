# Coal liquefaction — diesel blendstock from direct hydrogenation

## Route selection

- **Direct coal liquefaction (DCL).** At Ordos, Shenhua processes coal with
  hydrogen, catalyst and a hydrogen-donor solvent. By July 2011 the first
  train had accumulated 10,670 operating hours and produced 550,000 t of
  diesel, 247,500 t of naphtha and 99,000 t of LPG [1]. These are cumulative
  quantities. The later study reports 1 Mt/year of oil product capacity
  and identifies distillate, vacuum residue and circulating solvent as
  distinct sampling points [2].
- **Indirect liquefaction.** Sasol operated coal gasification and
  Fischer–Tropsch (FT) synthesis commercially at Secunda. The original
  Sasol 2 and 3 designs each targeted 50,000 barrels/day of gasoline
  alongside chemical feedstocks [3]. This design figure gives the scale
  of the installed plants. It cannot establish actual diesel output.

Select **Ordos DCL** for #926 because the operating record resolves the
co-products per tonne of diesel and the analytical work identifies where
to separate recycle from saleable oil. Indirect synthesis needs its own
boundary because the entire reacting coal feed first becomes syngas.

## Product and plant gate

The functional unit is **1 t of hydrotreated diesel blendstock** in the
dispatch tank for sale to a refinery. ASSUMED buyer limits are sulfur
at most 10 mg/kg and a temperature at 95 vol% distilled of at most
360 °C. Confirm these limits and test methods with a buyer. The production
record establishes diesel output only. This brief claims neither a verified
Shenhua contract grade nor finished road-fuel compliance.

The proposed boundary starts with dry coal delivered after washing.
Mill it, mix with recycled donor oil and catalyst, then hydrogenate the
slurry under pressure. Recover hydrogen-rich gas for recycle, separate
sour water and distil the liquid and solids mixture under atmospheric
pressure and vacuum. Rehydrogenate the donor cut for slurry preparation.
Hydrotreat and fractionate export oil into diesel and naphtha and recover
LPG from light ends. Sell naphtha and LPG separately.

For this screen, gasify carbon in the vacuum bottoms with steam, shift CO,
remove CO₂ and recover hydrogen for the reactors. Donor oil, bottoms and
recovered hydrogen stay inside. Export purge gas to a separate fuel system,
send sour streams to external treatment and remove ash and unconverted
carbon together. Vent separated CO₂ without capture. This hydrogen scheme
is ASSUMED. Ordos also hosted a CO₂ storage project [1], so the vent below
cannot be used as a measured site emission.

## Library overlap

- Use the washed-coal outlet definition of `hard-coal-preparation-1`
  (a design brief) as an upstream interface. Check suitability for DCL
  before adopting a steam-coal grade.
- Adapt the hydrogen recycle and product cleanup in `hydrotreating-1`.
  Use `syngas-residue-pox-1` for the gas cleanup interface only. Its
  petroleum residue feed and oxygen demand cannot represent ash-bearing
  coal bottoms without a new gasifier balance.
- For an indirect case, adapt FT recovery and wax upgrading from
  `e-fuels-1` and consult `hydrocracking-1` for a separate heavy-cut
  conversion step if needed. Avoid counting wax conversion twice.
  The cobalt synthesis model needs reassessment for Secunda conditions.
  `methanol-to-gasoline-1` scopes a different conversion of purchased
  methanol and supplies no DCL block.

## Screening balance

All quantities below are kg per functional unit before allocation. The
naphtha and LPG masses follow from dividing the individual production
figures in [1] by diesel output and multiplying by 1,000. All other
independent model inputs are **ASSUMED**. No matched coal assay or
hydrogen meter reading was available from these sources.

Take 3,000 kg of dry bituminous coal with 70% C, 5% H, 13% O, 1.4% N,
0.6% S and 10% inert ash by mass. Represent hydrocarbon cuts by carbon
and hydrogen only. Use nominal atomic masses C 12, H 1, O 16, N 14 and
S 32. Assign all coal oxygen to water, nitrogen to ammonia and sulfur
to hydrogen sulfide. The sour components are reported separately even
if routed together.

| Gate stream | Mass in | C in | Mass out | C out |
| --- | ---: | ---: | ---: | ---: |
| Dry coal | 3000 | 2100 | | |
| Net steam to gasification and shift | 1620 | 0 | | |
| Diesel blendstock (86% C) | | | 1000 | 860 |
| Naphtha (84% C) | | | 450 | 378 |
| LPG | | | 180 | 147 |
| Fuel purge as methane | | | 100 | 75 |
| Hydrogen purge | | | 1.125 | 0 |
| Process water | | | 438.75 | 0 |
| NH₃ to treatment | | | 51 | 0 |
| H₂S to treatment | | | 19.125 | 0 |
| CO₂ vent | | | 1980 | 540 |
| Solid residue (300 ash plus 100 C) | | | 400 | 100 |
| **Total** | **4620** | **2100** | **4620** | **2100** |

**Net hydrogen demand** for liquefaction, solvent regeneration and
hydrotreating follows from hydrogen in the four hydrocarbon streams
(140 + 72 + 33 + 25), water (48.75), NH₃ (9) and H₂S (1.125), less
150 in coal. This gives **178.875 kg H₂/t diesel**. Of 640 kg C left
after hydrocarbon recovery, retain 100 kg in solids and convert 540 kg
by C + 2 H₂O → CO₂ + 2 H₂. This supplies 180 kg H₂ internally, leaving
1.125 kg to purge. The small surplus depends on ideal shift and recovery.
Even a 1% loss of gross supply would require makeup with the purge closed.

**Residuals (in minus out)** are 4620 − 4620 = **0 kg total** and
2100 − (860 + 378 + 147 + 75 + 540 + 100) = **0 kg C**.
Closure follows by construction. The decimals preserve arithmetic only.
Heat and electricity enter from outside. This ideal steam reaction
requires external heat. Catalyst makeup and disposal, cooling water,
trace contaminants and utility generation are excluded from the totals.

## Open questions by tier

- **Tier 1** — Obtain a buyer specification, delivered coal analysis,
  simultaneous production and feed records, utility imports and verified
  dispositions for vent gas and solids. Agree how to allocate co-products.
- **Tier 2** — Fit boiling-range pseudo-components and donor recycle to
  assays. Measure hydrogen uptake by stage and determine whether residue,
  additional coal or imported hydrogen covers demand after gas cleanup.
  Close heat, water, catalyst and elemental balances with actual purges.
- **Tier 3** — Validate slurry pumping, solids separation, reactor heat
  removal and gasifier slag handling against sustained operation. Establish
  materials and safeguards for high-pressure hydrogen and sour service.

## Source register

1. Fourth CSLF Ministerial Meeting, [Shenhua site visit brief](https://hgeo.energy.gov/archives/cslf/sites/default/files/documents/beijing2011/FieldVisitToShenhuaGroupCCSPilotProject.pdf),
   2011, p. 3, attachment 2, second and final paragraphs (process and
   cumulative run record), and p. 1, project description (storage).
2. [Molecular composition of direct coal liquefaction products obtained from the Shenhua industrial plant](https://www.sciencedirect.com/science/article/pii/S0016236123023499),
   *Fuel*, DOI 10.1016/j.fuel.2023.129735, abstract, opening three
   sentences. Only the public preview was readable. No full-text assay
   or yield data were used.
3. [Technology status report on coal liquefaction](https://www.netl.doe.gov/sites/default/files/netl-file/technology-status-coal-liquefaction.pdf),
   NETL-hosted copy, indirect liquefaction discussion immediately before
   Figure 12 (Lurgi gasification and Secunda design capacities) and after
   it (FT regimes).
