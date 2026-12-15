"""P-03 mycelium filtration and acidification (generated sheet).

    cheme sheet new P-03 --force
    cheme run scripts/draft_P-03.py pid/P-03.xml

The first recovery sheet, and the first on this plant that runs continuously from end to end:
V-203 on P-09 lets the harvest down at a steady 8430 kg/h and everything drawn here follows it.
Four systems in four bands:

  the filtration, across the top. The broth header from P-09 and the wash water header from P-01
  both feed the two rotary vacuum drum filters S-301A/B from above; the cake leaves each one
  sideways into the chute that runs left to the conveyor, and the filtrate drops into the header
  below it (D-025);

  the receiver and its vacuum, in the middle. V-301 takes the filtrate from both filters under
  the filters' own vacuum, which the two liquid-ring sets P-301A/B pull on its gas space.
  LIC-3001 lets the filtrate out through LV-3015 as fast as it arrives;

  the acidification, along the bottom. The filtrate pumps P-302A/B push the filtrate into the
  static mixer M-401, where the 93 wt% sulfuric acid from T-301 is injected by the dosing pumps
  P-303A/B; AIC-3003 reads the pH downstream and trims the injection through AV-3019 (D-030);

  the chilling, bottom right. E-401 takes the acidified filtrate to 277 K on chilled water before
  it leaves for the extraction on P-04. The cold is a yield measure, not a comfort one: from the
  acid injection onwards the benzylpenicillin is a free acid and is hydrolysing (D-024, L-10).

The cake conveyor C-301 is not drawn. The shape catalogue has no conveyor symbol, and drawing a
conveyor as a vessel or a dryer would say something false about it; the cake leaves the sheet
through an off-page connector that names it, and the gap is recorded as OI-20.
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


target = Path(sys.argv[1] if len(sys.argv) > 1 else "pid/P-03.xml")
if not target.exists():
    sys.exit(f"{target} does not exist: start it with `cheme sheet new {target.stem}`")
sheet = Sheet.load(target)

FILTER = "LIQUID_FILTER_SHAPE"
VESSEL = "VESSEL_WITH_DISHED_HEADS_SHAPE"
CONE = "TANK_CONE_ROOF_SHAPE"
PUMP = "CENTRIFUGAL_PUMP_SHAPE"
DOSING_PUMP = "RECIPROCATING_PUMP_SHAPE"
LIQUID_RING = "COMPRESSOR_LIQUID_RING_SHAPE"
MIXER = "STATIC_MIXER_SHAPE"
PLATE = "PLATE_TYPE_HEAT_EXCHANGER_SHAPE"

LEFT, RIGHT = 14, 406
Y_PW = 20                   # wash water header, from P-01
Y_HB = 32                   # harvest broth header, from P-09
Y_FILT = 66                 # the two drum filters
Y_MC = 94                   # cake chute, left to the conveyor
Y_FT = 108                  # filtrate header, right to the receiver
Y_VG = 84                   # vacuum suction header
Y_VD = 140                  # vacuum discharge, to the seal water separator and the vent
Y_FS = 168                  # filtrate pump suction header
Y_AS = 200                  # acid dosing pump suction header
Y_PROC = 206                # the acidified filtrate: pump discharge, mixer, chiller, out
Y_AINJ = 194                # the acid's run over the process line to the mixer's top nozzle
Y_AD = 232                  # acid dosing pump discharge header

SA_X, SB_X = 70, 130        # the two filters
V301_X = 215
LV_X = 248                  # LV-3015 and LIC-3001's signal line, in one clear column
AR_X = 256                  # the acid riser, right of that column


def drum_filter(tag, x, label_at):
    """A rotary vacuum drum filter: broth in at the top, wash in beside it, cake out sideways
    into the chute, filtrate and air down into the receiver.

    The symbol is the catalogue's general liquid filter; there is no drum filter symbol, and the
    machine is named by its tag and the equipment list, not by a shape nobody standardised."""
    return equipment(sheet, "Filter", tag, shape=FILTER, at=(x, Y_FILT), scale=1.2,
                     nozzles=[Nozzle("N1", (0, -15), 100),      # broth in
                              Nozzle("W1", (-9, -9), 50),       # wash water in
                              Nozzle("K1", (-9, 9), 300),       # cake out, to the chute
                              Nozzle("N9", (0, 15), 150)],      # filtrate and air out
                     label_at=label_at)


def pump(tag, x, y, dn, label_at, cls="CentrifugalPump", shape=PUMP, scale=0.6, reach=7.5):
    """Suction from the header above, discharge to the header below, as on P-09: neither header
    has to pass through the other's row."""
    return equipment(sheet, cls, tag, shape=shape, at=(x, y), scale=scale,
                     nozzles=[Nozzle("N1", (0, -reach), dn), Nozzle("N2", (0, reach), dn)],
                     label_at=label_at)


# ---------------------------------------------------------------- equipment
s301a = drum_filter("S-301A", SA_X, (SA_X - 22, Y_FILT))
s301b = drum_filter("S-301B", SB_X, (SB_X + 22, Y_FILT))

v301 = equipment(sheet, "PressureVessel", "V-301", shape=VESSEL, at=(V301_X, 140), scale=1.0,
                 nozzles=[Nozzle("N1", (0, -15), 150),          # filtrate in, from both filters
                          Nozzle("V1", (9, -15), 200),          # to the vacuum pumps
                          Nozzle("N9", (0, 15), 80),            # filtrate out
                          Nozzle("L1", (13, -2))],              # level
                 label_at=(190, 140))

# The two vacuum sets. A liquid-ring vacuum pump is a rotary machine that compresses gas, so its
# DEXPI class is RotaryCompressor: there is no VacuumPump class (D-046 again; see D-050).
p301a = pump("P-301A", 290, 112, 200, (272, 118), "RotaryCompressor", LIQUID_RING, 0.8, 6)
p301b = pump("P-301B", 330, 112, 200, (348, 118), "RotaryCompressor", LIQUID_RING, 0.8, 6)

p302a = pump("P-302A", 170, 186, 80, (150, 186))
p302b = pump("P-302B", 205, 186, 80, (190, 192))

t301 = equipment(sheet, "Tank", "T-301", shape=CONE, at=(60, 189), scale=0.9,
                 nozzles=[Nozzle("N9", (0, 11), 25),            # acid to the dosing pumps
                          Nozzle("V1", (7, -11), 50),           # vent
                          Nozzle("F1", (-7, -11), 50),          # road tanker fill
                          Nozzle("L1", (9, 2))],                # level
                 label_at=(33, 196))

p303a = pump("P-303A", 110, 216, 25, (122, 210), "ReciprocatingPump", DOSING_PUMP)
p303b = pump("P-303B", 145, 216, 25, (157, 210), "ReciprocatingPump", DOSING_PUMP)

m401 = equipment(sheet, "StaticMixer", "M-401", shape=MIXER, at=(270, Y_PROC), scale=0.8,
                 nozzles=[Nozzle("N1", (-6, 0), 80), Nozzle("N2", (6, 0), 80),
                          Nozzle("A1", (0, -6), 25)],           # acid injection
                 label_at=(282, 218))

e401 = equipment(sheet, "PlateHeatExchanger", "E-401", shape=PLATE, at=(340, Y_PROC), scale=0.6,
                 nozzles=[Nozzle("N1", (-10, 0), 80), Nozzle("N2", (10, 0), 80),
                          Nozzle("N3", (6, 9), 100),            # chilled water in
                          Nozzle("N4", (-6, 9), 100)],          # chilled water out
                 label_at=(340, 196))

# ---------------------------------------------------------------- filtration
t_pw_a = tee("PW_A", at=(40, Y_PW), branch="down", branch_dn=50)
t_pw_b = tee("PW_B", at=(100, Y_PW), branch="down", branch_dn=50)
t_hb_a = tee("HB_A", at=(SA_X, Y_HB), branch="down", branch_dn=100)

line(sheet, "80-PW-3091", dn=80, fluid="PW", label_at=(130, 14), route=[
    offpage("in", at=(LEFT, Y_PW), note="From P-01", note_at=(32, Y_PW - 4)),
    t_pw_a, t_pw_b, blind_flange("BF_PW_3091", at=(160, Y_PW), dn=80)])
line(sheet, "100-HB-3001", dn=100, fluid="HB", label_at=(112, 26), route=[
    offpage("in", at=(LEFT, Y_HB), note="From P-09", note_at=(32, Y_HB + 8)),
    t_hb_a, (SB_X, Y_HB),
    valve("HV3001", "ButterflyValve", at=(SB_X, 42), tag="HV-3001"), s301b["N1"]])
line(sheet, "100-HB-3002", dn=100, fluid="HB", labels=False, route=[
    t_hb_a.branch, valve("HV3002", "ButterflyValve", at=(SA_X, 42), tag="HV-3002"),
    s301a["N1"]])
line(sheet, "50-PW-3003", dn=50, fluid="PW", labels=False, route=[
    t_pw_a.branch, valve("HV3003", "GlobeValve", at=(40, 40), tag="HV-3003"),
    (40, 57), s301a["W1"]])
line(sheet, "50-PW-3004", dn=50, fluid="PW", labels=False, route=[
    t_pw_b.branch, valve("HV3004", "GlobeValve", at=(100, 40), tag="HV-3004"),
    (100, 57), s301b["W1"]])

# The cake chute runs left, under the filters, to the conveyor; the filtrate header runs right,
# below it, to the receiver. One of the two cake runs must cross one of the two filtrate drops:
# both leave the same machine, one sideways and one down, and the conveyor and the receiver are
# on opposite sides of it (D-050).
t_mc_a = tee("MC_A", at=(52, Y_MC), branch="up", branch_dn=300)
line(sheet, "300-MC-3005", dn=300, fluid="MC", label_at=(98, 80), route=[
    s301b["K1"], (112, 75), (112, Y_MC), t_mc_a,
    offpage("out", at=(LEFT, Y_MC), note="To C-301", note_at=(34, Y_MC - 4))])
line(sheet, "300-MC-3006", dn=300, fluid="MC", labels=False,
     route=[s301a["K1"], (52, 75), t_mc_a.branch])

t_ft_b = tee("FT_B", at=(SB_X, Y_FT), branch="up", branch_dn=150)
line(sheet, "150-FT-3007", dn=150, fluid="FT", label_at=(172, 100), route=[
    s301a["N9"], valve("HV3007", "ButterflyValve", at=(SA_X, 86), tag="HV-3007"),
    (SA_X, Y_FT), t_ft_b, (V301_X, Y_FT), v301["N1"]])
line(sheet, "150-FT-3008", dn=150, fluid="FT", labels=False, route=[
    s301b["N9"], valve("HV3008", "ButterflyValve", at=(SB_X, 96), tag="HV-3008"),
    t_ft_b.branch])

# ---------------------------------------------------------------- receiver vacuum
t_vg_a = tee("VG_A", at=(290, Y_VG), branch="down", branch_dn=200)
vg_header = line(sheet, "200-VG-3009", dn=200, fluid="VG", label_at=(306, 78), route=[
    v301["V1"], (224, Y_VG), t_vg_a, (330, Y_VG),
    valve("HV3009", "ButterflyValve", at=(330, 96), tag="HV-3009"), p301b["N1"]])
line(sheet, "200-VG-3010", dn=200, fluid="VG", labels=False, route=[
    t_vg_a.branch, valve("HV3010", "ButterflyValve", at=(290, 96), tag="HV-3010"),
    p301a["N1"]])

t_vd_b = tee("VD_B", at=(330, Y_VD), branch="up", branch_dn=200)
line(sheet, "200-VG-3011", dn=200, fluid="VG", label_at=(350, 132), route=[
    p301a["N2"], valve("NR3011", "CheckValve", at=(290, 130), tag="NRV-3011"),
    (290, Y_VD), t_vd_b,
    offpage("out", at=(RIGHT, Y_VD), note="To effluent", note_at=(392, Y_VD - 4))])
line(sheet, "200-VG-3012", dn=200, fluid="VG", labels=False, route=[
    p301b["N2"], valve("NR3012", "CheckValve", at=(330, 130), tag="NRV-3012"),
    t_vd_b.branch])

# ---------------------------------------------------------------- filtrate to the mixer
t_fs_b = tee("FS_B", at=(205, Y_FS), branch="down", branch_dn=80)
line(sheet, "80-FT-3013", dn=80, fluid="FT", label_at=(186, 162), route=[
    v301["N9"], (V301_X, Y_FS), t_fs_b, (170, Y_FS),
    valve("HV3013", "GlobeValve", at=(170, 173), tag="HV-3013"), p302a["N1"]])
line(sheet, "80-FT-3014", dn=80, fluid="FT", labels=False, route=[
    t_fs_b.branch, valve("HV3014", "GlobeValve", at=(205, 173), tag="HV-3014"),
    p302b["N1"]])

t_fd_b = tee("FD_B", at=(205, Y_PROC), branch="up", branch_dn=80)
fd_header = line(sheet, "80-FT-3015", dn=80, fluid="FT", label_at=(186, 198), route=[
    p302a["N2"], valve("NR3015", "CheckValve", at=(170, 200), tag="NRV-3015"),
    (170, Y_PROC), t_fd_b,
    valve("LV3015", "GlobeValve", at=(LV_X, Y_PROC), tag="LV-3015"), m401["N1"]])
line(sheet, "80-FT-3016", dn=80, fluid="FT", labels=False, route=[
    p302b["N2"], valve("NR3016", "CheckValve", at=(205, 200), tag="NRV-3016"),
    t_fd_b.branch])

# ---------------------------------------------------------------- sulfuric acid
t_as_a = tee("AS_A", at=(110, Y_AS), branch="down", branch_dn=25)
line(sheet, "25-SU-3017", dn=25, fluid="SU", label_at=(128, 192), route=[
    t301["N9"], valve("HV3017", "GlobeValve", at=(85, Y_AS), tag="HV-3017"),
    t_as_a, (145, Y_AS),
    valve("HV3017B", "GlobeValve", at=(145, 204), tag="HV-3017B"), p303b["N1"]])
line(sheet, "25-SU-3018", dn=25, fluid="SU", labels=False, route=[
    t_as_a.branch, valve("HV3018", "GlobeValve", at=(110, 204), tag="HV-3018"),
    p303a["N1"]])

# The acid crosses the filtrate it is dosed into once, on its way to the top of M-401: the pumps
# stand below the process line and the injection point is above it (D-050).
t_ad_b = tee("AD_B", at=(145, Y_AD), branch="up", branch_dn=25)
line(sheet, "25-SU-3019", dn=25, fluid="SU", label_at=(200, 224), route=[
    p303a["N2"], valve("NR3019", "CheckValve", at=(110, 228), tag="NRV-3019"),
    (110, Y_AD), t_ad_b, (AR_X, Y_AD), (AR_X, Y_AINJ),
    valve("AV3019", "GlobeValve", at=(263, Y_AINJ), tag="AV-3019"), (270, Y_AINJ), m401["A1"]])
line(sheet, "25-SU-3020", dn=25, fluid="SU", labels=False, route=[
    p303b["N2"], valve("NR3020", "CheckValve", at=(145, 228), tag="NRV-3020"),
    t_ad_b.branch])

line(sheet, "50-SU-3021", dn=50, fluid="SU", label_at=(44, 152), route=[
    offpage("in", at=(LEFT, 160), note="From tanker", note_at=(28, 156)),
    (53, 160), valve("HV3021", "GlobeValve", at=(53, 169), tag="HV-3021"), t301["F1"]])
line(sheet, "50-VT-3022", dn=50, fluid="VT", labels=False, route=[
    t301["V1"], (67, 166),
    offpage("out", at=(67, 162), rotation=90, note="vent atm.", note_at=(82, 161))])

# ---------------------------------------------------------------- acidified filtrate out
af_mixed = line(sheet, "80-AF-3023", dn=80, fluid="AF", label_at=(316, 198),
                route=[m401["N2"], e401["N1"]])
af_out = line(sheet, "80-AF-3024", dn=80, fluid="AF", label_at=(390, 200), route=[
    e401["N2"],
    offpage("out", at=(RIGHT, Y_PROC), note="To P-04", note_at=(394, 212))])

line(sheet, "100-CHS-3092", dn=100, fluid="CHS", label_at=(364, 216), route=[
    offpage("in", at=(RIGHT, 222), note="From P-01", note_at=(394, 228)),
    valve("HV3024", "GlobeValve", at=(390, 222), tag="HV-3024"), (346, 222), e401["N3"]])
line(sheet, "100-CHR-3093", dn=100, fluid="CHR", label_at=(358, 230), route=[
    e401["N4"], (334, 238),
    offpage("out", at=(RIGHT, 238), note="To P-01", note_at=(394, 233))])

# ---------------------------------------------------------------- instruments
# The receiver's level is the only thing that makes the let-down continuous: nine fermenters feed
# it in batches through two filters, and LV-3015 lets it out at the rate it arrives.
instrument(sheet, "LIC-3001", at=(LV_X, 150), sensing=v301["L1"],
           signal_to="LV3015", fail_action="FC")
# The vacuum is the filters' duty: a falling vacuum is a blinded precoat or a leaking drum seal.
instrument(sheet, "PI-3002", at=(250, 72), sensing=vg_header, sensing_at=(250, Y_VG))
# The pH is the whole point of the acid: below about 2.5 the free acid partitions into the
# solvent, and above it the extraction on P-04 does not work (D-030).
instrument(sheet, "AIC-3003", at=(300, 186), sensing=af_mixed, sensing_at=(300, Y_PROC),
           signal_to="AV3019", fail_action="FC")
instrument(sheet, "TI-3004", at=(375, 186), sensing=af_out, sensing_at=(375, Y_PROC))
instrument(sheet, "FI-3005", at=(222, 186), sensing=fd_header, sensing_at=(222, Y_PROC))
instrument(sheet, "LI-3006", at=(90, 191), sensing=t301["L1"])

# ---------------------------------------------------------------- valve tags
# `valve()` attaches no label of its own, so each tag is asked for by name (D-049). The attribute
# is PipingComponentNumber; TagName belongs to equipment.
for valve_id, at in [("HV3001", (144, 42)), ("HV3002", (84, 42)),
                     ("HV3003", (28, 46)), ("HV3004", (112, 40)),
                     ("HV3007", (84, 90)), ("HV3008", (144, 96)),
                     ("HV3009", (344, 96)), ("HV3010", (276, 96)),
                     ("NR3011", (276, 130)), ("NR3012", (344, 130)),
                     ("HV3013", (156, 173)), ("HV3014", (219, 173)),
                     ("NR3015", (170, 214)), ("NR3016", (205, 214)),
                     ("LV3015", (LV_X, 214)),
                     ("HV3017", (85, 208)), ("HV3017B", (159, 204)),
                     ("HV3018", (104, 196)),
                     ("NR3019", (96, 228)), ("NR3020", (158, 228)),
                     ("AV3019", (263, 180)), ("HV3021", (39, 169)),
                     ("HV3024", (390, 216))]:
    label(sheet, valve_id, "PipingComponentNumber", at=at)

# ---------------------------------------------------------------- notes
note(sheet, "1. S-301A/B are 50 % each and both run: 8430 kg/h of broth with 1686 kg/h of wash "
            "water gives 1229 kg/h of cake at an ASSUMED 60 wt% moisture (D-025).",
     at=(16, 248))
note(sheet, "2. The cake carries 3 % of the penicillin off the plant (ASSUMED, D-010). It is the "
            "largest single loss of the recovery train after the extraction, and no later step "
            "can recover it (limit L-10).", at=(16, 254))
note(sheet, "3. The cake is live mould and must be inactivated before it leaves the site; that "
            "treatment is outside the battery limit and is not designed here. C-301 is listed "
            "but not drawn: the shape catalogue has no conveyor symbol (OI-20).", at=(16, 260))
note(sheet, "4. From M-401 onwards the penicillin is a free acid and is hydrolysing. The "
            "residence time between the acid injection and the extract on P-04, and the 277 K "
            "E-401 holds, are the two variables that govern the loss (D-024).", at=(16, 266))
note(sheet, "5. T-301 holds 93 wt% sulfuric acid in carbon steel, which is right for 93 wt% and "
            "wrong for dilute. The fill point, the bund and the dilution at M-401 are a HAZOP "
            "node (D-030). No relief is drawn on the dosing pumps, which are positive "
            "displacement (OI-17).", at=(16, 272))
note(sheet, "6. V-301 runs under the filters' vacuum: full vacuum is its normal condition, not "
            "an upset. P-301A/B are liquid ring and their seal water carries the broth's load to "
            "the effluent plant.", at=(16, 278))
note(sheet, "7. Every size, set point and DN on this sheet is ASSUMED; `cheme datasheets fill` "
            "has not been run (DESIGN.md).", at=(16, 284))

sheet.save()
for message in sheet.notes:
    print(message)
