# Bio-inspired dry adhesives from moulded silicone

[Issue #1388](https://github.com/ChemE-as-Code/process-library/issues/1388) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

## Product and evidence of scale

Select a reusable sheet with mushroom-shaped polydimethylsiloxane (PDMS) features
on one face for temporary attachment to smooth, hard surfaces. The buyer peels
away a protective liner and retains the backing.

Setex commercially offers film-backed, lined, moulded silicone dry-adhesive
sheet [2]. Its high-temperature tapes use microstructures moulded from materials
including silicones. Setex HT has silicone microfibres on Kapton film with a
release liner and comes in sheets or die-cut pieces. Separately, Setex Tape
lists PET film as a carrier option, a maximum sheet size of 8 × 16 in and
microstructures 10–150 µm high. The exact PDMS-on-PET construction, production
method, volume, yield and cure duty remain **OPEN**.

A laboratory group [3]
cast Sylgard 184 against a patterned mould for a soft actuator. That experiment
supports feature replication at specimen scale. Deployment of the backed sheet
route below remains **unverified**. The encyclopedia title [1] identifies a
contact phenomenon and supplies no manufacturing evidence.

Treat these alternatives as laboratory concepts for this screen. The scale
requirements are proposed evidence thresholds, with deployment **OPEN** in each case.

| Excluded variant | Reason | Demonstration needed to reconsider |
| --- | --- | --- |
| Carbon-nanotube arrays | Array growth replaces elastomer replication | Repeated pilot runs growing and transferring sheet-width arrays with measured usable area per hour |
| Electro-adhesion devices | Powered electrodes and insulation change the product | Pilot assembly lots with electrical test yield and devices per shift |
| Contact-electrification demonstrators | A charge measurement alone defines no saleable grade | Repeat pilot sheet lots meeting a stated holding-force specification over humidity and reuse cycles, with accepted area per shift |

## Factory boundary

**ASSUMED functional unit** — 1,000 m² of accepted sheets at the factory gate,
with 110 µm solid-equivalent PDMS thickness, 50 µm polyethylene terephthalate
(PET) backing and 25 µm release-treated PET liner. Solid-equivalent thickness
counts the continuous base and protrusions spread over the projected area.
Actual peak height and feature spacing are **OPEN**.

| Boundary | Materials and operations |
| --- | --- |
| Purchased | Sylgard 184 silicone prepolymer base and curing agent, bond-treated PET backing, release liner and reusable patterned mould |
| Inside, ASSUMED sequence | Mix and vacuum-degas the silicone, cast into tool cavities, lay backing onto the wet base, oven-cure, cool and demould. Laminate liner over the tips, slit and cross-cut, then inspect replication and test attachment and release. |
| Outgoing | Accepted lined sheets, composite edge trim and rejected sheets to waste treatment, worn tools to external recovery or disposal. No saleable co-product. |
| Outside | Polymer synthesis, film manufacture and surface treatment, master and working tool fabrication, utility generation, shipping, use and disposal |

[Wood adhesive #1172](1172-adhesives.md) makes a bulk aqueous dispersion.
[Spray coating #1307](1307-spray-coating.md) finishes a customer's panel.
Here the patterned surface itself ships by area. Polymer production entries
under `processes/` would supply upstream resin inventories. Their conversion
yields cannot describe tip damage on demoulding or losses during slitting.

## Screening mass balance

Dow reports specific gravity 1.03 at 25 °C [4]. **ASSUMED** this applies to
cured solid and water density is 1,000 kg/m³, giving *calculated* PDMS density
1,030 kg/m³. **ASSUMED** both PET webs average 1,400 kg/m³ including treatments.
Mass per area is density times thickness, giving *calculated* 113.3, 70 and
35 g/m² for PDMS, backing and liner respectively.

**ASSUMED** start with 1,100 m², trim 60 m² and reject another 40 m² after
cutting. All losses carry the full stack. **ASSUMED** complete cure mass retention,
no mixing residue and no tool consumption during this run. Use the 10 to 1
base-to-agent ratio [3, 4] on an **ASSUMED** mass basis.

| Material (*calculated* kg per functional unit) | Purchased | Accepted | Trim | Rejects |
| --- | ---: | ---: | ---: | ---: |
| Silicone (113.30 base + 11.33 agent) | 124.63 | 113.30 | 6.798 | 4.532 |
| Backing | 77.00 | 70.00 | 4.200 | 2.800 |
| Liner | 38.50 | 35.00 | 2.100 | 1.400 |
| Total | 240.13 | 218.30 | 13.098 | 8.732 |

*Calculated* waste is 21.83 kg, closing the purchased mass at 240.13 kg.
The laboratory group cured an unbacked specimen about 2 mm thick for 2 h at
70 °C [3]. That schedule does not transfer directly to a 110 µm layer on PET.
Oven energy per accepted area is
**OPEN** pending tool thermal mass, loading, heat losses and measured duty.

## Source register

Only factual observations are used below in original wording. No licence to
republish source text, illustrations or tables is assumed.

1. Kirk-Othmer, *Bio-inspired Dry Adhesives: Contact Electrification and Electrostatic Interactions*, [chapter DOI](https://doi.org/10.1002/0471238961.koe00034). Title and DOI only, from the [Waterloo IPR publication list](https://uwaterloo.ca/institute-polymer-research/sites/default/files/uploads/files/2017_ipr_newsletter.pdf#page=16). Proprietary chapter excluded.
2. Setex Technologies (manufacturer copyright, commercial claims only).
    - [Mounting & Handling](https://www.setextechnologies.com/applications/mounting-handling/), “High Temperature Glass” → “The Tech” for moulding materials.
    - [Setex HT data sheet](https://www.setextechnologies.com/wp-content/uploads/2023/10/Setex-Technologies-TDS-High-Temperature-Fiber-tape.pdf), p. 1, product information and layer diagram for supply formats, silicone microfibres, Kapton and release liner.
    - [Setex Tape data sheet](https://www.setextechnologies.com/wp-content/uploads/2022/10/setextape_tech_sheet_2022.pdf), p. 1, sheet dimensions, microstructure sizes and carrier options.
3. [Vacuum-powered soft actuator study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10653703/). Artificial dry adhesive fabrication subsection, mixing through oven cure. Open article, experimental facts only.
4. [Dow, Sylgard 184](https://www.dow.com/en-us/pdp.sylgard-184-silicone-elastomer-kit.01064291z.html). Product description and specific gravity under properties. Manufacturer copyright, property facts only.

## OPEN items and recommendation

Verify chapter edition and relevant sections before further use.
Obtain a producer's repeated batch records linking formulation and tool area to
accepted area per shift. Measure mould life, mixing losses, backing bond strength,
liner removal damage and adhesion after repeated use against a buyer specification.

**Keep at P3.** Setex offers film-backed, lined, moulded silicone dry-adhesive
sheet [2]. The exact PDMS-on-PET construction, production method, volume,
yield, cure duty and repeatable performance remain unverified. No industrial
route qualifies yet.
