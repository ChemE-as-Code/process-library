# Epichlorohydrin by the allyl chloride route

Concept-stage design of one continuous train making 6250 kg/h (50 kt/a, ASSUMED basis) of
epichlorohydrin (ECH) from allyl chloride, chlorine and lime. Issue
ChemE-as-Code/process-library#1119. Public, CC BY 4.0. Research output, not engineering advice.

EPA documented commercial use of the allyl chloride route at Freeport and Norco in 1984.
The [plant records](../../deployments/epichlorohydrin.yaml) distinguish the glycerol route
at Map Ta Phut. The US sites' ring-closure bases remain OPEN. This design includes finishing,
which Shell carried out separately at Deer Park (DESIGN.md D-014).

## Route

1. Hypochlorination: allyl chloride and chlorine (as hypochlorous acid) in dilute water, 4.0 wt%
   dichlorohydrin, about 317 K, giving 2,3- and 1,3-dichloro-propanol, HCl and the by-products
   1,2,3-trichloropropane and a chloroether.
2. Slaking of quicklime to a 15 wt% milk of lime; neutralisation and ring closure to ECH and
   calcium chloride, 1.05 equivalents of lime.
3. Steam stripping of the ECH-water azeotrope (stripper, drying column), vacuum finishing column.
4. Wastes: a trichloropropane-rich organic phase and heavy ends to thermal oxidation, calcium
   chloride brine to wastewater treatment.

The glycerol (Epicerol type) route is recorded as the alternative in DESIGN.md D-001.

## Key figures (per kg of product, concept values from the balance; most splits ASSUMED)

- 0.984 kg allyl chloride, 0.911 kg chlorine, 0.693 kg CaO (pure basis), 35.4 kg process water.
- Yield on allyl chloride 84.1 mol%.
- 1.81 kWh of LP steam, 2.57 kWh to cooling water, 0.025 kWh electricity.
- 42.2 kg of brine (3.1 wt% CaCl2) and about 0.18 kg organic phase plus 0.004 kg heavy ends.

## Where things are

| Path | Contents |
|---|---|
| `DESIGN.md` | source register, decisions D-001..D-012, limits |
| `process/` | materials, reactions, flowsheet (propagated by `cheme process propagate`; the finishing column simulated by `cheme process simulate`), BFD and PFD, `simulation.yaml`, `simulation-run.json` |
| `scripts/balance.py` | heats, adiabatic temperatures and the duties outside the simulated column that the flowsheet cites |
| `equipment/equipment-list.yaml` | the ten main items |
| `lca/` | gate-to-gate LCI linked to allyl-chloride-1, chlor-alkali-1 and lime-1 |
| `tests/test_epichlorohydrin_1.py` (library root) | balance and consistency tests |

## Status

Maturity concept, validation unreviewed. The flowsheet is propagated; the vacuum finishing column C-302 is simulated in DWSIM
(Peng-Robinson with epichlorohydrin, the dichloropropanols and the chloroether registered as user-defined
compounds; DESIGN.md D-012, estimated heat capacities, PR unqualified for this system), and the other duties
come from the balance script (the electrolyte brine, the hypochlorination and the water columns are not
simulated). See DESIGN.md L-1 to L-7. Check with `cheme validate` and `cheme assess lca --check`.
