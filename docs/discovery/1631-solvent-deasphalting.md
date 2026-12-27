# Solvent deasphalting of vacuum residue · defined brief for #1631

**Recommend butane deasphalting with supercritical solvent recovery.** The
deasphalted oil (DAO) goes to catalytic cracking, blended with vacuum gas oil.
The pitch goes to partial oxidation. This P3 candidate under #306 and #174
has no reserved process ID, assessed maturity or design approval.
Capacity, geography and transfers between crudes are ASSUMED where marked.

## Overlap and interfaces

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
has no deasphalting route. Its neighbours are existing entries.

| Entry | Relation to this candidate |
| --- | --- |
| [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | Supplies the residue and the gas oil for blending |
| [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | DAO user. Models gas oil feed with a full-combustion regenerator, no metals |
| [`hydrocracking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrocracking-1) | Alternative DAO user. Models gas oil only |
| [`lube-base-oils-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1) | Starts from vacuum gas oil. A propane case for heavy base oil would be a separate variant |
| [`syngas-residue-pox-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/syngas-residue-pox-1) | Pitch outlet. Models whole residue at 25 t/h |
| [`delayed-coking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/delayed-coking-1) | Rival use of the residue at 125 t/h, or a second pitch outlet |

Related issues, judged from the description in #1631 only, are #649 (crude
distillation), #1501 (coking), #856 (bitumen), #646 (FCC) and #817 (oil sands
upgrading, which could reuse the extraction and solvent loop).

## Solvent and recovery choice

| Solvent | Evidence read | Judgement |
| --- | --- | --- |
| Propane | 40–70 °C, 37–40 bar, 4–8 volumes per volume of feed and up to 9–11 for some crudes [1]. Oil yield of the order of 50 % [4] | Most selective, suited to lubricants. High circulation. No run on the reference feed was found |
| Butane | 46–54.5 % oil with 21–30 ppm Ni+V [2, Table 9] | Reference. Clean enough to test in an FCC blend |
| Pentane | 67.8–73.1 % oil with 50–73 ppm Ni+V [2, Table 4] | More oil, but about twice the metals and 11.8–14.9 % carbon residue. Keep as the high-yield variant |

The butane and pentane runs used the same Safaniya residue in the same 1–3 t/h
unit, so they can be compared directly. The propane figures come from other
feeds and cannot be ranked against them.

Evaporative recovery boils the solvent off and condenses it below extractor
temperature, so most of its heat cannot return to the process. Supercritical
recovery heats the oil phase above the solvent's critical point. The oil drops
out and the hot solvent preheats the incoming phase. One patent puts this
internal exchange at roughly 55–75 % of the process heat duties for isopentane
[3]. The price is heat at a higher temperature and a loop held near 4 MPa.
Evaporation stays as the comparison case. The butane pilot runs did not
demonstrate supercritical recovery, so that pairing is our design choice.

## Reference basis

- **Capacity** 100 t/h of residue, 0.8 Mt/a in 8000 h (ASSUMED). The library
  refinery makes about 209 t/h. Coking at 125 t/h, partial oxidation at 25 t/h
  and this unit would together need 250 t/h, so they are alternative cases.
- **Geography** a generic EU refinery, site not chosen (ASSUMED).
- **Functional unit** 1 t of solvent-free DAO at the unit limit. The balance
  below is per 100 t of residue.
- **Inside** feed conditioning, mixing, settling, pitch washing, solvent
  recovery from both phases, stripping, solvent storage and make-up, heater or
  hot oil system, sour water collection and flare connections.
- **Outside** vacuum distillation, hydrotreating, cracking, gasification,
  wastewater treatment and butane production.
- **Products** hot liquid DAO and hot liquid pitch, both stripped of solvent.
  Delivery temperature, residual solvent and flash point limits are open.
- **Pitch** its softening point in the reference run is 123 °C [2], so it must
  stay hot or be solidified. Send it to partial oxidation as a hot liquid.
  Patent [3] wants less than 300 cSt at the burner and at most about 300 °C.
  The viscosity of this pitch was not reported. Coking is the fallback, and
  bitumen blending needs a buyer specification (#856).

## Can the library residue be the feed?

Yes as a stream, not yet as a validated yield case. The properties below are
the Johan Sverdrup assay facts already recorded in
[`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/refinery-distillation-1/DESIGN.md)
and [`delayed-coking-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/delayed-coking-1/DESIGN.md)
(assay not re-read here).

| Property | Library residue, above 565 °C | Pilot feed, Safaniya [2, Table 1] |
| --- | --- | --- |
| Density at 15 °C, kg/m³ | 1033 | 1037 |
| Sulfur, wt% | 1.84 | 5.38 |
| Conradson carbon, wt% | 19.0 | 24.0 |
| C7 asphaltenes, wt% | 9.8 | 13.6 |
| Ni + V, mg/kg | 78 | 219 |

The refinery model cuts at 560 °C and carries the residue as four surrogate
lumps without metals, asphaltenes or carbon residue. A deasphalting model needs
those added. Still missing for this crude are C5 asphaltenes, the split into
saturates, aromatics and resins, viscosity against temperature, softening point,
molar mass, sodium, and any measured yield curve with a solvent.

## Balance per 100 t of residue

The case is butane test 2 of [2, Tables 8 and 9], on the Safaniya feed. The
solvent is by weight 3 % propane, 35 % isobutane, 61 % n-butane and 1 %
isopentane. The settler ran at 120 °C and 4.1 MPa with 10 min residence, and
the wash solvent entered at 80 °C.

| Per 100 t of residue | DAO | Pitch | Sum | Feed | Closure |
| --- | --- | --- | --- | --- | --- |
| Mass, solvent-free, t | 54.0 | 46.0 | 100.0 | 100.0 | 100.0 % |
| Sulfur, t | 2.19 | 3.33 | 5.52 | 5.38 | 102.6 % |
| Ni + V, kg | 1.30 | 20.61 | 21.90 | 21.90 | 100.0 % |

Sulfur is 54 × 4.05 % and 46 × 7.24 %. Metals are 54 t × 24 ppm and
46 t × 448 ppm. The pilot yields already sum to 100 %, so the mass closure is
not an independent check. The 2.6 % excess of sulfur is left unadjusted. DAO
takes 5.9 % of the recovered metals and 39.6 % of the recovered sulfur.

**Solvent circulation.** The runs fed 8 m³/h of solvent to the mixer and
3 m³/h to the wash for 2 m³/h of residue. We read the wash as additional,
giving 5.5 volumes per volume. All volumes are taken at 15 °C (ASSUMED, the
patent does not say). The mixture density is 574 kg/m³ from component densities
(CoolProp [7]) and ideal mixing.

```text
solvent = 11 × 574 / (2 × 1037) × 100 = 305 t per 100 t residue
          (222 t to the mixer, 83 t to the wash)
with pitch = 46 × 0.10 / 0.90 = 5.1 t   with DAO = 299.5 t
```

The 10 wt% butane in the pitch phase is ASSUMED from a bitumen measurement at
130 °C, 10 MPa and 80 wt% butane [5, Table 5.6].

**Solvent loss, recycle and make-up.** No source read gives a measured loss for
a butane unit per tonne of residue. The screening case therefore takes a loss of
**0.20 t per 100 t of residue (ASSUMED)**, in two equal parts.

- **Left in the products, 0.10 t.** 0.1 wt% in both stripped DAO and stripped
  pitch (ASSUMED). Patent [6] measured 0.22 % and 0.3 % in asphalt particles
  after a flash without stripping, with a heavier, mainly pentane solvent.
  Butane is more volatile and our products are steam stripped, so a lower value
  is reasonable. As a check, ideal mixing (Raoult's law) at 150 °C and 1 atm
  of butane, with an oil of 800 g/mol (ASSUMED) and a butane vapour pressure of
  36.7 bar [7], leaves 0.2 wt%. Halving the butane partial pressure with steam
  gives 0.1 wt%.
- **Vents, sour water and leaks, 0.10 t.** Set equal to the product loss
  (ASSUMED). This part has no data behind it and is the weakest number here.

Steady state, no solvent in the residue feed and no change in solvent inventory:

| Solvent, t per 100 t of residue | DAO side | Pitch side | Common loop | Total |
| --- | --- | --- | --- | --- |
| Leaving the extractor | 299.49 | 5.11 | – | 304.60 |
| Left in stripped product | 0.054 | 0.046 | – | 0.10 |
| Recovered from the phase | 299.43 | 5.07 | – | 304.50 |
| Vents, sour water and leaks | – | – | 0.10 | 0.10 |
| **Recycle to the extractor** | – | – | 304.40 | **304.40** |
| **Fresh make-up** | – | – | 0.20 | **0.20** |

```text
recycle + make-up = 304.40 + 0.20 = 304.60 t = 221.5 t mixer + 83.1 t wash
overall: 100 t residue + 0.20 t make-up
         = 54.054 t DAO + 46.046 t pitch (with solvent) + 0.10 t other losses
```

Recovery is 99.93 % of circulation. Make-up is 3.7 kg/t DAO, or 0.20 t/h and
1600 t/a at the reference capacity. It is taken to have the composition of the
circulating solvent (ASSUMED). In practice the lighter components would leave
faster through vents, so the make-up blend needs its own balance later.

| Case, all ASSUMED | In products | Other losses, t | Loss = make-up, t | Recycle, t | Make-up, kg/t DAO |
| --- | --- | --- | --- | --- | --- |
| Low | 0.05 wt% | 0.05 | 0.10 | 304.50 | 1.9 |
| Reference | 0.10 wt% | 0.10 | 0.20 | 304.40 | 3.7 |
| High, products as unstripped [6] | 0.35 wt% | 0.35 | 0.70 | 303.90 | 13.0 |

The high case applies the upper limit stated in [6] to both products. The BREF
gives losses of the order of 1 % for solvent lubricant plants, without a clear
denominator [1]. That would be 1 t on residue or 3 t on circulation, above the
high case. It is kept as a stress test, not adopted, because it describes
conventional lubricant complexes as a whole and its basis is unclear.
**Measured plant losses remain an open benchmark**, listed below, and replace
these values once found.

## Transfer to the library crude

As a screening illustration only, apply the same 54 % yield and the same splits
to the library residue (ASSUMED). DAO would hold 0.396 × 1.84 / 0.54 = 1.35 wt%
sulfur and 0.059 × 78 / 0.54 = 8.6 mg/kg Ni+V. Pitch would hold 2.4 wt% sulfur
and 160 mg/kg Ni+V. The lower asphaltene content suggests a higher yield at
equal conditions, but nothing read here measures it.

**Does the DAO need demetallisation?** Test 2 oil has 8.5 % Conradson carbon.
The BREF puts a standard FCC at up to 2–3 % and catalyst cooling at 5–10 % [1],
so neat DAO does not suit `fcc-1`. Per tonne of crude the refinery makes 316 kg
of gas oil (0.5 % Conradson carbon, no metals) and 209 kg of residue.

```text
DAO = 209 × 0.54 = 113 kg
blend Conradson = (316 × 0.5 + 113 × 8.5) / 429 = 2.6 %
blend Ni + V    = 113 × 24 / 429 = 6.3 mg/kg
```

This uses the Safaniya DAO quality, likely pessimistic for the library crude.
The blend falls inside the 2–3 % range, with no margin. A pilot study of
butane DAO from a residue with about 600 ppm metals found that hydrotreating it
mixed with gas oil was more attractive than treating DAO alone [8, abstract].
Carry both options, a direct blend and a hydrotreated blend. An FCC metals
limit from a catalyst supplier must decide between them.

## Solvent recovery duty, screening estimate

Pure n-butane stands in for the C4 cut, with enthalpies from the CoolProp
reference equation [7]. The oil's effect on phase behaviour, pressure drops,
heat losses and stripping steam are ignored. All pressures and approaches are
ASSUMED.

| State of n-butane | Enthalpy, kJ/kg |
| --- | --- |
| Saturated liquid, 1.0 MPa, 79 °C | 402.6 |
| Saturated vapour, 1.0 MPa, 79 °C | 696.3 |
| 120 °C, 4.1 MPa (extractor) | 522.2 |
| 170 °C, 4.1 MPa (oil separator) | 812.6 |

- **Single-effect evaporation.** Each kg needs 696.3 − 402.6 = 293.7 kJ
  between condenser outlet and recovered vapour. For 304.6 t this is **89.5 GJ**,
  or 895 MJ/t residue and 1660 MJ/t DAO.
- **Supercritical recovery.** Heating from 120 to 170 °C takes 290.4 kJ/kg,
  almost the same. The gain is that the hot solvent can return heat. Both
  streams change enthalpy steeply near 155 °C, so the exchanger pinches there.
  The heat still to be supplied is the largest enthalpy step across the
  approach, h(T + ΔT) − h(T), which is 124 kJ/kg at 10 K and 153 kJ/kg at 15 K.
- With all DAO-phase solvent recovered this way and the pitch solvent
  evaporated, the duty is **39–47 GJ**. If only 80 % is recovered hot, the floor
  stated in [6], and the rest is condensed at 1.0 MPa, it is **49–56 GJ**.

The range is 390–560 MJ/t residue, 37–57 % below single-effect evaporation.
Multiple-effect evaporation would narrow the gap. DAO leaving at 170 °C without
heat recovery adds at most 54 t × 2.4 kJ/(kg K) × 50 K = 6.5 GJ to the
supercritical case (heat capacity ASSUMED). The isobutane share lowers the
critical temperature, so rerun this with the real cut.

**Benchmark.** The BREF lists 136–150 MWh of fuel and 166–900 t of steam per
1000 t of feed [1, Table 3.23], without solvent or yield. That is
490–540 MJ/t fuel plus, at 2.2 MJ/kg of steam (ASSUMED), 365–1980 MJ/t. Our
evaporative figure sits at the low end of the sum, as expected without losses or
stripping. The table's power entry of 12.2–21 is printed in MW. Reading it as
MWh per 1000 t is plausible but unconfirmed. Lifting condensed butane from 1.0
to 4.1 MPa at 75 % efficiency (ASSUMED) takes about 8 kJ/kg, or 7 kWh/t residue.

## Phase equilibrium and equipment

- **Extractor.** Settler residence was 10 min and upflow 29 m/h in the reference
  run, followed by a baffled wash column worth about two theoretical stages [2].
  Scale-up, droplet settling and entrainment data are missing.
- **Equilibrium.** Thesis [5] measured n-butane with a Western Canadian bitumen
  up to 180 °C and 10 MPa. A second, pitch-rich liquid appears at about 40 wt%
  butane, nearly independent of temperature [5, p. 56, Table 5.2]. A
  Peng–Robinson model with composition-dependent interaction parameters matched
  phase amounts, and its errors grew above butane's critical temperature
  [5, abstract]. That is where the oil separator works.
- **Property method.** Start from Peng–Robinson with separate saturate, aromatic,
  resin and asphaltene lumps, fitted to [5] and then to pilot yields. Data for
  this vacuum residue with mixed butanes, and oil solubility in supercritical
  butane, are gaps. Thesis [9] offers propane and pentane mixtures with bitumen
  for the variants.
- **Materials.** Not sourced. Naphthenic acid, sulfidation and wet H2S in the
  stripper overhead need review.

## Hazards, utilities and wastes

- Butane forms flammable mixtures from 1.9 to 8.5 vol% in air [10]. A leak at
  4.1 MPa and 120 °C would flash into a vapour cloud. Treat isolation, gas
  detection, relief to flare, ignition control and spacing from the heater as
  design inputs.
- At 305 t/h of solvent, 10 min of settler residence alone holds about 51 t. The
  Seveso III Directive sets 50 t and 200 t as lower and upper tier thresholds
  for liquefied flammable gases [11, Annex I, Part 2, entry 18]. With storage
  the site total will be higher, and the refinery probably qualifies already.
- Loss of phase control can carry pitch into the DAO, or butane into hot pitch
  storage. Plugging by cooled pitch and hot-liquid burns also need safeguards.
- The BREF names fugitive solvent, vents, heater stack gas and solvent-bearing
  sour water as releases, with little or no solid waste [1, Table 3.24]. No open
  quantities were found.
- Steam, cooling, power and fuel for a butane supercritical unit are gaps. The
  BREF ranges are not specific to it.

## Next deliverable and missing benchmarks

After review by a person, the next bounded deliverable is a **block flow diagram
with a solvent-closed stream table** for the butane case. It should have the
evaporative and supercritical loops side by side and carry sulfur and metals.
No process folder, inventory or 3D work is proposed yet.

Benchmarks to obtain first are

1. a measured butane yield and quality curve for the library residue, or a
   decision to use the Safaniya feed throughout,
2. metered fuel, steam, power and butane make-up of a supercritical unit, with
   feed, yield and denominator stated. Solvent loss should be split into residual
   solvent in DAO and in pitch, vents, sour water and leaks, to test the ASSUMED
   0.20 t per 100 t of residue,
3. pitch viscosity from 200 to 300 °C and the gasifier's limits,
4. FCC limits for metals and carbon residue in a DAO blend, and
5. equilibrium data for mixed butanes with vacuum residue up to 180 °C.

Open decisions are the reference crude, capacity, hydrotreating of the blend,
the pitch outlet and allocation between DAO and pitch.

## Source register

Consulted on 2026-12-27. Facts are restated and calculations are ours. No
permission to reproduce text, tables or drawings from any source is assumed.

1. Barthe et al., [REF BREF, EUR 27140 EN, 2015](https://doi.org/10.2791/010758),
   read as [this copy](https://aida.ineris.fr/sites/default/files/documents-bref/REF_BREF_2015.pdf).
   Read §2.3 p. 47 (solvents, conditions), §2.5 p. 54 (Conradson ranges), §3.3.1
   p. 160 with Tables 3.23 and 3.24, and §4.3.1 pp. 251–252 (multiple effect).
   Open report. Utility data are secondary and mainly for lubricant plants.
2. [US 4,715,946 A](https://patents.google.com/patent/US4715946A/en), process
   for deasphalting a hydrocarbon charge. Read description, examples 1 and 3,
   Tables 1–4, 8 and 9 (machine text, not checked against the scan). Pilot
   data reported by the applicant. No process licence implied.
3. [US 7,347,051 B2](https://patents.google.com/patent/US7347051B2/en),
   supercritical extraction integrated with gasification. Read the description
   passages on solvent recovery and on gasifier feed. Patent statement, not
   plant data.
4. [US 5,466,365 A](https://patents.google.com/patent/US5466365A/en). Read the
   background passage on propane and supercritical practice. Secondary statement.
5. Perez Claro, Y. A., [Phase Behaviour of Mixtures of Heavy Oil and n-Butane](https://www.ucalgary.ca/ENCH/AER/theses/2019%20MSc%20Thesis_Yulman%20Perez.pdf),
   MSc thesis, University of Calgary, 2019. Read abstract, p. 56 (Table 5.2),
   pp. 59 and 62–63 (Tables 5.4–5.7). Openly readable, author's copyright.
6. [US 7,597,794 B2](https://patents.google.com/patent/US7597794B2/en). Read the
   detailed description on solvent recovery and loss, and the examples with
   residual solvent in asphalt. Different process, C4–C6 solvents.
7. Bell et al., [CoolProp](https://doi.org/10.1021/ie4033999), open-source (MIT)
   property library, run for n-butane (enthalpies, vapour pressure) and solvent
   densities. Paper not read.
8. Pazos, Aquino and Pachano, [Upgrading of high metals Venezuelan residua](https://www.osti.gov/biblio/6446145).
   Abstract only. Yields and conditions still to read.
9. Agrawal, P., [Phase Behavior of Solvent Diluted Bitumens](https://www.ucalgary.ca/ENCH/AER/theses/2012%20MSc%20Thesis%20Pawan%20Agrawal.pdf),
   MSc thesis, University of Calgary, 2012. Abstract only.
10. [PubChem, butane, flammable limits](https://pubchem.ncbi.nlm.nih.gov/compound/7843#section=Flammable-Limits).
    Value read. Other databases may differ slightly.
11. [Directive 2012/18/EU](https://www.legislation.gov.uk/eudr/2012/18/annex/I),
    Annex I, Part 2, entry 18 read. Confirm against the consolidated EU text.
12. [Ullmann's, Oil Refining](https://doi.org/10.1002/14356007.a18_051.pub2),
    §3.6.5.1, pp. 238–239 as given in the issue. Licensed pointer, not read here
    and not used for any number.

Acceptance of this brief by a person is still open.
