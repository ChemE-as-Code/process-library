---
stage: design-brief/v1
issue: 1198
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: textiles
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Nonwoven fabrics (spunbond polypropylene)

[Issue #1198](https://github.com/ChemE-as-Code/process-library/issues/1198) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

## Route selection

**Spunbond polypropylene (PP)** connects directly to the pellet output of the library's
`polypropylene-1` (3). The line makes continuous filaments as it forms the web. Buying
staple fibre instead moves spinning and cutting upstream and changes the equipment and
energy demand at the fabric mill.

| Variant | Purchased feed | Web formation (1) | Bonding (1) | Gate product |
| --- | --- | --- | --- | --- |
| Spunbond PP (selected) | PP homopolymer granulate from `polypropylene-1` | Melt-spin in line, quench and draw the continuous filaments with air, then collect on a moving belt | Heated calender rolls fuse the web at contact points | Trimmed rolls of thermally bonded continuous-filament PP fabric |
| Staple-fibre web | Bales of cut polyester fibre for carding or purchased short fibres such as fluff pulp for airlaying | Open and blend, then comb into a web by carding or deposit from an air stream onto a screen | Needle-punch or hydroentangle carded fibres, or apply and cure a chemical binder on an airlaid pulp web | Rolls of consolidated staple fabric, dried after wet bonding |

A latex binder for the airlaid option and any finish or antistat would be purchased
inputs with doses **OPEN**. The selected grade is **ASSUMED** untreated and binder-free.

## Product specification and functional unit

The functional unit is **1 t of net fabric** wound at the mill gate. Select **20 g/m²**
and a finished width of **1.6 m** from the supplier's range (2). At nominal basis weight
this gives **50,000 m²** (calculated as 1,000,000 g divided by 20 g/m²), or **31,250 m**
of total web length across all rolls (calculated by dividing area by width).

For this basis weight, the supplier reports tensile forces per 50 mm strip of **35 N**
in the machine direction and **25 N** across the web, with corresponding elongations
of **65%** and **110%** (2). These are comparison targets. Acceptance tolerances and
deployment of the selected line at this specification remain **OPEN**.

## Process boundary

Start at pellet receipt. Include feeding, melting, filtration, metering to the spinneret,
filament cooling and drawing, belt suction, thermal calendering, inspection, edge trimming,
trim regrinding and winding. This proposed configuration uses the spunlaid and thermal
bonding stages in (1). Exclude upstream PP manufacture, roll cores and packaging, off-site
waste treatment and downstream converting. No meltblown layer is included.

## PP balance per tonne of saleable fabric

For a steady-state screening case, express losses per tonne of good fabric. The rates
below are **ASSUMED** for bookkeeping. Air and utilities are outside this polymer balance.

| Stream | kg per t | Basis and destination |
| --- | ---: | --- |
| Fresh granulate in | 1,005 | Calculated replacement of product and external losses |
| Clean edge trim | 20 | **ASSUMED** reground and returned to the extruder in full |
| Saleable fabric out | 1,000 | Functional unit |
| Off-spec fabric out | 5 | **ASSUMED** discarded off site |
| Fines and fume out | 0 | **ASSUMED** negligible at this resolution, actual release **OPEN** |

Calculated extruder feed is 1,005 + 20 = **1,025 kg**, matching 1,000 + 5 + 20 kg
at the line split. Across the gate the trim cancels, leaving **1,005 kg in and 1,005 kg
out**. Any measured fines or fume loss increases fresh demand by the same mass.

## Open points

- Confirm the pellet melt flow rate required for spinning and the permissible regrind
  fraction with the line supplier. Verify trim, rejected rolls and exhaust losses by weighing
  streams and sampling exhaust over the same production run.
- Electricity in kWh/t for extrusion, quench and draw air, suction, calender drives,
  regrinding and winding is **OPEN**. Meter against saleable roll mass.
- External heat for melting and calender heating and cooling duty for quenching
  (MJ/t each) are **OPEN**. Identify the heating medium before adding thermal demand
  to avoid counting electric heaters twice.

## Source register

1. EDANA, [Nonwovens manufacturing process](https://www.edana.org/nw-related-industry/how-are-nonwovens-made),
   web formation and bonding sections. Public industry overview, no open licence assumed.
   Used for qualitative route facts only.
2. Unimin India, [Technical specifications](https://www.uniminindia.com/products/specifications.htm),
   20 g/m² entry and width options. Public manufacturer information, no open licence
   assumed. Only individual product facts used, with strip width converted to millimetres.
3. Library record [polypropylene-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polypropylene-1/process.yaml),
   CC BY 4.0 data. Establishes pellet supply. Spinning-grade suitability remains unverified.

Bibliographic leads only, under publisher copyright. No design data used from
[Ullmann](https://doi.org/10.1002/14356007) (*Nonwoven Fabrics* and *Fibers, 3. General Production Technology*)
or [Kirk-Othmer](https://doi.org/10.1002/0471238961) (*Nonwoven Fabrics, Spunbonded*
and *Nonwoven Fabrics, Staple Fibers*).
