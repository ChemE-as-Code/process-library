"""What core cannot calculate in the granulated ammonium nitrate plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml (ten
design specifications, three tears). This script reads the propagated streams and gives:

- the duties and mixing temperatures of the neutralisation, evaporation and condensate sections,
  as ammonium-nitrate-1's scripts/balance.py does for the same equipment (its D-008);
- the heat balance of the granulation loop (granulator, dryer, cyclones, screens, cooler), which
  gives the air the spec `air` holds: no heat but the air conditioner's enters the loop;
- the cooler's air temperature (S47), the air conditioner's duty (Q14, on process steam);
- the scrubber's adiabatic saturation: its temperature (S27, S28, S29) and the water it evaporates;
- the electricity of the fans (P1), pumps (P2) and solids drives (P3).

Printed and entered in the flowsheet by hand (DESIGN.md L-1): the water shares of D101, E201 and
DR401, the air ratio, and S301's shares of water, dust and ammonia.

Enthalpy basis: each component as a liquid at 298.15 K with process/materials.yaml's constant
heat capacities, the basis of core's conversion-step duty (ADR 0059); ammonia, nitrogen and oxygen
as gases; water vapour with its heat of vaporization at its temperature (thermo 0.6.1); solid
ammonium nitrate with its heat of fusion, CRC solid heat capacity (chemicals 1.5.2) and crystal
transitions (Laurent 2002, SRC-8).

Run: cheme run scripts/balance.py (writes the balance output of ADR 0027 when BALANCE_OUTPUT
names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462  # kJ/(kmol K)
NM3 = 22.414  # Nm3/kmol
SOLIDS = ("AN", "MGS", "CLY")

AN_TM, AN_HFUS, AN_CPS = 442.85, 5860.0, 139.3  # chemicals 1.5.2: K, kJ/kmol, kJ/(kmol K) (CRC)
# I->II at 125.2 degC, 13.25 kcal/kg, and II->III at 84.2 degC, 4.03 kcal/kg (SRC-8, Table 4)
AN_TRANSITIONS = ((398.35, 13.25 * 4.1868 * 80.043), (357.35, 4.03 * 4.1868 * 80.043))

AN_D101, AN_E201 = 0.76, 0.95  # wt% targets (D-005)
WATER_PRODUCT = 0.003  # kg water per kg dried granules (D-007), ASSUMED
DUST_MG, NH3_MG = 30.0, 50.0  # mg/Nm3 dry, EFMA Booklet No. 6 section 8.1.1 (D-007)

FAN_DP_KPA = 10.0  # cooler bed and plate 4, dryer 1, cyclones 1.5, scrubber 2.5, ducts 1, ASSUMED
FAN_EFF = 0.75  # fan and motor, ASSUMED
PUMP_EFF = 0.65  # pump and motor, ASSUMED
LOOP_CIRCULATION, LOOP_DP_KPA = 10.0, 300.0  # neutraliser loop, as ammonium-nitrate-1, ASSUMED
RO_DP_KPA = 3000.0  # ASSUMED
VACUUM_KW = 50.0  # vacuum pumps of E-201, ASSUMED allowance
SCRUB_L_PER_NM3 = 2.0  # scrubber circulation per Nm3 of gas, ASSUMED
DRIVES_KW = {  # ASSUMED allowances for the solids handling (D-008)
    "granulator drum": 300.0,
    "dryer drum": 350.0,
    "elevators and conveyors": 200.0,
    "screens": 60.0,
    "crushers": 120.0,
    "coating drum": 50.0,
}
DP = {"S01": 600.0, "S05": 600.0, "S13": 100.0, "S17": 400.0, "S29": 300.0, "S30": 300.0, "S33": 100.0}  # kPa, ASSUMED
RHO = {"S01": 680.0, "S05": 1370.0, "S13": 1400.0, "S17": 1400.0, "S29": 1100.0, "S30": 990.0, "S33": 990.0}  # kg/m3, ASSUMED

_WATER = None


def water():
    global _WATER
    if _WATER is None:
        from thermo import Chemical

        _WATER = Chemical("7732-18-5")
    return _WATER


def bisect(f, lo: float, hi: float) -> float:
    """Root of an increasing or decreasing f between lo and hi."""
    sign = f(lo) > 0
    if sign == (f(hi) > 0):
        raise ValueError(f"no root between {lo} and {hi}")
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (f(mid) > 0) == sign else (lo, mid)
    return (lo + hi) / 2


class Plant:
    def __init__(self) -> None:
        def load(rel: str) -> dict:
            return yaml.safe_load((ROOT / rel).read_text(encoding="utf-8"))

        fs = load("process/flowsheet.yaml")
        comps = load("process/materials.yaml")["components"]
        self.mw = {c["id"]: c["molar_mass"] for c in comps}
        self.cp = {c["id"]: c["liquid_heat_capacity"] for c in comps}
        self.dhr = next(r for r in load("process/reactions.yaml")["reactions"] if r["id"] == "NEU")["heat_of_reaction"]["value"]
        self.st = {s["id"]: s["state"]["design"] for s in fs["streams"] if "state" in s}
        self.n = {sid: self.kmol(st) for sid, st in self.st.items() if "flow" in st}
        self.t = {sid: st["temperature"]["value"] for sid, st in self.st.items() if "temperature" in st}

    def kmol(self, st: dict) -> dict[str, float]:
        comp, flow = st["composition"], st["flow"]["value"]
        x = {c: v for c, v in comp["values"].items() if v > 0}
        if comp["basis"] == "mole_fraction":
            total = flow / sum(v * self.mw[c] for c, v in x.items())
            return {c: total * v for c, v in x.items()}
        return {c: flow * v / self.mw[c] for c, v in x.items()}

    def kg(self, sid: str, c: str) -> float:
        return self.n[sid].get(c, 0.0) * self.mw[c]

    def flow(self, sid: str) -> float:
        return self.st[sid]["flow"]["value"]

    def duty(self, sid: str) -> float:
        return self.st[sid].get("duty", {}).get("value", float("nan"))

    def liq(self, n: dict[str, float], t: float) -> float:
        """kW on the liquid basis (ammonia, nitrogen and oxygen as gases)."""
        return sum(v * self.cp[c] for c, v in n.items()) * (t - T0) / 3600.0

    def vap(self, n: dict[str, float], t: float) -> float:
        """kW: as liq, its water vaporised at t and its ammonium nitrate (dust) solid."""
        dust = {c: v for c, v in n.items() if c in SOLIDS}
        rest = {c: v for c, v in n.items() if c not in SOLIDS}
        return self.liq(rest, t) + rest.get("H2O", 0.0) * water().EnthalpyVaporization(t) / 3600.0 + self.sol(dust, t)

    def sol(self, n: dict[str, float], t: float) -> float:
        """kW: granules or dust, the ammonium nitrate solid in the crystal form stable at t."""
        rest = {c: v for c, v in n.items() if c != "AN"}
        released = sum(h for t_tr, h in AN_TRANSITIONS if t < t_tr)
        an = self.cp["AN"] * (AN_TM - T0) - AN_HFUS - released + AN_CPS * (t - AN_TM)
        return self.liq(rest, t) + n.get("AN", 0.0) * an / 3600.0

    def mix_t(self, *sids: str) -> float:
        """K: liquids (or the neutraliser's feed) mixed adiabatically."""
        h = sum(self.liq(self.n[s], self.t[s]) for s in sids)
        cp = sum(v * self.cp[c] for s in sids for c, v in self.n[s].items()) / 3600.0
        return T0 + h / cp


def front_end(p: Plant, out: dict) -> dict[str, float]:
    """Neutralisation, evaporation, condensate: as ammonium-nitrate-1, without its concentrator."""
    for step, inlet, liquid, target in (("D101", "S11", "S13", AN_D101), ("E201", "S15", "S17", AN_E201)):
        an = p.kg(liquid, "AN")
        other = p.flow(liquid) - an - p.kg(liquid, "H2O")
        share = 1.0 - (an / target - an - other) / p.kg(inlet, "H2O")
        print(f"{step}: {an / p.flow(liquid) * 100:.3f} wt% AN in {liquid}; water share for {target * 100:.0f} wt%: {share:.5f}")

    n, t = p.n, p.t
    t10, t15, t30 = p.mix_t("S03", "S07"), p.mix_t("S13", "S29", "S32"), p.mix_t("S14", "S18")
    out["S10"], out["S15"] = {"temperature": round(t10, 2)}, {"temperature": round(t15, 2)}
    out["S30"] = out["S31"] = {"temperature": round(t30, 2)}

    q03 = n["S12"]["H2O"] * water().EnthalpyVaporization(t["S11"]) / 3600.0
    released = -(n["S10"]["HNO3"] - n["S11"].get("HNO3", 0.0)) * p.dhr / 3600.0
    q04 = released - p.liq(n["S11"], t["S11"]) + p.liq(n["S10"], t10) - q03
    need = p.vap(n["S16"], t["S16"]) + p.liq(n["S17"], t["S17"]) - p.liq(n["S15"], t15)
    q11 = need - q04
    q_e203 = p.vap(n["S12"], t["S12"]) - p.liq(n["S14"], t["S14"])

    from thermo import Chemical

    nh3 = Chemical("7664-41-7")
    t_sat = nh3.VaporPressure.solve_property(p.st["S01"]["pressure"]["value"] * 1000.0)
    q01 = n["S01"]["NH3"] / 3600.0 * (
        nh3.HeatCapacityLiquid.T_dependent_property_integral(t["S01"], t_sat)
        + nh3.EnthalpyVaporization(t_sat)
        + nh3.HeatCapacityGas.T_dependent_property_integral(t_sat, t["S02"]))
    q02 = p.liq(n["S07"], t["S07"]) - p.liq(n["S06"], t["S06"])
    q06 = p.vap(n["S16"], t["S16"]) - p.liq(n["S18"], t["S18"]) - q01 - q02
    q09 = p.liq(n["S31"], t30) - p.liq(n["S36"], t["S36"])
    # the air conditioner H-401 on the process steam, before the surplus goes to cooling water
    q14 = p.liq(n["S43"], t["S43"]) - p.liq(n["S23"], t["S23"])
    q05 = q_e203 - q11 - q14
    print(f"R101: released {released:.1f} kW; Q04 {q04:.1f} here, {p.duty('Q04'):.1f} core; E201 needs {need:.1f}")
    print(f"E203: {q_e203:.1f} kW, of which E201 {q11:.1f}, H401 {q14:.1f}, cooling water {q05:.1f}")
    duties = {"Q01": q01, "Q02": q02, "Q03": q03, "Q05": q05, "Q06": q06, "Q09": q09, "Q11": q11, "Q14": q14}
    out.update({k: {"duty": round(v, 1)} for k, v in duties.items()})
    return duties | {"released": released}


def granulation(p: Plant, out: dict) -> None:
    """The loop's heat balance (adiabatic) gives the air; the cooler's gives its air temperature."""
    n, t = p.n, p.t
    product = p.flow("S25")
    t_gas = t["S48"]
    air = n["S43"]
    gas = {c: v for c, v in n["S49"].items() if c not in ("N2", "O2")}
    given = (p.liq(n["S22"], t["S22"]) + p.sol(n["S41"], t["S41"])
             - p.sol(n["S46"], t["S46"]) - p.vap(gas, t_gas))
    per_kmol = sum(air[c] * p.cp[c] for c in air) / sum(air.values()) * (t_gas - t["S43"])
    kmol = given * 3600.0 / per_kmol
    ratio = kmol * 0.79 * p.mw["N2"] / p.kg("S22", "AN")
    print(f"loop: {given:.1f} kW to the air; {kmol * NM3:.0f} Nm3/h; spec air (N2 per AN in S22) {ratio:.4f} kg/kg, "
          f"flowsheet {p.kg('S23', 'N2') / p.kg('S22', 'AN'):.4f}")

    def cooler(t47: float) -> float:
        return p.sol(n["S45"], t["S45"]) + p.liq(air, t["S43"]) - p.sol(n["S46"], t["S46"]) - p.sol(
            {c: v for c, v in n["S47"].items() if c not in air}, t47) - p.liq(air, t47)

    t47 = bisect(cooler, 300.0, 368.0)
    out["S47"] = {"temperature": round(t47, 2)}

    # the dryer's water share for the product's moisture (solids on a dry basis)
    dry = p.flow("S44") - p.kg("S44", "H2O")
    w_in = p.kg("S42", "H2O") + p.kg("S47", "H2O")
    print(f"DR401: {p.kg('S44', 'H2O') / p.flow('S44') * 100:.3f} wt% water; share to the gas for "
          f"{WATER_PRODUCT * 100:.1f} wt%: {1 - dry * WATER_PRODUCT / (1 - WATER_PRODUCT) / w_in:.5f}")
    raw = sum(p.kg("S48", c) for c in ("AN", "MGS"))
    print(f"raw dust {raw / product * 1000:.1f} kg/t; to the scrubber {sum(p.kg('S49', c) for c in ('AN', 'MGS')) / product * 1000:.2f} kg/t; "
          f"dryer gas dew margin: water {n['S48']['H2O'] / sum(n['S48'].values()) * 100:.2f} mol%")
    # the granulator's outlet, solids and solution mixed: no water evaporated and none of the fresh
    # ammonium nitrate crystallised, or all of it crystallised and all the water evaporated there
    def granulator(t42: float, crystallised: bool) -> float:
        fresh = (p.sol(n["S22"], t42) + n["S22"]["H2O"] * water().EnthalpyVaporization(t42) / 3600.0
                 if crystallised else p.liq(n["S22"], t42))
        return (p.liq(n["S22"], t["S22"]) - fresh + p.sol(n["S41"], t["S41"]) - p.sol(n["S41"], t42)
                + sum(p.sol(n[s], t[s]) - p.sol(n[s], t42) for s in ("S50", "S51")))

    low, high = (bisect(lambda x, c=c: granulator(x, c), 350.0, 398.0) for c in (False, True))
    print(f"granulator outlet between {low:.1f} K (nothing crystallised or evaporated) and {high:.1f} K (all of both); S42 {t['S42']:.1f} K")


def scrubber(p: Plant, out: dict) -> None:
    """Adiabatic saturation of S49 on permeate; the shares for the emission levels."""
    n, t = p.n, p.t
    press = p.st["S27"]["pressure"]["value"]
    dry = {c: v for c, v in n["S49"].items() if c in ("N2", "O2")}
    liquor = dict(n["S28"])

    def water_out(temp: float) -> float:
        y = water().VaporPressure(temp) / 1000.0 / press
        return sum(dry.values()) * y / (1 - y)

    def residual(temp: float) -> float:
        w = water_out(temp)
        make_up = w + liquor["H2O"] - n["S49"].get("H2O", 0.0)
        return (p.vap(n["S49"], t["S49"]) + p.liq({"H2O": make_up}, t["S34"])
                - p.vap(dry | {"H2O": w}, temp) - p.liq(liquor, temp))

    temp = bisect(residual, 300.0, 340.0)
    w = water_out(temp)
    for sid in ("S27", "S28", "S29"):
        out[sid] = {"temperature": round(temp, 2)}
    nm3 = sum(dry.values()) * NM3
    dust = sum(p.kg("S27", c) for c in ("AN", "MGS"))
    dust_in = sum(p.kg("S49", c) for c in ("AN", "MGS"))
    print(f"S301: saturated at {temp:.2f} K; water share to the gas {w / (w + liquor['H2O']):.5f}; {nm3:.0f} Nm3/h dry; "
          f"dust {dust * 1e6 / nm3:.2f}, NH3 {p.kg('S27', 'NH3') * 1e6 / nm3:.2f} mg/Nm3; shares for {DUST_MG:.0f} and "
          f"{NH3_MG:.0f} mg/Nm3: dust {DUST_MG * 1e-6 * nm3 / dust_in:.5f}, NH3 {NH3_MG * 1e-6 * nm3 / p.kg('S49', 'NH3'):.5f}")


def power(p: Plant, out: dict) -> None:
    v = sum(p.n["S27"].values()) * R * p.t["S27"] / p.st["S27"]["pressure"]["value"] / 3600.0
    p1 = v * FAN_DP_KPA / FAN_EFF

    def pump(kg_h: float, rho: float, dp: float) -> float:
        return kg_h / 3600.0 / rho * dp / PUMP_EFF

    nm3 = sum(p.n["S49"].values()) * NM3
    p2 = (sum(pump(p.flow(s), RHO[s], DP[s]) for s in DP) + VACUUM_KW
          + pump(LOOP_CIRCULATION * p.flow("S11"), 1400.0, LOOP_DP_KPA) + pump(p.flow("S36"), 990.0, RO_DP_KPA)
          + pump(SCRUB_L_PER_NM3 * nm3, 1000.0, 300.0))  # 1 kg/L
    p3 = sum(DRIVES_KW.values())
    out.update({"P1": {"duty": round(p1, 1)}, "P2": {"duty": round(p2, 1)}, "P3": {"duty": round(p3, 1)}})
    print(f"per t: electricity {(p1 + p2 + p3) / p.flow('S25') * 1000:.2f} kWh (fans {p1 / p.flow('S25') * 1000:.2f})")


def closure(p: Plant, q: dict[str, float]) -> None:
    """The plant's energy balance on the script's basis; the electricity's heat is left out."""
    n, t = p.n, p.t
    nea = (n["S30"].get("NH3", 0.0) + n["S28"].get("NH3", 0.0)) * -p.dhr / 3600.0
    h_in = (p.liq(n["S01"], t["S02"]) - q["Q01"] + p.liq(n["S05"], t["S05"]) + p.liq(n["S23"], t["S23"])
            + p.sol(n["S41"], t["S41"]) + p.sol(n["S55"], t["S55"]) + q["released"] + nea)
    h_out = (p.sol(n["S25"], t["S25"]) + p.liq(n["S35"], t["S35"]) + p.vap(n["S27"], t["S27"])
             + q["Q05"] + q["Q06"] + q["Q09"] + p.duty("Q12") + p.duty("Q13"))
    print(f"energy closure: in {h_in:.1f} kW, out {h_out:.1f} kW, difference {(h_in - h_out) / q['released'] * 100:.2f} % of the heat of reaction")


def main() -> None:
    p = Plant()
    out: dict[str, dict] = {}
    duties = front_end(p, out)
    granulation(p, out)
    scrubber(p, out)
    power(p, out)
    closure(p, duties)
    for key, value in out.items():
        print(key, value)
    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": "scripts/balance.py", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
