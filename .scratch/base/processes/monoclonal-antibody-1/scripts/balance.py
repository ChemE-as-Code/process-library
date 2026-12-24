#!/usr/bin/env python3
"""Per-batch and year-average balance of monoclonal-antibody-1 (run with `cheme run`).

What this script is for (DESIGN.md D-006, library ADR 0027): core 1.13.0 has no cell-culture,
chromatography or ultrafiltration model (limits L-1 to L-4), so this script holds the arithmetic
that sizes the batch and its buffers:

- the fed-batch culture's medium charge, air, pH-control base and the conversions that give the
  source's titre (D-004, D-005);
- the column volumes, cycles and buffer volumes of every chromatography, virus-filtration and
  UF/DF step from column volumes (CV) and the sourced binding capacities (D-007, D-008), and the
  one averaged process buffer the flowsheet carries (D-008);
- the component recoveries of every separation (the same numbers the flowsheet declares in
  `recovery:`), so that the whole train can be checked here independently of
  `cheme process propagate`;
- the year averages (per batch x 60 batches / 8040 h) that `process/flowsheet.yaml` cites for its
  boundary streams, and the duties Q1 to Q3 and the electricity P1 to P3.

Nothing here is measured plant data: every value is either from the sources of DESIGN.md
(SRC-1 to SRC-6) or ASSUMED there.
"""

from __future__ import annotations

import os
from pathlib import Path

# --------------------------------------------------------------------------------------------
# design basis (DESIGN.md D-002 to D-008)
# --------------------------------------------------------------------------------------------

HOURS = 8040.0          # 335 operating days of 24 h (SRC-1), D-002
BATCHES = 60            # 4 production bioreactors x 15 batches (SRC-1), D-002
V_PROD = 500.0          # L working volume of a production bioreactor (SRC-1), D-002
TITRE = 6.6             # g/L harvest titre (SRC-1), D-002
RHO_BROTH = 1010.0      # kg/m3 broth density, ASSUMED (D-004)
INOC_FRAC = 0.10        # inoculum = 10 vol% of the production volume, ASSUMED (D-003)
POWDER_G_PER_L = 29.9   # g of medium powder per L of broth (SRC-2, D-004)
DRY_BIOMASS = 4.6       # g/L target dry cell mass at harvest, ASSUMED (D-005)
HCP_TITRE = 0.5         # g/L host-cell protein at harvest, ASSUMED (D-005)
VVM = 0.01              # air at 0.01 vvm, ASSUMED (D-005)
RHO_AIR = 1.184         # kg/m3 at 298.15 K, 101.325 kPa(a), ASSUMED (D-005)
T_CULTURE = 310.15      # K, 37 C (D-005)
T_WFI = 293.15          # K, ambient water for injection and buffers (D-009)
CULTURE_H = 336.0       # h production culture (14 d, SRC-1), D-003
SEED_H = 360.0          # h seed train (15 d, SRC-1), D-003

# medium powder composition, mass fractions, ASSUMED (D-004)
MEDIA = {"GLC": 0.35, "AAM": 0.40, "GLN": 0.12, "SALT": 0.13}

# molar masses, kg/kmol (process/materials.yaml)
M = {
    "H2O": 18.015, "GLC": 180.156, "GLN": 146.146, "AAM": 110.0, "SALT": 100.0,
    "BIO": 113.116, "LAC": 90.078, "NH3": 17.031, "CO2": 44.009, "O2": 31.998,
    "N2": 28.014, "MAB": 148000.0, "HCP": 50000.0, "NACL": 58.44, "NAOH": 39.997,
    "NAPHOS": 119.977, "ACOH": 60.052, "TRIS": 121.135, "HIS": 155.157,
    "SUC": 342.297, "PS80": 1310.0,
}
COMPONENTS = tuple(M)

# air, mass fractions (dry air, ASSUMED)
AIR = {"N2": 0.7671, "O2": 0.2329}

# stoichiometry per key component (process/reactions.yaml, D-005)
REACTIONS = {
    "GROW": ("GLC", {"GLC": -1.0, "GLN": -0.5, "O2": -3.25, "BIO": 1.0, "CO2": 3.5, "H2O": 5.0}),
    "LACT": ("GLC", {"GLC": -1.0, "LAC": 2.0}),
    "RESP": ("GLC", {"GLC": -1.0, "O2": -6.0, "CO2": 6.0, "H2O": 6.0}),
    "GLNM": ("GLN", {"GLN": -1.0, "O2": -4.5, "NH3": 2.0, "CO2": 5.0, "H2O": 2.0}),
    "MABF": ("AAM", {"AAM": -1345.4545, "MAB": 1.0}),
    "HCPF": ("AAM", {"AAM": -454.5455, "HCP": 1.0}),
}
# heats of reaction, kJ/kmol of the key component (D-009): the oxycaloric equivalent
# -460 kJ per mol of O2 for the oxidative reactions (SRC-5), the glycolysis to lactate from
# formation enthalpies, the protein syntheses ASSUMED 0.
HEAT = {
    "GROW": -3.25 * 460e3, "LACT": -117.16e3, "RESP": -6.0 * 460e3,
    "GLNM": -4.5 * 460e3, "MABF": 0.0, "HCPF": 0.0,
}

# conversions of the key component, the same in the seed train and the production bioreactor
# (process/reactions.yaml, D-005): the glucose is spent (0.70 + 0.18 + 0.12 = 1), 9 % of the
# glutamine is catabolised beyond what the growth takes
X = {"GROW": 0.70, "LACT": 0.18, "RESP": 0.12, "GLNM": 0.09}

# chromatography and membrane steps (D-007, D-008)
PA_DBC = 15.0           # g of mAb per L of Protein A resin (SRC-2)
PA_CV = 50.0            # L packed column, ASSUMED
PA_CYCLES = 4           # cycles per batch, ASSUMED
PA_ELUTE_CV = 2.0       # product collected in 2 CV (SRC-2)
CX_DBC = 40.0           # g/L cation exchanger (SRC-2)
CX_CV = 65.0            # L, ASSUMED (one cycle)
CX_ELUTE_CV = 2.0       # product in 2 CV (SRC-2)
AX_CV = 10.0            # L anion exchanger in flow-through, ASSUMED
VF_FLUSH = 20.0         # L buffer flush of the virus filter, ASSUMED
VI_BASE_FRAC = 0.05     # 1 M Tris base, 5 vol% of the eluate, ASSUMED
UF_DF_CONC = 30.0       # g/L during diafiltration, ASSUMED
UF_DIAVOLUMES = 7.0     # diavolumes, ASSUMED
UF_FINAL = 48.0         # g/L drug substance target, ASSUMED

# step yields of the mAb (D-007, D-008): SRC-1 for the harvest, SRC-2 for capture, CEX and
# UF/DF, the rest ASSUMED
Y = {
    "CF": 0.92, "DF": 0.95, "PA": 0.90, "VI": 0.99,
    "CX": 0.90, "AX": 0.95, "VF": 0.98, "UF": 0.97, "FM": 0.98,
}

# buffer recipes, g of each salt per L of buffer (ASSUMED, D-008)
BUFFERS = {
    "PBS": {"NAPHOS": 2.400, "NACL": 8.766},          # 20 mM phosphate, 150 mM NaCl
    "NAOH01": {"NAOH": 4.000},                        # 0.1 M NaOH (SRC-2)
    "PAELU": {"ACOH": 6.000},                         # 0.6 wt% acetic acid (SRC-2)
    "CXWASH": {"ACOH": 1.351, "NAOH": 0.600},         # 25 mM acetate, pH 5
    "CXELU": {"ACOH": 1.351, "NAOH": 0.600, "NACL": 5.844},   # + 100 mM NaCl (SRC-2)
    "CXREG": {"NACL": 29.220},                        # 0.5 M NaCl
    "AEX": {"TRIS": 3.028, "NACL": 2.922},            # 25 mM Tris, 50 mM NaCl
    "TRIS1M": {"TRIS": 121.135},                      # 1 M Tris base for the pH-3.5 hold
    "FORM": {"HIS": 3.103, "SUC": 80.0, "PS80": 0.2},  # 20 mM histidine, 8 % sucrose, 0.02 % PS80
}


def empty() -> dict[str, float]:
    return dict.fromkeys(COMPONENTS, 0.0)


def total(s: dict[str, float]) -> float:
    return sum(s.values())


def react(inlet: dict[str, float], conversions: dict[str, float]) -> tuple[dict[str, float], float]:
    """Core's conversion model: extent = conversion x (key component's inlet kmol) / |nu_key|.

    Returns the outlet (kg) and the heat released (kJ, positive = released).
    """
    out = dict(inlet)
    heat = 0.0
    for name, conv in conversions.items():
        key, stoich = REACTIONS[name]
        n_key = inlet[key] / M[key]
        extent = conv * n_key / abs(stoich[key])
        for comp, nu in stoich.items():
            out[comp] = out[comp] + nu * extent * M[comp]
        heat += -HEAT[name] * extent
    return out, heat


def split(inlet: dict[str, float], recovery: dict[str, float]) -> tuple[dict[str, float], dict[str, float]]:
    """A component separator: `recovery` gives each component's share of the inlet to outlet A."""
    a = {c: inlet[c] * recovery.get(c, 0.0) for c in COMPONENTS}
    b = {c: inlet[c] - a[c] for c in COMPONENTS}
    return a, b


def mix(*streams: dict[str, float]) -> dict[str, float]:
    out = empty()
    for s in streams:
        for c in COMPONENTS:
            out[c] += s[c]
    return out


def solution(volume_l: float, recipe: dict[str, float]) -> dict[str, float]:
    """A buffer: `volume_l` litres of water for injection with `recipe` (g/L) dissolved."""
    s = empty()
    s["H2O"] = volume_l                      # kg: 1 kg of WFI per L, ASSUMED
    for comp, g_per_l in recipe.items():
        s[comp] = volume_l * g_per_l / 1000.0
    return s


def medium(volume_l: float) -> dict[str, float]:
    """Medium for `volume_l` litres of culture: powder at POWDER_G_PER_L in WFI."""
    s = empty()
    powder = volume_l * POWDER_G_PER_L / 1000.0
    for comp, frac in MEDIA.items():
        s[comp] = powder * frac
    s["H2O"] = volume_l * RHO_BROTH / 1000.0 - powder    # the rest of the charge is WFI
    return s, powder


GASES = ("N2", "O2", "CO2")


def vent(inlet: dict[str, float]) -> tuple[dict[str, float], dict[str, float]]:
    """The bioreactor's vent: every gas component leaves, the liquid stays (D-005)."""
    return split(inlet, {g: 1.0 for g in GASES})


def culture() -> dict[str, object]:
    """Seed train and production bioreactor, one batch."""
    # seed train (one lumped N-1 stage, D-003)
    v_seed = V_PROD * INOC_FRAC
    med_seed, powder_seed = medium(v_seed)
    air_seed = empty()
    m_air_seed = VVM * v_seed / 1000.0 * 60.0 * SEED_H * RHO_AIR     # m3/min x min x kg/m3
    for c, f in AIR.items():
        air_seed[c] = m_air_seed * f
    seed_out, q_seed = react(mix(med_seed, air_seed), X)
    off_seed, inoculum = vent(seed_out)

    # production bioreactor: medium for the rest of the volume
    med_prod, powder_prod = medium(V_PROD - v_seed)
    m_air_prod = VVM * V_PROD / 1000.0 * 60.0 * CULTURE_H * RHO_AIR
    air_prod = empty()
    for c, f in AIR.items():
        air_prod[c] = m_air_prod * f

    # pH-control base: 1 M NaOH, equimolar with the lactate formed, ASSUMED (D-005)
    # solved below once the lactate is known; first pass without base
    def run(base: dict[str, float]) -> tuple[dict[str, float], dict[str, float], dict[str, float], float, dict[str, float]]:
        inlet = mix(med_prod, inoculum, air_prod, base)
        conv = dict(X)
        # the protein syntheses are calibrated to the titre and the HCP level (D-005)
        n_aam = inlet["AAM"] / M["AAM"]
        mab_kg = TITRE * V_PROD / 1000.0
        hcp_kg = HCP_TITRE * V_PROD / 1000.0
        conv["MABF"] = mab_kg / M["MAB"] * 1345.4545 / n_aam
        conv["HCPF"] = hcp_kg / M["HCP"] * 454.5455 / n_aam
        out, heat = react(inlet, conv)
        off, broth = vent(out)
        return inlet, broth, off, heat, conv

    inlet0, broth0, _, _, _ = run(empty())
    # 1 M NaOH (39.997 g/L): the volume that carries as much base as the lactate formed
    n_lac = broth0["LAC"] / M["LAC"]
    v_base = n_lac * 1000.0          # L of a 1 mol/L solution
    base = solution(v_base, {"NAOH": M["NAOH"]})
    inlet, broth, off_prod, q_prod, conv = run(base)

    return {
        "v_seed": v_seed, "med_seed": med_seed, "powder_seed": powder_seed,
        "air_seed": air_seed, "off_seed": off_seed, "inoculum": inoculum, "q_seed": q_seed,
        "med_prod": med_prod, "powder_prod": powder_prod, "air_prod": air_prod,
        "base": base, "v_base": v_base, "broth": broth, "off_prod": off_prod,
        "q_prod": q_prod, "conversions": conv,
    }


def recoveries(volumes: dict[str, float]) -> dict[str, dict[str, float]]:
    """The component recoveries the flowsheet declares (D-007, D-008).

    Keys are the step ids; each maps a component to its share of the step's inlet that leaves
    through the named outlet (centrate, filtrate, eluate, product, retentate).
    """
    liquid = ("H2O", "GLC", "GLN", "AAM", "SALT", "LAC", "NH3", "NACL", "NAOH",
              "NAPHOS", "ACOH", "TRIS", "HIS", "SUC", "PS80")
    cf = {"BIO": 0.95, "MAB": 1 - Y["CF"], "HCP": 0.08}
    cf.update({c: 0.05 for c in liquid})                      # 5 wt% of the liquor in the cake
    df = {"BIO": 1.0, "MAB": 1 - Y["DF"], "HCP": 0.10}
    df.update({c: 0.01 for c in liquid})                      # filter hold-up, ASSUMED
    pa = {"MAB": Y["PA"], "HCP": 0.01, "ACOH": PA_ELUTE_CV / 5.0, "H2O": volumes["pa_water"],
          "NACL": 0.02, "NAPHOS": 0.02}
    vi = {"MAB": 1 - Y["VI"], "HCP": 0.20, "H2O": 0.005}      # the post-hold filtration's loss
    cx = {"MAB": Y["CX"], "HCP": 0.10, "H2O": volumes["cx_water"], "NACL": 0.20,
          "ACOH": 0.10, "NAOH": 0.02, "TRIS": 0.05, "NAPHOS": 0.02}
    ax = {"MAB": Y["AX"], "HCP": 0.30, "H2O": volumes["ax_water"]}
    ax.update({c: volumes["ax_water"] for c in ("NACL", "NAOH", "NAPHOS", "ACOH", "TRIS")})
    vf = {"MAB": Y["VF"], "HCP": 0.95, "H2O": 0.99}
    vf.update({c: 0.99 for c in ("NACL", "NAOH", "NAPHOS", "ACOH", "TRIS")})
    uf = {"MAB": Y["UF"], "HCP": Y["UF"], "H2O": volumes["uf_water"],
          "HIS": volumes["uf_excipient"], "SUC": volumes["uf_excipient"],
          "PS80": volumes["uf_excipient"]}
    uf.update({c: 0.01 for c in ("NACL", "NAOH", "NAPHOS", "ACOH", "TRIS")})
    fm = {c: 1 - Y["FM"] for c in COMPONENTS}                 # 2 % of everything to the waste
    return {"CF101": cf, "DF101": df, "PA201": pa, "FI201": vi, "CX301": cx,
            "AX302": ax, "VF401": vf, "UF401": uf, "FM401": fm}


def downstream(broth: dict[str, float]) -> dict[str, object]:
    """Harvest, capture, virus inactivation, polishing, virus filtration, UF/DF, formulation."""
    # buffer volumes from the column volumes (D-007, D-008)
    pa_cycle_cv = {"PBS": 12.0, "NAOH01": 2.0, "PAELU": 5.0}          # 19 CV per cycle
    v_pa = {k: cv * PA_CV * PA_CYCLES for k, cv in pa_cycle_cv.items()}
    cx_cv = {"CXWASH": 10.0, "CXELU": 5.0, "CXREG": 3.0, "NAOH01": 3.0}   # 21 CV, one cycle
    v_cx = {k: cv * CX_CV for k, cv in cx_cv.items()}
    v_ax = {"AEX": 10.0 * AX_CV}
    v_vf = {"PBS": VF_FLUSH}

    mab_broth = broth["MAB"]
    load_pa = mab_broth * Y["CF"] * Y["DF"]
    v_elu_pa = PA_ELUTE_CV * PA_CV * PA_CYCLES
    v_base_vi = VI_BASE_FRAC * v_elu_pa
    v_vi = {"TRIS1M": v_base_vi}
    v_elu_cx = CX_ELUTE_CV * CX_CV

    # the one averaged process buffer the flowsheet carries (D-008)
    parts: dict[str, float] = {}
    for group in (v_pa, v_cx, v_ax, v_vf, v_vi):
        for name, vol in group.items():
            parts[name] = parts.get(name, 0.0) + vol
    v_buffer = sum(parts.values())
    recipe_avg = {}
    for name, vol in parts.items():
        for comp, g in BUFFERS[name].items():
            recipe_avg[comp] = recipe_avg.get(comp, 0.0) + g * vol / v_buffer
    process_buffer = solution(v_buffer, recipe_avg)

    # the shares of the averaged buffer each step draws
    shares = {
        "PA201": sum(v_pa.values()), "VI201": v_base_vi, "CX301": sum(v_cx.values()),
        "AX302": sum(v_ax.values()), "VF401": sum(v_vf.values()),
    }
    buf = {k: solution(v, recipe_avg) for k, v in shares.items()}

    # formulation (diafiltration) buffer
    mab_uf = load_pa * Y["PA"] * Y["VI"] * Y["CX"] * Y["AX"] * Y["VF"]
    v_retentate = mab_uf * Y["UF"] / UF_FINAL * 1000.0        # L at the final concentration
    v_form = UF_DIAVOLUMES * mab_uf / UF_DF_CONC * 1000.0
    form_buffer = solution(v_form, BUFFERS["FORM"])

    # the water and excipient recoveries that give those volumes
    vol: dict[str, float] = {}
    streams: dict[str, dict[str, float]] = {}

    centrate, cake = split(broth, recoveries({"pa_water": 0, "cx_water": 0, "ax_water": 0,
                                              "uf_water": 0, "uf_excipient": 0})["CF101"])
    centrate, cake = cake, centrate            # recovery dict describes the cake outlet
    filtrate, solids = split(centrate, recoveries({"pa_water": 0, "cx_water": 0, "ax_water": 0,
                                                   "uf_water": 0, "uf_excipient": 0})["DF101"])
    filtrate, solids = solids, filtrate
    load = mix(filtrate, buf["PA201"])
    vol["pa_water"] = v_elu_pa / load["H2O"]
    eluate, waste_pa = split(load, recoveries(vol | {"cx_water": 0, "ax_water": 0,
                                                     "uf_water": 0, "uf_excipient": 0})["PA201"])
    held = mix(eluate, buf["VI201"])
    waste_vi, neutralised = split(held, recoveries(vol | {"cx_water": 0, "ax_water": 0,
                                                          "uf_water": 0, "uf_excipient": 0})["FI201"])
    load_cx = mix(neutralised, buf["CX301"])
    vol["cx_water"] = v_elu_cx / load_cx["H2O"]
    eluate_cx, waste_cx = split(load_cx, recoveries(vol | {"ax_water": 0, "uf_water": 0,
                                                           "uf_excipient": 0})["CX301"])
    load_ax = mix(eluate_cx, buf["AX302"])
    v_ax_prod = v_elu_cx + 0.5 * sum(v_ax.values())        # load plus the chase, ASSUMED
    vol["ax_water"] = v_ax_prod / load_ax["H2O"]
    prod_ax, waste_ax = split(load_ax, recoveries(vol | {"uf_water": 0, "uf_excipient": 0})["AX302"])
    load_vf = mix(prod_ax, buf["VF401"])
    filt_vf, waste_vf = split(load_vf, recoveries(vol | {"uf_water": 0, "uf_excipient": 0})["VF401"])
    load_uf = mix(filt_vf, form_buffer)
    vol["uf_water"] = v_retentate / load_uf["H2O"]
    vol["uf_excipient"] = v_retentate / v_form
    retentate, permeate = split(load_uf, recoveries(vol)["UF401"])
    waste_fm, ds = split(retentate, recoveries(vol)["FM401"])

    streams.update({
        "broth": broth, "cake": cake, "centrate": centrate, "solids": solids,
        "filtrate": filtrate, "buffer": process_buffer, "load_pa": load, "eluate_pa": eluate,
        "waste_pa": waste_pa, "held": held, "neutralised": neutralised, "waste_vi": waste_vi,
        "load_cx": load_cx, "eluate_cx": eluate_cx, "waste_cx": waste_cx,
        "load_ax": load_ax, "prod_ax": prod_ax, "waste_ax": waste_ax,
        "load_vf": load_vf, "filt_vf": filt_vf, "waste_vf": waste_vf,
        "form_buffer": form_buffer, "load_uf": load_uf, "retentate": retentate,
        "permeate": permeate, "ds": ds, "waste_fm": waste_fm,
    })
    return {
        "streams": streams, "buffer_parts": parts, "recipe_avg": recipe_avg,
        "shares": shares, "v_buffer": v_buffer, "v_form": v_form,
        "v_retentate": v_retentate, "v_elu_pa": v_elu_pa, "v_elu_cx": v_elu_cx,
        "v_base_vi": v_base_vi, "buf": buf, "recovery": recoveries(vol), "vol": vol,
        "load_pa_mab": load_pa, "columns": {"PA": PA_CV, "CX": CX_CV, "AX": AX_CV},
    }


def year(stream: dict[str, float]) -> float:
    """kg/h year average of a per-batch amount (kg): x 60 batches / 8040 h (D-003)."""
    return total(stream) * BATCHES / HOURS


def composition(stream: dict[str, float], digits: int = 6) -> dict[str, float]:
    t = total(stream)
    return {c: round(v / t, digits) for c, v in stream.items() if v / t > 5e-7}


def duties(cul: dict[str, object], dsp: dict[str, object]) -> dict[str, float]:
    """Year-average duties, kW (D-009)."""
    cp_water = 4.181                       # kJ/(kg K), ASSUMED for medium and buffers
    med = mix(cul["med_seed"], cul["med_prod"])
    q1 = total(med) * cp_water * (T_CULTURE - T_WFI) * BATCHES / (HOURS * 3600.0)
    # metabolic heat over the culture time, less nothing: the jacket removes it
    q2 = cul["q_seed"] * BATCHES / (HOURS * 3600.0)
    q3 = cul["q_prod"] * BATCHES / (HOURS * 3600.0)
    # electricity per batch, kWh, ASSUMED (D-009): the seed and production bioreactors'
    # agitators and sparger blowers over the culture (0.5 kW over 696 h), the disc-stack
    # centrifuge and the depth-filter pump in the harvest (8 kW over 2 h), the chromatography,
    # virus-filtration and UF/DF skids and the buffer pumps over the 2 d downstream (3 kW over
    # 48 h)
    e1 = 0.5 * (SEED_H + CULTURE_H)
    e2 = 8.0 * 2.0
    e3 = 3.0 * 48.0
    scale = BATCHES / HOURS
    return {"Q1": q1, "Q2": q2, "Q3": q3,
            "P1": e1 * scale, "P2": e2 * scale, "P3": e3 * scale}


def report() -> dict[str, object]:
    cul = culture()
    dsp = downstream(cul["broth"])
    s = dsp["streams"]
    q = duties(cul, dsp)
    mab_ds = s["ds"]["MAB"]
    overall = mab_ds / cul["broth"]["MAB"]

    print("monoclonal-antibody-1: per batch and year average (DESIGN.md D-002 to D-009)")
    print(f"  culture: {V_PROD:.0f} L, titre {cul['broth']['MAB'] / V_PROD * 1000:.2f} g/L, "
          f"dry cell mass {cul['broth']['BIO'] / V_PROD * 1000:.2f} g/L, "
          f"lactate {cul['broth']['LAC'] / V_PROD * 1000:.2f} g/L, "
          f"ammonia {cul['broth']['NH3'] / V_PROD * 1000:.3f} g/L")
    print(f"  conversions: " + ", ".join(f"{k} {v:.4f}" for k, v in cul["conversions"].items()))
    print(f"  broth {total(cul['broth']):.2f} kg, off-gas {total(cul['off_prod']):.2f} kg, "
          f"base {cul['v_base']:.1f} L of 1 M NaOH")
    print(f"  mAb: broth {cul['broth']['MAB'] * 1000:.0f} g -> drug substance {mab_ds * 1000:.1f} g "
          f"({overall * 100:.2f} % overall, SRC-1: 62 %)")
    print(f"  drug substance {total(s['ds']):.2f} kg/batch, "
          f"{s['ds']['MAB'] / total(s['ds']) * 1000:.2f} g of mAb per kg, "
          f"HCP {s['ds']['HCP'] / s['ds']['MAB'] * 1e6:.0f} ppm of the mAb")
    print(f"  process buffer {dsp['v_buffer']:.0f} L, formulation buffer {dsp['v_form']:.0f} L, "
          f"WFI {total(cul['med_seed']) * 0 + wfi_total(cul, dsp):.0f} kg per batch "
          f"({wfi_total(cul, dsp) / mab_ds:.0f} kg per kg of mAb)")
    print(f"  year averages: product {year(s['ds']) * 1000:.2f} g/h, "
          f"buffer {year(dsp['streams']['buffer']):.1f} kg/h, broth {year(cul['broth']):.2f} kg/h")
    print("  duties, kW: " + ", ".join(f"{k} {v:.3f}" for k, v in q.items()))
    print(f"  annual output {mab_ds * BATCHES:.1f} kg/a (SRC-1 CHROM at 6.6 g/L: 123 kg)")
    print(f"  cross-check of the duties propagate writes: Q2 {q['Q2']:.5f} kW and Q3 "
          f"{q['Q3']:.5f} kW are the metabolic heat alone; propagate adds the electricity P1 "
          f"brings into BR101 (ADR 0059), so its Q3 is about {q['Q3'] + q['P1']:.3f} kW (D-009)")
    return {"culture": cul, "dsp": dsp, "duties": q}


def wfi_total(cul: dict[str, object], dsp: dict[str, object]) -> float:
    return (cul["med_seed"]["H2O"] + cul["med_prod"]["H2O"] + cul["base"]["H2O"]
            + dsp["streams"]["buffer"]["H2O"] + dsp["streams"]["form_buffer"]["H2O"])


def balance_output(cul: dict[str, object], dsp: dict[str, object], q: dict[str, float]) -> dict:
    """The values process/flowsheet.yaml cites from this script (library ADR 0027).

    Q2 and Q3 (the bioreactors' jackets) are written by `cheme process propagate` from the heats
    of reaction and are deliberately not listed here; this script prints them as a cross-check.
    """
    s = dsp["streams"]
    out: dict[str, dict] = {}

    def six(value: float) -> float:
        """Six significant digits: what the flowsheet's values are written with."""
        return float(f"{value:.6g}")

    def put(sid: str, stream: dict[str, float]) -> None:
        out[sid] = {"flow": six(year(stream)), "composition": composition(stream)}

    def only(stream: dict[str, float], *keep: str) -> dict[str, float]:
        return {c: (stream[c] if c in keep else 0.0) for c in COMPONENTS}

    medium_charge = mix(cul["med_seed"], cul["med_prod"])
    put("S1", only(medium_charge, "H2O"))                         # WFI to the medium
    put("S2", only(medium_charge, *MEDIA))                        # medium powder
    put("S6", cul["air_seed"])                                    # air to the seed train
    put("S10", cul["air_prod"])                                   # air to the production reactor
    put("S11", only(cul["base"], "H2O"))                          # WFI for the pH-control base
    put("S12", only(cul["base"], "NAOH"))                         # sodium hydroxide of the base
    put("S21", only(s["buffer"], "H2O"))                          # WFI for the process buffer
    for sid, comp_id in (("S22", "NACL"), ("S23", "NAPHOS"), ("S24", "ACOH"),
                         ("S25", "NAOH"), ("S26", "TRIS")):
        put(sid, only(s["buffer"], comp_id))
    put("S48", only(s["form_buffer"], "H2O"))                     # WFI for the formulation buffer
    for sid, comp_id in (("S49", "HIS"), ("S50", "SUC"), ("S51", "PS80")):
        put(sid, only(s["form_buffer"], comp_id))
    out.update({k: {"duty": six(q[k])} for k in ("Q1", "P1", "P2", "P3")})
    return out


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis.
    """
    import json

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> None:
    r = report()
    write_balance_output({"design": balance_output(r["culture"], r["dsp"], r["duties"])})


if __name__ == "__main__":
    main()
