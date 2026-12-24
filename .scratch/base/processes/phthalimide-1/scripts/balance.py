"""What core cannot calculate in the phthalimide plant (DESIGN.md D-005 to D-008).

cheme process propagate computes the streams and the duty of the conversion step R101 (Q1, from
the declared heat of reaction of process/reactions.yaml, core ADR 0059). This script gives, from
the streams propagate wrote and one enthalpy table (below), what no model of core gives:

- Q2 and Q9, E101: the anhydride melt S2 heated from 433.15 to 513.15 K on the tempered oil of
  the tubes' jacket (Q2) and from 513.15 to 533.15 K on hot oil (Q9);
- Q3 and Q10, E103: the ammonia superheated from saturated vapour at 750 kPa(a) to 513.15 K on
  the tempered oil (Q3) and to 533.15 K on hot oil (Q10), at 600 kPa(a);
- Q4, V101: the receiver: the phthalimide and anhydride that leave as vapour (S12) evaporated
  at 538.15 K, plus 15 kW of heat losses of the jacketed receiver, melt lines and tracing and
  the hot-oil circuit, ASSUMED (D-008);
- Q5, E102: the ammonia S5 evaporated from liquid at 240.15 K to saturated vapour at 750 kPa(a),
  heated by the quench liquor (D-008);
- Q6, E201: the off-gas S12 quenched to 313.15 K (the steam condensed, the phthalimide and the
  anhydride to solid, the ammonia's heat of solution not counted), plus the circulation pump's
  power P4, less what E102 takes (Q5): the liquor cooler on cooling water;
- Q7, X101: the melt S10 solidified and cooled from 538.15 to 323.15 K on the flaker drum;
- Q8, D201: the cake S16 dried: its water evaporated to saturated vapour at 373.15 K and the
  solid heated to 353.15 K (LP steam; the dryer's own losses not counted);
- the temperatures of the centrifuge outlets S15 and S16 (the slurry S13 at 313.15 K mixed with
  the wash water S14 at 298.15 K) and of the product S19 (flakes S11 at 323.15 K and the dried
  phthalimide S18 at 353.15 K), each mixed adiabatically at the heat capacities CP below.

It also prints R101's duty from the same table as a cross-check of core's, whose surplus after
Q2 and Q3 core writes on Q1, the tempered-oil cooler (core takes
ammonia and water from the ideal-gas data of materials.yaml, Poling's cp, the table from
CoolProp; they agree within 0.1 kW).

Run: `cheme run scripts/balance.py`, after `cheme process propagate --fill`. With
BALANCE_OUTPUT set it writes the values the flowsheet cites (library ADR 0027).

Enthalpy table (kJ/kmol, the elements at 298.15 K; DESIGN.md D-008, source register SRC-4 to
SRC-8; single values with the package and method named, library ADR 0037), computed once with
chemicals 1.5.2, thermo 0.6.1 and CoolProp 8.0.0 and written down here:
- phthalimide (PI): from the crystal, dHf -318.0 kJ/mol (Ribeiro da Silva et al. 2006, static
  bomb calorimetry); solid heat capacity thermo LASTOVKA_S (an estimation); fusion 28.6 kJ/mol
  at the melting point 511.15 K (Cantor 1978, DSC, as NIST WebBook gives it); liquid heat
  capacity thermo DADGOSTAR_SHAW (an estimation). Gas: the crystal plus the sublimation
  enthalpy at 298.15 K, 106.3 kJ/mol (Ribeiro da Silva et al. 2006 via NIST WebBook), plus
  thermo's ideal-gas heat capacity (method JOBACK, an estimation). The heat of vaporization
  they imply at 538.15 K is 70.3 kJ/mol.
- phthalic anhydride (PA): gas dHf -371.4 kJ/mol (CRC via chemicals) and thermo's ideal-gas heat
  capacity (LASTOVKA_SHAW); liquid = gas less the heat of vaporization (thermo DIPPR_PERRY_8E);
  solid (only as the small residue in the slurry, cake and product) dHf -460.1 kJ/mol (CRC) and
  160 J/(mol K) (thermo CRCSTD), constant. The liquid at 298.15 K lies 25.1 kJ/mol above the
  solid, near the anhydride's fusion enthalpy, a check of the two paths.
- ammonia and water: ATcT gas dHf (-45.558 and -241.822 kJ/mol, via chemicals) plus CoolProp's
  reference equations of state (ammonia: Gao et al. 2020; water: IAPWS-95) from the ideal gas
  at 298.15 K and 1 kPa(a); "ig" is the gas at 1 kPa(a), so near the ideal gas.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

H = {  # kJ/kmol (see the docstring)
    ("PA", "l", 433.15): -408556.2,
    ("PA", "l", 513.15): -388784.6,
    ("PA", "l", 533.15): -383405.7,
    ("PA", "l", 538.15): -382034.1,
    ("PA", "g", 538.15): -325419.6,
    ("PA", "s", 313.15): -457700.0,
    ("PA", "s", 323.15): -456100.0,
    ("PA", "s", 353.15): -451300.0,
    ("PI", "l", 533.15): -240610.7,
    ("PI", "l", 538.15): -239253.7,
    ("PI", "g", 538.15): -168921.0,
    ("PI", "s", 313.15): -315756.1,
    ("PI", "s", 323.15): -314197.8,
    ("PI", "s", 353.15): -309219.6,
    ("NH3", "l", 240.15): -71137.3,  # liquid, 800 kPa(a)
    ("NH3", "sat_v", 289.04): -46850.5,  # saturated vapour, 750 kPa(a)
    ("NH3", "g", 513.15): -37333.7,  # 600 kPa(a)
    ("NH3", "g", 533.15): -36469.3,  # 600 kPa(a)
    ("NH3", "ig", 533.15): -36347.8,
    ("NH3", "ig", 538.15): -36132.7,
    ("NH3", "ig", 313.15): -45021.6,
    ("H2O", "ig", 533.15): -233716.6,
    ("H2O", "ig", 538.15): -233538.6,
    ("H2O", "l", 313.15): -284697.1,  # 101.325 kPa(a)
    ("H2O", "l", 298.15): -285823.2,  # 300 kPa(a)
    ("H2O", "sat_v", 373.15): -239515.6,
}
CP = {  # kJ/(kmol K), for the adiabatic mixing near 300 to 350 K only
    "H2O": 75.3,  # liquid, CoolProp IAPWS-95 at 305 K
    "PI": 157.0,  # solid, thermo LASTOVKA_S between 305 K (149.3) and 338 K (165.8)
    "PA": 160.0,  # solid, thermo CRCSTD
    "NH3": 80.0,  # dissolved, ASSUMED near the liquid's (CoolProp: 81 at 298 K); 0.05 wt% of S15
}
LOSSES = 15.0  # kW, ASSUMED (D-008)
T_PRE = 513.15  # K, the feeds' preheat on the tempered oil, 15 K below its 528 K (ASSUMED, D-008)


def _flowsheet() -> dict:
    return yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text())


def _materials() -> dict:
    data = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text())
    return {c["id"]: c for c in data["components"]}


def _stream(fs: dict, sid: str) -> dict:
    return next(s for s in fs["streams"] if s["id"] == sid)


def _kmol(fs: dict, comps: dict, sid: str) -> dict[str, float]:
    """kmol/h of each component of stream sid (design case)."""
    state = _stream(fs, sid)["state"]["design"]
    flow = state["flow"]["value"]
    comp = state["composition"]
    values = comp["values"]
    if comp["basis"] == "mole_fraction":
        mean = sum(x * comps[c]["molar_mass"] for c, x in values.items())
        return {c: flow * x / mean for c, x in values.items()}
    return {c: flow * x / comps[c]["molar_mass"] for c, x in values.items()}


def _h(n: dict[str, float], states: dict[str, tuple[str, float]]) -> float:
    """kW: the enthalpy flow of n (kmol/h) with each component in its (phase, T) state."""
    return sum(v * H[(c, *states[c])] for c, v in n.items() if v > 0.0) / 3600.0


def _mix(parts: list[tuple[dict[str, float], float]]) -> float:
    """K: the adiabatic mixing temperature of (kmol/h, K) parts at the constant CP."""
    heat = sum(n * CP[c] * t for comp, t in parts for c, n in comp.items())
    cap = sum(n * CP[c] for comp, _ in parts for c, n in comp.items())
    return heat / cap


def main() -> None:
    fs, comps = _flowsheet(), _materials()
    s2, s5 = _kmol(fs, comps, "S2"), _kmol(fs, comps, "S5")
    s8, s9 = _kmol(fs, comps, "S8"), _kmol(fs, comps, "S9")
    s10, s11, s12 = _kmol(fs, comps, "S10"), _kmol(fs, comps, "S11"), _kmol(fs, comps, "S12")
    s13, s14 = _kmol(fs, comps, "S13"), _kmol(fs, comps, "S14")
    s16, s17, s18 = _kmol(fs, comps, "S16"), _kmol(fs, comps, "S17"), _kmol(fs, comps, "S18")
    p4 = next(s for s in fs["streams"] if s["id"] == "P4")["state"]["design"]["duty"]["value"]

    q2 = _h(s2, {"PA": ("l", T_PRE)}) - _h(s2, {"PA": ("l", 433.15)})
    q9 = _h(s2, {"PA": ("l", 533.15)}) - _h(s2, {"PA": ("l", T_PRE)})
    q3 = _h(s5, {"NH3": ("g", T_PRE)}) - _h(s5, {"NH3": ("sat_v", 289.04)})
    q10 = _h(s5, {"NH3": ("g", 533.15)}) - _h(s5, {"NH3": ("g", T_PRE)})
    q5 = _h(s5, {"NH3": ("sat_v", 289.04)}) - _h(s5, {"NH3": ("l", 240.15)})

    hot = {"PI": ("l", 538.15), "PA": ("l", 538.15), "NH3": ("ig", 538.15), "H2O": ("ig", 538.15)}
    gas = {"PI": ("g", 538.15), "PA": ("g", 538.15), "NH3": ("ig", 538.15), "H2O": ("ig", 538.15)}
    r101 = _h(s9, hot) - _h(s8, {"PA": ("l", 533.15), "NH3": ("ig", 533.15)})
    q4_evap = _h(s12, gas) - _h(s12, hot)
    q4 = q4_evap + LOSSES

    cold = {"PI": ("s", 313.15), "PA": ("s", 313.15), "NH3": ("ig", 313.15), "H2O": ("l", 313.15)}
    e201 = _h(s12, gas) - _h(s13, cold)
    q6 = e201 + p4 - q5

    q7 = _h(s10, {"PI": ("l", 538.15), "PA": ("l", 538.15)}) - _h(
        s11, {"PI": ("s", 323.15), "PA": ("s", 323.15)}
    )

    t_f201 = _mix([(s13, 313.15), (s14, 298.15)])
    # the cake at t_f201: the table's 313.15 K values moved by CP x (t_f201 - 313.15)
    h16 = _h(s16, cold) + sum(v * CP[c] for c, v in s16.items()) * (t_f201 - 313.15) / 3600.0
    q8 = (
        _h(s18, {"PI": ("s", 353.15), "PA": ("s", 353.15)})
        + _h(s17, {"H2O": ("sat_v", 373.15)})
        - h16
    )
    t_prod = _mix([(s11, 323.15), (s18, 353.15)])

    q1_core = -r101 - q2 - q3
    print(f"R101 duty from the table (cross-check of core's): {r101:.6g} kW")
    print(f"Q1 tempered-oil cooler (table's R101): {q1_core:.6g} kW")
    print(f"Q2 E101 anhydride preheat:          {q2:.6g} kW")
    print(f"Q9 E101 anhydride trim (hot oil):   {q9:.6g} kW")
    print(f"Q3 E103 ammonia preheat:            {q3:.6g} kW")
    print(f"Q10 E103 ammonia trim (hot oil):    {q10:.6g} kW")
    print(f"Q4 V101 receiver (hot oil):         {q4:.6g} kW (evaporation {q4_evap:.4g}, losses {LOSSES:g})")
    print(f"hot oil Q4 + Q9 + Q10:              {q4 + q9 + q10:.6g} kW")
    print(f"Q5 E102 ammonia evaporator:         {q5:.6g} kW")
    print(f"Q6 E201 liquor cooler:              {q6:.6g} kW (quench {e201:.4g} + pump {p4:g} - Q5)")
    print(f"Q7 X101 flaker:                     {q7:.6g} kW")
    print(f"Q8 D201 dryer:                      {q8:.6g} kW")
    print(f"T S15, S16 (centrifuge outlets):    {t_f201:.5g} K")
    print(f"T S19 (product):                    {t_prod:.5g} K")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        Path(target).write_text(
            json.dumps(
                {
                    "contract": "balance-output/1",
                    "script": "scripts/balance.py",
                    "cases": {
                        "design": {
                            "Q2": {"duty": round(q2, 4)},
                            "Q3": {"duty": round(q3, 4)},
                            "Q9": {"duty": round(q9, 4)},
                            "Q10": {"duty": round(q10, 4)},
                            "Q4": {"duty": round(q4, 4)},
                            "Q5": {"duty": round(q5, 4)},
                            "Q6": {"duty": round(q6, 4)},
                            "Q7": {"duty": round(q7, 4)},
                            "Q8": {"duty": round(q8, 4)},
                            "S15": {"temperature": round(t_f201, 2)},
                            "S16": {"temperature": round(t_f201, 2)},
                            "S19": {"temperature": round(t_prod, 2)},
                        }
                    },
                },
                indent=2,
            )
        )


if __name__ == "__main__":
    main()
