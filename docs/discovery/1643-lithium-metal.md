# Lithium metal from molten lithium chloride (#1643)

**Use dry LiCl to cast lithium ingot as the reference boundary.** Start with a
diaphragm-free circulating LiCl–KCl cell. The patent [1] describes
lithium production at 45 A, 5 kA and 12 kA. Use the 12 kA case for electricity
because it is the largest lithium-only case with both voltage and current
efficiency. Use the 5 kA balance to estimate salt depletion per pass.

This is an unreviewed discovery brief for [#1643](https://github.com/ChemE-as-Code/process-library/issues/1643).
No process ID, plant design or calculation maturity has been approved.
Neither `coverage.yaml` nor the process index lists this metal route. The lithium
entry under solution polymerisation concerns a different product. On the issue
descriptions supplied, #1069 groups lithium compounds, #794 addresses recovery
and #1107 and #1112 concern battery materials. Keep metal production distinct.
A future butyllithium chloride return would need purification and acceptance
criteria before it could displace fresh LiCl.

## Route and gate choices

The issue’s index of [7] identifies the diaphragm cell as the dominant
industrial route and diaphragm-free and circulating-melt cells as minor
variants. The diaphragm keeps lithium and chlorine apart to limit
recombination [1]. Removing it simplifies the apparatus [1]. According to
the issue’s index of [7], the unlined diaphragm-free cell lasts longer but
uses more power. The power difference is unquantified here.

Use the diaphragm-free circulating cell as the reference because the open
patent [1] reports voltage, current efficiency and a mole balance across
its examples. The 30.04 kWh DC/kg Li estimate applies to the 12 kA patent
case for this minor variant and should not be treated as an industry average.
Before fixing the route, obtain publicly available diaphragm-cell data on
voltage, current efficiency and diaphragm life.

For the reference variant, circulation carries liquid lithium away from the
steel cathode. Withdraw chlorine separately at the graphite anode. Settle the
metal and salt under dry argon, skim the lighter metal for casting and return
the dense salt. This makes the separator recovery and circulation rate critical
to the choice. There is no matched industrial comparison here.

| Item per 1 t contained Li at the gate | Reference choice | Evidence or status |
| --- | --- | --- |
| Feed | Dry solid anhydrous LiCl and dry KCl make-up | ASSUMED pure for calculation. Water and Na limits open |
| Molten bath at inlet | About 69 mol % LiCl, balance KCl | ASSUMED from the LiCl-rich feed in [1], above the 58.5 mol % LiCl eutectic [2] |
| Cell temperature | 450 °C | 12 kA case [1] |
| Cell voltage | 7 V DC | 12 kA case [1] |
| Lithium current efficiency | 90 % | 12 kA case [1] |
| Utilities | Electricity and dry argon | ASSUMED blanket over separation, transfer and casting |
| Sold metal | Solid standard-grade ingot, 1 t Li equivalent | ASSUMED full recovery. Assay and residual Na guarantee open |
| Other outputs | Gaseous chlorine co-product and spent electrolyte purge | ASSUMED gate before chlorine compression. Purity and purge rate open |
| Capacity and operating hours | Annual tonnes and hours per year unknown | ASSUMED steady state, no annualisation |
| Geography | Generic site, no grid mix assigned | ASSUMED pending site and chlorine customer |

The 12 kA feed contains about 10 mole percentage points more LiCl than the
eutectic. The patent gives a possible drop from about 69 mol % LiCl at the
inlet to 56 mol % at the outlet [1]. The outlet depends on circulation.

Replenish consumed LiCl and monitor bath composition. KCl replaces carryover
and purge losses. The bath composition describes circulating inventory and
cannot determine the make-up rate. Rod, granule and foil are alternative sold
forms. Include shaping, scrap recovery and packaging in each respective
variant. Confirm sodium transfer and customer limits before claiming battery
or organolithium grade.

**Integrated feed option.** Move the inlet to solid lithium carbonate and
aqueous hydrochloric acid [3]. Neutralise by
Li₂CO₃ + 2 HCl → 2 LiCl + CO₂ + H₂O. Remove impurities, evaporate the
liquor, crystallise and dry LiCl before sealed transfer to the melt. Include
CO₂, condensate, residue and mother liquor purge at this wider boundary.
Acid strength, drying endpoint and heat duty remain open. Exclude brine and
spodumene processing, downstream organolithium synthesis and battery assembly
from both cases.

## Net mass and cell electricity

The cathode consumes one electron per lithium ion (Li⁺ + e⁻ → Li).
The anode releases two per chlorine molecule (2 Cl⁻ → Cl₂ + 2 e⁻).
The net reaction is **2 LiCl → 2 Li + Cl₂**. No catalyst is specified.
For this screen, ASSUMED lost current represents recombination back to LiCl.
It increases charge demand without creating a net salt loss.

Using conventional atomic weights [4] gives molar masses in g/mol of
6.94 for Li, 6.94 + 35.45 = 42.39 for LiCl and 2 × 35.45 = 70.90 for Cl₂.

- LiCl input = 42.39 / 6.94 = 6.10807 kg/kg Li, or 6,108.07 kg/t Li.
- Cl₂ output = 70.90 / (2 × 6.94) = 5.10807 kg/kg Li, or 5,108.07 kg/t Li.
- Relative error = |6,108.07 − 1,000 − 5,108.07| / 6,108.07 × 100 = 0.00 %.
  This closes the reacting streams only. Salt losses, vents and finishing
  losses still need measurements for a plant balance.

With the CODATA Faraday constant [5], the charge and energy follow directly.

1. Lithium amount = 1,000,000 / 6.94 = 144,092.22 mol.
2. Applied charge = 144,092.22 × 1 × 96,485.33212 / 0.90 ≈ 1.54475 × 10¹⁰ C.
3. DC work = charge × 7 V / (3.6 × 10⁶ J/kWh) ≈ 30,037 kWh/t,
   or **30.04 kWh DC/kg Li**.

For comparison, the 45 A case [1] at 6 V and 85–90 % efficiency gives
25.75–27.26 kWh DC/kg Li, below the 12 kA result.

Obtain metered AC consumption and output over the same campaign to test
scale-up. Rectifier losses, melt heating, cooling, gas treatment, drying and
finishing are outside the DC figure.

## Interfaces and review gates

Keep chlorine as a separate co-product. Confirm delivered quality, local demand
and comparable gate prices before applying the [system model](../system-model.md).
Allocation remains open and no displacement credit is taken. Compare chlorine
conditioning with `chlor-alkali-1` and the potential chlorine inlet of
`hydrogen-chloride-1` only. No exchange is booked.

Moisture contacting lithium can generate hydrogen and cause fire [6].
Segregate wet feed preparation and chlorine treatment from metal handling.
Review blanket failure, air ingress, hot salt containment, chlorine capture
and emergency scrubbing, including the resulting waste liquor. Qualify
electrode and lining life against corrosion and wear.

**Circulation at 5 kA.** The worked balance [1] uses 1 m³/h of circulating
salt and 0.2 m² of separator area. LiCl falls from 62.5 to 62.3 mol %.
Of the 18,518 mol/h of LiCl entering the cell, 167 mol/h reacts, or about
0.9 % per pass. Outputs are 167 mol/h Li and 83.5 mol/h Cl₂. The implied
current efficiency is 167 × 96,485.33212 / (5,000 × 3,600) ≈ 89.5 % [1, 5].
Confirm circulation, separator sizing and per-pass depletion at plant scale.

**Next deliverable after review** is a block flow diagram showing the salt
return, purge, gas outlets and optional dryer. Before balancing a PFD, obtain
cell pressure, residence time, recombination and other
side-current data, metal entrainment and overall recovery. Check molten-salt
activity and liquidus data for LiCl–KCl and measured Li solubility and phase
splits before selecting a property model. Capacity, product grade, feed gate
and site still require owner agreement.

## Source register

Public access below permits checking the cited facts. No rights to republish
source material are assumed. Patent disclosures are examples, with no assessment
of patent rights or commercial performance.

1. [US4617098A, Continuous electrolysis of lithium chloride into lithium metal](https://patents.google.com/patent/US4617098A/en).
   Public patent. The lithium-only LiCl–KCl cases cover 45 A, a 5 kA
   inlet and outlet mole balance with no stated voltage, and 12 kA across
   four 3 kA units. At 450 °C and 7 V, the last case reports 90 % current
   efficiency and 2.8 kg Li/h. Also used for bath composition, electrodes,
   circulation and separation. Excluded the Li–Ca alloy case.
2. [OSTI 12358, hydrodynamic simulation, PDF p. 5](https://www.osti.gov/servlets/purl/12358-sLVUaI/webviewable/#page=5).
   Public report excerpt read for the binary salt composition only.
   Reuse licence unverified.
3. [US20070148077A1](https://patents.google.com/patent/US20070148077A1/en).
   Public patent. Read the background excerpt on commercial chloride
   preparation from carbonate and acid.
4. [CIAAW, Atomic weights of the elements 2011, PDF p. 28](https://www.ciaaw.org/pubs/TSAW-2011.pdf#page=28).
   Conventional Li and Cl entries checked. IUPAC publication, facts only.
5. [NIST, CODATA 2022 Faraday constant](https://physics.nist.gov/cgi-bin/cuu/Value?f=).
   Public US government reference. Numerical entry checked.
6. [ILO/WHO, ICSC 0710, Lithium](https://www.inchem.org/documents/icsc/icsc/eics0710.htm).
   Fire and chemical hazard excerpts reviewed. Copyright retained by publishers.
7. [Ullmann’s, Lithium and Lithium Compounds, pub2](https://doi.org/10.1002/14356007.a15_393.pub2).
   Issue index only, §5.1 pp. 349–351, §5.2 uses, §6.1 chloride and §7 grades.
   Licensed chapter, not independently accessed or used for numerical inputs.
