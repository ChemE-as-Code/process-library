"""P-07 seed train (generated sheet).

    cheme sheet new P-07 --force
    cheme run scripts/draft_P-07.py pid/P-07.xml

The three-stage seed escalation, twice over: V-211A/B at 0.25 m3, V-212A/B at 2.5 m3 and
V-213A/B at 25 m3. Two trains run alternately so that a seed is always ready for the next
fermenter to come free; a fermentation cannot wait for one to be grown (D-003).

Every vessel on this sheet does the same five things, which is why it is drawn as one row of six
rather than two rows of three. Each takes sterile medium from P-01 and sterile air from P-02,
breathes out through the common exhaust header to the filters on P-09, holds temperature on
chilled water in its jacket, and hands its contents to the next stage. Drawing it as one row puts
every service on a straight riser or drop at the vessel it serves, with the three headers that
feed the vessel tops above the row and the two that feed its bottom below it, so that a reader
follows one vessel by looking up and down a single column.

What that costs is the crossings: a riser to the top of the stack crosses the headers below its
own, and the transfer between two stages crosses the bottom risers of whatever vessel stands
between them. There are about forty, all of those two kinds, and they are accepted as a group in
checks/checks.yaml. The alternative, two rows of three, needs every service of the lower row
taken past the upper one, which is worse by a factor of about three (D-038 is the same argument
one level up).

What is not drawn, and is stated in the notes instead: the steam-in-place connections at each
vessel and on each transfer line, the sample points, and the seed vessels' manual pH correction.
The first two are local connections rather than systems; the third is a decision (D-042).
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-07.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

JACKETED = "VESSEL_DISHED_ENDS_JACKET_SHAPE"

LEFT, RIGHT = 14, 406
Y_CHR, Y_EXH, Y_SM = 20, 34, 48          # headers that serve the vessel tops
Y_ROW = 120                              # the row of six seed fermenters
Y_SA, Y_CHS = 196, 212                   # headers that serve the vessel bottoms

# Each stage: tag stem, half width and half height of the symbol, the DN of its medium, air,
# jacket and transfer lines, and where its vessel stands. The sizes are the equipment list's
# ASSUMED volumes drawn to scale, so that a reader sees the hundredfold escalation.
STAGES = [
    ("V-211", 0.60, 50, 25, 50, 50),
    ("V-212", 0.85, 80, 50, 80, 80),
    ("V-213", 1.15, 150, 100, 150, 150),
]
COLUMNS = [                 # (stage index, train, x)
    (0, "A", 60), (0, "B", 115),
    (1, "A", 180), (1, "B", 240),
    (2, "A", 315), (2, "B", 375),
]

HW, HH = 13.0, 14.3         # the symbol's half width and half height at scale 1


def seed(stage, train, x):
    """One seed fermenter with every nozzle it needs on the side the header is."""
    stem, scale, dn_m, dn_a, dn_j, dn_t = STAGES[stage]
    w, h = HW * scale, HH * scale
    return equipment(
        # DEXPI has no reactor class; a fermenter designed to 3.5 bar(g) is a pressure vessel,
        # which is what the datasheet and the code case will say too.
        sheet, "PressureVessel", f"{stem}{train}", shape=JACKETED, at=(x, Y_ROW), scale=scale,
        nozzles=[Nozzle("N1", (0, -h), dn_a),                      # exhaust, straight up
                 Nozzle("N2", (-w * 0.6, -h), dn_m),               # medium and inoculum in
                 Nozzle("N4", (w * 0.6, -h), dn_j),                # jacket out, to the return
                 Nozzle("N3", (-w * 0.5, h), dn_a),                # sterile air to the sparger
                 Nozzle("N5", (w * 0.3, h), dn_j),                 # jacket in, from the supply
                 Nozzle("N9", (w, h * 0.5), dn_t),                 # transfer to the next stage
                 Nozzle("T1", (w, -h * 0.3))],                     # temperature, in the broth
        label_at=(x, Y_ROW + h + 22))


vessels = {}
agitators = {}
for stage, train, x in COLUMNS:
    vessels[(stage, train)] = seed(stage, train, x)
    # Each seed vessel is agitated: the agitator is its own tagged item, as M-101 is on P-01,
    # because it is a motor on the electrical list and a HAZOP cause of its own.
    stem, scale = STAGES[stage][0], STAGES[stage][1]
    # The tag goes inside the vessel, just above the impeller: every band outside the symbol is
    # taken by a riser or a transfer, and a tag 30 mm from its agitator reads as the vessel's.
    equipment(sheet, "Agitator", f"M-{stem[2:]}{train}", shape="AGITATOR_SHAPE",
              at=(x, Y_ROW + HH * scale * 0.25), scale=0.55 * scale,
              label_at=(x, Y_ROW - HH * scale * 0.55))


# ---------------------------------------------------------------- headers
def header(number, dn, fluid, y, tees, note_text, *, out_right=False, out_left=False):
    """A header with one live end at a sheet edge and a blind flange at the other, past its
    last consumer. A dead end is a blind flange, never an off-page connector to nowhere."""
    blind = blind_flange(f"BF_{fluid}_{number.rsplit('-', 1)[-1]}",
                         at=(392 if not out_right else 22, y), dn=dn)
    if out_right:
        live = offpage("out", at=(RIGHT, y), note=note_text, note_at=(390, y - 4))
        route = [blind, *sorted(tees, key=lambda t: t.at[0]), live]
    elif out_left:
        live = offpage("out", at=(LEFT, y), note=note_text, note_at=(32, y - 4))
        route = [blind, *sorted(tees, key=lambda t: -t.at[0]), live]
    else:
        live = offpage("in", at=(LEFT, y), note=note_text, note_at=(32, y - 4))
        route = [live, *sorted(tees, key=lambda t: t.at[0]), blind]
    line(sheet, number, dn=dn, fluid=fluid, route=route)


t_exh, t_sm, t_chr, t_sa, t_chs = {}, {}, {}, {}, {}
for stage, train, x in COLUMNS:
    _, scale, dn_m, dn_a, dn_j, _ = STAGES[stage]
    w = HW * scale
    key = (stage, train)
    t_exh[key] = tee(f"EXH_{stage}{train}", at=(x, Y_EXH), branch="down", branch_dn=dn_a)
    t_sm[key] = tee(f"SM_{stage}{train}", at=(x - w * 0.6, Y_SM), branch="down", branch_dn=dn_m)
    t_chr[key] = tee(f"CHR_{stage}{train}", at=(x + w * 0.6, Y_CHR), branch="down",
                     branch_dn=dn_j)
    t_sa[key] = tee(f"SA_{stage}{train}", at=(x - w * 0.5, Y_SA), branch="up", branch_dn=dn_a)
    t_chs[key] = tee(f"CHS_{stage}{train}", at=(x + w * 0.3, Y_CHS), branch="up", branch_dn=dn_j)

order = [(s, t) for s, t, _ in COLUMNS]
header("200-VT-7091", 200, "VT", Y_EXH, [t_exh[k] for k in order], "To P-09", out_right=True)
header("100-SM-7092", 100, "SM", Y_SM, [t_sm[k] for k in order], "From P-01")
header("150-CHR-7093", 150, "CHR", Y_CHR, [t_chr[k] for k in order], "To utilities",
       out_left=True)
header("200-SA-7094", 200, "SA", Y_SA, [t_sa[k] for k in order], "From P-02")
header("150-CHS-7095", 150, "CHS", Y_CHS, [t_chs[k] for k in order], "From utilities")

# The inoculum from the stage before joins the medium branch between its block valve and the
# vessel: a seed vessel is charged through one nozzle, and the block keeps the transfer out of
# the medium header.
t_inoc = {}
for stage, train, x in COLUMNS:
    if stage == 0:
        continue
    _, scale, dn_m, _, _, _ = STAGES[stage]
    t_inoc[(stage, train)] = tee(f"INOC_{stage}{train}", at=(x - HW * scale * 0.6, 90),
                                 branch="left", branch_dn=dn_m)

# ---------------------------------------------------------------- services, vessel by vessel
n = 0
for stage, train, x in COLUMNS:
    stem, scale, dn_m, dn_a, dn_j, dn_t = STAGES[stage]
    w, h = HW * scale, HH * scale
    v = vessels[(stage, train)]
    key = (stage, train)
    n += 1
    tag = f"{700 + n * 10}"
    line(sheet, f"{dn_a}-VT-{tag}1", dn=dn_a, fluid="VT", labels=False,
         route=[v["N1"], t_exh[key].branch])
    # `valve()` attaches no label of its own, so every valve on this sheet is given its tag
    # here (OI-19). A valve's tag is its PipingComponentNumber; TagName belongs to equipment.
    # Each column keeps the same three places: the medium block's tag left of its drop above
    # the vessel, the air block's left of its riser and the jacket valve's right of its own,
    # both in the band between the vessel bottoms and the sterile air header.
    medium = [t_sm[key].branch,
              valve(f"HV{tag}2", "BallValve", at=(x - w * 0.6, 80), tag=f"HV-{tag}2")]
    if key in t_inoc:
        medium.append(t_inoc[key])
    line(sheet, f"{dn_m}-SM-{tag}2", dn=dn_m, fluid="SM", labels=False,
         route=[*medium, v["N2"]])
    label(sheet, f"HV{tag}2", "PipingComponentNumber", at=(x - w * 0.6 - 13, 76))
    line(sheet, f"{dn_a}-SA-{tag}3", dn=dn_a, fluid="SA", labels=False,
         route=[t_sa[key].branch,
                valve(f"HV{tag}3", "BallValve", at=(x - w * 0.5, 188), tag=f"HV-{tag}3"),
                v["N3"]])
    line(sheet, f"{dn_j}-CHS-{tag}4", dn=dn_j, fluid="CHS", labels=False,
         route=[t_chs[key].branch,
                valve(f"TV{tag}4", "GlobeValve", at=(x + w * 0.3, 190), tag=f"TV-{tag}4"),
                v["N5"]])
    label(sheet, f"HV{tag}3", "PipingComponentNumber", at=(x - w * 0.5 - 13, 184))
    label(sheet, f"TV{tag}4", "PipingComponentNumber", at=(x + w * 0.3 + 13, 184))
    line(sheet, f"{dn_j}-CHR-{tag}5", dn=dn_j, fluid="CHR", labels=False,
         route=[v["N4"], t_chr[key].branch])

# ---------------------------------------------------------------- transfers
# Each transfer leaves a vessel low on its right, drops into the band between the row and the
# bottom headers, runs across and climbs into the next stage on its left. The bands are kept
# apart so that two transfers never share a leg.
# The last field is where the transfer valve's tag goes (OI-19). Three of them sit left of the
# riser, level with the vessel they feed; HV-8006's band there is 9 mm wide, between V-213A and
# TIC-7507's measuring line, so its tag goes to the right of its riser instead.
TRANSFERS = [((0, "A"), (1, "A"), 100, 170, 160, (151, 119.8)),
             ((0, "B"), (1, "B"), 148, 156, 220, (211, 119.8)),
             ((1, "A"), (2, "A"), 212, 176, 286, (277, 115.6)),
             ((1, "B"), (2, "B"), 272, 162, 346, (353, 116))]
for (src, dst, x_down, y_band, x_up, lab) in TRANSFERS:
    s_stage, s_train = src
    d_stage, d_train = dst
    stem, scale, _, _, _, dn_t = STAGES[s_stage]
    _, d_scale, _, _, _, _ = STAGES[d_stage]
    d_w, d_h = HW * d_scale, HH * d_scale
    src_v = vessels[src]
    n += 1
    tag = f"{700 + n * 10}"
    line(sheet, f"{dn_t}-SB-{tag}6", dn=dn_t, fluid="SB", route=[
        src_v["N9"], (x_down, Y_ROW + HH * scale * 0.5), (x_down, y_band), (x_up, y_band),
        valve(f"HV{tag}6", "BallValve", at=(x_up, Y_ROW - d_h + 20), tag=f"HV-{tag}6"),
        (x_up, 90), t_inoc[dst].branch])
    label(sheet, f"HV{tag}6", "PipingComponentNumber", at=lab)

# The two third-stage vessels hand their seed to the production fermenters on P-08.
y_out_a = Y_ROW + HH * STAGES[2][1] * 0.5
line(sheet, "150-SB-7096", dn=150, fluid="SB", route=[
    vessels[(2, "A")]["N9"], (336, y_out_a), (336, 144),
    offpage("out", at=(RIGHT, 144), note="To P-08", note_at=(388, 140))])
line(sheet, "150-SB-7097", dn=150, fluid="SB", label_at=(372, 166), route=[
    vessels[(2, "B")]["N9"], (398, y_out_a), (398, 160),
    offpage("out", at=(RIGHT, 160), note="To P-08", note_at=(388, 156))])

# ---------------------------------------------------------------- instruments
# One temperature controller per vessel on its own chilled water valve: the seed stages are
# where a batch is lost to an hour at the wrong temperature, and nothing else on this sheet is
# controlled (D-042).
n = 0
for stage, train, x in COLUMNS:
    _, scale, _, _, _, _ = STAGES[stage]
    w, h = HW * scale, HH * scale
    n += 1
    tag = f"{700 + n * 10}"
    instrument(sheet, f"TIC-{tag}7", at=(x + w * 0.3 + 20, 190),
               sensing=vessels[(stage, train)]["T1"],
               sensing_points=[(x + w * 0.3 + 20, Y_ROW - h * 0.3)],
               signal_to=f"TV{tag}4", fail_action="FO")

# ---------------------------------------------------------------- notes
note(sheet, "1. Two trains, A and B, run alternately: a fermenter that comes free must find a "
            "seed ready, and a seed cannot be hurried (D-003).", at=(16, 248))
note(sheet, "2. Every vessel, every transfer line and every branch inside the sterile boundary "
            "is steam sterilised in place from the clean steam header on P-02, by the same "
            "arrangement as its note 4. The connections are local and are not drawn.",
     at=(16, 254))
note(sheet, "3. The seed stages hold temperature and nothing else: pH is corrected by hand "
            "between stages and dissolved oxygen is held by the air rate, which is set for the "
            "stage and not controlled (D-042).", at=(16, 260))
note(sheet, "4. Sample points at each vessel and on each transfer line are not drawn. A seed "
            "is released to the next stage on its own sample, which is a laboratory decision, "
            "not an instrument.", at=(16, 266))
note(sheet, "5. The exhaust header runs to the sterile filters F-201A/B on P-09: the seed "
            "stages add about 3 % to the exhaust those filters already take (D-041).",
     at=(16, 272))
note(sheet, "6. The vessels are drawn to scale with each other, a hundredfold from V-211 to "
            "V-213; the symbols are not drawn to the scale of the sheet.", at=(16, 278))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 284))

sheet.save()
for message in sheet.notes:
    print(message)
