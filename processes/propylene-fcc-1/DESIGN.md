# FCC propylene recovery • design decisions

Tier 2 concept, issue #3132, unreviewed. The [IEA report](https://www.iea.org/reports/the-future-of-petrochemicals)
(2018, Figure 2.11, read) identifies refining as a source of propylene. No market share
is inferred.

Other sources read on 2027-01-02, facts only:

- REF BREF: Barthe et al. (2015), Refining of Mineral Oil and Gas, EUR 27140 EN, in the
  [INERIS copy](https://aida.ineris.fr/sites/default/files/documents-bref/REF_BREF_2015.pdf)
  (the JRC site was out of service). Sections 2.12 (pp. 76 to 77), 2.18 (p. 99), 2.20
  (pp. 104 to 105), 3.12 (p. 191) and 3.20 (p. 209).
- Olujić et al. (2008), Chem. Biochem. Eng. Q. 22(4), 383 to 392,
  [open PDF](https://hrcak.srce.hr/file/48521), Table 1 and pp. 386 to 387.
- Hugill, van Dorst and de Jong (2007), ECN-M--07-118,
  [open PDF](https://publications.tno.nl/publication/34630969/cz971p/m07118.pdf), Table 1.

OPEN: no open paper or plant figure was found that gives reflux, stages and compressor power
together for a recovery unit on FCC LPG.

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

A101 is an amine wash for residual H2S followed by caustic extraction of mercaptans with
regeneration of the caustic by air (Merox type). The REF BREF names this order for a gas plant
without enough upstream treatment (section 2.12, p. 77). Extraction takes the sulfur out, while
sweetening would leave it in the product as disulphides (section 2.20, p. 104). For FCC propene
and butene going to a catalyst it lists caustic, amine, a water wash and a dryer
(section 2.18, p. 99), so a real unit needs the last two as well. The upstream model already puts all H2S and C2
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
The base case of Olujić et al. is close to this column: 182 ideal stages for a saturated liquid
feed of 50 mol% propylene, split into 99.5 mol% overhead and 4 mol% propylene in the bottoms
(3.6 mol% here). They state that commercial splitters take 40 to 95 mol% feeds and usually
recover more than 98% of the propylene, which covers the ASSUMED 98.5%.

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

Checks. The PDH splitter's compressor takes 12,555 kW for 60.0 t/h, 209 kWh/t, against 203 here
at the same reflux. The compression ratio matters more: Hugill et al. use 1.62, as here, but the
plant behind Olujić's base case compresses from 9.15 to 18.34 bar, a ratio of 2.0. With that
ratio the same formula gives 2,480 kW, or 300 kWh/t of product. Treat 203 as the low end.

## D-004 • Inventory

Use energy allocation consistent with fcc-1 for refinery products with fuel value,
avoiding dependence on spot prices. ASSUMED 45.78 MJ/kg for matching PDH
product (D-011) and parent LPG proxy 47.3 MJ/kg for both remaining cuts
(fcc-1 D-010, IPCC 2006 vol. 2 table 1.2 via that entry). Propylene receives
22.1% of common burdens. Atlas links S1 kg for kg to fcc-1, steam as heat,
electricity and cooling via shared mappings. ASSUMED 20 years as in mtbe-tba-1
for generic service life. Construction, leaks and polishing supplies are excluded.

The propane cut is registered as LPG, not as propane. Registered as propane it became the only
Atlas propane supplier, and the library fed it to propylene-pdh-1, which buys field propane.

The Atlas takes this entry as the fluid catalytic cracking route of the propylene production
mixes of China and the United States (markets/propylene.yaml), where the route was a gap.

## D-005 • Benchmarks and treating wastes

The nearest open range is REF BREF section 3.12 (p. 191), gas separation processes per tonne of
feed: 300 to 400 kg steam and 15 to 20 kWh. Both values here fall **outside**:

- Steam about 203 kg/t, below. Only the depropaniser is heated by steam. Light ends and C5+ are
  already removed in fcc-1, and the regeneration of the amine is not counted (OPEN).
- Electricity about 46 kWh/t, above. All of it drives the splitter's heat pump, which the BREF
  does not name among these processes.

The yield, 0.227 kg product per kg LPG, has no open plant figure. It follows from the feed's
propylene and the ASSUMED recovery.

Spent caustic from product treating is 0.05 to 1.0 kg per tonne of feed (section 3.20, p. 209),
at most about 36 kg/h here. Amounts for this LPG, and for the amine and caustic make-up, need a
sulfur assay, so they stay OPEN and outside the inventory.
