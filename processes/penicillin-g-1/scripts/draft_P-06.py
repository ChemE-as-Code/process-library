"""P-06 clean-in-place (generated sheet).

    cheme sheet new P-06 --force
    cheme run scripts/draft_P-06.py pid/P-06.xml

The set that cleans the rest of the plant. Two tanks hold the cleaning solutions -- 2 wt% caustic
in T-105 and 1 wt% nitric acid in T-106 -- and the skid X-102 circulates them hot through
whichever vessel or line is being cleaned, then returns them to the tank they came from. Per
production batch it puts 24.25 m3 of caustic and the same of acid through the plant and uses
72.75 m3 of rinse water (process/recipe.yaml); over 267 batches a year that is 143 t of sodium
hydroxide and 70 t of nitric acid, which is why the two tanks are here and not a drum each.

It was drawn out of P-01 (D-036): the clean-in-place set serves five sheets, and drawn on P-01 it
buried the medium train.

The sheet reads left to right: the tanks on the left with their vents, concentrate fills and
levels; X-102 in the middle with everything that crosses its boundary on a face of its own --
caustic left, acid below, water and steam above, the supply and return headers right; and the
battery limits at the edges. The supply and return headers are the only lines that leave this
sheet for the process: everything else is a utility or a delivery.

The two solutions never share a line, a tank, a vent or a bund. Mixing 2 wt% caustic with 1 wt%
nitric acid is an exotherm and a HAZOP node (D-030), and the only place on the plant where they
can meet is inside the skid, which is the one thing a reviewer should look at here.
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-06.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

CONE = "TANK_CONE_ROOF_SHAPE"
SKID = "HEAT_EXCHANGER_SHAPE"

LEFT, RIGHT = 14, 406
Y_PW = 24                   # rinse and make-up water, in from P-01 along the top
Y_LS = 60                   # LP steam to the skid heater
Y_CS = 138                  # caustic supply, T-105 to the skid
Y_CI = 138                  # cleaning solution supply header, out to the five process sheets
Y_CR = 162                  # cleaning solution return header, back in
Y_EF = 162                  # the drain, out to effluent
Y_CSR = 82                  # caustic return and make-up, skid to T-105
Y_CAR = 202                 # acid return and make-up, skid to T-106
Y_CA = 240                  # acid supply, T-106 to the skid
Y_CD = 200                  # skid condensate, out to P-01

SW = 24                     # half the skid symbol at scale 3.2


def tank(tag, x, y, label_at):
    """Both cleaning tanks are the same 30 m3 vessel with the same five connections: out to the
    skid at the bottom, back from the skid on the shell, vent up, concentrate fill from the road
    tanker on the other shell, level. They are filled and made up through the return line -- the
    skid's water valve does it -- which is why neither has a water line of its own (note 2)."""
    return equipment(sheet, "Tank", tag, shape=CONE, at=(x, y), scale=1.2,
                     nozzles=[Nozzle("N9", (0, 15), 100),       # to the skid
                              Nozzle("N1", (12, -8), 100),      # back from the skid
                              Nozzle("V1", (-8, -15), 50),      # vent
                              Nozzle("F1", (-12, 6), 50),       # road tanker fill, concentrate
                              Nozzle("L1", (12, 6))],           # level
                     label_at=label_at)


# ---------------------------------------------------------------- equipment
t105 = tank("T-105", 70, 90, (90, 112))
t106 = tank("T-106", 70, 210, (70, 182))

# The catalogue has no package or skid symbol, as it has no conveyor (OI-20). X-102 is drawn as
# the general heat exchanger that is its heater, at a size that lets each of its nine connections
# have its own face; the pumps, valves and instruments inside the package are not drawn, and the
# equipment list buys it as one item (D-046, D-050, D-055).
x102 = equipment(sheet, "ProcessEquipment", "X-102", shape=SKID, at=(250, 150), scale=3.2,
                 nozzles=[Nozzle("N1", (-SW, -12), 100),        # caustic in
                          Nozzle("D1", (-SW, 12), 100),         # drain out, to effluent
                          Nozzle("N4", (SW, -12), 150),         # cleaning solution supply out
                          Nozzle("N5", (SW, 12), 150),          # cleaning solution return in
                          Nozzle("R1", (-16, -SW), 100),        # caustic return and make-up out
                          Nozzle("N3", (0, -SW), 100),          # water in
                          Nozzle("S1", (16, -SW), 50),          # LP steam in
                          Nozzle("R2", (-16, SW), 100),         # acid return and make-up out
                          Nozzle("N2", (0, SW), 100),           # acid in
                          Nozzle("C1", (16, SW), 50)],          # condensate out
                 label_at=(212, 150))

# ---------------------------------------------------------------- the caustic loop
line(sheet, "100-CS-6001", dn=100, fluid="CS", label_at=(150, 132), route=[
    t105["N9"], valve("HV6001", "GlobeValve", at=(70, 120), tag="HV-6001"),
    (70, Y_CS), x102["N1"]])
line(sheet, "100-CS-6002", dn=100, fluid="CS", label_at=(160, 76), route=[
    x102["R1"], (236 - 2, Y_CSR), t105["N1"]])

# ---------------------------------------------------------------- the acid loop
line(sheet, "100-CA-6003", dn=100, fluid="CA", label_at=(160, 234), route=[
    t106["N9"], valve("HV6003", "GlobeValve", at=(70, 234), tag="HV-6003"),
    (70, Y_CA), (250, Y_CA), x102["N2"]])
line(sheet, "100-CA-6004", dn=100, fluid="CA", label_at=(160, 196), route=[
    x102["R2"], (234, Y_CAR), t106["N1"]])

# ---------------------------------------------------------------- the headers to the plant
supply = line(sheet, "150-CI-6005", dn=150, fluid="CI", label_at=(300, 132), route=[
    x102["N4"],
    offpage("out", at=(RIGHT, Y_CI), note="To CIP users", note_at=(386, 134))])
ret = line(sheet, "150-CR-6006", dn=150, fluid="CR", label_at=(300, 170), route=[
    offpage("in", at=(RIGHT, Y_CR), note="From CIP users", note_at=(384, 158)),
    x102["N5"]])

# ---------------------------------------------------------------- water, drain and deliveries
line(sheet, "100-PW-6007", dn=100, fluid="PW", label_at=(320, 18), route=[
    offpage("in", at=(RIGHT, Y_PW), note="From P-01", note_at=(386, 20)),
    (250, Y_PW), x102["N3"]])
line(sheet, "100-EF-6008", dn=100, fluid="EF", label_at=(150, 156), route=[
    x102["D1"], valve("HV6008", "GlobeValve", at=(190, Y_EF), tag="HV-6008"),
    offpage("out", at=(LEFT, Y_EF), note="To effluent", note_at=(33, 158))])

line(sheet, "50-CS-6009", dn=50, fluid="CS", labels=False, route=[
    offpage("in", at=(LEFT, 96), note="From tanker", note_at=(33, 92)),
    valve("HV6009", "GlobeValve", at=(44, 96), tag="HV-6009"), t105["F1"]])
line(sheet, "50-CA-6010", dn=50, fluid="CA", labels=False, route=[
    offpage("in", at=(LEFT, 216), note="From tanker", note_at=(33, 212)),
    valve("HV6010", "GlobeValve", at=(44, 216), tag="HV-6010"), t106["F1"]])

line(sheet, "50-VT-6011", dn=50, fluid="VT", labels=False, route=[
    t105["V1"], (62, 66),
    offpage("out", at=(LEFT, 66), note="vent atm.", note_at=(31, 62))])
line(sheet, "50-VT-6012", dn=50, fluid="VT", labels=False, route=[
    t106["V1"], (62, 186),
    offpage("out", at=(LEFT, 186), note="vent atm.", note_at=(31, 182))])

# ---------------------------------------------------------------- the heater's utilities
line(sheet, "50-LS-6091", dn=50, fluid="LS", label_at=(330, 54), route=[
    offpage("in", at=(RIGHT, Y_LS), note="From P-01", note_at=(386, 56)),
    (266, Y_LS), valve("TV6091", "GlobeValve", at=(266, 100), tag="TV-6091"), x102["S1"]])
line(sheet, "50-CD-6092", dn=50, fluid="CD", label_at=(330, 194), route=[
    x102["C1"], (266, Y_CD),
    offpage("out", at=(RIGHT, Y_CD), note="To P-01", note_at=(388, 196))])

# ---------------------------------------------------------------- instruments
instrument(sheet, "LI-6001", at=(110, 96), sensing=t105["L1"])
instrument(sheet, "LI-6002", at=(110, 216), sensing=t106["L1"])
# 353 K is what makes 2 wt% caustic clean anything (T-105). It is the set's one control loop.
instrument(sheet, "TIC-6091", at=(292, 100), sensing=supply, sensing_at=(310, Y_CI),
           sensing_points=[(310, 100)], signal_to="TV6091", fail_action="FC")
instrument(sheet, "FI-6005", at=(330, 116), sensing=supply, sensing_at=(330, Y_CI))
instrument(sheet, "AI-6006", at=(330, 184), sensing=ret, sensing_at=(330, Y_CR))

# ---------------------------------------------------------------- valve tags
for valve_id, at in [("HV6001", (84, 120)), ("HV6003", (84, 234)),
                     ("HV6008", (190, 150)), ("HV6009", (44, 88)),
                     ("HV6010", (44, 224)), ("TV6091", (277, 108))]:
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- notes
note(sheet, "1. The caustic and the acid never share a line, a tank, a vent or a bund. The only "
            "place on the plant where they can meet is inside X-102, and that is a HAZOP node "
            "(D-030).", at=(16, 252))
note(sheet, "2. Neither tank has a water line of its own: both are filled and made up through "
            "their return lines, by the skid's water valve. The dilution to 2 wt% and 1 wt% is "
            "ASSUMED to be done that way and is not sized (D-055).", at=(16, 257))
note(sheet, "3. The supply and return headers are the only lines that leave this sheet for the "
            "process. They serve P-01, P-03, P-07, P-08 and P-09; which vessel is on the loop "
            "is a sequence, not a drawing (control/sequences.yaml, OI-16).", at=(16, 262))
note(sheet, "4. 353 K is what makes 2 wt% caustic clean anything, and TIC-6091 holding it is "
            "this set's one control loop. AI-6006 on the return is how the sequence knows "
            "whether it is returning caustic, acid or rinse water.", at=(16, 267))
note(sheet, "5. The spent solution returns to the tank it came from and is reused until it is "
            "dumped; only the rinses and the dumps go to effluent on 100-EF-6008. How often a "
            "charge is dumped is not decided here and is a load on the effluent plant (D-028).",
     at=(16, 272))
note(sheet, "6. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 277))

sheet.save()
for message in sheet.notes:
    print(message)
