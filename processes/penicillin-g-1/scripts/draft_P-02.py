"""P-02 process air (generated sheet).

    cheme sheet new P-02 --force
    cheme run scripts/draft_P-02.py pid/P-02.xml

The air plant: the intake filter F-200, the three oil-free compressors K-201A/B/C (two running,
one spare), the aftercooler E-202 on cooling water, the receiver and condensate separator V-202,
and the two sterile filters F-202A/B at 100 % each, from which the sterile air header leaves for
the seed train on P-07 and the production fermenters on P-08.

This sheet carries the whole fermentation. A fermentation cannot be restarted: losing the air for
more than a few minutes loses every batch in progress, which is why there are three machines for
a two-machine duty and two filters for a one-filter duty, and why nothing on the sterile side has
a single block valve between it and the fermenters (D-026).

Sizes come from the flowsheet, not from a guess at a velocity: 66 480 normal m3/h is about
20 m3/s at the filtered suction, which is a DN 1200 intake at 20 m/s; 9.1 m3/s at the compressors'
discharge, a DN 700 header at 25 m/s; and 6.1 m3/s cooled to 303 K, a DN 600 sterile air header.
The branch to each machine is DN 800 on suction and DN 500 on discharge because each passes half
the flow.

How the frame is used: the three utility headers (cooling water supply, cooling water return,
clean steam) run across the top; the air train runs left to right at two levels, suction above the
machines and discharge below them, so that no air line crosses another; the sterile side is in the
right-hand third, where the only things above the filters are their own steam drops. The
compressors are packaged machines: their internal stages, intercoolers, lube and seal systems and
their anti-surge control are the vendor's scope and are not drawn (note 1). What is drawn is what
the plant owns -- the suction and discharge blocks, the check valves, the common blow-off and the
relief.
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-02.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

VESSEL = "VESSEL_WITH_DISHED_HEADS_SHAPE"
FILTER = "GAS_FILTER_SHAPE"
COMPRESSOR = "CENTRIFUGAL_COMPRESSOR_SHAPE"
EXCHANGER = "SHELL_AND_TUBE_HEAT_EXCHANGER_SHAPE"

LEFT, RIGHT = 14, 406
Y_CWS, Y_CWR, Y_SS = 16, 26, 36                  # utility headers across the top
Y_SUCT = 70                                      # the compressors' suction header
Y_MACH = 110                                     # centre line of the three machines
Y_DISCH = 150                                    # the common discharge header
Y_FILT = 80                                      # the sterile filters' inlet header
Y_SA = 190                                       # the sterile air header out
Y_DRAIN = 226                                    # the condensate drain along the bottom


def header(number, dn, fluid, y, tees, left_note, right_note, reverse=False):
    """A utility header across the sheet, as on P-01: short connector texts, placed by the
    builder beside the longest leg."""
    ends = [offpage("in", at=(LEFT, y), note=left_note, note_at=(32, y - 4)),
            offpage("out", at=(RIGHT, y), note=right_note, note_at=(390, y - 4))]
    if reverse:
        ends = [offpage("in", at=(RIGHT, y), note=right_note, note_at=(390, y - 4)),
                offpage("out", at=(LEFT, y), note=left_note, note_at=(32, y - 4))]
    ordered = sorted(tees, key=lambda t: -t.at[0] if reverse else t.at[0])
    line(sheet, number, dn=dn, fluid=fluid, route=[ends[0], *ordered, ends[1]])


def machine(tag, x, label_at):
    """A compressor package: suction on top, discharge below, so the two headers never meet."""
    return equipment(sheet, "CentrifugalCompressor", tag, shape=COMPRESSOR, at=(x, Y_MACH),
                     scale=0.8,
                     nozzles=[Nozzle("N1", (0, -11), 800), Nozzle("N2", (0, 11), 500)],
                     label_at=label_at)


def sterile_filter(tag, x, label_at, tap_side):
    """A sterile filter: air down through it, its differential tap on the side the bubble is."""
    return equipment(sheet, "Filter", tag, shape=FILTER, at=(x, 130), scale=0.9,
                     nozzles=[Nozzle("N1", (0, -14), 600), Nozzle("N2", (0, 14), 600),
                              Nozzle("D1", (12 * tap_side, 0))],
                     label_at=label_at)


# ---------------------------------------------------------------- equipment
f200 = equipment(sheet, "Filter", "F-200", shape=FILTER, at=(40, Y_SUCT), scale=1.0,
                 nozzles=[Nozzle("N1", (-10, 0), 1200), Nozzle("N2", (10, 0), 1200),
                          Nozzle("D1", (0, -10))],
                 label_at=(40, 88))

# The tags sit to the left of their machines, not under them: the branch leaves downwards and
# the blow-off and relief risers stand in the gaps between the machines.
k201a = machine("K-201A", 70, (48, 100))
k201b = machine("K-201B", 125, (103, 100))
k201c = machine("K-201C", 180, (158, 100))

# The aftercooler: the cooling water comes down to both of its water nozzles from the headers
# above, so the air side stays a straight run from the discharge header into the receiver.
e202 = equipment(sheet, "TubularHeatExchanger", "E-202", shape=EXCHANGER, at=(249, Y_DISCH),
                 scale=1.0, nozzles=[Nozzle("N1", (-16, 0), 700), Nozzle("N2", (16, 0), 600),
                                     Nozzle("N3", (-9, -8), 250), Nozzle("N4", (9, -8), 250)],
                 label_at=(249, 170))

v202 = equipment(sheet, "PressureVessel", "V-202", shape=VESSEL, at=(290, Y_DISCH),
                 scale=(0.9, 1.1),
                 nozzles=[Nozzle("N1", (-12, 0), 600), Nozzle("N2", (0, -16), 600),
                          Nozzle("N3", (0, 16), 50), Nozzle("L1", (12, 4))],
                 label_at=(272, 126))

f202a = sterile_filter("F-202A", 320, (340, 150), +1)
f202b = sterile_filter("F-202B", 370, (392, 150), +1)

# ---------------------------------------------------------------- utility headers
t_cws = tee("CWS_E202", at=(240, Y_CWS), branch="down", branch_dn=250)
t_cwr = tee("CWR_E202", at=(258, Y_CWR), branch="down", branch_dn=250)
t_ss_a = tee("SS_F202A", at=(296, Y_SS), branch="down", branch_dn=80)
t_ss_b = tee("SS_F202B", at=(392, Y_SS), branch="down", branch_dn=80)

header("300-CWS-2091", 300, "CWS", Y_CWS, [t_cws], "Utilities", "To P-04")
header("300-CWR-2092", 300, "CWR", Y_CWR, [t_cwr], "Utilities", "From P-04", reverse=True)
header("80-SS-2093", 80, "SS", Y_SS, [t_ss_a, t_ss_b], "Utilities", "To P-07/08")

# ---------------------------------------------------------------- suction
# The header ends in a blind flange past the last machine rather than in one of them, so that
# every branch is the same DN 800 as the nozzle it feeds and no reducer hides in the header.
t_sa = tee("SUCT_K201A", at=(70, Y_SUCT), branch="down", branch_dn=800)
t_sb = tee("SUCT_K201B", at=(125, Y_SUCT), branch="down", branch_dn=800)
t_sc = tee("SUCT_K201C", at=(180, Y_SUCT), branch="down", branch_dn=800)

line(sheet, "1200-AR-2001", dn=1200, fluid="AR", route=[
    offpage("in", at=(LEFT, Y_SUCT), note="Atmosphere", note_at=(20, Y_SUCT + 8)), f200["N1"]])
line(sheet, "1200-AR-2002", dn=1200, fluid="AR", route=[
    f200["N2"], t_sa, t_sb, t_sc, blind_flange("SUCT_END", at=(196, Y_SUCT), dn=1200)])
line(sheet, "800-AR-2003", dn=800, fluid="AR", route=[
    t_sa.branch, valve("HV2021", "ButterflyValve", at=(70, 84), tag="HV-2021"), k201a["N1"]])
line(sheet, "800-AR-2004", dn=800, fluid="AR", route=[
    t_sb.branch, valve("HV2022", "ButterflyValve", at=(125, 84), tag="HV-2022"), k201b["N1"]])
line(sheet, "800-AR-2005", dn=800, fluid="AR", route=[
    t_sc.branch, valve("HV2023", "ButterflyValve", at=(180, 84), tag="HV-2023"), k201c["N1"]])

# ---------------------------------------------------------------- discharge
# Each machine has its own check valve: with two running and one idle, the idle machine's
# discharge is held shut by the header's own pressure, not by an operator remembering a valve.
t_da = tee("DISCH_K201A", at=(70, Y_DISCH), branch="up", branch_dn=500)
t_db = tee("DISCH_K201B", at=(125, Y_DISCH), branch="up", branch_dn=500)
t_dc = tee("DISCH_K201C", at=(180, Y_DISCH), branch="up", branch_dn=500)
t_bo = tee("BLOWOFF", at=(88, Y_DISCH), branch="up", branch_dn=400)
t_psv = tee("PSV_2028", at=(218, Y_DISCH), branch="up", branch_dn=200)

# The header's own number goes below it: the band above is where the check valves' tags sit,
# and three identical trains want their tags in one place.
disch = line(sheet, "700-AR-2006", dn=700, fluid="AR", label_at=(175, 158), route=[
    blind_flange("DISCH_END", at=(56, Y_DISCH), dn=700),
    t_da, t_bo, t_db, t_dc, t_psv, e202["N1"]])
line(sheet, "500-AR-2007", dn=500, fluid="AR", route=[
    k201a["N2"], valve("NR2024", "SwingCheckValve", at=(70, 136), tag="NRV-2024"), t_da.branch])
line(sheet, "500-AR-2008", dn=500, fluid="AR", route=[
    k201b["N2"], valve("NR2025", "SwingCheckValve", at=(125, 136), tag="NRV-2025"), t_db.branch])
line(sheet, "500-AR-2009", dn=500, fluid="AR", route=[
    k201c["N2"], valve("NR2026", "SwingCheckValve", at=(180, 136), tag="NRV-2026"), t_dc.branch])

# The blow-off: a hand valve for start-up and for venting the header before a machine is opened.
# It is not surge protection -- that is inside each package (note 1).
line(sheet, "400-AR-2010", dn=400, fluid="AR", labels=False, route=[
    t_bo.branch, valve("HV2027", "ButterflyValve", at=(88, 138), tag="HV-2027", dn=400),
    valve("SIL2027", "Silencer", at=(88, 126), tag="SIL-2027"),
    offpage("out", at=(88, 116), rotation=90, note="vent atm.", note_at=(87, 112))])

# The relief: one device on the common discharge, which is where a blocked outlet shows first.
# Whether V-202 and the filter housings need their own is for the relief study (OI-13).
line(sheet, "200-AR-2011", dn=200, fluid="AR", labels=False, route=[
    t_psv.branch,
    valve("PSV2028", "SpringLoadedGlobeSafetyValve", at=(218, 136), tag="PSV-2028"),
    offpage("out", at=(218, 124), rotation=90, note="vent atm.", note_at=(217, 120))])

# ---------------------------------------------------------------- cooling and separation
line(sheet, "250-CWS-2012", dn=250, fluid="CWS", route=[
    t_cws.branch, valve("TV2004", "GlobeValve", at=(240, 60), tag="TV-2004", dn=250),
    e202["N3"]])
line(sheet, "250-CWR-2013", dn=250, fluid="CWR", route=[e202["N4"], t_cwr.branch])

air_cold = line(sheet, "600-AR-2014", dn=600, fluid="AR", route=[e202["N2"], v202["N1"]])

# ---------------------------------------------------------------- sterile filters
t_fa = tee("FILT_F202A", at=(320, Y_FILT), branch="down", branch_dn=600)
t_sip_a = tee("SIP_F202A", at=(320, 110), branch="left", branch_dn=80)
t_sip_b = tee("SIP_F202B", at=(370, 110), branch="right", branch_dn=80)

line(sheet, "600-AR-2015", dn=600, fluid="AR", route=[
    v202["N2"], (290, Y_FILT), t_fa, (370, Y_FILT),
    valve("HV2030", "ButterflyValve", at=(370, 96), tag="HV-2030"), t_sip_b, f202b["N1"]])
line(sheet, "600-AR-2016", dn=600, fluid="AR", route=[
    t_fa.branch, valve("HV2029", "ButterflyValve", at=(320, 96), tag="HV-2029"),
    t_sip_a, f202a["N1"]])

# Steam in place: the steam enters each housing through its own air nozzle, downstream of the air
# block, which is the only way a cartridge filter is sterilised without being taken apart (D-026).
line(sheet, "80-SS-2017", dn=80, fluid="SS", route=[
    t_ss_a.branch, valve("HV2031", "GlobeValve", at=(296, 60), tag="HV-2031"), (296, 110),
    t_sip_a.branch])
line(sheet, "80-SS-2018", dn=80, fluid="SS", route=[
    t_ss_b.branch, valve("HV2032", "GlobeValve", at=(392, 60), tag="HV-2032"), (392, 110),
    t_sip_b.branch])

# ---------------------------------------------------------------- sterile air out
t_out = tee("SA_F202A", at=(370, 170), branch="left", branch_dn=600)

sa_out = line(sheet, "600-SA-2019", dn=600, fluid="SA", route=[
    f202b["N2"], t_out, (370, Y_SA),
    offpage("out", at=(RIGHT, Y_SA), note="To 07/08", note_at=(392, Y_SA - 4))])
line(sheet, "600-SA-2020", dn=600, fluid="SA", route=[f202a["N2"], (320, 170), t_out.branch])

# ---------------------------------------------------------------- condensate
line(sheet, "50-CD-2021", dn=50, fluid="CD", route=[
    v202["N3"], valve("HV2033", "BallValve", at=(290, 186), tag="HV-2033"), (290, Y_DRAIN),
    valve("ST2034", "SteamTrap", at=(312, Y_DRAIN), tag="ST-2034"),
    offpage("out", at=(RIGHT, Y_DRAIN), note="To drain", note_at=(392, Y_DRAIN - 4))])

# ---------------------------------------------------------------- instruments
instrument(sheet, "PDI-2001", at=(40, 48), sensing=f200["D1"])
instrument(sheet, "PI-2002", at=(100, 168), sensing=disch, sensing_at=(100, Y_DISCH))
instrument(sheet, "TI-2003", at=(155, 168), sensing=disch, sensing_at=(155, Y_DISCH))
# TIC-2004 sits in the empty quarter above the discharge header: its measuring line reaches the
# cooled air under the aftercooler and its signal rises to TV-2004 without crossing either.
instrument(sheet, "TIC-2004", at=(206, 100), sensing=air_cold, sensing_at=(272, Y_DISCH),
           sensing_points=[(272, 160), (206, 160)],
           signal_to="TV2004", signal_points=[(206, 60)], fail_action="FO")
instrument(sheet, "LSH-2005", at=(306, 186), sensing=v202["L1"], sensing_points=[(306, 154)])
instrument(sheet, "PDI-2006", at=(340, 130), sensing=f202a["D1"])
instrument(sheet, "PDI-2007", at=(394, 130), sensing=f202b["D1"])
instrument(sheet, "FI-2008", at=(380, 206), sensing=sa_out, sensing_at=(380, Y_SA))
instrument(sheet, "PI-2009", at=(398, 206), sensing=sa_out, sensing_at=(398, Y_SA))

# ---------------------------------------------------------------- valve tags
# `valve()` attaches no label of its own, so a tag has to be asked for (OI-19). The default
# place is 12 mm to the right of the valve and 4 mm above it; where that lands on a line
# number, a bubble or the frame, the tag goes to the other side.
for valve_id, at in [("HV2021", (82, 80)), ("HV2022", (137, 80)), ("HV2023", (192, 80)),
                     # The three check valves below their own symbol, not beside it: the
                     # blow-off header to HV-2027 runs through the band to the right of them.
                     ("NR2024", (58, 141)), ("NR2025", (113, 141)), ("NR2026", (168, 141)),
                     ("HV2027", (100, 140)), ("SIL2027", (100, 124)),
                     ("TV2004", (252, 56)),
                     ("HV2029", (332, 92)), ("HV2030", (382, 92)),
                     ("HV2031", (308, 56)), ("HV2032", (378, 56)),
                     # Left of the drain, clear of LSH-2005's bubble and measuring line.
                     ("HV2033", (278, 182)), ("ST2034", (312, Y_DRAIN - 8))]:
    # A valve's tag is its PipingComponentNumber; TagName belongs to equipment.
    label(sheet, valve_id, "PipingComponentNumber", at=at)
# A safety valve carries its tag in PositionNumber, not PipingComponentNumber.
label(sheet, "PSV2028", "PositionNumber", at=(230, 132))

# ---------------------------------------------------------------- notes
note(sheet, "1. K-201A/B/C are packaged machines. Their stages, intercoolers, lube and seal "
            "systems and anti-surge control are the vendor's scope and are not drawn. HV-2027 "
            "is a start-up and venting blow-off, not surge protection (OI-13).", at=(16, 248))
note(sheet, "2. Two machines run and one is spare. A fermentation cannot be restarted, so the "
            "spare is what the third machine is for, not turndown (D-008).", at=(16, 254))
note(sheet, "3. F-202A/B are 100 % each: one is steamed and integrity tested while the other "
            "runs. The air may not stop for the change (D-026).", at=(16, 260))
note(sheet, "4. Steam in place: HV-2029 or HV-2030 is shut and HV-2031 or HV-2032 opened, so "
            "the steam enters the housing through the air nozzle. Condensate leaves at the "
            "housing drain, which is not a system connection and is not drawn.", at=(16, 266))
note(sheet, "5. V-202 keeps the aftercooler's condensate out of the filters, which must stay "
            "dry to hold their rating. LSH-2005 alarms a trap that has stopped.", at=(16, 272))
note(sheet, "6. PSV-2028 is sized on blocked outlet at the compressors. Whether V-202 and the "
            "filter housings need their own devices is for the relief study (OI-13).",
     at=(16, 278))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 284))

sheet.save()
for message in sheet.notes:
    print(message)
