---
stage: design-brief/v1
issue: 1251
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: electrical equipment
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Superconducting wire: multifilament Nb-Ti in copper

[Issue #1251](https://github.com/ChemE-as-Code/process-library/issues/1251) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

**Proposal: model niobium-titanium (Nb-Ti) wire in a copper matrix, from purchased alloy bar to tested wire on a spool.**
The reference is the outer-layer strand of the Large Hadron Collider (LHC) dipole magnets, 0.825 mm in diameter.

Per 1,000 kg of wire (233.7 km, *calculated* below):

- **366 kg of Nb-Ti, 22 kg of niobium sheet and 1,402 kg of copper** go in.
- **About 790 kg leaves as scrap or in spent acid.** Of this, 331 kg is clean copper end pieces.
- **Yield is the main lever.** The model turns 67% of the purchased Nb-Ti into wire. Totals for the whole LHC
  programme give 64–69%.
- **Energy is the weakest part.** Only thermal and mechanical minimums can be calculated. No source gives energy by step.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. "Non-copper" means the Nb-Ti filaments with their
niobium barriers.

## Commercial products and experimental materials

| Conductor | Status | Architecture | Evidence |
| --- | --- | --- | --- |
| **Nb-Ti** | **Commercial, largest tonnage** | Many Nb-Ti filaments in copper | Magnetic resonance imaging (MRI) alone uses about 4,000 t/a, copper included [1]. Nb-Ti is used in more than 90% of superconducting magnets [23, PDF p. 22] |
| **Nb₃Sn** | **Commercial** | Filaments formed by a final heat treatment; the compound is brittle | More than 500 t bought for the ITER fusion project, 2008–2015 [2, p. 7] |
| **REBCO tape** (rare-earth barium copper oxide) | **Early commercial** [2, p. 6] | Thin ceramic layer on a coated metal strip | One maker states about 240 km/a of 12 mm tape [3, slide 9] |
| **Bi-2223 tape** | **Commercial product**, used mainly in demonstration projects [2, pp. 5–6, 9] | Ceramic filaments in silver | Sumitomo sells a bare and several reinforced types [4, slides 4–5] |
| **MgB₂** (powder in tube) | **Early commercial** [2, p. 6] | Powder filaments in nickel, Monel or similar | One maker reports more than 1,400 km delivered for CERN [5, slide 13] |
| MgB₂ by magnesium diffusion | **Experimental** | Magnesium rod in boron powder | Laboratory research [2, p. 6] |
| Iron-based wire | **Experimental** | Powder in a silver sheath | Laboratory research, first demonstrations [2, pp. 6, 15–16] |
| Hydrides at very high pressure | **Experimental** | No conductor | Needs hundreds of GPa; the room-temperature claim is disputed [2, p. 5] |

The status words follow a 2021 review [2]. REBCO, Bi-2223 and MgB₂ evidence comes from the makers' own slides.

**Why Nb-Ti?** It has the largest market, its alloy is ductile and drawn directly to wire [2, p. 6], and it has the best
open production data.

**Why an LHC strand and not MRI wire?** MRI wire is the larger market, but its architecture and yields are hardly published. The
LHC strand has a public specification, and six wire and cable makers delivered about 1,300 t of LHC cable [6, slide 14]. Bruker still
made a close relative, the 1.065 mm inner-layer type, for the US Electron-Ion Collider [7, p. 2]. **Current production of
the 0.825 mm type itself is unverified.** MRI wire is the first variant to add.

## Reference conductor

| Property | Value | Basis |
| --- | --- | --- |
| Diameter, tin-silver coating included | 0.825 ± 0.0025 mm | [8, Table 3.1, p. 21] |
| Copper to non-copper, by volume | 1.95 ± 0.05 | [8, Table 3.1, p. 21]. We count the barrier as non-copper (**ASSUMED**) |
| Filaments | About 6,500, each 6 µm | [8, Table 3.1, p. 21]. CERN slides give 6,400 [6, slide 12] |
| Filament alloy | Nb with 47.0 ± 1.0 wt-% Ti | [10, slide 18] |
| Barrier | Niobium, 4% of the non-copper volume | "About 4%" in a patent for 6 µm filaments [11]. LHC purchases give 3.6–3.9% (*calculated*) |
| Stabiliser | High-purity copper; resistance ratio of at least 150 between room temperature and the cold state | [8, Table 3.1, p. 21] |
| Coating | Tin with 5 wt-% silver | [8, Table 3.1, p. 21]. Thickness 0.5 µm is **ASSUMED** from another accelerator strand [12, slide 9] |
| Twist pitch | 15 ± 1.5 mm, measured after cabling | [8, Table 3.1, p. 21] |
| **Critical current** | **At least 380 A at 9 T and 1.9 K** | [8, Table 3.1, p. 21] |
| Insulation | **None on the wire** | The LHC strand is cabled bare; varnish belongs to the MRI variant |

**The figures agree with each other** (*calculated*). The non-copper area is 0.181 mm². Divided over 6,500 filaments, it
gives 5.95 µm. The critical current gives 2,102 A/mm², and CERN specifies 2,100 A/mm² [6, slide 12].

### Functional unit

**1,000 kg of finished, tested, uninsulated wire on a spool.** The spool itself is excluded.

| *Calculated* | g per metre | kg per 1,000 kg |
| --- | ---: | ---: |
| Nb-Ti | 1.0494 | 245.2 |
| Niobium barrier | 0.0620 | 14.5 |
| Copper | 3.1584 | 738.0 |
| Tin-silver coating | 0.0096 | 2.2 |
| **Wire** | **4.2794** | **1,000** |

**1 km weighs 4.279 kg, and 1,000 kg is 233.7 km.** Densities of the elements are from NIST [9]. Nb-Ti is taken as
6.05 g/cm³, from ideal mixing of 53% Nb and 47% Ti (**ASSUMED**). A published MRI wire supports this: 8.36 kg/dm³ at a
copper ratio of 4 [13, PDF pp. 33, 35] implies 5.96 g/cm³ for its non-copper part.

## Boundary

| Step | In the boundary? | Note |
| --- | --- | --- |
| Niobium and titanium making; melting to alloy | **No**, purchased Nb-Ti bar | CERN also bought alloy and niobium sheet from one supplier [6, slide 14] |
| Cleaning and assembly of the single-core billet | **Yes** | Alloy bar, niobium sheet, copper can |
| Extrusion and drawing to hexagonal rod | **Yes** | |
| Stacking, sealing, compaction and extrusion of the large billet | **Yes** | |
| Drawing, heat treatments, twisting, coating | **Yes** | |
| Testing and spooling | **Yes** | Helium use **OPEN** |
| Acid baths and their treatment | **Yes** | Reagents largely **OPEN** |
| Scrap recycling | **No** | Leaves as a stream without credit (**ASSUMED**) |
| Cabling, magnet winding, cooling plant | **No** | Different products and sites |

## Route

The conditions below come from one patent example for 6 µm wire [11], unless marked. They were not measured on an LHC
production line.

| Step | Condition |
| --- | --- |
| 1. Single-core billet | Alloy core, niobium sheet, copper can. Ends electron-beam welded in vacuum |
| 2. First extrusion | 3 h heating at 650 °C, then from 181 mm to 25.4 mm |
| 3. Rod | End pieces cropped. Cold-drawn to a hexagon 2.62 mm across flats, cut to 803 mm |
| 4. Large billet | Rods and copper stacked in a copper can, sealed, then pressed hot from all sides. Pressing conditions **OPEN** |
| 5. Second extrusion | From 314 mm to 82.6 mm. Temperature **OPEN**; 650 °C is **ASSUMED** |
| 6. Drawing and ageing | 40 h at 375 °C at each of four diameters: 25.4, 16.3, 11.7 and 8.3 mm |
| 7. Final drawing | To 0.825 mm here; to 0.81 mm in the patent. About 20% area reduction per pass [14] |
| 8. Twisting and coating | Twist and coating as specified above. Speeds, bath temperature and position in the sequence **OPEN** |
| 9. Test | Critical current, copper ratio, magnetisation, dimensions |

**Why the barrier and the ageing matter.** Niobium keeps copper and titanium apart; otherwise they form brittle particles
that break the wire [11]. Ageing forms fine titanium particles, which raise the critical current [15].

**One stack or two?** All filaments can be stacked at once, as here, or in two rounds. For filaments of about 5 µm, a US
laboratory study found that one large stack gave the best product [16, PDF p. 7].

## Mass balance

### What sets the yield

| Stage | Yield, by volume | Basis |
| --- | ---: | --- |
| Alloy billet to hexagonal rod | 90% | **ASSUMED** |
| Large billet to finished wire | 72% | Mean of eight production billets, range 65–77% [17, Table 1, PDF p. 5] |

The eight billets were made in 1990 for the US Superconducting Super Collider, a project cancelled in 1993 [23, PDF p. 20]. Their wire was 0.648 mm in diameter with a
nominal copper ratio of 1.8, close to our case. The authors call the yields approximate, because they assumed one billet
size [17, PDF p. 6]. Current yields are **OPEN**.

### Result

All values are *calculated*, in kg per 1,000 kg of wire.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Nb-Ti bar | 366.2 | **Finished wire** | **1,000.0** |
| Niobium sheet | 21.6 | Mixed scrap, rod stage | 67.3 |
| Copper cans, rods and end pieces | 1,401.9 | Mixed scrap, wire stage | 343.3 |
| Tin-silver | 2.2 | Clean copper end pieces | 331.3 |
| | | Copper dissolved in acid | 50.0 |
| **Total** | **1,792.0** | **Total** | **1,792.0** |

The balance closes within rounding. This is by construction: scrap is what the yields leave over. The
[independent check](#check-against-the-lhc-programme) is the real test.

**Assumptions behind it:**

- **Copper dissolved in pickling: 50 kg (ASSUMED).** It counts as part of the 28% loss at the wire stage. No Nb-Ti is dissolved.
- **Copper end pieces: 13.8% of the billet core volume, for both extrusions (ASSUMED).** One patent gives a 36 in can
  [14], another 31.625 in rods [11]. The difference is 13.8% of the rod length.
- **Copper around each rod:** 0.50 volumes per volume of non-copper, from a filament spacing of 0.168 diameters [11].
- **Mixed scrap** has the composition of the rod or the wire. No internal recycling is counted.
- **Tin-silver** is counted without bath losses.

### Sensitivity to yield

| Billet-to-wire yield | Rod-stage yield | Nb-Ti, kg | Niobium sheet, kg | Copper, kg | Nb-Ti reaching the wire |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 65% | 90% | 407 | 24.0 | 1,552 | 60% |
| **72%** | **90%** | **366** | **21.6** | **1,402** | **67%** |
| 77% | 90% | 342 | 20.2 | 1,312 | 72% |
| 85% (**ASSUMED**, optimistic) | 90% | 308 | 18.2 | 1,189 | 80% |
| 72% | 85% | 388 | 22.9 | 1,426 | 63% |
| 72% | 95% | 347 | 20.5 | 1,381 | 71% |

### Check against the LHC programme

CERN's totals allow a test that does not use the yields above.

- **Bought:** 450 t of Nb-Ti and 26 t of niobium sheet [6, slide 14]. A later talk gives 490 t of Nb-Ti [10, slide 18].
- **Delivered:** 2,440 km of inner cable with 28 strands and 4,684 km of outer cable with 36 strands. These are sums over
  the suppliers [6, slides 13–14].
- **Result** (*calculated*): 53.4 m³ of non-copper delivered from 77.4–84.1 m³ bought, so **64–69%**. The model gives 67%.

The check has limits. It leaves out 437 km of smaller cables, which would raise the result. It counts cabling losses and
any spare stock as wire losses, which lowers it. It also ignores the slightly greater length of strand in a cable.

## Energy

| Step | kWh per 1,000 kg of wire | Status |
| --- | ---: | --- |
| Heating the first billet to 650 °C | 56 | *Calculated* minimum |
| Heating the large billet to 650 °C | 115 | *Calculated* minimum |
| Four heat treatments at 375 °C | 220 | *Calculated* minimum, 55 each |
| Drawing from 82.6 to 0.825 mm | 130–250 | *Calculated* ideal work for an **ASSUMED** mean strength of 400–800 MPa |
| Extrusion presses, hot pressing, rod drawing | **OPEN** | |
| Vacuum pumps, welding, cleaning, coating, testing | **OPEN** | |
| *Outside the boundary:* three vacuum arc melts of the alloy | about 1,200 | 1.1 kWh/kg per melt, a **titanium** figure [18] |

The heating values cover the metal only, from 20 °C. They leave out furnace losses, long holding times and heat recovery, so **real use
will be higher**. Copper data are from NIST [19]. Nb-Ti is taken at 0.39 kJ/(kg K), from the Dulong-Petit rule
(**ASSUMED**). The drawing work covers all metal in the billet core. Three melts follow the "at least three" in a patent, which places an
electron-beam melt before them [15].

**One published total is far higher.** A 2005 Finnish thesis, with help from the wire maker Outokumpu, gives 151.4 GJ per tonne
of insulated MRI wire, of which 10.2 GJ is transport [13, PDF pp. 34–35]. The rest equals about 39 MWh/t (*calculated*). The
text does not say whether this is primary or delivered energy, and materials intake is not disclosed. We use it as a
warning about the gap, not as an input.

## Do the metals briefs fit?

| Input | Existing entry | Fit |
| --- | --- | --- |
| Niobium, 216 kg | [Niobium compounds](1196-niobium-compounds.md) | **Right product, grade open.** Its refined ingot is the needed form. The purity there (above 99.9%) is itself ASSUMED. Pentoxide and ferroniobium do not fit |
| Titanium, 172 kg | [Titanium sponge](1163-titanium-sponge.md) | **Right product, grade fit OPEN.** Its reference grade allows up to 0.120% iron. At that maximum, with no iron lost in melting, the sponge brings about 560 ppm into the alloy (*calculated*, worst case) |
| Copper, 1,402 kg | [Primary copper](777-primary-copper-smelting.md) | High-purity, oxygen-free grade needed. Fit not assessed |

The kilograms are *calculated* and include the niobium barrier. The alloy's impurity limits are in ASTM B884. We could not
open it, so its iron limit is **OPEN**, and so is whether this sponge grade is pure enough.

**Background data.** The open activity `niobium` in `lci/open/metals-alloys.yaml` is a possible screening value. It is a
weak match: it mixes 89% ferroniobium with 11% pure niobium and covers climate change only.

## Waste and hazards

| Topic | What we know | OPEN |
| --- | --- | --- |
| **Nitric acid** | The thesis lists 280 kg per tonne of MRI wire [13, PDF p. 35]. If it all dissolved copper, it would take up 106 kg (*calculated*, as pure acid). Our 50 kg of copper needs 132 kg | Use for this wire, acid strength, recovery of copper |
| **Nitrogen oxides** | Dissolving 50 kg of copper in dilute acid releases about 16 kg of NO (*calculated* from 3 Cu + 8 HNO₃ → 3 Cu(NO₃)₂ + 2 NO + 4 H₂O) | Real gas mix, scrubber performance |
| **Hydrofluoric acid** | 5 kg per tonne of MRI wire [13, PDF p. 35]. It brings fluoride into the wastewater | Where it is used, spent-bath composition, exposure limits and handling rules |
| **Spent baths** | Two US titanium-forming samples held 28–60 g/L of titanium and 74–98 g/L of fluoride [20, PDF pp. 473–474]. They show the type of waste, not the amount for Nb-Ti | Volume and composition for Nb-Ti |
| **Solvent** | 30 kg of propanol per tonne of MRI wire [13, PDF p. 35] | Use for this wire, recovery |
| **Metal fines** | Fine titanium ignites easily in air. Water on a large titanium fire can produce explosive hydrogen [21]. Chips from cutting bar and rod need separate, dry-safe collection (**ASSUMED**) | Tests on Nb-Ti fines, amount of fines |
| **Water rules** | US effluent rules have subparts for refractory metals, which include niobium, and for titanium forming [22] | Which rule applies to a copper composite; EU rules |

This route handles **solid bar, sheet and copper, not powder**. Powder hazards are more relevant to MgB₂ and Bi-2223.

## What a Tier 1 entry still needs

1. **A current yield and scrap record** from billet to spool, including end pieces and rod-stage losses.
2. **Metered energy** for both extrusions, hot pressing, drawing and the 160 h of ageing.
3. **Acid and rinse water** per tonne, with copper recovery and gas cleaning.
4. **Alloy specification**, with impurity limits for niobium and titanium.
5. **Alloy melting data** for Nb-Ti, to replace the titanium figure.
6. **The outlet for mixed Nb-Ti/copper scrap.** It holds about a third of the purchased Nb-Ti.
7. **Architecture and yield of a current MRI wire**, the larger market.
8. **Plant capacity and location.**

**Next step, bounded:** ask one wire maker for items 1–3 on a single billet type. If no answer comes, keep this page as a
screening record and do not reserve a process ID.

## Source register

Accessed 30 December 2026. We used facts and our own calculations only. No text, table or figure is copied. "Slide" and "PDF p."
count the pages of the file.

| No. | Source | Read for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [Review of superconducting MRI magnets, PMC5472374](https://pmc.ncbi.nlm.nih.gov/articles/PMC5472374/), introduction | MRI demand | No open licence found; facts only |
| 2 | [*Superconducting materials: Challenges and opportunities for large-scale applications*, arXiv:2106.02825](https://arxiv.org/pdf/2106.02825), 2021, PDF pages | Status of each conductor | As 1 |
| 3 | SuperPower, [workshop slides, CERN, 2025](https://indico.cern.ch/event/1347361/contributions/6308479/attachments/3029135/5346980/2025%20CCA%20presentation_SuperPower_yz.pdf) | REBCO capacity | No licence stated; facts only |
| 4 | Sumitomo Electric, [WAMHTS-2 slides](https://indico.cern.ch/event/319762/contributions/740326/attachments/616138/847798/WAMHTS-2_Sumitomo_Hayashi.pdf) | Bi-2223 products | As 3 |
| 5 | ASG Superconductors, [MgB₂ slides, April 2023](https://indico.cern.ch/event/1264051/contributions/5308484/attachments/2630746/4550077/ASG_MgB2_R_D.pdf) | MgB₂ deliveries | As 3 |
| 6 | L. Oberli (CERN), [slides in French, 10 April 2008](https://indico.cern.ch/event/24304/contributions/1562241/attachments/413948/575172/AFF-OBERLI.pdf) | LHC suppliers, lengths, purchases, strand specification | As 3 |
| 7 | J. Lu et al., [*Characterization of NbTi wires for the electron-ion collider project*, arXiv:2506.05004](https://arxiv.org/pdf/2506.05004) | Recent wire from Bruker | As 1 |
| 8 | [LHC machine description, chapter 3, JINST 3 (2008) S08001](https://jinst.sissa.it/LHC/LHCmachine/ch03.pdf), printed pages | Strand specification | As 1 |
| 9 | NIST, [X-ray mass attenuation tables, Table 1](https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html) | Element densities | US federal data; facts only |
| 10 | A. Ballarino (CERN), [slides, 13 May 2011](https://www.rifs-potsdam.de/sites/default/files/files/presentation_ballarino.pdf) | Alloy composition and mass | As 3 |
| 11 | [US 5,116,429](https://patents.google.com/patent/US5116429A/en), description of the first monofilament and multifilament billets | Route conditions, barrier share, rod spacing | Patent; facts only |
| 12 | M. Thoener (European Advanced Superconductors), [slides, 21 May 2008](https://indico.cern.ch/event/28832/contributions/1643784/attachments/537737/741328/MT_WAMSDO_presentation_CERN_May_2008.pdf) | Coating thickness | As 3 |
| 13 | T. Hartikainen, [*Environmental impacts of superconducting power applications*](https://trepo.tuni.fi/handle/10024/115190), thesis, Tampere University of Technology, 2005, Tables 3.1–3.2 | Energy, acids, MRI wire density | Copyrighted, personal use only; single facts cited |
| 14 | [US 6,932,874](https://patents.google.com/patent/US6932874B2/en), background section | Can length, drawing passes | As 11 |
| 15 | [US 5,230,748](https://patents.google.com/patent/US5230748A/en), background section | Melting sequence, purpose of ageing | As 11 |
| 16 | R. M. Scanlan et al., [LBL-21230](https://www.osti.gov/servlets/purl/7194184), 1986 | Single stack against double stack | US government-funded report; facts only |
| 17 | D. Christopherson et al., [SSCL-366](https://www.osti.gov/servlets/purl/5730723), March 1991 | Billet yields | As 16 |
| 18 | F. H. Froes, [Advanced Materials & Processes, February/March 2018, p. 25](https://static.asminternational.org/amp/201802/25/) | Melting energy for titanium | No open licence found; single fact |
| 19 | NIST Chemistry WebBook, [copper, solid phase](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7440508&Mask=2) | Heat content of copper | Copyright notice on the compilation; facts only |
| 20 | US EPA, [*Development Document, Nonferrous Metals Forming*, vol. II](https://19january2021snapshot.epa.gov/sites/static/files/2017-04/documents/nfmf_dd_1986_vol-2.pdf), 1986, Table V-171. Read from scanned text | Spent titanium baths | US federal work |
| 21 | US Chemical Safety Board, [AL Solutions case study](https://www.csb.gov/assets/1/20/Final_Case_Study_7.161.pdf), on a 2010 metal dust explosion | Titanium fines | US federal work |
| 22 | [40 CFR Part 471](https://extapps.dec.ny.gov/fs/projects/spdes/eCFR40CFRPart471.pdf), copy held by New York State; version not checked against the current rule | Scope of water rules | US federal regulation |
| 23 | P. J. Lee and B. Strauss, [*Nb-Ti: from beginnings to perfection*](https://fs.magnet.fsu.edu/~lee/superconductor-history_files/Centennial_Supplemental/11_2_Nb-Ti_from_beginnings_to_perfection-fullreferences.pdf), authors' version of a 2011 book chapter | Market position, history | For academic use only; facts cited |

Atomic weights are from [CIAAW](https://ciaaw.org/abridged-atomic-weights.htm).

**Not read, no values used:** Superconductors (Ullmann), Superconductivity and Superconductors (Kirk-Othmer), and
[Ceramics, Electronic (Ullmann)](https://doi.org/10.1002/14356007.a06_079.pub2), all named in the issue.

**Could not be reached, left OPEN:** ASTM B884 (preview not found), the CERN document server (bot check), the CERN
strand paper on core.ac.uk (refused), reports on eScholarship, a Nb-Ti melting paper at Springer and OSHA's dust pages
(all three excluded crawlers), and the current federal text of 40 CFR (block page).

## Calculation script

This reproduces the wire composition, the mass balance and the sensitivity table. It needs Python only.

```python
from math import pi, sqrt

CU, NB, TI, SN, AG = 8.96, 8.57, 4.54, 7.31, 10.5  # g/cm3 [9]
NBTI = 1 / (0.53 / NB + 0.47 / TI)                 # ideal mixing
COAT = 1 / (0.95 / SN + 0.05 / AG)
BAR, SPACING, END = 0.04, 0.168, 0.138             # barrier, filament spacing, end pieces


def wire(d=0.825, coat=0.0005, ratio=1.95):
    """Grams per metre of each material (mm2 equals cm3/m)."""
    full, bare = pi / 4 * d**2, pi / 4 * (d - 2 * coat) ** 2
    nc = bare / (1 + ratio)
    return {"NbTi": nc * (1 - BAR) * NBTI, "Nb": nc * BAR * NB,
            "Cu": nc * ratio * CU, "SnAg": (full - bare) * COAT}


def balance(y_wire=0.72, y_rod=0.90, pickled=50.0):
    w = wire()
    out = {m: 1000 * v / sum(w.values()) for m, v in w.items()}
    vol = out["NbTi"] / NBTI + out["Nb"] / NB + out["Cu"] / CU
    core = vol / y_wire                            # litres of billet core
    f = 1 + (core - vol - pickled / CU) / vol      # wire plus wire-stage scrap
    nbti, nb, cu = out["NbTi"] * f, out["Nb"] * f, out["Cu"] * f + pickled
    nc = nbti / NBTI + nb / NB
    jacket = (sqrt(3) / 2 * (1 + SPACING) ** 2 / (pi / 4) - 1) * nc * CU
    ends = END * CU * (core + (nc + jacket / CU) / y_rod)
    feed = {"NbTi": nbti / y_rod, "Nb": nb / y_rod,
            "Cu": jacket / y_rod + cu - jacket + ends, "SnAg": out["SnAg"]}
    scrap = {"rod": (nbti + nb + jacket) * (1 / y_rod - 1),
             "wire": (f - 1) * (1000 - out["SnAg"]), "ends": ends, "pickled": pickled}
    assert abs(sum(feed.values()) - 1000 - sum(scrap.values())) < 1e-6
    return feed, scrap


print(wire())
for y_wire, y_rod in [(.72, .90), (.65, .90), (.77, .90), (.85, .90), (.72, .85), (.72, .95)]:
    print(y_wire, y_rod, *balance(y_wire, y_rod))
```
