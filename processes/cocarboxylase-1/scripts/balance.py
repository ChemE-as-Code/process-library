"""Plant-boundary balances of cocarboxylase-1 from the written flowsheet (a cross-check of core's).

Run with `cheme run scripts/balance.py` (or any Python with PyYAML) in the process folder. It
reads process/materials.yaml and process/flowsheet.yaml, converts every stream's composition to
kg/h, and prints (a) the mass and element balances (C, H, N, O, P, S, Cl, Na) over the plant
boundary (feeds and products with a material stream), (b) the inventory per kg of product, and
(c) the phosphorus, chlorine, nitrogen and sulfur fates. It does not feed the flowsheet (the
flowsheet's values are core's, `cheme process propagate`), so ADR 0027's balance-output contract
does not apply (DESIGN.md D-015).
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MW_EL = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "P": 30.974, "S": 32.06, "Cl": 35.45, "Na": 22.990}


def formula(f):
    d = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
        d[el] = d.get(el, 0) + (int(n) if n else 1)
    return d


def main():
    mats = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    flow = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    comp = {c["id"]: c for c in mats["components"]}
    mw = {k: c["molar_mass"] for k, c in comp.items()}
    elems = {k: formula(c["formula"]) for k, c in comp.items()}
    feeds = {f["id"]: f for f in flow["feeds"]}
    prods = {p["id"]: p for p in flow["products"]}

    def kg(stream):
        st = stream["state"]["design"]
        f = st["flow"]["value"]
        c = st["composition"]
        v = c["values"]
        if c["basis"] == "mole_fraction":
            m = sum(x * mw[k] for k, x in v.items())
            return {k: f * x * mw[k] / m for k, x in v.items()}
        return {k: f * x for k, x in v.items()}

    inn, out = {}, {}
    product_kg = 0.0
    for s in flow["streams"]:
        if s.get("kind") == "energy":
            continue
        a, b = s["from"].split(".")[0], s["to"].split(".")[0]
        if a in feeds and feeds[a]["category"] != "utility":
            inn[s["id"]] = (a, kg(s))
        if b in prods and prods[b]["category"] != "utility":
            out[s["id"]] = (b, kg(s))
            if b == "PROD":
                product_kg = kg(s)["THDP4W"]
    def element_kmol(side):
        tot = {}
        for _, (_, d) in side.items():
            for k, m in d.items():
                for el, n in elems[k].items():
                    tot[el] = tot.get(el, 0.0) + m / mw[k] * n
        return tot
    ei, eo = element_kmol(inn), element_kmol(out)
    mi = sum(sum(d.values()) for _, d in inn.values())
    mo = sum(sum(d.values()) for _, d in out.values())
    print(f"Plant boundary (design case): in {mi:.4f} kg/h, out {mo:.4f} kg/h, residual {mi - mo:+.2e}")
    print("element   in kmol/h   out kmol/h   residual   rel")
    for el in sorted(ei):
        r = ei[el] - eo.get(el, 0.0)
        print(f"{el:>4} {ei[el]:12.6g} {eo.get(el, 0):12.6g} {r:+10.2e} {r / ei[el]:+8.1e}")
    print(f"\nProduct THDP4W {product_kg:.5f} kg/h; per kg of crystals:")
    print("input stream            kg/kg")
    for sid, (node, d) in inn.items():
        print(f"{node:<8}{sid:<10}{sum(d.values()) / product_kg:10.4f}")
    print("output stream           kg/kg")
    for sid, (node, d) in out.items():
        print(f"{node:<8}{sid:<10}{sum(d.values()) / product_kg:10.4f}")
    print("\nFates of P, Cl, N and S (kg of the element per kg of crystals):")
    for el in ("P", "Cl", "N", "S"):
        row = []
        for sid, (node, d) in out.items():
            e = sum(m / mw[k] * elems[k].get(el, 0) * MW_EL[el] for k, m in d.items()) / product_kg
            if e > 1e-9:
                row.append(f"{node}:{e:.4g}")
        ein = sum(sum(m / mw[k] * elems[k].get(el, 0) * MW_EL[el] for k, m in d.items()) for _, (_, d) in inn.items()) / product_kg
        print(f"  {el}: in {ein:.4g}; out " + ", ".join(row))


if __name__ == "__main__":
    sys.exit(main())
