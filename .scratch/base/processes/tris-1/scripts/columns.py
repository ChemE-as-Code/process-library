"""The methanol recovery columns C-301 and C-401 of tris-1, simulated stage by stage on an NRTL VLE (DESIGN.md D-015).

Run with the pinned core and its `props` extra (thermo), as the library's balance-script check does:

    uvx --from "cheme-as-code[props] @ git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed" cheme run scripts/columns.py [--write]

It prints the minimum reflux, the operating reflux, the stages and the duties of each column; `--write` puts the
reboiler and condenser duties and the bottoms temperatures into process/flowsheet.yaml as ASSUMED with this script
as their source. With BALANCE_OUTPUT set it writes the same values as JSON (the library's balance-output contract,
ADR 0027), which scripts/check_balance_scripts.py compares with the flowsheet.

Why a script and not `cheme process simulate` (D-015): core's DWSIM route converges a rigorous column on methanol
and water alone, but not with the liquors' non-volatile solutes (tris, serinol, N-methyl tris, the nitro alcohols)
in the feed, which DWSIM's database does not hold and which make its column solver, as core 1.14.0 sets it up (no
choice of solving method or initial estimates in process/simulation.yaml), stop at its iteration limit; its
Fenske-Underwood-Gilliland shortcut converges but takes one relative volatility for the whole column and puts the
minimum reflux at about half the value the methanol-water equilibrium curve allows (its tangent pinch near the top).

The model, per column:

- VLE: modified Raoult's law, NRTL liquid with ChemSep's b_ij and alpha_ij for methanol-water (thermo 0.6.1, the
  parameters core's phase route uses: `cheme process phase MEOH H2O --liquid NRTL --vapor ideal_gas` reports them
  as sourced), ideal-gas vapour, at the column pressure (101.325 kPa(a), the pressure drop neglected);
- the liquors' non-volatile solutes (tris, its crystal fines, serinol, N-methyl tris, the nitro alcohols) stay in the
  liquid and leave with the bottoms; the stages are solved on the solute-free methanol-water basis; the solutes
  enter the bottoms' bubble point as inert diluents and the energy balance with their liquid heat capacities
  (process/materials.yaml); formaldehyde and nitromethane (below 0.06 mol% of each feed) are left out of the VLE;
- the stages: an energy-balanced stage-to-stage calculation from the total condenser down (no constant molar
  overflow: each stage's liquid and vapour flows close its enthalpy balance, the enthalpies from the same thermo
  phases), the feed on the stage where the stripping line first gives the leaner vapour (the optimal feed stage),
  down to the bottoms' methanol fraction; the stage count includes the reboiler;
- the minimum reflux: the least reflux ratio at which the stages reach the bottoms within 400 stages (bisection to
  1e-4); for methanol-water the pinch is the tangent pinch near the top, not the feed;
- the operating reflux: OPERATING_FACTOR x the minimum (D-015: the stage count falls steeply up to about 1.2 x Rmin
  and slowly after; the duties rise linearly with R);
- the duties: the condenser condenses the top vapour and subcools the distillate to its stream temperature (313.15 K,
  the flowsheet's S25 and S43); the reboiler closes the column's energy balance (feed, distillate, bottoms,
  condenser); C-401's feed is preheated by its bottoms in the feed/bottoms exchanger the stream table already holds
  (S44 at its bubble point to S45 at 330 K, D-009), credited here; C-301's bottoms go hot to E-301, so its feed gets no
  credit.

The column products' flows and compositions are the flowsheet's (the recoveries of C301 and C401, D-009); the script
does not change them, it calculates what the columns need to make them.
"""

from __future__ import annotations

import json
import os
import sys
import warnings
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FS = ROOT / "process" / "flowsheet.yaml"
MAT = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
MM = {c["id"]: c["molar_mass"] for c in MAT["components"]}
CPL = {c["id"]: c.get("liquid_heat_capacity") for c in MAT["components"]}  # kJ/(kmol K)
CAS = {"MEOH": "67-56-1", "H2O": "7732-18-5", "ETOH": "64-17-5"}
P = 101325.0  # Pa, the columns at atmospheric pressure (design basis)
OPERATING_FACTOR = 1.25  # ASSUMED, D-015: R = 1.25 x Rmin
NMAX = 400
TRACE = ("CH2O", "NM")  # left out of the VLE (below 0.06 mol% of the feeds)

# column -> streams, energy streams, light component, feed/bottoms exchanger
COLUMNS = {
    "C-301": {"feed": "S24", "dist": "S25", "btm": "S26", "reb": "Q6", "cond": "Q7", "light": "MEOH", "exchanger_to": None},
    "C-401": {"feed": "S42", "dist": "S43", "btm": "S44", "reb": "Q13", "cond": "Q14", "light": "MEOH", "exchanger_to": "S45"},
}
PRODUCT = "S40"  # the dried tris, for the per-kg figures


class VLE:
    """Modified Raoult's law: an NRTL liquid (ChemSep b_ij, alpha_ij, as core's phase route builds it) and an
    ideal-gas vapour, for the binary light-water; enthalpies (J/mol, ideal gas at 298.15 K) from the same phases."""

    def __init__(self, light_cas: str, heavy_cas: str = CAS["H2O"]):
        from thermo import FlashVL

        from chemeascode.domains.process.thermodynamics.coverage import load_constants
        from chemeascode.domains.process.thermodynamics.phase import ActivityCoefficientHandler

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.constants, self.correlations = load_constants([light_cas, heavy_cas])
        handler = ActivityCoefficientHandler("NRTL", "ideal_gas")
        self.gas, self.liquid = handler.get_vapor_liquid_models(350.0, P, [0.5, 0.5], self.constants, self.correlations)
        self.flasher = FlashVL(self.constants, self.correlations, gas=self.gas, liquid=self.liquid)

    def _k(self, T: float, x: list[float], dilution: float = 1.0) -> list[float]:
        liq = self.liquid.to(T=T, P=P, zs=x)
        return [dilution * g * ps / P for g, ps in zip(liq.gammas(), liq.Psats())]

    def _bubble_T(self, x: list[float], dilution: float = 1.0) -> float:
        lo, hi = 250.0, 500.0
        for _ in range(60):
            T = 0.5 * (lo + hi)
            if sum(xi * k for xi, k in zip(x, self._k(T, x, dilution))) > 1.0:
                hi = T
            else:
                lo = T
        return T

    def bubble(self, x: float) -> tuple[float, float, float, float]:
        """T (K), y, h_liquid, H_vapour at the bubble point of the light fraction x."""
        try:
            s = self.flasher.flash(P=P, VF=0.0, zs=[x, 1 - x])
            return s.T, s.gas.zs[0], s.liquid0.H(), s.gas.H()
        except Exception:  # thermo's flash fails near some compositions: solve it directly
            xs = [x, 1 - x]
            T = self._bubble_T(xs)
            k = self._k(T, xs)
            y = xs[0] * k[0] / (xs[0] * k[0] + xs[1] * k[1])
            return T, y, self.liquid.to(T=T, P=P, zs=xs).H(), self.gas.to(T=T, P=P, zs=[y, 1 - y]).H()

    def dew(self, y: float) -> tuple[float, float, float, float]:
        """T (K), x, H_vapour, h_liquid at the dew point of the light fraction y."""
        try:
            s = self.flasher.flash(P=P, VF=1.0, zs=[y, 1 - y])
            return s.T, s.liquid0.zs[0], s.gas.H(), s.liquid0.H()
        except Exception:
            ys, x = [y, 1 - y], [y, 1 - y]
            for _ in range(60):
                lo, hi = 250.0, 500.0
                for _ in range(60):
                    T = 0.5 * (lo + hi)
                    k = self._k(T, x)
                    if sum(yi / ki for yi, ki in zip(ys, k)) > 1.0:
                        lo = T
                    else:
                        hi = T
                xn = [yi / ki for yi, ki in zip(ys, k)]
                xn = [v / sum(xn) for v in xn]
                done = abs(xn[0] - x[0]) < 1e-12
                x = xn
                if done:
                    break
            return T, x[0], self.gas.to(T=T, P=P, zs=ys).H(), self.liquid.to(T=T, P=P, zs=x).H()

    def h_liquid(self, x: float, T: float) -> float:
        return self.liquid.to(T=T, P=P, zs=[x, 1 - x]).H()

    def bubble_with_solutes(self, x: float, solute_fraction: float) -> float:
        """Bubble point (K) of a liquid whose volatile part has the light fraction x, diluted by non-volatile solutes
        (mole fraction of the whole liquid) as inert diluents: sum x_i gamma_i Psat_i (1 - s) = P."""
        return self._bubble_T([x, 1 - x], 1.0 - solute_fraction)


def column(vle: VLE, F: float, zF: float, hF: float, D: float, xD: float, xB: float, R: float) -> dict | None:
    """Stage-to-stage from the total condenser down, energy-balanced; flows kmol/h, enthalpies J/mol.
    None when the stages pinch before the bottoms (R below the minimum)."""
    TD, _, hD, _ = vle.bubble(xD)
    _, _, HV1, _ = vle.dew(xD)
    Qc = (R + 1) * D * (HV1 - hD)  # kmol/h x J/mol, the saturated condenser
    y, L, feed_stage, profile = xD, R * D, None, []

    def step(section: str, x: float, hL: float, L: float):
        """The vapour from the stage below (y, and the liquid L leaving this stage) by the envelope balances."""
        c, cz, rhs = (D, D * xD, D * hD + Qc) if section == "rect" else (D - F, D * xD - F * zF, D * hD + Qc - F * hF)
        for _ in range(50):
            V = L + c
            if V <= 0:
                return None
            yn = (L * x + cz) / V
            if not 0.0 < yn < 1.0:
                return None
            _, _, HVn, _ = vle.dew(yn)
            Lnew = (rhs - c * HVn) / (HVn - hL)
            if abs(Lnew - L) < 1e-10 * max(1.0, abs(L)):
                L = Lnew
                break
            L = Lnew
        V = L + c
        return (L * x + cz) / V, L

    for n in range(1, NMAX + 1):
        T, x, _, hL = vle.dew(y)
        profile.append((n, T, x, y))
        if x <= xB:
            break
        if feed_stage is None:
            r = step("rect", x, hL, L)
            s = step("strip", x, hL, L + F)
            if s is not None and (r is None or s[0] <= r[0]):
                feed_stage, (y, L) = n, s
            elif r is None:
                return None
            else:
                y, L = r
        else:
            s = step("strip", x, hL, L)
            if s is None:
                return None
            y, L = s
        if len(profile) > 3 and abs(profile[-1][2] - profile[-2][2]) < 1e-8:
            return None
    else:
        return None
    return {"R": R, "stages": len(profile), "feed_stage": feed_stage, "Qc": Qc, "TD": TD, "hD": hD, "profile": profile}


def minimum_reflux(vle: VLE, F: float, zF: float, hF: float, D: float, xD: float, xB: float) -> float:
    lo, hi = 0.01, 20.0
    while hi - lo > 1e-4:
        mid = 0.5 * (lo + hi)
        if column(vle, F, zF, hF, D, xD, xB, mid) is None:
            lo = mid
        else:
            hi = mid
    return hi


def streams() -> dict:
    doc = yaml.safe_load(FS.read_text(encoding="utf-8"))
    return {s["id"]: s for s in doc["streams"]}


def kmol(s: dict) -> dict[str, float]:
    st = s["state"]["design"]
    vals = st["composition"]["values"]
    if st["composition"]["basis"] == "mole_fraction":
        n = st["flow"]["value"] / sum(x * MM[k] for k, x in vals.items())
        return {k: n * x for k, x in vals.items()}
    return {k: st["flow"]["value"] * w / MM[k] for k, w in vals.items()}


def temp(s: dict) -> float:
    return s["state"]["design"]["temperature"]["value"]


def solute_heat(n: dict[str, float], light: str, T: float) -> float:
    """kW above 298.15 K of the non-volatile solutes of a stream (kmol/h x kJ/(kmol K))."""
    return sum(v * (CPL[k] or 0.0) * (T - 298.15) for k, v in n.items() if k not in (light, "H2O", *TRACE)) / 3600.0


def simulate(name: str, cfg: dict, S: dict) -> dict:
    light = cfg["light"]
    vle = VLE(CAS[light])
    f, d, b = kmol(S[cfg["feed"]]), kmol(S[cfg["dist"]]), kmol(S[cfg["btm"]])
    F, D, B = f[light] + f["H2O"], d[light] + d["H2O"], b[light] + b["H2O"]
    zF, xD, xB = f[light] / F, d[light] / D, b[light] / B
    s_btm = sum(v for k, v in b.items() if k not in (light, "H2O", *TRACE)) / sum(b.values())
    TB = vle.bubble_with_solutes(xB, s_btm)
    TF, Tdist = temp(S[cfg["feed"]]), temp(S[cfg["dist"]])
    k = 1.0 / 3600.0  # kmol/h x J/mol -> kW (1000 mol/kmol, 1/1000 kJ/J)
    # feed/bottoms exchanger: the bottoms (volatile part and solutes) from TB to the exchanger's outlet temperature
    q_x, Tx = 0.0, None
    if cfg["exchanger_to"]:
        Tx = temp(S[cfg["exchanger_to"]])
        q_x = B * (vle.h_liquid(xB, TB) - vle.h_liquid(xB, Tx)) * k + solute_heat(b, light, TB) - solute_heat(b, light, Tx)
    hF = vle.h_liquid(zF, TF) + q_x / (F * k)  # J/mol, the feed's volatile part after the exchanger
    Tbub_F, *_ = vle.bubble(zF)
    if hF > vle.h_liquid(zF, Tbub_F):
        raise SystemExit(f"{name}: the exchanger would heat the feed beyond its bubble point")
    rmin = minimum_reflux(vle, F, zF, hF, D, xD, xB)
    R = OPERATING_FACTOR * rmin
    res = column(vle, F, zF, hF, D, xD, xB, R)
    if res is None:
        raise SystemExit(f"{name}: no column at R = {R}")
    hB = vle.h_liquid(xB, TB)
    subcool = D * (res["hD"] - vle.h_liquid(xD, Tdist)) * k
    q_cond = res["Qc"] * k + subcool
    # reboiler: what the column's energy balance leaves: D hD + B hB + Qc - F hF (volatile part) + the solutes
    q_reb = (D * res["hD"] + B * hB + res["Qc"] - F * hF) * k + solute_heat(b, light, TB) - solute_heat(f, light, TF)
    table = []
    for fac in (1.05, 1.1, 1.2, 1.25, 1.3, 1.5, 2.0):
        r = column(vle, F, zF, hF, D, xD, xB, fac * rmin)
        table.append((fac, fac * rmin, r["stages"] if r else None, r["feed_stage"] if r else None,
                      (D * r["hD"] + B * hB + r["Qc"] - F * hF) * k + solute_heat(b, light, TB) - solute_heat(f, light, TF) if r else None))
    return {"name": name, "F": F, "zF": zF, "TF": TF, "D": D, "xD": xD, "B": B, "xB": xB, "TB": TB, "TD": res["TD"],
            "rmin": rmin, "R": R, "stages": res["stages"], "feed_stage": res["feed_stage"], "q_cond": q_cond,
            "q_reb": q_reb, "q_x": q_x, "Tx": Tx, "subcool": subcool, "solute": s_btm, "table": table, "cfg": cfg,
            "mass_D": sum(v * MM[c] for c, v in d.items())}


def describe(r: dict) -> dict[str, tuple[str, float, str]]:
    n, c = r["name"], r["cfg"]
    common = (f"NRTL (ChemSep b_ij via core's phase route, thermo 0.6.1), energy-balanced stage-to-stage at 101.325 kPa(a): "
              f"Rmin {r['rmin']:.3f} (the tangent pinch), R = {OPERATING_FACTOR} x Rmin = {r['R']:.3f} (ASSUMED, D-015), "
              f"{r['stages']} theoretical stages with the reboiler, feed on stage {r['feed_stage']} from the top")
    xb = (f"; the feed preheated by the bottoms in the feed/bottoms exchanger, {r['q_x']:.1f} kW credited ({c['btm']} to "
          f"{c['exchanger_to']}'s {r['Tx']:.2f} K)") if r["q_x"] else ""
    return {
        c["reb"]: ("duty", r["q_reb"], f"scripts/columns.py: {n} reboiler, {common}; the column's energy balance with the solutes' sensible heat{xb}, on LP steam (D-015)"),
        c["cond"]: ("duty", r["q_cond"], f"scripts/columns.py: {n} condenser, {common}; the top vapour condensed at {r['TD']:.1f} K and the distillate subcooled to 313.15 K ({r['subcool']:.1f} kW), to cooling water (D-015)"),
        c["btm"]: ("temperature", r["TB"], f"scripts/columns.py: {n} bottoms at their bubble point at 101.325 kPa(a), NRTL with the non-volatile solutes ({r['solute']:.3f} mol fraction) as inert diluents (D-015)"),
    }


def set_value(text: str, sid: str, quantity: str, value: float, source: str) -> str:
    """Replace one quantity line of a stream's design state in the flowsheet's text, the rest untouched."""
    lines = text.split("\n")
    start = lines.index(f"- id: {sid}")
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("- id: "):
            break
        if lines[i].startswith(f"      {quantity}: "):
            entry = yaml.safe_dump({"value": value, "provenance": "assumed", "source": source}, default_flow_style=True, width=10**6, allow_unicode=True, sort_keys=False).strip()
            lines[i] = f"      {quantity}: {entry}"
            while i + 1 < len(lines) and lines[i + 1].startswith("        "):  # the old value's continuation lines
                del lines[i + 1]
            return "\n".join(lines)
    raise SystemExit(f"{sid}: no {quantity} line in process/flowsheet.yaml")


def main() -> int:
    S = streams()
    results = [simulate(n, cfg, S) for n, cfg in COLUMNS.items()]
    rate = S[PRODUCT]["state"]["design"]["flow"]["value"]
    for r in results:
        print(f"{r['name']}: feed {r['F']:.3f} kmol/h (volatile part) at {r['TF']:.1f} K, z {r['zF']:.4f}; distillate {r['D']:.3f} kmol/h, x {r['xD']:.5f}; "
              f"bottoms {r['B']:.3f} kmol/h, x {r['xB']:.5f} (solute-free), solutes {r['solute']:.3f} of the bottoms")
        print(f"  Rmin {r['rmin']:.4f}; R {r['R']:.4f}; stages {r['stages']} (feed stage {r['feed_stage']}); top {r['TD']:.2f} K, bottoms {r['TB']:.2f} K")
        print(f"  reboiler {r['q_reb']:.2f} kW ({r['q_reb'] / rate:.3f} kWh per kg of product), condenser {r['q_cond']:.2f} kW (subcooling {r['subcool']:.2f} kW), "
              f"feed/bottoms exchanger {r['q_x']:.2f} kW; {r['mass_D']:.1f} kg/h of distillate, {r['mass_D'] / rate:.2f} kg per kg of product")
        print("  R/Rmin   R      stages  feed  reboiler kW")
        for fac, R, n, fs, q in r["table"]:
            print(f"  {fac:5.2f}  {R:6.3f}  {n!s:>6}  {fs!s:>4}  {q:9.1f}" if n else f"  {fac:5.2f}  {R:6.3f}  pinched")
    out: dict[str, dict] = {}
    for r in results:
        for sid, (q, v, src) in describe(r).items():
            out.setdefault(sid, {})[q] = (round(v, 3), src)
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        cases = {"design": {sid: {q: v for q, (v, _) in qs.items()} for sid, qs in out.items()}}
        Path(target).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/columns.py", "cases": cases}, indent=1), encoding="utf-8")
    if "--write" in sys.argv:
        text = FS.read_text(encoding="utf-8")
        for sid, qs in out.items():
            for q, (v, src) in qs.items():
                text = set_value(text, sid, q, v, src)
        FS.write_text(text, encoding="utf-8", newline="\n")
        print("written", FS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
