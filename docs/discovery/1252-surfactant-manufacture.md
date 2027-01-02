---
stage: design-brief/v1
issue: 1252
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: sulfur-organics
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
# Surfactant manufacture — sodium LAS slurry

**P3 discovery · unreviewed · calculation maturity not assessed.**
[Issue #1252](https://github.com/ChemE-as-Code/process-library/issues/1252) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

Select **sodium linear alkylbenzene sulfonate (LAS), dispatched as a liquid
slurry at 50 wt% active matter** [Pilot][Pilot]. Per tonne of active sodium salt,
dispatch **2,000 kg** (calculated by dividing by 0.50). Free oil and inorganic
salt count towards shipment weight only.

| Family | Route and decision |
| --- | --- |
| LAS | Sulfonate linear alkylbenzene (LAB), then neutralise. Selected because a commercial slurry specification, industrial reaction example and matching upstream model are available. |
| Alcohol ether sulfate (SLES) | Sulfate an ethoxylated alcohol. The separate SLES inventory serves the shampoo case and this route adds a dioxane control question [Chemithon][Chemithon]. |
| Alcohol ethoxylate | Add ethylene oxide to fatty alcohol. Already covered by `fatty-alcohol-ethoxylates-1`. |

The [patent][patent] describes thin-film sulfonation at **1,250 kg LAB/h**.
[Conoco][Conoco] reports **30 million lb active/year** across the Hammond plant's
product slate including sodium alkylbenzene sulfonate. These establish
industrial scale for the chemistry. The share attributable to LAS and
deployment of this exact feed and dispatch combination remain OPEN.

## Battery limits

Buy liquid SO₃ at the gate (candidate supplier model `oleum-1`).
Exclude sulfur burning, conversion and absorption upstream, along with
production of LAB (`linear-alkylbenzene-1`) and caustic. Vaporise SO₃
and dilute in dry air. Follow the [patent][patent] from gas mixing onwards,
substituting purchased reagent for its sulfur plant. Contact LAB in a
cooled falling film, disengage gas, age the acid for continued conversion,
then add water for hydrolysis and stabilisation. Neutralise with aqueous
NaOH under cooling and adjust water to assay before bulk dispatch.
Exclude drying, packaging and detergent blending.

Route reactor exhaust through electrostatic mist collection and alkaline
scrubbing [Chemithon][Chemithon]. Track SO₃ slip and sulfuric acid aerosol separately
from gaseous SO₂ (possible feed impurity with purchased reagent).
Stack concentrations, mist recovery, scrubber alkali, purge and water
losses are OPEN. ASSUMED for closure only, clean dry carrier exits unchanged,
all sulfur stays in slurry and treatment has no net consumables or discharge.
This idealisation gives no basis for an emissions factor.

## Screening balance

Use the Tier-0 LAS proxy for the homologue mixture [Library][Library].
The main reaction combines sulfonation and neutralisation.

- C₁₈H₃₀ + SO₃ → C₁₈H₃₀O₃S
- C₁₈H₃₀O₃S + NaOH → C₁₈H₂₉NaO₃S + H₂O
- Excess reagent via sulfuric acid, net SO₃ + 2 NaOH → Na₂SO₄ + H₂O

ASSUMED per functional unit, retain 5 kg unchanged LAB and 10 kg sodium
sulfate, with no other impurities. Calculated on shipment weight, these give
0.25 wt% oil and 0.50 wt% sulfate, both below the respective 1.5 wt%
thresholds in [Pilot][Pilot] (p. 1, typical properties). Treat the stated active
assay as a mass fraction for screening. Reconciling the supplier's assay
factor with the single homologue proxy remains OPEN. Use 6 mol% SO₃ in air [patent][patent] and ASSUMED
molar masses of 29 for air and 18.015 kg/kmol for water.

| Stream or component (kg per tonne active) | In | Out |
| --- | ---: | ---: |
| LAB including free oil allowance | 712.19 | |
| Purchased SO₃ | 235.37 | |
| NaOH on pure basis | 120.41 | |
| Water including caustic solvent and hydrolysis addition | 932.04 | |
| Dry dilution air | 1,335.76 | |
| Sodium LAS in slurry | | 1,000 |
| Free oil in slurry | | 5 |
| Sodium sulfate in slurry | | 10 |
| Water in slurry | | 985 |
| Treated off-gas | | 1,335.76 |
| **Total (sum of displayed rows)** | **3,335.77** | **3,335.76** |

All remaining quantities are calculated. With [Library][Library] molar masses
in kg/kmol, active extent a = 1,000/348.477 and sulfate extent
b = 10/(80.057 + 2 × 39.997 − 18.015). LAB consumption is 246.438a.
SO₃ and NaOH requirements are 80.057(a + b) and 39.997(a + 2b).
Air is 29(a + b) × 94/6. Subtract reaction water 18.015(a + b)
from the slurry water remainder to obtain water feed. Rounding leaves
0.01 kg difference (under 0.001% of input).

### Comparison with the open inventory

| kg/kg active | Tier-0 LAS [Library][Library] | Calculated here | Reason for increase |
| --- | ---: | ---: | --- |
| LAB | 0.70719 | 0.71219 | Free oil |
| SO₃ | 0.22973 | 0.23537 | Sulfate formation |
| NaOH | 0.11478 | 0.12041 | Sulfuric acid neutralisation |

[Laundry detergent](1062-laundry-detergent.md) takes the **acid** and
neutralises in the slurry line. Connect at hydrolysis or remove downstream
neutralisation and rebalance water if buying sodium LAS.
[Hair preparations](1026-hair-preparations.md) uses the distinct
`sodium-lauryl-ether-sulfate-3eo` activity on an active basis.
Its ethoxylate precursor family is covered by `fatty-alcohol-ethoxylates-1`.
Neither activity is changed.

## Heat and hazards

[Conoco][Conoco] gives −72,000 Btu/lb-mol SO₃ for the sulfonation/sulfation
section. Applying it to LAB conversion alone gives **−481 MJ per tonne
active** (calculated as −72,000 × 1.055056 × a / 453.59237, using
standard international table Btu to kJ and pound to gram conversions).

[Conoco][Conoco] (PDF p. 28, Chemistry II and II(a)) gives −24,100
Btu/lb-mol H₂O for neutralisation. Forming one mole of water per mole
of LAS gives **−161 MJ per tonne active** (−24,100 × 1.055056 × a /
453.59237, where a = 1000 / 348.477 kmol). This estimate excludes
sulfuric acid neutralisation.

[Conoco][Conoco] (PDF p. 29) describes a water jacket for the thin-film
reactor and a high-recycle tubular neutraliser. Dilution and side-reaction
heats and total coolant duty remain OPEN. Steam demand for
vaporisation, possible heat export and electricity for air handling,
circulation and mist collection are OPEN. The Tier-0 steam allowance
includes drying, outside this boundary.

Screen for rapid heat release [Conoco][Conoco] on loss of cooling or poor film
distribution. Also flag SO₃ contact with moisture, corrosive acid aerosol
exposure, caustic splashes and neutraliser overheating (hazard assessment,
materials, interlocks and relief basis OPEN). Slurry spills pose a slip
hazard [Pilot][Pilot].

## Source record

Accessed 2026-12-30. No open licence assumed for external sources.
The balance and comparisons are original calculations.

- [Pilot Chemical, Calsoft L-50 Slurry][Pilot], p. 1 read directly, opening description,
  appearance and handling paragraphs for assay, physical form and spills.
- [US20080139840A1][patent]. Search excerpts from the gas preparation
  and Ballestra reactor example paragraphs support throughput, 6 mol% SO₃
  in air, separation, ageing and hydrolysis. Google Patents returned
  HTTP 503. Full-text confirmation remains OPEN.
- [Conoco Chemicals, Hammond sulfonation plant][Conoco], PDF pp. 28–29
  read directly. Page 28 gives production rate, products and reaction
  heats (Chemistry I and II, reactions I(a) and II(a)). Page 29 covers
  both reactors (Chemical Engineering I and II).
- [Chemithon, commercial systems][Chemithon], search excerpts on plant configuration and
  equipment paragraphs for treatment train and ether sulfate screening.
- [Library Tier-0 activities][Library], `linear-alkylbenzene-sulfonate-sodium`
  input source fields and `sodium-lauryl-ether-sulfate-3eo` description,
  local repository data under CC BY 4.0. Consumer links above refer to
  the laundry boundary and shampoo feed mapping respectively.

[Pilot]: https://pilotchemical.com/document.php?fileID=pds%2FPDS+405S01.pdf#page=1
[patent]: https://patents.google.com/patent/US20080139840A1/en
[Conoco]: https://cdn.toxicdocs.org/6R/6RMZ6o3VRkN2DkjE0yKZNEQVd/6RMZ6o3VRkN2DkjE0yKZNEQVd.pdf#page=28
[Chemithon]: https://chemithon.com/sulf_detergents.html
[Library]: https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml

## Before Tier 1

OPEN data include LAB homologue distribution, SO₃ purity and excess,
measured conversion and impurity assays, ageing conditions, water split,
utilities, vent and purge measurements and evidence tying the grade to
a specific operating line.

**Next step** — Extract the free oil and sulfuric acid results for the
cited patent run and test whether neutralising that acid stream reproduces
the assumed oil and sulfate loads.
