---
stage: design-brief/v1
issue: 1196
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: nonferrous metallurgy
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Niobium and niobium compounds · alloy, pentoxide and refined ingot

[Issue #1196](https://github.com/ChemE-as-Code/process-library/issues/1196) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not
assessed*. The coverage entry is unranked. There is no process folder. Site, capacity
and geography are **OPEN**. Numbers in parentheses refer to the source register.
Calculations are for screening only. Ullmann and Kirk-Othmer are reading pointers only.

## Which product comes first?

The [ferroniobium brief](785-ferroniobium.md) already selects aluminothermic
reduction of refined pyrochlore concentrate with hematite for the steel alloy.
For the first **additional** reference, take **refined niobium ingot from purchased
pentoxide** (**ASSUMED**). This covers the smaller pure-metal and Nb-base
alloy market alongside the existing steel-alloy brief. The reported use shares
do not establish ingot demand alone. Commercial melting practice is documented
(3), and a purchased oxide assay lets us balance the reduction independently of the ore mix
and the split of extraction burdens between Nb and Ta. Feed limits on Ta and W
matter because electron-beam melting leaves these impurities behind (3).

| Product at gate | Route | Demonstrated scale | Contained Nb (wt-%) |
| --- | --- | --- | ---: |
| Ferroniobium | Pyrochlore concentrate, iron oxide and Al | Commercial Araxá batches of about 11 t alloy (1) | 66 typical (1) |
| High-purity Nb₂O₅ | Columbite/tantalite concentrate through HF digestion, solvent extraction and calcination | Industrial separation in mixer-settlers (2). Matched plant throughput **OPEN** | >69.83 calculated for >99.9 wt-% Nb₂O₅, both excluding loss on ignition (up to 0.4%, Table IV note) (2, 5) |
| Refined metal | Nb₂O₅ reduction with Al, then repeated vacuum electron-beam melting | Commercial furnaces capable of 300–500 mm diameter ingots (3) | >99.9 **ASSUMED** pending a verified assay |

These grade examples and equipment sizes come from separate reports. A matched
campaign for the proposed boundary remains **OPEN**. For 1 kg contained Nb,
divide 1 kg by the Nb mass fraction. Pure pentoxide contains
2 × 92.906 / (2 × 92.906 + 5 × 15.999) ≈ 0.6990 kg Nb/kg (5).
Multiplying by 0.999 gives the oxide grade threshold above, counting only Nb
in the pentoxide. Thus 1 kg Nb corresponds to about 1.431 kg pure oxide,
1.515 kg typical alloy or at most 1.002 kg of the assumed metal grade (calculated).

USGS estimates **110,000 t of contained Nb** mined worldwide in 2024 (6).
That gives 0.11 Mt/a, in the **<1 Mt/a** coverage band. The mine total spans
all uses. Two historical estimates give context on a contained-Nb basis.

- In 2000, worldwide use of high-purity Nb₂O₅ was about 400–500 t (2),
  equivalent to about **280–350 t Nb** using the pure oxide fraction above.
- In 2001, Wojcik (3) reported that **1–2%** of Nb went into pure metal or
  niobium-base alloys and **over 95%** into steel and nickel alloys as additions.

These historical shares cannot establish 2024 product tonnages. Adding oxide
consumed in metal production to the resulting ingot would count the same Nb twice.

## Concentrate to oxide

For a separate oxide model, select the fluoride route (**ASSUMED**, 2).
Grind the concentrate, dissolve it in HF, adjust acidity with sulfuric acid
and filter. Extract Nb and Ta into methyl isobutyl ketone (MIBK). Strip Nb
with dilute H₂SO₄ at 3–8 N acidity, leaving Ta in MIBK (2). Inventory the
dilute strip acid separately from the sulfuric acid used for feed adjustment.
Polish the liquor by a second extraction. Precipitate hydrated
oxide with ammonia, filter, dry and calcine. Track Ta-rich solvent separately
for Ta recovery. Record fluoride-bearing filter cake, raffinate, wash water
and scrubber liquor separately for treatment (**ASSUMED** stream split).
Solvent losses, acid recycle, calciner heat and Ta allocation are **OPEN**.

## Oxide to ingot boundary

Proposed gate choices are **ASSUMED**. The production sequence follows (3).

| Stage | Inside | Outside |
| --- | --- | --- |
| Charge | Receive, weigh and mix assayed dry Nb₂O₅ and Al powder | Mining, oxide train above and Al manufacture |
| Reduction | Ignite batch, separate crude metal from alumina-rich slag, prepare furnace feed | Alternative carbothermic route and FeNb shop |
| Refining | Vacuum pumping, electron-beam remelts, cooling and ingot inspection | Rolling, alloying, powder production and use |
| Residues | Weigh slag, collected dust, condensate and rejected metal at gate | External recovery or disposal |

For the life-cycle inventory, start with the ideal reaction (calculated by atom balance).

**3 Nb₂O₅ + 10 Al → 6 Nb + 5 Al₂O₃**

At complete conversion and recovery (**ASSUMED**), Al demand is
10 × 26.982 / (6 × 92.906) = **0.484 kg Al/kg contained Nb** (5, calculated).
This excludes iron oxide reduction. Actual Al excess, Nb retained in slag
and remelt losses require paired charge and outlet assays. Meter electricity
for preparation, beam power, vacuum and cooling per kg Nb in accepted ingots.
Furnace ratings alone give no specific consumption. Pass count, operating
time, yield and metered kWh remain **OPEN**.

**OPEN — residue radioactivity.** Uranium and thorium partitioned into
pyrochlore-derived FeNb slag at Oka (7). Obtain site-specific activity
measurements for beneficiation residues, slag and any carryover into oxide
processing before assigning treatment or reuse. The Oka findings cannot
establish activity in purchased-oxide reduction slag.

## Source register

Source 4 is a reading pointer only. Reuse is
limited to cited facts and independent calculations. No republication
licence for the underlying material is assumed.

1. CBMM, Paraiso Filho and de Fuccio, [Araxá plant account](https://niobium.tech/-/media/NiobiumTech/Attachments-Biblioteca-Tecnica/NT_Mining-ore-preparation-and-ferroniobium-production-at-CBMM.pdf), pp. 130–132, Table IX, via the [#785 calculation](785-ferroniobium.md).
2. Okada (Mitsui Mining & Smelting), [Special niobium oxides](https://assets.niobium.tech/-/media/niobiumtech/attachments-biblioteca-tecnica/nt_manufacturing-of-special-niobium-oxides-for-optical-and-ceramic-applications.pdf), introduction, solvent extraction flow diagram and Table IV with note. Hosted by CBMM / Niobium Tech.
3. Wojcik (Wah Chang, 2001), [Processing and properties of niobium alloys](https://www.niobium.tech/-/media/niobiumtech/attachments-biblioteca-tecnica/nt_thermomechanical-processing-and-properties-of-niobium-alloys.pdf), abstract and PDF p. 2, reduction and melting. Hosted by CBMM / Niobium Tech.
4. Sharma, Chakraborty and Bose (1996), Journal of Alloys and Compounds, [Nb–Al conversion by electron-beam melting](https://www.sciencedirect.com/science/article/pii/0925838895020888), [DOI 10.1016/0925-8388(95)02088-8](https://doi.org/10.1016/0925-8388%2895%2902088-8). Abstract access returned HTTP 403 during review.
5. CIAAW, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), O, Al and Nb entries.
6. US Geological Survey, [Mineral Commodity Summaries 2025](https://pubs.usgs.gov/periodicals/mcs2025/mcs2025.pdf#page=131), Niobium, world mine production, 2024 estimate.
7. Geological Survey of Canada, [Oka ferroniobium slag study](https://publications.gc.ca/collections/collection_2025/rncan-nrcan/m183-2/M183-2-8752-eng.pdf#page=6), PDF p. 6, summary of radionuclide partitioning.
