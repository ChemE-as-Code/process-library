"""Pinch targets of tris-1 (DESIGN.md D-015): the minimum hot and cold utility of the design case, a heat-integrated case.

Run with the pinned core and its `props` extra (the columns' feed bubble points come from scripts/columns.py):

    uvx --from "cheme-as-code[props] @ git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed" cheme run scripts/heat_integration.py

It writes nothing. `cheme process pinch` takes its streams from a recorded simulation run (process/simulation-run.json),
which this plant has not (the columns are simulated by scripts/columns.py, D-015), so the stream data are extracted here
from the stream table and passed to core's problem table algorithm
(`chemeascode.domains.process.heat_integration.pinch.pinch_analysis`), as the `heat-integration` skill describes. The
result is a target at DT_MIN, not an exchanger network.

The stream data (year averages of the design case, kW and K):

- hot: the condensers of C-301 and C-401 (the top vapour condensing at its dew point, then the distillate subcooled
  to 313.15 K), E-101's condenser (the vacuum vapour condensing at 318 K), E-301's vapour (condensing at the
  evaporator's temperature, then cooled to 313.15 K), E-301's concentrate cooler (the evaporator's temperature to
  308.15 K) and the dryer's condenser (323 K);
- cold: E-101 (the formalin heated from 298 to 318 K, then its water evaporated at 318 K), the column feeds heated to
  their bubble points and the reboilers' remaining duty at the bottoms' temperature, E-301's evaporation, the
  dissolver (303 to 308 K) and the dryer (323 K);
- left out: the reactors' heat to chilled water (283 K, released at 308 K: core's pinch counts such reactor duties
  as constrained) and the crystallisers' heat to brine (below ambient), and the heat C-401's bottoms already give
  its feed in the feed/bottoms exchanger (credited in scripts/columns.py).

DT_MIN is 10 K (ASSUMED: the LP steam approach of D-010 for every match); 5 and 20 K are printed as a sensitivity.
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
    feed = S["S1"]
    m = duties.mass_flows(feed)
    q_sens = sum(m.values()) * duties.cp_mass(m) * (318.15 - T(feed)) / 3600
    cold.append(PinchStream.piecewise([Segment(T(feed), 318.15, q_sens), Segment.latent(318.15, duty["Q1"] - q_sens)], name="E-101 evaporator"))
    hot.append(PinchStream.piecewise([Segment.latent(318.15, duty["Q2"])], name="E-101 condenser", side="hot"))
    T301 = T(S["S26"])
    cold.append(PinchStream.piecewise([Segment.latent(T301, duty["Q15"])], name="E-301 evaporator", side="cold"))
    hot.append(PinchStream.piecewise([Segment.latent(T301, duty["Q15"]), Segment(T301, 313.15, duty["Q16"] - duty["Q15"])], name="E-301 vapour condenser"))
    hot.append(PinchStream.piecewise([Segment(T301, T(S["S59"]), duty["Q17"])], name="E-301 concentrate cooler"))
    cold.append(PinchStream.piecewise([Segment(T(S["S33"]), T(S["S34"]), duty["Q9"])], name="R-401 dissolver"))
    cold.append(PinchStream.piecewise([Segment.latent(323.15, duty["Q11"])], name="D-401 dryer", side="cold"))
    hot.append(PinchStream.piecewise([Segment.latent(323.15, duty["Q12"])], name="D-401 condenser", side="hot"))
    steam = sum(duty[q] for q in ("Q1", "Q6", "Q9", "Q11", "Q13", "Q15"))
    cw = sum(duty[q] for q in ("Q2", "Q7", "Q12", "Q14", "Q16", "Q17"))
    print("stream data (kW, K):")
    for s in hot + cold:
        segs = ", ".join(f"{g.supply_temperature:.1f}->{g.target_temperature:.1f} {g.duty:.1f}" for g in s.profile)
        print(f"  {s.kind:4s} {s.name}: {segs}")
    print(f"current: LP steam {steam:.1f} kW ({steam / rate:.2f} kWh per kg of tris), cooling water {cw:.1f} kW, no process-to-process recovery "
          f"but C-401's feed/bottoms exchanger")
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
