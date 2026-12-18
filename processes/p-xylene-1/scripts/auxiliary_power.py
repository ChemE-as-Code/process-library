# check-script: lca/lca.yaml consumable auxiliary-power and cutoff other-power; DESIGN.md D-016
"""The electricity DWSIM does not give for the xylene loop (DESIGN.md D-016, issue #1892).

The simulation (process/simulation.yaml) gives the power of the five machines it models: the
adsorber feed pump P-201, the desorbent pump P-202, the pressurised splitter's distillate pump
P-203, the isomerisation charge pump P-301 and the recycle gas compressor K-301 (876 kW, the
flowsheet's POWER terminal). This script calculates, from the simulated streams, the consumers
the flowsheet leaves out:

- the simulated moving bed's bed-circulation pumping (the pump-around and the pressure drop
  of the 24 beds), from IFP Energies nouvelles' US 8,722,955 B2 Example 1 (24 beds of 7 m
  diameter, four zone flows, 0.0252 MPa per ordinary bed; process.yaml references, DESIGN.md
  D-016). The patent gives no feed flow and no pump power; the scaling is ours (ASSUMED): the
  bed pressure drop in proportion to the flow (Darcy), the patent's feed taken as the step from
  zone 2 to zone 3 (the usual port order), and the friction power scaled linearly by the feed's
  volume flow at the patent's bed count, bed height, per-bed pressure drop and zone-to-feed
  ratios;
- the reflux pumps of seven columns (C-401's is under 0.1 kW), R x D (and the distillate with it where no simulated
  pump takes it), and the bottoms and transfer pumps (C-101 to C-102, the C-102 and C-403
  bottoms, the isomerate back to the splitters, the feed of the pressurised splitter C-103);
- the forced-draft (combustion-air) fan of the isomerisation charge heater H-301. Its
  induced-draft fan, which pulls the flue gas through the air preheater, is not counted: it
  is in the cut-off other-power (DESIGN.md D-016).

The result is the `auxiliary-power` consumable of lca/lca.yaml (kWh per year); the flowsheet
does not cite this script (its energy streams are DWSIM's), so it writes no balance-output
JSON. It is a declared check script (the comment on its first line, ADR 0069), which library CI
runs. Liquid densities: thermo 0.6.1 pure-component liquid volumes, mixed ideally by volume.

Run: cheme run scripts/auxiliary_power.py
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
HOURS = 8000.0  # design basis operating hours per year

# --- US 8,722,955 B2, Example 1 (the prior-art unit the patent improves on)
SMB_ZONE_FLOW = (30.06, 25.87, 32.66, 22.58)  # m3/min in zones 1 to 4
SMB_ZONE_BEDS = (5, 9, 7, 3)  # beds per zone
SMB_DP_BED = 0.0252e6  # Pa per ordinary bed, weighted over the four zone flows (applied to all 24, ASSUMED)
SMB_FEED = 32.66 - 25.87  # m3/min: the feed taken to enter between zones 2 and 3 (ASSUMED, the usual port order)

# --- pumps and fans, ASSUMED unless a source is named
PUMP_EFF = 0.65  # as the simulated pumps (D-010)
REFLUX_DP = 300.0  # kPa: reflux drum to the column top through the control valve (as btx-1)
TRANSFER_DP = 300.0  # kPa: bottoms and rundown pumps
C103_FEED_DP = 440.0  # kPa: S2A from the feed drum (180 kPa(a)) to the pressurised splitter (620 kPa(a) at its feed)
FURNACE_EFF = 0.90  # H-301: absorbed duty per fuel LHV, with an air preheater
CH4_LHV = 802.3 / 16.043  # MJ/kg: methane, standing for natural gas
AIR_PER_CH4 = 2.0 / 0.2095 * 28.96 / 16.043  # kg of stoichiometric air per kg of methane
EXCESS_AIR = 0.15
FD_DP = 2500.0  # Pa: forced-draft fan, burners, air preheater and ducts (the induced-draft fan is not counted)
FAN_EFF = 0.65
RHO_AIR = 101325.0 * 28.96e-3 / (8.314 * 298.15)  # kg/m3 at the fan inlet

# columns: reflux ratio (process/simulation.yaml), distillate stream, and whether a simulated
# pump already takes the distillate (then the reflux pump moves R x D, else (R + 1) x D)
COLUMNS = {
    "C101": ("S3", True),  # P-201
    "C103": ("S3A", True),  # P-203
    "C102": ("S5", False),
    "C201": ("S16", False),
    "C202": ("S20", True),  # P-301
    "C402": ("S52", False),
    "C403": ("S54", False),
}
# C401's partial condenser returns 0.5 x 884 kg/h of liquid: under 0.1 kW, left out.
TRANSFER = {"S4": TRANSFER_DP, "S7": TRANSFER_DP, "S53": TRANSFER_DP, "S56": TRANSFER_DP, "S2A": C103_FEED_DP}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    simulation = yaml.safe_load((ROOT / "process/simulation.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"]}
    return streams, comps, simulation


def value(stream: dict, key: str) -> float:
    return stream["state"]["design"][key]["value"]


_RHO: dict = {}


def rho_liquid(stream: dict, comps: dict, t: float | None = None) -> float:
    """kg/m3 of a liquid stream at its temperature (or t), pure-component volumes mixed ideally."""
    from thermo import Chemical

    st = stream["state"]["design"]
    t = value(stream, "temperature") if t is None else t
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    if comp["basis"] == "mole_fraction":
        mass = {c: v * comps[c]["molar_mass"] for c, v in x.items()}
    else:
        mass = dict(x)
    total = sum(mass.values())
    volume = 0.0  # m3 per kg of mixture
    for c, m in mass.items():
        key = (c, round(t, 1))
        if key not in _RHO:
            chem = Chemical(comps[c]["cas"])
            # saturated liquid molar volume (m3/mol), below 0.95 Tc for the light gases
            vm = chem.VolumeLiquid.T_dependent_property(min(t, 0.95 * chem.Tc))
            _RHO[key] = comps[c]["molar_mass"] / 1000.0 / vm
        volume += m / total / _RHO[key]
    return 1.0 / volume


def main() -> None:
    streams, comps, simulation = load()
    rows: list[tuple[str, float]] = []

    # simulated moving bed: hydraulic power k * sum(n_i Q_i^2), k from the bed pressure drop at
    # the time-averaged zone flow (Darcy flow: pressure drop in proportion to the flow, ASSUMED);
    # scaled linearly by the feed's volume at the patent's bed geometry, per-bed pressure drop and
    # zone-to-feed ratios (ASSUMED, DESIGN.md D-016)
    q_avg = sum(n * q for n, q in zip(SMB_ZONE_BEDS, SMB_ZONE_FLOW)) / sum(SMB_ZONE_BEDS)
    k = SMB_DP_BED / q_avg  # Pa per (m3/min)
    w_ref = k * sum(n * q * q for n, q in zip(SMB_ZONE_BEDS, SMB_ZONE_FLOW)) / 60.0 / 1000.0  # kW
    s11 = streams["S11"]
    feed_m3_min = value(s11, "flow") / rho_liquid(s11, comps) / 60.0
    scale = feed_m3_min / SMB_FEED
    smb = w_ref * scale / PUMP_EFF
    print(f"US 8,722,955 Example 1: feed {SMB_FEED:.2f} m3/min, mean zone flow {q_avg:.2f} m3/min, "
          f"bed friction {w_ref:.0f} kW; this feed {feed_m3_min:.3f} m3/min (x {scale:.3f})")
    rows.append(("SMB bed circulation (pump-around and bed pressure drop)", smb))

    for cid, (dsid, pumped) in COLUMNS.items():
        spec = simulation["specs"][cid]
        r = spec.get("reflux_ratio") or spec["condenser_spec"]["reflux_ratio"]
        d = streams[dsid]
        m = value(d, "flow") * (r if pumped else r + 1.0)
        kw = m / 3600.0 / rho_liquid(d, comps) * REFLUX_DP / PUMP_EFF
        rows.append((f"{cid} reflux pump ({'R' if pumped else 'R + 1'} = {r if pumped else r + 1:.2f} x {dsid})", kw))

    for sid, dp in TRANSFER.items():
        s = streams[sid]
        kw = value(s, "flow") / 3600.0 / rho_liquid(s, comps) * dp / PUMP_EFF
        rows.append((f"{sid} pump ({streams[sid]['from']} to {streams[sid]['to']}, {dp:.0f} kPa)", kw))

    q302 = value(streams["Q302"], "duty")
    fuel = q302 / FURNACE_EFF / 1000.0 / CH4_LHV
    fd = fuel * AIR_PER_CH4 * (1.0 + EXCESS_AIR) / RHO_AIR * FD_DP / FAN_EFF / 1000.0
    rows.append(("H-301 forced-draft (combustion-air) fan", fd))

    total = sum(kw for _, kw in rows)
    simulated = sum(value(streams[q], "duty") for q in ("Q108", "Q201", "Q208", "Q301", "Q304"))
    product = value(streams["S17"], "flow") + value(streams["S6"], "flow")  # kg/h p- and o-xylene
    cw = sum(value(s, "duty") for s in streams.values()
             if s.get("kind") == "energy" and str(s.get("to", "")).startswith("CW."))

    for name, kw in rows:
        print(f"  {name:72s} {kw:8.1f} kW")
    per_t = lambda kw: kw / product * 1000.0  # noqa: E731
    print(f"auxiliary electricity {total:.1f} kW = {total * HOURS:,.0f} kWh/a = {per_t(total):.1f} kWh per t p- and o-xylene")
    print(f"simulated machines {simulated:.1f} kW ({per_t(simulated):.1f} kWh/t); together {simulated + total:.1f} kW "
          f"({per_t(simulated + total):.1f} kWh/t)")
    gap = 292.0 * product / 1000.0 - simulated - total
    print(f"gap to the LVOC BREF's BB3 minimum (292 kWh/t): {gap:.0f} kW = {gap * HOURS:,.0f} kWh/a")
    print(f"cooling water {cw / 1000.0:.1f} MW: its tower fans and pumps at 19.4 kWh per MWh (processes/utility-cooling-tower) "
          f"{cw * 0.0194:.0f} kW = {per_t(cw * 0.0194):.1f} kWh/t, in the cooling-water link")


if __name__ == "__main__":
    main()
