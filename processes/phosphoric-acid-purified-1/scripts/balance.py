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
    # ASSUMED recovery of solvent from lean organic, with a small bleed.
    recycle = circulation * 0.9998
    put("Recycle", solvent=recycle)
    put("Makeup", solvent=circulation - recycle)
    put("Purge", water=100, solvent=circulation - recycle)

    # Lumped countercurrent bank, ASSUMED net acid transfer 70%.
    acid = 7456.06 * 0.70
    put("Loaded", acid, 300, 2, 4, circulation)
    put("Bottom", 7456.06 - acid, 1629.94, 191, 124)
    put("Wash", water=200)
    put("Spent", water=200, sulfate=1.8, fluoride=3)
    put("Washed", acid, 300, 0.2, 1, circulation)
    put("Return", 7456.06 - acid, 1829.94, 192.8, 127)
    put("Strip", water=4000)
    put("Lean", water=100, solvent=circulation - 2)
    put("Weak", acid, 4200, 0.2, 1, 2)
    put("Heads", water=100, fluoride=0.99, solvent=2)
    put("Drain", water=100, fluoride=0.99)
    put("Polished", acid, 4100, 0.2, 0.01)
    retained = acid / 0.85 - acid - 0.21
    put("Acid", acid, retained, 0.2, 0.01)
    put("Condensate", water=4100 - retained)
    # ASSUMED latent heats and sensible/loss margin. Partial solvent still.
    for tag, heat in dict(Qev=(4100 - retained)*2300, Qstrip=100*2300,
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
