"""E-502 (the TMP strip-eluate evaporator): single effect, two and three effects, and mechanical vapour recompression (DESIGN.md D-018).

Run with the pinned core and its `props` and `cantera` extras (water properties IAPWS-95 from `chemicals`, the HCl-water
electrolyte of core):

    uvx --from "cheme-as-code[props,cantera]@git+https://github.com/ChemE-as-Code/core.git@067587fa5985952c087d02f14ed36b61f40fc86a" cheme run scripts/evaporator_options.py

Core has no multiple-effect or vapour-recompression model (skill unit-ops-evaporation: "effects and recompression are
not calculated") and its pinch command needs a recorded simulation run, which this plant cannot have (no property
package for the thiamine esters, L-7). So the options are hand models on core's data, written out here:

- the streams of E-502 (S_STRIP in, S_C2 vapour, S_TMPR syrup) and its base duty Q9 from process/flowsheet.yaml;
- the water activity of the feed acid from core's electrolyte route (`electrolyte_state`, HCl-H2O, Pitzer and Mayorga
  1973, claimed at 298.15 K only), turned into a boiling-point rise by Clausius-Clapeyron (ASSUMED transfer to the
  boiling temperature);
- the HCl-water azeotrope from Bonner and Titus (1930), as reprinted in US 9,663,427 B2 (Description, the table after
  "partially reprinted in the Table hereafter"): 23.42 wt% at 50 Torr (48.74 C) to 20.22 wt% at 760 Torr (108.58 C);
  the boiling-point rise of the azeotropic acid over water at the same pressure bounds that of the syrup;
- latent heats and saturation pressures of water from IAPWS-95 (`chemicals` 1.5.2);
- every design value marked ASSUMED below.

The base duty (23.6 kW of LP steam, D-013) is kept: each option is computed with the same model and scaled by the base
case's ratio of the flowsheet duty to the model's single-effect duty, so the options compare like with like.
Writes lca/screening/evaporator-options.csv, .json and .md.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import yaml
from chemicals.iapws import iapws95_Psat, iapws95_Tsat
from chemeascode.domains.process.thermodynamics.electrolytes import electrolyte_state

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "lca" / "screening"
R = 8.314462618

# Bonner and Titus (1930) via US 9,663,427 B2: pressure (Torr), boiling point (C), HCl in the azeotrope (wt%)
AZEOTROPE = [(50, 48.74, 23.42), (250, 85.21, 21.88), (370, 90.24, 21.37), (540, 99.65, 20.92),
             (760, 108.58, 20.22), (1000, 116.19, 19.73), (1220, 122.98, 19.36)]

# factors of lca/factors.yaml (kg CO2-eq per kWh)
F_STEAM, F_POWER, F_CHW, F_CW = 0.2361, 0.18436, 0.04609, 0.00184

T_BASE = 303.15          # E-502 boils at 303 K in the base (D-013 hand arithmetic)
T_TOP = 353.15           # ASSUMED highest boiling temperature of the TMP solution (D-013: TMP ASSUMED stable at 60 to 80 C)
T_COND = 313.15          # ASSUMED condensing temperature of the last effect on cooling water (303/308 K water, 5 K approach)
DH_DES = 60e3            # kJ per kmol of HCl desorbed, ASSUMED as in D-013 (not read)
CP_LIQ = 3.9             # kJ/(kg K), ASSUMED for the dilute acid
T_FEED = 298.15          # the strip eluate leaves C-402 at ambient (design basis)
MVR_T = 333.15           # ASSUMED boiling temperature of the MVR evaporator
MVR_DT = 8.0             # K, ASSUMED driving temperature difference of the MVR heater
MVR_ETA = 0.70           # ASSUMED isentropic efficiency of a single-stage fan or blower
DRIVE_ETA = 0.95         # ASSUMED motor and drive
K_STEAM, CP_STEAM = 1.33, 1.90   # ideal-gas steam near 330 K (ASSUMED round values)
EXTRA_POWER = 0.1        # kW of pumps and vacuum per additional effect, ASSUMED


def stream(fs: dict, sid: str) -> dict:
    return next(s for s in fs["streams"] if s["id"] == sid)


def masses(fs: dict, mm: dict, sid: str) -> dict[str, float]:
    d = stream(fs, sid)["state"]["design"]
    x = d["composition"]["values"]
    mbar = sum(v * mm[k] for k, v in x.items())
    return {k: d["flow"]["value"] * v * mm[k] / mbar for k, v in x.items() if v > 0}


def latent(T: float) -> float:
    """kJ/kg, IAPWS-95 saturation enthalpies through the Clausius-Clapeyron slope of iapws95_Psat (ideal-gas vapour)."""
    dT = 0.01
    dlnp = (math.log(iapws95_Psat(T + dT)) - math.log(iapws95_Psat(T - dT))) / (2 * dT)
    return R * T * T * dlnp / 18.015


def azeotrope(p_kpa: float) -> tuple[float, float]:
    """(wt% HCl, boiling-point rise of the azeotrope over water in K) at p_kpa: log-linear in pressure between table rows,
    clamped at the table's ends. The rise is taken at each row (its boiling point less water's IAPWS-95 saturation
    temperature at the row's pressure) and interpolated. The 250 Torr row (85.21 C) gives a rise of 13.6 K against 10.5 K
    and 9.3 K at its neighbours; it is read as a transcription error and left out of the rise (not of the composition)."""
    torr = p_kpa / 0.133322

    def interp(pts):
        if torr <= pts[0][0]:
            return pts[0][1]
        if torr >= pts[-1][0]:
            return pts[-1][1]
        i = next(i for i in range(len(pts) - 1) if pts[i][0] <= torr <= pts[i + 1][0])
        w = (math.log(torr) - math.log(pts[i][0])) / (math.log(pts[i + 1][0]) - math.log(pts[i][0]))
        return pts[i][1] + w * (pts[i + 1][1] - pts[i][1])

    wt = interp([(p, w) for p, _, w in AZEOTROPE])
    rise = interp([(p, tb + 273.15 - iapws95_Tsat(p * 133.322)) for p, tb, _ in AZEOTROPE if p != 250])
    return wt, rise


def bpe_from_activity(aw: float, T: float) -> float:
    return -R * T * T * math.log(aw) / (latent(T) * 18.015)


def main() -> int:
    fs = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    mats = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
    mm = {c["id"]: c["molar_mass"] for c in mats["components"]}
    feed, vap, syrup = masses(fs, mm, "S_STRIP"), masses(fs, mm, "S_C2"), masses(fs, mm, "S_TMPR")
    prod = stream(fs, "S_PROD")["state"]["design"]["flow"]["value"]
    q_base = stream(fs, "Q9")["state"]["design"]["duty"]["value"]
    p_base = stream(fs, "PE502")["state"]["design"]["duty"]["value"]
    W, H = vap["H2O"], vap["HCL"]
    F = sum(feed.values())

    # --- the acid: activity, boiling-point rise, azeotrope -----------------------------------------------------------
    hcl_feed_wt = feed["HCL"] / (feed["HCL"] + feed["H2O"])
    molal = feed["HCL"] / mm["HCL"] / (feed["H2O"] / 1000)
    st = electrolyte_state(298.15, 100.0, system="HCl-H2O", molality=molal)
    bpe_feed = bpe_from_activity(st.water_activity, T_BASE)
    tmp_mol = syrup.get("TMP", 0) / mm["TMP"] + syrup.get("THDP", 0) / mm["THDP"] + syrup.get("TTP", 0) / mm["TTP"]
    bound = 2 * tmp_mol * mm["HCL"]          # ASSUMED: the esters leave as bishydrochlorides (US 5,047,223 Ex.1E isolates TMP.2HCl)
    free = syrup["HCL"] - bound
    res_wt = free / (free + syrup["H2O"])
    p_base_kpa = iapws95_Psat(T_BASE - 10) / 1000      # the syrup end boils about 10 K above water at this pressure (see below)
    az_wt, az_bpe = azeotrope(p_base_kpa)
    # if the batch drives the residue to the azeotrope with the flowsheet's 3 % of the water left:
    free_max = syrup["H2O"] * az_wt / (100 - az_wt)
    removal_flowsheet = H / feed["HCL"]
    removal_azeo = 1 - (bound + free_max) / feed["HCL"]
    d_hcl = (removal_flowsheet - removal_azeo) * feed["HCL"]      # kg/h of HCl more in the syrup than the flowsheet has

    # --- energy model -------------------------------------------------------------------------------------------------
    q_model_single = (W * latent(T_BASE) + H / mm["HCL"] * DH_DES) / 3600
    f_cal = q_base / q_model_single
    rows = []

    def add(name, steam, chw, cw, power, note, extra=None):
        co2 = (steam * F_STEAM + chw * F_CHW + cw * F_CW + power * F_POWER) / prod
        rows.append(dict(option=name, steam_kW=steam, chilled_kW=chw, cooling_kW=cw, power_kW=power,
                         steam_kWh_per_kg=steam / prod, power_kWh_per_kg=power / prod, kgco2_per_kg=co2, note=note, **(extra or {})))

    add("single effect (base)", q_base, q_base, 0.0, p_base, "flowsheet Q9, Q10 and PE502 (D-013): 303 K under vacuum, condenser on chilled water",
        {"economy": W / (q_base * 3600 / latent(T_BASE))})

    for n in (2, 3):
        # forward feed; effect 1 at T_TOP, the last effect's vapour condenses at T_COND; boiling-point rises: the feed's in the
        # first effects, the azeotrope's (the bound of the syrup) in the last
        bpes = [bpe_feed] * (n - 1) + [None]
        # last effect pressure: its vapour condenses at T_COND
        p_last = iapws95_Psat(T_COND) / 1000
        bpes[-1] = azeotrope(p_last)[1]
        spread = T_TOP - T_COND - sum(bpes)
        dts = spread / (n - 1)
        T = [T_TOP]
        for i in range(1, n):
            T.append(T[-1] - bpes[i - 1] - dts)
        # vapour split: solve V_i so that each effect's heat is the previous vapour's condensation (equal areas not imposed)
        lam = [latent(t) for t in T]
        lam_c = [latent(T[i] - bpes[i]) for i in range(n)]
        # liquid flows (forward feed): sensible heat to T1 from the feed temperature, flash in the later effects
        # unknowns V_1..V_n, S; equations: S*lam_s = V1*lam1 + F cp (T1 - Tfeed); V_{i-1}*lam_c(i-1) + L_{i-1} cp (T_{i-1} - T_i) = V_i lam_i (+ desorption in the last)
        # with sum V = W + H. Solve by sweeping V1.
        def residual(v1):
            v = [v1]
            liq = F - v1
            for i in range(1, n):
                q_in = v[i - 1] * lam_c[i - 1] + liq * CP_LIQ * (T[i - 1] - T[i])
                if i == n - 1:
                    q_in -= H / mm["HCL"] * DH_DES
                vi = q_in / lam[i]
                v.append(vi)
                liq -= vi
            return sum(v) - (W + H), v
        lo, hi = 0.0, W + H
        for _ in range(100):
            mid = (lo + hi) / 2
            r, v = residual(mid)
            if r > 0:
                hi = mid
            else:
                lo = mid
        _, v = residual((lo + hi) / 2)
        steam_ideal = (v[0] * lam[0] + F * CP_LIQ * (T[0] - T_FEED)) / 3600
        steam = steam_ideal * f_cal
        cw = v[-1] * lam_c[-1] / 3600 * f_cal
        add(f"{n} effects", steam, 0.0, cw, p_base + EXTRA_POWER * (n - 1),
            f"forward feed, effect 1 at {T_TOP - 273.15:.0f} C (LP steam), last effect's vapour condensing at {T_COND - 273.15:.0f} C on cooling water; "
            f"boiling-point rises {', '.join(f'{b:.1f}' for b in bpes)} K; driving difference {dts:.1f} K per effect; feed preheat from {T_FEED - 273.15:.0f} C counted",
            {"economy": W / (steam * 3600 / latent(T_BASE)), "dT_per_effect_K": dts})

    # MVR: continuous single stage at MVR_T on the syrup (boiling-point rise of the azeotrope at its pressure)
    p_vap = iapws95_Psat(MVR_T) / 1000
    for _ in range(5):
        bpe_m = azeotrope(p_vap)[1]
        p_vap = iapws95_Psat(MVR_T - bpe_m) / 1000
    p_out = iapws95_Psat(MVR_T + MVR_DT) / 1000
    ratio = p_out / p_vap
    w_is = CP_STEAM * MVR_T * (ratio ** ((K_STEAM - 1) / K_STEAM) - 1)     # kJ/kg, ideal gas, inlet superheated by the BPE
    v_tot = W + H
    power_mvr = v_tot * w_is / MVR_ETA / DRIVE_ETA / 3600
    q_latent = v_tot * latent(MVR_T + MVR_DT) / 3600        # heat the compressed vapour gives back on condensing
    q_need = (W * latent(MVR_T) + H / mm["HCL"] * DH_DES + F * CP_LIQ * (MVR_T - T_FEED)) / 3600 * f_cal
    trim = max(q_need - q_latent, 0.0) + 0.05 * q_need       # plus 5 % for start-up and losses, ASSUMED
    cop = q_latent / power_mvr
    kwh_t = power_mvr / (W / 1000)
    add("MVR", trim, 0.0, 0.05 * q_need, p_base + power_mvr,
        f"single stage at {MVR_T - 273.15:.0f} C on the syrup (boiling-point rise {bpe_m:.1f} K, the azeotrope's), {MVR_DT:.0f} K driving difference: "
        f"pressure ratio {ratio:.2f}, isentropic efficiency {MVR_ETA}, drive {DRIVE_ETA}: {kwh_t:.0f} kWh per t of water, COP {cop:.1f}; "
        f"trim steam for the feed preheat, the HCl desorption and 5 % losses; the surplus vented to a small trim condenser",
        {"cop": cop, "kwh_per_t_water": kwh_t, "pressure_ratio": ratio})

    # --- write ------------------------------------------------------------------------------------------------------
    OUT.mkdir(parents=True, exist_ok=True)
    keys = ["option", "steam_kW", "chilled_kW", "cooling_kW", "power_kW", "steam_kWh_per_kg", "power_kWh_per_kg", "kgco2_per_kg"]
    with (OUT / "evaporator-options.csv").open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(",".join(keys) + "\n")
        for r in rows:
            fh.write(",".join(str(r[k]) if isinstance(r[k], str) else f"{r[k]:.5g}" for k in keys) + "\n")
    base = rows[0]["kgco2_per_kg"]
    md = [
        "# E-502 options (scripts/evaporator_options.py)",
        "",
        "Not a core model output: hand models on core's data (stream table, HCl-water electrolyte at 298 K, IAPWS-95 water), see the "
        "script's docstring and DESIGN.md D-018. Year averages of the TMP strip-eluate evaporator; per kg of product at "
        f"{prod:.4f} kg/h. kg CO2-eq of E-502's utilities with the factors of lca/factors.yaml (steam {F_STEAM}, electricity {F_POWER}, "
        f"chilled water {F_CHW}, cooling water {F_CW} per kWh).",
        "",
        "## The acid at E-502",
        "",
        f"- feed S_STRIP {F:.2f} kg/h, {100 * hcl_feed_wt:.2f} wt% HCl on HCl plus water ({molal:.2f} mol/kg); vapour S_C2 {W:.2f} kg/h water and {H:.2f} kg/h HCl "
        f"({100 * H / (W + H):.1f} wt%), syrup S_TMPR {sum(syrup.values()):.3f} kg/h",
        f"- core electrolyte route (HCl-H2O, 298.15 K): water activity {st.water_activity:.4f}, mean activity coefficient {st.mean_activity_coefficient:.3f}; "
        f"boiling-point rise of the feed about {bpe_feed:.1f} K (Clausius-Clapeyron, ASSUMED to hold at the boiling temperature)",
        f"- HCl and water form a maximum-boiling azeotrope: 20.22 wt% HCl at 101.3 kPa (108.58 C) and 23.42 wt% at 6.7 kPa (48.74 C), Bonner and Titus (1930) "
        f"via US 9,663,427 B2; at E-502's pressure (about {p_base_kpa:.1f} kPa, below the table's lowest row, so its 6.7 kPa values are used) {az_wt:.1f} wt%, boiling {az_bpe:.1f} K above water. Below it the vapour is "
        "leaner in HCl than the liquid: over 9.86 wt% acid at 40 to 50 C the vapour holds 0.04 to 0.06 mol% HCl against 5.14 mol% in the liquid "
        "(US EPA, TRI guidance for hydrochloric acid, EPA 745-B-19-017, 2019, Appendix A, Tables A-1 and A-2)",
        f"- the feed ({100 * hcl_feed_wt:.1f} wt%) and the condensate ({100 * H / (W + H):.1f} wt%) are below the azeotrope, so the condensate can be the next strip acid "
        "(D-017); its strength drifts over a batch (the first vapour is almost water, the last near the azeotrope), as D-017 says",
        f"- the syrup: with the esters as bishydrochlorides ({bound:.3f} kg/h HCl bound, ASSUMED), its free acid is {100 * res_wt:.1f} wt% on HCl plus water, "
        f"below the azeotrope. But a batch that boils off 97 % of the water drives the residue towards the azeotrope, not below the feed: "
        f"if it ends at {az_wt:.1f} wt%, the evaporator removes {100 * removal_azeo:.1f} % of the HCl, not the flowsheet's {100 * removal_flowsheet:.1f} % "
        f"(ASSUMED split, D-011). The {d_hcl:.3f} kg/h of HCl ({d_hcl / prod:.2f} kg per kg of product) more in the syrup leaves in FL101's vent to the absorber "
        f"AB-801 (more 20 % NaOH) and is missing from the condensate (more 33 % HCl make-up): see lca/screening/chain-range.md",
        "",
        "## Options",
        "",
        "| option | LP steam kW | chilled water kW | cooling water kW | electricity kW | steam kWh/kg | electricity kWh/kg | E-502 kg CO2-eq/kg | change | note |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        md.append(f"| {r['option']} | {r['steam_kW']:.2f} | {r['chilled_kW']:.2f} | {r['cooling_kW']:.2f} | {r['power_kW']:.2f} | {r['steam_kWh_per_kg']:.1f} | "
                  f"{r['power_kWh_per_kg']:.1f} | {r['kgco2_per_kg']:.1f} | {r['kgco2_per_kg'] - base:+.1f} | {r['note']} |")
    md += [
        "",
        "Checks against open sources: steam per kg of water evaporated (economy) single effect " + f"{1 / rows[0]['economy']:.2f}, two effects {1 / rows[1]['economy']:.2f}, "
        f"three effects {1 / rows[2]['economy']:.2f} kg/kg, against 1.1 to 1.2, 0.6 to 0.7 and 0.4 t/t in the EU Food, Drink and Milk BREF (JRC 2019, EUR 29978 EN, Annex, "
        f"p. 745); MVR {rows[3]['kwh_per_t_water']:.0f} kWh per t of water and COP {rows[3]['cop']:.1f} against about 10 to 15 kWh/t for dairy MVR at a small temperature "
        "lift (the same BREF, section 2.3.2.2.4.1, p. 95, and Table 2.41, p. 94) and COP 10 to 30 (EU Energy Efficiency BREF 2009, section 3, pp. 170 to 172): "
        "the HCl's boiling-point rise raises the lift and the work.",
        "",
        "Not modelled: the batch-wise rise of the boiling point (a buffer tank makes the options continuous, ASSUMED), fouling, the "
        "materials (graphite or fluoropolymer for hot HCl vapour; no open case of MVR on hydrochloric acid was found), equipment cost, and "
        "the size: 33 kg/h of vapour is a very small MVR or multiple-effect unit.",
    ]
    (OUT / "evaporator-options.json").write_text(json.dumps({
        "product_kg_per_h": prod, "hcl_removal_flowsheet": removal_flowsheet, "hcl_removal_azeotrope": removal_azeo,
        "extra_hcl_kg_per_kg": d_hcl / prod, "azeotrope_wt_percent": az_wt,
        "options": {r["option"]: {k: r[k] for k in keys[1:]} for r in rows}}, indent=1) + "\n", encoding="utf-8", newline="\n")
    (OUT / "evaporator-options.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    for r in rows:
        print(f"{r['option']}: steam {r['steam_kW']:.2f} kW, power {r['power_kW']:.2f} kW, {r['kgco2_per_kg']:.2f} kg CO2-eq/kg")
    print(f"azeotrope {az_wt:.1f} wt% at {p_base_kpa:.1f} kPa; HCl removal {removal_azeo:.3f} vs {removal_flowsheet:.3f}; dHCl {d_hcl:.3f} kg/h; bpe feed {bpe_feed:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
