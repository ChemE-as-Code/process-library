# Incineration of chlorinated EDC/VCM residues with hydrochloric acid recovery

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of the unit that burns the chlorinated light and heavy ends of an EDC/VCM
plant and recovers their chlorine as 30 wt% hydrochloric acid and their heat as MP steam (issue
#1486). The residues are those of node CL8 ("Chlorine recovery") of the Port of Rotterdam dataset
of Tan et al. (2024), CC BY 4.0 (NOTICE.md, tracker #1887). The entry has a flowsheet, a material
balance solved by core, an energy balance of the furnace, boiler, quench and absorber from a
script, and a preliminary gate-to-gate LCI per kg of acid. Needs cheme-as-code 1.17.0 or later.

## Route

The steps the LVOC BREF (2017, sections 11.2.2.6 and 11.4.3.5) describes for EU EDC/VCM sites
(complete combustion, a quench against PCDD/F, heat recovered as steam, HCl absorbed to acid,
caustic polishing). The BREF describes the quench as typically directly after the chamber; putting
the waste-heat boiler ahead of the quench is this design's choice (ASSUMED, DESIGN.md D-006):

1. **Incinerator** (F-101, with the FD fan K-101): 3.2 t/h of residues (mostly 1,2-dichloroethane
   and 1,1,2-trichloroethane) burn on air at 1200 C at the exit, with a natural-gas pilot. The
   organics burn out to CO2, water and HCl; 3.6 % of the chlorine leaves as Cl2 (Deacon
   equilibrium).
2. **Waste-heat boiler** (H-101): cools the gas to 500 C, above the PCDD/F de novo window, and
   raises 8.16 t/h of saturated steam at 1500 kPa(a).
3. **Quench** (Q-101): water takes the gas to saturation at 339 K, through the de novo window in
   under about 1 s (ASSUMED; the quench is not sized, D-006).
4. **HCl absorber** (C-101): a cooled falling-film absorber with a tails tower absorbs 99.9 % of
   the HCl into 6.8 t/h of 30 wt% hydrochloric acid.
5. **Caustic scrubber** (C-201) and **ID fan** (K-201): the rest of the HCl and the Cl2 go to NaCl
   and NaOCl in a bleed to wastewater treatment; the gas leaves at the medians of the LVOC BREF's
   combined EDC/VCM end-of-pipe data (Table 11.4).

## Key numbers (per kg of 30 wt% acid)

| | value |
|---|---|
| residue incinerated | 0.474 kg |
| MP steam exported | 1.20 kg (0.78 kWh) |
| caustic soda 50 wt% | 0.028 kg |
| natural gas | 0.0037 kg |
| electricity (fans) | 0.018 kWh |
| process water | 0.95 kg |
| fossil CO2 to air | 0.375 kg |
| chlorine fed recovered in the acid | 96.3 % |

The LCI allocates by exergy: about 42 % of the burdens to the acid and 58 % to the steam; the
residues are burden-free under the library's cut-off model (DESIGN.md D-003).

## Where it departs from node CL8

The node also burns an external tar and upgrades imported dilute acid, and makes anhydrous HCl for
oxychlorination; this design takes only the EDC/VCM residues and makes 30 wt% acid. It therefore
exports steam where the node imports it, and sets the air for a 1200 C furnace (9.6 % O2 dry)
instead of the node's 6.9 % O2. DESIGN.md D-002 lists every deviation.

## Files

- `process/`: design basis, materials, reactions, flowsheet, simulation modes, BFD and PFD.
- `scripts/balance.py`: the furnace, equilibrium, boiler, quench, absorber and scrubber balance
  (balance-output contract, library ADR 0027).
- `lca/`: goal and scope, mappings and the outputs of `cheme assess lca --write`.
- `DESIGN.md`: decisions D-001 to D-013, the assumptions register, open items.
