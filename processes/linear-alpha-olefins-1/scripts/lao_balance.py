"""Independent concept balance of linear-alpha-olefins-1 (Schulz-Flory chain growth).

Provenance and cross-check, not a flowsheet solver. It derives from the design decisions in
DESIGN.md (D-002, D-004, D-005, D-012) the distribution of the ethylene over the olefins, the
conversions written into process/reactions.yaml, the fresh ethylene flow of the design basis and
the ideal-gas reaction heat, and prints the olefin cuts the DWSIM run of the flowsheet should
reproduce. Run: python3 scripts/lao_balance.py   (stdlib only)

The flowsheet cites its fresh ethylene flow S1 from here (balance-output contract of the library,
ADR 0027); every other stream value and duty except Q4 (D-018) is the DWSIM run, not this script.
"""

MW = {2: 28.054, 4: 56.108, 6: 84.162, 8: 112.216, 10: 140.270, 12: 168.324, 14: 196.378,
      16: 224.432, 18: 252.486, 20: 280.540}
# ideal-gas formation enthalpies, kJ/kmol (process/materials.yaml); ethylene 52560
DHF = {4: -30.0, 6: -43500.0, 8: -81300.0, 10: -123300.0, 12: -165400.0, 14: -206520.0,
       16: -248400.0, 18: -289030.0, 20: -330240.0}
DHF_ETY = 52560.0

# D-004 (ASSUMED): Schulz-Flory K as the mole ratio [C(n+2)]/[Cn], conversion of ethylene per pass
K = 0.75
X_PASS = 0.75
# D-002 (ASSUMED): 200 kt/a of olefins at 8000 h/a; ethylene is converted completely overall (D-005)
PRODUCT_KG_H = 200e6 / 8000


def mass_shares():
    """Mass share of each olefin Cn (n = 2j) in the oligomer; the C20+ tail lumped into C20."""
    w = {j: j * (1 - K) * K ** (j - 2) for j in range(2, 800)}
    total = sum(w.values())
    shares = {2 * j: w[j] / total for j in range(2, 10)}
    shares[20] = sum(w[j] for j in range(10, 800)) / total
    return shares


def main():
    sh = mass_shares()
    print(f"K = {K}, conversion per pass {X_PASS}, product {PRODUCT_KG_H:.0f} kg/h")
    print("carbon number: mass share, conversion of inlet ethylene, kg/h, heat of reaction kJ/kmol olefin")
    q_kw = 0.0
    for n, w in sh.items():
        kg_h = w * PRODUCT_KG_H
        j = n // 2
        dh = DHF[n] - j * DHF_ETY
        q_kw += -dh * kg_h / MW[n] / 3600.0
        print(f"  C{n:<2d} {w:.7f} {X_PASS * w:.7f} {kg_h:10.1f} {dh:12.0f}")
    print(f"sum of shares {sum(sh.values()):.9f}; sum of conversions {X_PASS * sum(sh.values()):.9f}")
    print(f"fresh ethylene {PRODUCT_KG_H:.1f} kg/h (all converted, no loss); recycle at 0.75 per pass "
          f"{PRODUCT_KG_H * (1 - X_PASS) / X_PASS:.0f} kg/h of ethylene in the reactor outlet")
    print(f"reaction heat, ideal gas basis: {q_kw:.0f} kW removed")
    c1214 = sh[12] + sh[14]
    c1618 = sh[16] + sh[18]
    print(f"cuts, kg/h: C4 {sh[4]*PRODUCT_KG_H:.0f}, C6 {sh[6]*PRODUCT_KG_H:.0f}, C8 {sh[8]*PRODUCT_KG_H:.0f}, "
          f"C10 {sh[10]*PRODUCT_KG_H:.0f}, C12-14 {c1214*PRODUCT_KG_H:.0f}, C16-18 {c1618*PRODUCT_KG_H:.0f}, "
          f"C20+ {sh[20]*PRODUCT_KG_H:.0f}")
    write_balance_output({"design": {"S1": {"flow": {"value": PRODUCT_KG_H, "basis": "mass"}}}})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import json
    import os
    from pathlib import Path

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
