# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Concept stage, unreviewed (issue ChemE-as-Code/process-library#1502). All facts and numbers are
in our own words with the source named; estimates are marked ASSUMED.

## Sources

| id | source | locator | access | used for |
|---|---|---|---|---|
| SRC-1 | US 10,787,409 B1 (China Petrochemical Development, 2020), method for producing the cyclohexanone dimer | **Example 1** (reported in its Table 1, row "Ex. 1", and again in Table 2): 3 wt% tungsten oxide on Y zeolite (the catalyst of its Preparation Example 1), 180 degC, 1 h, a stirred 1 L batch of 300 g of cyclohexanone with 12 g of catalyst, 63.9 % conversion of cyclohexanone at 95.5 % selectivity to the dimer (the patent's selectivity is to the dimer as a whole, not to the 1-cyclohexenyl tautomer alone). Context from its other examples: Ex. 1-1 and 1-2 at 160 and 140 degC give 52.8 % and 38.4 % conversion at 97.3 % and 98.2 % selectivity, and Ex. 4 (0.5 wt% WO3 on beta zeolite, 0.25 h) 66.0 % at 94.0 %, so conversion and selectivity trade off across the set. The continuous form -- a reactor with a water-removal unit, WHSV 1 to 10 h-1, 120 to 220 degC, and the unconverted cyclohexanone distilled off and refluxed -- is in the detailed description (the continuous-process paragraphs, the one beginning "Since the continuous reactor..." for the WHSV) and is run in **Example 4-4**, whose results are only plotted in FIG. 1 | Google Patents | the condensation catalyst family, its temperature, conversion and selectivity, and the continuous water removal (D-004, D-005) |
| SRC-2 | US 4,052,458 A and US 4,171,326 A (Stamicarbon, 1977/1979), preparation of 2-(1-cyclohexenyl)cyclohexanone | the catalyst (a sulfonated styrene copolymer with 15 to 20 wt% divinylbenzene) and the preferred 75 to 115 degC are in its description and its claims 1 and 3, the conversion limit in the description, in claim 1 (50 % or less) and in claim 4 (not above 35 %); the patent gives no selectivity reason for the 35 %, only that a low conversion does not cost overall yield. The water is **not** taken off inside the reactor: the mixture is distilled after the resin bed and the water leaves as its azeotrope with cyclohexanone at atmospheric pressure, the ketone being recycled (its Example 1, and claim 1's "in the absence of the ion exchange resin"). Its **Comparative Example**, a batch over a water separator, is where 600 g of cyclohexanone at 64.3 % conversion gives 246 g of the dimer and 93 g of high boilers | Google Patents | the trade-off between conversion per pass and heavies, the recycle philosophy, the order of magnitude of the condensation residue (D-004, D-005) |
| SRC-3 | Stamate A.-E., Pavel O.D., Zavoianu R., Marcu I.-C. (2021), Molecules 26, 6191, doi:10.3390/molecules26206191 (CC BY 4.0); Peng Y. et al. (2020), R. Soc. Open Sci. 7, 200123 (CC BY 4.0) | their sections on cyclohexanone self-condensation | open access | the di-condensation products are named (2,6-dicyclohexylidenecyclohexanone and 2,6-di(1-cyclohexenyl)cyclohexanone), which is what the lumped heavy TRI stands for; no quantified split is given (D-005) |
| SRC-4 | US 9,669,395 B2 (2017), catalyst composition for preparing o-phenylphenol and method for preparing it | **Example 1**, whose 100 % conversion of the dimer at **91.89 % selectivity** is the 360 degC row of its Table 5 and the WHSV 1.0 h-1 row of its Table 6. Its conditions are those of the method the Examples 1 to 15 share: 20 g of catalyst in a fixed bed, dimer fed at 0.33 sccm with hydrogen as carrier, vaporiser 240 degC, reactor 360 degC, 1 atm, product taken after 6 h. The catalyst is that of its Preparation Example 1, platinum with chromium on gamma-alumina with potassium sulfate (Pt:Cr:carrier:promoter about 0.5:0.08:100:6 by weight). **Caution: the same Example 1 appears as 92.44 % selectivity in its Tables 1, 3 and 4, and the patent does not explain the difference; this study uses the 91.89 % of Tables 5 and 6.** The long run is **Example 21**, in the paragraph after Table 6 (not in a table): 2400 h at WHSV 0.3 h-1 with the conversion still complete and 90.69 % selectivity, against the 93.87 % that example shows at 6 h in Table 6 | Google Patents | the dehydrogenation catalyst, temperature, pressure, carrier gas, conversion, selectivity and catalyst life (D-006) |
| SRC-5 | US 4,088,702 A (Sugai Chemical, 1978), process for preparing o-phenylphenol | **Example 1** (its Table 1, column 1): 34.5 ml of a platinum on gamma-alumina catalyst with potassium hydroxide, feed 15.5 ml/h, hydrogen 290 ml/min, 0.1 wt% carbon disulfide as sulfur promoter, 300 to 400 degC (340 degC while the promoter is fed), conversion complete over 2000 h with the selectivity falling from 95.2 to 92.0 mol%. **Example 14** (its Table 2, column 14) runs the same reactor with potassium sulfate as the promoter: complete conversion over 2000 h, selectivity 94.2 down to 91.3 mol%. The patent states no space velocity; the 0.45 h-1 quoted elsewhere in this folder is **this study's own** 15.5 ml/h over 34.5 ml | Google Patents | confirmation of the temperature window, the selectivity range and the catalyst life of the dehydrogenation step (D-006) |
| SRC-6 | US 4,080,390 A (Agency of Industrial Science and Technology, 1978), process for the production of o-phenylphenol | the carrier-gas ratio is in the description, in the paragraph on the feed rate that stands just before its Example 1: catalyst life is often prolonged with hydrogen carrier gas at 0.5 to 5 times the moles of feed; it is in neither the claims nor Examples 1 to 5. Dibenzofuran and biphenyl are named in the description paragraph that follows the one on the optimum reaction temperature, and as products of the **over-conversion of o-phenylphenol** near 400 degC over fresh catalyst at long contact times, not as by-products of the dimer's dehydrogenation; they are not in its claims or examples either | Google Patents | the carrier-gas ratio, and the identity (not the amount) of the species the dehydrogenation section can make (D-006) |
| SRC-7 | DE 2 102 476 C3 (Bayer), Verfahren zur Reinigung von o-Phenylphenol | **Example 1**, first paragraph, gives the crude as a flow in kg/h: 31.5 o-hydroxydiphenyl (o-phenylphenol), 4.24 diphenylene oxide (dibenzofuran), 3.0 o-cyclohexylphenol, 1.37 diphenyl (biphenyl), 0.37 phenol, 0.5 low boilers (cyclohexane, benzene, cyclohexanone, phenylcyclohexane and others) and 0.4 other by-products, with hydrogen. The 30 theoretical plates at a reflux ratio of 1:30 are in **Example 2, part a** (a continuous fractional distillation of 40.3 kg/h whose bottoms hold under 0.01 wt% biphenyl), not in Example 1. The three-stage tube-bundle melt crystallisation with the liquor returned between stages, and the 99.9 wt% its second and third stages reach, are in the **general description**, not in an example: Example 1 gives only the stream masses of its three crystallisers | Google Patents | the molar ratio between the three by-products, the purification sequence, the melt-crystallisation stage count and the 99.9 wt% grade (D-006, D-007) |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | methods queried: formation enthalpies WEBBOOK and CRC; standard entropies WEBBOOK and YAWS where tabulated, otherwise the group estimate described in `process/materials.yaml`; ideal-gas heat capacities fitted to thermo's TRCIG, HEOS_FIT or, for the C12 and C18 species, Joback; heats of vaporisation and vapour pressures from thermo's correlations (Ambrose-Walton where no table exists) | open-source packages queried 2026-12; single values, facts only, not open data (library ADR 0037); the underlying works (CRC Handbook, Yaws, TRC, Perry's 8th ed. / DIPPR 801, the NIST WebBook entries behind them) were not read here | all component properties in `process/materials.yaml`, the heats of reaction and every duty and temperature of `scripts/balance.py` (D-004 to D-010) |
| SRC-9 | University of Hertfordshire, Pesticide Properties DataBase, record 1340 (2-phenylphenol) | the EU approved active substance entry | open web page | the 998 g/kg minimum purity the product grade is set above (D-002). Its one-sentence claim that the substance is made by a Friedel-Crafts reaction contradicts the patent literature and is **not** used |
| SRC-10 | NIST Chemistry WebBook, SRD 69 | the 2-phenylphenol entry | open web page | melting point 331.2 K, boiling point and heat of vaporisation (D-002, D-007) |
| SRC-11 | library process `cyclohexanone-1` | its process.yaml and lca dataset | this repository | the feed grade and the LCA link (D-003) |

Not used: Ullmann's, Kirk-Othmer and other licensed encyclopedias or databases; no ecoinvent or
other licensed LCI values. No BREF covering 2-phenylphenol was found.

## D-001 Route: cyclohexanone self-condensation and dehydrogenation (2026-12-24)

Decision: two steps, 2 C6H10O -> C12H18O + H2O over a solid acid catalyst and
C12H18O -> C12H10O + 4 H2 over a supported noble metal, with the unconverted cyclohexanone
recycled and the product distilled and melt-crystallised. Process id `ortho-phenylphenol-1`.

Reason: issue #1502 asks for this route, and it is the one the open patent literature describes
in full, from catalyst to purification (SRC-1, SRC-2, SRC-4 to SRC-7). It makes the product from a
single feedstock the library already produces (`cyclohexanone-1`) and gives hydrogen as the only
gaseous co-product.

Rejected and recorded as **not covered**: the sodium salt (sodium 2-phenylphenolate), which is a
neutralisation step downstream of this plant and a separate entry if it is ever wanted; and the
route that recovers 2-phenylphenol from the high boilers of chlorobenzene hydrolysis to phenol,
which is a by-product cut of another plant, not a process of its own, and for which no open
quantitative description was found.

Assumptions: neither catalyst is chosen as a product; their life, regeneration and fill are not
modelled (O-1, O-2).

## D-002 Capacity and product grade (2026-12-24)

Decision: 5 kt/a, 625 kg/h in 8000 h/a (ASSUMED operating time); product 99.9 wt%
2-phenylphenol with 0.1 wt% dibenzofuran and a trace of 2-cyclohexylphenol, flaked and cooled to
313 K.

Reason: no open source gives the capacity of a real 2-phenylphenol plant, so the size is this
study's own: a single train of the order the cited space velocities give (SRC-4's Example 1 at
WHSV 1 h-1 over a few hundred litres of catalyst), and small enough that one fired heater and four
small vacuum columns are a consistent set. The grade follows SRC-7, whose three-stage melt
crystallisation reaches 99.9 wt%, and sits above the 998 g/kg minimum of the EU approved active
substance (SRC-9).

Rejected: a world-scale size (nothing open to anchor it).

Assumptions: 8000 h is a usual figure, not sourced; no commercial sales specification was read.

## D-003 Feed: cyclohexanone from cyclohexanone-1 (2026-12-24)

Decision: the fresh feed is the 99.95 wt% cyclohexanone of `cyclohexanone-1` (SRC-11), taken as
pure in the balance, 889.7 kg/h at 298 K and 300 kPa(a) (what the 5 kt/a design specification
asks for, 1.4235 kg per kg of product), mixed in the feed drum V-101 with the recycle from
C-201 and preheated with HP steam.

Reason: the library has a cyclohexanone producer, so the LCA link is a real dataset rather than a
market proxy.

Rejected: a market or proxy feed.

Assumptions: `cyclohexanone-1` is used as it stands and is **not** edited by this work; the
0.05 wt% of impurities in its product are left out of the component list.

## D-004 Condensation step: conditions, conversion and the dehydration loop (2026-12-24)

Decision: R-101 runs at 453 K and 250 kPa(a) with 63.9 % of the cyclohexanone converted per pass
(conversion specification keyed on cyclohexanone). The water of reaction leaves the boiling reactor
liquid as vapour over a short rectifying section on the pot (step D102, 292 kg/h of vapour at
453 K, 69 mol% water), is condensed and cooled to 313 K in E-102 and decanted in V-102: 88.1 kg/h
of aqueous phase (1.3 mol% cyclohexanone, 0.141 kg per kg of product) go to biological treatment
and 204 kg/h of organic phase
join the reactor's liquid draw ahead of C-201 (junction M102), which puts the C-201 feed at 432 K.

Reason: SRC-1 reports 63.9 % conversion at 95.5 % selectivity over 3 wt% WO3 on Y zeolite in 1 h
(Example 1) and describes the continuous form with a water-removal unit and cyclohexanone reflux;
the water must leave because the condensation is an equilibrium that water pushes back. At 250
kPa(a) the effluent with its water bubbles at 434 K (`scripts/balance.py`), so at 453 K the liquid
boils and raises that vapour by itself; the liquid draw, once the water is out of it, is subcooled
and stays liquid.

Energy of the loop (corrected; the first version of this entry carried none of it): the
condensation itself is mildly exothermic, 11 kW to the reactor's cooling-water jacket (core's
conversion-step duty on the enthalpies of SRC-8, which depends on the estimated entropy of the
dimer), but raising the dehydration vapour needs **67 kW of HP steam** (Q17) and E-102 rejects
**99 kW to cooling water** (Q18, the same latent heat plus the 32 kW of sensible heat of cooling
the overhead from 453 to 313 K). The reactor is therefore a net heat consumer, not a heat source,
and the section's cooling duty is not 11 kW but 110 kW.

That the water leaves with cyclohexanone vapour and the condensate decants is how SRC-2 takes it
out as well, as the water-cyclohexanone azeotrope distilled off downstream of its resin bed.

Rejected: the resin catalyst of SRC-2 at 75 to 115 degC, which its claims hold to 35 % conversion
per pass (50 % at most) and which would roughly double the recycle; running without
water removal; and returning the decanted organic phase into the reactor, which would add a third
recycle for no change in the balance -- the cyclohexanone and dimer it carries come back through
C-201 and C-202 anyway.

Assumptions: 453 K is this study's choice (SRC-1 gives no pressure, and its Example 1 is a batch at
180 degC); the 250 kPa(a) of the reactor, the 130 kPa(a) of the take-off and the 120 kPa(a) of the
decanter are ASSUMED. **The take-off vapour is the most sensitive ASSUMED figure of the section.**
Its water recovery (99.5 %) is ASSUMED, and the organics that go with it are taken in the ratio of
an isothermal Raoult flash of the reactor effluent at the reactor's own 453 K and 250 kPa(a)
(0.415 mol cyclohexanone, 0.0299 mol dimer and 0.00025 mol of the heavies per mol of water, so
37.3 % of the effluent's cyclohexanone leaves the pot and the rectifying section returns the rest
internally). That is the vapour the liquid raises *before* the water is stripped out of it; the
flash of the stripped liquid draw is the other end of the bracket, 25.5 mol of cyclohexanone per
mol of water, which would mean an 11 t/h circulation through the condenser and 1.36 MW of latent
heat on each side of the loop (`scripts/balance.py`'s own vapour pressures and heats of
vaporisation, 20 times the duty taken here). The real figure lies between, and only measured water
activities in this mixture would place it (L-2, open item O-9). The decanter split is ASSUMED too:
the aqueous phase takes the water and 6.8 wt% of cyclohexanone, below the 8 wt% of a phase
saturated at the 87 g/L water solubility PubChem CID 7967 gives at 20 degC; no measured
liquid-liquid data was used.

## D-005 Condensation by-product, recycle and the two vacuum columns (2026-12-24)

Decision: 95.5 % of the converted cyclohexanone goes to the dimer (reaction CON, conversion key
CHN 0.610245) and 4.5 % to a single lumped condensation heavy, C18H26O (reaction TRM, key CHN
0.028755); C-201 at 20/30 kPa(a) returns 99.5 % of the unconverted ketone to V-101 and C-202 at
2.5/4 kPa(a) takes 99 % of the dimer overhead and draws the heavy at the bottom.

Reason: SRC-1's Example 1 gives the 95.5 % selectivity. SRC-3 names the di-condensation products of
cyclohexanone, which are C18 species, so one C18H26O lump is the honest way to carry the remaining
4.5 % with the right carbon and hydrogen count; SRC-2's Comparative Example (93 g of high boilers
from 600 g of ketone at 64.3 % conversion) is the same order of magnitude. Vacuum is needed
because the dimer boils at 538 K at atmospheric pressure (SRC-8).

Rejected: naming a specific di-condensation isomer, which would claim a selectivity the sources do
not report; and an atmospheric recovery column, which would hold the dimer near its boiling point.

Assumptions: the identity of the lump and **every one of its properties** are ESTIMATED (Joback
and Ambrose-Walton through SRC-8, see `process/materials.yaml`), so C-202's bottoms temperature
(443.5 K), its reboiler duty (59.2 kW) and its condenser duty (95.7 kW) are the least certain
figures in the plant; the column pressures, the component recoveries and the 1.3 factor over the
minimum reflux are ASSUMED; no open source gives the vacuum levels of a real unit.

## D-006 Dehydrogenation step, by-product split and the gas loop (2026-12-24)

Decision: the dimer is pumped from C-202's 2.5 kPa(a) to 200 kPa(a) by P-301, vaporised and
superheated to 573 K at 150 kPa(a) in H-301's convection coil, mixed with 0.99 mol of
recycle hydrogen per mol of dimer (562 K at 140 kPa(a)) and fully converted at 633 K and 140 kPa(a) in catalyst-filled
radiant tubes: 91.89 % to 2-phenylphenol (DHY), the remaining 8.11 % split between dibenzofuran
(DBF, 3.445 %), 2-cyclohexylphenol (CHP, 2.326 %) and a biphenyl-lumped light cut (BIP, 2.339 %).
The effluent is condensed to **353 K** and flashed in V-301; 20 % of the gas returns as carrier
through K-301, and of the net gas 46.1 % fires H-301 and 53.9 % leaves as co-product.

The pump and the 573 K (corrected; earlier versions sent S11 from the vacuum column to the coil
with no pressure lift and left the coil at the 240 degC of SRC-4's vaporiser): on the entry's own
Raoult model the undiluted dimer has a dew point of **558.7 K** at 150 kPa(a), so at 513 K S13 was
all liquid, and the mixed feed S15 at 505 K was 76.6 % vapour (dew point 521.2 K at 140 kPa(a)),
while the energy balance took both as gases. At 573 K S13 has 14 K and S15 41 K of superheat, and
`scripts/balance.py` now stops with an error if S13, S15 or S16 is not all vapour. The liquid is
pumped, not the vapour compressed: P-301 takes 0.07 kW. The coil's duty rises from 105 to 132 kW
and the reactor tubes' falls from 361 to 334 kW, because the feed arrives hotter; their sum,
466 kW, and so the fuel, the flue gas and the exported gas are unchanged.

The 353 K (corrected; the first version of this entry flashed at 313 K): the crude that drops out
of V-301 is 89.7 mol% 2-phenylphenol, which melts at 331.2 K (SRC-10), and in an ideal solution on
the heat of fusion of SRC-8 that crude begins to crystallise at **326.9 K**
(`scripts/balance.py`'s `crude_freezing_T_K`). A 313 K separator would therefore have been a
vessel full of solid, and the crude line, the pump and C-401's feed with it. E-302 now cools the
effluent to 353 K, 26 K above that freezing point and 22 K above the pure product's melting point,
which cooling water at 298/308 K still does with a wide approach. The warmer flash is not free:
27.8 % of the cyclohexanone and 67.8 % of the water leave with the gas instead of 5.4 % and 24.4 %,
so the net gas is wetter (99.59 mol% H2 against 99.87 %), the fired gas carries more organic carbon
(the plant's CO2 emission rises from 0.0002 to 0.0015 kg/kg of product, D-012), the carrier-gas
compressor takes 1.9 kW instead of 1.7 kW, and E-302's duty falls from 255 to 234 kW. The split
SP-302 was retuned with it (46.1 % to the burners) to hold the heater's casing loss near the
ASSUMED 1.5 % of the fired heat (D-008).

Reason: SRC-4's Example 1 gives the conditions, the carrier gas, complete conversion and the
91.89 % selectivity of its Tables 5 and 6 (its Tables 1, 3 and 4 give the same example as 92.44 %,
which this study does not use); SRC-5's Examples 1 and 14 agree on the window (300 to 400 degC,
complete conversion, 95.2 falling to 91.3 mol% selectivity over 2000 h), and SRC-6's description
names dibenzofuran and biphenyl, although as products of the over-conversion of the phenol rather
than as by-products of the dimer. No open source quantifies the split, so it is taken from the
molar ratio of the three species in the crude of SRC-7, Example 1
(dibenzofuran 42.5 %, o-cyclohexylphenol 28.7 %, biphenyl and lighter 28.8 % of the three).

Rejected: steam dilution instead of a hydrogen carrier (none of the sources uses it); raising
the carrier ratio further within SRC-6's 0.5 to 5 range, which would enlarge the loop without
changing the chemistry in this model; and vaporising into the carrier gas at SRC-4's 240 degC,
which at 150 kPa(a) needs about 1.6 mol of hydrogen per mol of dimer to be dry (the dimer's vapour
pressure is 59 kPa there) against the 0.99 of this loop.

Assumptions: the 573 K of the vaporiser outlet and the 200 kPa(a) of P-301's discharge are ASSUMED;
573 K is the lower end of SRC-5's 300 to 400 degC reaction window, but no source was found for the
dimer's thermal stability in a coil at that temperature (open item O-12). The by-product split is ASSUMED, because SRC-7's crude comes from an unnamed route;
the biphenyl lump stands for biphenyl, phenol and the light ends SRC-7 lists together; the split
fractions of SP-301 and SP-302 are ASSUMED; V-301's component splits are the gas shares of a
Raoult flash at 353 K and 110 kPa(a) (thermo 0.6.1 vapour pressures, hydrogen solubility in the
crude neglected, `scripts/balance.py`); the 353 K itself is this study's choice, and the freezing
point it keeps away from is an ideal-solution estimate on a heat of fusion, not measured
solid-liquid data (open item O-11); the heats of reaction, +236.5 kJ/mol for DHY and +302.9,
+42.0 and +159.1 kJ/mol for the three by-product reactions, rest on SRC-8 formation enthalpies, of
which the dimer's entropy and 2-cyclohexylphenol's whole set are estimated.

## D-007 Purification: two vacuum columns, melt crystallisation, flaking (2026-12-24)

Decision: C-401 at 8/12 kPa(a) takes the water, the cyclohexanone and the light cut overhead;
C-402 at 3/6 kPa(a) takes 2-phenylphenol overhead and leaves the 2-cyclohexylphenol cut in the
bottoms; X-401, a three-stage melt crystalliser, recovers 95 % of the 2-phenylphenol as a melt
remelted at 343 K; FL-401 solidifies that melt to flakes at 313 K. The C-202 heavies, the C-401
light ends, the C-402 bottoms and X-401's last mother liquor are combined in V-501 (141 kg/h,
0.226 kg per kg of product) and sent off site to a hazardous-waste incinerator.

Energy of the crystalliser (corrected; the first version of this entry carried one netted duty of
38 kW): freezing and remelting are two duties on two sides of the melting point and are now
counted separately. X-401 rejects **66 kW to cooling water** (Q14: the 0.68 t/h feed cooled from
C-402's condenser temperature to the last stage's 318 K, with the 21 kW heat of fusion of the
0.625 t/h of product that crystallises) and takes **28 kW of HP steam** (Q19: the drawn crystals
warmed from 318 K to the 331.2 K melting point, melted, and the melt brought to 343 K). The two are
not netted, and no heat recovery is claimed between them: Q14 leaves at 318 K, below the melting
point the remelt has to reach, so that heat cannot drive the remelt without a heat pump, and a real
unit would in any case melt and freeze in the same tubes in alternating steps rather than
continuously (open item O-10). FL-401 then takes the same heat of fusion out again, 29 kW to
cooling water (Q15); a plant that flaked the crystals directly would save both Q19 and that part of
Q15, which is the first thing O-10 should look at. 343 K melting with 523.5 K steam is a large
temperature cross and the duty would in practice come from a hot-water or low-pressure level; the
plant has only the one header (D-010), so it is counted there.

Reason: SRC-7 is the open description of this duty: distillation first (its Example 2, part a),
then the three-stage melt crystallisation with the liquor recycled between stages whose second and
third stages its general description puts at 99.9 wt%. Distillation alone
cannot do it -- 2-phenylphenol and 2-cyclohexylphenol differ by a relative volatility of 1.61
(SRC-8 vapour pressures), which is why C-402 is the plant's largest duty; dibenzofuran is the more
volatile of the two and cannot be held back from the product at all, which is what the crystalliser
is for.

Rejected: the caustic extraction of US 3,997,615 A, which would add a sodium salt loop and a salt
effluent; and distillation to product purity, which the volatilities refuse.

Dibenzofuran's overhead share in C-402 (corrected 2026-12-27; it was 0.98, below the product's
0.995): dibenzofuran boils 4 K **above** 2-phenylphenol at 1 atm (558.4 against 554.2 K, SRC-8), and
the first version of this entry read that as "harder to take overhead". At the column's own 446 to
470 K it is the other way round -- on the same vapour pressures dibenzofuran is 1.69 times as
volatile as the product at the top and still 1.16 times at the bottom -- so a column cannot send a
smaller share of it overhead than of the product. Its share is now the Fenske distribution on the
two keys at the bottoms volatilities, the least favourable end of the column: **0.9995** (0.99999 at
the mean temperature; `scripts/balance.py` prints both as `nonkey_top_share`, and stops on any split
that puts a more volatile component below a less volatile one anywhere in a column). Dibenzofuran
therefore leaves C-402 almost entirely with the product, as SRC-7's sequence implies in making melt
crystallisation and not distillation the purification step. The crystalliser's dibenzofuran share
follows (0.0263 -> 0.0258) to hold the 99.9 wt% melt, which puts 1.3 % more dibenzofuran in the
mother liquor and 0.5 kg/h more residue; C-402's bottoms loses its dibenzofuran (2.4 -> 0.06 mol%)
and so runs 0.5 K hotter, and its duties fall by about 1 kW.

Assumptions: the column pressures, the component recoveries, the crystalliser's 95 % recovery and
its stage temperatures are ASSUMED; stage counts are not calculated (SRC-7's 30 plates at a reflux
ratio of 30 are for a crude of another origin). The crystalliser is a steady-state component split
with two steady duties, not a cycle: the stage count, the cycle time and the sweating step are not
modelled (O-10). Inside the crystalliser the melt is of course below its freezing point -- that is
the point of the unit -- but everywhere else the product stays above its 331 K melting point
(SRC-10): V-301 and the crude line at 353 K (D-006), C-402's condenser at 446 K, the remelt at
343 K and the flaker feed. C-401's overhead bubble point is low (345 K) because the flash leaves
some water in the crude; a real unit would decant it, which is an open item (O-4).

## D-008 Heat supply: a fired heater on the plant's own gas (2026-12-24)

Decision: H-301 is a fired heater whose radiant section holds the reactor tubes and whose
convection section carries the dimer vaporiser E-301; its burners run on 16 kg/h of the plant's own
net gas (521 kW LHV), with the combustion air trimmed to 3 mol% O2 in the flue gas and the stack at
523 K. No natural gas is imported.

Reason: the endothermic duty is 334 kW at 633 K, which is a fired duty; the cited patents heat
their reactors electrically or in a bath and say nothing about plant scale, so the choice is the
library's. Firing the plant's own hydrogen avoids importing fossil fuel and makes the only CO2
emission the 0.0015 kg/kg that comes from the organics the gas carries (the warmer V-301 of D-006
leaves more cyclohexanone in that gas than the first version of this design did).

Rejected: electric heating (no open basis at this scale, and it would move the burden to the grid);
molten salt (an extra loop); burning the whole net gas, which would produce more heat than the
plant can use and only move the export problem to steam.

Assumptions: 3 mol% O2, the 523 K stack (above the dew point of a flue gas that is 30 mol% water)
and the split between fuel and export are ASSUMED. The casing loss, 8.3 kW or 1.6 % of the fired
heat, is the residual of the heater's energy balance in `scripts/balance.py`, and the fuel share
(46.1 %) is set so that this residual stays near the 1.5 % such a heater loses; 89.4 % of the fired
heat reaches the tubes and the vaporiser. No air preheat and no flue-gas heat recovery (O-5).

## D-009 What the balance script computes, and its checks (2026-12-24)

Decision: `cheme process propagate --fill` solves the material balance, the two tears and the two
design specifications and writes the duties of the two reactors; everything else -- the stream
temperatures, the exchanger and column duties, the crystalliser's two duties (Q14 cooling and Q19
remelting) and the flaker's, the dehydration take-off's steam duty (Q17) and E-102's condenser duty
(Q18), the pump and compressor powers, the flash split
and the heater's casing loss -- comes from `scripts/balance.py` and is re-checked against the
flowsheet by `scripts/check_balance_scripts.py` (library ADR 0027). The script also prints the
Raoult flash of the reactor effluent at 453 K and 250 kPa(a) that the take-off's ASSUMED split
rests on (D-004), the 434 K bubble point that says the reactor boils, and the 326.9 K
ideal-solution freezing point of the crude that sets V-301's 353 K (D-006).

The script also prints the checks the issue asks for. Each vacuum column gets a minimum-stage
(Fenske) and minimum-reflux (Underwood) figure on the chosen key pair, and is run at 1.3 times the
minimum reflux:

| column | p top / bottom, kPa(a) | T top / bottom, K | feed T, K | feed q | alpha LK | N min | R min | R | condenser, kW | reboiler, kW | steam dT, K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C-201 | 20 / 30 | 374 / 484 | 432 (S8) | 0.81 | 18.4 | 4.2 | 0.13 | 0.17 | 67 | 74 | 40 |
| C-202 | 2.5 / 4 | 404 / 444 | 484 (S10) | 0.50 | 3.59 | 7.7 | 0.40 | 0.52 | 96 | 59 | 80 |
| C-401 | 8 / 12 | 345 / 476 | 353 (S19) | 1.43 | 11.0 | 3.8 | 2.58 | 3.35 | 12 | 59 | 48 |
| C-402 | 3 / 6 | 446 / 470 | 476 (S27) | 0.88 | 1.61 | 19.4 | 1.61 | 2.09 | 237 | 225 | 54 |

Feed enthalpy of the columns (corrected 2026-12-27; earlier versions put every feed at its bubble
point at the mean column pressure, which no equipment brings about): there is no heater or cooler
on any column feed, so each reboiler is the condenser plus the products less the enthalpy of the
feed **stream as the flowsheet delivers it**. S8, S10 and S27 arrive hotter than their bubble point
in the column (399, 412 and 453 K) and flash as they are let down, which takes load off the
reboilers: C-201 97 -> 74 kW, C-202 92 -> 59 kW, C-402 235 -> 225 kW. S19 arrives from V-301 at
353 K, 89 K below its bubble point of 443 K, and C-401's reboiler has to heat it: 24 -> 59 kW. The
same state sets the q of the Underwood step (q is 1 less the vapour share of the adiabatic flash):
the flashed feeds raise the minimum reflux a little and the three condensers by 3 kW in all. For
the subcooled S19 q is held at 1: its real q of 1.43 would cut the minimum reflux to 0.03, too
little to wet a column, so no credit is taken and C-401's condenser stays at 12 kW. The script
stops if a column feed is not a liquid at its own line pressure.

Every bottoms temperature stays at least 40 K below the 523.5 K saturation of the 4000 kPa(a) HP
steam (D-010), so the heating medium fits.

Closure of the design case: total mass closes to 0.0002 %, and carbon, hydrogen, oxygen and
nitrogen each to better than 0.001 % -- well inside the 0.1 % the issue asks for. Core's own duty
for R-301 and the script's are the same 334.1 kW (the script computes exactly what core's
conversion model does, so the flowsheet carries core's value and the script's is a cross-check
only, library ADR 0027). The energy balance of the whole plant, from the stream enthalpies at the
gate and every utility, is open by -16.3 kW, all but 0.3 kW of it from two enthalpy bases outside
the columns that are known and not corrected (O-14); the script stops when more than 1 kW is
unexplained, so a column duty on the wrong feed enthalpy cannot come back unnoticed.

Reason: core cannot calculate bubble points of these mixtures, column duties or a Raoult flash;
putting them in one script keeps them reproducible and checked in CI.

Assumptions: ideal-gas enthalpies with a Watson-corrected heat of vaporisation for the liquids, no
excess enthalpy, Raoult's law for every vapour-liquid equilibrium, and a constant relative
volatility in the Underwood step. The script is **not** a column model: it gives the minimum
stages and the minimum reflux, not a stage count (O-3).

## D-010 Utilities (2026-12-24)

Decision: HP steam at 4000 kPa(a) (523.5 K saturated) for the preheater, the dehydration take-off
of R-101, all four reboilers and the crystalliser's remelt; cooling water 298/308 K; electric power
for three pumps and one compressor. Per kg of product: 1.423 kg cyclohexanone, 0.987 kWh HP steam
(617 kW), 1.361 kWh to cooling water (850 kW), 0.0034 kWh electricity; 0.031 kg of hydrogen-rich
gas exported and 0.226 kg of residue.

Reason: the 4000 kPa(a) header is the one `cyclohexanone-1` (SRC-11) already uses, so a site that
has both plants has it; C-402's 470 K bottoms needs it.

Rejected: a lower steam level (C-402 and C-201 would not reach their bottoms temperatures).

Assumptions: the utility levels, the cooling-water temperatures, the 0.65 pump efficiency and the
0.75/0.95 compressor efficiencies are ASSUMED. One steam level serves everything, including the
343 K remelt of X-401 (28 kW), which only needs a hot-water or low-pressure level: a second, low
level is an open item (O-10), and until it exists that duty is counted on the HP header, which is
the conservative way round.

## D-011 The hydrogen-rich gas is a co-product, allocated by energy (2026-12-24)

Decision: after the carrier recycle and the heater's fuel draw, 19.22 kg/h of gas (99.59 mol% H2,
94.6 wt%, 0.031 kg per kg of product, 110 kPa(a), 353 K) leaves as a co-product, registered as
the grade `hydrogen/phenylphenol-dehydrogenation-gas`. The burdens are allocated between it and
the product by lower heating value (`docs/system-model.md`, the energy rule for co-produced
fuels): the product carries 90.7 % (34 330 kJ/kg of flakes, 5.96 MW) and the gas 9.3 %
(114 154 kJ/kg of gas, 0.61 MW, the 609.6 kW `scripts/balance.py` prints as a cross-check). Mass
allocation is shown alongside as a sensitivity, and `lca/README.md` carries the allocation note
of ADR 0070.

Reason: `docs/system-model.md` puts subdivision first, and the two outputs cannot be subdivided --
they come from the same reaction; the next rule is a physical one, and for a fuel gas that is its
energy content. The same rule and the same wording are used for the hydrogen co-product of
`acetone-ipa-1`, so the two entries stay comparable.

Rejected: burning all of the gas in H-301, which produces more heat than the plant can use;
treating the gas as a waste (it is a useful fuel leaving the gate, so ADR 0054 makes it a
co-product, not a cut-off); and economic allocation (no open price for a 110 kPa(a) undried
hydrogen stream).

Assumptions: the gas leaves undried and uncompressed, so a user who needs pure hydrogen must
purify it; this is a distinct registry grade and **not** the PSA hydrogen of `hydrogen-1`, so it
creates no ambiguity for the library's existing hydrogen consumers in the strict build -- no
consumer pins or resolves to this grade.

## D-012 What the inventory counts and what it reports as a gap (2026-12-24)

Decision: the inventory counts the cyclohexanone, the HP steam, the cooling water, the electricity,
the combustion air, the CO2 and water of the flue gas, the reaction water to treatment and the
residue to incineration. The noble-metal make-up of the dehydrogenation catalyst and the acid
catalyst of the condensation step are **reported gaps**, not omissions: each is declared under
`cutoff:` in `lca/lca.yaml` with its reason and no amount, and carried into `lca/dataset.yaml`,
because no open source gives a loss rate. Neither is silently left out, and neither is counted
as zero burden.

Reason: SRC-4 (its Example 21) and SRC-5 (its Examples 1 and 14) report 2000 to 2400 h of catalyst
life but say nothing about metal loss, reclaim or make-up, and inventing a figure would be worse
than naming the gap. The residue's fate
(off-site incineration as hazardous waste) is counted as a burden, not cut off: the LCI links it
to the shared 90 wt%-carbon incineration entry at its own carbon content of 0.844 kg/kg (ADR
0054), and no credit is taken for energy recovery. The reaction
water goes to biological treatment and is counted as wastewater.

Assumptions: no catalyst inventory, no fugitive emissions beyond the stoichiometric flue gas, no
vacuum-system ejector steam or liquid-ring seal water (O-6).

## ASSUMED values (summary)

Operating time 8000 h; the capacity itself; the reaction pressures and the condensation
temperature; the identity and every property of the lumped condensation heavy; the phase split in
V-102; the column pressures and every component recovery; the 1.3 factor over the minimum reflux;
the by-product split of the dehydrogenation; the carrier-gas and fuel-gas split fractions; V-301's
353 K and the ideal-solution freezing point behind it; the vaporiser's 573 K outlet and P-301's
200 kPa(a) discharge; the crystalliser's recovery and
temperatures; 3 mol% O2, the 523 K stack and the heater's 1.6 % casing
loss; the utility levels and the machine efficiencies. Of the 617 kW of HP steam, the four
reboilers (418 kW, or 68 %) rest on ASSUMED splits and the reflux factor, the dehydration
take-off (67 kW, 11 %) on the ASSUMED take-off vapour of D-004 and the crystalliser's remelt
(28 kW, 5 %) on its ASSUMED stage temperatures; the preheater (105 kW) and the
condensers are calculated from SRC-8 data at sourced or stated conditions, as are the two reactor
duties.

## Open items

- O-1 Condensation catalyst not chosen as an item; its volume, life, regeneration and LCI open.
- O-2 Dehydrogenation catalyst volume, noble-metal loading and make-up unknown (reported gap,
  D-012).
- O-3 No rigorous column model (no DWSIM run): splits are ASSUMED and only minimum stages and
  minimum reflux are checked.
- O-4 The water the flash leaves in the crude goes overhead in C-401 into the residue; a real unit
  would decant it ahead of the column and send it to the wastewater header.
- O-5 No flue-gas heat recovery below E-301 and no air preheat: the stack stays at 523 K. A coil
  would cut the fuel draw and leave more gas for export.
- O-6 No vacuum system is modelled (ejectors or liquid-ring pumps and their steam or seal water).
- O-7 No open figure was found for a real plant's capacity, overall yield, cyclohexanone
  consumption, column pressures, or for flaking as a described unit operation; those are this
  study's own numbers and are marked as such.
- O-8 No consumer of 2-phenylphenol exists in the library yet, so the entry has no downstream link.
- O-9 The dehydration take-off D-102 on R-101 is not sized: its stage count and internal reflux
  are not calculated, and its vapour is the ASSUMED one of D-004. Its 67 kW of steam and the 99 kW
  E-102 rejects move together with that assumption, by up to a factor of 20 at the far end of its
  bracket, so they are the least certain energy figures of the condensation section. Measured
  water activities in this mixture, or a stage model of the take-off, would close it.
- O-10 The melt crystalliser X-401 is a steady-state split with two steady duties (66 kW of
  cooling and 28 kW of remelting), not the cyclic unit a tube-bundle crystalliser really is: no
  stage count, no cycle time, no sweating step, and no heat recovery between the freezing and the
  melting side (none is possible as modelled: the cooling leaves at 318 K, below the 331 K melting
  point). Three things to look at: a low-level heat source for the 343 K remelt instead of the
  4000 kPa(a) header; flaking the crystals without remelting them, which would save Q19 and part
  of the flaker's Q15; and a heat pump across the crystalliser.
- O-11 The 353 K of V-301 (D-006) rests on an ideal-solution freezing point of the crude, 326.9 K,
  computed from one heat of fusion. No measured solid-liquid equilibrium of this crude was found,
  and the real crystallisation point of a 7-component mixture may differ; a measured liquidus, or
  simply a larger margin, would settle how cold the separator may run (every degree colder leaves
  less cyclohexanone and water in the gas and cuts the plant's CO2).
- O-12 The dimer's thermal stability in the E-301 coil is unknown: 573 K at the outlet, and more at
  the tube wall, with a dew point estimated by Raoult's law on an Ambrose-Walton vapour pressure.
  A lower coil pressure or vaporising into more carrier gas would bring the temperature down.
- O-13 The small vacuum liquids S12, S26, S28 and S29 (C-202 bottoms, C-401 distillate, C-402
  distillate and bottoms, 3 to 8 kPa(a)) reach the 110 kPa(a) of V-501 and X-401 with no pump
  modelled. Lifting them would take well under 0.1 kW in all; whether by pumps or by barometric
  legs is not decided.
- O-14 Two duties outside the columns rest on another enthalpy basis than their streams, found by
  the plant's energy balance (D-009). R-101's cooling Q2 is core's conversion duty on ideal-gas
  enthalpies (11.2 kW), while both S5 and S6 are liquids: on liquid enthalpies it would be 28.2 kW,
  17 kW (2 % of the plant's cooling water) more. E-302's Q9 condenses the few condensables that
  leave V-301 with the gas, which overstates it by 1.0 kW. Closing the first needs a liquid basis
  in core's conversion step, or a duty from `scripts/balance.py` in its place.
- O-15 No heat integration of the column feeds: C-401's 59 kW reboiler spends 35 kW on heating the
  353 K crude to its bubble point with HP steam. An interchanger against a hot stream (C-402's
  condenser at 446 K rejects 237 kW) would save most of it.

## Limits

- L-1 Component-split separators; the energy balance comes from a script on open property
  packages, not from a rigorous simulation. No DWSIM run was made (the issue allows this; it is
  recorded here).
- L-2 Ideal-gas reactor and heater enthalpies; liquid enthalpies without excess enthalpy; Raoult's
  law throughout.
- L-3 The dimer's standard entropy, and the whole property set of the lumped condensation heavy and
  of 2-cyclohexylphenol, are estimated; duties that depend on them carry that uncertainty.
- L-4 No emissions estimate beyond the combustion CO2 and the stoichiometric flue gas.
