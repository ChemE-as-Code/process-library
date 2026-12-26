# check-script: DESIGN.md D-008 (stripper bottoms at their bubble point, and the duty of the product cooler)
"""Is S25 a saturated liquid at its stated temperature, and does E-401's duty Q19 follow from it?

Reads S25, S26 and Q19 of process/flowsheet.yaml. The Peng-Robinson flash of scripts/balance.py on
S25's own composition gives the bubble point at S25's pressure; S26 must be liquid, and the
enthalpy difference from the bubble point to S26 must be Q19. The water trace (7 ppm mol) is
left out, as the balance leaves it out of the flash. Exits non-zero on a deviation.

Run: cheme run scripts/check_product_liquid.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from balance import CAS, LIQ, MM, flash  # noqa: E402

TOL_T, TOL_Q = 0.01, 0.1  # K and kW: the rounding of the flowsheet's values


def main() -> int:
    sheet = yaml.safe_load((Path(__file__).parents[1] / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    state = {s["id"]: s["state"]["design"] for s in sheet["streams"]}
    s25, s26, q19 = state["S25"], state["S26"], state["Q19"]["duty"]["value"]
    assert s25["composition"]["basis"] == "mole_fraction"
    x = s25["composition"]["values"]
    assert all(x[c] == 0 for c in x if c not in CAS), "S25 holds a component without a flash model"
    n = s25["flow"]["value"] / sum(v * MM[c] for c, v in x.items())  # kmol/h
    liquid = {c: n * x[c] for c in LIQ}
    t, p = s25["temperature"]["value"], s25["pressure"]["value"]
    _g, _l, h_in, bubble = flash(liquid, P=p * 1000, VF=0.0)
    pure = flash({c: float(c == "CL2") or 1e-9 for c in LIQ}, P=p * 1000, VF=0.0)[3].T
    t2, p2 = s26["temperature"]["value"], s26["pressure"]["value"]
    _g, _l, h_out, out = flash(liquid, T=t2, P=p2 * 1000)
    duty = h_in - h_out
    print(f"S25 {t:.2f} K at {p:.0f} kPa(a); bubble point of its mixture {bubble.T:.3f} K (pure chlorine {pure:.2f} K)")
    print(f"S26 {t2:.2f} K at {p2:.0f} kPa(a): vapour fraction {out.VF:.4f}")
    print(f"E-401 duty from the two states {duty:.2f} kW, flowsheet Q19 {q19:.1f} kW")
    ok = abs(t - bubble.T) <= TOL_T and out.VF == 0 and abs(duty - q19) <= TOL_Q
    print("ok" if ok else "FAIL: S25, S26 and Q19 do not agree")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
