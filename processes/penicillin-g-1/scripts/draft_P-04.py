"""P-04 extraction and vacuum evaporation (generated sheet).

    cheme sheet new P-04 --force
    cheme run scripts/draft_P-04.py pid/P-04.xml

Where the penicillin leaves the water. Two centrifugal contactors take it out of 8929 kg/h of
acidified filtrate into about 1143 kg/h of n-butyl acetate, and a falling-film evaporator under
vacuum takes most of the water back off the extract. Both halves are drawn around the fact that
the free acid is unstable: the contact time is seconds, not stages, and the evaporator may not go
above 320 K (D-011, D-012, D-024).

The sheet reads as two bands through the middle and a train along the bottom:

  the aqueous runs left to right at one level -- feed into X-501A, the spent aqueous on into
  X-501B, raffinate out to biological treatment -- and the solvent runs right to left twelve
  millimetres below it, from the make-up and the recovery on P-10 on the right, through X-501B
  into X-501A,
  and out of X-501A as the loaded extract. Countercurrent is the reason the two bands point
  opposite ways, and drawing them as two straight lines is the point: a reviewer can see which
  phase is which without following a single bend;

  the extract then drops to the bottom of the sheet and runs left into E-601, whose vapour goes
  to the condenser E-602 and whose concentrate goes to the crystallisation on P-05. The vacuum
  sets P-504A/B hold 20 kPa(a) on the whole train.

The potassium acetate for the metathesis comes back from T-601 on P-05 and is added to the
extract before the evaporator, which is where process/flowsheet.yaml puts it (step E601).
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-04.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

SEPARATOR = "SEPARATOR_SHAPE"
VESSEL = "VESSEL_WITH_DISHED_HEADS_SHAPE"
CONE = "TANK_CONE_ROOF_SHAPE"
PUMP = "CENTRIFUGAL_PUMP_SHAPE"
LIQUID_RING = "COMPRESSOR_LIQUID_RING_SHAPE"
EVAPORATOR = "THIN_FILM_EVAPORATOR_SHAPE"
EXCHANGER = "SHELL_AND_TUBE_HEAT_EXCHANGER_SHAPE"

LEFT, RIGHT = 14, 406
Y_FS = 30                   # extraction feed suction header, from P-03
Y_FD = 66                   # extraction feed discharge header
Y_SS = 72                   # solvent suction header (recovered from P-10 plus T-501 make-up)
Y_SD = 104                  # solvent discharge header
Y_AQ = 114                  # the aqueous band, left to right
Y_SV = 126                  # the solvent band, right to left
Y_EX = 184                  # the extract into the evaporator
Y_VAP = 170                 # the vapour band, evaporator to condenser to the vacuum sets
Y_CONC = 228                # the concentrate out, to P-05

XA, XB = 140, 230           # the two contactors
SV_X = 270                  # where the solvent drops onto its band


def contactor(tag, x, label_at):
    """A centrifugal contactor, drawn as the catalogue's general separator: the aqueous enters
    and leaves at the upper level and the solvent at the lower one, so that the two bands run
    through both machines without a bend between them."""
    return equipment(sheet, "MechanicalSeparator", tag, shape=SEPARATOR, at=(x, 120), scale=1.2,
                     nozzles=[Nozzle("N1", (-9, -6), 80),       # aqueous in
                              Nozzle("N2", (9, -6), 80),        # aqueous out
                              Nozzle("N3", (9, 6), 50),         # solvent in
                              Nozzle("N4", (-9, 6), 50)],       # solvent out (loaded)
                     label_at=label_at)


def pump(tag, x, y, dn, label_at, cls="CentrifugalPump", shape=PUMP):
    return equipment(sheet, cls, tag, shape=shape, at=(x, y), scale=0.6,
                     nozzles=[Nozzle("N1", (0, -7.5), dn), Nozzle("N2", (0, 7.5), dn)],
                     label_at=label_at)


# ---------------------------------------------------------------- equipment
x501a = contactor("X-501A", XA, (XA, 146))
x501b = contactor("X-501B", XB, (XB, 146))

p501a = pump("P-501A", 60, 48, 80, (40, 48))
p501b = pump("P-501B", 95, 48, 80, (115, 44))

t501 = equipment(sheet, "Tank", "T-501", shape=CONE, at=(350, 50), scale=1.0,
                 nozzles=[Nozzle("N9", (0, 12), 25),            # make-up to the solvent header
                          Nozzle("V1", (-8, -12), 50),          # vent
                          Nozzle("F1", (8, -12), 50),           # road tanker fill
                          Nozzle("L1", (10, 2))],               # level
                 label_at=(320, 50))

p502a = pump("P-502A", 300, 86, 50, (282, 86))
p502b = pump("P-502B", 335, 86, 50, (353, 86))

# The falling-film evaporator and its separator. 320 K at 20 kPa(a) is as warm as the product may
# go, so the vacuum is a product specification, not a convenience (D-012, D-024).
e601 = equipment(sheet, "TubularHeatExchanger", "E-601", shape=EVAPORATOR, at=(72, 196),
                 scale=1.2,
                 nozzles=[Nozzle("N1", (12, -12), 50),          # extract in
                          Nozzle("N9", (12, 8), 80),            # to the separator
                          Nozzle("S1", (-12, -6), 50),          # steam in
                          Nozzle("C1", (0, 15), 50)],           # condensate out
                 label_at=(68, 178))

v601 = equipment(sheet, "PressureVessel", "V-601", shape=VESSEL, at=(142, 198), scale=1.0,
                 nozzles=[Nozzle("N1", (-13, 6), 80),           # from the evaporator
                          Nozzle("V1", (0, -15), 100),          # vapour out
                          Nozzle("N9", (0, 15), 50),            # concentrate out
                          Nozzle("L1", (13, -6))],              # level
                 label_at=(160, 178))

e602 = equipment(sheet, "TubularHeatExchanger", "E-602", shape=EXCHANGER, at=(240, Y_VAP),
                 scale=0.8,
                 nozzles=[Nozzle("N1", (-13, 0), 100), Nozzle("N2", (13, 0), 80),
                          Nozzle("N3", (-7, 6), 80), Nozzle("N4", (7, 6), 80)],
                 label_at=(240, 156))

p504a = pump("P-504A", 310, 196, 80, (296, 186), "RotaryCompressor", LIQUID_RING)
p504b = pump("P-504B", 345, 196, 80, (367, 206), "RotaryCompressor", LIQUID_RING)

# ---------------------------------------------------------------- the aqueous band
t_fs_a = tee("FS_A", at=(60, Y_FS), branch="down", branch_dn=80)
line(sheet, "80-AF-4001", dn=80, fluid="AF", label_at=(72, 22), route=[
    offpage("in", at=(LEFT, Y_FS), note="From P-03", note_at=(32, Y_FS - 4)),
    t_fs_a, (95, Y_FS),
    valve("HV4001", "GlobeValve", at=(95, 36), tag="HV-4001"), p501b["N1"]])
line(sheet, "80-AF-4002", dn=80, fluid="AF", labels=False, route=[
    t_fs_a.branch, valve("HV4002", "GlobeValve", at=(60, 36), tag="HV-4002"), p501a["N1"]])

t_fd_b = tee("FD_B", at=(95, Y_FD), branch="up", branch_dn=80)
feed = line(sheet, "80-AF-4003", dn=80, fluid="AF", label_at=(118, 58), route=[
    p501a["N2"], valve("NR4003", "CheckValve", at=(60, 60), tag="NRV-4003"),
    (60, Y_FD), t_fd_b, (120, Y_FD),
    valve("FV4003", "GlobeValve", at=(120, 100), tag="FV-4003"), (120, Y_AQ), x501a["N1"]])
line(sheet, "80-AF-4004", dn=80, fluid="AF", labels=False, route=[
    p501b["N2"], valve("NR4004", "CheckValve", at=(95, 60), tag="NRV-4004"), t_fd_b.branch])

line(sheet, "80-RA-4005", dn=80, fluid="RA", label_at=(190, 108),
     route=[x501a["N2"], x501b["N1"]])
line(sheet, "80-RA-4006", dn=80, fluid="RA", label_at=(300, 108), route=[
    x501b["N2"],
    offpage("out", at=(RIGHT, Y_AQ), note="To effluent", note_at=(388, Y_AQ - 4))])

# ---------------------------------------------------------------- the solvent band
line(sheet, "50-SV-4007", dn=50, fluid="SV", label_at=(190, 132),
     route=[x501b["N4"], x501a["N3"]])
t_ka = tee("KA_T", at=(100, 150), branch="left", branch_dn=25)
extract = line(sheet, "50-EX-4008", dn=50, fluid="EX", label_at=(112, 132),
               route=[x501a["N4"], (100, Y_SV), t_ka, (100, Y_EX), e601["N1"]])

t_t501 = tee("T501_T", at=(350, Y_SS), branch="up", branch_dn=25)
t_ss_b = tee("SS_B", at=(335, Y_SS), branch="down", branch_dn=50)
line(sheet, "50-SV-4009", dn=50, fluid="SV", label_at=(320, 66), route=[
    offpage("in", at=(RIGHT, Y_SS), note="From P-10", note_at=(386, Y_SS - 4)),
    t_t501, t_ss_b, (300, Y_SS),
    valve("HV4009", "GlobeValve", at=(300, 78), tag="HV-4009"), p502a["N1"]])
line(sheet, "50-SV-4010", dn=50, fluid="SV", labels=False, route=[
    t_ss_b.branch, valve("HV4010", "GlobeValve", at=(335, 78), tag="HV-4010"), p502b["N1"]])
line(sheet, "25-SV-4011", dn=25, fluid="SV", labels=False, route=[
    t501["N9"], valve("HV4011", "GlobeValve", at=(350, 68), tag="HV-4011"), t_t501.branch])

t_sd_a = tee("SD_A", at=(300, Y_SD), branch="up", branch_dn=50)
solvent = line(sheet, "50-SV-4012", dn=50, fluid="SV", label_at=(318, 98), route=[
    p502b["N2"], valve("NR4012", "CheckValve", at=(335, 98), tag="NRV-4012"),
    (335, Y_SD), t_sd_a, (SV_X, Y_SD),
    valve("FV4012", "GlobeValve", at=(SV_X, 118), tag="FV-4012"), (SV_X, Y_SV), x501b["N3"]])
line(sheet, "50-SV-4013", dn=50, fluid="SV", labels=False, route=[
    p502a["N2"], valve("NR4013", "CheckValve", at=(300, 98), tag="NRV-4013"), t_sd_a.branch])

line(sheet, "50-SV-4014", dn=50, fluid="SV", label_at=(378, 20), route=[
    offpage("in", at=(RIGHT, 26), note="From tanker", note_at=(388, 33)),
    (358, 26), valve("HV4014", "GlobeValve", at=(358, 32), tag="HV-4014"), t501["F1"]])
line(sheet, "50-VT-4015", dn=50, fluid="VT", labels=False, route=[
    t501["V1"], (342, 30),
    offpage("out", at=(342, 26), rotation=90, note="vent atm.", note_at=(326, 24))])

line(sheet, "25-KA-4023", dn=25, fluid="KA", label_at=(50, 142), route=[
    offpage("in", at=(LEFT, 150), note="From P-05", note_at=(32, 156)),
    valve("HV4023", "GlobeValve", at=(70, 150), tag="HV-4023"), t_ka.branch])

# ---------------------------------------------------------------- the evaporator train
transfer = line(sheet, "80-EX-4016", dn=80, fluid="EX", label_at=(106, 198),
                route=[e601["N9"], v601["N1"]])
line(sheet, "50-EX-4017", dn=50, fluid="EX", label_at=(158, 221), route=[
    v601["N9"], (142, Y_CONC),
    valve("LV4017", "GlobeValve", at=(175, Y_CONC), tag="LV-4017"), (190, Y_CONC),
    offpage("out", at=(190, 243), rotation=90, note="To P-05", note_at=(206, 237))])

line(sheet, "100-VP-4018", dn=100, fluid="VP", label_at=(180, 164),
     route=[v601["V1"], (142, Y_VAP), e602["N1"]])

t_cd_e = tee("CD_E", at=(282, Y_VAP), branch="down", branch_dn=50)
t_vs_a = tee("VS_A", at=(310, Y_VAP), branch="down", branch_dn=80)
vacuum = line(sheet, "80-VG-4019", dn=80, fluid="VG", label_at=(330, 160), route=[
    e602["N2"], t_cd_e,
    valve("PV4019", "GlobeValve", at=(296, Y_VAP), tag="PV-4019"), t_vs_a, (345, Y_VAP),
    valve("HV4019", "GlobeValve", at=(345, 182), tag="HV-4019"), p504b["N1"]])
line(sheet, "80-VG-4020", dn=80, fluid="VG", labels=False, route=[
    t_vs_a.branch, valve("HV4020", "GlobeValve", at=(310, 182), tag="HV-4020"),
    p504a["N1"]])
condensate = line(sheet, "50-CD-4021", dn=50, fluid="CD", label_at=(296, 222), route=[
    t_cd_e.branch, (282, 238),
    offpage("out", at=(RIGHT, 238), note="To effluent", note_at=(386, 244))])

t_vd_b = tee("VD_B", at=(345, 222), branch="up", branch_dn=80)
line(sheet, "80-VG-4022", dn=80, fluid="VG", label_at=(372, 216), route=[
    p504a["N2"], valve("NR4022", "CheckValve", at=(310, 214), tag="NRV-4022"),
    (310, 222), t_vd_b,
    offpage("out", at=(RIGHT, 222), note="To vent", note_at=(392, 218))])
line(sheet, "80-VG-4024", dn=80, fluid="VG", labels=False, route=[
    p504b["N2"], valve("NR4024", "CheckValve", at=(345, 214), tag="NRV-4024"),
    t_vd_b.branch])

steam = line(sheet, "50-LS-4091", dn=50, fluid="LS", label_at=(26, 182), route=[
    offpage("in", at=(LEFT, 190), note="From P-01", note_at=(26, 194)),
    valve("TV4091", "GlobeValve", at=(40, 190), tag="TV-4091"), e601["S1"]])
line(sheet, "50-CD-4092", dn=50, fluid="CD", labels=False, route=[
    e601["C1"], (72, 222),
    offpage("out", at=(LEFT, 222), note="To P-01", note_at=(32, 218))])

line(sheet, "80-CHS-4093", dn=80, fluid="CHS", label_at=(219, 210), route=[
    offpage("in", at=(233, 249), rotation=90, note="From P-01", note_at=(214, 246)),
    e602["N3"]])
line(sheet, "80-CHR-4094", dn=80, fluid="CHR", label_at=(261, 210), route=[
    e602["N4"],
    offpage("out", at=(247, 243), rotation=90, note="To P-01", note_at=(264, 239))])

# ---------------------------------------------------------------- instruments
# The broth to solvent ratio is the extraction's one design variable: 4:1 is where the sourced
# evidence sits (D-011), and FIC-4003 and FIC-4012 are the two halves of it.
instrument(sheet, "FIC-4003", at=(150, 86), sensing=feed, sensing_at=(120, 86),
           signal_to="FV4003", fail_action="FC")
instrument(sheet, "FIC-4012", at=(240, 90), sensing=solvent, sensing_at=(SV_X, 110),
           sensing_points=[(240, 110)], signal_to="FV4012", fail_action="FC")
instrument(sheet, "LI-4014", at=(380, 52), sensing=t501["L1"])
# The vacuum is a product specification: at 20 kPa(a) the extract boils at 320 K, and above that
# the penicillin degrades faster than the water leaves (D-012, D-024).
instrument(sheet, "PIC-4019", at=(288, 146), sensing=vacuum, sensing_at=(288, Y_VAP),
           signal_to="PV4019", fail_action="FC")
instrument(sheet, "TIC-4091", at=(52, 166), sensing=transfer, sensing_at=(95, 204),
           sensing_points=[(95, 166)], signal_to="TV4091", fail_action="FC")
instrument(sheet, "LIC-4017", at=(175, 192), sensing=v601["L1"],
           signal_to="LV4017", fail_action="FC")
instrument(sheet, "TI-4021", at=(262, 196), sensing=condensate, sensing_at=(282, 196))

# ---------------------------------------------------------------- valve tags
for valve_id, at in [("HV4001", (109, 36)), ("HV4002", (46, 36)),
                     ("NR4003", (46, 60)), ("NR4004", (81, 60)),
                     ("FV4003", (106, 100)),
                     ("HV4009", (286, 78)), ("HV4010", (349, 78)),
                     ("HV4011", (364, 68)),
                     ("NR4012", (349, 92)), ("NR4013", (286, 92)),
                     ("FV4012", (284, 118)),
                     ("HV4014", (372, 32)), ("HV4023", (70, 158)),
                     ("LV4017", (175, 236)),
                     ("PV4019", (304, 160)), ("HV4019", (359, 182)),
                     ("HV4020", (326, 182)),
                     ("NR4022", (294, 214)), ("NR4024", (359, 214)),
                     ("TV4091", (40, 198))]:
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- notes
note(sheet, "1. Two contactors in series, countercurrent: the aqueous runs left to right and the "
            "solvent right to left. 95 % of the penicillin is taken into the solvent over the "
            "two stages, ASSUMED within the sourced evidence (D-011).", at=(16, 252))
note(sheet, "2. Centrifugal contactors, not a column. At pH 2.5 the free acid is stable for "
            "minutes, so the contact time must be seconds; this choice is what makes the "
            "extraction yield a design decision rather than a stage count (D-024, limit L-1).",
     at=(16, 257))
note(sheet, "3. No distribution coefficient is calculated anywhere on this sheet. No benchmarked "
            "property package covers the partition of benzylpenicillin into n-butyl acetate, so "
            "the recovery is specified, not predicted (limit L-1).", at=(16, 262))
note(sheet, "4. The raffinate carries the remaining 5 % of the penicillin and about 0.5 % of the "
            "solvent to biological treatment. The solvent load is a load the effluent plant must "
            "be told about (D-028).", at=(16, 267))
note(sheet, "5. Butyl acetate flashes at about 300 K. T-501, its bund and its vent set the "
            "hazardous area of the solvent yard, and P-502A/B stand in it: canned or magnetic "
            "drive (D-029, layout/zones.yaml).", at=(16, 272))
note(sheet, "6. V-601 lets its concentrate down from 20 kPa(a) to the crystalliser on P-05 "
            "through LV-4017 with no pump. Whether that works is an elevation question the "
            "layout must answer (OI-22).", at=(16, 277))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 282))

sheet.save()
for message in sheet.notes:
    print(message)
