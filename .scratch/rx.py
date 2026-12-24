fib=__import__('sys').argv[1]
open('processes/bioethanol-sugarcane-1/process/reactions.yaml','w').write(f'''# Reactions of the sugarcane distillery (DESIGN.md D-008, D-011). Schema: `cheme schema
# process-reactions`.
#
# Conversion models, not kinetics: a fraction of the key component's inlet flow of the step.
# Heats of reaction from formation enthalpies at 298.15 K: sucrose (s) -2226.1, fructose (s) -1265.6,
# ethanol (l) -277.03, glycerol (l) -669.6, acetic acid (l) -483.58, water (l) -285.825, water (g) -241.822, CO2 (g) -393.474, NO2 (g) +34.017 kJ/mol from
# the `chemicals` 1.5.2 package (SRC-8). The package has no solid glucose: fructose stands for all of HEX (ASSUMED, D-008);
# heats of solution are left out.
schema: cheme/reactions/v1
kind: reactions
reactions:
  - id: INV
    title: Inversion of sucrose to glucose and fructose (yeast invertase)
    equation: "SUC + H2O -> 2 HEX"
    stoichiometry: {{SUC: -1, H2O: -1, HEX: 2}}
    phase: liquid
    conversion: {{key: SUC, value: 1.0, provenance: assumed, source: "ASSUMED complete: the invertase is fast against the 6 to 10 h of the fermentation (D-008)"}}
    heat_of_reaction: {{value: -19275, provenance: assumed, source: "formation enthalpies of the crystalline sugars and liquid water, per kmol of sucrose (D-008)"}}
    catalyst: "invertase of Saccharomyces cerevisiae"
    sources: ["D-008"]
  - id: FERM
    title: Ethanol fermentation of the hexoses by yeast
    equation: "HEX -> 2 ETOH + 2 CO2B"
    stoichiometry: {{HEX: -1, ETOH: 2, CO2B: 2}}
    phase: liquid
    conversion: {{key: HEX, value: 0.88, provenance: assumed, source: "with the ethanol of GLYC (a quarter of its 0.08) the yield is 0.90 of the theoretical 0.511 g/g: SRC-6 Table 2 gives 88.9 to 90.5 % for fed-batch, its Table 1 90 to 92 % for Brazil (D-008)"}}
    heat_of_reaction: {{value: -75408, provenance: assumed, source: "formation enthalpies at 298.15 K, per kmol of hexose, fructose's (D-008)"}}
    catalyst: "Saccharomyces cerevisiae, recycled, 32 to 35 C (SRC-4)"
    sources: ["SRC-4, section 3.3", "SRC-6, Tables 1 and 2"]
  - id: GLYC
    title: Glycerol and acetate by-product formation (redox-balanced net reaction)
    equation: "2 HEX + H2O -> 2 GLY + HAC + ETOH + 2 CO2B"
    stoichiometry: {{HEX: -2, H2O: -1, GLY: 2, HAC: 1, ETOH: 1, CO2B: 2}}
    phase: liquid
    conversion: {{key: HEX, value: 0.08, provenance: assumed, source: "SRC-4 section 4.1.1: 5 to 8 % of the sugars diverted into glycerol; the upper end, with the acetate that balances the redox (D-008)"}}
    heat_of_reaction: {{value: -69733, provenance: assumed, source: "formation enthalpies at 298.15 K, per kmol of reaction (D-008)"}}
    catalyst: "Saccharomyces cerevisiae"
    sources: ["SRC-4", "D-008"]
  - id: GROW
    title: Yeast growth (dry matter lumped as hexosan)
    equation: "HEX -> YST + H2O"
    stoichiometry: {{HEX: -1, YST: 1, H2O: 1}}
    phase: liquid
    conversion: {{key: HEX, value: 0.015, provenance: assumed, source: "ASSUMED so that the growth replaces the 7.5 % of the yeast lost at the centrifuges at 11 % wet cells in the wine (SRC-4: 10 to 14 %, growth 5 to 10 % a cycle) (D-008)"}}
    heat_of_reaction: {{value: 0, provenance: assumed, source: "ASSUMED zero: a lumped formula without a formation enthalpy (D-008)"}}
    catalyst: "Saccharomyces cerevisiae"
    sources: ["D-008"]
  - id: CFIB
    title: Combustion of the fibre
    equation: "FIB + 6 O2 -> 6 CO2B + 5 H2O"
    stoichiometry: {{FIB: -1, O2: -6, CO2B: 6, H2O: 5}}
    phase: vapor
    conversion: {{key: FIB, value: 1.0, provenance: assumed, source: "ASSUMED complete; the unburnt carbon of the ash is not counted (D-011)"}}
    heat_of_reaction: {{value: -{fib}, provenance: assumed, source: "scripts/balance.py: set so that the wet bagasse has the lower heating value of SRC-3 Table 1 (7565 kJ/kg at 50 % moisture), water as vapour (D-011)"}}
    catalyst: none (combustion)
    sources: ["SRC-3 Table 1"]
  - id: CNSO
    title: Combustion of the organic non-sugars in the bagasse
    equation: "NSO + 6 O2 -> 6 CO2B + 5 H2O"
    stoichiometry: {{NSO: -1, O2: -6, CO2B: 6, H2O: 5}}
    phase: vapor
    conversion: {{key: NSO, value: 1.0, provenance: assumed, source: "ASSUMED complete (D-011)"}}
    heat_of_reaction: {{value: -{fib}, provenance: assumed, source: "as the fibre (D-011)"}}
    catalyst: none (combustion)
    sources: ["D-011"]
  - id: CSUC
    title: Combustion of the sucrose left in the bagasse
    equation: "SUC + 12 O2 -> 12 CO2B + 11 H2O"
    stoichiometry: {{SUC: -1, O2: -12, CO2B: 12, H2O: 11}}
    phase: vapor
    conversion: {{key: SUC, value: 1.0, provenance: assumed, source: "ASSUMED complete (D-011)"}}
    heat_of_reaction: {{value: -5155630, provenance: assumed, source: "formation enthalpies at 298.15 K, water as vapour"}}
    catalyst: none (combustion)
    sources: ["stoichiometry"]
  - id: CHEX
    title: Combustion of the reducing sugars left in the bagasse
    equation: "HEX + 6 O2 -> 6 CO2B + 6 H2O"
    stoichiometry: {{HEX: -1, O2: -6, CO2B: 6, H2O: 6}}
    phase: vapor
    conversion: {{key: HEX, value: 1.0, provenance: assumed, source: "ASSUMED complete (D-011)"}}
    heat_of_reaction: {{value: -2546176, provenance: assumed, source: "formation enthalpies at 298.15 K, water as vapour"}}
    catalyst: none (combustion)
    sources: ["stoichiometry"]
  - id: NOX
    title: Nitrogen oxides, written from the air's nitrogen
    equation: "N2 + 2 O2 -> 2 NO2"
    stoichiometry: {{N2: -1, O2: -2, NO2: 2}}
    phase: vapor
    conversion: {{key: N2, value: 7.5230e-5, provenance: assumed, source: "set for 0.6 kg of NOx per t of wet bagasse (SRC-5 Table 1.8-1: 1.2 lb/ton, uncontrolled, rating C), counted as NO2 (ASSUMED); the fuel's nitrogen is not represented, so it is taken from the air (D-011)"}}
    heat_of_reaction: {{value: 68034, provenance: assumed, source: "formation enthalpy of NO2, per kmol of N2"}}
    catalyst: none (combustion)
    sources: ["SRC-5, Table 1.8-1"]
''')
