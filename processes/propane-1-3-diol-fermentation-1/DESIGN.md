# Design decisions - 1,3-propanediol by aerobic fermentation of glucose

Concept entry for issue [#2064](https://github.com/ChemE-as-Code/process-library/issues/2064),
split from [#1424](https://github.com/ChemE-as-Code/process-library/issues/1424), which keeps the
acrolein route. Nothing here is a client, licensor or vendor value. What is **sourced** comes from
the public patent family named in `process.yaml`; everything else is **ASSUMED**, an engineering
choice of this study.

## What the sources give, and what they do not

The patent family (US 2004/0152174 A1, and US 6,514,733 B1 before it) gives the route, the
organism, the pH control medium and two bands:

- the mass yield of the diol on glucose it claims is "greater than 35 %, and preferably greater
  than 40 %";
- its fermenter examples reach about 130 to 141 g/L of the diol, with glycerol reported next to
  it.

It does **not** give a volumetric productivity, a batch time, a medium recipe, a recovery scheme or
any duty. The example-level numbers above were read from the published application; the claim
language is quoted. No number in this folder is taken from an encyclopedia article: the Ullmann
articles cited in issue #1424 were used to pick the route, not to set a value.

## Decisions

**D-001 Scope and boundary.** Glucose syrup to a distilled diol, in one gate-to-gate boundary:
medium make-up, aerobic fermentation, off-gas separation, a washed microfiltration that takes the
cells out, a three-effect evaporator, a dehydration column and a vacuum product column. Starch
milling and the glucose syrup itself are outside the boundary and come in as a feed. The inoculum
train, sterilisation, antifoam and clean-in-place are outside (D-012). Only one route is in this
folder: the acrolein and ethylene-oxide routes to the same diol, and the fermentation of glycerol
rather than glucose, are named here and worked elsewhere (#1424).

**D-002 Capacity and feed concentration. ASSUMED.** 2500 kg/h of 99.7 wt% product, 20 kt/a at
8000 h/a, which is 19.95 kt/a of contained diol. One train. The glucose syrup is taken as 70 wt%
glucose and the rest water, a shade above the 60 to 67 wt% glucose feed the patent's general
methods name, as a commercial high-DE syrup is delivered. The capacity is a round number for a
single-train concept, not a plant that exists.

**D-003 Reaction scheme and the ceiling of the route. Ours.** `PDOF` is written as
`C6H12O6 -> 1.5 C3H8O2 + 1.5 CO2`: the only combination of glucose, the diol and carbon dioxide
that closes carbon, hydrogen and oxygen without oxygen taking part. It sets the ceiling of the
route at 1.5 kmol of the diol per kmol of glucose, 0.634 kg/kg. No source states an equation, so
the equation is ours; the ceiling is arithmetic, not a claim about any strain. The design point
taken, 0.460 kg/kg, is 72.6 % of that ceiling and sits inside the patent's claimed band. The
fermentation runs at 307.15 K (34 degC, the patent's general methods) with no residual glucose
(ASSUMED). The fermentation is fed-batch; the flowsheet is its year-average continuous
equivalent, with no batch schedule and no vessel count.

**D-004 Titre and glycerol. ASSUMED; the titre inside the patent's band, the glycerol ours.** 135 g/L of the diol at harvest,
in the middle of the examples' 130 to 141 g/L. At a broth density of 1040 kg/m3 (ASSUMED) this is
0.12981 kg of diol per kg of broth, which is what spec `titre` targets by varying the make-up
water. Residual glycerol is taken as one ninth of the diol by mass, 14.4 g/kg of broth. That ratio is
ours, not the patent's: the examples' glycerol figures were not read verbatim, so no band for it
is claimed. It is a placeholder for the by-product a glycerol-forming pathway leaves behind, and
the entry would change if a measured ratio were found; `GLYF` is written redox neutral
(`7 C6H12O6 + 6 H2O -> 12 C3H8O3 + 6 CO2`), the only whole-number form that balances. The
glycerol matters twice: it is a third of the still residue, and it is what the product column has
to keep out of the product.

**D-005 Cell mass and nitrogen. ASSUMED.** The cell mass is the lump `BIO`, the average biomass
CH1.8O0.5N0.2 of Roels (1983) per C-mol; ash and the medium's phosphorus, potassium and magnesium
are not carried. `BIOF` converts the glucose that `PDOF` and `GLYF` leave, at 1.73 C-mol of cell
mass per kmol of glucose (0.237 kg/kg), which gives 14.4 g/kg of broth, a normal cell density for
this kind of fed-batch. One reaction covers growth and maintenance respiration together, so the
oxygen demand of maintenance is inside `BIOF` and no separate reaction is needed. Ammonia is fed
as 25 wt% aqueous ammonia, inside the 20 to 28 wt% band the patent names for pH control, at
`BIOF`'s nitrogen plus 5 % excess; the excess leaves in the broth and ends up in the residue.

**D-006 Medium salts. ASSUMED.** No medium recipe is published for this strain, so the salts are
lumped as ammonium sulfate at 0.02 kg per kg of glucose. They take no part in the reactions and
leave with the still residue. Their nitrogen and sulfur therefore pass through the element balance
unchanged.

**D-007 Cell separation. ASSUMED.** Microfiltration with a diafiltration wash of 0.4 kg of water
per kg of diol in the broth. All the cell mass is retained; the washed cake holds 4.7 % of the
water, which makes the wet cake 25.0 wt% cell mass (27.6 wt% non-water, the rest of it the
dissolved solutes it carries), and 1 % of the dissolved diol, glycerol, salts and
ammonia. There is no filtration model behind these numbers: the wash and the 1 % loss are a pair
chosen together, and a real plant would trade them against each other. The cake leaves the
boundary without credit.

**D-008 Aeration and the off-gas. ASSUMED.** Air is compressed to 250 kPa(a), enough for the
sparger and the liquid head, and fed so that the dry off-gas holds 15 mol% oxygen, inside the
range industrial aerobic fermenters are run at; spec `air` sets the rate. All nitrogen, oxygen and
carbon dioxide leave with the off-gas and none stays dissolved. **The off-gas carries no water
vapour.** Saturated at 307 K and 130 kPa it would carry about 320 kg/h, roughly 2 % of the broth
water, which the make-up water would have to cover; leaving it out is the same simplification
`l-lysine-1` makes and is an open item below.

**D-009 Recovery and the two columns. ASSUMED.** The diol boils 114 K above water and 76 K below
glycerol, so the order is clear even though neither split is computed here. The three-effect
evaporator takes the liquor to 25 wt% water; the dehydration column sends 99.5 % of the remaining
water overhead; the vacuum product column sends 98 % of the diol overhead and carries 0.5 % of the
glycerol with it, leaving every salt in the residue. That gives a product of 99.747 wt% diol and
an overall recovery of 97.0 % of the diol made in the fermenter. **These are specified recoveries,
not a vapour-liquid equilibrium**, and the column pressures, stage counts and reflux ratios behind
them are not designed; this is the main open item of the entry.

**D-010 Energy. ASSUMED heuristics, not an energy balance.** There is no formation enthalpy for
the cell-mass lump, so no heat of reaction is given and `scripts/balance.py` estimates the duties
from the propagated flows instead: the fermenter's heat from the oxycaloric equivalent of
460 kJ per mol of oxygen consumed (3575 kW); the evaporator from the water evaporated at
2300 kJ/kg over three effects (3358 kW); the two reboilers from their overhead flows at reflux
ratios of 0.5 and 0.8 (934 and 750 kW); the air compressor from adiabatic compression at 70 %
efficiency (569 kW); agitation at 2 kW per m3 of a 762 m3 working volume, which follows from the
broth rate and an ASSUMED 40 h batch (1523 kW); pumps and vacuum as a 150 kW lump. Together:
2.02 kWh of heat and 0.90 kWh of power per kg of product. The power is high because aerobic
fermentation is agitation-heavy and the broth is dilute; that is a property of the route, but the
figure rests on the batch time and the 2 kW/m3, neither of which is designed here.

**D-011 No property package, no simulator.** No benchmarked package of core covers a culture broth
with cell mass and medium salts, so the balances are material balances on stated yields and
recoveries (`cheme process propagate`), with `property_method.status: placeholder`. DWSIM is not
used.

**D-012 What is not carried.** Inoculum train, media sterilisation, antifoam, clean-in-place and
their effluent; vitamin B12, which the patent's general methods add to the medium; the ion
exchange or carbon treatment a fibre-grade product is likely to need; and the hydrogenation step
that commercial plants are reported to use for colour. None of these is in the balance, so the
inventory under-counts consumables.

## Open items

These are recorded, not resolved, and none blocks a concept entry:

1. **Column design (D-009).** Rigorous vapour-liquid equilibrium for water/diol/glycerol, column
   pressures, stage counts and reflux ratios; the specified recoveries should then be replaced by
   computed ones.
2. **Off-gas humidity (D-008).** Carry the water vapour the off-gas leaves with, about 2 % of the
   broth water.
3. **Product quality.** Colour, conductivity and residual carbonyl, which the fibre and film
   grades are bought on, and the polishing (ion exchange, carbon, hydrogenation) they need
   (D-012).
4. **Glycerol as a by-product.** The residue burns 281 kg/h of glycerol. Recovering it would make
   this a multi-output process and would need an allocation decision (ADR 0070).
5. **Batch schedule (D-003, D-010).** Fermenter count, batch time, turnaround and the agitation
   power that follows; a published productivity for this strain would replace the assumed 40 h.
6. **No benchmark entry.** `benchmarks/bio-based-chemicals.yaml` has none for this process: no
   open, independent figure per kg of product was found. The patent family's claimed yield band is
   a bound on the fermentation, not a plant KPI, and it is already the evidence behind D-003, so it
   would not be an independent check. A published glucose, steam or power figure per tonne, or a
   peer-reviewed process model of the biological route, would give the first KPI.
7. **Hazards.** No HAZOP. The obvious items for one: a dust and gas hazard on the syrup and
   ammonia side, the oxygen-enriched head space of a sparged fermenter, and the vacuum columns'
   hot glycerol residue.
