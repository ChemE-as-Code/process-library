"""Steady design in kmol/h, reported by mass. Assumptions in DESIGN.md."""
import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MW = {c["id"]: c["molar_mass"] for c in
      yaml.safe_load((ROOT / "process/materials.yaml").read_text())["components"]}
# Liquid formation enthalpies, kJ/mol. H2 standard gas. See D-004.
HF = dict(AC=-120, W=-285.83, HPA=-420, DIM=-300, H2=0, PDO=-480.8, PR=-302.54)
RX = yaml.safe_load((ROOT / "process/reactions.yaml").read_text())["reactions"]


def mass(stream):
    return sum(MW[k] * v for k, v in stream.items())


def balance(x=0.4, selectivity=0.8, yield_pdo=0.81):
    # Fix contained product. Solve both recycle fixed points algebraically.
    pdo = 2500 / MW["PDO"] / 0.99
    hpa = pdo / yield_pdo
    reacted = hpa / selectivity
    charge = reacted / x
    overhead = charge - reacted
    recycle = overhead * 0.99
    fresh = charge - recycle
    moisture = fresh * MW["AC"] * 0.0288 / 0.9712 / MW["W"]
    water = charge * MW["AC"] * (1 / 0.169 - 1) / MW["W"]
    carry = overhead * MW["AC"] * 0.03 / MW["W"]
    dim = (reacted - hpa) / 2
    pr = hpa - pdo
    uptake = pdo + 2 * pr
    excess = uptake * 0.5
    liquor = dict(PDO=pdo, PR=pr, DIM=dim, W=water-reacted*selectivity-carry+pr)
    s = dict(
        A=dict(AC=fresh, W=moisture),
        B=dict(W=water-moisture-0.99*carry),
        C=dict(AC=recycle, W=0.99*carry),
        D=dict(AC=charge, W=water),
        E=dict(AC=overhead, W=water-hpa, DIM=dim, HPA=hpa),
        F=dict(AC=0.01*overhead, W=0.01*carry),
        G=dict(HPA=hpa, W=water-hpa-carry, DIM=dim),
        H=dict(H2=uptake+0.02*excess),
        J=dict(H2=0.98*excess),
        K=dict(**liquor, H2=excess),
        L=dict(H2=0.02*excess),
        M=liquor,
        N=dict(W=liquor["W"], PR=pr),
        P=dict(PDO=pdo, DIM=dim),
        R=dict(PDO=0.99*pdo),
        S=dict(PDO=0.01*pdo, DIM=dim),
    )
    values = {i: dict(flow=mass(v), composition={k: n*MW[k]/mass(v)
              for k, n in v.items()}) for i, v in s.items()}
    # Sensible allowance and latent loads including reflux (D-004).
    strip = (mass(s["E"])*4*15 + 2*overhead*MW["AC"]*(500+0.03*2300))/3600
    dry = (mass(s["M"])*4*45 + 2300*mass(s["N"]))/3600
    finish = (mass(s["P"])*3*50 + 3*600*mass(s["R"]))/3600
    heats = [sum(HF[k]*n for k, n in r["stoichiometry"].items()) for r in RX]
    hydration = -(heats[0]*hpa + heats[1]*dim)/3.6
    reduction = -(heats[2]*pdo + heats[3]*pr)/3.6
    for i, q in dict(QA=strip, QB=dry, QC=finish, POWER=2*mass(s["H"]),
                     QH=hydration, QR=reduction, QD=strip+dry+finish).items():
        values[i] = dict(duty=q)
    return values, heats


if __name__ == "__main__":
    values, heats = balance()
    print("Reaction heats (kJ/mol)", heats)
    for key, row in values.items():
        print(key, row)
    if target := os.getenv("BALANCE_OUTPUT"):
        Path(target).write_text(json.dumps({"contract": "balance-output/1",
            "script": "scripts/balance.py", "cases": {"design": values}}))
