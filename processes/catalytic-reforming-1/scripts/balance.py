"""What core cannot calculate in the CCR reformer (DESIGN.md D-008, L-2, L-3).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
naphtha feed, the four conversion reactors R101 to R104 (the lumped reactions of
process/reactions.yaml), the catalyst withdrawal L101, the separators, the recycle gas (tear S20)
with the design specification on the net gas split, the regenerator R201 with the one on the air,
and writes R201's duty Q11 (its conversion duty, core ADR 0059). This script reads the streams
propagate wrote and gives what core has no model for:

- the outlet temperatures of the adiabatic reactors R101 to R104 (S6, S8, S10, S12, and S13 and
  S14 after the catalyst withdrawal), from the ideal-gas data of process/materials.yaml, the basis
  of the heats of reaction (L-3);
- the heater duties Q2 to Q5 (heat absorbed in the charge heater and the interheaters) on the same
  ideal-gas basis;
- every duty and power with a liquid in it on a Peng-Robinson basis (thermo 0.6.1, ChemSep kij
  where it has them, the others zero; L-2): the feed/effluent exchanger Q1 with the effluent's
  outlet temperature S15, the mixer temperature S3, the coolers Q6 and Q10, the compressors P2
  and P3 with K-101's discharge S20 and K-102's intercooling Q7, the pumps P1 and P4 with their
  outlet temperatures S2 and S23, the stabiliser's reboiler Q8 and condenser Q9 with its bottoms
  temperature S28, and its feed/bottoms exchanger Q12 with S37;
- the regenerator's blowers P5 (ASSUMED);
- as checks only: the Peng-Robinson flashes of D101 and D102 on the solved streams against the
  splits the flowsheet gives them, the yields, the hydrogen purity, the aromatics of the reformate
  and the energy per t of naphtha against the open references (DESIGN.md D-004, D-008).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml
from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX
from thermo.interaction_parameters import IPDB

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618  # kJ/(kmol K)
T0 = 298.15

# design choices (DESIGN.md D-005, D-006, D-008), ASSUMED
T_REACTOR_IN = 788.15  # K, every reactor inlet (SRC-1 Table 2: 515 degC), given
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-101 and of each stage of K-102
ETA_PUMP = 0.65  # pump efficiency
ETA_DRIVE = 0.95  # motor and gear
K102_STAGES = 2  # equal pressure ratios, intercooled to 313.15 K
T_COOLED = 313.15  # K, every cooler outlet on cooling water
STAB_REFLUX = 1.5  # mol reflux per mol of LPG distillate (debutaniser), ASSUMED
P_REGEN_KW = 300.0  # regeneration air compressor, regeneration gas blower and lift blowers

HC = ["H2", "CH4", "C2H6", "C3H8", "NC4", "NC5", "P6", "P7", "P8", "P9",
      "N6", "N7", "N8", "N9", "A6", "A7", "A8", "A9"]


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def cond(stream, key):
    return stream["state"]["design"][key]["value"]


# ---------------------------------------------------------------- ideal gas (process/materials.yaml)
def h_ig(comp, t):
    """Ideal-gas enthalpy with formation, kJ/kmol."""
    g = comp["ideal_gas"]
    a = list(g["cp_R"]) + [0.0] * (5 - len(g["cp_R"]))

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(5))

    return g["dHf_298"] * 1.0 + R * (integral(t) - integral(T0))


def enthalpy_ig(n, comps, t):
    """kW for component flows n (kmol/h) at t."""
    return sum(v * h_ig(comps[c], t) for c, v in n.items()) / 3600.0


def adiabatic(n_in, t_in, n_out, comps):
    """The outlet temperature at which the outlet carries the inlet's enthalpy."""
    target = enthalpy_ig(n_in, comps, t_in)
    lo, hi = 400.0, t_in + 100.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if enthalpy_ig(n_out, comps, mid) > target:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------- Peng-Robinson (thermo)
class PR:
    """Peng-Robinson over the hydrocarbon lumps (their representative compounds)."""

    def __init__(self, comps):
        cas = [comps[c]["cas"] for c in HC]
        self.consts, props = ChemicalConstantsPackage.from_IDs(cas)
        kijs = IPDB.get_ip_asymmetric_matrix("ChemSep PR", self.consts.CASs, "kij")
        kw = dict(Tcs=self.consts.Tcs, Pcs=self.consts.Pcs, omegas=self.consts.omegas, kijs=kijs)
        gas = CEOSGas(PRMIX, kw, HeatCapacityGases=props.HeatCapacityGases)
        liq = CEOSLiquid(PRMIX, kw, HeatCapacityGases=props.HeatCapacityGases)
        self.flasher = FlashVL(self.consts, props, liquid=liq, gas=gas)

    def _z(self, n):
        tot = sum(n.get(c, 0.0) for c in HC)
        return tot, [n.get(c, 0.0) / tot for c in HC]

    def tp(self, n, t, p_kpa):
        tot, z = self._z(n)
        return tot, self.flasher.flash(T=t, P=p_kpa * 1e3, zs=z)

    def h(self, n, t, p_kpa):
        """kW (thermo's enthalpy basis, J/mol)."""
        tot, r = self.tp(n, t, p_kpa)
        return tot * r.H() / 3600.0

    def t_from_h(self, n, h_kw, p_kpa):
        tot, z = self._z(n)
        r = self.flasher.flash(H=h_kw * 3600.0 / tot, P=p_kpa * 1e3, zs=z)
        return r.T, r.VF

    def vapour_share(self, n, t, p_kpa):
        tot, r = self.tp(n, t, p_kpa)
        y = r.gas.zs if r.gas is not None else [0.0] * len(HC)
        v = tot * r.VF
        return {c: (v * y[j]) / n[c] for j, c in enumerate(HC) if n.get(c, 0.0) > 1e-9}

    def compress(self, n, t_in, p_in, p_out, eta):
        """Isentropic compression at efficiency eta: (power kW, outlet T)."""
        tot, z = self._z(n)
        r1 = self.flasher.flash(T=t_in, P=p_in * 1e3, zs=z)
        r2s = self.flasher.flash(S=r1.S(), P=p_out * 1e3, zs=z)
        dh = (r2s.H() - r1.H()) / eta
        r2 = self.flasher.flash(H=r1.H() + dh, P=p_out * 1e3, zs=z)
        return tot * dh / 3600.0, r2.T

    def bubble(self, n, p_kpa):
        tot, z = self._z(n)
        return self.flasher.flash(VF=0.0, P=p_kpa * 1e3, zs=z).T

    def dew(self, n, p_kpa):
        tot, z = self._z(n)
        return self.flasher.flash(VF=1.0, P=p_kpa * 1e3, zs=z).T

    def pump(self, n, t_in, p_in, p_out, eta):
        """Pump power kW and outlet temperature from the liquid's volume."""
        tot, r = self.tp(n, t_in, p_in)
        v = r.V()  # m3/mol
        w = v * (p_out - p_in) * 1e3 / eta  # J/mol
        t_out, _ = self.t_from_h(n, tot * (r.H() + w) / 3600.0, p_out)
        return tot * w / 3600.0, t_out


def add(*ns):
    out = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def mass(n, comps):
    return sum(v * comps[c]["molar_mass"] for c, v in n.items())


def main():
    flowsheet, comps, s = load()
    pr = PR(comps)
    hc = lambda sid: {c: v for c, v in kmol(s[sid], comps).items() if c in HC}
    T, Q = {}, {}

    # ---------------------------------------------------------------- reactors (ideal gas)
    t_in = T_REACTOR_IN
    heaters = {}
    t_prev = cond(s["S4"], "temperature")
    for k, (sin, sout) in enumerate((("S5", "S6"), ("S7", "S8"), ("S9", "S10"), ("S11", "S12"))):
        n_in, n_out = kmol(s[sin], comps), kmol(s[sout], comps)
        # the heater before: its inlet is the stream it receives at the temperature it has
        q = enthalpy_ig(n_in, comps, t_in) - enthalpy_ig(n_in, comps, t_prev)
        heaters["Q%d" % (k + 2)] = q
        t_out = adiabatic(n_in, t_in, n_out, comps)
        T[sout] = (t_out, "R-10%d's adiabatic outlet from the ideal-gas data of process/materials.yaml" % (k + 1))
        t_prev = t_out
    t_eff = T["S12"][0]
    T["S13"] = (t_eff, "R-104's outlet temperature (the catalyst withdrawal changes no temperature)")
    T["S14"] = (t_eff, "R-104's outlet temperature")
    for k in range(4):
        Q["Q%d" % (k + 2)] = (heaters["Q%d" % (k + 2)], "heat absorbed to bring the stream to 515 degC, ideal gas (process/materials.yaml)")

    # ---------------------------------------------------------------- pumps
    nap = hc("S1")
    w1, t2 = pr.pump(nap, cond(s["S1"], "temperature"), cond(s["S1"], "pressure"), cond(s["S2"], "pressure"), ETA_PUMP)
    Q["P1"] = (w1 / ETA_DRIVE, "liquid volume x pressure rise, pump efficiency 0.65, drive 0.95, ASSUMED")
    T["S2"] = (t2, "P-101's outlet (pump work into the liquid)")
    sep_liq = hc("S18")
    w4, t23 = pr.pump(sep_liq, cond(s["S18"], "temperature"), cond(s["S18"], "pressure"), cond(s["S23"], "pressure"), ETA_PUMP)
    Q["P4"] = (w4 / ETA_DRIVE, "liquid volume x pressure rise, pump efficiency 0.65, drive 0.95, ASSUMED")
    T["S23"] = (t23, "P-102's outlet (pump work into the liquid)")

    # ---------------------------------------------------------------- recycle compressor
    rec = hc("S19")
    w2, t20 = pr.compress(rec, cond(s["S19"], "temperature"), cond(s["S19"], "pressure"), cond(s["S20"], "pressure"), ETA_COMPRESSOR)
    Q["P2"] = (w2 / ETA_DRIVE, "Peng-Robinson isentropic compression S19 to S20's pressure, efficiency 0.75, drive 0.95, ASSUMED")
    T["S20"] = (t20, "K-101's discharge (Peng-Robinson, isentropic efficiency 0.75)")

    # ---------------------------------------------------------------- combined feed and feed/effluent exchanger
    feed = hc("S3")
    h3 = pr.h(nap, t2, cond(s["S3"], "pressure")) + pr.h(rec, t20, cond(s["S3"], "pressure"))
    t3, vf3 = pr.t_from_h(feed, h3, cond(s["S3"], "pressure"))
    T["S3"] = (t3, "S2 and S20 mixed adiabatically (Peng-Robinson)")
    q1 = pr.h(feed, cond(s["S4"], "temperature"), cond(s["S4"], "pressure")) - h3
    Q["Q1"] = (q1, "S3 heated and vaporised to S4 (Peng-Robinson)")
    eff = hc("S13")
    h15 = pr.h(eff, t_eff, cond(s["S13"], "pressure")) - q1
    t15, vf15 = pr.t_from_h(eff, h15, cond(s["S15"], "pressure"))
    T["S15"] = (t15, "the effluent S13 after giving Q1 to the combined feed (Peng-Robinson)")
    q6 = h15 - pr.h(eff, cond(s["S16"], "temperature"), cond(s["S16"], "pressure"))
    Q["Q6"] = (q6, "S15 cooled to S16 (Peng-Robinson)")

    # ---------------------------------------------------------------- net gas compressor, two stages
    net = hc("S21")
    p_in, p_out = cond(s["S21"], "pressure"), cond(s["S22"], "pressure")
    ratio = (p_out / p_in) ** (1.0 / K102_STAGES)
    t, p, w3, q7 = cond(s["S21"], "temperature"), p_in, 0.0, 0.0
    for _ in range(K102_STAGES):
        w, t_dis = pr.compress(net, t, p, p * ratio, ETA_COMPRESSOR)
        w3 += w
        p *= ratio
        q7 += pr.h(net, t_dis, p) - pr.h(net, T_COOLED, p)
        t = T_COOLED
    Q["P3"] = (w3 / ETA_DRIVE, "Peng-Robinson isentropic compression in two equal-ratio stages intercooled to 313.15 K, efficiency 0.75, drive 0.95, ASSUMED")
    Q["Q7"] = (q7, "both stages' discharge cooled to 313.15 K (Peng-Robinson; the knock-out liquid goes on with the gas to D-102)")

    # ---------------------------------------------------------------- stabiliser
    feed_c = hc("S25")
    h25 = pr.h(feed_c, cond(s["S25"], "temperature"), cond(s["S25"], "pressure"))
    h36 = pr.h(feed_c, cond(s["S36"], "temperature"), cond(s["S36"], "pressure"))
    q12 = h36 - h25
    Q["Q12"] = (q12, "the stabiliser feed S25 heated to S36 by the bottoms (Peng-Robinson)")
    off, lpg, bot = hc("S26"), hc("S27"), hc("S28")
    p_bot = cond(s["S28"], "pressure")
    t28 = pr.bubble(bot, p_bot)
    T["S28"] = (t28, "bubble point of the reformate at the stabiliser's bottom pressure (Peng-Robinson)")
    h28 = pr.h(bot, t28 - 0.01, p_bot)
    h37 = h28 - q12
    t37, _ = pr.t_from_h(bot, h37, cond(s["S37"], "pressure"))
    T["S37"] = (t37, "the reformate after giving Q12 to the stabiliser feed (Peng-Robinson)")
    q10 = h37 - pr.h(bot, cond(s["S29"], "temperature"), cond(s["S29"], "pressure"))
    Q["Q10"] = (q10, "S37 cooled to S29 (Peng-Robinson)")
    p_top = cond(s["S26"], "pressure")
    top_vap = add(off, {c: (1.0 + STAB_REFLUX) * v for c, v in lpg.items()})
    t_dew = pr.dew(top_vap, p_top)
    q9 = (pr.h(top_vap, t_dew + 0.01, p_top) - pr.h(off, T_COOLED, p_top)
          - (1.0 + STAB_REFLUX) * pr.h(lpg, T_COOLED, p_top))
    Q["Q9"] = (q9, "partial condenser: the top vapour (off-gas and the LPG at reflux 1.5, ASSUMED) at its dew point to the off-gas vapour and the liquid at 313.15 K (Peng-Robinson)")
    h_out = pr.h(off, T_COOLED, p_top) + pr.h(lpg, T_COOLED, p_top) + h28
    q8 = h_out + q9 - h36
    Q["Q8"] = (q8, "the stabiliser's balance: products and condenser duty less the preheated feed S36 (Peng-Robinson)")

    Q["P5"] = (P_REGEN_KW, "regeneration air compressor, regeneration gas blower and catalyst lift blowers, ASSUMED order of magnitude")

    # ---------------------------------------------------------------- checks and table
    feed_kg = cond(s["S1"], "flow")
    per_t = 1000.0 / feed_kg
    print("Duties and powers (kW; per t of naphtha)")
    for k in sorted(Q, key=lambda x: (x[0], int(x[1:]))):
        print(f"  {k:4s} {Q[k][0]:12.1f} kW  {Q[k][0] * per_t:9.2f} kWh/t   {Q[k][1][:70]}")
    print("Temperatures (K)")
    for k, (v, why) in T.items():
        print(f"  {k:4s} {v:8.2f}   {why[:80]}")
    fired = sum(Q[k][0] for k in ("Q2", "Q3", "Q4", "Q5", "Q8"))
    q11 = next((e["state"]["design"]["duty"]["value"] for e in flowsheet["streams"]
                if e["id"] == "Q11" and e.get("state")), 0.0)
    cw = sum(Q[k][0] for k in ("Q6", "Q7", "Q9", "Q10")) + q11
    power = sum(Q[k][0] for k in ("P1", "P2", "P3", "P4", "P5"))
    print(f"Fired heat absorbed {fired * per_t * 3.6:.0f} MJ/t (reaction heaters {sum(Q[k][0] for k in ('Q2', 'Q3', 'Q4', 'Q5')) * per_t * 3.6:.0f}, stabiliser {Q['Q8'][0] * per_t * 3.6:.0f})")
    print(f"Electricity {power * per_t:.1f} kWh/t; cooling water {cw * per_t:.1f} kWh/t")
    ref = s["S29"]["state"]["design"]["flow"]["value"]
    h2gas = s["S24"]["state"]["design"]["flow"]["value"]
    n24 = hc("S24")
    print(f"C5+ reformate {ref / feed_kg:.4f} kg/kg; net gas {h2gas * per_t:.1f} kg/t, of it H2 {n24['H2'] * 2.016 * per_t:.1f} kg/t "
          f"({n24['H2'] * 22.414 * per_t:.0f} Nm3/t), {100 * n24['H2'] / sum(n24.values()):.1f} mol% H2")
    nref = hc("S29")
    arom = sum(nref.get(c, 0) * comps[c]["molar_mass"] for c in ("A6", "A7", "A8", "A9"))
    print(f"Aromatics in the reformate {100 * arom / mass(nref, comps):.1f} wt%; LPG {s['S27']['state']['design']['flow']['value'] * per_t:.1f} kg/t; "
          f"off-gas {s['S26']['state']['design']['flow']['value'] * per_t:.1f} kg/t")
    for sep, sid, port, ref_t, ref_p in (("D101", "S16", "vap", cond(s["S16"], "temperature"), cond(s["S16"], "pressure")),
                                          ("D102", None, "gas", T_COOLED, cond(s["S24"], "pressure"))):
        n = hc(sid) if sid else add(hc("S22"), hc("S23"))
        share = pr.vapour_share(n, ref_t, ref_p)
        step = next(x for x in flowsheet["steps"] if x["id"] == sep)
        given = step["recovery"]["outlets"][port]
        worst = max(abs(share[c] - given.get(c, 0.0)) for c in share)
        print(f"{sep}: Peng-Robinson vapour shares on the solved stream differ from the given split by at most {worst:.4f}")
        print("  " + json.dumps({c: round(v, 4) for c, v in share.items()}))

    out = {}
    for k, (v, _) in T.items():
        out.setdefault(k, {})["temperature"] = round(v, 2)
    for k, (v, _) in Q.items():
        out.setdefault(k, {})["duty"] = round(v, 1)
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")
    return T, Q


if __name__ == "__main__":
    main()
