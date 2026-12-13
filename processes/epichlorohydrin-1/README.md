# Epichlorohydrin by the allyl chloride route

Concept-stage design of one continuous train making 6250 kg/h (50 kt/a, ASSUMED basis) of
epichlorohydrin (ECH) from allyl chloride, chlorine and lime. Issue
ChemE-as-Code/process-library#1119. Public, CC BY 4.0. Research output, not engineering advice.

## Route

1. Hypochlorination: allyl chloride and chlorine (as hypochlorous acid) in dilute water, 4.0 wt%
   dichlorohydrin, about 319 K, giving 2,3- and 1,3-dichloro-propanol, HCl and the by-products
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
- 1.56 kWh of LP steam, 2.39 kWh to cooling water, 0.025 kWh electricity.
- 42.2 kg of brine (3.1 wt% CaCl2) and about 0.18 kg organic phase plus 0.004 kg heavy ends.

## Where things are

| Path | Contents |
|---|---|
| `DESIGN.md` | source register, decisions D-001..D-010, limits |
| `process/` | materials, reactions, flowsheet (SIMULATED by `cheme process propagate`), BFD and PFD |
| `scripts/balance.py` | heats, adiabatic temperatures and duties the flowsheet cites |
| `equipment/equipment-list.yaml` | the ten main items |
| `lca/` | gate-to-gate LCI linked to allyl-chloride-1, chlor-alkali-1 and lime-1 |
| `tests/test_epichlorohydrin_1.py` (library root) | balance and consistency tests |

## Status

Maturity concept, validation unreviewed. DWSIM was tried but cannot run this system (its compound database lacks ECH and the
dichloropropanols; DESIGN.md D-011); the flowsheet is propagated and the duties come from the
balance script. See DESIGN.md L-1 to L-7. Check with `cheme validate` and `cheme assess lca --check`.
