# check-script: DESIGN.md D-005 to D-008 (hydrogen demand, sulfur balance, recovery, heat checks)
"""Hand balance of a Claus tail gas unit: hydrogenation, quench, selective amine absorption.

A check script (library ADR 0069) for a design brief without a flowsheet: standard library only,
one pass, no solver. Every input is sourced or ASSUMED in DESIGN.md D-005; the script stops with
an error when an element balance does not close or the brief's sulfur specification is missed.

    cheme run scripts/sulfur_balance.py      (or: python3 scripts/sulfur_balance.py)
"""

from __future__ import annotations

import math

# Atomic weights: IUPAC abridged conventional values, kg/kmol
AW = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "S": 32.06, "Ar": 39.95}
ATOMS = {
    "H2S": {"H": 2, "S": 1}, "SO2": {"S": 1, "O": 2}, "S8": {"S": 8},
    "COS": {"C": 1, "O": 1, "S": 1}, "CS2": {"C": 1, "S": 2}, "H2": {"H": 2},
    "CO2": {"C": 1, "O": 2}, "H2O": {"H": 2, "O": 1}, "N2": {"N": 2}, "Ar": {"Ar": 1},
}  # fmt: skip
MW = {k: sum(AW[e] * n for e, n in a.items()) for k, a in ATOMS.items()}

# Ideal-gas formation enthalpies at 298.15 K, kJ/mol (chemicals 1.5.2: CRC, TRC for S8, ATcT)
DHF = {"H2S": -20.6, "SO2": -296.8, "S8": 106.8, "COS": -142.0, "CS2": 116.7, "H2": 0.0,
       "H2O": -241.822, "CO2": -393.474, "CH4": -74.534}  # fmt: skip

# Feed: sulfur-recovery-1, streams S15 (Claus tail gas) and S1 (acid gas), read 2026-12-27
S15_KG_H = 10350.6
S15 = {"H2S": 0.0150009, "SO2": 0.000699447, "H2O": 0.33644, "CO2": 0.0378548,
       "N2": 0.602827, "Ar": 0.00717723}  # fmt: skip
S15_KPA = 129.0
CLAUS_FEED_S = 4166.67 / 0.985 / AW["S"]  # kmol/h S fed to the furnace: 100 t/d at 98.5 %
S_VAPOUR_KPA = 0.0623  # sulfur at 433.15 K, thermo 0.6.1 VDI_PPDS, taken as S8
Y_COS, Y_CS2 = 600e-6, 610e-6  # test gas of US 11,136,511 B2

# Unit
X_COS = X_CS2 = 0.95  # ASSUMED, SO2 and S8 converted completely (ASSUMED)
Y_H2_RESIDUAL = 0.020  # in the quenched gas, ASSUMED beside 0.0215 measured
PW40 = 7.385  # water vapour pressure at 313.15 K, kPa (IAPWS-95)
P_QUENCH, P_ABS_TOP, P_REFLUX = 122.0, 116.3, 170.0  # kPa(a)
Y_H2S_SLIP = 100e-6  # in the absorber off-gas, ASSUMED beside 104 ppmv simulated for a plant
CO2_PICKUP = 4.75 / 58.27  # fraction of the CO2 absorbed, plant data
SOUR_H2S = 50e-3  # kg H2S per m3 of quench condensate (REF BREF Table 4.88)
SPEC = 250e-6  # total reduced sulfur in the off-gas
SRU_SO2 = 30.4  # kg SO2 per t of sulfur of sulfur-recovery-1


def elements(*streams: dict[str, float]) -> dict[str, float]:
    out = dict.fromkeys(AW, 0.0)
    for s in streams:
        for k, n in s.items():
            for e, c in ATOMS[k].items():
                out[e] += n * c
    return out


def closes(name: str, into: list[dict], out: list[dict], tol: float = 1e-9) -> None:
    a, b = elements(*into), elements(*out)
    for e in AW:
        if abs(a[e] - b[e]) > tol * max(a[e], 1.0):
            raise SystemExit(f"{name}: element {e} does not close: {a[e]} in, {b[e]} out")


def saturate(dry: dict[str, float], p: float) -> dict[str, float]:
    y = PW40 / p
    return {**dry, "H2O": sum(dry.values()) * y / (1 - y)}


def feed(y_cos: float = Y_COS, y_cs2: float = Y_CS2) -> dict[str, float]:
    """S15 with the species sulfur-recovery-1 leaves out. COS and CS2 are formed from its CO2
    and H2S (water back), the sulfur vapour is taken from the last condenser's liquid."""
    n = S15_KG_H / sum(y * MW[k] for k, y in S15.items())
    f = {k: n * y for k, y in S15.items()}
    cos, cs2 = n * y_cos, n * y_cs2
    f["H2S"] -= cos + 2 * cs2
    f["CO2"] -= cos + cs2
    f["H2O"] += cos + 2 * cs2
    f |= {"COS": cos, "CS2": cs2, "S8": n * S_VAPOUR_KPA / (S15_KPA - S_VAPOUR_KPA)}
    return f


def unit(f: dict[str, float], x_hyd: float = X_COS) -> dict:
    # SO2 + 3 H2 -> H2S + 2 H2O; S8 + 8 H2 -> 8 H2S; COS + H2O -> H2S + CO2;
    # CS2 + 2 H2O -> 2 H2S + CO2
    cos, cs2 = x_hyd * f["COS"], x_hyd * f["CS2"]
    demand = 3 * f["SO2"] + 8 * f["S8"]
    r = {"H2S": f["H2S"] + f["SO2"] + 8 * f["S8"] + cos + 2 * cs2,
         "COS": f["COS"] - cos, "CS2": f["CS2"] - cs2, "CO2": f["CO2"] + cos + cs2,
         "H2O": f["H2O"] + 2 * f["SO2"] - cos - 2 * cs2, "N2": f["N2"], "Ar": f["Ar"]}  # fmt: skip
    # quench: saturated at 313.15 K; residual hydrogen sets the import
    y_w = PW40 / P_QUENCH
    dry = {k: v for k, v in r.items() if k != "H2O"}
    residual = Y_H2_RESIDUAL * sum(dry.values()) / (1 - y_w - Y_H2_RESIDUAL)
    h2 = {"H2": demand + residual}
    r["H2"] = dry["H2"] = residual
    closes("hydrogenation", [f, h2], [r])
    q = saturate(dry, P_QUENCH)
    sour = {"H2O": r["H2O"] - q["H2O"]}
    sour["H2S"] = sour["H2O"] * MW["H2O"] / 1000 * SOUR_H2S / MW["H2S"]
    q["H2S"] -= sour["H2S"]
    # absorber and regenerator: H2S slip, COS and CS2 pass, part of the CO2 absorbed
    off = {k: v for k, v in q.items() if k not in ("H2O", "H2S")}
    off["CO2"] *= 1 - CO2_PICKUP
    others = sum(off.values())
    y_w = PW40 / P_ABS_TOP
    off["H2S"] = others * Y_H2S_SLIP / (1 - y_w - Y_H2S_SLIP)
    off = saturate(off, P_ABS_TOP)
    acid = saturate({"H2S": q["H2S"] - off["H2S"], "CO2": q["CO2"] - off["CO2"]}, P_REFLUX)
    makeup = {"H2O": off["H2O"] + acid["H2O"] - q["H2O"]}
    closes("unit", [f, h2, makeup], [sour, off, acid])
    return {"feed": f, "h2": h2, "reactor": r, "quenched": q, "sour": sour, "off": off,
            "acid": acid, "makeup": makeup, "demand": demand}  # fmt: skip


def sulfur(s: dict[str, float]) -> float:
    return elements(s)["S"]


def kg(s: dict[str, float]) -> float:
    return sum(n * MW[k] for k, n in s.items())


def recovery(u: dict) -> dict[str, float]:
    """Claus furnace load fixed: the recycle displaces fresh acid gas."""
    tail, recycle = sulfur(u["feed"]), sulfur(u["acid"])
    fresh, product = CLAUS_FEED_S - recycle, CLAUS_FEED_S - tail
    lost = sulfur(u["off"]) + sulfur(u["sour"])
    if abs(fresh - product - lost) > 1e-9 * fresh:
        raise SystemExit("sulfur over Claus section plus unit does not close")
    return {"claus": product / CLAUS_FEED_S, "unit": recycle / tail, "overall": product / fresh,
            "product": product * AW["S"], "fresh": fresh * AW["S"], "lost": lost * AW["S"],
            "so2": sulfur(u["off"]) * MW["SO2"] / (product * AW["S"]) * 1000}  # fmt: skip


def reduced_sulfur(u: dict) -> float:
    return sulfur(u["off"]) / sum(u["off"].values())


def show(name: str, s: dict[str, float]) -> None:
    n = sum(s.values())
    parts = ", ".join(f"{k} {v / n * 100:.4g}" for k, v in s.items() if v > 1e-12)
    print(f"{name:26s}{n:9.3f} kmol/h {kg(s):9.1f} kg/h  S {sulfur(s) * AW['S']:8.3f} kg/h | mol%: {parts}")


def main() -> None:
    u = unit(feed())
    for name, key in [("tail gas", "feed"), ("hydrogen import", "h2"), ("reactor outlet", "reactor"),
                      ("quenched gas", "quenched"), ("sour water", "sour"), ("off-gas", "off"),
                      ("recycle acid gas", "acid"), ("water make-up", "makeup")]:  # fmt: skip
        show(name, u[key])
    r = recovery(u)
    s_in, s_out = sulfur(u["feed"]), sum(sulfur(u[k]) for k in ("sour", "off", "acid"))
    print(f"sulfur closure {100 * (s_out / s_in - 1):+.2e} %")
    f = u["feed"]
    print(f"H2 demand {u['demand']:.3f} kmol/h (SO2 {3 * f['SO2']:.3f}, sulfur vapour {8 * f['S8']:.3f}); "
          f"import {u['h2']['H2']:.3f} kmol/h = {kg(u['h2']):.2f} kg/h")  # fmt: skip
    print("recovery %: " + ", ".join(f"{k} {r[k] * 100:.3f}" for k in ("claus", "unit", "overall")))
    print("sulfur kg/h: " + ", ".join(f"{k} {r[k]:.2f}" for k in ("fresh", "product", "lost")))
    print(f"off-gas reduced sulfur {reduced_sulfur(u) * 1e6:.0f} ppmv; SO2 after incineration "
          f"{r['so2']:.2f} kg/t S against {SRU_SO2} in sulfur-recovery-1")  # fmt: skip
    t = r["product"] / 1000
    print(f"per t S: H2 {kg(u['h2']) / t:.2f} kg, sour water {kg(u['sour']) / t:.0f} kg")

    print("\nhydrolysis conversion of COS and CS2 (both): reduced sulfur, overall recovery")
    for x in (0.70, 0.80, 0.90, 0.95, 0.99):
        v = unit(feed(), x)
        print(f"  {x:.2f}: {reduced_sulfur(v) * 1e6:4.0f} ppmv, {recovery(v)['overall'] * 100:.3f} %")
    lo, hi = 0.5, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if reduced_sulfur(unit(feed(), mid)) < SPEC else (mid, hi)
    print(f"  {SPEC * 1e6:.0f} ppmv needs {hi:.3f}")

    # Heat. Gas heat capacity from sulfur-recovery-1's third reheater (Q4 on S19, 426.87-483.15 K)
    y19 = {"H2S": 0.013999, "SO2": 0.00065273, "H2O": 0.313969, "CO2": 0.0353264, "N2": 0.614736, "Ar": 0.00731902}
    n19 = 11193.3 / (sum(y * MW[k] for k, y in y19.items()) + 0.0139981 * 2 * AW["O"])
    cp = 215.8 * 3600 / (n19 * (483.15 - 426.87))  # kJ/kmol/K
    n = sum(f.values())
    heat = n * cp * (503.15 - 433.15) / 3600
    dh = {
        "SO2 + 3 H2": DHF["H2S"] + 2 * DHF["H2O"] - DHF["SO2"],
        "1/8 S8 + H2": DHF["H2S"] - DHF["S8"] / 8,
        "COS + H2O": DHF["H2S"] + DHF["CO2"] - DHF["COS"] - DHF["H2O"],
        "CS2 + 2 H2O": 2 * DHF["H2S"] + DHF["CO2"] - DHF["CS2"] - 2 * DHF["H2O"],
    }
    print("\n" + "; ".join(f"{k}: {v:.1f} kJ/mol" for k, v in dh.items()))
    q = -(f["SO2"] * dh["SO2 + 3 H2"] + 8 * f["S8"] * dh["1/8 S8 + H2"]
          + X_COS * f["COS"] * dh["COS + H2O"] + X_CS2 * f["CS2"] * dh["CS2 + 2 H2O"])  # MJ/h  # fmt: skip
    print(f"cp {cp:.1f} kJ/kmol/K; feed heater 433 to 503 K {heat:.0f} kW; reactor rise {q * 1000 / (n * cp):.0f} K")
    print(f"per mol% in the feed: SO2 {-dh['SO2 + 3 H2'] * 10 / cp:.0f} K, O2 (to water) {-2 * DHF['H2O'] * 10 / cp:.0f} K")
    spare = u["reactor"]["H2"] / 3
    print(f"residual H2 covers {spare:.2f} kmol/h more SO2: {(f['SO2'] + spare) / n * 100:.2f} mol% in the tail gas")

    # In-line burner: CH4 at a fraction lam of stoichiometric air leaves x = 4 (1 - lam) mol H2
    # equivalent per mol CH4; the rest of its heat of combustion heats the tail gas to 563 K.
    lhv = DHF["CH4"] - DHF["CO2"] - 2 * DHF["H2O"]
    print("\nin-line burner sized to heat the tail gas from 433 to 563 K:")
    for lam in (0.75, 0.85, 0.95):
        x = 4 * (1 - lam)
        gas = 3 + 2 * lam * 0.79042 / 0.20958  # CO2, H2O, H2 (CO shifted) and air inerts per CH4
        net = (lhv + x * DHF["H2O"]) * 1000 - gas * cp * (563.15 - 298.15)
        fuel = n * cp * (563.15 - 433.15) / net
        print(f"  {lam:.2f} of stoichiometric air: CH4 {fuel:.2f} kmol/h, H2 equivalent {fuel * x:.2f} kmol/h "
              f"({fuel * x / u['demand']:.1f} x demand), gas +{fuel * gas / n * 100:.0f} %")  # fmt: skip

    # Solvent and reboiler: two bounds
    h2s, co2 = u["acid"]["H2S"], u["acid"]["CO2"]
    mdea = 119.164
    load = (16.53 + 4.75) / (150000 * 0.25 / mdea)
    plant_circ = (h2s + co2) / load * mdea / 0.25 / 1000  # t/h of 25 wt% MDEA
    plant_mw = plant_circ * 21.35 / 150
    low_circ = h2s * MW["H2S"] / 0.010 / 1000  # t/h at 1 wt% H2S in the rich solvent
    low_mw = low_circ * 0.81 * 119.83 / 1000 * 2100 / 3600  # 0.81 lb/US gal, 1 t/m3, 2100 kJ/kg
    print(f"\nrich loading of the plant {load:.3f} mol acid gas/mol MDEA")
    print(f"circulation {low_circ:.0f} to {plant_circ:.0f} t/h, reboiler {low_mw:.1f} to {plant_mw:.1f} MW "
          f"= {low_mw * 1000 / t:.0f} to {plant_mw * 1000 / t:.0f} kWh/t S")  # fmt: skip

    if reduced_sulfur(u) > SPEC or r["overall"] < 0.999:
        raise SystemExit("the brief's specification (250 ppmv, 99.9 %) is missed")


if __name__ == "__main__":
    main()
