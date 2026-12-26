"""Steady design point only. Component rates in kg/h, duties in kW. See DESIGN.md."""
import json
import os
from pathlib import Path


def balance():
    streams = {}

    def put(tag, acid=0, water=0, sulfate=0, fluoride=0, solvent=0):
        rates = dict(H3PO4=acid, H2O=water, H2SO4=sulfate, H2SIF6=fluoride, MIBK=solvent)
        total = sum(rates.values())
        streams[tag] = dict(flow=total, composition={k: v / total for k, v in rates.items()})
        return total

    # Rounded mass assay from phosphoric-acid-1 S33, water by difference.
    put("Feed", 7456.06, 2029.94, 386, 128)
    put("Reject", water=100, sulfate=193)
    conditioned = put("Clean", 7456.06, 1929.94, 193, 128)
    circulation = 5 * conditioned
    # ASSUMED patent sulfate transfer fraction and 90% scrub (D-002).
    sulfate = 193 * (71 * 266e-6) / (13 * 0.0026)
    residual = sulfate * 0.10
    acid = 7456.06 * 0.70
    # ASSUMED 1.5 wt% on wet aqueous phases, before wash liquor blending.
    bottom = (7456.06 - acid + 1629.94 + 193 - sulfate + 124) * .015 / .985
    weak = (acid + 4200 + residual + 1) * .015 / .985
    bleed = circulation * .0002
    organic = circulation - bottom
    put("Recycle", solvent=organic - bleed)
    put("Makeup", solvent=bottom + bleed)
    put("Purge", water=100, solvent=bleed)  # two liquid phases
    put("Loaded", acid, 300, sulfate, 4, organic)
    put("Bottom", 7456.06 - acid, 1629.94, 193 - sulfate, 124, bottom)
    put("Wash", water=200)
    put("Spent", water=200, sulfate=sulfate - residual, fluoride=3)
    put("Washed", acid, 300, residual, 1, organic)
    put("Return", 7456.06 - acid, 1829.94, 193 - residual, 127, bottom)
    put("Strip", water=4000)
    put("Lean", water=100, solvent=organic - weak)
    put("Weak", acid, 4200, residual, 1, weak)
    put("Heads", water=100, fluoride=0.99, solvent=weak)
    put("Drain", water=100, fluoride=0.99)
    put("Polished", acid, 4100, residual, 0.01)
    retained = acid / 0.85 - acid - residual - 0.01
    put("Acid", acid, retained, residual, 0.01)
    put("Condensate", water=4100 - retained)
    # ASSUMED latent heats and sensible/loss margin. Partial solvent still.
    for tag, heat in dict(Qev=(4100 - retained)*2300, Qstrip=100*2300 + weak*350,
                          Qrec=200*2300 + circulation*0.02*350).items():
        streams[tag] = dict(duty=heat*1.25/3600)
    streams["Work"] = dict(duty=150)
    return streams


if __name__ == "__main__":
    result = dict(contract="balance-output/1", script="scripts/balance.py",
                  cases={"design": balance()})
    if path := os.getenv("BALANCE_OUTPUT"):
        Path(path).write_text(json.dumps(result, indent=2))
    else:
        print(json.dumps(result, indent=2))
