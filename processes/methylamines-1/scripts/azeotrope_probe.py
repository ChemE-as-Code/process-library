"""Property-package probe behind DESIGN.md D-015 and D-016 (the DWSIM cross-check of the balance).

Run: cheme run scripts/azeotrope_probe.py  (needs DWSIM, as `cheme process simulate`)
-> prints the tables D-016 cites and writes process/azeotrope-probe.json (the record D-016 cites).

What it does, each with DWSIM 9.0.5 through cheme's own worker (chemeascode.integrations.dwsim):
1. the binary interaction parameters the four packages hold for the 15 pairs of the six
   components (Peng-Robinson and SRK: kij; NRTL and UNIQUAC: the entries DWSIM's database and
   estimates give), counted as set, placeholder (1e-10, i.e. ideal), or at the +/-2000 clamp;
2. bubble points of binary liquids on a grid of 19 compositions (x = 0.05 .. 0.95), plus the
   points 0.01 .. 0.04 where an azeotrope near the dilute end would lie; an azeotrope is a sign
   change of y - x between two neighbouring points;
3. the relative volatilities of the three amines at 500 kPa(a) with water added (the extractive
   effect of C-102).

It is a probe of the PACKAGES, not of the plant: it reads no flowsheet value and fills none. The
ADR 0027 balance-output contract is honoured only in form (the script writes an empty case to
BALANCE_OUTPUT when that is set), since no flowsheet value cites this script.
"""
import json
import os
from pathlib import Path

from chemeascode.integrations.dwsim import solve

ROOT = Path(__file__).resolve().parents[1]
CAS = {"NH3": "7664-41-7", "CH3OH": "67-56-1", "MMA": "74-89-5", "DMA": "124-40-3",
       "TMA": "75-50-3", "H2O": "7732-18-5"}
COMPONENTS = list(CAS)
PACKAGES = ["Peng-Robinson (PR)", "Soave-Redlich-Kwong (SRK)", "NRTL", "UNIQUAC"]
GRID = [round(0.05 * k, 2) for k in range(1, 20)]          # 19 points
DILUTE = [0.01, 0.02, 0.03, 0.04]                           # below the first grid point
# (light component A, other component B, pressures in kPa(a)); x is the mole fraction of A
BINARIES = [
    ("TMA", "NH3", [500, 1000, 1900]),
    ("TMA", "H2O", [500]),
    ("TMA", "DMA", [600]),
    ("MMA", "DMA", [600]),
    ("MMA", "TMA", [600]),
]
CLAMP = 1999.0


def model(package, feeds, compounds=COMPONENTS):
    return {
        "compounds": [{"id": c, "cas": CAS[c]} for c in compounds],
        "property_package": package,
        "units": [],
        "streams": [{"id": f"F{k}", "kind": "material", "feed": f} for k, f in enumerate(feeds)],
    }


def bubble_feed(p_kpa, x):
    return {"vapor_fraction": 0.0, "pressure_Pa": p_kpa * 1000.0, "mass_flow_kg_s": 1.0,
            "mole_fractions": x}


def parameters():
    """The interaction parameters of every package for the 15 pairs."""
    out = {}
    for package in PACKAGES:
        r = solve(model(package, [bubble_feed(600, {"TMA": 0.5, "H2O": 0.5})]), details=True)
        pairs = []
        for entry in r["interaction_parameters"]:
            act = entry.get("activity")
            values = [v for k, v in (act or {}).items() if k != "components"
                      and isinstance(v, (int, float))]
            if act is None:
                state = "set" if entry["kij"] is not None else "none"
            elif all(abs(act[k]) <= 1e-9 for k in ("A12", "A21")):
                state = "placeholder"
            elif any(abs(v) >= CLAMP for v in values):
                state = "clamped"
            else:
                state = "set"
            pairs.append({"pair": "-".join(entry["components"]), "kij": entry["kij"],
                          "activity": act, "state": state})
        counts = {}
        for p in pairs:
            counts[p["state"]] = counts.get(p["state"], 0) + 1
        out[package] = {"counts": counts, "pairs": pairs}
    return out


def crossings(xs, ys):
    """x positions where y - x changes sign (linear interpolation between grid points)."""
    found = []
    d = [y - x for x, y in zip(xs, ys)]
    for k in range(len(xs) - 1):
        if d[k] == 0 or d[k] * d[k + 1] < 0:
            t = d[k] / (d[k] - d[k + 1]) if d[k] != d[k + 1] else 0.0
            found.append(round(xs[k] + t * (xs[k + 1] - xs[k]), 4))
    return found


def binary_probe():
    out = {}
    xs = sorted(DILUTE + GRID)
    for package in PACKAGES:
        for a, b, pressures in BINARIES:
            for p in pressures:
                key = f"{package} | {a}-{b} | {p} kPa(a)"
                feeds = [bubble_feed(p, {a: x, b: 1 - x}) for x in xs]
                try:
                    r = solve(model(package, feeds), details=True)
                except Exception as failure:  # noqa: BLE001 - recorded, the probe goes on
                    out[key] = {"error": str(failure)}
                    continue
                ys = [r["streams"][f"F{k}"]["incipient"]["mole_fractions"][a] for k in range(len(xs))]
                ts = [r["streams"][f"F{k}"]["temperature_K"] for k in range(len(xs))]
                full = [(x, y) for x, y in zip(xs, ys) if x in GRID]
                out[key] = {
                    "x": xs, "y": [round(y, 5) for y in ys], "T_K": [round(t, 2) for t in ts],
                    "converged": r["converged"], "messages": r["messages"],
                    "crossings_19_point_grid": crossings([x for x, _ in full], [y for _, y in full]),
                    "crossings_with_dilute_points": crossings(xs, ys),
                    "alpha_A_over_B_at_x_0.10": round(
                        (ys[xs.index(0.1)] / 0.1) / ((1 - ys[xs.index(0.1)]) / 0.9), 3),
                }
    return out


def extractive_probe():
    """Relative volatilities at 500 kPa(a): equimolar MMA/DMA/TMA, water added at mole fraction w."""
    out = {}
    for package in PACKAGES:
        waters = [0.0, 0.5, 0.9]
        feeds = [bubble_feed(500, {"MMA": (1 - w) / 3, "DMA": (1 - w) / 3, "TMA": (1 - w) / 3,
                                   "H2O": w}) for w in waters]
        r = solve(model(package, feeds), details=True)
        rows = {}
        for k, w in enumerate(waters):
            y = r["streams"][f"F{k}"]["incipient"]["mole_fractions"]
            x = r["streams"][f"F{k}"]["mole_fractions"]
            K = {c: y[c] / x[c] for c in ("MMA", "DMA", "TMA") if x[c] > 0}
            rows[f"water {w}"] = {"TMA/DMA": round(K["TMA"] / K["DMA"], 3),
                                  "MMA/TMA": round(K["MMA"] / K["TMA"], 3),
                                  "T_K": round(r["streams"][f"F{k}"]["temperature_K"], 2)}
        out[package] = rows
    return out


def main():
    result = {"dwsim": "9.0.5", "grid": GRID, "dilute_points": DILUTE}
    result["parameters"] = parameters()
    for package, data in result["parameters"].items():
        print(f"{package}: pairs by state {data['counts']}")
        for p in data["pairs"]:
            print(f"   {p['pair']:12s} {p['state']:12s} kij={p['kij']} "
                  f"{ {k: v for k, v in (p['activity'] or {}).items() if k not in ('components',)} }")
    result["binary"] = binary_probe()
    for key, d in result["binary"].items():
        if "error" in d:
            print(key, "ERROR", d["error"])
        else:
            print(f"{key}: crossings (19-point grid) {d['crossings_19_point_grid']}, "
                  f"with 0.01-0.04 {d['crossings_with_dilute_points']}, "
                  f"alpha(A/B) at x=0.10 {d['alpha_A_over_B_at_x_0.10']}")
    result["extractive"] = extractive_probe()
    for package, rows in result["extractive"].items():
        print(package, rows)
    target = ROOT / "process" / "azeotrope-probe.json"
    target.write_text(json.dumps(result, indent=1) + "\n")
    print("written", target)
    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        Path(out).write_text(json.dumps({"contract": "balance-output/1",
                                         "script": "scripts/azeotrope_probe.py",
                                         "cases": {"design": {}}}))


if __name__ == "__main__":
    main()
