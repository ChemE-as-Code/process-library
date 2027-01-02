---
stage: design-brief/v1
issue: 1222
gate: unaccepted
reviewed: false
process_id_reserved: false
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
  comparison: absent
  target: absent
---
# Propanal for merchant sale by ethylene hydroformylation

[Issue #1222](https://github.com/ChemE-as-Code/process-library/issues/1222) · P3 · Unreviewed discovery brief. Qualification pending. No process ID reserved.

Select **liquid propionaldehyde (propanal) at the plant gate**. This follows the
[aldehydes screening brief](835-propionaldehyde.md) and uses a tonne of contained
aldehyde so that comparisons do not depend on the water content of the shipment.
Stop after finishing and product testing. Oxidation to propionic acid (#1224),
hydrogenation to n-propanol (#1223) and condensation to trimethylolethane
(#1421) belong downstream.

## Evidence for the route

[Davy McKee, US 4287369 A](https://patents.google.com/patent/US4287369A/en),
column 1, lines 30–53, identifies Texas City as a commercial propionaldehyde
plant using gas recycle and vapour withdrawal. The Ponce example concerns
butyraldehyde. This establishes historical deployment of the route. **OPEN**
are current operation, capacity, catalyst recipe and whether Texas City
shipped finished aldehyde.

Select homogeneous rhodium with excess triphenylphosphine in an organic
liquid. [Union Carbide, US 4247486 A](https://patents.google.com/patent/US4247486A/en),
final paragraph before the claims and claim 1, connects the cyclic process
to ethylene and gives a broad operating envelope for several olefins.
It covers approximately 50–140 °C and total pressure below about 400 psia.
Ethylene-specific set points, gas partial pressures and measured yields
remain **OPEN**. The claim limits cannot establish Texas City operating conditions.

## Battery limits and separation

1. Receive ethylene and synthesis gas. Include final purification, compression
   and gas ratio adjustment. Feed production stays upstream.
2. Contact the gases with the cooled catalyst solution. Ethylene is symmetric,
   so either orientation gives the same aldehyde and no normal/iso split is needed.
3. Use the gas loop above to carry propanal overhead, condense crude liquid
   and recompress uncondensed reactants. Retain the catalyst in the reactor.
   This avoids continuously distilling product from a circulating catalyst solution.
4. **ASSUMED** purge some gas to control inert and ethane accumulation.
   Bleed heavy condensation products from the liquid loop and account separately
   for spent catalyst sent for metal recovery and fresh rhodium and ligand makeup.
5. **ASSUMED** strip dissolved gases from the condensate, recycle recoverable
   gas and distil the liquid to recover propanal overhead. Send high boilers
   to residue handling. Keep this bottoms stream separate from the catalyst bleed.
   Check water and light impurities before release to product storage.

## Sale specification and library demand

[Eastman sales specification 00436-7](https://www.eastman.com/supplemental/salespecs/71000129.pdf),
page 1, analytical requirements, establishes a merchant grade with separate
assay, water and acidity checks. **ASSUMED** screen for at least 99.0 wt%
propanal, consistent with the earlier library scenario. **OPEN** are the
agreed grade limits and test methods, including acceptance of other aldehydes
and aldol products. Assay alone cannot qualify a shipment. Verify separation
and any water adjustment against the selected grade before sizing the column.

The library already models propionaldehyde as a chain-transfer agent in
`ldpe-1` (`processes/ldpe-1/DESIGN.md`, D-005, 2.7 kg per tonne of pellets).
Confirm the polymer producer's impurity tolerances before replacing its
generic inventory proxy.

## Theoretical inputs per tonne of contained propanal

For C₂H₄ + CO + H₂ → C₃H₆O, each feed contributes one mole per mole of
product. Using [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm)
(rows H, C and O, respectively 1.008, 12.011 and 15.999), the product
molar mass is 58.080 kg/kmol. Multiply each feed molar mass by
1,000 / 58.080 kmol to obtain the following calculated quantities.

| Feed | kg/kmol | Ideal kg | Potential library supply (see each process README) |
| --- | ---: | ---: | --- |
| Ethylene | 28.054 | 483.02 | Steam cracking in `ethylene-1` |
| Carbon monoxide | 28.010 | 482.27 | Mixed gas from vacuum residue partial oxidation in `syngas-residue-pox-1` |
| Hydrogen | 2.016 | 34.71 | Same gas, with possible makeup from methane reforming in `hydrogen-1` |

The ideal inputs sum to 1,000 kg. Credit hydrogen in the mixed gas before
adding makeup. Check residual sulphur, CO₂ and the delivered H₂/CO ratio
against catalyst and purge requirements. Supplier compatibility is **OPEN**.

**Actual fresh consumption is OPEN.** Internal recycle cancels across the
plant boundary. Quantify ethylene hydrogenation to ethane, propanal loss to
propanol and aldol products, purge composition and finishing recovery to
close the balance. Single-pass conversion alone cannot determine purchases.
A measured balance, catalyst losses, condenser phase split, column performance
and utility duties are still needed for a process model.
