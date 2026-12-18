"""The fluid-bed dryer's air, its exhaust and its fans (pvc-1, DESIGN.md D-009, D-008, #1900).

Core's dryer model (ADR 0057) gives the water evaporated (S24) and the steam to the air heater
(Q3) over an efficiency: 55 % of Q3 reaches the cake, the rest leaves with the exhaust air
(ASSUMED, D-009). It carries no air. This script closes the dryer's energy and humidity balance
on the air and sizes the fans from it:

- the air heater: Q3 = m_air * cp_in * (T_in - T_amb), dry ambient air heated on LP steam;
- the bed: the exhaust leaves at the bed temperature (a well-mixed fluid bed, ASSUMED), so the
  heat that does not reach the cake is the exhaust's sensible heat above ambient,
  (1 - eff) * Q3 = m_air * cp_out * (T_out - T_amb), which fixes m_air; then T_in. The supply
  fan's heat (about 270 kW of shaft power into the air ahead of the heater, about 3.5 % of Q3
  and 8 % of the exhaust loss) is not counted (ASSUMED, within the uncertainty of the 55 %
  efficiency, D-013);
- the humidity: the evaporated water over the dry air, its partial pressure and the exhaust's
  relative humidity at the bed temperature (a check that the air can carry the water);
- the fans: a supply fan at ambient and an exhaust fan after the cyclones, P = V * dp / eta,
  with the pressure drops and the efficiency ASSUMED (D-008);
- the plant's electricity: the EU Polymers BREF's example plant, 139 kWh per t of resin (Table
  5.10) stays the total; its ASSUMED 40 % share for the dryer's fans, conveying, sieving and
  pumps is split into the calculated fans (P4) and the rest (P5).

Run: cheme run scripts/dryer_air.py   (reads process/flowsheet.yaml; needs PyYAML)
The flowsheet cites S27's flow and the duties P4 and P5 from here (balance-output contract of
the library, ADR 0027).
"""

from __future__ import annotations

from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]

# Air as 79 mol% N2 and 21 mol% O2 (dry; ambient humidity not counted, ASSUMED, D-009).
X_N2, X_O2 = 0.79, 0.21
MW_N2, MW_O2, MW_H2O = 28.0134, 31.9988, 18.015  # kg/kmol, chemicals 1.5.2
MW_AIR = X_N2 * MW_N2 + X_O2 * MW_O2
# The air's heat capacity, kJ/(kg K): thermo 0.6.1, Mixture(['nitrogen', 'oxygen'], zs=[0.79,
# 0.21]) at 101.325 kPa: 1.01135 at 298.15 K, 1.01384 at 338.15 K, 1.01851 at 387.0 K; the mean
# of the end points over each range.
CP_AIR = {298.15: 1.01135, 338.15: 1.01384, 387.0: 1.01851}
CP_OUT = (CP_AIR[298.15] + CP_AIR[338.15]) / 2  # ambient to the exhaust
CP_IN = (CP_AIR[298.15] + CP_AIR[387.0]) / 2  # ambient to the hot air (T_in close to 387 K)
P_SAT_338 = 25.0416  # kPa, water at 338.15 K, IAPWS-95 (chemicals 1.5.2 iapws95_Psat)
R = 8.314462618  # kJ/(kmol K)

T_AMB = 298.15  # K, design ambient (process/design-basis.yaml)
T_BED = 338.15  # K, the bed and the exhaust (D-009)
P_ATM = 101.325  # kPa(a)

# Fans (ASSUMED, D-008): pressure rise of the supply fan (inlet filter, steam air heater,
# distributor plate and the fluidised bed) and of the exhaust fan (cyclones and ducts), and the
# fan-and-motor efficiency.
DP_SUPPLY = 2.5  # kPa
DP_EXHAUST = 2.0  # kPa
ETA_FAN = 0.65

# The plant's electricity (D-008): 139 kWh per t of resin, EU Polymers BREF 2007, Table 5.10;
# 40 % of it to the dryer's fans, conveying, sieving and pumps (ASSUMED split).
KWH_PER_T = 139.0
SHARE_DRYER_CONVEYING = 0.40


def _flowsheet() -> tuple[float, float, float, float]:
    """The dryer's duty Q3 (kW), the efficiency, the water evaporated (kg/h, S24) and the resin
    (kg/h, S23) from process/flowsheet.yaml."""
    sheet = yaml.safe_load((HERE / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    streams = {s["id"]: s for s in sheet["streams"]}
    dr = next(s for s in sheet["steps"] if s["id"] == "DR601")
    q3 = streams["Q3"]["state"]["design"]["duty"]["value"]
    eff = dr["dryer"]["energy"]["efficiency"]
    vap = streams["S24"]["state"]["design"]["flow"]["value"]
    resin = streams["S23"]["state"]["design"]["flow"]["value"]
    return q3, eff, vap, resin


def main() -> None:
    q3, eff, vap, resin = _flowsheet()
    loss = (1 - eff) * q3  # kW leaving with the exhaust air above ambient
    m_air = loss / (CP_OUT * (T_BED - T_AMB))  # kg/s of dry air
    t_in = T_AMB + q3 / (m_air * CP_IN)
    air_kg_h = m_air * 3600

    # humidity of the exhaust
    y_out = vap / air_kg_h  # kg water per kg dry air
    n_air = m_air / MW_AIR  # kmol/s
    n_w = vap / 3600 / MW_H2O
    p_w = n_w / (n_air + n_w) * P_ATM
    rh = p_w / P_SAT_338

    # fans
    v_supply = n_air * R * T_AMB / P_ATM  # m3/s at ambient
    v_exhaust = (n_air + n_w) * R * T_BED / P_ATM  # m3/s at the bed temperature
    p_supply = v_supply * DP_SUPPLY / ETA_FAN  # kW
    p_exhaust = v_exhaust * DP_EXHAUST / ETA_FAN
    p4 = p_supply + p_exhaust

    total = KWH_PER_T * resin / 1000  # kW
    p5 = SHARE_DRYER_CONVEYING * total - p4

    t_h = resin / 1000
    nm3_h = (n_air + n_w) * 3600 * 22.414
    print(f"dryer duty Q3 {q3:.2f} kW, efficiency {eff}, exhaust loss {loss:.1f} kW")
    print(f"dry air {air_kg_h:.1f} kg/h ({m_air:.3f} kg/s), {air_kg_h / resin:.2f} t per t of resin")
    print(f"air heated from {T_AMB} to {t_in:.2f} K; exhaust at {T_BED} K")
    print(f"exhaust humidity {y_out:.5f} kg/kg dry air, water partial pressure {p_w:.2f} kPa, "
          f"relative humidity {rh * 100:.1f} % at {T_BED} K")
    print(f"exhaust {nm3_h:.0f} Nm3/h (0 degC, 101.325 kPa), {v_exhaust:.2f} m3/s actual")
    print(f"supply fan {v_supply:.2f} m3/s x {DP_SUPPLY} kPa / {ETA_FAN} = {p_supply:.1f} kW")
    print(f"exhaust fan {v_exhaust:.2f} m3/s x {DP_EXHAUST} kPa / {ETA_FAN} = {p_exhaust:.1f} kW")
    print(f"dryer fans P4 {p4:.1f} kW, {p4 / t_h:.1f} kWh per t of resin")
    print(f"plant electricity {total:.1f} kW ({KWH_PER_T} kWh/t); dryer, conveying, sieving and "
          f"pumps share {SHARE_DRYER_CONVEYING * total:.1f} kW; conveying, sieving and pumps P5 "
          f"{p5:.1f} kW")
    write_balance_output({"design": {
        "S27": {"flow": {"value": air_kg_h, "basis": "mass"}},
        "P4": {"duty": p4},
        "P5": {"duty": p5},
    }})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import json
    import os

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
