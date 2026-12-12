---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: XFR, title: Xylene splitters and o-xylene column, equipment: [C-101, C-103, P-203, C-102, E-104, E-105], blocks: [XFR], cases: [design], modes: [normal]}
  - {id: PXR, title: p-Xylene recovery by simulated-moving-bed adsorption, equipment: [P-201, E-201, X-201, C-201, E-202, C-202, P-202, E-203, D-201], blocks: [PXR], cases: [design], modes: [normal]}
  - {id: ISO, title: Isomerisation with hydrogen recycle, equipment: [P-301, E-301, H-301, R-301, E-302, V-301, K-301], blocks: [ISO], cases: [design], modes: [normal]}
  - {id: STB, title: "Stabiliser, deheptaniser and benzene column", equipment: [C-401, C-402, C-403, E-401, E-402], blocks: [STB], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## XFR Xylene splitters and o-xylene column

**Purpose.** Separates the fresh mixed xylenes and the recycled isomerate into the C8 feed of
the adsorbers, o-xylene and the C9+ aromatics.
**Boundaries.** From btx-1's mixed xylenes (S1) and the deheptaniser bottoms (S53) to the
adsorber feed (S3, S3B), the o-xylene product (S6) and the C9+ aromatics (S8).
**Normal operation.** The splitter feed is divided between the atmospheric splitter C-101 and
the pressurised splitter C-103 (600 kPa(a)); both take m- and p-xylene, ethylbenzene and part of
the o-xylene overhead. C-103's overhead condenses in the reboiler of the raffinate column C-202
and is pumped by P-203 to the adsorbers. The joined bottoms, o-xylene with the C9+ aromatics, go
to the o-xylene column C-102, which takes o-xylene overhead to storage through E-104. The
o-xylene left in the splitter overheads sets the o-xylene make; the rest is isomerised.
**Assumptions and open points.** The feed split and C-103's pressure are ASSUMED for the
condenser-reboiler match (DESIGN.md D-012); C-202 needs a start-up reboiler or a steam trim
while C-103 comes on line (not designed). SPL101 and M102 in the flowsheet are a modelling
splitter and mixer.

## PXR p-Xylene recovery by simulated-moving-bed adsorption

**Purpose.** Recovers p-xylene from the C8 aromatics.
**Boundaries.** From the splitter overheads (S3, S3B) and the desorbent make-up (S24) to the
p-xylene product (S17) and the p-xylene-lean raffinate to isomerisation (S20).
**Normal operation.** The atmospheric splitter's overhead is pumped and joined by the hot
pressurised overhead, which brings the adsorber feed above 177 C; the trim cooler E-201 sets it
to 177 C. It is fed with the recovered desorbent to the simulated moving bed X-201, whose rotary
valve steps the feed, desorbent, extract and raffinate points along the beds. The extract column
C-201 takes p-xylene overhead; the raffinate column C-202, reboiled by C-103's overhead, the
other C8 aromatics. Both bottoms, the desorbent, return through E-203 to the drum D-201. M201
and M203 in the flowsheet are modelling mixers.
**Assumptions and open points.** The adsorber is a specified split (DESIGN.md D-006); the rerun
column for the desorbent and the water injection are not designed.

## ISO Isomerisation with hydrogen recycle

**Purpose.** Brings the raffinate xylenes back to equilibrium and converts ethylbenzene to
benzene and ethane.
**Boundaries.** From the raffinate (S20) and the make-up hydrogen (S31) to the separator liquid
(S43) and the purge to fuel gas (S42).
**Normal operation.** The charge is pumped, mixed with recycle gas and make-up hydrogen, heated
against the reactor effluent in E-301 and to 400 C in the fired heater H-301, and passes the
fixed bed of R-301. The effluent is cooled in E-301 and E-302 and separated in V-301; the gas is
compressed by K-301 and recycled, 2.2 % purged to fuel gas to reject the ethane. R301 and R301B in the flowsheet are
two modelling steps of the one reactor.
**Assumptions and open points.** The conversions are a patent's test values (DESIGN.md D-005);
hot hydrogen service needs a material check (open).

## STB Stabiliser, deheptaniser and benzene column

**Purpose.** Removes light ends and recovers benzene from the isomerate.
**Boundaries.** From the separator liquid (S43) to the off-gas (S50), the isomerate recycle
(S53), benzene (S55) and the toluene-rich cut (S57).
**Normal operation.** The stabiliser C-401 sends ethane and dissolved hydrogen to the fuel gas;
the deheptaniser C-402 takes benzene and toluene overhead and returns the C8+ isomerate to the
splitter; the benzene column C-403 makes benzene, its bottoms the toluene-rich cut, returned to
an aromatics plant's benzene/toluene fractionation or to gasoline blending.
**Assumptions and open points.** The isomerate is not clay-treated (DESIGN.md D-002).
