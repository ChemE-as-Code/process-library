"""Pinch targets of tris-hydrochloride-1 (DESIGN.md D-011): the minimum hot and cold utility of the design case.

Run with the pinned core and its `props` extra (the column's feed bubble point comes from scripts/columns.py):

    uvx --from "cheme-as-code[props] @ git+https://github.com/ChemE-as-Code/core.git@067587fa5985952c087d02f14ed36b61f40fc86a" cheme run scripts/heat_integration.py

It writes nothing. As in tris-1 (whose script this follows), `cheme process pinch` needs a recorded simulation run,
which this plant has not, so the stream data are extracted here from the stream table and passed to core's problem
table algorithm (`chemeascode.domains.process.heat_integration.pinch.pinch_analysis`). The result is a target at
DT_MIN, not an exchanger network.

The stream data (year averages of the design case, kW and K):

- hot: C-101's condenser (the top vapour condensing at its dew point, then the distillate subcooled to 313.15 K),
  E-101's condenser (the vacuum vapour condensing at 328 K, then cooled to 313 K) and the dryer's condenser (323 K);
- cold: the column feed heated to its bubble point and the reboiler's remaining duty at the bottoms' temperature,
  E-101 (the solution heated from 313 to 328 K, then its water evaporated at 328 K) and the dryer (323 K);
- left out: the neutralisation's heat to cooling water (released at 313 K) and the crystalliser's heat to brine
  (below ambient), and the heat C-101's bottoms already give its feed in the feed/bottoms exchanger (credited in
  scripts/columns.py).

DT_MIN is 10 K (ASSUMED: the LP steam approach of D-007 for every match); 5 and 20 K are printed as a sensitivity.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DT_MIN = 10.0


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    from chemeascode.domains.process.heat_integration.pinch import PinchStream, Segment, pinch_analysis

    columns, duties = _load("columns"), _load("duties")
    S = columns.streams()
    rate = S[columns.PRODUCT]["state"]["design"]["flow"]["value"]
    duty = {sid: s["state"]["design"]["duty"]["value"] for sid, s in S.items() if s.get("kind") == "energy" and "duty" in s["state"]["design"]}
    T = columns.temp
    hot: list = []
    cold: list = []
    k = 1.0 / 3600.0
    for name, cfg in columns.COLUMNS.items():
        r = columns.simulate(name, cfg, S)
        vle = columns.VLE(columns.CAS[cfg["light"]])
        Tbub, *_ = vle.bubble(r["zF"])
        f = columns.kmol(S[cfg["feed"]])
        hF = vle.h_liquid(r["zF"], r["TF"]) + r["q_x"] / (r["F"] * k)
        preheat = r["F"] * (vle.h_liquid(r["zF"], Tbub) - hF) * k + columns.solute_heat(f, cfg["light"], Tbub) - columns.solute_heat(f, cfg["light"], r["TF"])
        lo, hi = r["TF"], Tbub  # the feed's temperature after C-401's feed/bottoms exchanger (C-301: its own)
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if vle.h_liquid(r["zF"], mid) < hF else (lo, mid)
        T_in = lo
        cold.append(PinchStream.piecewise([Segment(T_in, Tbub, preheat)], name=f"{name} feed to its bubble point"))
        cold.append(PinchStream.piecewise([Segment.latent(r["TB"], duty[cfg["reb"]] - preheat)], name=f"{name} reboiler", side="cold"))
        q_cond = duty[cfg["cond"]]
        hot.append(PinchStream.piecewise([Segment.latent(r["TD"], q_cond - r["subcool"]), Segment(r["TD"], 313.15, r["subcool"])], name=f"{name} condenser"))
    w = duties.mass_flows(S["S18"])["H2O"]
    m = duties.mass_flows(S["S6"])
    q_sens = sum(m.values()) * duties.cp_mass(m) * (328.15 - T(S["S6"])) / 3600
    cold.append(PinchStream.piecewise([Segment(T(S["S6"]), 328.15, q_sens), Segment.latent(328.15, duty["Q7"] - q_sens)], name="E-101 evaporator"))
    q_lat = w * duties.LAT["H2O_328"] / 3600
    hot.append(PinchStream.piecewise([Segment.latent(328.15, q_lat), Segment(328.15, 313.15, duty["Q8"] - q_lat)], name="E-101 condenser"))
    cold.append(PinchStream.piecewise([Segment.latent(323.15, duty["Q3"])], name="D-101 dryer", side="cold"))
    hot.append(PinchStream.piecewise([Segment.latent(323.15, duty["Q4"])], name="D-101 condenser", side="hot"))
    steam = sum(duty[q] for q in ("Q3", "Q5", "Q7"))
    cw = sum(duty[q] for q in ("Q4", "Q6", "Q8"))
    print("stream data (kW, K):")
    for s in hot + cold:
        segs = ", ".join(f"{g.supply_temperature:.1f}->{g.target_temperature:.1f} {g.duty:.1f}" for g in s.profile)
        print(f"  {s.kind:4s} {s.name}: {segs}")
    print(f"current: LP steam {steam:.1f} kW ({steam / rate:.2f} kWh per kg of product), cooling water {cw:.1f} kW, no process-to-process recovery "
          f"but C-101's feed/bottoms exchanger")
    for dt in (DT_MIN, 5.0, 20.0):
        p = pinch_analysis(hot + cold, dt)
        tag = " (the heat-integrated case)" if dt == DT_MIN else " (sensitivity)"
        pinch = f"pinch {p.pinch_hot_temperature:.1f} K hot side / {p.pinch_cold_temperature:.1f} K cold side" if p.pinch_hot_temperature is not None else "threshold problem, no pinch"
        print(f"dTmin {dt:.0f} K{tag}: minimum hot utility {p.min_hot_utility:.1f} kW ({p.min_hot_utility / rate:.2f} kWh/kg), "
              f"minimum cold utility {p.min_cold_utility:.1f} kW; {pinch}; theoretical saving potential {steam - p.min_hot_utility:.1f} kW "
              f"({(steam - p.min_hot_utility) / rate:.2f} kWh/kg) of LP steam")
    return 0


if __name__ == "__main__":
    sys.exit(main())
