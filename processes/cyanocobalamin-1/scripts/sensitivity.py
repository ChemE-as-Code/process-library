"""One-at-a-time sensitivity of the cradle-to-gate climate-change result of cyanocobalamin-1 to
the assumptions that drive it (DESIGN.md D-012). Each case re-runs the whole pipeline (batch
arithmetic, `cheme process propagate --fill`, the LCA) in a scratch copy of this folder with
one parameter changed through an environment variable, and reads lca/results.csv. Writes
lca/sensitivity.md. Run from the process folder (about 1 min per case):
    python scripts/sensitivity.py [scratch_dir]
Needs `cheme` on the PATH or CHEME="uv run --project <core> cheme" in the environment."""
from __future__ import annotations

import csv
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHEME = shlex.split(os.environ.get("CHEME", "cheme"))
PY = shlex.split(os.environ.get("CHEME_PY", sys.executable))

CASES = [
    ("base case (site heat on own biogas)", {}),
    ("purchased coal steam instead of own biogas", {"B12_STEAM": "purchased"}),
    ("titre 0.17 kg/m3 (-20 %)", {"B12_TITRE": "0.17"}),
    ("titre 0.25 kg/m3 (+17 %)", {"B12_TITRE": "0.25"}),
    ("titre 0.163 kg/m3 (-24 %, beet molasses in SRC-1's comparative example)", {"B12_TITRE": "0.163"}),
    ("downstream yields x 0.90 at the base titre (overall 0.54)", {"B12_DSP_SCALE": "0.90", "B12_TITRE": "0.213509"}),
    ("downstream yields x 1.05 at the base titre (overall 0.73)", {"B12_DSP_SCALE": "1.05", "B12_TITRE": "0.213509"}),
    ("Y_p/s 0.005 kg/kg", {"B12_YPS": "0.005"}),
    ("Y_p/s 0.03 kg/kg", {"B12_YPS": "0.03"}),
    ("maintenance m_s 0.01 kg/(kg h)", {"B12_MS": "0.01"}),
    ("maintenance m_s 0.04 kg/(kg h)", {"B12_MS": "0.04"}),
    ("EU27 grid (213 g/kWh) and gas steam", {"B12_REGION": "EU"}),
    ("aeration 0.8 vvm (twice)", {"B12_VVM": "0.8"}),
    ("aeration 0.25 vvm", {"B12_VVM": "0.25"}),
    ("compressor discharge 200 kPa(a)", {"B12_P_DISCH": "200"}),
    ("compressor discharge 300 kPa(a)", {"B12_P_DISCH": "300"}),
    ("compressor efficiency 0.65", {"B12_ETA_C": "0.65"}),
    ("compressor efficiency 0.80", {"B12_ETA_C": "0.80"}),
    ("molasses factor 0.10 kg CO2e/kg", {"B12_F_MOL": "0.10"}),
    ("molasses factor 0.60 kg CO2e/kg", {"B12_F_MOL": "0.60"}),
    ("cobalt 19 kg CO2e/kg Co", {"B12_F_CO": "19"}),
    ("cobalt 28 kg CO2e/kg Co", {"B12_F_CO": "28"}),
    ("acetone recovery 0.90", {"B12_RECOV_COL": "0.90"}),
    ("acetone recovery 0.98", {"B12_RECOV_COL": "0.98"}),
    ("methane slip 1 %", {"B12_CH4_SLIP": "0.01"}),
    ("methane slip 2 %", {"B12_CH4_SLIP": "0.02"}),
    ("effluent N2O 0.00016 kg N2O-N/kg N (IPCC 2019 low)", {"B12_EF_N2O": "0.00016"}),
    ("effluent N2O 0.045 kg N2O-N/kg N (IPCC 2019 high)", {"B12_EF_N2O": "0.045"}),
    ("effluent CH4 MCF 0 (well-managed aerobic plant)", {"B12_MCF": "0"}),
    ("effluent CH4 MCF 0.09 (IPCC 2019 upper bound for aerobic treatment)", {"B12_MCF": "0.09"}),
    ("effluent aeration 1.0 kg O2/kWh (field, low alpha)", {"B12_O2_PER_KWH": "1.0"}),
    ("effluent aeration 2.0 kg O2/kWh (fine bubble, good alpha)", {"B12_O2_PER_KWH": "2.0"}),
    ("flare methane slip 0.5 %", {"B12_FLARE_SLIP": "0.005"}),
    ("flare methane slip 10 % (poorly operated open flare)", {"B12_FLARE_SLIP": "0.10"}),
]
#: the surplus biogas flared on site (D-010)
FLARE = ("consumable:surplus-biogas-flared",)
#: the effluent treatment: its own N2O and CH4, aeration and ferric chloride (D-010)
EFFLUENT = ("product:EFF", "consumable:effluent-aeration", "consumable:effluent-ferric-chloride")


PURCHASED_HEAT = ("feed:LPS", "consumable:gmp-heat", "consumable:sip-steam", "consumable:gmp-sip-heat-purchased")   # purchased steam of the flowsheet and of the GMP and steam-in-place heat


def run(args, cwd, env):
    r = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True)
    if r.returncode not in (0, 1):
        print(r.stdout[-800:], r.stderr[-800:])
        raise SystemExit(f"failed: {' '.join(args)}")
    return r


def one(scratch: Path, name: str, extra: dict) -> dict:
    work = scratch / "case"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".claude", "__pycache__", "build"))
    env = {**os.environ, **extra}
    run([*PY, "scripts/b12_build.py"], work, env)
    run([*CHEME, "process", "propagate", "--fill"], work, env)
    run([*PY, "scripts/b12_lca.py"], work, env)
    run([*CHEME, "assess", "lca", "--write"], work, env)
    rows = list(csv.DictReader((work / "lca/results.csv").open()))
    base = [r for r in rows if r["scenario"] == "baseline" and r["category"] == "climate-change" and r["key"] != "total"]
    tot = sum(float(r["impact"]) for r in base)
    by = {}
    for r in base:
        by[r["key"]] = by.get(r["key"], 0.0) + float(r["impact"])
    streams_ok = run([*CHEME, "process", "streams"], work, env).stdout
    bad = [ln for ln in streams_ok.splitlines() if ln.startswith(("block", "step")) and ": ok" not in ln]
    return {"name": name, "total": tot, "by": by, "balance_ok": not bad}


def main():
    scratch = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent.parent / "scratch-sensitivity"
    scratch.mkdir(parents=True, exist_ok=True)
    res = [one(scratch, n, e) for n, e in CASES]
    base = res[0]["total"]
    lines = ["# Sensitivity of the climate-change result (generated by scripts/sensitivity.py; do not edit)", "",
             "Cradle-to-gate, kg CO2-eq per kg of dried cyanocobalamin, one parameter changed at a time on the whole pipeline. Every background factor is an ASSUMED proxy (lca/factors.yaml), so the table says how much the result moves, not which value is right.", "",
             "Methane is the flowsheet's fugitive and unburnt methane, fossil and biogenic; fossil CO2 is the emission of the acetone, DMBI and cyanide carbon (the share in the surplus biogas fired for heat is in that heat's factor, D-011); "
             "flare is the surplus biogas flared, its unburnt methane and its fossil CO2 (D-010); "
             "effluent treatment is its N2O and CH4, aeration and ferric chloride (D-010).", "",
             "| case | kg CO2-eq per kg | change | electricity | molasses | purchased steam | acetone | fossil CO2 | methane | flare | effluent treatment | balance closed |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in res:
        by = r["by"]
        ch4 = by.get("emission:CH4", 0) + by.get("emission:CH4.biogenic", 0)
        lines.append(f"| {r['name']} | {r['total']:.0f} | {100 * (r['total'] / base - 1):+.0f} % | {by.get('feed:POWER', 0):.0f} | {by.get('feed:MOLF', 0):.0f} | {sum(by.get(k, 0) for k in PURCHASED_HEAT):.0f} | {by.get('feed:ACEF', 0):.0f} | {by.get('emission:CO2', 0):.0f} | {ch4:.0f} | {sum(by.get(k, 0) for k in FLARE):.0f} | {sum(by.get(k, 0) for k in EFFLUENT):.0f} | {'yes' if r['balance_ok'] else 'NO'} |")
    Path(ROOT / "lca/sensitivity.md").write_bytes(("\n".join(lines) + "\n").encode())
    print("\n".join(lines))


if __name__ == "__main__":
    main()
