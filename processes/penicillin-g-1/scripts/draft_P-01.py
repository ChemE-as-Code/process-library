"""P-01 medium preparation and continuous sterilisation (generated sheet).

    cheme sheet new P-01 --force
    cheme run scripts/draft_P-01.py pid/P-01.xml

The raw material tanks (T-101A/B glucose syrup, T-102 soybean oil, T-103 phenylacetic acid
solution, V-103 ammonium sulfate dissolving tank), the medium make-up tank V-101, the continuous
steriliser E-101/X-101/E-102, the sterile hold tank V-102, and the ammonia bullet T-104, which
only passes through this sheet on its way to the fermenters.

Two things on this sheet carry the batch. The first is the steriliser's outlet temperature:
TIC-1021 holds the holding tube at its set point by throttling the injected steam, and TALL-1021
closes the sterile side and opens the divert to drain, because medium that has not reached
temperature must never reach V-102 (C&E I-01). The second is the sterile boundary itself: from
the hot side of E-101 onwards every connection is steam blocked (D-021).

Two findings came out of drawing this sheet. P-103A/B were missing from revision A of the
equipment list: nothing moved the syrup or the ammonium sulfate solution into V-101, and neither
can go by gravity. And the clean-in-place set (X-102, T-105, T-106) left this sheet for P-06: it
serves all five process sheets, and drawn here it buried the medium train (D-036).

How the frame is used: the four utility headers run across the top in the order chilled water
supply, chilled water return, sterilising steam, process water, so that the header with the most
branches is nearest the plant; the storage row sits at mid height with its level bubbles in a row
underneath; the pumps are below their vessels; and the three feeds that only pass through leave
along the bottom right. Line numbers and DN texts are placed by the builder beside each line's
longest leg, never by hand.
"""

import sys
from pathlib import Path

from chemeascode.domains.piping.authoring import (
    Nozzle,
    Sheet,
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-01.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

VESSEL = "VESSEL_WITH_DISHED_HEADS_SHAPE"
CONE = "TANK_CONE_ROOF_SHAPE"
PUMP = "CENTRIFUGAL_PUMP_SHAPE"
PLATE = "PLATE_TYPE_HEAT_EXCHANGER_SHAPE"

LEFT, RIGHT = 14, 406
Y_CHS, Y_CHR, Y_SS, Y_PW = 16, 26, 36, 46        # utility headers across the top
Y_TANK = 100                                     # centre line of the storage row
Y_LEVEL = 126                                    # the row of level bubbles under the tanks
Y_VENT = 66                                      # where the tank vents discharge
Y_MAN = 146                                      # the raw material suction manifold


def pump(tag, x, y, dn_s, dn_d, label_at):
    """The pump symbol at 0.6 so its circle matches the tanks; the nozzles sit on the circle."""
    return equipment(sheet, "CentrifugalPump", tag, shape=PUMP, at=(x, y), scale=0.6,
                     nozzles=[Nozzle("N1", (-7.5, 0), dn_s), Nozzle("N2", (0, -7.5), dn_d)],
                     label_at=label_at)


def vessel(tag, cls, x, y, sx, sy, nozzles, *, shape=VESSEL, label_at=None, **kw):
    """A tank with its tag up and to the right: the vent riser leaves to the left."""
    return equipment(sheet, cls, tag, shape=shape, at=(x, y), scale=(sx, sy), nozzles=nozzles,
                     label_at=label_at or (x + 13, y - 14.3 * sy - 3), **kw)


# ---------------------------------------------------------------- equipment
# Storage row, west to east, in the order the plot plan has them (D-032). Each tank drops to the
# common suction manifold, vents to the left and carries its level bubble below.
t101a = vessel("T-101A", "Tank", 40, Y_TANK, 0.85, 0.75, [
    Nozzle("N9", (0, 11), 100), Nozzle("V1", (-8, -8), 80), Nozzle("L1", (8, 8))], shape=CONE)
t101b = vessel("T-101B", "Tank", 72, Y_TANK, 0.85, 0.75, [
    Nozzle("N9", (0, 11), 100), Nozzle("V1", (-8, -8), 80), Nozzle("L1", (8, 8))], shape=CONE)
t102 = vessel("T-102", "Tank", 104, Y_TANK, 0.7, 0.65, [
    Nozzle("N9", (0, 9), 50), Nozzle("V1", (-7, -7), 50), Nozzle("L1", (7, 7))], shape=CONE)
t103 = vessel("T-103", "Tank", 132, Y_TANK, 0.6, 0.6, [
    Nozzle("N9", (0, 8), 25), Nozzle("V1", (-6, -6), 50), Nozzle("L1", (-6, 6))], shape=CONE,
    label_at=(132, 84))
v103 = vessel("V-103", "Tank", 160, Y_TANK, 0.55, 0.5, [
    Nozzle("N1", (-5, -5), 50), Nozzle("N9", (-5, 7), 80), Nozzle("V1", (5, -5), 50),
    Nozzle("L1", (5, 5))], label_at=(150, 86))
equipment(sheet, "Agitator", "M-103", shape="AGITATOR_SHAPE", at=(160, 103), scale=0.45,
          label_at=(150, 112))

# Medium make-up: the one vessel on this sheet charged by weight, not by level.
v101 = vessel("V-101", "Tank", 206, 102, 1.0, 0.95, [
    Nozzle("N1", (-10, -14), 100), Nozzle("N3", (10, -14), 50), Nozzle("N4", (14, 0), 50),
    Nozzle("N9", (0, 14), 200), Nozzle("V1", (0, -14), 100), Nozzle("C1", (-10, 15))],
    label_at=(186, 100))
equipment(sheet, "Agitator", "M-101", shape="AGITATOR_SHAPE", at=(206, 106), scale=0.55,
          label_at=(226, 106))

# The steriliser: regenerator, steam injector with its holding tube, chilled water cooler.
e101 = equipment(sheet, "PlateHeatExchanger", "E-101", shape=PLATE, at=(256, 100), scale=0.55,
                 nozzles=[Nozzle("N1", (-7, 6), 150), Nozzle("N2", (-7, -6), 150),
                          Nozzle("N3", (7, -6), 150), Nozzle("N4", (7, 6), 150)],
                 label_at=(258, 116))
x101 = equipment(sheet, "ProcessEquipment", "X-101", shape="STATIC_MIXER_SHAPE", at=(296, 76),
                 scale=0.75, nozzles=[Nozzle("N1", (-8, 0), 150), Nozzle("N2", (8, 0), 150),
                                      Nozzle("S1", (0, -6), 50), Nozzle("T1", (5, 6))],
                 label_at=(282, 64))
e102 = equipment(sheet, "PlateHeatExchanger", "E-102", shape=PLATE, at=(300, 150), scale=0.5,
                 nozzles=[Nozzle("N1", (-7, -6), 150), Nozzle("N2", (7, 6), 150),
                          Nozzle("N3", (7, -6), 100), Nozzle("N4", (-7, 6), 100)],
                 label_at=(300, 166))

v102 = vessel("V-102", "Tank", 372, 110, 0.95, 0.9, [
    Nozzle("N1", (-13, 0), 150), Nozzle("N9", (0, 13), 100), Nozzle("V1", (12, -10), 100),
    Nozzle("C1", (12, -4), 50), Nozzle("L1", (12, 4))], label_at=(350, 108))

# The ammonia bullet: stored in this area, but every kilogram leaves for the fermenters. It is
# drawn here because the sheet is a system drawing; on the plot the bullet stands 150 m from
# everything else on this sheet, in its own bunded area (D-032). It is drawn in its own corner of
# the frame, away from the sterile side, for the same reason.
t104 = equipment(sheet, "PressureVessel", "T-104", shape=VESSEL, at=(60, 200), scale=(1.3, 0.55),
                 nozzles=[Nozzle("N9", (13, 0), 50), Nozzle("P1", (-8, -5)),
                          Nozzle("L1", (8, -5))],
                 label_at=(60, 216))

p103a = pump("P-103A", 125.5, 172, 100, 100, label_at=(125.5, 188))
p103b = pump("P-103B", 154, 184, 100, 100, label_at=(170, 192))
p101a = pump("P-101A", 226, 172, 200, 150, label_at=(236, 162))
p101b = pump("P-101B", 252, 184, 200, 150, label_at=(268, 192))
p102a = pump("P-102A", 356, 180, 100, 100, label_at=(338, 188))
p102b = pump("P-102B", 386, 188, 100, 100, label_at=(386, 202))


# ---------------------------------------------------------------- headers
def header(number, dn, fluid, y, tees, left_note, right_note=None, reverse=False):
    """A utility header across the sheet. The connector texts are kept short so they can sit
    next to the connector, which is where a reader looks for them."""
    ends = [offpage("in", at=(LEFT, y), note=left_note, note_at=(32, y - 4)),
            offpage("out", at=(RIGHT, y), note=right_note,
                    note_at=(390, y - 4) if right_note else None)]
    if reverse:
        ends = [offpage("in", at=(RIGHT, y), note=right_note, note_at=(390, y - 4)),
                offpage("out", at=(LEFT, y), note=left_note, note_at=(32, y - 4))]
    ordered = sorted(tees, key=lambda t: -t.at[0] if reverse else t.at[0])
    line(sheet, number, dn=dn, fluid=fluid, route=[ends[0], *ordered, ends[1]])


t_chs = tee("CHS_E102", at=(324, Y_CHS), branch="down", branch_dn=100)
t_chr = tee("CHR_E102", at=(276, Y_CHR), branch="down", branch_dn=100)
t_ss_x101 = tee("SS_X101", at=(296, Y_SS), branch="down", branch_dn=50)
t_pw_v103 = tee("PW_V103", at=(148, Y_PW), branch="down", branch_dn=50)
t_pw_v101 = tee("PW_V101", at=(224, Y_PW), branch="down", branch_dn=50)

header("150-CHS-1093", 150, "CHS", Y_CHS, [t_chs], "Utilities", "To P-03/05")
header("150-CHR-1094", 150, "CHR", Y_CHR, [t_chr], "Utilities", "From P-03/05", reverse=True)
header("50-SS-1091", 50, "SS", Y_SS, [t_ss_x101], "Utilities", "Area 200")
header("80-PW-1092", 80, "PW", Y_PW, [t_pw_v103, t_pw_v101], "Utilities", "Area 200")

# ---------------------------------------------------------------- raw material transfer
# One suction manifold: only one source is lined up at a time (note 4).
m1 = tee("MAN_T101B", at=(72, Y_MAN), branch="up", branch_dn=100)
m2 = tee("MAN_V103", at=(112, Y_MAN), branch="up", branch_dn=80)
ms = tee("MAN_SPLIT", at=(118, 160), branch="right", branch_dn=100)
line(sheet, "100-GS-1001", dn=100, fluid="GS", route=[
    t101a["N9"], (40, Y_MAN), valve("HV1001", "BallValve", at=(52, Y_MAN), tag="HV-1001"), m1,
    valve("HV1003", "BallValve", at=(96, Y_MAN), tag="HV-1003"), m2, (118, Y_MAN), ms,
    (118, 172), p103a["N1"]])
line(sheet, "100-GS-1002", id="Line_T101B_dn", dn=100, fluid="GS", labels=False, route=[
    t101b["N9"], valve("HV1002", "BallValve", at=(72, 132), tag="HV-1002"), m1.branch])
line(sheet, "80-AS-1003", dn=80, fluid="AS", route=[
    v103["N9"], valve("HV1004", "BallValve", at=(155, 120), tag="HV-1004"), (155, 134),
    (112, 134), m2.branch])
line(sheet, "100-GS-1004", id="Line_P103B_s", dn=100, fluid="GS", labels=False, route=[
    ms.branch, (140, 160), (140, 184), p103b["N1"]])

# The two pumps discharge into one riser; FV-1005 is the weight-controlled charge valve.
md = tee("MAN_DISCH", at=(176, 140), branch="left", branch_dn=100)
line(sheet, "100-GS-1005", dn=100, fluid="GS", route=[
    p103b["N2"], valve("NR1003B", "CheckValve", at=(154, 170), tag="NRV-1003B"), (154, 160),
    (176, 160), md, valve("FV1005", "GlobeValve", at=(176, 126), tag="FV-1005"), (176, 80),
    (196, 80), v101["N1"]])
line(sheet, "100-GS-1006", id="Line_P103A_d", dn=100, fluid="GS", labels=False, route=[
    p103a["N2"], valve("NR1003A", "CheckValve", at=(125.5, 156), tag="NRV-1003A"), (125.5, 140),
    md.branch])

line(sheet, "50-PW-1007", dn=50, fluid="PW", route=[
    t_pw_v101.branch, valve("LV1007", "GlobeValve", at=(224, 70), tag="LV-1007"), (224, 88),
    v101["N3"]])
line(sheet, "50-PW-1008", dn=50, fluid="PW", route=[
    t_pw_v103.branch, valve("HV1008", "BallValve", at=(148, 80), tag="HV-1008"), (148, 95),
    v103["N1"]])

# ---------------------------------------------------------------- the steriliser train
ps = tee("P101_S", at=(206, 160), branch="right", branch_dn=200)
line(sheet, "200-MD-1010", dn=200, fluid="MD", route=[
    v101["N9"], valve("HV1010", "BallValve", at=(206, 132), tag="HV-1010"), ps, (206, 184),
    valve("HV1011", "BallValve", at=(230, 184), tag="HV-1011"), p101b["N1"]])
line(sheet, "200-MD-1011", id="Line_P101A_s", dn=200, fluid="MD", labels=False, route=[
    ps.branch, (218.5, 160), p101a["N1"]])

pd = tee("P101_D", at=(246, 140), branch="down", branch_dn=150)
md_to_e101 = line(sheet, "150-MD-1012", dn=150, fluid="MD", route=[
    p101b["N2"], valve("NR1011B", "CheckValve", at=(252, 168), tag="NRV-1011B"), (252, 140), pd,
    (240, 140), valve("FV1012", "GlobeValve", at=(240, 122), tag="FV-1012"), (240, 106),
    e101["N1"]])
line(sheet, "150-MD-1013", id="Line_P101A_d", dn=150, fluid="MD", labels=False, route=[
    p101a["N2"], valve("NR1011A", "CheckValve", at=(226, 156), tag="NRV-1011A"), (226, 146),
    pd.branch])

line(sheet, "150-MD-1014", dn=150, fluid="MD", route=[
    e101["N2"], (249, 88), (280, 88), (280, 76), x101["N1"]])
line(sheet, "50-SS-1015", dn=50, fluid="SS", route=[
    t_ss_x101.branch, valve("HV1015", "BallValve", at=(296, 48), tag="HV-1015"),
    valve("TV1015", "GlobeValve", at=(296, 60), tag="TV-1015"), x101["S1"]])

# Out of the holding tube the medium is sterile: back through the regenerator, then the cooler.
line(sheet, "150-SM-1016", dn=150, fluid="SM", route=[
    x101["N2"], (314, 76), (314, 94), e101["N3"]])
line(sheet, "150-SM-1017", dn=150, fluid="SM", route=[
    e101["N4"], (266, 106), (266, 144), e102["N1"]])

div = tee("DIVERT", at=(314, 156), branch="down", branch_dn=100)
sm_cold = line(sheet, "150-SM-1018", dn=150, fluid="SM", route=[
    e102["N2"], div, (332, 156), (332, 110), v102["N1"]])
line(sheet, "100-SM-1019", dn=100, fluid="SM", route=[
    div.branch, (314, 218), valve("TV1019", "GlobeValve", at=(340, 218), tag="TV-1019"),
    offpage("out", at=(RIGHT, 218), note="To drain", note_at=(392, 214))])

line(sheet, "100-CHS-1020", dn=100, fluid="CHS", route=[
    t_chs.branch, valve("TV1020", "GlobeValve", at=(324, 120), tag="TV-1020"), (324, 144),
    e102["N3"]])
line(sheet, "100-CHR-1021", dn=100, fluid="CHR", route=[
    e102["N4"], (276, 156), t_chr.branch])

# ------------------------------------------------- sterile medium to the fermenters (P-07/P-08)
vs = tee("P102_S", at=(372, 146), branch="left", branch_dn=100)
line(sheet, "100-SM-1022", dn=100, fluid="SM", route=[
    v102["N9"], valve("HV1022", "BallValve", at=(372, 134), tag="HV-1022"), vs,
    valve("HV1023", "BallValve", at=(372, 174), tag="HV-1023"), (372, 188), p102b["N1"]])
line(sheet, "100-SM-1023", id="Line_P102A_s", dn=100, fluid="SM", labels=False, route=[
    vs.branch, (348.5, 146), p102a["N1"]])

vd = tee("P102_D", at=(386, 160), branch="left", branch_dn=100)
sm_out = line(sheet, "100-SM-1024", dn=100, fluid="SM", route=[
    p102b["N2"], valve("NR1022B", "CheckValve", at=(386, 172), tag="NRV-1022B"), vd, (386, 152),
    offpage("out", at=(RIGHT, 152), note="To 07/08", note_at=(392, 148))])
line(sheet, "100-SM-1025", id="Line_P102A_d", dn=100, fluid="SM", labels=False, route=[
    p102a["N2"], (356, 160), valve("NR1022A", "CheckValve", at=(368, 160), tag="NRV-1022A"),
    vd.branch])

# ---------------------------------------------------------------- feeds that only pass through
# The oil and the precursor go to their dosing pumps on P-09 and reach the fermenters from
# there; the ammonia needs no pump and goes straight to the seed train and the fermenters.
line(sheet, "50-OL-1030", dn=50, fluid="OL", route=[
    t102["N9"], valve("HV1030", "BallValve", at=(104, 118), tag="HV-1030"), (104, 226),
    offpage("out", at=(RIGHT, 226), note="To P-09", note_at=(392, 222))])
line(sheet, "25-PA-1031", dn=25, fluid="PA", route=[
    t103["N9"], valve("HV1031", "BallValve", at=(132, 116), tag="HV-1031"), (132, 234),
    offpage("out", at=(RIGHT, 234), note="To P-09", note_at=(392, 230))])
line(sheet, "50-NH-1032", dn=50, fluid="NH", route=[
    t104["N9"], (73, 210), valve("HV1032", "BallValve", at=(86, 210), tag="HV-1032"),
    valve("NR1032", "CheckValve", at=(100, 210), tag="NRV-1032"),
    offpage("out", at=(RIGHT, 210), note="To 07/08", note_at=(392, 206))])

# ---------------------------------------------------------------- vents
# Every tank vent is an open end at its own riser: the carbon bed on T-103 and the sterile filter
# on V-102 are stated in note 5, not drawn, because neither is a system connection.
for n, item in enumerate((t101a, t101b, t102, t103, v103)):
    x = item["V1"].xy[0]
    line(sheet, f"80-VT-10{60 + n}", dn=80, fluid="VT", labels=False,
         route=[item["V1"], (x, Y_VENT),
                offpage("out", at=(x, Y_VENT - 4), rotation=90, note="vent atm.",
                        note_at=(x - 1, Y_VENT - 8))])
line(sheet, "100-VT-1065", dn=100, fluid="VT", labels=False, route=[
    v101["V1"], (206, Y_VENT),
    offpage("out", at=(206, Y_VENT - 4), rotation=90, note="vent atm.",
            note_at=(205, Y_VENT - 8))])
line(sheet, "100-VT-1066", dn=100, fluid="VT", labels=False, route=[
    v102["V1"], (384, Y_VENT),
    offpage("out", at=(384, Y_VENT - 4), rotation=90, note="vent atm.",
            note_at=(383, Y_VENT - 8))])

# ---------------------------------------------------------------- instruments
instrument(sheet, "LI-1001", at=(48, Y_LEVEL), sensing=t101a["L1"])
instrument(sheet, "LI-1002", at=(80, Y_LEVEL), sensing=t101b["L1"])
instrument(sheet, "LI-1003", at=(114, Y_LEVEL), sensing=t102["L1"], sensing_points=[(114, 107)])
instrument(sheet, "LI-1004", at=(124, 114), sensing=t103["L1"], sensing_points=[(124, 106)])
instrument(sheet, "LI-1005", at=(165, Y_LEVEL), sensing=v103["L1"], sensing_points=[(165, 105)])
instrument(sheet, "WIC-1006", at=(196, 132), sensing=v101["C1"], signal_to="FV1005",
           signal_points=[(196, 126)])
instrument(sheet, "LIC-1007", at=(244, 102), sensing=v101["N4"], signal_to="LV1007",
           signal_points=[(244, 70)])
instrument(sheet, "FIC-1012", at=(216, 122), sensing=md_to_e101, sensing_at=(240, 122))
instrument(sheet, "PI-1013", at=(216, 136), sensing=md_to_e101, sensing_at=(240, 136))
instrument(sheet, "TIC-1021", at=(306, 104), sensing=x101["T1"], sensing_points=[(301, 104)],
           signal_to="TV1015", signal_points=[(306, 60)], fail_action="FC")
instrument(sheet, "TIC-1020", at=(292, 128), sensing=sm_cold, sensing_at=(332, 128),
           signal_to="TV1020", signal_points=[(292, 120)])
instrument(sheet, "PI-1019", at=(398, 106), sensing=v102["C1"])
instrument(sheet, "LIC-1018", at=(398, 124), sensing=v102["L1"], sensing_points=[(390, 114),
                                                                                 (390, 124)],
           signal_to="HV1022", signal_points=[(398, 134)])
instrument(sheet, "PI-1024", at=(400, 196), sensing=sm_out, sensing_at=(400, 152))
instrument(sheet, "PI-1052", at=(40, 182), sensing=t104["P1"], sensing_points=[(40, 195)])
instrument(sheet, "LI-1053", at=(84, 182), sensing=t104["L1"], sensing_points=[(84, 195)])

# ---------------------------------------------------------------- valve tags
# `valve()` attaches no label of its own, so a tag has to be asked for (OI-19). A valve's tag is
# its PipingComponentNumber; TagName belongs to equipment. The default place is above the valve
# for one on a horizontal line and to its right for one on a vertical; where that lands on a
# line number, a bubble or a symbol, the tag goes to the other side, and the spared pumps'
# check valves keep one place between them.
for valve_id, at in [
        ("HV1001", (52, Y_MAN - 6)), ("HV1003", (96, Y_MAN - 6)),
        ("HV1002", (60, 138)), ("HV1004", (143, 118)),
        ("NR1003B", (166, 176)), ("FV1005", (188, 124)), ("NR1003A", (112, 150)),
        ("LV1007", (236, 68)), ("HV1008", (134, 78)),
        ("HV1010", (218, 130)), ("HV1011", (230, 190)),
        ("NR1011B", (264, 174)), ("FV1012", (252, 120)), ("NR1011A", (214, 150)),
        ("HV1015", (282, 54)), ("TV1015", (310, 58)),
        ("TV1019", (340, 212)), ("TV1020", (312, 118)),
        ("HV1022", (384, 132)), ("HV1023", (356, 186)),
        ("NR1022B", (398, 178)), ("NR1022A", (358, 152)),
        ("HV1030", (90, 116)), ("HV1031", (144, 122)),
        # The ammonia line runs the width of the sheet at y = 210 and the oil drop crosses it
        # at x = 104, so both tags go above the line, between the two.
        ("HV1032", (88, 196)), ("NR1032", (95, 202))]:
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- notes
note(sheet, "1. Sterile boundary: from the hot side of E-101 onwards every connection is a "
            "steam block, two valves with steam fed and condensate bled between them (D-021).",
     at=(16, 248))
note(sheet, "2. TIC-1021 holds the holding tube at its set point on TV-1015. TALL-1021 closes "
            "HV-1022 and opens TV-1019 to drain, so medium below temperature never reaches "
            "V-102 (C&E I-01).", at=(16, 254))
note(sheet, "3. V-101 is charged by weight (WIC-1006), not by level: the recipe is a mass "
            "recipe and the syrup density moves with temperature (D-022).", at=(16, 260))
note(sheet, "4. P-103A/B take suction from T-101A, T-101B and V-103 on one manifold; only one "
            "source is lined up at a time. The syrup legs are heat traced.", at=(16, 266))
note(sheet, "5. T-103 vents through a carbon bed: the acid's odour is the usual complaint "
            "(D-022). V-102 vents through a sterile filter. Neither is drawn.", at=(16, 272))
note(sheet, "6. Clean-in-place supply and return to V-101, V-102 and the steriliser are on "
            "P-06; T-104 is drawn here because the ammonia is stored in this area, and all of "
            "it leaves for pH control on P-07 and P-08. Its relief and toxic envelope are open "
            "(OI-9).", at=(16, 278))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 284))

sheet.save()
for message in sheet.notes:
    print(f"note: {message}", file=sys.stderr)
print(f"wrote {target}")
