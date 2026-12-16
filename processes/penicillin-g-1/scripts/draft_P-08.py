"""P-08 production fermenters (generated sheet).

    cheme sheet new P-08 --force
    cheme run scripts/draft_P-08.py pid/P-08.xml

Nine fermenters of 337 m3 on a staggered 271.8 h cycle, one harvested every 30.2 h
(process/recipe.yaml). They are identical, and what a reader has to take from this sheet is not
nine copies of one vessel but two things the copies share: how big the common headers are, and
what one fermenter carries.

So the sheet is drawn in two registers (D-047). Every vessel is drawn with the five services that
run continuously and therefore size the headers -- sterile air in, off-gas out, chilled water in
and out, harvest out -- because nine vessels breathe and are cooled at once and only one is
harvested at a time, and that is the whole argument for the header sizes. R-201A alone carries the
batch services (medium charge, seed, oil, precursor and ammonia) and the instrumentation, with
every other vessel marked typical of it. Nine charge manifolds and nine sets of eight instruments
would put about a hundred and forty lines on an A3 and say nothing the first set does not.

The headers that serve the vessel tops are above the row and those that serve the bottoms below
it, so a reader follows one fermenter up and down a single column. The cost is the crossings: a
riser to the far header crosses the headers nearer the row, three deep below and one above. That
is 36 crossings before anything is drawn badly, and they are accepted as a group in
checks/checks.yaml for the reason given in D-043.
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-08.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

JACKETED = "VESSEL_DISHED_ENDS_JACKET_SHAPE"

LEFT, RIGHT = 14, 406

# Headers above the row, nearest the vessels last: the biggest pipe gets the shortest riser.
Y_NH, Y_PA, Y_OL, Y_SB, Y_SM = 16, 24, 32, 40, 48
Y_CHR, Y_VT = 62, 76
Y_ROW = 130
# Headers below the row, in the same order: sterile air nearest, the small harvest line furthest.
Y_SA, Y_CHS, Y_HB = 196, 210, 224

W, H = 13.0, 14.3           # half width and half height of a fermenter symbol

# R-201A stands apart from the bank so that its charge manifold has the left margin and its
# instruments the gap on its right. The letter I is skipped, as the tagging convention asks.
# The bank stops short of the right margin: the off-gas header's off-page note needs the corner,
# and R-201J's chilled water riser would otherwise run through it.
TRAINS = ["A", "B", "C", "D", "E", "F", "G", "H", "J"]
XS = [78, 128, 162, 196, 230, 264, 298, 332, 366]

DN_VT, DN_CHR, DN_SA, DN_CHS, DN_HB = 350, 250, 200, 250, 100

vessels, agitators = {}, {}
for train, x in zip(TRAINS, XS):
    nozzles = [Nozzle("N1", (0, -H), DN_VT),                  # off-gas, straight up
               Nozzle("N4", (0.6 * W, -H), DN_CHR),           # jacket and coils out
               Nozzle("N3", (-0.55 * W, H), DN_SA),           # sterile air to the sparger
               Nozzle("N5", (0.55 * W, H), DN_CHS),           # jacket and coils in
               Nozzle("N9", (0, H), DN_HB)]                   # harvest, bottom outlet
    if train == "A":
        nozzles += [Nozzle("N2", (-0.85 * W, -H), 100),       # charge manifold
                    Nozzle("N6", (-0.45 * W, -H), 150),       # seed from P-07
                    Nozzle("P1", (W, -0.85 * H)),             # head space pressure
                    Nozzle("T1", (W, -0.1 * H)),              # broth temperature
                    Nozzle("A2", (W, 0.6 * H)),               # dissolved oxygen
                    Nozzle("L2", (-W, -0.85 * H)),            # foam, in the head space
                    Nozzle("L1", (-W, -0.4 * H)),             # level
                    Nozzle("A1", (-W, 0.1 * H)),              # pH
                    Nozzle("A3", (-W, 0.6 * H))]              # residual precursor
    # DEXPI has no reactor class; a fermenter designed to 3.5 bar(g) is a pressure vessel, which
    # is what the datasheet and the code case say too (D-046).
    vessels[train] = equipment(sheet, "PressureVessel", f"R-201{train}", shape=JACKETED,
                               at=(x, Y_ROW), nozzles=nozzles,
                               label_at=(x - 17 if train == "A" else x + 17, 152))
    # 485 kW at the shaft, nine of them about half the plant's motor load (D-045). The tag goes
    # inside the vessel: every band outside the symbol is taken by a riser.
    agitators[train] = equipment(sheet, "Agitator", f"M-201{train}", shape="AGITATOR_SHAPE",
                                 at=(x, Y_ROW + H * 0.25), scale=0.55,
                                 label_at=(x, Y_ROW - H * 0.55))


# ---------------------------------------------------------------- headers
def header(number, dn, fluid, y, tees, note_text, *, live="left", blind_x=None, label_at=None):
    """A header with one live end at a sheet edge and a blind flange past its last consumer."""
    blind = blind_flange(f"BF_{fluid}_{number.rsplit('-', 1)[-1]}",
                         at=(blind_x if blind_x is not None else (22 if live == "right" else 392),
                             y), dn=dn)
    if live == "right":
        edge = offpage("out", at=(RIGHT, y), note=note_text, note_at=(390, y - 4))
        route = [blind, *sorted(tees, key=lambda t: t.at[0]), edge]
    else:
        edge = offpage("in", at=(LEFT, y), note=note_text, note_at=(32, y - 4))
        route = [edge, *sorted(tees, key=lambda t: t.at[0]), blind]
    extra = {} if label_at is None else {"label_at": label_at}
    line(sheet, number, dn=dn, fluid=fluid, route=route, **extra)


# The five services every vessel takes, one tee per vessel per header.
t_vt, t_chr, t_sa, t_chs, t_hb = {}, {}, {}, {}, {}
for train, x in zip(TRAINS, XS):
    t_vt[train] = tee(f"VT_{train}", at=(x, Y_VT), branch="up", branch_dn=DN_VT)
    t_chr[train] = tee(f"CHR_{train}", at=(x + 0.6 * W, Y_CHR), branch="down", branch_dn=DN_CHR)
    t_sa[train] = tee(f"SA_{train}", at=(x - 0.55 * W, Y_SA), branch="up", branch_dn=DN_SA)
    t_chs[train] = tee(f"CHS_{train}", at=(x + 0.55 * W, Y_CHS), branch="up", branch_dn=DN_CHS)
    t_hb[train] = tee(f"HB_{train}", at=(x, Y_HB), branch="up", branch_dn=DN_HB)

# The two upper headers are labelled in the gap between R-201B and R-201C: at the left end, where
# the builder puts a label by default, they land on R-201A's charge manifold.
header("1000-VT-8096", 1000, "VT", Y_VT, list(t_vt.values()), "To P-09", live="right",
       label_at=(145, 68))
header("600-CHR-8095", 600, "CHR", Y_CHR, list(t_chr.values()), "To utilities",
       label_at=(145, 54))
header("600-SA-8097", 600, "SA", Y_SA, list(t_sa.values()), "From P-02")
header("600-CHS-8098", 600, "CHS", Y_CHS, list(t_chs.values()), "From utilities")
header("150-HB-8099", 150, "HB", Y_HB, list(t_hb.values()), "To P-09", live="right")

# The five batch services. Each is drawn as far as R-201A and serves the other eight too, whose
# branches are typical of R-201A's and are not drawn (D-047, note 2).
X_NH, X_PA, X_OL = 24.0, 32.0, 40.0
X_CHG = 78 - 0.85 * W                       # R-201A's charge riser
X_SEED = 78 - 0.45 * W                      # R-201A's seed drop
t_nh = tee("NH_A", at=(X_NH, Y_NH), branch="down", branch_dn=50)
t_pa = tee("PA_A", at=(X_PA, Y_PA), branch="down", branch_dn=25)
t_ol = tee("OL_A", at=(X_OL, Y_OL), branch="down", branch_dn=50)
t_sb = tee("SB_A", at=(X_SEED, Y_SB), branch="down", branch_dn=150)
t_sm = tee("SM_A", at=(X_CHG, Y_SM), branch="down", branch_dn=100)

# Each enters at the right-hand edge, because the eight vessels whose branches are not drawn
# stand between that edge and R-201A: the header passes their columns and dead-ends in a blind
# flange past R-201A's, which is the last branch this sheet draws.
for number, dn, fluid, y, t, from_text, blind_x in [
        ("50-NH-8090", 50, "NH", Y_NH, t_nh, "From P-01", 18),
        ("25-PA-8091", 25, "PA", Y_PA, t_pa, "From P-09", 26),
        ("50-OL-8092", 50, "OL", Y_OL, t_ol, "From P-09", 34),
        ("150-SB-8093", 150, "SB", Y_SB, t_sb, "From P-07", 60),
        ("100-SM-8094", 100, "SM", Y_SM, t_sm, "From P-01", 60)]:
    line(sheet, number, dn=dn, fluid=fluid, route=[
        offpage("in", at=(RIGHT, y), note=from_text, note_at=(390, y - 4)), t,
        blind_flange(f"BF_{fluid}_{number.rsplit('-', 1)[-1]}", at=(blind_x, y), dn=dn)])

# ---------------------------------------------------------------- the five services, per vessel
vt_lines = {}
for n, (train, x) in enumerate(zip(TRAINS, XS), start=1):
    tag = f"{800 + n * 10}"
    v = vessels[train]
    vt_lines[train] = line(sheet, f"{DN_VT}-VT-{tag}1", dn=DN_VT, fluid="VT", labels=False,
         route=[v["N1"], valve(f"PV{tag}1", "GlobeValve", at=(x, 96), tag=f"PV-{tag}1"),
                t_vt[train].branch])
    line(sheet, f"{DN_CHR}-CHR-{tag}2", dn=DN_CHR, fluid="CHR", labels=False,
         route=[v["N4"], t_chr[train].branch])
    line(sheet, f"{DN_SA}-SA-{tag}3", dn=DN_SA, fluid="SA", labels=False,
         route=[t_sa[train].branch,
                valve(f"FV{tag}3", "GlobeValve", at=(x - 0.55 * W, 172), tag=f"FV-{tag}3"),
                v["N3"]])
    line(sheet, f"{DN_CHS}-CHS-{tag}4", dn=DN_CHS, fluid="CHS", labels=False,
         route=[t_chs[train].branch,
                valve(f"TV{tag}4", "GlobeValve", at=(x + 0.55 * W, 184), tag=f"TV-{tag}4"),
                v["N5"]])
    line(sheet, f"{DN_HB}-HB-{tag}5", dn=DN_HB, fluid="HB", labels=False,
         route=[v["N9"], valve(f"HV{tag}5", "BallValve", at=(x, 164), tag=f"HV-{tag}5"),
                t_hb[train].branch])
    # `valve()` attaches no label of its own, so every valve is given its tag here (OI-19); a
    # valve's tag is its PipingComponentNumber, TagName belongs to equipment. Each column keeps
    # the same four places. R-201A is the exception: its top carries four risers instead of
    # two, so its off-gas valve's tag goes right of the chilled water return riser.
    label(sheet, f"PV{tag}1", "PipingComponentNumber",
          at=(93, 90) if train == "A" else (x - 11, 94))
    label(sheet, f"HV{tag}5", "PipingComponentNumber",
          at=(93, 160) if train == "A" else (x + 17, 160))
    label(sheet, f"FV{tag}3", "PipingComponentNumber", at=(x - 18, 178))
    # R-201A's jacket valve tag goes left of TIC-8101's measuring line, which runs down the
    # band the other eight use.
    label(sheet, f"TV{tag}4", "PipingComponentNumber",
          at=(93, 192) if train == "A" else (x + 18, 192))

# ---------------------------------------------------------------- R-201A's charge manifold
a = vessels["A"]
# The medium charges the vessel and the three continuous doses join it on the way down: one
# sterile barrier, steamed with the vessel between batches, instead of four.
t_dose_ol = tee("DOSE_OL", at=(X_CHG, 72), branch="left", branch_dn=50)
t_dose_pa = tee("DOSE_PA", at=(X_CHG, 84), branch="left", branch_dn=25)
t_dose_nh = tee("DOSE_NH", at=(X_CHG, 96), branch="left", branch_dn=50)
line(sheet, "100-SM-8106", dn=100, fluid="SM", labels=False, route=[
    t_sm.branch, valve("HV8106", "BallValve", at=(X_CHG, 56), tag="HV-8106"),
    t_dose_ol, t_dose_pa, t_dose_nh, a["N2"]])
line(sheet, "150-SB-8107", dn=150, fluid="SB", labels=False, route=[
    # The seed block sits high on its drop, above the three dosing tees: level with the vessel
    # top it has LSH-8106's bubble on one side and the off-gas riser on the other, and its tag
    # would have nowhere legible to go (OI-19).
    t_sb.branch, valve("HV8107", "BallValve", at=(X_SEED, 68), tag="HV-8107"), a["N6"]])
line(sheet, "50-OL-8108", dn=50, fluid="OL", labels=False, route=[
    t_ol.branch, (X_OL, 72), valve("HV8108", "BallValve", at=(44, 72), tag="HV-8108"),
    t_dose_ol.branch])
line(sheet, "25-PA-8109", dn=25, fluid="PA", labels=False, route=[
    t_pa.branch, (X_PA, 84), valve("AV8109", "GlobeValve", at=(36, 84), tag="AV-8109"),
    t_dose_pa.branch])
line(sheet, "50-NH-8110", dn=50, fluid="NH", labels=False, route=[
    t_nh.branch, (X_NH, 96), valve("AV8110", "GlobeValve", at=(44, 96), tag="AV-8110"),
    t_dose_nh.branch])
# The manifold's own five tags. This corner is the tightest on the plant -- five valves inside
# 45 by 50 mm, cut by three dosing drops, three dosing runs and two headers -- so each tag sits
# in the band between two of them, and no tag is nearer another valve than its own.
for valve_id, at in [("HV8106", (54, 54)), ("HV8107", (60, 68)), ("HV8108", (56, 80)),
                     ("AV8109", (40, 79)), ("AV8110", (56, 92))]:
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- R-201A's instruments
# Eight loops on one fermenter, typical of all nine (D-047). Temperature, pressure and dissolved
# oxygen fail open -- a lost signal must not stop the cooling or the air; the two dosing valves
# fail closed, because an unmetered dose of ammonia or precursor spoils the batch (D-027).
instrument(sheet, "TIC-8101", at=(100, 184), sensing=a["T1"], sensing_points=[(100, 128.57)],
           signal_to="TV8104", fail_action="FO")
instrument(sheet, "PIC-8102", at=(104, 96), sensing=a["P1"], sensing_points=[(104, 117.845)],
           signal_to="PV8101", fail_action="FO")
instrument(sheet, "AIC-8103", at=(44, 112), sensing=a["A1"], sensing_points=[(44, 131.43)],
           signal_to="AV8110", fail_action="FC")
# Close under the vessel row rather than down by the air header: a bubble at (112, 172) puts a
# 34 mm measuring line through the band the air and harvest valve tags of R-201B stand in.
instrument(sheet, "AIC-8104", at=(112, 152), sensing=a["A2"], sensing_points=[(112, 138.58)],
           signal_to="FV8103", fail_action="FO")
instrument(sheet, "AIC-8105", at=(36, 142), sensing=a["A3"], sensing_points=[(36, 138.58)],
           signal_to="AV8109", fail_action="FC")
instrument(sheet, "LSH-8106", at=(58, 106), sensing=a["L2"], sensing_points=[(58, 117.845)])
# The line as well as the point: `sensing_at` alone places the bubble and draws no measuring
# line, and nothing reports the missing connection.
instrument(sheet, "AI-8107", at=(104, 84), sensing=vt_lines["A"], sensing_at=(78, 84))
instrument(sheet, "LI-8108", at=(22, 118), sensing=a["L1"], sensing_points=[(22, 124.28)])

# ---------------------------------------------------------------- notes
note(sheet, "1. Nine fermenters on a staggered 271.8 h cycle, one harvested every 30.2 h "
            "(process/recipe.yaml). All nine are aerated and cooled at once and only one is "
            "harvested at a time: that is what sizes the headers.", at=(16, 248))
note(sheet, "2. R-201A is drawn in full. The charge manifold, the dosing and the eight loops of "
            "R-201B to R-201J are typical of it and are not drawn; each vessel has its own "
            "(D-047). The line and instrument lists carry the typical item once, with the "
            "multiplier in its note.", at=(16, 254))
note(sheet, "3. Every vessel, every charge line and every branch inside the sterile boundary is "
            "steam sterilised in place from the clean steam header on P-02. The connections are "
            "local and are not drawn.", at=(16, 260))
note(sheet, "4. The oil rate follows the fed-batch profile and is set by the stroke of P-202A/B "
            "on P-09, not by HV-8108, which is a block valve.", at=(16, 266))
note(sheet, "5. Relief: each fermenter is protected against the blocked off-gas filter and "
            "against sterilisation in place with the vessel isolated. Neither device is drawn "
            "and neither case is sized; both wait on the relief study (OI-13).", at=(16, 272))
note(sheet, "6. The vessels and their agitators are drawn to one scale with each other; the "
            "symbols are not drawn to the scale of the sheet.", at=(16, 278))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 284))

sheet.save()
for message in sheet.notes:
    print(message)
