# Coal gasification for conditioned synthesis gas

**P3 · Unreviewed discovery brief · No process ID reserved.**
[Candidate #1305](https://github.com/ChemE-as-Code/process-library/issues/1305) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

## Product and route

Sell conditioned syngas by pipeline to an adjacent methanol producer.
The proposed transfer specification is **ASSUMED** dry molar H₂/CO of 2.0
at 30 bar absolute after acid-gas removal and pressure adjustment.
Contract limits for sulfur, water, CO₂, inerts and trace catalyst poisons
remain **OPEN**. Residual CO₂ would change the hydrogen demand even at
the specified ratio.

Select high-sulfur Eastern bituminous coal, wet milling, slurry pumping
and pressurised oxygen-blown entrained-flow gasification with direct
water quench (Texaco type). The commercial precedent is Eastman's
Kingsport, Tennessee plant. The [Air Products operating report, Kingsport
Site section](https://www.netl.doe.gov/sites/default/files/netl-file/lpmeoh-oct1998.pdf#page=6)
documents coal conversion for chemicals, external oxygen supply, quench,
partial shift and Rectisol. Kingsport also separates part of the gas
cryogenically and blends hydrogen back. Here partial shift alone sets
the ratio. Deployment of that exact configuration and a merchant sale
at these conditions are **OPEN**.

Entrained flow suits a clean gas product because high temperature limits
condensable hydrocarbons and allows slag withdrawal. Reject dry-ash
moving beds for this case because tar and oil recovery would add a
liquid product train. Reject fluidised beds because avoiding agglomeration
requires a coal-specific ash temperature limit and a different solids
balance. See the [NETL Gas Turbine Handbook, gasifier comparison,
PDF pp. 3–4](https://netl.doe.gov/sites/default/files/gas-turbine-handbook/1-2-1.pdf#page=3).

Both encyclopedia chapters are **unread**. [Kirk-Othmer](https://doi.org/10.1002/0471238961)
identifies the collection only. The edition, chapter DOI and sections
for *Coal Gasification* are **OPEN**. The issue's index to [Ullmann,
Gas Production, pub2](https://doi.org/10.1002/14356007.a12_169.pub2)
points to §§4.4–4.6 for reactor choice and §§6.1–6.3 for side plants.
These are reading leads only. No design values come from either chapter.

## Battery limits

- Buy delivered coal, oxygen from an external air separation unit,
  steam for shift, process water for slurry and quench, electricity
  and methanol solvent makeup. Mining, oxygen production and utility
  generation are outside.
- Include coal preparation, gasification, slag discharge, quench,
  scrubbing, fines recycle, partial sour water-gas shift with bypass,
  cooling, condensate recovery, cold methanol acid-gas removal with
  solvent regeneration and product pressure adjustment.
- Export dry syngas as the sole credited product. Send H₂S-rich acid gas
  to external Claus recovery. Elemental sulfur belongs to that plant.
  Count separated CO₂ as vented pending a capture destination. Send
  slag to disposal and net sour wastewater to external treatment.
  Assume no credit for slag, sulfur or heat. Final catalyst guard beds,
  gas separation and synthesis belong to the buyer.

## Screening balance

This calculated example tests atom accounting only. All quantities below
are kmol per batch unless stated otherwise. The **ASSUMED** dry coal
inventory is 100 C, 80 H, 10 O, 2 N and 1 S in kmol of atoms, plus
150 kg inert ash. With **ASSUMED** rounded atomic masses in kg/kmol,
dry feed weighs 100×12 + 80×1 + 10×16 + 2×14 + 1×32 + 150 = **1,650 kg**.
Purchase **ASSUMED** 60 water as liquid and 60 as steam, net of recycle.

Assume pure oxygen, complete carbon conversion, all N as N₂, all S as
H₂S, ash unchanged in slag and perfect gas separation. Neglect traces,
solvent losses and dissolved gases. **ASSUMED** raw dry gas contains
90 CO and 10 CO₂. Select **ASSUMED** shift extent 40 via
CO + H₂O → CO₂ + H₂. Thus 50 CO remains and 50 CO₂ leaves separately.
The gate ratio requires 100 H₂, hence 60 H₂ before shift. Hydrogen
conservation leaves 40 + 120 − 100 − 1 = 59 water as wastewater.
Oxygen demand follows from (50 + 2×50 + 59 − 10 − 120)/2 = 39.5 O₂.

Calculated product is 50 CO + 100 H₂ + 1 N₂. Including all side streams,
the calculated atom checks are

- C in 100, out 50 + 50 = 100.
- H in 80 + 2×120 = 320, out 2×100 + 2×59 + 2×1 = 320.
- O in 10 + 120 + 2×39.5 = 209, out 50 + 2×50 + 59 = 209.
- S in 1, out 1 in acid gas.

Each closes at **100% calculated** by construction. For a screening
cold-gas efficiency on a dry **HHV** basis, assume 32 MJ/kg coal,
283 MJ/kmol CO and 286 MJ/kmol H₂ (**ASSUMED** rounded heating values).
Calculated export gas HHV divided by coal HHV is
(50×283 + 100×286)/(1,650×32) = **81.0%**. This excludes sensible heat,
imported steam and power. Thermal feasibility remains **OPEN**.

## Library overlap

- `asu-1` supplies oxygen conceptually. Check purity and pressure.
  `acid-gas-removal-1` models the included cold wash, so adapt it once
  and check its feed envelope. `sulfur-recovery-1` receives external
  acid gas subject to H₂S concentration.
- `syngas-residue-pox-1` uses vacuum residue and cannot represent coal
  slurry or ash handling directly. `hydrogen-1` reforms methane and
  `ammonia-1` uses natural gas. Both would need further conditioning
  for a coal route. `methanol-1` is a possible downstream loop pending
  feed qualification. In `coverage.yaml`, ammonia and hydrogen use
  `coal-gasification`, methanol uses `coal`. This intermediate alone
  completes none of those variants.
- [#893](893-carbon-monoxide.md) isolates CO from natural-gas partial
  oxidation. [#926](926-coal-liquefaction.md) hydrogenates coal to
  liquids. [#1109](1109-bio-sng.md) gasifies wood and methanates the
  gas. [#1187](1187-coal-pyrolysis.md) retains carbon in saleable char.

## Before opening a process folder

**OPEN** — Obtain a matched coal assay, moisture, HHV and ash fusion
data with measured oxygen demand, raw gas yield, methane, COS, fines
and slag carbon. Close the quench, steam, wastewater and energy balances.
Check shift equilibrium, acid-gas split, solvent losses, pressure drops
and compression against an actual buyer specification. Verify chapter
metadata and deployment of the proposed conditioning train.

**Keep P3** until one open operating case connects the coal assay to
a qualified gas delivery and credible utility demand.
