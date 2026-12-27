"""Material balance of the part of ethyl-acetate-1 that DWSIM does not solve (DESIGN.md D-009).

DWSIM has no reactive column and no liquid-liquid flash (D-004, D-007). The reactive column with
its decanter, X-101, is therefore a specified split (recoveries to the aqueous phase) and the
feed drum M-101 a mixer; this script closes them around the streams DWSIM does solve:

  S3  = S1 + S2 + S10            reactor feed (M-101), S10 the finishing column's overhead
  S6  = S3 reacted               R-101 converts HAC with the conversion of process/reactions.yaml
  S7, S8 = (S6 + S13) split      X-101: the aqueous share of each component (RECOVERY_AQ), the
                                 rest is the crude ethyl acetate S7; S13 the stripper's overhead

S10 and S13 are read from process/flowsheet.yaml (the values of the last DWSIM run, else the
trial values below); the script is run again after each DWSIM run until S3, S7 and S8 stop
changing (D-009). The reboiler and condenser duties of X-101 are the published design's scaled
to this plant (D-005).

Run: cheme run scripts/balance.py     (with BALANCE_OUTPUT set it writes the values the flowsheet
cites, the library's balance-output contract, ADR 0027)
"""
import json
import os
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
NAMES = ["HAC", "ETOH", "EAC", "H2O"]
MW = {"HAC": 60.052, "ETOH": 46.068, "EAC": 88.105, "H2O": 18.015}

# Share of each component of the X-101 feed that leaves in the aqueous phase. From the net split of
# the published Type II design (Lai et al. 2007, Chem. Eng. Sci. 62, 878-898, Table 4, ethyl acetate
# system): of the ethanol left over 1.319 of 1.755 kmol/h, of the ethyl acetate 0.906 of 48.24, of the
# water 58.27 of 58.31 leave in the aqueous product; the unconverted acid (0.05 % of the feed acid) is
# taken with the crude ester, not to the aqueous phase (ASSUMED: with the acid in the stripper DWSIM's
# C-103 did not converge, and the acid is the heaviest component, so it would leave with the ester
# or the water in a real column; about 340 ppm of acid in the product results, D-005). Applied here to the total feed of X-101 (ASSUMED, D-005).
RECOVERY_AQ = {"HAC": 0.0, "ETOH": 0.7516, "EAC": 0.0188, "H2O": 0.9994}
CONVERSION_HAC = 0.9995  # process/reactions.yaml ES
# Reboiler and condenser duty of the published reactive column (Table 4: 5113.4 kW; 4789.92 kW
# condenser plus 881.45 kW subcooler) at 47.82 kmol/h of 99 mol% product, scaled by the product
# ester here (141.9 kmol/h): factor 3.0 (ASSUMED, D-005).
SCALE = 141.9 / (47.82 * 0.99)
Q_REBOILER = 5113.4 * SCALE
Q_CONDENSER = (4789.92 + 881.45) * SCALE

# trial values of the two recycles (kmol/h), replaced by the DWSIM run's values when the flowsheet has them
TRIAL = {
    "S10": {"HAC": 0.0, "ETOH": 4.0, "EAC": 3.0, "H2O": 1.5},
    "S13": {"HAC": 0.0, "ETOH": 3.5, "EAC": 2.5, "H2O": 3.0},
}


def flowsheet():
    return yaml.safe_load(open(HERE.parent / "process" / "flowsheet.yaml", encoding="utf-8"))


def stream_moles(doc, sid):
    """kmol/h by component of a stream of the flowsheet (None when it has no values)."""
    for s in doc["streams"]:
        if s["id"] == sid:
            st = (s.get("state") or {}).get("design") or {}
            if "flow" in st and "composition" in st:
                x = st["composition"]["values"]
                mean = sum(x.get(n, 0.0) * MW[n] for n in NAMES)
                f = st["flow"]["value"] / mean
                return {n: x.get(n, 0.0) * f for n in NAMES}
    return None


def mass_state(moles):
    tot = sum(moles.values())
    mass = sum(moles[n] * MW[n] for n in NAMES)
    comp = {n: round(moles[n] / tot, 6) for n in NAMES}
    big = max(comp, key=comp.get)
    comp[big] = round(comp[big] + (1.0 - sum(comp.values())), 6)  # the fractions sum to exactly 1
    return {"flow": round(mass, 2), "composition": comp}


def solve():
    doc = flowsheet()
    s1, s2 = stream_moles(doc, "S1"), stream_moles(doc, "S2")
    s10 = stream_moles(doc, "S10") or TRIAL["S10"]
    s13 = stream_moles(doc, "S13") or TRIAL["S13"]
    s3 = {n: s1[n] + s2[n] + s10[n] for n in NAMES}
    xi = CONVERSION_HAC * s3["HAC"]
    s6 = dict(s3)
    s6["HAC"] -= xi
    s6["ETOH"] -= xi
    s6["EAC"] += xi
    s6["H2O"] += xi
    feed = {n: s6[n] + s13[n] for n in NAMES}
    s8 = {n: RECOVERY_AQ[n] * feed[n] for n in NAMES}
    s7 = {n: feed[n] - s8[n] for n in NAMES}
    return {"S1": s1, "S2": s2, "S3": s3, "S6": s6, "S7": s7, "S8": s8, "S10": s10, "S13": s13, "xi": xi}


def main():
    r = solve()
    print("kmol/h by component (HAC, ETOH, EAC, H2O):")
    for k in ("S1", "S2", "S10", "S13", "S3", "S6", "S7", "S8"):
        print(f"  {k:4s}", [round(r[k][n], 3) for n in NAMES], "total", round(sum(r[k].values()), 3))
    ms7 = mass_state(r["S7"])
    ester = r["S7"]["EAC"]
    print(f"extent of the reaction {r['xi']:.3f} kmol/h; ethyl acetate in S7 {ester:.2f} kmol/h")
    print(f"X-101 reboiler {Q_REBOILER:.0f} kW, condenser {Q_CONDENSER:.0f} kW")
    s3 = dict(mass_state(r["S3"]))
    cases = {
        "design": {
            "S3": s3,
            "S7": mass_state(r["S7"]),
            "S8": mass_state(r["S8"]),
            "Q2": {"duty": round(Q_REBOILER, 1)},
            "Q5": {"duty": round(Q_CONDENSER, 1)},
        }
    }
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": "scripts/balance.py", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")
    return cases


if __name__ == "__main__":
    main()
