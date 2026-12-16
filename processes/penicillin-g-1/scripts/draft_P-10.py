"""P-10 solvent recovery (generated sheet).

    cheme sheet new P-10 --force
    cheme run scripts/draft_P-10.py pid/P-10.xml

The two columns that keep the extraction and the crystallisation affordable. The mother liquor
from the filter-dryer on P-05 -- 1427 kg/h, 41 mol% methanol and 53 mol% butyl acetate -- is
split here: about 241 kg/h of methanol goes back to the crystalliser, about 1103 kg/h of butyl
acetate back to the contactors, and 83 kg/h of acetic acid, potassium acetate, water and the last
of the penicillin leave as the purge, which is the loop's only way out for the metathesis
by-product (D-028).

The methanol column runs FIRST and the butyl acetate column second, although their tags read the
other way (D-056). Methanol boils at 338 K, below everything else on the sheet, so it has to come
off first; the heavies then collect in the bottom of the second column, which is where the purge
belongs and where the flowsheet's own purge composition puts it. C-702 is therefore the first
column a reader meets and C-701 the second.

Both columns are placeholders. No benchmarked property package of core covers butyl acetate,
methanol and water with their azeotropes (limit L-1), so nothing on this sheet is calculated from
thermodynamics: 20 and 18 theoretical stages, a reflux ratio of 2 and the 98 % and 95 % recoveries
are all ASSUMED (D-013, limit L-11), and every DN is sized from an ASSUMED velocity.

The sheet reads left to right in two mirrored trains: column, condenser and reflux drum above it,
two pumps under the drum, reboiler at the bottom on the far side. The products leave outwards --
the methanol down to P-05, the butyl acetate right into T-701 and on to P-04 -- and the purge
leaves the bottom edge.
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-10.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

COLUMN = "COLUMN_SHAPE"                             # 20 x 50 mm at scale 1.0
STHX = "SHELL_AND_TUBE_HEAT_EXCHANGER_SHAPE"        # 35 x 14 mm at scale 1.0
DRUM = "VESSEL_WITH_DISHED_HEADS_SHAPE"             # 20 x 25 mm at scale 1.0
CONE = "TANK_CONE_ROOF_SHAPE"
PUMP = "CENTRIFUGAL_PUMP_SHAPE"

LEFT, RIGHT = 14, 406
TOP_E, BOT_E = 22, 243      # where an off-page connector sits on the top and bottom edges

Y_OVH = 38                  # the two overhead vapour lines, column top to condenser
Y_SUC = 88                  # both reflux pump suction headers
Y_DIS = 114                 # both reflux pump discharge headers
Y_RFX = 100                 # the two reflux lines back into the column tops
Y_BOT = 143                 # the bottoms draws: C-702 to C-701, and C-701 to the purge
Y_RIS = 125                 # the two reboiler risers back into the columns
Y_RBL = 170                 # the two reboiler downcomers
Y_STM = 235                 # the steam jogs that carry the two temperature control valves
Y_PRD = 205                 # the methanol product's jog, where its flow valve sits

CW, CH = 10.0, 25.0         # column nozzle reach at scale 1.0
XW, XH = 17.5, 7.0          # exchanger nozzle reach at scale 1.0
VW, VH = 8.0, 10.0          # reflux drum nozzle reach at scale 0.8
TW, TH = 12.0, 15.0         # surge tank nozzle reach at scale 1.2


def column(tag, x, riser_dn, bottoms_dn, draw_dn, feed_dy, label_at):
    """Both columns have the same seven connections: vapour off the top, reflux back in high on
    the near side, the feed and the reboiler's riser on the far side, the bottoms down to the
    reboiler, the bottoms draw out to the next stage, and a level. The feed sits above the riser
    on C-702, which takes it from the left edge, and below it on C-701, which takes it across the
    sheet from C-702 and would otherwise have to cross its own riser to reach the nozzle.

    There is no thermowell nozzle: both bottoms temperatures are read on the line down to the
    reboiler, which is the vessel's own liquid and leaves the crowded bottom head alone."""
    return equipment(sheet, "ProcessColumn", tag, shape=COLUMN, at=(x, 118), scale=1.0,
                     nozzles=[Nozzle("V1", (0, -CH), 150),       # overhead vapour
                              Nozzle("R1", (CW, -18), 50),       # reflux in
                              Nozzle("F1", (-CW, feed_dy), 50),  # feed in
                              Nozzle("N2", (-CW, 7), riser_dn),  # reboiler riser in
                              Nozzle("L1", (CW, 12)),            # bottoms level
                              Nozzle("B1", (0, CH), bottoms_dn),  # to the reboiler
                              Nozzle("B2", (CW, CH), draw_dn)],  # the bottoms draw out
                     label_at=label_at)


def condenser(tag, x, cw_dn, label_at):
    """Vapour in on the far side, condensate down to the drum, cooling water in from the top edge
    and out to it: the water keeps to one pair of faces so the vapour never crosses it."""
    return equipment(sheet, "TubularHeatExchanger", tag, shape=STHX, at=(x, Y_OVH), scale=1.0,
                     nozzles=[Nozzle("S1", (-XW, 0), 150),       # vapour in
                              Nozzle("S2", (0, XH), 50),         # condensate out, to the drum
                              Nozzle("T1", (0, -XH), cw_dn),     # cooling water in
                              Nozzle("T2", (XW, 0), cw_dn)],     # cooling water out
                     label_at=label_at)


def reboiler(tag, x, bottoms_dn, riser_dn, steam_dn, label_at):
    """A thermosiphon: the liquid comes in from the column side, the two-phase mixture leaves
    upwards, and the steam and its condensate are on the bottom face -- the steam on the outer
    side of the two, so the condensate's drop never crosses the steam's jog."""
    return equipment(sheet, "TubularHeatExchanger", tag, shape=STHX, at=(x, Y_RBL), scale=1.0,
                     nozzles=[Nozzle("S1", (XW, 0), bottoms_dn),   # bottoms in, from the column
                              Nozzle("S2", (0, -XH), riser_dn),    # two-phase out, the riser
                              Nozzle("T1", (14, XH), steam_dn),    # LP steam in
                              Nozzle("T2", (-14, XH), 50)],        # condensate out
                     label_at=label_at)


def drum(tag, x, label_at):
    """Condensate in at the top, out to the pumps at the bottom, level on the column side."""
    return equipment(sheet, "PressureVessel", tag, shape=DRUM, at=(x, 70), scale=0.8,
                     nozzles=[Nozzle("N1", (0, -VH), 50),
                              Nozzle("N2", (0, VH), 50),
                              Nozzle("L1", (-VW, 2))],
                     label_at=label_at)


def pump(tag, x, label_at):
    """Suction from the header above, discharge to the header below (P-03, P-04, P-05, P-09)."""
    return equipment(sheet, "CentrifugalPump", tag, shape=PUMP, at=(x, 100), scale=0.6,
                     nozzles=[Nozzle("N1", (0, -7.5), 50), Nozzle("N2", (0, 7.5), 50)],
                     label_at=label_at)


# ---------------------------------------------------------------- equipment
# The methanol column: first in the flow, second in the tag numbers (D-056).
c702 = column("C-702", 70, 150, 100, 50, -8, (92, 86))
e704 = condenser("E-704", 190, 80, (216, 52))
v702 = drum("V-702", 190, (212, 70))
p702a = pump("P-702A", 150, (132, 104))
p702b = pump("P-702B", 182, (196, 100))
e702 = reboiler("E-702", 40, 100, 150, 80, (70, 186))

# The butyl acetate column: the heavies leave its bottom, and with them the last penicillin on
# the plant (note 4).
c701 = column("C-701", 250, 200, 150, 25, 16, (272, 86))
e703 = condenser("E-703", 370, 150, (396, 52))
v701 = drum("V-701", 370, (392, 70))
p701a = pump("P-701A", 330, (312, 104))
p701b = pump("P-701B", 362, (376, 100))
e701 = reboiler("E-701", 216, 150, 200, 150, (246, 186))

# 15 m3 of recovered solvent, about 12 h of the circulation: it is what keeps a column upset from
# stopping the extraction two sheets away. P-502A/B on P-04 take their suction from it; there is
# no transfer pump here (OI-28).
t701 = equipment(sheet, "Tank", "T-701", shape=CONE, at=(370, 200), scale=1.2,
                 nozzles=[Nozzle("N1", (-TW, -6), 50),       # recovered butyl acetate in
                          Nozzle("N9", (0, TH), 50),         # out to the contactors on P-04
                          Nozzle("V1", (TW, -10), 50),       # vent
                          Nozzle("L1", (-TW, 4))],           # level
                 label_at=(396, 210))

# ---------------------------------------------------------------- the feed in from P-05
line(sheet, "50-ML-10001", dn=50, fluid="ML", label_at=(26, 122), route=[
    offpage("in", at=(LEFT, 110), note="From P-05", note_at=(33, 116)),
    valve("HV10001", "GlobeValve", at=(44, 110), tag="HV-10001"), c702["F1"]])

# ---------------------------------------------------------------- the methanol train
vap_a = line(sheet, "150-ME-10002", dn=150, fluid="ME", label_at=(130, 32),
             route=[c702["V1"], (70, Y_OVH), e704["S1"]])
line(sheet, "80-CWS-10095", dn=80, fluid="CWS", labels=False, route=[
    offpage("in", at=(190, TOP_E), rotation=90, note="From P-01", note_at=(206, 24)),
    e704["T1"]])
line(sheet, "80-CWR-10096", dn=80, fluid="CWR", labels=False, route=[
    e704["T2"], (220, Y_OVH),
    offpage("out", at=(220, TOP_E), rotation=90, note="To P-01", note_at=(236, 24))])
line(sheet, "50-ME-10003", dn=50, fluid="ME", labels=False, route=[e704["S2"], v702["N1"]])

t_suc_a = tee("SUC_A", at=(182, Y_SUC), branch="down", branch_dn=50)
line(sheet, "50-ME-10004", dn=50, fluid="ME", label_at=(140, 82), route=[
    v702["N2"], (190, Y_SUC), t_suc_a, (150, Y_SUC),
    valve("HV10002", "GlobeValve", at=(150, 91), tag="HV-10002"), p702a["N1"]])
line(sheet, "50-ME-10005", dn=50, fluid="ME", labels=False, route=[
    t_suc_a.branch, valve("HV10003", "GlobeValve", at=(182, 91), tag="HV-10003"), p702b["N1"]])

t_prd_a = tee("PRD_A", at=(165, Y_DIS), branch="down", branch_dn=50)
t_dis_a = tee("DIS_A", at=(150, Y_DIS), branch="up", branch_dn=50)
reflux_a = line(sheet, "50-ME-10006", dn=50, fluid="ME", label_at=(145, 124), route=[
    p702b["N2"], valve("NR10007", "CheckValve", at=(182, 111), tag="NRV-10007"),
    (182, Y_DIS), t_prd_a, t_dis_a,
    valve("LV10003", "GlobeValve", at=(120, Y_DIS), tag="LV-10003"),
    (100, Y_DIS), (100, Y_RFX), c702["R1"]])
line(sheet, "50-ME-10007", dn=50, fluid="ME", labels=False, route=[
    t_dis_a.branch, valve("NR10006", "CheckValve", at=(150, 111), tag="NRV-10006"),
    p702a["N2"]])
product_a = line(sheet, "50-ME-10008", dn=50, fluid="ME", label_at=(178, 160), route=[
    t_prd_a.branch, (165, Y_PRD),
    valve("FV10005", "GlobeValve", at=(150, Y_PRD), tag="FV-10005"), (130, Y_PRD),
    offpage("out", at=(130, BOT_E), rotation=90, note="To P-05", note_at=(146, 237))])

dc_a = line(sheet, "100-ML-10009", dn=100, fluid="ML", label_at=(56, 152),
            route=[c702["B1"], (70, Y_RBL), e702["S1"]])
line(sheet, "150-ML-10010", dn=150, fluid="ML", label_at=(26, 134),
     route=[e702["S2"], (40, Y_RIS), c702["N2"]])
line(sheet, "50-ML-10011", dn=50, fluid="ML", label_at=(190, 137), route=[
    c702["B2"], valve("LV10001", "GlobeValve", at=(100, Y_BOT), tag="LV-10001"),
    (228, Y_BOT), (228, 134), c701["F1"]])

line(sheet, "80-LS-10091", dn=80, fluid="LS", label_at=(100, 229), route=[
    offpage("in", at=(85, 249), rotation=90, note="From P-01", note_at=(104, 246)),
    (85, Y_STM), valve("TV10092", "GlobeValve", at=(66, Y_STM), tag="TV-10092"),
    (54, Y_STM), e702["T1"]])
line(sheet, "25-CD-10092", dn=25, fluid="CD", label_at=(40, 212), route=[
    e702["T2"],
    offpage("out", at=(26, BOT_E), rotation=90, note="To P-01", note_at=(42, 237))])

# ---------------------------------------------------------------- the butyl acetate train
vap_b = line(sheet, "150-SV-10012", dn=150, fluid="SV", label_at=(310, 32),
             route=[c701["V1"], (250, Y_OVH), e703["S1"]])
line(sheet, "150-CWS-10097", dn=150, fluid="CWS", labels=False, route=[
    offpage("in", at=(370, TOP_E), rotation=90, note="From P-01", note_at=(354, 24)),
    e703["T1"]])
line(sheet, "150-CWR-10098", dn=150, fluid="CWR", labels=False, route=[
    e703["T2"], (400, Y_OVH),
    offpage("out", at=(400, TOP_E), rotation=90, note="To P-01", note_at=(384, 24))])
line(sheet, "50-SV-10013", dn=50, fluid="SV", labels=False, route=[e703["S2"], v701["N1"]])

t_suc_b = tee("SUC_B", at=(362, Y_SUC), branch="down", branch_dn=50)
line(sheet, "50-SV-10014", dn=50, fluid="SV", label_at=(320, 82), route=[
    v701["N2"], (370, Y_SUC), t_suc_b, (330, Y_SUC),
    valve("HV10004", "GlobeValve", at=(330, 91), tag="HV-10004"), p701a["N1"]])
line(sheet, "50-SV-10015", dn=50, fluid="SV", labels=False, route=[
    t_suc_b.branch, valve("HV10005", "GlobeValve", at=(362, 91), tag="HV-10005"), p701b["N1"]])

t_prd_b = tee("PRD_B", at=(345, Y_DIS), branch="down", branch_dn=50)
t_dis_b = tee("DIS_B", at=(330, Y_DIS), branch="up", branch_dn=50)
reflux_b = line(sheet, "50-SV-10016", dn=50, fluid="SV", label_at=(325, 124), route=[
    p701b["N2"], valve("NR10009", "CheckValve", at=(362, 111), tag="NRV-10009"),
    (362, Y_DIS), t_prd_b, t_dis_b,
    valve("LV10004", "GlobeValve", at=(300, Y_DIS), tag="LV-10004"),
    (280, Y_DIS), (280, Y_RFX), c701["R1"]])
line(sheet, "50-SV-10017", dn=50, fluid="SV", labels=False, route=[
    t_dis_b.branch, valve("NR10008", "CheckValve", at=(330, 111), tag="NRV-10008"),
    p701a["N2"]])
line(sheet, "50-SV-10018", dn=50, fluid="SV", label_at=(358, 160), route=[
    t_prd_b.branch, valve("HV10006", "GlobeValve", at=(345, 170), tag="HV-10006"),
    (345, 194), t701["N1"]])
line(sheet, "50-SV-10019", dn=50, fluid="SV", label_at=(386, 238), route=[
    t701["N9"], (370, 230), valve("HV10007", "GlobeValve", at=(390, 230), tag="HV-10007"),
    offpage("out", at=(RIGHT, 230), note="To P-04", note_at=(390, 226))])
line(sheet, "50-VT-10020", dn=50, fluid="VT", labels=False, route=[
    t701["V1"],
    offpage("out", at=(RIGHT, 190), note="vent atm.", note_at=(392, 180))])

dc_b = line(sheet, "150-PU-10021", dn=150, fluid="PU", label_at=(236, 152),
            route=[c701["B1"], (250, Y_RBL), e701["S1"]])
line(sheet, "200-PU-10022", dn=200, fluid="PU", label_at=(222, 120),
     route=[e701["S2"], (216, Y_RIS), c701["N2"]])
line(sheet, "25-PU-10023", dn=25, fluid="PU", label_at=(318, 137), route=[
    c701["B2"], valve("LV10002", "GlobeValve", at=(280, Y_BOT), tag="LV-10002"),
    (300, Y_BOT), valve("HV10008", "GlobeValve", at=(300, 220), tag="HV-10008"),
    offpage("out", at=(300, BOT_E), rotation=90, note="To effluent", note_at=(316, 237))])

line(sheet, "150-LS-10093", dn=150, fluid="LS", label_at=(280, 229), route=[
    offpage("in", at=(265, 249), rotation=90, note="From P-01", note_at=(284, 246)),
    (265, Y_STM), valve("TV10091", "GlobeValve", at=(245, Y_STM), tag="TV-10091"),
    (230, Y_STM), e701["T1"]])
line(sheet, "50-CD-10094", dn=50, fluid="CD", label_at=(216, 212), route=[
    e701["T2"],
    offpage("out", at=(202, BOT_E), rotation=90, note="To P-01", note_at=(218, 237))])

# ---------------------------------------------------------------- instruments
# Each column holds its separation on one temperature in the bottom section: there is no
# composition measurement anywhere on this sheet, and none is proposed (limit L-1).
instrument(sheet, "TIC-10091", at=(272, 160), sensing=dc_b, sensing_at=(250, 160),
           signal_to="TV10091", signal_points=[(288, 160), (288, 225), (245, 225)],
           fail_action="FC")
instrument(sheet, "TIC-10092", at=(92, 160), sensing=dc_a, sensing_at=(70, 160),
           signal_to="TV10092", signal_points=[(108, 160), (108, 225), (66, 225)],
           fail_action="FC")
# The bottoms level sets the draw: on C-702 the transfer to C-701, on C-701 the purge itself.
instrument(sheet, "LIC-10001", at=(100, 130), sensing=c702["L1"], signal_to="LV10001",
           fail_action="FC")
instrument(sheet, "LIC-10002", at=(280, 130), sensing=c701["L1"], signal_to="LV10002",
           fail_action="FC")
# The drum level sets the reflux, not the distillate: with a reflux ratio of 2 the reflux is the
# larger flow and the steadier handle (ASSUMED, D-013).
instrument(sheet, "LIC-10003", at=(115, Y_RFX), sensing=v702["L1"], sensing_points=[(115, 72)],
           signal_to="LV10003", signal_points=[(120, Y_RFX)], fail_action="FC")
instrument(sheet, "LIC-10004", at=(295, Y_RFX), sensing=v701["L1"], sensing_points=[(295, 72)],
           signal_to="LV10004", signal_points=[(300, Y_RFX)], fail_action="FC")
# The methanol going back to the crystalliser is the one product flow worth controlling: it is
# the antisolvent ratio on P-05 (FIC-5005) that the recycle has to feed.
instrument(sheet, "FIC-10005", at=(140, 191), sensing=product_a, sensing_at=(140, Y_PRD),
           signal_to="FV10005", signal_points=[(150, 191)], fail_action="FC")
instrument(sheet, "PI-10007", at=(270, 26), sensing=vap_b, sensing_at=(270, Y_OVH))
instrument(sheet, "PI-10008", at=(100, 26), sensing=vap_a, sensing_at=(100, Y_OVH))
instrument(sheet, "LI-10006", at=(334, 204), sensing=t701["L1"])

# ---------------------------------------------------------------- valve tags
for valve_id, at in [("HV10001", (44, 103)), ("HV10002", (136, 91)), ("HV10003", (168, 91)),
                     ("NR10006", (136, 111)), ("NR10007", (196, 111)),
                     ("LV10003", (120, 124)), ("FV10005", (150, 212)),
                     ("TV10092", (66, 242)),
                     ("HV10004", (316, 91)), ("HV10005", (348, 91)),
                     ("NR10008", (316, 111)), ("NR10009", (376, 111)),
                     ("LV10004", (300, 124)), ("HV10006", (358, 170)),
                     ("HV10007", (390, 223)), ("HV10008", (314, 220)),
                     ("LV10001", (100, 150)), ("LV10002", (280, 150)),
                     ("TV10091", (245, 242))]:
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- notes
note(sheet, "1. The methanol column C-702 runs FIRST and the butyl acetate column C-701 second, "
            "the opposite way round to their tags: methanol is the lightest thing in the mother "
            "liquor and has to come off first (D-056).", at=(16, 252))
note(sheet, "2. Both columns are placeholders. 20 and 18 theoretical stages, packed, a reflux "
            "ratio of 2, 98 % butyl acetate and 95 % methanol recovery: all ASSUMED (D-013). No "
            "stage count, no diameter and no DN on this sheet is calculated (limit L-1, L-11).",
     at=(16, 257))
note(sheet, "3. V-701 is drawn as a plain reflux drum. Butyl acetate and water form a "
            "heteroazeotrope and a real design would decant the aqueous layer here; no water "
            "draw is drawn and the flowsheet carries none (limit L-11).", at=(16, 262))
note(sheet, "4. 25-PU-10023 is the only way out of the solvent loop for the acetic acid the "
            "metathesis makes, and it carries the last penicillin on the plant away with it "
            "(D-028). Where it goes and what it costs to treat is open.", at=(16, 267))
note(sheet, "5. Both columns are drawn running at atmospheric pressure with no pressure control. "
            "The equipment list keeps C-701 and its drum rated for full vacuum so the bottoms can "
            "be kept cool if the acetic acid proves too hot to hold (OI-29).", at=(16, 272))
note(sheet, "6. T-701 has no pump: P-502A/B on P-04 take their suction from it, two sheets away "
            "(OI-28). Its vent goes to atmosphere, as the other solvent tanks on this plant do "
            "(OI-23, D-029).", at=(16, 277))

sheet.save()
for message in sheet.notes:
    print(message)
