# Dimethyl terephthalate

**Unreviewed discovery brief for [#732](https://github.com/ChemE-as-Code/process-library/issues/732)**
under #174. No process ID is reserved. Calculation maturity and review are
*not assessed*. Numbers in brackets refer to the source register.

## Decision

| Item | Proposal |
| --- | --- |
| Route | Continuous, uncatalysed esterification of terephthalic acid with excess methanol in a low-pressure bubble column, then distillation (the Eastman type) |
| Acid | **Purified terephthalic acid, purchased** at the battery limit, linked to `terephthalic-acid-1`. It is not made on site |
| Product | Molten fibre-grade dimethyl terephthalate (DMT): less than 100 ppm total impurities, isomers included [6] |
| Methanol | Make-up from `methanol-1`; the excess is refined and recycled inside the boundary |
| Variant | Crude acid from an oxidation unit next door, as the documented plants did |
| Not selected | Witten process from p-xylene |
| Basis | 1 t DMT. Test size 12.9 t/h, the largest Kingsport train [1], 108.6 kt/a at its 8,400 h/a |
| Site, energy use, equipment sizes | **OPEN** |

## Route comparison

| Question | Esterification of terephthalic acid | Witten process |
| --- | --- | --- |
| Feeds | Terephthalic acid, methanol | p-Xylene, air, methanol |
| Chemistry | Two esterification steps through the monomethyl ester | p-Xylene and methyl p-toluate are oxidised together; the acids formed are esterified together; methyl p-toluate returns to oxidation [6, col. 1] |
| Reaction conditions | About 300 °C and 95 psig in the example; about 250–330 °C and below about 300 psig in general [3, col. 3 l. 1–6] | Oxidation at 140–170 °C and 4–8 bar; esterification at 220–280 °C and 20–25 bar [5, claim 1, col. 4 l. 12–17] |
| Yield | 98.8 % on acid, calculated below from [1] | About 88 % of theory on p-xylene, 91 % with staged feeding [7, col. 8 l. 52–54 and 65–67] |
| Methanol | About 10 mol per mol acid fed, of which 2 react [3, col. 2 l. 69–70] | 30–50 % of the methanol charged reacts [5, col. 1 l. 39–41] |
| Purification | Distillation train | Two vacuum columns, then one or two crystallisations from methanol [6, cols. 1 and 7] |
| Plant evidence | Feeds and products of four trains, and a metered vent [1]; operating data of a later reactor [4] | Worked stream tables in a patent [6, Tables I–VI] |

**Why esterification.** It has reported plant inputs and outputs, connects two
existing library entries, and has one main by-product, water. The Witten route
adds an oxidation loop, catalyst recovery, tar treatment and crystallisation, and
overlaps with what `terephthalic-acid-1` already models.

**What this choice does not claim.** In 1976 most of the world's DMT came from the
Hercules-Witten process [1, p. 28]. The issue thread reports that the German
producer Oxxynova stopped in 2022 and that Eastman still sells molten DMT [10].
Today's split between the routes is **OPEN**, so the reference case is one
industrial route, not a world average.

**p-Xylene demand, calculated.** Witten needs 0.5467 kg per kg DMT by stoichiometry,
so 0.62 kg at 88 % and 0.60 kg at 91 %. The reference case needs 0.858 kg acid,
which carries 0.655 kg p-xylene per kg in `terephthalic-acid-1`, so 0.56 kg. That
entry is a concept with assumed conversions and also consumes acetic acid, so the
gap is an indication only.

## Purchased or on-site acid

The boundary starts at purified acid because that is what the library can supply.
The plants behind the evidence differ: Eastman made *crude* acid at
the same site and used all of it for DMT [1, p. 32].

| | Purified acid (reference) | Crude acid (variant) |
| --- | --- | --- |
| 4-Carboxybenzaldehyde in `terephthalic-acid-1` | About 5 ppm | About 3,300 ppm |
| Methyl 4-formylbenzoate formed, calculated for full esterification | About 0.005 kg/t DMT | About 3.1 kg/t DMT |
| Aldehyde purge column | Probably not needed (**OPEN**) | Needed; it is a separate zone in [4, col. 3 l. 22–38] |
| Upstream burden | Includes hydropurification | Avoids it |

Purifying the acid and then distilling the ester removes much the same impurities
twice. The variant may therefore use less energy, but it needs `terephthalic-acid-1`
to deliver crude acid as a second product, which it does not do now.

## Product

| Property | Reported value | Source |
| --- | --- | --- |
| Assay | 99.95 % DMT and 0.05 % methanol in a Kingsport product tank | [1, p. A-143] |
| Acidity | About 0.005 % as terephthalic acid | [2, col. 7 l. 70–72] |
| Crystallisation point | 140.1–140.4 °C; the same patent gives 141.6 °C as the melting point | [2, col. 7 l. 70–71, col. 9 l. 10] |
| Fibre grade | All impurities, isomers included, below 100 ppm | [6, col. 1 l. 62–65] |
| Witten crude DMT after distillation | 97–99.9 % | [6, col. 1 l. 49–50] |
| Witten DMT after a second recrystallisation | Typically above 99.995 wt% | [6, col. 4 l. 42–47] |

**Reference specification:** less than **100 ppm (0.01 wt%) total impurities**, isomers
included, hence more than **99.99 wt% DMT**, delivered molten. This is the only fibre-grade
definition found in the sources read. **ASSUMED:** the ppm are by weight, and methanol,
xylene and acids count towards the total.

**The Eastman evidence does not show this grade.**

- The Kingsport tank assay has 500 ppm methanol alone, five times the limit.
- The acidity in [2] is 50 ppm as terephthalic acid, an acid number of 0.034 mg KOH/g
  (calculated: 0.05 mg acid per g × 2 × 56.106 / 166.132). If all of it were monomethyl
  terephthalate, it would be 108 ppm and use up the limit by itself. The patent reports that this
  DMT was fit for making polyesters, but does not call it fibre grade or give total impurities.

An acid number at the 100 ppm limit is at most 0.031 mg KOH/g if the acid is all monomethyl
ester (calculated). It is a check, not a second specification.

**Whether distillation alone reaches the specification is OPEN.** No source read shows it.
Dimethyl isophthalate is the main doubt: without any separation, about 100 ppm isophthalic
acid in the feed would already give 100 ppm of it (calculated), and `terephthalic-acid-1`
states no isophthalic acid content. That entry's 70 ppm p-toluic acid would likewise give
about 66 ppm methyl p-toluate if none were removed, which leaves little room for the rest. If
distillation falls short, recrystallisation from methanol is added; the specification is not relaxed.
Colour and the individual aldehyde and isomer limits of a current sales specification are
**OPEN**.

## Process steps

1. **Slurry.** Mix acid powder with recycled and make-up methanol. Inert the
   powder handling (**ASSUMED**).
2. **Reaction.** Feed the slurry to the base of a heated column that holds molten DMT.
   DMT and acid form the monomethyl ester, which methanol then converts to DMT
   [3, col. 1]. The liquid holds about 15 % monoester and 85 % DMT
   [3, col. 3 l. 6–8]. DMT leaves as vapour with methanol and water.
3. **Reflux.** Xylene fed above the reaction zone condenses the monoester, so trays
   return it to the liquid [3, col. 3 l. 8–16].
4. **Methanol column.** At atmospheric pressure, methanol goes overhead. A side draw
   splits into a xylene layer, which returns, and a water-rich layer
   [3, col. 2 l. 19–31]. The base stays above the DMT melting point [2, col. 9 l. 6–10].
5. **Xylene column.** Under vacuum, xylene goes overhead for reuse. The example ran at
   15 mmHg and about 40 °C at the top, 120 mmHg and about 190 °C at the base
   [2, col. 9 l. 35–41].
6. **Product column.** Distil DMT overhead and return the monoester-rich bottoms.
   In [4], a second reactor treats these bottoms with methanol: about
   12.5 % monoester in, 2 % out, 84 % conversion at 220–230 °C, 9 psig at the top
   and 35 psig at the base [4, col. 5 l. 7–16].
7. **Residue.** Evaporate reactor sludge to recover DMT and send the rest to disposal.
8. **Storage.** Keep the product molten and inerted. Colour and acid number rise in
   hot storage [8, col. 1 l. 17–23], so holding time needs a limit.

**A freezing risk that purified acid may make worse.** Without added methyl
p-toluate, DMT froze in the middle of the xylene column within about an hour
[2, col. 9 l. 45–51]. This ester boils between xylene and DMT
[2, col. 10 l. 42–46]. It comes from impurities in the acid, from decomposition in the
reactor, or both [2, col. 2]. Purified acid may bring too little of it, so the design needs
a start-up charge or a different column split. This is **OPEN**.

**Crystallisation is not in the reference case.** It belongs to the Witten train, and
to a historical acid-esterification plant (Amoco, Decatur) that filtered and recrystallised
[1, Figure II-6, p. 24]. It is the fallback if distillation misses the 100 ppm
limit.

## Plant balance to reproduce

Tennessee Eastman, Kingsport, permit forms signed June 1974 [1, Appendix A]. The forms
give the same number for design capacity and actual loading, so these are rounded
nominal rates, not a measured balance.

| lb/h | B-237-1 | B-237A-1 | B-261-1 | B-261A-1 | Sum |
| --- | ---: | ---: | ---: | ---: | ---: |
| Terephthalic acid | 15,430 | 10,800 | 10,800 | 24,690 | 61,720 |
| Methanol make-up | 6,100 | 4,270 | 4,270 | 9,760 | 24,400 |
| Xylene | 28 | 24 | 24 | 45 | 121 |
| **DMT** | **17,800** | **12,500** | **12,500** | **28,500** | **71,300** |
| Water | 3,010 | 2,100 | 2,100 | 5,420 | 12,630 |
| Methyl 4-formylbenzoate | – | 77 | 365 | – | 442 |
| Methyl p-toluate | – | – | 230 | – | 230 |
| Sludge | 230 | – | – | – | 230 |
| Form pages | A-131, A-132 | A-146, A-147 | A-164, A-165 | A-188, A-189 | |

At 8,400 h/a the sum is 599 million lb/a, which matches the 600 million the report
states [1, p. 32]. The trains exchange purge streams, so only the sum is used below. The
report's own Figure II-10 and its p. 38 give some of these rates and
capacities to other trains than the forms do; the forms are followed here.

The shared **methanol refining column** took 90,000 lb/h crude methanol and returned
89,400 lb/h [1, pp. A-146, A-147]. Its vent was metered and analysed at 416 dimethyl
ether, 103 methyl acetate, 53 acetaldehyde and 29 methanol, together 601 lb/h [1, p. A-162].
That matches the 600 lb/h difference between feed and product.

| kg per t DMT | Kingsport, calculated | Stoichiometry | Patent example [3, col. 4 table] |
| --- | ---: | ---: | ---: |
| Terephthalic acid | 865.6 | 855.5 | 862 |
| Methanol make-up | 342.2 | 330.0 | – |
| Methanol returned to the reactor | 1,254 | – | 1,250 |
| Xylene make-up | 1.7 | 0 | – |
| Dimethyl ether | 5.8 | 0 | – |

The molar yields are 98.8 % on acid and 96.4 % on methanol. The methanol returned agrees
with the patent within 1 %, so the 10:1 feed ratio is consistent with the plant.

**Where the extra methanol goes.** Make-up exceeds stoichiometry by 12.2 kg/t.
Listed outlets explain 11.7 of it, as methanol equivalents (rows are rounded):

| Outlet | kg methanol per t DMT |
| --- | ---: |
| Dimethyl ether (2 CH₃OH → C₂H₆O + H₂O) | 8.1 |
| Methyl 4-formylbenzoate and methyl p-toluate | 1.9 |
| Product-tank vents, 45.8 lb/h counted as methanol [1, Table II-7, p. 39] | 0.6 |
| Methyl acetate | 0.6 |
| Methanol in the refining vent | 0.4 |

**Dimethyl ether is therefore the main methanol loss**, and most of the excess acid is
impurity: the two purged esters account for 8.6 of the 10.1 kg/t.

## Screening balance, reference case

Calculated for this brief with the library's molar masses. **ASSUMED:** dimethyl ether,
methanol vents, xylene loss and sludge as at Kingsport; sludge counted as DMT; pure
acid, hence no aldehyde, p-toluate, methyl acetate or acetaldehyde. DMT is counted as pure; the
specification allows less than 0.1 kg/t of impurities, which is within the rounding.

| kg per t DMT | In | Out |
| --- | ---: | ---: |
| Purified terephthalic acid | 858.3 | |
| Methanol make-up | 340.2 | |
| Xylene make-up and loss | 1.7 | 1.7 |
| DMT | | 1,000.0 |
| Water | | 188.4 |
| Dimethyl ether | | 5.8 |
| Methanol vents | | 1.0 |
| Sludge | | 3.2 |
| Total | 1,200.2 | 1,200.1 |

Both sides close within rounding. For the 12.9 t/h train this is 11.1 t/h acid, 4.4 t/h
make-up methanol and about 16 t/h methanol to refining.

## Methanol loop, co-products and vents

- **Loop.** Reactor vapour, methanol column, refining column, storage, slurry tank.
  About 1.25 t of methanol per t DMT is evaporated at each pass, so the feed
  ratio is expected to weigh heavily on energy use. [2, col. 10 l. 73–75] says 3:1 to 4:1 or lower may
  work; no plant data support that here.
- **Water.** All reaction water leaves through this loop with some methanol. The
  water-rich layer in [2, col. 9 l. 1–4] still held 58.3 % methanol, so it needs its
  own stripping. Residual methanol in wastewater is **OPEN**.
- **Dimethyl ether.** Vent it to a fuel or oxidiser system. Decatur burned it
  in hot-oil furnaces [1, pp. 21 and 26], and Eastman planned an incinerator at Columbia
  [1, p. 40]. The reference case takes combustion with no product credit.
- **Rate at a second plant.** The Columbia application gives 583 lb/h dimethyl ether
  for an *estimated* 522 million lb/a DMT [1, p. 40], or 9.4 kg/t at 8,400 h/a
  (**ASSUMED**). Use 5.8 as the base and 9.4 as the high case.
- **Bromine.** Columbia also listed 52 lb/day of organic bromide in that vent
  [1, p. A-206]. Its acid unit stored hydrobromic acid [1, Figure II-14]. Check bromine
  in the purchased acid before choosing the oxidiser.
- **Co-products.** None is sold in the reference case. The crude-acid variant purges
  methyl 4-formylbenzoate and methyl p-toluate.
- **Regulation.** DMT is listed in Table 1 to 40 CFR part 63 subpart F [9]. Which
  requirements would apply is not assessed.

## Overlap in the library

| Entry | What this process would change |
| --- | --- |
| `terephthalic-acid-1` | Becomes the acid supplier. No change for the reference case. The test train needs 93 kt/a of its 1,000 kt/a. Its rejected "DMT route" stays rejected there |
| `p-xylene-1` | No direct link. Only a later Witten entry would buy p-xylene |
| `pet-1` | No change: it feeds acid. Its note that DMT has no library producer would need an update. A DMT-fed polyester variant would release methanol and need its own recovery |
| `cyclohexanedimethanol-1` (#1426) | Makes DMT internally with ideal conversion. It could buy DMT instead, but would then export methanol. Its conversion and methanol assumptions can be checked against this brief |
| `bhet-pet-glycolysis-1` | Separate route. Making DMT from waste PET by methanolysis is outside this issue |
| PBT (#1137), isophthalic acid (#733) | Possible consumer; related acid, out of scope |
| `chemicals/chemicals.yaml` | `dimethyl-terephthalate` exists with molar mass only. Melting point, vapour pressure and heat data must be added with sources |

**Existing Tier-0 activity.** `dimethyl-terephthalate-witten-process` in
`lci/open/chemicals-organics-b3.yaml` assumes 92 % yield on p-xylene, above
both figures in [7], and assumed steam (1.5 kWh/kg) and electricity (0.5 kWh/kg). This brief
does not change it. A sourced esterification entry would replace a different route, so
keep both names distinct. #599 and #608 cover the acid and PET entries.

No package property value (ADR 0037) is used in this brief. The only DMT property taken from
the library is the molar mass, 194.186 g/mol.

## Open points

- **Energy.** No open source read gives steam, fuel or power per tonne. Calculate it
  from a solved flowsheet; do not reuse the Tier-0 figures as evidence.
- **Kinetics and equilibrium.** Rates for both esterification steps, dimethyl ether
  formation, and residence time at 300 °C. The alternative gas-phase reactor
  over a catalyst (290–330 °C, 1:3 acid to methanol by weight [11, claims 6–8])
  is not developed.
- **Phase equilibrium.** Methanol, water, xylene and DMT, including the liquid–liquid
  split; monoester and DMT at vacuum; DMT with dimethyl isophthalate.
- **Product purity.** Whether distillation alone gives less than 100 ppm total impurities, and
  the isophthalic acid content of the purchased acid.
- **Purified-acid effects.** Xylene-column freezing, need for the aldehyde
  purge, sludge rate and ester colour.
- **Current practice.** Operating plants, their routes and a present-day specification. The
  plant data are from 1974 to 1976.
- **Xylene.** Isomer choice and where the make-up leaves.
- **Hazards: not assessed.** The inventory shows hot methanol vapour under pressure,
  dimethyl ether, xylene, combustible organic dust, and lines that block if they cool
  below about 141 °C. Fire, explosion, relief and exposure need review.

## Next deliverable

After review, draw a **block flow diagram**: slurry, reactor, methanol column, methanol
refining, xylene column, product column, monoester reactor, residue and vent oxidiser. Then
make a **process flow diagram** with three recycles (methanol, xylene, monoester) solved
as tears. First reproduce the Kingsport balance with crude acid, then switch
to purified acid and test the product against the 100 ppm limit. Energy and equipment sizes
follow once property data are sourced.

## Source register

Read for this brief. Numbers come only from sources 1–9 and 11 and from the library's own files.

1. Durocher, Spawn, Galkiewicz and Bornstein, GCA Corporation (1976), *Screening Study to
   Determine Need for Standards of Performance for New Sources of Dimethyl Terephthalate and
   Terephthalic Acid Manufacturing*, for the US EPA, GCA-TR-76-17-G, 450R76105,
   [NEPIS 9100FU0Q](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100FU0Q.TXT). Public EPA
   contract report; facts only, no figure reproduced. Read as page images: Sections I and II in
   part, and the Appendix A pages cited.
2. [US 3,227,743](https://patents.google.com/patent/US3227743A/en), Shaw and Piazza, Eastman
   Kodak (1966). Public patent text. Read in full.
3. [US 3,839,414](https://patents.google.com/patent/US3839414A/en), Windle, Eastman Kodak
   (1974). Public patent text. Read in full.
4. [US 8,541,616 B2](https://patents.google.com/patent/US8541616B2/en), Bustamante et al.,
   Eastman Chemical (2013). Public patent text. Read in full.
5. [US 4,642,369](https://patents.google.com/patent/US4642369A/en) (1987), Dynamit Nobel, Witten process with
   methanol vapour compression. Public patent text. Read in full.
6. [US 5,286,896](https://patents.google.com/patent/US5286896A/en) (1994), Hüls, DMT intermediate
   product of specific purity. Public patent text. Read cols. 1–12; tables skimmed.
7. [US 5,869,736](https://patents.google.com/patent/US5869736A/en) (1999), Hüls, oxidation in the
   Witten-Hercules process. Public patent text. Read cols. 1–5 and 8.
8. [US 4,058,663](https://patents.google.com/patent/US4058663A/en) (1977), stabilisation of
   molten DMT. Public patent text. Read cols. 1–2 and the test tables.
9. [40 CFR part 63, subpart F](https://www.ecfr.gov/current/title-40/part-63/subpart-F),
   Table 1. United States federal regulation. Only the DMT listing was checked.
10. Industrial status, no numbers used except the closure year reported on #732:
    [Eastman DMT product page](https://www.eastman.com/en/products/product-detail/71001795/dimethyl-terephthalate-dmt)
    (read; molten truckloads) and [Oxxynova history](https://oxxynova.com/de/home/en/about-us/)
    (the address now leads to an industrial-park site, so the closure was **not** confirmed
    here). All rights reserved.
11. [US 3,940,431](https://patents.google.com/patent/US3940431A/en) (1976), gas-phase
    esterification with product recycle. Public patent text. Claims read.

Pointer only, not consulted, no numbers used:
[Ullmann's, Terephthalic Acid, Dimethyl Terephthalate, and Isophthalic Acid](https://doi.org/10.1002/14356007.a26_193.pub3),
sections 3.5 and 3.6, known here through the scope note on #732.

No table, figure or passage from a source is reproduced; the tables above are compiled
or calculated for this brief.
