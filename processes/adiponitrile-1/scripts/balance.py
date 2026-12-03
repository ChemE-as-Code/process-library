"""What core cannot calculate in the adiponitrile plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the organic phase's water and the off-gas's
oxygen), the cell section EL101 by its conversion and selectivities, the component separators
and the acrylonitrile recycle (tear S13). `cheme process cell` gives the cells' DC power P2 and
heat Q2 from process/cells.yaml (Faraday's law, the specified voltage and current efficiencies).
This script reads the streams propagate wrote and gives what core has no model for:

- the cells' current that forms the flowsheet's adiponitrile (printed for process/cells.yaml) and
  the rectifiers' AC power P1 and losses Q1;
- the emulsion circulation P3 (and its work, Q3, to cooling water) from the oxygen the cells
  form and US 4 789 442 A's gas-to-liquid ratio at the outlet of a three-cell train;
- the vacuum systems, column and transfer pumps P4 (ASSUMED lump);
- the duties of the three columns (reboilers Q4, Q6, Q8, condensers Q5, Q7, Q9) from ASSUMED
  reflux ratios on a shortcut basis (DESIGN.md L-1): the condenser the (R + 1) moles of
  distillate condensed at the top, the reboiler closing the column's enthalpy balance; and the
  product cooler Q10.

Enthalpy basis: liquids from 298.15 K at the constant heat capacities of process/materials.yaml
(liquid_heat_capacity); heats of vaporization at the column tops from thermo 0.6.1 (listed
below). No property package of core covers the nitriles and the aqueous electrolyte (DESIGN.md
L-2).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
FARADAY = 96485.33212        # C/mol (CODATA 2018)
VM = 22.414                  # Nm3/kmol, ideal gas at 273.15 K and 101.325 kPa

# Heats of vaporization, kJ/kmol (DESIGN.md SRC-7): thermo 0.6.1 at the column tops; acrylonitrile
# and propionitrile DIPPR_PERRY_8E, water HEOS_FIT (IAPWS-95), adiponitrile MORGAN_KOBAYASHI.
HVAP = {
    "C201": {"AN": 32550.0, "PN": 34996.0, "H2O": 43221.0, "ADN": 61659.0},   # top 316 K, 25 kPa(a)
    "C202": {"AN": 31356.0, "PN": 33287.0, "H2O": 41992.0},                   # top 344 K, 101 kPa(a)
    "C203": {"ADN": 61659.0, "TCH": 61659.0, "AN": 32550.0, "PN": 34996.0, "H2O": 43221.0},  # top 446 K, 3 kPa(a)
}
T_TOP = {"C201": 316.0, "C202": 344.0, "C203": 445.9}

# Design choices (DESIGN.md D-006 to D-008), ASSUMED unless a source is named
CELL_VOLTAGE = 4.0           # V (process/cells.yaml)
FE_EHD = 0.834375            # current efficiency to adiponitrile (process/cells.yaml, D-004)
CURRENT_PER_CELL_KA = 20.0   # kA nominal: 2 kA/m2 (US 4 789 442 A Example 1) on about 10 m2
ETA_RECTIFIER = 0.97         # transformer-rectifier efficiency, ASSUMED
# Vg/Vl, the oxygen evolution rate over the electrolyte flow rate at a three-cell train's outlet
# (US 4 789 442 A, Example 1); read as std L O2 per L emulsion, ASSUMED (at the gas's actual 328 K
# the circulation would be about 20 % larger, DESIGN.md D-008)
GAS_TO_LIQUID = 0.104
EMULSION_DENSITY = 1050.0    # kg/m3, 80 wt% aqueous phosphate and 20 wt% organic, ASSUMED
DP_LOOP = 250.0              # kPa over the cell stacks, the coolers and the piping, ASSUMED
ETA_PUMP = 0.75
ETA_DRIVE = 0.95
AUX_KW = 150.0               # vacuum systems of C-201 and C-203, column and transfer pumps, ASSUMED
REFLUX = {"C201": 0.3, "C203": 0.5}   # ASSUMED (D-007): wide boiling gaps
# C-202 (acrylonitrile from propionitrile): 1.3 times the minimum reflux of the binary pair by
# Underwood's relation for a saturated-liquid feed (water left out), at the relative volatility
# thermo 0.6.1's vapour pressures give at 350 K (acrylonitrile DIPPR_PERRY_8E, propionitrile
# WAGNER_MCGARRY: 1.88; 1.85 taken over the column)
ALPHA_AN_PN = 1.85
R_FACTOR = 1.3


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def h_liq(flows, t, comps):
    """kW of a liquid stream from 298.15 K."""
    return sum(n * comps[c]["liquid_heat_capacity"] * (t - T0) for c, n in flows.items()) / 3600.0


def temp(stream):
    return stream["state"]["design"]["temperature"]["value"]


def column(col, feed, top, bottom, f, t, comps):
    """Condenser and reboiler duties, kW: (R + 1) D condensed at the top temperature; the
    reboiler closes the enthalpy balance on the liquids (distillate as liquid at its own
    temperature)."""
    vap = {c: n * (REFLUX[col] + 1) for c, n in f[top].items()}
    q_cond = sum(n * HVAP[col][c] for c, n in vap.items()) / 3600.0
    q_reb = (q_cond + h_liq(f[top], t[top], comps) + h_liq(f[bottom], t[bottom], comps)
             - h_liq(f[feed], t[feed], comps))
    return q_reb, q_cond


def main():
    fs, comps, streams = load()
    f = {sid: kmol(s, comps) for sid, s in streams.items() if "composition" in s["state"]["design"]}
    t = {sid: temp(s) for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # Cells: the current that forms the adiponitrile of the flowsheet (EL101: S4 - S3A)
    adn = f["S4"].get("ADN", 0.0) - f["S3A"].get("ADN", 0.0)          # kmol/h, extent of EHD
    o2 = f["S4"].get("O2", 0.0)                                        # kmol/h
    current = 2 * adn * 1000 / 3600 * FARADAY / FE_EHD                 # A, all cells in parallel
    n_cells = round(current / (CURRENT_PER_CELL_KA * 1000))
    i_cell = current / n_cells
    p_dc = n_cells * i_cell * CELL_VOLTAGE / 1000.0                    # kW
    p_ac = p_dc / ETA_RECTIFIER
    out["P1"] = {"duty": round(p_ac, 1)}
    out["Q1"] = {"duty": round(p_ac - p_dc, 1)}

    # Emulsion circulation: the oxygen formed at US 4 789 442 A's outlet gas-to-liquid ratio
    emulsion_m3h = o2 * VM / GAS_TO_LIQUID
    shaft = emulsion_m3h / 3600.0 * DP_LOOP / ETA_PUMP                 # kW
    out["P3"] = {"duty": round(shaft / ETA_DRIVE, 1)}
    out["Q3"] = {"duty": round(shaft, 1)}
    out["P4"] = {"duty": AUX_KW}

    xf = f["S11"]["AN"] / (f["S11"]["AN"] + f["S11"]["PN"])
    xd = f["S13"]["AN"] / (f["S13"]["AN"] + f["S13"]["PN"])
    rmin = (xd / xf - ALPHA_AN_PN * (1 - xd) / (1 - xf)) / (ALPHA_AN_PN - 1)
    REFLUX["C202"] = R_FACTOR * rmin
    print(f"C-202: AN/(AN+PN) feed {xf:.4f}, distillate {xd:.4f}; Rmin {rmin:.3f}, R {REFLUX['C202']:.3f}")
    q4, q5 = column("C201", "S10", "S11", "S12", f, t, comps)
    # C201's distillate leaves its condenser at the top temperature, then goes to C-202
    q6, q7 = column("C202", "S11", "S13", "S14", f, t, comps)
    q8, q9 = column("C203", "S12", "S15", "S17", f, t, comps)
    q10 = h_liq(f["S15"], t["S15"], comps) - h_liq(f["S16"], t["S16"], comps)
    for key, value in (("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7), ("Q8", q8), ("Q9", q9),
                       ("Q10", q10)):
        out[key] = {"duty": round(value, 1)}

    product = streams["S16"]["state"]["design"]["flow"]["value"]
    print(f"EHD extent {adn:.4f} kmol/h, O2 {o2:.4f} kmol/h; current {current / 1e6:.5f} MA: "
          f"{n_cells} cells at {i_cell / 1000:.4f} kA; DC power {p_dc:.1f} kW "
          f"({p_dc / product:.4f} kWh/kg); emulsion {emulsion_m3h:.0f} m3/h")
    hp = q4 + q8
    lp = q6
    energy = {s["id"]: s for s in fs["streams"] if s.get("kind") == "energy"}
    q2 = energy["Q2"]["state"]["design"]["duty"]["value"] if "Q2" in energy else float("nan")
    cw = out["Q1"]["duty"] + q2 + out["Q3"]["duty"] + q5 + q7 + q9 + q10
    power = out["P1"]["duty"] + out["P3"]["duty"] + out["P4"]["duty"]
    print(f"per kg ADN: power {power / product:.4f} kWh (cells {p_ac / product:.4f}), HP steam "
          f"{hp / product:.4f} kWh, LP steam {lp / product:.4f} kWh, cooling water "
          f"{cw / product:.4f} kWh (with the cells' heat Q2 {q2} kW)")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
