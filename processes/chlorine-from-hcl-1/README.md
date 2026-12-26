# Chlorine from by-product hydrogen chloride by catalytic oxidation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage plant that turns the by-product hydrogen chloride of a TDI plant back into chlorine
with oxygen (the Deacon reaction, 4 HCl + O2 = 2 Cl2 + 2 H2O), issue #1487. It takes the 11.0 t/h of
HCl of the library's `tdi-1` and makes 85.6 kt/a of liquid chlorine. Hydrochloric acid electrolysis,
the other route from HCl, is not covered. Needs cheme-as-code 1.17.0 or later.

## Route

1. **Feed**: a carbon guard bed takes out the solvent trace; the HCl is compressed to 550 kPa(a).
2. **Oxidation** (R-101): supported ruthenium oxide in a salt-cooled fixed bed, HCl/O2 = 2, 85 % HCl
   conversion per pass at 583 K outlet. The equilibrium there allows 93 %.
3. **HCl absorption and recovery** (C-101, C-201, C-202): the unreacted HCl is absorbed, desorbed
   under pressure and returned; a vacuum column removes the water of reaction.
4. **Drying** (C-301) with 98 wt% sulfuric acid.
5. **Compression and liquefaction** (K-301, C-401): 1600 kPa(a), chilled water and -30 C brine, oxygen
   stripped to 0.08 %.
6. **Oxygen recycle and purge** (C-501): 1.6 % of the recycle is purged and scrubbed with caustic soda.

## Key numbers (per kg of chlorine)

| | value | stoichiometry |
|---|---|---|
| hydrogen chloride | 1.030 kg | 1.029 kg |
| oxygen | 0.231 kg | 0.226 kg |
| water of reaction, to wastewater treatment | 0.251 kg | 0.254 kg |
| electric power, refrigeration included | 0.102 kWh | |
| LP steam | 0.183 kWh | |
| sulfuric acid 98 wt% | 0.015 kg | |
| chlorine purity | 99.9 mol% | |

The carbon footprint depends almost entirely on the burden given to the HCl: 2.69 kg CO2e per kg with
tdi-1's mass allocation, 0.13 with burden-free HCl (screening, DESIGN.md D-012).

The conversion, the purity and the ranges of the conditions are cited; the set points inside the
ranges and most separation efficiencies are assumed. No vapour-liquid model of hydrochloric acid was
available, so the duties of the acid columns are estimates, and DWSIM was not run.

## Files

- `process/`: design basis, materials, reactions, flowsheet, BFD and PFD.
- `scripts/balance.py`: the balance of the whole plant (balance-output contract, library ADR 0027).
- `scripts/check_equilibrium.py`: the conversion against the equilibrium (library ADR 0069).
- `scripts/check_product_liquid.py`: the liquid chlorine's bubble point and the product cooler's duty.
- `lca/`: goal and scope, mappings and the outputs of `cheme assess lca --write`.
- `DESIGN.md`: decisions D-001 to D-014, chlorine safety and materials (D-011), limits, open items.
