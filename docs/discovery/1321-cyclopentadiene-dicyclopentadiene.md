# Dicyclopentadiene from a steam-cracker C5 cut

**P3 · Unreviewed discovery brief** · [#1321](https://github.com/ChemE-as-Code/process-library/issues/1321)
· [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174)
· [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
Maturity is **not assessed** and no process ID is reserved.

**Recommendation: take dicyclopentadiene (DCPD) of at least 92 wt% as the reference product. Make it by
heating a steam-cracker C5 cut until its cyclopentadiene (CPD) dimerises, then distilling.** One patent
example gives the analysis of the feed and of the main streams (1). The last column, which removes trimer,
is our addition.

One tonne of product needs about 7.4 t of C5 cut and returns 6.3 t of C5 raffinate. The plant therefore
belongs next to a cracker, with a user for the raffinate. The largest gaps are a C5 cut in the library,
the trimer column, energy data for this route, and a cyclopentadiene balance that is 4% off.

Numbers in parentheses point to the [sources](#sources); "12:3" means column 12, line 3 of a patent.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* a value from the
[script](#calculation). t is a metric tonne.

## Product

| Item | Proposal | Status |
| --- | --- | --- |
| Functional unit | 1 t of liquid DCPD (C10H12, CAS 77-73-6), inhibited, in a tank under nitrogen at the plant gate | Proposed |
| DCPD | At least 92 wt% | ORLEN Unipetrol "92%" grade (2) |
| CPD; trimers | At most 0.05 wt%; at most 0.1 wt% | (2) |
| Codimers boiling below DCPD | At most 7 wt% | (2) |
| Benzene; toluene | At most 100 ppm by weight each | (2) |
| Sulfur; peroxides; water | At most 20; 15; 200 ppm by weight | (2) |
| Inhibitor, butylhydroxytoluene | 100 to 200 ppm by weight | (2) |

**Why this grade?** ORLEN Unipetrol also sells 82% and 94% grades (2). The balance below reaches 93.3%, so
92% is the highest of the three it can claim. Grades above about 85% go to unsaturated polyester resins, and
those of 91–95% serve as a source of CPD (3, section 2).

**Cyclopentadiene monomer is not sold here.** It dimerises on its own even near 20 °C, so industry
stores and ships it as DCPD (3, section 1). In this plant it only exists inside the feed, the reactor and the
raffinate. A user who needs the monomer cracks DCPD on site, as in brief
[#942](942-cyclopentadiene-cyclopentene.md).

## Routes and evidence

| Route | Evidence | Use here |
| --- | --- | --- |
| **A. C5 cut**: heat soak, then distillation | Goodyear, Beaumont, has refined crude C5 into isoprene, piperylenes and DCPD since the 1970s (4). Zeon, Mizushima, has made DCPD from C5 fractions in a plant that started in 1969 (5). DCPD capacity of both and their flowsheets: **OPEN** | **Selected** |
| **B. Whole light pyrolysis gasoline**: heat soak, then four columns | ORLEN Unipetrol, Litvínov: commissioned in 2022, up to 26 kt/a (6) | Main alternative |
| **C. Crack and dimerise again** to reach over 99% | Same patent, Example 4: 99.8% DCPD, 85 parts per 1,000 parts of C5 cut (1, 13:49–63) | Later step for optical and moulding grades |
| **D. Dimerise CPD with isoprene, then crack** to sell both monomers | SABIC simulation (7, Tables 1 and 2); no plant found | Not selected |

The Litvínov authors describe A and B as the two main ways to separate DCPD from pyrolysis gasoline (3, section 3).

**Why A and not B?**

| | A. C5 cut | B. Light pyrolysis gasoline |
| --- | --- | --- |
| Scale evidence | Two named sites, flowsheets not public | **Stronger:** one named plant with capacity and flowsheet |
| Stream analyses | **Feed, reactor outlet and both column bottoms** (1) | Four feed components only (8) |
| Feed per tonne | 7.4 t (*calculated*) | 10.5 t for the 94% grade (*calculated* from 8) |
| Benzene in the feed | Not reported; C6+ is 5.5 wt% (1) | 32 to 38 wt% (8) |
| Utilities | **OPEN** | Steam and cooling water given (8) |

Route A is chosen because its balance can be checked. **This is not a claim that it is cheaper or more common.**
If a maintainer values plant evidence more than stream data, B is the better first case.

Global demand was 811 kt in 2017, of which 125 kt in Europe (3, section 2). Brief #942 lists US site
volumes for 2023 from EPA data; they were not read again here.

## Boundary

- **Inside:** C5 feed tank, dimerisation reactor with cooling, C5 column, vacuum column, trimer column,
  inhibitor dosing, vacuum system, vent treatment, product tank under nitrogen.
- **Purchased:** C5 cut, inhibitor, nitrogen, steam, power, cooling water.
- **Co-product:** C5 raffinate, one mixed stream. It still holds the isoprene and piperylene, and the patent names
  petroleum resins as a use (1, 12:32–37). This plant sells **no separate isoprene or piperylene**.
- **Waste:** trimer-rich residue, to fuel without a credit (**ASSUMED**).
- **Emissions:** treated vent gas; amounts **OPEN**. The Litvínov design sends vents to a catalytic oxidiser and
  expects no process wastewater (8).
- **Outside:** cracker, depentaniser, recovery of isoprene and piperylene, use of the DCPD.

| Basis | Value | Status |
| --- | --- | --- |
| Capacity | 15 kt/a over 8,000 h/a, 1.9 t/h | **ASSUMED**; Litvínov is designed for 20.9 kt/a of the 94% grade (8) |
| C5 cut needed | 111 kt/a, 13.8 t/h | *Calculated* |
| Location | North-west Europe, next to a naphtha cracker | **ASSUMED** |

Co-product allocation is **OPEN**. It matters: the raffinate is 85% of the output by mass.

## Can the library supply the feed?

**Not today.** No process exports a C5 cut with cyclopentadiene in it.

| Process | What it records | Consequence |
| --- | --- | --- |
| [`ethylene-naphtha-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylene-naphtha-1/DESIGN.md) | Raw pyrolysis gasoline, with isoprene standing for all C5 non-aromatics (D-005) | No CPD, and no separate C5 cut |
| [`pygas-hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/pygas-hydrotreating-1/DESIGN.md), C5 cut | Leaves after hydrogenation | The dienes are gone |
| `pygas-hydrotreating-1`, C9+ cut | 12.6 t/h with 12.5 wt% DCPD, so about 1.6 t/h of DCPD | **Not this feed, but a lead**: its DCPD is already dimerised. Its other C9+ species are lumped (D-003) |

This brief therefore buys the C5 cut with the patent's analysis. For scale only: brief
[#1057](1057-isoprene.md) puts the cracker's C5 lump at 120 kt/a. If it had that analysis, it would give about
16 kt/a of product (*calculated*). To link the two, `ethylene-naphtha-1` needs a depentaniser and resolved C5
species. Taking C5 out before `pygas-hydrotreating-1` would also change that unit's feed and hydrogen demand.

`coverage.yaml` and `chemicals.yaml` have no entry for DCPD or cyclopentadiene.

### Who owns what

| Step | Owner |
| --- | --- |
| C5 cut to DCPD and C5 raffinate | **#1321, this brief** |
| DCPD to cyclopentene, with cyclopentadiene inside that plant | [#942](942-cyclopentadiene-cyclopentene.md) |
| Isoprene and piperylene from the C5 raffinate | New issue, as proposed in [#1057](1057-isoprene.md) |
| DCPD to hydrocarbon resin | [#1523](1523-hydrocarbon-resins.md) |

This is the split proposed in briefs #942 and #1057. A maintainer still has to confirm it. Brief #942 buys crude DCPD with
90.2 wt% DCPD and 1.9 wt% trimer. The crude here has 88.8% and 5.2%, so it is close but not equal.

## How the process works

1. **Heat soak.** Hold the C5 cut at 90 °C for 4 h. About 90% of the CPD dimerises (1, 12:3–9).
2. **Take off the C5.** Atmospheric column, 10 theoretical plates, 120 °C at the bottom, reflux ratio 0.5. The bottoms hold
   about 70% DCPD (1, 12:14–22).
3. **Strip the rest.** Vacuum column at 35 Torr (4.7 kPa), 10 plates, 120 °C at the bottom, reflux ratio 0.5. The bottoms
   are crude DCPD (1, 12:25–32).
4. **Remove the trimer (ASSUMED).** Distil DCPD overhead under vacuum and leave the trimer in the residue. Add inhibitor.

```text
2 C5H6 ⇌ C10H12                  wanted, exothermic
C5H6 + C5H8 → C10H14             codimers with isoprene or piperylene
C10H12 + C5H6 → C15H18           trimer
```

**Why step 4?** The patent's crude contains 5.2 wt% trimer (1, Table 2, conduit 18); the grade allows 0.1%.
The patent does not sell this crude but cracks it. The Litvínov plant also ends with a column that corrects
colour, trimer and peroxides (3, section 3).

**Do not heat too much.** Codimers rise with temperature, time and conversion (9, p. 17). One study cited there
suggests 75–110 °C for the dimerisation (9, p. 19). The patent does not state the reactor pressure (**OPEN**).
It must keep the C5 liquid at 90 °C.

**Is 90% conversion plausible?** Yes. A published second-order rate for a C5 cut, k = 1.9 × 10⁶ exp(−68.6 kJ/mol / RT)
L/(mol s) (9, Table 2.8, p. 33), gives 84% or 91% after 4 h, depending on whether the rate counts dimers formed or
CPD consumed (*calculated*, density 650 kg/m³ **ASSUMED**). The original kinetic paper was not read.

## Mass balance per tonne

Basis: Example 4 and Tables 1 and 2 (1), per 1,000 parts of C5 cut, scaled by 7.374. Both overheads are found by
difference. Step 4 assumes that 95% of the DCPD and all lighter components go overhead, and that 99% of the
trimer goes to the residue.

| kg/t product | C5 cut in | C5 raffinate | Product | Residue |
| --- | ---: | ---: | ---: | ---: |
| C3 and C4 | 147.5 | 147.5 | – | – |
| C5 without CPD | 5,640.8 | 5,553.1 | 6.6 | – |
| CPD | 1,032.3 | 88.5 | – | – |
| C6 and heavier | 405.6 | 404.4 | 1.1 | – |
| DCPD | 147.5 | 64.9 | 933.1 | 49.1 |
| Propenylnorbornene (a codimer) | – | 13.3 | 31.0 | – |
| Other codimers | – | **−5.5** | 27.7 | – |
| Trimer | – | 1.5 | 0.6 | 56.9 |
| **Total** | **7,373.7** | **6,267.6** | **1,000.0** | **106.0** |

Totals can differ by 0.1 from the sum of the rows because of rounding. Inhibitor, at most 0.2 kg/t, is left out.

**The −5.5 kg/t of other codimers in the raffinate is not physical.** It is −0.75 parts per 1,000 parts of cut:
−0.60 in the first overhead and −0.15 in the second. The patent's figures give 3.0 parts in the reactor outlet, 3.6 in
the first bottoms and 3.75 in the crude.

- **Rounding does not explain it.** The printed 0.3 wt% allows at most 3.5 parts in the reactor outlet, but the printed
  2.5 wt% needs at least 3.7 parts in 150 parts of crude. The crude flow would have to be below about 143 parts.
- **The cause is OPEN.** Codimers could form in the columns at 120 °C, or an analysis or flow could be off. The patent
  does not say.
- **Its effect:** adding codimers to one line would show +7.7 kg/t and hide the problem. The product figures use the crude
  analysis directly, so they do not change. The raffinate analysis is uncertain by at least this amount.

The first overhead alone also gives −0.2 parts of propenylnorbornene and −0.4 parts of trimer. Those two do lie within
the rounding of the printed analyses, and both are positive in the combined raffinate.

### Does it close?

| Overall check, cut in against all outlets | In, kg/t | Out, kg/t | Closure |
| --- | ---: | ---: | ---: |
| Total mass | 7,373.7 | 7,373.7 | 100.0%, by construction |
| CPD, free or bound | 1,179.8 | 1,227.2 | **104.0%** |
| All C5 dienes (CPD, isoprene, piperylene), free or bound | 2,617.7 | 2,617.7 to 2,665.1 | 100.0 to 101.8%, **bounds only** |
| Carbon | 6,372 | 6,373 to 6,377 | 100.0 to 100.1%, **weak check** |

- **Total mass proves little.** The overheads are differences, and the patent's analyses add up to 100%.
- **CPD does not close.** This counts DCPD and trimer fully and codimers at 49%. The outlets are 158.7 kg/t in the
  raffinate, 962.5 in the product and 106.0 in the residue. Rounding can explain at most 3.0 of the 6.4 parts per 1,000 in
  excess, so **an excess of at least 25 kg/t is unexplained**.
- **Measured C5-diene closure is OPEN.** The cut brings 885 kg/t of isoprene and 553 kg/t of piperylene (*calculated* from 1,
  Table 1), but the patent reports the C5 after the reactor as one lump. The bounds depend on how much of the lost
  C5 was isoprene or piperylene; that all codimers contain one of these two is **ASSUMED**. That loss is 81 kg/t, while the codimers need only 34 kg/t of diene. If all of it was diene, the balance closes at 100.0%; if
  only the codimers used diene, at 101.8%.
- **The two gaps match:** 47 kg/t too much CPD and 47 kg/t too much C5 lost. They must, because total mass is forced to close. The
  patent's split between CPD and other C5 may be wrong, but that is a guess.
- **Carbon hides this error,** because all C5 species have a similar carbon content, 83 to 91 wt%. C3–C4 is counted as C4H8 and C6 and
  heavier as benzene (**ASSUMED**). Both pass through unchanged, so this choice hardly matters.

A process entry needs a C5-resolved analysis of the raffinate before these figures are used for design.

**Does the product meet the grade?** *Calculated*: DCPD 93.3 wt%, codimers 5.9%, trimer 0.06%. These pass. The
table reports no CPD in the crude. C6 and heavier is 0.11%, or 1,100 ppm, and the share of benzene is unknown, so the
**benzene limit is not shown to be met**. Sulfur, water, peroxides and colour are **OPEN**.

**Yield.** Of the CPD and DCPD in the cut, 83% ends up as DCPD in the crude and 79% as DCPD in the product.

**What if the trimer column does worse or better?**

| DCPD recovered in step 4 | C5 cut, kg/t | Residue, kg/t | DCPD in product |
| ---: | ---: | ---: | ---: |
| 90% | 7,754 | 163 | 93.0% |
| **95%, base case** | **7,374** | **106** | **93.3%** |
| 99% | 7,095 | 64 | 93.6% |

The result depends far more on the CPD content of the cut than on this column. Another published C5 cut holds
13.1% CPD (9, Table 2.3, p. 16), against 14.0% here.

**The raffinate still contains 1.4 wt% CPD.** That is too much for polymer-grade isoprene, for which brief #1057
quotes a limit of 1 ppm. The isoprene plant must remove the rest.

## Energy

**Utilities for route A are OPEN.** What can be said:

| Item | Value | Basis |
| --- | --- | --- |
| Heat released in the soak | 0.54 GJ/t | *Calculated* from 75 kJ/mol of dimer (9, p. 11); other reactions left out |
| Heat removed in the three condensers | about 4 GJ/t | *Calculated* from the reflux ratios; DCPD 38.5 kJ/mol (9, Table 1.1, p. 1, which gives no temperature). **ASSUMED**: 0.37 MJ/kg for both C5 overheads, reflux ratio 1 in step 4, and that overhead counted as pure DCPD. For scale only |
| Route B: steam | about 4.2 t/t | *Calculated* from 10 t/h, 25 t/h of feed and 20.9 kt/a of the 94% grade (8) |
| Route B: cooling water | about 205 m³/t | *Calculated* from 490 m³/h (8), taken to be the DCPD unit's share |

The route B figures come from a 2008 environmental filing, 14 years before start-up, and assume 8,760 h/a, as that filing's
annual feed does. The same filing gives 1,600 MWh/a of power, but for the DCPD unit and a C9 unit together.
**Do not use route B's steam for route A**: it evaporates benzene and toluene as well as C5.

## Hazards

**Not assessed.** A hazard study must take up at least these points.

| Hazard | What the sources say | OPEN |
| --- | --- | --- |
| Runaway dimerisation | Releases 75 kJ/mol; poor heat removal in storage can end in an explosion (9, p. 11). Our soak would heat the cut by about 36 K without cooling (*calculated*, 2.0 kJ/(kg K) **ASSUMED**) | Rate at higher temperature, relief sizing, C5 cut storage time |
| DCPD decomposition and polymerisation | Can polymerise when heated for long or contaminated, and rupture a closed vessel (10). One sample gave its first exothermic peak near 167 °C; a study cited there saw one near 124 °C, **close to the 120 °C of the column bottoms** (9, p. 53) | Onset in our residue; hot-surface limits for the reboilers |
| Peroxides | DCPD can form explosive peroxides in air (10), and CPD in storage (11). The Litvínov design doses inhibitor into the condensers and keeps nitrogen on the tanks (8) | Test interval and limits for the raffinate |
| Fire | Flash point of DCPD 32 °C (10); the C5 streams are far more volatile | Area classification |
| Vacuum columns | Air leaking in brings oxygen to warm DCPD (engineering judgement) | Oxygen monitoring |
| Exposure | The C6 and heavier part may contain benzene | Benzene content of the cut |

Pure DCPD melts near 32–34 °C, while commercial grades are mostly liquid (3, section 1; 9, Table 1.1). Lines may need heat tracing.

## Needed before a process entry

**Decisions by a maintainer**

1. Confirm the split with #942, #1057 and the new C5 issue.
2. Choose route A, or route B on the strength of the Litvínov evidence.
3. Decide how to allocate between DCPD and raffinate.

**Data**

1. A C5-resolved cracker stream, including benzene, sulfur and acetylenes.
2. Kinetics for DCPD, codimers with isoprene and piperylene, and trimer, from the original papers.
3. Vapour–liquid data for DCPD with codimers and trimer at 2 to 12 kPa, to replace the assumed step 4.
4. Reactor pressure and cooling concept, and how long the crude can stay at 120 °C.
5. Steam, power, cooling water and vent flow for route A, from a plant or a simulation.
6. A user and a specification for the raffinate, and a disposal route for the residue.

**Next deliverable:** a block flow diagram with a stream table for 1.9 t/h of product, using the balance above.

## Calculation

```python
# python3 dcpd.py; no packages needed
C, H = 12.011, 1.008
M = {"CPD": 5*C + 6*H, "DCPD": 10*C + 12*H, "CODIMER": 10*C + 14*H}
KEYS = ("C3-C4", "C5", "CPD", "C6+", "PN", "DCPD", "CODIMER", "TCPD")
# US 5,321,177: wt% in Table 1 (feed) and Table 2 (conduits 14, 16, 18); parts from Example 4
feed = dict(zip(KEYS, (2.0, 41+13+12+7.5+3, 14.0, 5.5, 0, 2.0, 0, 0)))
s14 = dict(zip(KEYS, (2.0, 75.4, 1.2, 5.5, 0.6, 14.2, 0.3, 0.8)))
s16 = dict(zip(KEYS, (0, 9.5, 0.5, 10.4, 3.1, 70.5, 1.8, 4.2)))
s18 = dict(zip(KEYS, (0, 0.6, 0, 0.1, 2.8, 88.8, 2.5, 5.2)))
parts = lambda s, flow: {k: s[k]*flow/100 for k in KEYS}
minus = lambda a, b: {k: a[k] - b[k] for k in KEYS}
total = lambda s: sum(s.values())
half = M["CPD"]/M["CODIMER"]                       # CPD share of a CPD + C5H8 codimer
units = lambda s: s["CPD"] + s["DCPD"] + s["TCPD"] + half*(s["PN"] + s["CODIMER"])

F, R, B1, B2 = parts(feed, 1000), parts(s14, 1000), parts(s16, 200), parts(s18, 150)
hi = lambda s, k, flow: (s[k] + 0.05)*flow/100     # largest value that rounds to the printed one
lo = lambda s, k, flow: (s[k] - 0.05)*flow/100
top1, top2 = minus(R, B1), minus(B1, B2)           # overheads by difference
raff = {k: top1[k] + top2[k] for k in KEYS}
print("totals", total(F), total(R), total(B1), total(B2))
print("CPD conversion", 1 - R["CPD"]/F["CPD"], "CPD units", units(F), units(R), units(R)/units(F))
print("lost: CPD", F["CPD"]-R["CPD"], "C5", F["C5"]-R["C5"],
      "made", {k: round(R[k]-F[k], 2) for k in KEYS[4:]})
print("top 1", {k: round(v, 2) for k, v in top1.items()})
print("top 2", {k: round(v, 2) for k, v in top2.items()})
for q in KEYS[4:]:
    print("printed range, parts", q, "outlet", [round(f(s14, q, 1000), 2) for f in (lo, hi)],
          "bottoms 1", [round(f(s16, q, 200), 2) for f in (lo, hi)],
          "crude", [round(f(s18, q, 150), 2) for f in (lo, hi)])
print("crude flow at which codimer rounding would suffice", hi(s14, "CODIMER", 1000)/lo(s18, "CODIMER", 1))
print("largest rounding error in CPD units, parts", 0.5*2 + 0.5*3 + 0.5*half*2, "excess", units(R)-units(F))
# C5 dienes (CPD, isoprene, piperylene), free or bound; the outlet does not resolve the C5
bound = (1 - half)*(R["PN"] + R["CODIMER"])        # isoprene or piperylene inside codimers
d_in = units(F) + 120 + 75
for n, lost in (("only codimers use diene", bound), ("all C5 lost is diene", F["C5"] - R["C5"])):
    d_out = units(R) + bound + 195 - lost
    print("C5 dienes:", n, "in", d_in, "out", d_out, "%", 100*d_out/d_in)
# Carbon: C3-C4 and C6+ are unchanged across the reactor and taken as C4H8 and benzene (ASSUMED)
cf = lambda c, h: c*C/(c*C + h*H)
c_in = 20*cf(4, 8) + 410*cf(5, 12) + 130*cf(5, 10) + (120+75+30)*cf(5, 8) + 160*cf(5, 6) + 55*cf(6, 6)
made = (R["DCPD"]-F["DCPD"]+R["TCPD"])*cf(5, 6) + (R["PN"]+R["CODIMER"])*cf(10, 14)
for n, h in (("diene", 8), ("paraffin", 12)):
    d = made - 128*cf(5, 6) - 11*cf(5, h)
    print("carbon: C5 lost as", n, "kg/t in", 7.3737*c_in, "out", 7.3737*(c_in + d), "%", 100*(c_in + d)/c_in)

def finish(r_dcpd, r_trimer=0.99):
    """ASSUMED column: r_dcpd of the DCPD overhead, r_trimer of the trimer to residue."""
    P = dict(B2); P["DCPD"] *= r_dcpd; P["TCPD"] *= 1 - r_trimer
    return P, minus(B2, P)

for r in (0.90, 0.95, 0.99):
    P, W = finish(r); k = 1000/total(P)
    print(f"\nrecovery {r}: cut {k*1000:.1f} tops1 {k*800:.1f} tops2 {k*50:.1f} crude {k*150:.1f} "
          f"residue {k*total(W):.1f} closure {k*(1000 - total(raff) - total(W)) - 1000:.6f}")
    print("  product wt%", {q: round(100*v/total(P), 3) for q, v in P.items()})
    print("  dimers wt%", 100*(P["DCPD"]+P["PN"]+P["CODIMER"])/total(P),
          "overall DCPD yield", P["DCPD"]/units(F), "crude", B2["DCPD"]/units(F))
    if r == 0.95:
        for n, s in (("feed", F), ("raffinate", raff), ("product", P), ("residue", W)):
            print("  kg/t", n, {q: round(k*v, 1) for q, v in s.items()}, "sum", round(k*total(s), 1))
        us = {n: k*units(s) for n, s in (("feed", F), ("effluent", R), ("raff", raff), ("prod", P), ("res", W))}
        print("  CPD units kg/t", {n: round(v, 1) for n, v in us.items()})
        q = (F["CPD"]-R["CPD"])/M["CPD"]/2*75      # MJ per 1000 kg of cut, 75 kJ/mol dimer
        print("  soak heat MJ/t", k*q, "adiabatic K", q/2.0)         # 2.0 kJ/(kg K) ASSUMED
        c1, c2, c3 = 800*1.5*.37, 50*1.5*.37, total(P)*2*38.5/M["DCPD"]   # 38.5 kJ/mol: source 9
        print("  condensers GJ/t", [round(k*x/1000, 2) for x in (c1, c2, c3)], k*(c1+c2+c3)/1000)
        print("  15 kt/a: cut kt/a", 15*k, "t/h", 15e3/8000*k, "raffinate kt/a", 15*k*.85)
        print("  from 120 kt/a cut", 120/k)
import math
kr = 1.9e6*math.exp(-68600/8.314/363.15); c0 = 0.14*650/M["CPD"]     # 650 g/L ASSUMED
for n in (1, 2):
    x = n*kr*c0*4*3600; print("rate convention", n, "k", kr, "C0", c0, "conversion", x/(1+x))
```

## Sources

Accessed 2026-12-31. Facts are restated in our own words; no text, table or figure is copied. For the sources marked †,
no open licence was confirmed or the licence is restrictive, so only single facts are cited.

1. [US 5,321,177](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5321177) (Maruzen Petrochemical, 1994),
   high-purity dicyclopentadiene from C5 fractions. **Main source.** Columns 9–16 read on the page scan.
2. ORLEN, [Dicyclopentadiene (DCPD)](https://www.orlen.pl/en/for-business/products/petrochemical-products/others/DCPD),
   specification table read.†
3. Herink et al. (2022), [New Technology for Production of Dicyclopentadiene and Methyl-Dicyclopentadiene](https://pmc.ncbi.nlm.nih.gov/articles/PMC8879680/),
   *Polymers* 14, 667. CC BY 4.0. Read in full. Written by the plant's owner and its research partner.
4. Adhesives & Sealants Industry, 16 July 2019,
   [Goodyear Chemical expands capacity for ultra-high-purity dicyclopentadiene](https://www.adhesivesmag.com/articles/97065-goodyear-chemical-expands-capacity-for-ultra-high-purity-dicyclopentadiene).†
5. Chemical Engineering, [Zeon to increase dicyclopentadiene production capacity](https://www.chemengonline.com/zeon-to-increase-dicyclopentadiene-production-capacity/).†
6. Chemical Engineering, October 2022,
   [Orlen Unipetrol commissions dicyclopentadiene production unit](https://www.chemengonline.com/orlen-unipetrol-commissions-dicyclopentadiene-production-unit/).†
7. [US 11,739,034](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11739034) (SABIC, 2023), recovery of
   isoprene and cyclopentadiene from pyrolysis gasoline. Columns 5–12 read on the page scan.
8. Unipetrol RPA (2008), environmental impact documentation for the DCPD and C9 units at Litvínov, Czech EIA record
   [OV4076](https://portal.cenia.cz/eiasea/detail/EIA_OV4076?lang=en), file `OV4076_dokumentace.doc`, in Czech.† Used: the
   sections on capacity, the DCPD process, inputs (raw materials, energy, water) and outputs. Read as extracted
   text, so page numbers are not given.
9. Sesli Uysal (2023), [Process development for the production of dicyclopentadiene from pyrolysis gasoline](https://open.metu.edu.tr/handle/11511/105478),
   thesis, Middle East Technical University. CC BY-NC-ND 4.0.† Chapters 1 and 2 read, and the thermal analysis in
   section 4.1. Its kinetic values and C5 analysis come from papers not read here.
10. NOAA CAMEO Chemicals, [dicyclopentadiene](https://cameochemicals.noaa.gov/chemical/3179).
11. NOAA CAMEO Chemicals, [cyclopentadiene](https://cameochemicals.noaa.gov/chemical/25015).

**Leads, not read.** Nothing here comes from these chapters:

- Kirk-Othmer, [Cyclopentadiene and Dicyclopentadiene](https://doi.org/10.1002/0471238961) (the link is to the encyclopedia);
- Ullmann, [Cyclopentadiene and Cyclopentene](https://doi.org/10.1002/14356007.a08_227.pub2);
- Ullmann, [Resins, Synthetic](https://doi.org/10.1002/14356007.a23_089.pub2).

**Not reached.** Google Patents refused automated access, so patents were read at the US patent office instead.
