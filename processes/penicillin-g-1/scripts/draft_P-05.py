"""P-05 crystallisation and drying (generated sheet).

    cheme sheet new P-05 --force
    cheme run scripts/draft_P-05.py pid/P-05.xml

Where the penicillin becomes a solid. The concentrated extract comes down from the evaporator on
P-04 already carrying its potassium acetate, methanol is added as the antisolvent, and the salt
crystallises at 291 K in R-601. One machine then does the rest: S-601 filters, washes and dries
the cake in the same vessel, so the product is never exposed between steps, and V-603 holds a
shift of it for packing.

The sheet reads as a row of four machines through the middle, with the two solvent tanks and
their pumps in the top corners:

  T-601 and P-603A/B in the top left make up the potassium acetate and send it to P-04, where
  process/flowsheet.yaml puts the metathesis donor (step E601). It is drawn here and used there,
  which is the one thing on this sheet a reviewer has to be told;

  T-602 and P-602A/B in the top right are the methanol: about 12 kg/h of make-up joined by the
  recovered methanol coming back from P-10. The discharge header feeds the crystalliser and
  branches once, to the cake wash on S-601;

  R-601, S-601, D-601 and V-603 run left to right along the middle of the sheet, with the slurry
  pumps below the crystalliser and the vacuum set above the receiver. The mother liquor and the
  condensed solvent leave together on the right, to the recovery columns on P-10.

Nothing on this sheet is inerted. The drawing is honest about that (note 6, OI-25).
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-05.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

JACKETED = "VESSEL_DISHED_ENDS_JACKET_SHAPE"
FILTER = "LIQUID_FILTER_SHAPE"
CONE = "TANK_CONE_ROOF_SHAPE"
SILO = "SILO_SHAPE"
PUMP = "CENTRIFUGAL_PUMP_SHAPE"
DOSING_PUMP = "RECIPROCATING_PUMP_SHAPE"
LIQUID_RING = "COMPRESSOR_LIQUID_RING_SHAPE"
AGITATOR = "AGITATOR_SHAPE"

LEFT, RIGHT = 14, 406
Y_EX = 16                   # the concentrated extract, in from P-04 along the top
Y_MS = 66                   # methanol suction header (recovered from P-10 plus T-602 make-up)
Y_MD = 100                  # methanol discharge header
Y_KS = 86                   # potassium acetate suction header
Y_KD = 116                  # potassium acetate discharge header, out to P-04
Y_VAP = 112                 # the dryer vapour, right to the vacuum set
Y_CHR = 140                 # chilled water return from the crystalliser jacket
Y_LS = 142                  # LP steam to the dryer jacket
Y_CHS = 158                 # chilled water supply to the crystalliser jacket
Y_ML = 165                  # filtrate into D-601, mother liquor out to P-10
Y_SS = 182                  # slurry pump suction header
Y_SD = 215                  # slurry pump discharge header

X_RIS = 240                 # the slurry riser up to the filter-dryer
X_CD = 228                  # the dryer jacket condensate down to the bottom edge

RW, RH = 13.0, 14.3         # crystalliser nozzle reach (P-08's jacketed vessel)
FW, FH = 10.5, 17.5         # filter-dryer nozzle reach at scale 1.4
DW = 10.5                   # vacuum set nozzle reach at scale 1.4


def pump(tag, x, y, dn, label_at, cls="CentrifugalPump", shape=PUMP):
    """Suction from the header above, discharge to the header below (P-03, P-04, P-09)."""
    return equipment(sheet, cls, tag, shape=shape, at=(x, y), scale=0.6,
                     nozzles=[Nozzle("N1", (0, -7.5), dn), Nozzle("N2", (0, 7.5), dn)],
                     label_at=label_at)


# ---------------------------------------------------------------- equipment
# The potassium acetate: made up here, dosed on P-04. 40 wt% solution, about seven days of it.
t601 = equipment(sheet, "Tank", "T-601", shape=CONE, at=(50, 60), scale=1.0,
                 nozzles=[Nozzle("N9", (0, 12), 25),            # to the dosing pumps
                          Nozzle("V1", (-8, -12), 50),          # vent
                          Nozzle("F1", (8, -12), 50),           # road tanker fill
                          Nozzle("L1", (10, 2))],               # level
                 label_at=(23, 60))

p603a = pump("P-603A", 90, 100, 25, (72, 100), "ReciprocatingPump", DOSING_PUMP)
p603b = pump("P-603B", 125, 100, 25, (143, 100), "ReciprocatingPump", DOSING_PUMP)

# The methanol. Flammable and toxic by every route: the tank, its bund and its vent are a
# hazardous area and a HAZOP node of their own (D-029, D-030).
t602 = equipment(sheet, "Tank", "T-602", shape=CONE, at=(350, 46), scale=1.0,
                 nozzles=[Nozzle("N9", (0, 12), 25),            # make-up to the methanol header
                          Nozzle("V1", (-8, -12), 50),          # vent
                          Nozzle("F1", (8, -12), 50),           # road tanker fill
                          Nozzle("L1", (10, 2))],               # level
                 label_at=(320, 46))

p602a = pump("P-602A", 300, 80, 50, (282, 80))
p602b = pump("P-602B", 335, 80, 50, (353, 80))

# The crystalliser. Draft-tube agitated, jacketed on chilled water, 291 K: the habit and the size
# distribution are not designed here and decide whether the filter-dryer works at all (limit L-15,
# limit L-17).
r601 = equipment(sheet, "PressureVessel", "R-601", shape=JACKETED, at=(170, 150),
                 nozzles=[Nozzle("N1", (-8, -RH), 50),          # concentrated extract from P-04
                          Nozzle("N2", (0, -RH), 50),           # methanol, fresh and recovered
                          Nozzle("J2", (-RW, -10), 80),         # jacket out, chilled water return
                          Nozzle("J1", (-RW, 8), 80),           # jacket in, chilled water supply
                          Nozzle("L1", (RW, -6)),               # level
                          Nozzle("N9", (0, RH), 80)],           # slurry to the filter-dryer
                 label_at=(188, 152))
# The agitator's tag goes inside the vessel; every band outside the symbol is taken by a line
# (D-045: the agitators were missing from the equipment list until the sheets were drawn).
equipment(sheet, "Agitator", "M-601", shape=AGITATOR, at=(170, 150 + RH * 0.25), scale=0.55,
          label_at=(170, 150 - RH * 0.55))

# The filter-dryer: filtration, wash and vacuum drying in one vessel, so the product is never
# exposed between steps. The catalogue has no filter-dryer symbol; this is the general liquid
# filter, and the machine is named by its tag and the equipment list (as P-03's drum filters).
s601 = equipment(sheet, "Filter", "S-601", shape=FILTER, at=(255, 150), scale=1.4,
                 nozzles=[Nozzle("N1", (-7, -FH), 80),          # slurry in
                          Nozzle("W1", (0, -FH), 25),           # methanol cake wash
                          Nozzle("V1", (7, -FH), 100),          # vapour to the vacuum set
                          Nozzle("T1", (FW, -13)),              # product temperature
                          Nozzle("J1", (FW, -8), 50),           # jacket in, LP steam
                          Nozzle("F1", (FW, 15), 50),           # filtrate to the receiver
                          Nozzle("J2", (-FW, 4), 50),           # jacket out, condensate
                          Nozzle("N9", (0, FH), 100)],          # dried product out
                 label_at=(277, 174))
equipment(sheet, "Agitator", "M-602", shape=AGITATOR, at=(255, 150 + FH * 0.25), scale=0.5,
          label_at=(255, 150 - FH * 0.55))

# Condenser, receiver and vacuum pump as one vendor package: a liquid-ring set is a rotary
# machine, and there is no vacuum-package class in DEXPI, so the equipment list types it
# ProcessEquipment and the symbol is the liquid-ring one (D-046, D-050).
d601 = equipment(sheet, "ProcessEquipment", "D-601", shape=LIQUID_RING, at=(345, 165), scale=1.4,
                 nozzles=[Nozzle("N1", (0, -DW), 100),          # vapour in
                          Nozzle("N2", (-DW, 0), 50),           # filtrate in
                          Nozzle("N9", (DW, -7), 50),           # liquor and solvent out, to P-10
                          Nozzle("C1", (DW, 7), 50),            # chilled water in
                          Nozzle("C2", (0, DW), 50)],           # chilled water out
                 label_at=(328, 181))

# A shift of product. Benzylpenicillin dust is a potent sensitiser: the packing room is segregated
# and held under negative pressure (D-030, a HAZOP node).
v603 = equipment(sheet, "Silo", "V-603", shape=SILO, at=(300, 205), scale=0.8,
                 nozzles=[Nozzle("N1", (0, -12), 100),          # dried product in
                          Nozzle("N9", (0, 12), 100)],          # to packing
                 label_at=(321, 205))

p601a = pump("P-601A", 180, 196, 80, (162, 196))
p601b = pump("P-601B", 210, 196, 80, (196, 196))


# ---------------------------------------------------------------- the extract in, the crystalliser
line(sheet, "50-EX-5001", dn=50, fluid="EX", label_at=(100, 19), route=[
    offpage("in", at=(LEFT, Y_EX), note="From P-04", note_at=(33, 12)),
    (170 - 8, Y_EX), r601["N1"]])

# ---------------------------------------------------------------- the potassium acetate
line(sheet, "50-KA-5023", dn=50, fluid="KA", labels=False, route=[
    offpage("in", at=(58, 22), rotation=90, note="From tanker", note_at=(74, 24)),
    valve("HV5023", "GlobeValve", at=(58, 42), tag="HV-5023"), t601["F1"]])
line(sheet, "50-VT-5024", dn=50, fluid="VT", labels=False, route=[
    t601["V1"], (42, 26),
    offpage("out", at=(42, 22), rotation=90, note="vent atm.", note_at=(26, 24))])

t_ks_a = tee("KS_A", at=(90, Y_KS), branch="down", branch_dn=25)
line(sheet, "25-KA-5019", dn=25, fluid="KA", label_at=(70, 80), route=[
    t601["N9"], valve("HV5019", "GlobeValve", at=(50, 79), tag="HV-5019"),
    (50, Y_KS), t_ks_a, (125, Y_KS),
    valve("HV5020", "GlobeValve", at=(125, 92), tag="HV-5020"), p603b["N1"]])
line(sheet, "25-KA-5020", dn=25, fluid="KA", labels=False, route=[
    t_ks_a.branch, valve("HV5021", "GlobeValve", at=(90, 92), tag="HV-5021"), p603a["N1"]])

t_kd_a = tee("KD_A", at=(90, Y_KD), branch="up", branch_dn=25)
line(sheet, "25-KA-5021", dn=25, fluid="KA", label_at=(60, 110), route=[
    p603b["N2"], valve("NR5021", "CheckValve", at=(125, 110), tag="NRV-5021"),
    (125, Y_KD), t_kd_a,
    offpage("out", at=(LEFT, Y_KD), note="To P-04", note_at=(33, 112))])
line(sheet, "25-KA-5022", dn=25, fluid="KA", labels=False, route=[
    t_kd_a.branch, valve("NR5022", "CheckValve", at=(90, 110), tag="NRV-5022"), p603a["N2"]])

# ---------------------------------------------------------------- the methanol
line(sheet, "50-ME-5008", dn=50, fluid="ME", label_at=(378, 16), route=[
    offpage("in", at=(RIGHT, 22), note="From tanker", note_at=(388, 29)),
    (358, 22), valve("HV5008", "GlobeValve", at=(358, 28), tag="HV-5008"), t602["F1"]])
line(sheet, "50-VT-5009", dn=50, fluid="VT", labels=False, route=[
    t602["V1"], (342, 26),
    offpage("out", at=(342, 22), rotation=90, note="vent atm.", note_at=(326, 20))])

t_t602 = tee("T602_T", at=(350, Y_MS), branch="up", branch_dn=25)
t_ms_b = tee("MS_B", at=(335, Y_MS), branch="down", branch_dn=50)
line(sheet, "50-ME-5002", dn=50, fluid="ME", label_at=(320, 60), route=[
    offpage("in", at=(RIGHT, Y_MS), note="From P-10", note_at=(386, Y_MS - 4)),
    t_t602, t_ms_b, (300, Y_MS),
    valve("HV5002", "GlobeValve", at=(300, 72), tag="HV-5002"), p602a["N1"]])
line(sheet, "50-ME-5003", dn=50, fluid="ME", labels=False, route=[
    t_ms_b.branch, valve("HV5003", "GlobeValve", at=(335, 72), tag="HV-5003"), p602b["N1"]])
line(sheet, "25-ME-5004", dn=25, fluid="ME", labels=False, route=[
    t602["N9"], valve("HV5004", "GlobeValve", at=(350, 62), tag="HV-5004"), t_t602.branch])

t_md_a = tee("MD_A", at=(300, Y_MD), branch="up", branch_dn=50)
t_wash = tee("WASH", at=(255, Y_MD), branch="down", branch_dn=25)
methanol = line(sheet, "50-ME-5005", dn=50, fluid="ME", label_at=(318, 94), route=[
    p602b["N2"], valve("NR5005", "CheckValve", at=(335, 94), tag="NRV-5005"),
    (335, Y_MD), t_md_a, valve("FV5005", "GlobeValve", at=(280, Y_MD), tag="FV-5005"),
    t_wash, (170, Y_MD), r601["N2"]])
line(sheet, "50-ME-5006", dn=50, fluid="ME", labels=False, route=[
    p602a["N2"], valve("NR5006", "CheckValve", at=(300, 94), tag="NRV-5006"), t_md_a.branch])
line(sheet, "25-ME-5007", dn=25, fluid="ME", label_at=(240, 112), route=[
    t_wash.branch, valve("HV5007", "GlobeValve", at=(255, 120), tag="HV-5007"), s601["W1"]])

# ---------------------------------------------------------------- the slurry to the filter-dryer
t_ss_a = tee("SS_A", at=(180, Y_SS), branch="down", branch_dn=80)
slurry = line(sheet, "80-SL-5010", dn=80, fluid="SL", label_at=(195, 170), route=[
    r601["N9"], (170, Y_SS), t_ss_a, (210, Y_SS),
    valve("HV5010", "GlobeValve", at=(210, 188), tag="HV-5010"), p601b["N1"]])
line(sheet, "80-SL-5011", dn=80, fluid="SL", labels=False, route=[
    t_ss_a.branch, valve("HV5011", "GlobeValve", at=(180, 188), tag="HV-5011"), p601a["N1"]])

t_sd = tee("SD", at=(210, Y_SD), branch="up", branch_dn=80)
line(sheet, "80-SL-5012", dn=80, fluid="SL", label_at=(195, 221), route=[
    p601a["N2"], valve("NR5012", "CheckValve", at=(180, 209), tag="NRV-5012"),
    (180, Y_SD), t_sd, (X_RIS, Y_SD), (X_RIS, 128), (248, 128), s601["N1"]])
line(sheet, "80-SL-5013", dn=80, fluid="SL", labels=False, route=[
    p601b["N2"], valve("NR5013", "CheckValve", at=(210, 209), tag="NRV-5013"), t_sd.branch])

# ---------------------------------------------------------------- the vacuum set and the liquor
vapour = line(sheet, "100-VG-5014", dn=100, fluid="VG", label_at=(290, 106), route=[
    s601["V1"], (262, Y_VAP), (345, Y_VAP), d601["N1"]])
line(sheet, "50-ML-5015", dn=50, fluid="ML", label_at=(315, 171),
     route=[s601["F1"], d601["N2"]])
line(sheet, "50-ML-5016", dn=50, fluid="ML", label_at=(370, 150), route=[
    d601["N9"],
    offpage("out", at=(RIGHT, 158), note="To P-10", note_at=(390, 154))])

# ---------------------------------------------------------------- the product out
line(sheet, "100-PS-5017", dn=100, fluid="PS", label_at=(280, 184),
     route=[s601["N9"], (255, 190), v603["N1"]])
line(sheet, "100-PS-5018", dn=100, fluid="PS", label_at=(286, 228), route=[
    v603["N9"], valve("HV5018", "GlobeValve", at=(300, 230), tag="HV-5018"),
    offpage("out", at=(300, 243), rotation=90, note="To packing", note_at=(318, 237))])

# ---------------------------------------------------------------- the utilities
line(sheet, "80-CHS-5091", dn=80, fluid="CHS", label_at=(60, 152), route=[
    offpage("in", at=(LEFT, Y_CHS), note="From P-01", note_at=(32, 154)),
    valve("TV5091", "GlobeValve", at=(130, Y_CHS), tag="TV-5091"), r601["J1"]])
line(sheet, "80-CHR-5092", dn=80, fluid="CHR", label_at=(60, 134), route=[
    r601["J2"],
    offpage("out", at=(LEFT, Y_CHR), note="To P-01", note_at=(32, 136))])

line(sheet, "50-LS-5093", dn=50, fluid="LS", label_at=(330, 136), route=[
    offpage("in", at=(RIGHT, Y_LS), note="From P-01", note_at=(386, 138)),
    valve("TV5093", "GlobeValve", at=(300, Y_LS), tag="TV-5093"), s601["J1"]])
line(sheet, "50-CD-5094", dn=50, fluid="CD", label_at=(212, 240), route=[
    s601["J2"], (X_CD, 154),
    offpage("out", at=(X_CD, 243), rotation=90, note="To P-01", note_at=(244, 237))])

line(sheet, "50-CHS-5095", dn=50, fluid="CHS", label_at=(380, 178), route=[
    offpage("in", at=(RIGHT, 172), note="From P-01", note_at=(386, 168)),
    d601["C1"]])
line(sheet, "50-CHR-5096", dn=50, fluid="CHR", label_at=(330, 220), route=[
    d601["C2"],
    offpage("out", at=(345, 243), rotation=90, note="To P-01", note_at=(361, 237))])

# ---------------------------------------------------------------- instruments
# 291 K is the crystallisation temperature and the only lever on the crystal size this sheet has.
instrument(sheet, "TIC-5091", at=(105, 176), sensing=slurry, sensing_at=(170, 176),
           signal_to="TV5091", fail_action="FO")
instrument(sheet, "LI-5002", at=(205, 144), sensing=r601["L1"])
instrument(sheet, "FIC-5005", at=(265, 86), sensing=methanol, sensing_at=(265, Y_MD),
           signal_to="FV5005", fail_action="FC")
instrument(sheet, "LI-5003", at=(380, 48), sensing=t602["L1"])
instrument(sheet, "LI-5004", at=(80, 62), sensing=t601["L1"])
# 318 K is a product specification, not a convenience: above it the salt degrades faster than the
# solvent leaves (D-012, equipment list S-601).
instrument(sheet, "TIC-5093", at=(300, 126), sensing=s601["T1"], signal_to="TV5093",
           fail_action="FC")
instrument(sheet, "PI-5006", at=(330, 122), sensing=vapour, sensing_at=(330, Y_VAP))

# ---------------------------------------------------------------- valve tags
for valve_id, at in [("HV5023", (72, 42)), ("HV5019", (36, 79)),
                     ("HV5021", (76, 92)), ("HV5020", (139, 92)),
                     ("NR5022", (76, 110)), ("NR5021", (139, 110)),
                     ("HV5008", (372, 28)), ("HV5004", (364, 62)),
                     ("HV5002", (286, 72)), ("HV5003", (349, 72)),
                     ("NR5006", (292, 88)), ("NR5005", (349, 88)),
                     ("FV5005", (280, 108)), ("HV5007", (269, 120)),
                     ("HV5011", (166, 188)), ("HV5010", (196, 188)),
                     ("NR5012", (168, 205)), ("NR5013", (196, 209)),
                     ("TV5091", (130, 148)), ("TV5093", (300, 152)),
                     ("HV5018", (286, 236))]:
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- notes
note(sheet, "1. The potassium acetate is made up in T-601 here and dosed into the extract on "
            "P-04, where the metathesis is drawn (process/flowsheet.yaml, step E601). Nothing "
            "from T-601 enters R-601 on this sheet.", at=(16, 252))
note(sheet, "2. The methanol is the antisolvent. About 12 kg/h of make-up from T-602 joins the "
            "recovered methanol coming back from P-10; P-602A/B feed the crystalliser and, "
            "through one branch, the cake wash on S-601.", at=(16, 257))
note(sheet, "3. S-601 filters, washes and dries in the same vessel, so the product is never "
            "exposed between steps. There is no centrifuge and no separate dryer, and the "
            "drying time is not sized (limit L-17).", at=(16, 262))
note(sheet, "4. Dried at 318 K under vacuum. That is a product specification, not a "
            "convenience: the salt is heat labile, and the residual butyl acetate and methanol "
            "the cake may keep are set by ICH Q3C, not by a source (D-012).", at=(16, 267))
note(sheet, "5. The crystal habit and size distribution are NOT designed here (limit L-15, "
            "limit L-17). They decide whether the filter-dryer works at all and are the first "
            "thing a laboratory campaign has to settle.", at=(16, 272))
note(sheet, "6. No inert gas and no vent collection is drawn. R-601, S-601 and V-603 all hold "
            "methanol-wetted solids and vapour, and the tanks vent to atmosphere through their "
            "flame arresters only. The gap is OI-25, and a HAZOP node.", at=(16, 277))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 282))

sheet.save()
for message in sheet.notes:
    print(message)
