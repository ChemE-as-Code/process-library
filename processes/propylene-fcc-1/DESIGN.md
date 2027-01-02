# FCC propylene recovery • design decisions

Tier 2 concept, issue #3132, unreviewed. The [IEA report](https://www.iea.org/reports/the-future-of-petrochemicals)
(2018, Figure 2.11, read) identifies refining as a source of propylene. No market share
is inferred. The REF BREF (2015) [PDF link](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/REF_BREF_2015.pdf)
returned a service outage. Its treating and consumption sections remain OPEN, as does
independent verification against an open recovery plant or splitter paper.

## D-001 • Capacity and boundary

Take all of [fcc-1](../fcc-1/process/flowsheet.yaml) S23, product:LPG, 36,463.8 kg/h
at 1600 kPa(a) and 313.15 K, for its ASSUMED 8000 h/a to avoid a storage imbalance.
The underlying [Jechura (2019) FCC example](https://people.mines.edu/jjechura/wp-content/uploads/sites/120/2019/02/CBEN409_07_Catalytic_Cracking.pdf)
(slide 16, read) at 72 vol% conversion gives propylene at about 23% of LPG mass.
The tie-in uses the actual library balance, including its rounding, rather than rescaling
the example. Mole fractions before normalisation are 0.280030 propylene, 0.114531 propane,
0.210866 isobutane, 0.0768654 n-butane and 0.317707 butylenes represented by 1-butene.
Component identities, molar masses and boiling points follow fcc-1 process/materials.yaml.
The script divides the feed mass by the sum of mole weights times molar masses.

## D-002 • Product cuts and separation checks

A101 is an ASSUMED amine wash for residual H2S followed by caustic extraction for
mercaptans to protect the product. The upstream model already puts all H2S and C2
in dry gas and has no mercaptans. Hence no deethaniser, no reaction and unchanged
hydrocarbons. Actual sulfur removal, solvent regeneration, spent caustic, drying,
diolefins and trace catalyst poisons are OPEN. Revisit the train on a real assay.

C101 sends C3 overhead and C4 to alkylation (52.5 mol% olefins). ASSUMED sharp
cut for a first inventory given the boiling point gap. At 313.15 K the pure propane
and isobutane vapour pressures are 1.37 and 0.531 MPa (thermo 0.6.1 Chemical.Psat,
chemicals 1.5.2, evaluated here). Use their ratio rounded down to 2.5 as an ASSUMED
constant relative volatility of the closest keys. The binary screen in scripts/balance.py
uses 0.9999 and 0.0001 C3 fractions as finite proxies for complete separation.
Minimum reflux is 1.69. ASSUMED reflux 3 gives margin for volatility variation and
requires 32 ideal contacts. Real leakage into both products remains OPEN.

C102 follows [propylene-pdh-1 D-009 and D-014](../propylene-pdh-1/DESIGN.md)
(#1978, read). ASSUMED same 98.5% propylene recovery and 99.6 mol% overhead target
to clear 99.5 mol% with a small margin. Propane carryover follows from purity.
The 96.43 mol% propane bottoms go to the LPG pool. Each outlet is obtained by
component subtraction so both C and H close without a loss term.

Retain 175 equilibrium stages and 20.5 mol reflux per mol distillate. The PDH
minimum of 18.7 belongs to its flashed feed. Here the C3 feed is 70.97 mol%
propylene. For screening assume saturated liquid, neglecting flash after letdown
to isolate the effect of composition. The script intersects the feed vertical with
the equilibrium curve for the minimum, then steps from the total condenser down
the rectifying and stripping lines to the bottoms. At constant relative volatility
1.10 (PDH top) minimum reflux is 13.88 and 155 contacts suffice. At 1.19
(PDH feed) these fall to 7.30 and 64. This is a feasibility screen. Feed enthalpy,
pressure-dependent equilibrium and actual tray efficiency remain OPEN.

## D-003 • Utilities

ASSUMED 1600 kPa through C101, negligible line losses and cooled C4 at feed
temperature for transfer. Use 450 kPa(a) steam and 298.15 to 308.15 K water
as generic site headers (mtbe-tba-1 D-007). Approximate C101 duty by four times
overhead molar flow times 14 MJ/kmol, ASSUMED rounded up from propane's
13.54 MJ/kmol at 313.15 K (thermo 0.6.1 Chemical.Hvapm). Match condenser
plus cooling to reboiler heat, neglecting sensible differences.

High reflux makes overhead heat reuse attractive. ASSUMED PDH D-009 conditions
for comparable end compositions, 1000 kPa top at 292.5 K, 1100 kPa bottom at
303.9 K, recompression to 1601 kPa to condense above the bottoms. Allow slight
subcooling to 310.15 K for liquid product transfer at 1600 kPa. Estimate work
as (R+1) times distillate molar rate times RT ln(1.601) divided by 0.80
(ASSUMED effective isothermal efficiency using the PDH compressor efficiency
as proxy). Internal condensation supplies boilup. With no net sensible change
trim cooling rejects the work. Heat exchange approach, pump loads and losses
are OPEN. Electricity is a compressor-only estimate.

## D-004 • Inventory

Use energy allocation consistent with fcc-1 for refinery products with fuel value,
avoiding dependence on spot prices. ASSUMED 45.78 MJ/kg for matching PDH
product (D-011) and parent LPG proxy 47.3 MJ/kg for both remaining cuts
(fcc-1 D-010, IPCC 2006 vol. 2 table 1.2 via that entry). Propylene receives
22.1% of common burdens. Atlas links S1 kg for kg to fcc-1, steam as heat,
electricity and cooling via shared mappings. ASSUMED 20 years as in mtbe-tba-1
for generic service life. Construction, leaks and polishing supplies are excluded.
The unallocated yield is 0.227 kg/kg LPG and compressor use 203 kWh/t product.
Both benchmarks lack a comparable open range. No inside/outside claim is possible.
