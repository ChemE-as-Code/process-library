"""P-09 fermenter off-gas, dosing and harvest (generated sheet).

    cheme sheet new P-09 --force
    cheme run scripts/draft_P-09.py pid/P-09.xml

The other half of fermentation (D-044). Three systems that have nothing to do with each other
except that they all serve the nine fermenters on P-08, and that none of them is large enough for
a sheet of its own:

  the off-gas, from both fermentation sheets through the two sterile filters F-201A/B and out to
  the stack. This is a containment as much as a sterility measure: a penicillin plant must not
  vent viable spores. The filters are the reason the fermenters have a relief case at all, since
  a wetted hydrophobic filter blocks (D-026);

  the harvest, 254.6 t of broth from one fermenter in 10 h through P-201A/B into the 300 m3 tank
  V-203, which lets it down to the drum filters on P-03 at a steady 8430 kg/h. V-203 is where
  the plant stops being batch and starts being continuous;

  the dosing, where the soybean oil and the phenylacetic acid precursor come from their day tanks
  on P-01 and are pumped into the headers that feed every fermenter.

The three sit in their own bands -- off-gas across the top, dosing in the top right, harvest
along the bottom -- so that no line of one crosses the body of another.
"""

import sys
from pathlib import Path

from chemeascode.domains.piping.authoring import (
    Nozzle,
    Sheet,
    blind_flange,
    instrument,
    label,
    note,
    offpage,
    tee,
    valve,
)
from chemeascode.domains.piping.authoring import equipment as _equipment
from chemeascode.domains.piping.authoring import line as _line

STANDARD = "Iso6708"        # the plant's nominal diameter standard (D-039)


def line(sheet, number, **kw):
    """Every line on this plant carries its DN to ISO 6708, not the builder's default (D-039)."""
    kw.setdefault("standard", STANDARD)
    return _line(sheet, number, **kw)


def equipment(sheet, cls, tag, **kw):
    """The nozzles' DN to the same standard as the lines they carry (D-039)."""
    kw.setdefault("standard", STANDARD)
    return _equipment(sheet, cls, tag, **kw)


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-09.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

FILTER = "GAS_FILTER_SHAPE"
VESSEL = "VESSEL_WITH_DISHED_HEADS_SHAPE"
PUMP = "CENTRIFUGAL_PUMP_SHAPE"
DOSING_PUMP = "RECIPROCATING_PUMP_SHAPE"

LEFT, RIGHT = 14, 406
Y_SS = 20                   # clean steam header, for sterilising and warming the filters
Y_VTO = 36                  # filter outlet header, to the stack
Y_FILT = 80                 # the two filters
Y_SEED = 112                # the seed train's exhaust, joining the fermenters'
Y_VTI = 132                 # off-gas header from P-08
Y_CD = 146                  # filter condensate header
Y_HBS = 170                 # harvest suction header from P-08

FA_X, FB_X = 150, 220
DN_VT = 1000                # the whole off-gas flow: each filter is 100 % (D-026)


def gas_filter(tag, x, label_at):
    """An off-gas filter: broth gas up through it, steam in at the top, condensate out below."""
    return equipment(sheet, "Filter", tag, shape=FILTER, at=(x, Y_FILT), scale=1.0,
                     nozzles=[Nozzle("N1", (0, 15), DN_VT),      # off-gas in, from below
                              Nozzle("N2", (0, -15), DN_VT),     # filtered gas out, to the stack
                              Nozzle("S1", (-13, -7), 80),       # clean steam
                              Nozzle("D1", (7, 15), 50),         # condensate
                              Nozzle("P1", (13, 2))],            # differential pressure tap
                     label_at=label_at)


def pump(tag, x, y, dn, label_at, cls="CentrifugalPump", shape=PUMP):
    """Suction from the header above, discharge to the header below: both pump rows are drawn
    the same way so that neither header has to pass through the other's row.

    The four dosing pumps are reciprocating: they meter the fed-batch profile, and the profile
    is their stroke (D-027). Both symbols are 25 mm tall before the 0.6 scale, so the nozzles
    sit on the symbol edge either way."""
    return equipment(sheet, cls, tag, shape=shape, at=(x, y), scale=0.6,
                     nozzles=[Nozzle("N1", (0, -7.5), dn), Nozzle("N2", (0, 7.5), dn)],
                     label_at=label_at)


# ---------------------------------------------------------------- equipment
f201a = gas_filter("F-201A", FA_X, (FA_X - 20, 100))
f201b = gas_filter("F-201B", FB_X, (FB_X + 20, 100))

v203 = equipment(sheet, "Tank", "V-203", shape=VESSEL, at=(240, 196), scale=1.2,
                 nozzles=[Nozzle("N1", (0, -18), 150),           # harvest in
                          Nozzle("N9", (0, 18), 100),            # let-down to P-03
                          Nozzle("V1", (10, -18), 80),           # vent
                          Nozzle("L1", (16, -4))],               # level
                 label_at=(266, 218))
# 60 kW, and gentle: broken hyphae blind the drum filters downstream (D-025, D-045).
equipment(sheet, "Agitator", "M-203", shape="AGITATOR_SHAPE", at=(240, 200), scale=0.66,
          label_at=(240, 186))

# The harvest pumps' tags go beside them, not under them: the discharge leaves downwards.
p201a = pump("P-201A", 70, 186, 150, (50, 200))
p201b = pump("P-201B", 102, 186, 150, (122, 200))
p202a = pump("P-202A", 340, 66, 50, (322, 62), "ReciprocatingPump", DOSING_PUMP)
p202b = pump("P-202B", 370, 66, 50, (388, 62), "ReciprocatingPump", DOSING_PUMP)
p203a = pump("P-203A", 340, 104, 25, (322, 100), "ReciprocatingPump", DOSING_PUMP)
p203b = pump("P-203B", 370, 104, 25, (388, 100), "ReciprocatingPump", DOSING_PUMP)

# ---------------------------------------------------------------- off-gas
t_seed = tee("SEED", at=(60, Y_VTI), branch="up", branch_dn=200)
t_in_a = tee("VTI_A", at=(FA_X, Y_VTI), branch="up", branch_dn=DN_VT)
t_in_b = tee("VTI_B", at=(FB_X, Y_VTI), branch="up", branch_dn=DN_VT)
t_out_a = tee("VTO_A", at=(FA_X, Y_VTO), branch="down", branch_dn=DN_VT)
t_out_b = tee("VTO_B", at=(FB_X, Y_VTO), branch="down", branch_dn=DN_VT)
t_ss_a = tee("SS_A", at=(FA_X - 13, Y_SS), branch="down", branch_dn=80)
t_ss_b = tee("SS_B", at=(FB_X - 13, Y_SS), branch="down", branch_dn=80)
t_cd_a = tee("CD_A", at=(FA_X + 7, Y_CD), branch="up", branch_dn=50)
t_cd_b = tee("CD_B", at=(FB_X + 7, Y_CD), branch="up", branch_dn=50)

vt_in = line(sheet, "1000-VT-9092", dn=DN_VT, fluid="VT", route=[
    offpage("in", at=(LEFT, Y_VTI), note="From P-08", note_at=(32, Y_VTI - 4)),
    t_seed, t_in_a, t_in_b, blind_flange("BF_VT_9092", at=(250, Y_VTI), dn=DN_VT)])
line(sheet, "200-VT-9001", dn=200, fluid="VT", route=[
    offpage("in", at=(LEFT, Y_SEED), note="From P-07", note_at=(32, Y_SEED - 4)),
    (60, Y_SEED), t_seed.branch])
vt_out = line(sheet, "1000-VT-9093", dn=DN_VT, fluid="VT", label_at=(300, 30), route=[
    blind_flange("BF_VT_9093", at=(120, Y_VTO), dn=DN_VT), t_out_a, t_out_b,
    offpage("out", at=(RIGHT, Y_VTO), note="To stack", note_at=(390, Y_VTO - 4))])
line(sheet, "80-SS-9091", dn=80, fluid="SS", route=[
    offpage("in", at=(LEFT, Y_SS), note="From P-02", note_at=(32, Y_SS + 8)),
    t_ss_a, t_ss_b, blind_flange("BF_SS_9091", at=(240, Y_SS), dn=80)])
line(sheet, "50-CD-9094", dn=50, fluid="CD", route=[
    blind_flange("BF_CD_9094", at=(140, Y_CD), dn=50), t_cd_a, t_cd_b,
    offpage("out", at=(RIGHT, Y_CD), note="To effluent", note_at=(386, Y_CD - 4))])

for tag, f, t_in, t_out, t_ss, t_cd, x in [
        ("A", f201a, t_in_a, t_out_a, t_ss_a, t_cd_a, FA_X),
        ("B", f201b, t_in_b, t_out_b, t_ss_b, t_cd_b, FB_X)]:
    n = 2 if tag == "A" else 3
    line(sheet, f"{DN_VT}-VT-900{n}", dn=DN_VT, fluid="VT", labels=False, route=[
        t_in.branch, valve(f"HV900{n}", "ButterflyValve", at=(x, 116), tag=f"HV-900{n}"),
        f["N1"]])
    line(sheet, f"{DN_VT}-VT-900{n + 2}", dn=DN_VT, fluid="VT", labels=False, route=[
        f["N2"], valve(f"HV900{n + 2}", "ButterflyValve", at=(x, 50), tag=f"HV-900{n + 2}"),
        t_out.branch])
    line(sheet, f"80-SS-900{n + 4}", dn=80, fluid="SS", labels=False, route=[
        t_ss.branch, valve(f"HV900{n + 4}", "GlobeValve", at=(x - 13, 50),
                           tag=f"HV-900{n + 4}"), f["S1"]])
    line(sheet, f"50-CD-900{n + 6}", dn=50, fluid="CD", labels=False, route=[
        f["D1"], valve(f"ST900{n + 6}", "GlobeValve", at=(x + 7, 138), tag=f"ST-900{n + 6}"),
        t_cd.branch])

# ---------------------------------------------------------------- harvest
t_hb_a = tee("HB_A", at=(70, Y_HBS), branch="down", branch_dn=150)
line(sheet, "150-HB-9010", dn=150, fluid="HB", route=[
    offpage("in", at=(LEFT, Y_HBS), note="From P-08", note_at=(32, Y_HBS - 4)),
    t_hb_a, (102, Y_HBS), p201b["N1"]])
line(sheet, "150-HB-9011", dn=150, fluid="HB", labels=False,
     route=[t_hb_a.branch, p201a["N1"]])

t_hb_d = tee("HB_D", at=(102, 206), branch="up", branch_dn=150)
line(sheet, "150-HB-9012", dn=150, fluid="HB", route=[
    p201a["N2"], (70, 206), t_hb_d, (160, 206), (160, 166), (240, 166), v203["N1"]])
line(sheet, "150-HB-9013", dn=150, fluid="HB", labels=False,
     route=[p201b["N2"], t_hb_d.branch])

hb_out = line(sheet, "100-HB-9014", dn=100, fluid="HB", route=[
    v203["N9"], (240, 228), valve("FV9014", "GlobeValve", at=(320, 228), tag="FV-9014"),
    offpage("out", at=(RIGHT, 228), note="To P-03", note_at=(390, 224))])
line(sheet, "80-VT-9015", dn=80, fluid="VT", labels=False, route=[
    v203["V1"], (250, 160),
    offpage("out", at=(250, 156), rotation=90, note="vent atm.", note_at=(266, 155))])

# ---------------------------------------------------------------- dosing
# Two pairs, each one running and one spare, drawn the same way: in from the day tank on P-01,
# out to the header that feeds all nine fermenters on P-08.
for a, b, dn, fluid, y_s, y_d, n, lab in [
        (p202a, p202b, 50, "OL", 52, 86, 16, (355, 78)),
        (p203a, p203b, 25, "PA", 92, 118, 20, (355, 122))]:
    t_s = tee(f"{fluid}_S", at=(370, y_s), branch="down", branch_dn=dn)
    t_d = tee(f"{fluid}_D", at=(370, y_d), branch="up", branch_dn=dn)
    line(sheet, f"{dn}-{fluid}-{9000 + n}", dn=dn, fluid=fluid, route=[
        offpage("in", at=(RIGHT, y_s), note="From P-01", note_at=(386, y_s - 4)),
        t_s, (340, y_s), a["N1"]])
    line(sheet, f"{dn}-{fluid}-{9001 + n}", dn=dn, fluid=fluid, labels=False,
         route=[t_s.branch, b["N1"]])
    # The discharge is labelled in the gap between the pumps and their own discharge: at the
    # end the builder would put it, its DN text lands on the next service's inlet connector.
    # Oil above its line, precursor below: between the precursor pumps and their discharge
    # there are only 6 mm.
    line(sheet, f"{dn}-{fluid}-{9002 + n}", dn=dn, fluid=fluid, label_at=lab, route=[
        a["N2"], (340, y_d), t_d,
        offpage("out", at=(RIGHT, y_d), note="To P-08", note_at=(388, y_d - 4))])
    line(sheet, f"{dn}-{fluid}-{9003 + n}", dn=dn, fluid=fluid, labels=False,
         route=[b["N2"], t_d.branch])

# ---------------------------------------------------------------- instruments
# The two differential pressures are the whole point of the filter station: a rising dP is a
# blinding filter, and a blinding filter is the fermenters' relief case (D-026).
instrument(sheet, "PDI-9001", at=(185, 60), sensing=f201a["P1"], sensing_points=[(185, 82)])
instrument(sheet, "PDI-9002", at=(255, 60), sensing=f201b["P1"], sensing_points=[(255, 82)])
# An instrument on a line needs the line as well as the point: `sensing_at` on its own places
# the bubble and draws no measuring line at all, and nothing reports the missing connection.
# PI-9003 taps the header downstream of both filters, where it reads what actually leaves, and
# where neither the bubble nor the measuring line is in the way of the filters' valve tags.
instrument(sheet, "PI-9003", at=(270, 52), sensing=vt_out, sensing_at=(270, Y_VTO))
instrument(sheet, "TI-9004", at=(100, 158), sensing=vt_in, sensing_at=(100, Y_VTI))
instrument(sheet, "LI-9005", at=(285, 192), sensing=v203["L1"])
instrument(sheet, "FIC-9006", at=(320, 212), sensing=hb_out, sensing_at=(290, 228),
           sensing_points=[(290, 212)], signal_to="FV9014", fail_action="FC")

# ---------------------------------------------------------------- valve tags
# `valve()` attaches no label of its own, so a tag has to be asked for (OI-19). Each sits on the
# free side of its own drop, clear of the header above and below it.
for valve_id, at in [("HV9006", (125, 44)), ("HV9004", (168, 48)),
                     ("HV9007", (195, 44)), ("HV9005", (238, 48)),
                     ("HV9002", (168, 114)), ("HV9003", (238, 114)),
                     ("ST9008", (157, 152)), ("ST9009", (227, 152)),
                     ("FV9014", (320, 236))]:
    # A valve's tag is its PipingComponentNumber; TagName belongs to equipment.
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- notes
note(sheet, "1. F-201A/B are 100 % each: one is steamed and integrity tested while the other "
            "runs, and the fermenters may not stop breathing for the change (D-026).",
     at=(16, 248))
note(sheet, "2. The off-gas filters keep the organism inside as much as they keep the broth "
            "sterile: this plant may not vent viable spores. A wetted filter blocks, which is "
            "the fermenters' relief case; that is why the housings are steam jacketed and why "
            "PDI-9001 and PDI-9002 are here (D-026).", at=(16, 254))
note(sheet, "3. V-203 takes one harvest of 254.6 t in 10 h and lets it down to the drum filters "
            "on P-03 at a steady 8430 kg/h on FIC-9006. It is where the plant stops being batch "
            "and starts being continuous.", at=(16, 260))
note(sheet, "4. The let-down is gravity assisted: there is no pump between V-203 and P-03, and "
            "the drum filters run under vacuum. The elevation that makes that work is a layout "
            "decision, not a drawing one (OI-14).", at=(16, 266))
note(sheet, "5. V-203 vents to atmosphere through a sterile filter, not drawn: the broth in it "
            "is still viable and the vent is a containment. No relief device is drawn on this "
            "sheet, on the filters or on V-203 (OI-17).", at=(16, 272))
note(sheet, "6. The dosing pumps feed the headers on P-08, where one branch per fermenter is "
            "drawn once as the typical (D-047). Their stroke sets the fed-batch profile; the "
            "valves on P-08 are blocks, not control valves, except AV-8109 and AV-8110.",
     at=(16, 278))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 284))

sheet.save()
for message in sheet.notes:
    print(message)
