"""Open-data checks of the reaction enthalpies and the reactors' heat of 1-4-butanediol-1 (D-011).

Run: uv run --project <core> --extra props cheme run scripts/check_reactions.py
(needs `thermo` and `chemicals`; no CI job runs it, library issue #1878).

It supplies no value to the flowsheet. It reads process/reactions.yaml, the flowsheet's streams and
the entry's own duty bookkeeping (scripts/balance.py, imported read-only) and checks:

1. The phase basis of every heat of reaction. The route is the Reppe route (acetylene and
   formaldehyde to butynediol, then hydrogenation), so the hydrogenations HA to HE are liquid-phase
   reactions in a slurry of aqueous liquor. A gas-phase hydrogenation enthalpy applied to that
   liquid would double-count the latent heats. Each reaction is rebuilt from `chemicals`' formation
   enthalpies (measured liquid values where packaged, else the gas value less thermo's estimated
   heat of vaporization, as the entry does) and from the gas values alone, and compared with the
   file's value. The gas-phase enthalpy of the main hydrogenations is also cross-checked against
   the same hydrogenation of the plain hydrocarbons (2-butyne to butane, propyne to propane).
2. Which basis the published reactor duties are on: scripts/balance.py's own R-101 and R-201
   bookkeeping is reproduced and then re-run with the organics' gas-phase formation enthalpies on
   the liquid streams (the wrong-phase error). Whichever reproduces the published figure is the
   basis in use.
3. The sensitivity of the liquid-phase hydrogenation enthalpy to the estimated heat of
   vaporization of butynediol (a solid at 298 K, with an estimated critical temperature).
4. The water vapour the hydrogenation's gas carries out of the hot liquid (the entry's R-201
   balance keeps the water liquid in the effluent).

Every figure is arithmetic on the packages' pure-component data (library ADR 0037: single facts,
no coefficient set copied) and the entry's own streams.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml
from chemicals.phase_change import Riedel, Watson
from thermo import Chemical

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import balance  # noqa: E402

fs, comps, streams = balance.load()
rx = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))["reactions"]
chem = {cid: Chemical(c["cas"]) for cid, c in comps.items()}


def kmol(sid):
    return balance.kmol(streams[sid], comps)


def hf_gas(c):
    return balance.HF_GAS[c]  # chemicals' ideal-gas values, as the entry tabulates them


def hvap298(c):
    return chem[c].EnthalpyVaporization(298.15) * 1.0


# ---------------------------------------------------------------- 1. phase bases
def dh(reaction, hf):
    return sum(nu * hf[c] for c, nu in reaction["stoichiometry"].items())


def basis_table():
    print("=" * 100)
    print("1. Heat of reaction at 298.15 K, kJ/mol (negative = exothermic), by phase basis")
    print("   file: reactions.yaml; gas: every species ideal gas (HCHO gas); liquid-pkg: the entry's liquid set")
    print("   rebuilt from chemicals/thermo (measured liquid Hf where packaged, else gas less estimated hvap)")
    hf_l = {}
    for c in balance.HF_GAS:
        hf_l[c] = balance.HF_GAS[c] if c in balance.GASES else None
    for c in comps:
        if c in balance.GASES:
            hf_l[c] = balance.HF_GAS[c]
            continue
        chem_hfl = None
        try:
            from chemicals import Hfl
            chem_hfl = Hfl(comps[c]["cas"])
        except Exception:
            chem_hfl = None
        if chem_hfl is not None:
            hf_l[c] = chem_hfl
        elif c == "HCHO":
            hf_l[c] = balance.HF_GAS[c] - 62000.0  # the entry's ASSUMED heat of solution
        else:
            hf_l[c] = balance.HF_GAS[c] - hvap298(c)
    for r in rx:
        gas = dh(r, balance.HF_GAS) / 1000.0
        liq = dh(r, hf_l) / 1000.0
        filev = r["heat_of_reaction"]["value"] / 1000.0
        print(f"  {r['id']:3s} file {filev:9.2f}   liquid-pkg {liq:9.2f}   gas {gas:9.2f}   "
              f"file - liquid-pkg {filev - liq:+7.2f}, gas - file {gas - filev:+7.2f}")
    print("   (the two columns of the file/liquid-pkg residual are the rounding of the entry's hvap values;")
    print("    'gas - file' is the latent-heat difference a wrong-phase use would carry into the duty.)")
    # hydrocarbon analogues, gas phase (chemicals Hfg of the plain hydrocarbons)
    from chemicals import Hfg
    but2yne, butane = Hfg("503-17-3"), Hfg("106-97-8")
    propyne, propane = Hfg("74-99-7"), Hfg("74-98-6")
    print(f"   gas-phase analogues from chemicals' Hfg: 2-butyne -> butane {(butane - but2yne) / 1000:.1f} kJ/mol "
          f"(HA gas {dh(rx[3], balance.HF_GAS) / 1000:.1f}); propyne -> propane {(propane - propyne) / 1000:.1f} "
          f"(HD gas {dh(rx[6], balance.HF_GAS) / 1000:.1f}); liquid 2-butyne -> liquid butane would be the "
          f"hydrocarbon's liquid-liquid figure (no phase correction of the diols is needed if their hvaps match)")
    return hf_l


# ---------------------------------------------------------------- 3. butynediol hvap sensitivity
def byd_sensitivity():
    print("=" * 100)
    print("3. HA, liquid-liquid, against the estimated heat of vaporization of butynediol (hvap_BYD)")
    bdo, byd = chem["BDO"], chem["BYD"]
    h_meas_bdo = balance.HF_GAS["BDO"] - (-505300.0)  # J/mol, measured gas minus liquid formation (CRC pair)
    dh_gas = (balance.HF_GAS["BDO"] - balance.HF_GAS["BYD"]) / 1000.0
    print(f"   gas HA {dh_gas:.1f} kJ/mol; hvap_BDO from the measured pair {h_meas_bdo / 1000:.1f} (thermo MK {hvap298('BDO') / 1000:.1f})")
    print("   liquid HA = gas HA + hvap_BYD - hvap_BDO. Estimators for hvap_BYD at 298.15 K:")
    cases = []
    h_mk = hvap298("BYD")
    cases.append(("thermo Morgan-Kobayashi with the packaged Tc 691.7 K (the entry's value)", h_mk))
    h_riedel = Watson(298.15, Riedel(byd.Tb, byd.Tc, byd.Pc), byd.Tb, byd.Tc)
    cases.append(("Riedel at Tb, Watson to 298 K, same Tc", h_riedel))
    tb_over_tc_bdo = bdo.Tb / bdo.Tc
    tc_alt = byd.Tb / tb_over_tc_bdo
    h_alt = Watson(298.15, Riedel(byd.Tb, tc_alt, byd.Pc), byd.Tb, tc_alt)
    cases.append((f"Riedel/Watson with Tc from BDO's Tb/Tc ({tb_over_tc_bdo:.3f}) -> Tc {tc_alt:.0f} K", h_alt))
    cases.append(("hvap_BYD = hvap_BDO (same two OH groups, same carbon number)", h_meas_bdo))
    for label, h in cases:
        print(f"   {label}: hvap_BYD {h / 1000:6.1f} -> liquid HA {dh_gas + (h - h_meas_bdo) / 1000:8.1f} kJ/mol")
    print(f"   Riedel/Watson on 1,4-butanediol itself with its own Tc, Pc: "
          f"{Watson(298.15, Riedel(bdo.Tb, bdo.Tc, bdo.Pc), bdo.Tb, bdo.Tc) / 1000:.1f} kJ/mol vs measured pair "
          f"{h_meas_bdo / 1000:.1f}: the estimator is unbiased on BDO, the difference comes from BYD's estimated Tc")
    return dh_gas, h_meas_bdo, h_alt


# ---------------------------------------------------------------- 2. duties on which basis
def reactor_duties():
    print("=" * 100)
    print("2. The published reactor duties, reproduced on the entry's bookkeeping and on a wrong-phase one")
    out = {}
    # ---- R-201
    s12, s15, s16 = kmol("S12"), kmol("S15"), kmol("S16")

    def q_r201(hf_liq):
        saved = dict(balance.HF_LIQ)
        balance.HF_LIQ.update(hf_liq)
        try:
            v12 = streams["S12"]["state"]["design"]["flow"]["value"] / balance.RHO_LIQ / 3600.0
            w_circ = balance.R201_CIRCULATION * v12 * balance.R201_CIRC_DP_KPA / balance.ETA_PUMP
            w_feed = v12 * (balance.state(streams["S12"], "pressure") - 130.0) / balance.ETA_PUMP
            h = lambda f, t, ph: balance.enthalpy(f, t, ph, comps)  # noqa: E731
            return (h(s12, 387.8, "liquid") + h(s15, 323.36, "vapor") + w_circ + w_feed
                    - h(s16, 421.15, "two-phase"))
        finally:
            balance.HF_LIQ.clear()
            balance.HF_LIQ.update(saved)

    pub = 9698.8
    base = q_r201({})
    wrong = q_r201({c: balance.HF_GAS[c] for c in ("BYD", "PA", "BDO", "NPROH", "NBUOH", "ACETAL", "CH3OH", "H2O")
                    if c in balance.HF_GAS})
    wrong_org = q_r201({c: balance.HF_GAS[c] for c in ("BYD", "PA", "BDO", "NPROH", "NBUOH", "ACETAL")})
    print(f"   R-201 heat to the coolers: published {pub:.1f} kW; the entry's bookkeeping reproduced {base:.1f} kW "
          f"(difference {base - pub:+.1f})")
    print(f"     same bookkeeping with the organics' GAS formation enthalpies on the liquid streams: {wrong_org:.1f} kW "
          f"({wrong_org - pub:+.1f} kW, {(wrong_org - pub) / pub:+.1%}); all condensables gas incl. water and methanol: {wrong:.1f} kW")
    out["R201"] = (pub, base, wrong_org)
    # ---- R-101
    s4, s5 = kmol("S4"), kmol("S5")
    s6 = kmol("S6")

    def q_r101(hf_liq):
        saved = dict(balance.HF_LIQ)
        balance.HF_LIQ.update(hf_liq)
        try:
            liq = {c: n for c, n in s6.items() if c not in balance.GASES}
            x_w = liq.get("H2O", 0.0) / sum(liq.values())
            p6 = balance.state(streams["S6"], "pressure")
            p_w = x_w * balance.PSAT_H2O_R101
            dry = sum(n for c, n in s6.items() if c in balance.GASES)
            n_w = dry * p_w / (p6 - p_w)
            t6 = 368.15
            h6 = (balance.enthalpy(s6, t6, "liquid", comps)
                  + n_w * (balance.h_gas("H2O", t6) - balance.h_liq("H2O", t6, comps)) / 3600.0)
            h = lambda f, t, ph: balance.enthalpy(f, t, ph, comps)  # noqa: E731
            return h(s4, 318.15, "vapor") + h(s5, 331.64, "liquid") + balance.P2_AGITATION_KW - h6, n_w
        finally:
            balance.HF_LIQ.clear()
            balance.HF_LIQ.update(saved)

    pub1 = 4314.4
    base1, n_w = q_r101({})
    wrong1, _ = q_r101({c: balance.HF_GAS[c] for c in ("BYD", "PA")})
    wrong1b, _ = q_r101({"HCHO": balance.HF_GAS["HCHO"], "BYD": balance.HF_GAS["BYD"], "PA": balance.HF_GAS["PA"]})
    print(f"   R-101 coil duty: published {pub1:.1f} kW; reproduced {base1:.1f} kW ({base1 - pub1:+.1f}); butynediol and "
          f"propargyl alcohol as gas {wrong1:.1f} kW ({wrong1 - pub1:+.1f}); and the formaldehyde as gas too "
          f"{wrong1b:.1f} kW ({wrong1b - pub1:+.1f}); off-gas water {n_w:.1f} kmol/h (published 80.5)")
    # reaction heats released (extents from the streams)
    n_pa_in, n_byd_out, n_pa_out = s5["PA"], s6["BYD"], s6["PA"]
    xi_epb = 0.5 * n_pa_in
    xi_eb = n_byd_out - xi_epb
    xi_ep = n_pa_out - n_pa_in + xi_epb
    byid = {r["id"]: r["heat_of_reaction"]["value"] for r in rx}
    q_rx1 = -(xi_eb * byid["EB"] + xi_ep * byid["EP"] + xi_epb * byid["EPB"]) / 3600.0
    print(f"   R-101 extents kmol/h EB {xi_eb:.1f}, EP {xi_ep:.1f}, EPB {xi_epb:.1f}: heat released {q_rx1:.0f} kW at 298.15 K "
          f"(DESIGN.md D-009 says 5.6 MW)")
    xi = {"HA": s16["BDO"], "HB": s16["NBUOH"], "HC": s16["ACETAL"], "HD": s16["NPROH"],
          "HE": s16["CH3OH"] - s12["CH3OH"]}
    q_rx2 = -sum(xi[k] * byid[k] for k in xi) / 3600.0
    print(f"   R-201 extents kmol/h {', '.join(f'{k} {v:.2f}' for k, v in xi.items())}: heat released {q_rx2:.0f} kW "
          f"at 298.15 K (DESIGN.md D-009 says 9.7 MW as the duty incl. the feeds' and pumps' terms; published duty {pub:.0f})")
    return xi, byid


# ---------------------------------------------------------------- 4. water in the hydrogenation gas
def water_in_gas(xi, byid, dh_gas, h_meas_bdo, h_alt):
    print("=" * 100)
    print("4. R-201: the water the hydrogen carries out of the hot liquid")
    s20, s17 = kmol("S20"), kmol("S17")
    n_gas = sum(s17.values())
    x_w = s20["H2O"] / sum(s20.values())
    T, P = 421.15, balance.state(streams["S16"], "pressure")
    ps = chem["H2O"].VaporPressure(T) / 1000.0
    y = x_w * ps / P
    n_w = n_gas * y / (1 - y)
    hv = chem["H2O"].EnthalpyVaporization(T)
    q = n_w * hv / 3600.0
    print(f"   liquid x_water {x_w:.3f}, p_sat {ps:.0f} kPa at {T} K, total {P:.0f} kPa -> y_water {y:.3f} in the gas; "
          f"{n_gas:.0f} kmol/h dry gas carries {n_w:.1f} kmol/h = {n_w * 18.015:.0f} kg/h of water vapour "
          f"(Raoult on the liquid's water, gamma 1)")
    print(f"   its latent heat at {T} K ({hv / 1000:.1f} kJ/mol): {q:.0f} kW, taken from R-201's liquid and given back in the "
          f"cycle-gas cooler E-201 (published Q7 {258.8} kW, Q6 3331.3 kW). The entry's balance keeps the effluent water liquid, "
          f"so Q6 is {q:.0f} kW too high and Q7 {q:.0f} kW too low; the plant total is unchanged.")
    # HA alternative on R-201's duty
    d_alt = (dh_gas * 1000.0 + (h_alt - h_meas_bdo)) / 1000.0 - byid["HA"] / 1000.0
    xi_ha = xi["HA"]
    print(f"   HA with the BDO-calibrated hvap_BYD: {d_alt:+.1f} kJ/mol against the file; on the extent of HA "
          f"({xi_ha:.1f} kmol/h) that moves R-201 heat by {-d_alt * xi_ha / 3.6:+.0f} kW "
          f"({-d_alt * xi_ha / 3.6 / 9698.8:+.1%} of the published 9698.8 kW)")


def acetylene_pressure():
    print("=" * 100)
    print("5. Acetylene partial pressures against the 1.4 bar (absolute) limit the entry cites (D-009)")
    s4 = kmol("S4")
    y = s4["C2H2"] / sum(s4.values())
    print(f"   K-101 discharge S4: y_C2H2 {y:.4f} x {balance.state(streams['S4'], 'pressure'):.0f} kPa(a) = "
          f"{y * balance.state(streams['S4'], 'pressure'):.2f} kPa against 140 kPa: margin {140 - y * balance.state(streams['S4'], 'pressure'):.2f} kPa")
    s6 = kmol("S6")
    p6 = balance.state(streams["S6"], "pressure")
    liq = {c: n for c, n in s6.items() if c not in balance.GASES}
    p_w = liq["H2O"] / sum(liq.values()) * chem["H2O"].VaporPressure(368.15) / 1000.0
    dry = sum(n for c, n in s6.items() if c in balance.GASES)
    n_w = dry * p_w / (p6 - p_w)
    y6 = s6["C2H2"] / (dry + n_w)
    print(f"   R-101 gas space: water {p_w:.1f} kPa (Raoult, IAPWS), y_C2H2 {y6:.3f} -> {y6 * p6:.1f} kPa of acetylene "
          f"(DESIGN.md: about 66 kPa)")


if __name__ == "__main__":
    basis_table()
    xi, byid = reactor_duties()
    dh_gas, h_meas, h_alt = byd_sensitivity()
    water_in_gas(xi, byid, dh_gas, h_meas, h_alt)
    acetylene_pressure()
