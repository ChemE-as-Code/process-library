# Vinyl chloride monomer by the balanced EDC process

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of a 300 kt/a balanced EDC/VCM unit with oxygen-based oxychlorination:
flowsheet, material and energy balance solved by core, and a preliminary gate-to-gate LCI per kg
of VCM. Until 2026-12-03 this entry was a manifest with a hand-written Tier 1 dataset; that
dataset is removed and its sources are kept in DESIGN.md (D-012).

## Route

About 90 % of the world's plants make VCM this way (LVOC BREF 2017, section 11.2.2):

1. **Direct chlorination** (R-101, high-temperature): ethylene and chlorine react in boiling EDC
   with FeCl3 at 393 K. 99.4 % of the chlorine gives EDC, 0.3 % 1,1,2-trichloroethane. The
   reaction heat distils the EDC in the heavy-ends column.
2. **Oxychlorination** (R-201): ethylene, the cracker's HCl and pipeline oxygen react over
   CuCl2/KCl on alumina in a multitubular fixed bed. Feed, conversion and by-products follow
   US 6 180 841 B1 Example 3: 99 % of the HCl converted, 99.12 % of the ethylene to EDC. The gas
   is recycled at 80 mol% ethylene with a small purge. The reactor raises 17.3 MW of MP steam.
3. **EDC purification**: the crude is quenched, condensed to 253 K and decanted, then passes the
   light-ends/drying column C-301 and the heavy-ends column C-302. The acidic water is
   neutralised and stripped.
4. **Cracking** (F-401): 55 % of the EDC per pass at 773 K and 2.3 MPa(a), 99 % to VCM and HCl.
   The HCl column C-401 returns all the HCl to oxychlorination. The VCM column C-402 gives 99.997
   wt% VCM and sends the unconverted EDC back to purification.
5. **Vents and residues**: the DC vent, the recycle-gas purge, the light ends (chloroethane,
   chloroprene) and the heavy ends (1,1,2-trichloroethane, chloral, purged EDC) are incinerated
   at 1373 K. Their HCl is neutralised with caustic soda.

Not modelled: air-based oxychlorination, fluidised beds, LTC, unbalanced units, the acetylene
route, catalytic cracking, and the recovery of the incinerator's HCl (DESIGN.md D-001).

## Key numbers (per t of VCM)

| | value | LVOC BREF (EU plants) |
|---|---|---|
| ethylene | 467 kg | 460-470 |
| chlorine (as Cl2) | 595 kg | 590 |
| oxygen | 130 kg | 130-140 |
| natural gas | 3.78 GJ | fuel 3.4-4.2 |
| steam import | 0.18 GJ (MP steam to C-402, D-016) | 0.3-1.7 GJ (with 0.43-3.5 GJ recovered) |
| electricity | 111 kWh | 110-210 |
| caustic soda (100 %) | 32.5 kg | named, not quantified |
| light + heavy residues, incinerated | 33 kg | 20-62 |
| direct CO2 (two stacks) | 264 kg | IPCC default 294; EU ETS best 10 % 171 |

The HCl balance closes: the cracker makes 609.5 kmol/h of HCl and all of it goes to
oxychlorination, which converts 99 %. The 28 kg/t of chlorine above stoichiometry leaves as NaCl:
the oxychlorination water's HCl and the incinerated residues' and vents' HCl (D-010).

## How it is built

- `process/flowsheet.yaml`: 5 blocks and 25 steps. Eight design specifications with three tears
  (HCl, recycle gas, unconverted EDC) are solved by `cheme process propagate`, which also writes
  the conversion duties of R-101, R-201 and R-401.
- `scripts/balance.py`: the other duties, the furnace's fuel and the mixers' temperatures
  (library ADR 0027). No property package of core covers these mixtures.
- `lca/`: the LCI written by `cheme assess lca --write`. Ethylene, chlorine, oxygen and caustic
  link to ethylene-1, chlor-alkali-1 and asu-1 in the Atlas.

## What is weak

- Every separator split, the reflux ratios, the cracking conversion and selectivity, and the
  furnace's loss are ASSUMED inside the sources' ranges.
- The oxychlorinator is the patent's fixed bed. Most plants run fluidised beds.
- The cracking heat from the ATcT data (+60 kJ/mol) is lower than the BREF's +71 (D-005).
- Both reaction heats are used in full, an idealisation (D-008); the only steam import is the
  1.85 MW (0.18 GJ/t) by which the DWSIM check's C-402 reboiler exceeds the hand balance (D-016).
- Fugitive EDC and VCM, storage, the incinerator's residual pollutants and the effluent's
  pollutants are declared exclusions, not estimated. The catalyst is a gap.

## Linking

- Consumer: `pvc-1`'s `feed:VCMF` links this dataset (`product:VCMP`), kg for kg (D-014).
- Feeds: `ethylene-1` (ethylene), `chlor-alkali-1` (chlorine and caustic), `asu-1` GOX (oxygen).
