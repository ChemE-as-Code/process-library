"""Full shift of discovery brief 1305's ASSUMED coal batch, DESIGN D-2."""
import json
import os
from pathlib import Path

# Rounded engineering atomic masses in kg/kmol, ash tracked as silica.
mw = dict(FUEL=1500, ASH=60, O2=32, H2O=18, N2=28, H2=2, CO=28,
          CO2=44, H2S=34, NH3=17)
batch = {
    "S1": dict(FUEL=1, ASH=2.5),
    "S2": dict(O2=39.5),
    "S3": dict(H2O=120),
    "S4": dict(ASH=2.5),
    "S5": dict(CO=90, CO2=10, H2=60, H2O=99, N2=1, H2S=1),
    "S6": dict(CO2=100, H2=150, H2O=9, N2=1, H2S=1),
    "S7": dict(H2O=9),
    "S8": dict(CO2=100),
    "S9": dict(H2S=1),
    "S10": dict(H2=150, N2=1),
    "S11": dict(N2=49),
    "S12": dict(H2=150, N2=50),
    "S13": dict(NH3=100),
}
scale = 1e6 / 24 / (100 * mw["NH3"])
results = {}
for key, amounts in batch.items():
    mass = sum(n * mw[k] for k, n in amounts.items())
    results[key] = dict(flow=mass * scale,
                        composition={k: n / sum(amounts.values()) for k, n in amounts.items()})

# Independent atomic inventory including inert ash.
atoms = dict(FUEL=(100,80,10,2,1,0), ASH=(0,0,2,0,0,1), O2=(0,0,2,0,0,0),
             H2O=(0,2,1,0,0,0), N2=(0,0,0,2,0,0), H2=(0,2,0,0,0,0),
             CO=(1,0,1,0,0,0), CO2=(1,0,2,0,0,0), H2S=(0,2,0,0,1,0),
             NH3=(0,3,0,1,0,0))
for block in [(1,2,3,-4,-5), (5,-6), (6,-7,-8,-9,-10), (10,11,-12), (12,-13)]:
    residual = [0] * 7
    for i in block:
        for k, n in batch[f"S{abs(i)}"].items():
            for j, a in enumerate((*atoms[k], mw[k])):
                residual[j] += (n if i > 0 else -n) * a
    assert not any(residual), (block, residual)
print("All blocks close in C H O N S Si and mass")
if target := os.getenv("BALANCE_OUTPUT"):
    Path(target).write_text(json.dumps({"contract": "balance-output/1",
        "script": "scripts/balance.py", "cases": {"design": results}}))
