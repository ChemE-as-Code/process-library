# Azelaic acid by ozonolysis of oleic acid | design brief for #1571

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a
flowsheet, a plant balance or an inventory. Abbreviations: AZ azelaic acid (nonanedioic acid),
PA pelargonic acid (nonanoic acid), OA oleic acid, MOP the mixed oxidation products of the
cleavage. ASSUMED marks a choice or an estimate without a source. Figures marked * are calculated
in section 8 from the sources' own figures.

## 1. Overlap check (2026-12-27)

No `coverage.yaml` entry, no process folder and no registry chemical covered azelaic acid,
pelargonic acid or oleic acid before this change. The closest entry is the sibling brief
`sebacic-acid-1` (#1572): the other oleochemical dicarboxylic acid, from castor oil by alkaline
cleavage, with its own co-products. The two share nothing but the product family and the
purification idea (acid isolation, crystallisation or flaking); no operation carries over.

| Library entry | Role here | Rate in its files | Need or supply here |
|---|---|---|---|
| (oleic acid) | **The feed. No library process makes fatty acids**: `biodiesel-1` makes methyl esters from soybean oil and `glycerol-1` refines the glycerol beside them; `fatty-amines-1` buys its lauric acid, and `epoxidized-soybean-oil-1` buys the oil | - | 9.6 kt/a* at the proposed 5 kt/a AZ: **a gap** (fat splitting #978, tall oil #810) |
| `asu-1` | Supplier of the oxygen: `oxygen/gox-30barg-99.5`, >= 99.5 mol% | 500 t/d GOX | 2.7 kt/a*, 8.1 t/d*, 1.6 %* of that plant. Purity fits; 30 barg is far above what the loop needs, so a let-down or a lower-pressure grade is open (O-07) |
| `power-generation-1`, the `electricity` utility | Ozone generation is the dominant power demand | - | 13 to 27 GWh/a* on vendor figures (section 6), not from a plant source |
| `hydrogen-peroxide-1` | Oxidant of the H2O2 alternative route | 50 kt/a H2O2 (100 %) | 3.6 kt/a* stoichiometric at 5 kt/a AZ, 7 %* of that plant, **alternative only** |
| `nitric-acid-1` | Oxidant of the nitric-acid alternative | 1000 t/d HNO3 | 4.5 kt/a* stoichiometric, about 1 %* of that plant, **alternative only**; it brings the N2O question of `adipic-acid-1` and `nox-n2o-abatement-1` |
| `potassium-permanganate-1` | Oxidant of the permanganate alternative | 10 kt/a KMnO4 | 11.2 kt/a* stoichiometric, more than that whole plant, and 6.2 kt/a* of MnO2 to handle: **the alternative is not scalable on library supply** |
| `utility-wwtp`, `waste-incineration-1` | Extraction water and the plant residue | - | Residue 0.68 kt/a*; the extraction water load is unquantified (O-06) |
| `asu-1`, `chlor-alkali-1`, `hydrogen-1` and the other gas plants | No other link | - | None |

**No ozone generation exists in the library** (#1202 covers it). It is inside this boundary
(D-002), so it is not a supply link but a unit to be designed; its electricity is the link.

The issues #306, #174, #950, #978, #810, #1202, #1210, #1572 and #1573 named by #1571 were **not
checked**: this work had no access to GitHub issues. The route overlap was checked against
`coverage.yaml`, the `processes/` folders and `chemicals/chemicals.yaml` only.

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is
reproduced, and no patent clearance is implied. Patents were read as Google Patents machine-read
text; no figure was checked on a scan. **No value from Ullmann's or any other licensed
encyclopedia or database is used here**: #1571 and its comment give locators in Ullmann's
*Dicarboxylic Acids, Aliphatic* (pub3) and *Fatty Acids* (pub2), and those articles were **not
read** for this brief. Where a figure below could also be found there, it comes from the open
source named beside it.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | [US 2 813 113](https://patents.google.com/patent/US2813113A/en), Goebel et al. (Emery Industries), 1957 | **In full** | The selected route: absorber, oxygen loop, cascade of scission reactors, both stills, hot-water extraction, flaking, and the 1000 lb worked example that is the basis of sections 5 and 8 |
| S2 | [US 3 402 108](https://patents.google.com/patent/US3402108A/en), Oehlschlaeger and Rodenberg (Emery), 1968 | Description | The purification train to a >= 90 wt% grade: ozone bleaching of the aqueous solution, octane extraction, crystallisation, final distillation; the statement that the route in use is ozonisation of commercial oleic acid; the composition classes of the MOP |
| S3 | [US 5 973 173](https://patents.google.com/patent/US5973173A/en), Henkel, 1999 | Description and Tables 1-6 of the pilot tests | The composition of the prepurified acid, anhydride formation in the stills and its splitting with water, the two-column finishing with its pressures, temperatures and recoveries |
| S4 | [US 5 543 565](https://patents.google.com/patent/US5543565A/en), 1996 | Description | The absorber temperature limit, the 17 wt% ozone uptake, the reactor cascade of 2 to 10 vessels, oxidation catalysts, fine-bubble oxygen |
| S5 | [US 5 420 316](https://patents.google.com/patent/US5420316A/en), 1995 | Description | The carbonyl value of the MOP and why it must be reduced (colour and chain-stopping in the polyesters); the solid manganese catalyst and the effluent manganese problem |
| S6 | [US 4 185 025](https://patents.google.com/patent/US4185025A/en), 1980 | Description | Heat of ozonisation per kg of ozone, the 10-50 °C limit of the absorber, the gas/liquid volume ratio, the explosive decomposition of ozonised products |
| S7 | [US 7 825 277 B2](https://patents.google.com/patent/US7825277B2/en), 2010 | Background | The ozone concentration customary in conventional reactors (about 2 %), hot spots, why air or CO2 is sometimes used instead of pure oxygen, recycle-gas treatment cost |
| S8 | [US 2 450 858](https://patents.google.com/patent/US2450858A/en), Emery, 1948 | Description, Examples I-IV | The chromic/sulfuric route that S1 replaced: product split, reagent circulation, electrolytic regeneration |
| S9 | [US 5 380 928](https://patents.google.com/patent/US5380928A/en), 1995 | Description, Examples 1-4 | The peroxy-acid plus nitric acid/vanadium route and its yields on tall oil and canola fatty acids; its account of the cost and the safety control of the ozone route |
| S10 | Soutelo-Maria et al. (2018) Catalysts 8, 464, [doi:10.3390/catal8100464](https://doi.org/10.3390/catal8100464), CC BY 4.0 | Sections 2.1, 4, 6 | Ozonolysis as the only industrial cleavage route and its named operators; the ozone concentration in an air-fed plant; the Emery purification sequence; the one hydrogen peroxide plant and its catalyst recovery |
| S11 | Milizia et al. (2021) Polymers 13, 4091, [doi:10.3390/polym13234091](https://doi.org/10.3390/polym13234091), CC BY 4.0 | Production sections | Yields reported for the alternative oxidants (performic acid with ozonolysis, tungsten/H2O2, microwave decomposition, chemo-enzymatic, fermentative) |
| S12 | Brenna et al. (2020) Molecules 25, 1882, [doi:10.3390/molecules25081882](https://doi.org/10.3390/molecules25081882), CC BY 4.0 | Introduction, conclusions | The chemo-enzymatic alternative at 44 % isolated yield; the market value of azelaic acid (94 million USD in 2017) and that plastics and lubricants take over 70 % of it; that the present production is entirely ozonolysis |
| S13 | Kim et al. (2019) ACS Sustainable Chem. Eng. 7, 16923, [doi:10.1021/acssuschemeng.9b04723](https://doi.org/10.1021/acssuschemeng.9b04723) | **Abstract only** (paywalled) | The fermentation alternative on pelargonic acid: 30.1 g/L, 0.30 g/L-h, 90 % molar yield, and the authors' estimate of 95 % molar carbon yield when combined with ozonolysis |
| S14 | Cataldo (2013) Chem. Phys. Lipids 175-176, 41, [doi:10.1016/j.chemphyslip.2013.08.002](https://doi.org/10.1016/j.chemphyslip.2013.08.002) | **Abstract only** (paywalled, through FAO AGRIS) | DSC decomposition of an ozonide of **ethyl oleate**: exotherm at 150-155 °C, 243 kJ/mol at O3/C=C about 1 |
| S15 | ProMinent product pages for the OZONFILT OZMa and DULCOZON OZLa ozone generators ([OZMa](https://www.prominent.com/en/Products/Products/Disinfection-Systems-and-Oxidation-Systems/Ozone-Systems/p-ozonfilt-ozma.html), [OZLa](https://www.prominent.com/en/Products/Products/Disinfection-Systems-and-Oxidation-Systems/Ozone-Systems/p-ozonfilt-ozla.html)) | Technical data read | Specific energy of ozone generation: 16.5 Wh/g at 20 g/Nm3 from air, below 8.0 Wh/g at 10 wt% from oxygen with 0.7 L cooling water per g |
| - | Ullmann's, *Dicarboxylic Acids, Aliphatic* (pub3) and *Fatty Acids* (pub2) | **Not read here** (licensed); #1571 gives the locators | Nothing: no value is taken from them |
| - | BREFs | None opened; no BREF chapter on oleochemical dicarboxylic acids is known to us, and none was searched systematically | Nothing |

Market-research reports on the azelaic acid volume (several were listed by a web search) were
**not used**: they are paywalled commercial estimates that disagree with each other by a factor of
four, and none is an open source. The only sourced market figure here is S12's value in USD.

## 3. Route comparison

Per-tonne reagent figures are the stoichiometric minima of section 8, not plant consumptions.

| | A. Ozonolysis + O2 cleavage (**selected**) | B. H2O2 / tungsten (two-stage) | C. Nitric acid after peroxy-acid derivatisation | D. Permanganate | E. Ru-catalysed | F. Fermentation |
|---|---|---|---|---|---|---|
| Oxidant | O3 made on site from O2, then gaseous O2 | H2O2 (35-60 %), W catalyst, then Co | H2O2/formic or acetic acid, then HNO3 with a V catalyst | KMnO4 | H2O2 or O2 with Ru, or NaIO4 | Air (the yeast's own oxidase) |
| Conditions | Absorber below 45 °C; scission and oxidation 75-120 °C, best just below 100 °C, 4-8 h (S1, S4, S6) | Hydroxylation then cleavage, about 85-130 °C in the laboratory work S10/S11 survey | Derivatisation about 4 h, cleavage 65-70 °C, 4.5-5 h for oleic acid (S9 Examples 1-4) | Aqueous emulsion, neutral pH, ambient (S11, citing emulsion work) | 85-130 °C, batch (S10, S11) | 180 h fermentation in one patent account (S11); fed batch on pelargonic acid 30.1 g/L (S13) |
| Yield reported | **52 wt% AZ and 40 wt% PA on the oleic acid charged** = 78.0 %* and 71.4 %* of theory (S1 example) | 79-82 % AZ and PA with phosphotungstate; 70-87 % with other oxides; 71 % with phosphotungstic acid (S11) | 96 % diacid of which 66 % AZ, on tall oil fatty acid (S9 Example 1); oleic acid itself takes twice the time | Not stated as a yield; emulsion work reports AZ and PA beside dihydroxy-, ketohydroxy- and diketostearic acids (S11) | 86 % azelaic acid monomethyl ester from **methyl oleate** (Behr et al. 2013, cited by S10/S11) | 90 % molar on pelargonic acid, 30.1 g/L (S13); 67 % by a fermentative patent route (S11) |
| Reagent per t AZ* | 255 kg O3 + 85 kg O2 (plus the O2 that carries them) | 723 kg H2O2 (100 %) | 893 kg HNO3 (to NO) after the peroxy acid | 2239 kg KMnO4, leaving 1232 kg MnO2 | 4545 kg NaIO4 where periodate is the oxidant | Sugar, not stoichiometric |
| Industrial evidence | **The only route in industrial operation** (S2, S10, S12); S10 names three operators | One plant, 35 kt oil/a, on vegetable oils (S10 section 6) | None read; patent examples at laboratory scale | None; historical and laboratory only | None; laboratory only | None for azelaic acid; proposed as a bolt-on to ozonolysis (S13) |
| Main penalty | Ozone: electricity, generator and the ozonide hazard (S9 names the cost, the gas volume and the safety control; S7 the hot spots) | Concentrated H2O2 (decomposition exotherm, flammability limits with organics, S10 section 2.3) and two metal catalysts to recover | Nitric acid: nitroso and nitrate side products and random attack unless the double bond is derivatised first (S9); N2O not quantified in any source read | A stoichiometric metal oxidant and the manganese residue; no library supply could carry it | Stoichiometric periodate, or a noble metal that loses activity over four to five runs (S10) | 180 h cycle, dilute broth, isolation from the broth unproven |

### D-001 Route A, ozonolysis with oxidative cleavage by oxygen

- It is the route in operation (S2 1968, S10 2018, S12 2020 all say so independently) and the only
  one for which an **industrial-scale balance** was read: S1's example carries oleic acid, ozone,
  oxygen, both products, the waste acids and the pitch (section 5).
- B is the only alternative with a plant behind it, but S10's plant runs on vegetable oil esters,
  gives an ester-based product slate and recovers two catalysts; no open balance of it was read.
- C, D and E rest on laboratory or patent-example yields only; D's and E's oxidant demand
  (section 8) rules them out at this capacity.
- F is complementary, not an alternative: S13 proposes it for the pelargonic acid that route A
  already makes, to raise the carbon yield to azelaic acid.
- **Price of A**: the ozone generator's electricity and the handling of an unstable intermediate.
  B stays a named variant in `coverage.yaml` with the alternative oxidants.

Revisit when an open balance of the hydrogen peroxide plant is found.

### D-002 On-site ozone generation is inside the boundary

Ozone cannot be bought or transported: S1 builds the generator into a closed oxygen loop with its
own precipitator and dryer, and S7 treats recycle-gas conditioning as part of the plant's
economics. The generator, the loop and the make-up and bleed of oxygen are therefore inside the
battery limits; only oxygen and electricity cross them. This also makes the plant an ozone
reference for #1202.

### D-003 Pelargonic acid is a co-product, not a by-product

S1 recycles half of the pelargonic acid it makes to the absorber as a diluent and viscosity
reducer, and sells the rest; S2 and S12 both describe the route as making two co-products. On
S1's example the plant sells 0.77 t* of pelargonic acid per t of azelaic acid, 43.5 %* of the two
saleable acids by mass. The brief therefore needs an allocation (section 7), and the outlet for
pelargonic acid is part of accepting the basis.

### D-004 Finishing: distil, extract with hot water, then concentrate

S1 ends at a water-extracted azelaic acid, melted, dried and flaked. S2 and S3 show that this is
not a sellable grade on its own: S2 adds ozone bleaching of the aqueous solution, octane extraction
of the residual monoacids, crystallisation and a final distillation to reach >= 90 wt% with
<= 0.1 wt% monoacids; S3 replaces the crystallisation and filtration by a two-column vacuum
fractionation with the anhydrides split by water in between, because the mother liquor of the
crystallisation still held about 40 wt% of the non-volatile azelaic acid.

**Selected**: S1's train through the hot-water extraction, then S3's two-column finishing with
anhydride splitting. Reasons: S3 gives the only pilot-scale operating data read (column pressures
7/5 mbar at the head, 204/200 °C head temperatures, feed 220 °C, bottoms 234/245 °C, thermal oil
260/278 °C, 94.4 % of the second column's feed recovered overhead) and it removes the step both
S3 and we judge worst, the crystallisation. **ASSUMED**: that S1's extracted acid is the "about
80 wt% azelaic acid" S3 feeds; S3 states that composition (79.0 wt% C9 diacid with C5 to C13
diacids around it) but does not say that it came from S1's train. S2's octane extraction is kept
as a named option for the low-monoacid grade; whether S3's fractionation reaches S2's
<= 0.1 wt% monoacid limit is **not stated** in what was read (O-04).

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 5 kt/a azelaic acid flakes, 8000 h/a: 0.625 t/h | **ASSUMED**. No open production figure was read; S12 gives only a market value (94 MUSD in 2017). A single plant much larger than this could exceed the whole merchant market, so the figure is a normalisation basis, not a market claim (O-01) |
| Operation | Continuous: countercurrent absorber, a cascade of stirred reactors, continuous vacuum stills | S1 (its preferred mode is continuous), S4 |
| Geography | Generic site | ASSUMED |
| Oleic acid | Commercial (technical) oleic acid, iodine value about 90, titre about 5.5 °C, liquid, ambient | S1's example feed. IV 90 equals that of pure oleic acid (89.9*), but it is a total: polyunsaturates can offset saturated acids, so it does not give the oleic acid content, which is **unknown** (O-02); the feed's saturated C12-C18 acids pass through to the insoluble cut. Limits for polyunsaturates, water and colour **unknown** (O-02) |
| Oxygen | >= 99 %, recommended 99.5 %, dry; make-up 0.54 t* per t AZ | S1 (it states why nitrogen above 0.5 % discolours the product and why air enlarges the plant) |
| Diluent | Pelargonic acid from the plant, 0.5 kg per kg of oleic acid | S1's example; alternatives named there (acetic acid, ethyl acetate) are rejected because they would need their own recovery |
| Ozonisation | Countercurrent absorber, cooled over its whole length, below 45 °C; ozone 1.75 wt% in the circulating oxygen; ozone fed to near-complete absorption, raising the feed weight by about 17 % | S1; S4 and S6 give the same temperature ceiling, S6 the 10-50 °C window |
| Oxygen loop | Absorber off-gas through an electrostatic precipitator (organic mist), compressor, cooler and dryer, back to the generator; bleed taken between dryer and generator and used as the oxidant of the second step | S1 |
| Scission and oxidation | Cascade of three reactors (2 to 10 in S4), about 95 °C, fresh ozonide fed into partly reacted material, oxygen blown in, cooling on the first reactors and heating on the last, about 6 h; substantially anhydrous | S1; S4 (bubble size, catalysts); S5 (carbonyl value) |
| End point | Acid number from about 250 to 421; active oxygen down to 4 % of its initial value | S1's example |
| Carbonyl value | Reduced further with oxygen, optionally over a solid manganese catalyst; no target value for azelaic acid is stated in what was read | S5; the figures S5 quotes (6300 to 2700 ppm in 5 h) are for its own system, not this one |
| Still 1 (PA) | 230 °C, 25 mmHg (3.3 kPa(a)) | S1 |
| Still 2 (diacid cut) | 270 °C, 3-4 mmHg (0.4-0.5 kPa(a)); pitch drawn as residue | S1 |
| Extraction | Hot water at 95 °C, about 8 kg per kg of oleic acid; insoluble acids separated | S1 |
| Finishing | Evaporate the water, then S3's two columns at 5-7 mbar head with anhydride splitting by water in between; flaking roller | S3 (D-004); flaking S1 and S3 |
| Product | Azelaic acid flakes, >= 90 wt% C9 diacid; the low-monoacid grade (<= 0.1 wt%) needs S2's extra steps | S2, S3. Colour, water and ash limits **unknown** (O-04) |
| Co-product | Pelargonic acid, distilled, 0.77 t* per t AZ | S1 |
| Design yield | 52 wt% AZ and 40 wt% PA on the oleic acid charged (78.0 %* and 71.4 %* of theory) | S1's example, one patent example in industrial equipment, not a plant average: **ASSUMED** to carry over |

**Boundary**, gate to gate. **Inside**: oleic acid day tank, ozone generation and the whole oxygen
loop (D-002), absorber, scission and oxidation cascade, carbonyl-value reduction, both vacuum
stills, hot-water extraction, water evaporation, the finishing columns with anhydride splitting,
flaking and bagging, off-gas handling with ozone destruction. **Outside**: making the oleic acid
(fat splitting or tall oil fractionation) and the oxygen, growing and crushing the oilseed,
electricity generation, treating the extraction water, burning the pitch, selling or upgrading the
insoluble acid cut, storage beyond the day tank, transport, and every ester or polymer made from
either acid.

**Streams at the boundary**: azelaic acid flakes; pelargonic acid; the water-insoluble acid cut;
the still pitch; the extraction water; the oxygen bleed with the gaseous decomposition products of
the cleavage; vents from the stills and the vacuum system.

## 5. Process outline and the reactions

1. **Dilution.** Commercial oleic acid is mixed with pelargonic acid from the plant (0.5 kg/kg) to
   hold down the viscosity of the ozonide (S1, S4).
2. **Ozonisation.** The mixture flows down a cooled countercurrent absorber against ozonised
   oxygen; the ozone adds to the double bond, raising the weight by about 17 %. The gas leaves
   with only a trace of ozone (S1).
3. **Gas conditioning.** Off-gas through the electrostatic precipitator, compressor, cooler and
   dryer back to the generator; a bleed keeps the inerts down and becomes the oxidant of step 4
   (S1).
4. **Scission and oxidation.** The ozonide is fed into a cascade of stirred reactors held near
   95 °C and blown with oxygen: the ozonide splits into an acid and an aldehyde and the aldehydes
   are oxidised to acids in the same vessel, which S1 says gives about 10 % more azelaic acid than
   doing the two in series, because the aldehydes polymerise if they are left standing.
5. **Carbonyl-value reduction.** Further oxygen, optionally over a solid manganese catalyst,
   because residual aldehydes and ketones colour the product and stop the polyester chains (S5).
6. **Pelargonic still.** Pelargonic acid overhead at 230 °C and 3.3 kPa(a); part recycled to
   step 1, the rest sold (S1).
7. **Diacid still.** The dicarboxylic acids plus the monoacids above C9 overhead at 270 °C and
   0.4-0.5 kPa(a); pitch as residue (S1).
8. **Hot-water extraction.** The distillate is taken up in water at 95 °C; the diacids dissolve
   and the saturated C14-C18 acids and the other water-insoluble acids are separated (S1, S2).
9. **Finishing.** The water is evaporated and the roughly 80 wt% acid concentrated in the two
   vacuum columns of S3 with the anhydrides split by water in between; the product is flaked
   (D-004).

Reactions (the brief's own balances; checked element by element):

- **R1, ozonide formation:** C18H34O2 + O3 -> C18H34O5 (C 18, H 34, O 5 on each side). S1 states
  one molecule of ozone per double bond, which is the 17 wt% uptake: 47.997 / 282.468 = 17.0 %*.
- **R2, scission:** the ozonide splits into **one acid and one aldehyde** (S1), on either side of
  the former double bond. Both splits balance on their own:
  C18H34O5 -> C9H16O4 (azelaic acid) + C9H18O (nonanal), or
  C18H34O5 -> C9H16O3 (azelaic half-aldehyde) + C9H18O2 (pelargonic acid)
  (C 18, H 34, O 5 on each side of both). Which of the two dominates is **not stated** in any
  source read, and the split products are not isolated in the plant, so the brief carries only the
  overall reaction R4 and leaves the ratio open (O-03).
- **R3, aldehyde oxidation:** C9H16O3 + 1/2 O2 -> C9H16O4 and C9H18O + 1/2 O2 -> C9H18O2.
  S1 states the theory in the same way: four oxygen atoms are added to the double bond, three of
  them by the ozone, so the second step adds one third as much oxygen as the first.
- **Overall, R4:** **C18H34O2 + O3 + 1/2 O2 -> C9H16O4 + C9H18O2**
  (C 18 = 9 + 9; H 34 = 16 + 18; O 2 + 3 + 1 = 4 + 2). Masses: 282.468 + 47.997 + 15.999 =
  346.464 = 188.223 + 158.241, so the balance closes to the gram (section 8).
- Side reactions are **not balanced**: S1 reports gaseous decomposition products, waste acids and
  pitch but identifies none, and the saturated acids of the feed pass through unreacted.

Alternative routes, as net reactions (the oxidant's own balance, not a design):

- **B:** C18H34O2 + 4 H2O2 -> C9H16O4 + C9H18O2 + 4 H2O (C 18, H 42, O 10 on each side, counting
  the peroxide's hydrogen).
- **D:** 3 C18H34O2 + 8 KMnO4 -> 3 C9H16O4 + 3 C9H18O2 + 8 MnO2 + 4 K2O + ... ; the potassium is
  left as an unbalanced base because the sources read do not state the alkali or the salt formed,
  so section 8 gives only the eight-electron demand.
- **C:** the same eight electrons taken by nitric acid reduced to NO: 8/3 mol HNO3 per mol.

## 6. Utilities, links and wastes

| Stream | Link or treatment | State of knowledge |
|---|---|---|
| Oleic acid | **None in the library**, purchased (#978, #810) | 9.6 kt/a* at 5 kt/a AZ |
| Oxygen | `asu-1` (`oxygen/gox-30barg-99.5`) | 2.7 kt/a*, 8.1 t/d*; pressure far above the need (O-07) |
| Electricity (ozone) | The `electricity` utility; `power-generation-1` as a generic supplier | **2.6 MWh per t AZ* at 8.0 Wh/g (oxygen-fed, 10 wt% ozone) and 5.4 MWh per t AZ* at 16.5 Wh/g (air-fed, 20 g/Nm3), both vendor figures for water-treatment generators (S15): 13 to 27 GWh/a* at 5 kt/a.** Transfer to a 1.75 wt% process generator is **ASSUMED and probably optimistic**: S15's low figure is for 10 wt% ozone, and specific energy rises as the concentration falls |
| Cooling water | `utility-cooling-tower` | The absorber's reaction heat (below), the reactors, the generator (S15 states 0.7 L per g of ozone for its own machine) and the condensers. No plant figure read |
| Steam and heat | `utility-steam-ng-boiler`; S3 heats its evaporators with **thermal oil at 260-278 °C**, which steam at a sane pressure cannot reach | The library has no heat-transfer-fluid entry, so the finishing columns' heat source is an open point (O-08) |
| Extraction water | `utility-wwtp` after the evaporator; part may be recycled | 15.4 t* per t AZ in S1's example, mostly evaporated and in principle recoverable; the dissolved load is **unknown** (O-06) |
| Insoluble acid cut | Sale as a fatty acid cut, or fuel | 0.35 t* per t AZ (18 wt% of the oleic acid). S1 calls them waste acids; whether they are saleable decides the allocation (O-05) |
| Pitch | `waste-incineration-1` | 0.135 t* per t AZ (7 wt% of the oleic acid) |
| Oxygen bleed and vents | Ozone destruction and a vent treatment | S1 discards the bleed with the gaseous cleavage products; its composition is **unknown**, and residual ozone must be destroyed (section 9) |

**Reusable operations for the library**: ozone generation with a closed, dried oxygen loop
(#1202); a gas-liquid absorber with distributed cooling; a cascade of oxidation reactors with
staged cooling and heating; hot-water extraction of a diacid from a monoacid cut; vacuum
fractionation at a few mbar with thermal oil. The same operations serve brassylic acid from erucic
acid, which #1571 puts out of scope and which is not treated here.

## 7. Allocation (proposed)

Two saleable acids leave one reaction, so an allocation is needed. Against the hierarchy of
`docs/system-model.md`:

1. **Subdivision is impossible**: both acids are the two halves of one cleaved molecule.
2. **No clear physical relationship**: they are not two states of one separation (so not
   exergy, step 2a) and neither is a fuel or hydrogen (so not energy content, step 2b).
3. **Therefore step 3, the WBCSD rule**: economic allocation if the highest-to-lowest price per kg
   of the co-products is above 5, mass allocation otherwise.

**Proposed: mass allocation, 56.5 % to azelaic acid and 43.5 % to pelargonic acid**, the split of
S1's example (520 and 400 lb per 1000 lb of oleic acid; the stoichiometric split in R4 is
54.3 : 45.7*), **pending the prices that step 3 actually needs**. What is missing:

- **Prices per kg of both acids from an open source.** None was read. If the ratio turns out above
  5 (pharmaceutical-grade azelaic acid against herbicide-grade pelargonic acid could reach it),
  the rule gives economic allocation instead, and the registry would need a `price` for both.
- **Whether the insoluble acid cut is sold** (O-05). At 0.35 t per t AZ it is far above the 1 % of
  output mass that the rule ignores, so if it is a product it enters the split; if it is burnt it
  is a cut-off energy-recovery output with no credit.
- The grade split of azelaic acid itself (technical against pharmaceutical) would subdivide the
  finishing, not the reaction.

No entry is proposed in `lci/mappings.yaml`: #1571 keeps the LCI out of scope, and a curated
allocation entry belongs with the dataset that needs it.

## 8. Derived numbers

Molar masses from the IUPAC 2021 abridged atomic weights (g/mol): oleic acid 282.468, azelaic acid
188.223, pelargonic acid 158.241, ozone 47.997, O2 31.998, KMnO4 158.032, MnO2 86.936, HNO3
63.012, H2O2 34.014, NaIO4 213.890. S1's example is in pounds; every ratio below is dimensionless
or per tonne, so no conversion is needed.

- **Stoichiometric minimum of R4, per t of oleic acid**: ozone 47.997/282.468 x 1000 = 169.9 kg
  (the 17.0 % weight gain S1 reports); second-step oxygen 15.999/282.468 x 1000 = 56.6 kg;
  azelaic acid 666.4 kg; pelargonic acid 560.2 kg. Mass split 188.223/346.464 = 54.3 % azelaic.
- **Per t of azelaic acid**: oleic acid 1500.7 kg, ozone 255.0 kg, second-step oxygen 85.0 kg,
  pelargonic acid 840.7 kg. Total oxygen if ozone is counted as oxygen: 340.0 kg.
- **S1's example, per t of azelaic acid** (divide each figure by 520 lb): oleic acid 1.923 t;
  ozone 9700 x 0.0175 = 169.75 lb, so 0.326 t; oxygen added to the system 280 lb, 0.538 t;
  pelargonic acid sold 400 lb, 0.769 t; insoluble acids 180 lb, 0.346 t; pitch 70 lb, 0.135 t;
  extraction water 8000 lb, 15.385 t.
- **Yield of the example**: azelaic 520/666.4 = **78.0 %** of theory on the oleic acid charged;
  pelargonic 400/560.2 = **71.4 %**. Its ozone charge, 169.75 lb per 1000 lb of oleic acid, is
  the stoichiometric 169.9 kg/t to within 0.1 %: the example adds **no measurable ozone excess**
  over pure oleic acid. Both yields count the whole commercial feed as pure oleic acid. **The origin
  of the 22 % shortfall in azelaic acid is open** (O-03): it cannot be divided between the feed
  (saturated acids, polyunsaturates, other double-bond positions), incomplete conversion in any
  step, side reactions and separation losses without the feed composition and the conversions. No
  feed composition and no oleic acid conversion was read in S1.
- **Iodine value of pure oleic acid**: 2 x 126.904/282.468 x 100 = 89.9 g I2 per 100 g, against
  the IV 90 of S1's feed.
- **At 5 kt/a azelaic acid and 8000 h/a** (0.625 t/h): oleic acid 9.6 kt/a; ozone 1.63 kt/a;
  oxygen make-up 2.69 kt/a = 8.1 t/d, 1.6 % of `asu-1`'s 500 t/d; pelargonic acid 3.85 kt/a;
  insoluble acids 1.73 kt/a; pitch 0.68 kt/a.
- **Ozone electricity**: 0.326 t O3 per t AZ x 8.0 kWh/kg = 2.6 MWh per t AZ (13.1 GWh/a);
  x 16.5 kWh/kg = 5.4 MWh per t AZ (27.0 GWh/a). Both from S15's vendor data; see section 6 for
  why the transfer is ASSUMED.
- **Heat of ozonisation**: S6 gives about 2000 kcal per kg of ozone, i.e. 2000 x 4.184 / 1000 =
  **8.37 MJ per kg of ozone**. S6 also gives about 100 kcal per mol of double bonds, which is
  418.4 kJ/mol / 0.047997 kg/mol = 8.72 MJ/kg, 4 % higher: the two are rounded figures, and the one
  per kg of ozone is used here. Per kg of **undiluted** oleic acid that is 0.1699 x 8.37 =
  1.42 MJ/kg; with a liquid heat capacity of 2.0 kJ/(kg K) (**ASSUMED**, no measured value read),
  per kg of oleic acid charged, the adiabatic rise would be about 710 K.
  This is the reason for S1's cooled, countercurrent, pelargonic-diluted absorber and for the
  45 °C ceiling, and it is the number a reactor design must start from.
- **Alternative oxidants, eight electrons per molecule cleaved** (four oxygen atoms added):
  KMnO4 to MnO2 gives 3 electrons per Mn, so 8/3 mol per mol = 2.667 x 158.032/188.223 =
  **2.239 kg KMnO4 per kg AZ**, leaving 2.667 x 86.936/188.223 = **1.232 kg MnO2 per kg AZ**;
  HNO3 to NO, also 3 electrons, **0.893 kg/kg AZ**; H2O2, 2 electrons, 4 mol per mol =
  4 x 34.014/188.223 = **0.723 kg/kg AZ**; NaIO4 to NaIO3, 2 electrons, 4 mol per mol =
  **4.545 kg/kg AZ**. At 5 kt/a azelaic acid: 11.2 kt/a KMnO4 against the 10 kt/a of
  `potassium-permanganate-1`; 3.6 kt/a H2O2 against the 50 kt/a of `hydrogen-peroxide-1`;
  4.5 kt/a HNO3 against the 1000 t/d of `nitric-acid-1`.
- **S3's finishing recovery**: its improved test takes 60.0 kg/h of 78.9 wt% azelaic acid into the
  first column and draws 40.7 kg/h at 91.88 wt% from the second (its comparison test), i.e.
  40.7 x 0.9188 / (60.0 x 0.789) = **79.0 %** of the azelaic acid fed; with the anhydride splitting
  the distillate share rises from 85.0 to 94.4 % of the second column's feed and the residue falls
  from 15 to 5 % of it. S3's own statement, "approximately 10 % more distillate", agrees.

## 9. Hazards to carry forward

| Hazard | Evidence | Consequence for the design |
|---|---|---|
| **Ozonide and peroxide decomposition** (the governing hazard) | S6: ozonised products tend to decompose explosively, which is why it keeps the liquid hold-up of each reactor low; S7: the products are unstable and can decompose explosively, and hot spots are the risk; S14: an **ethyl oleate** ozonide decomposes exothermically at 150-155 °C with 243 kJ/mol | Low hold-up, no accumulation of neat ozonide, dilution with pelargonic acid, distributed cooling, a temperature trip below the scission temperature (about 60 °C, S1), and calorimetry on **this** ozonide: S14's value is a neighbouring ester, not the acid |
| **Reaction heat of the ozonisation** | S6 (2000 kcal/kg = 8.37 MJ/kg ozone); the adiabatic rise of about 710 K of section 8 | The absorber must be cooled over its whole length, as S1 does, and the heat removal, not the kinetics, sizes it |
| **Ozone itself** | S1 destroys none: it watches for ozone breakthrough with the potassium iodide test; S9 names strict safety control as a cost of the route | Ozone destruction on every vent, continuous ozone monitoring, no ozone to the atmosphere, generator interlocks |
| **Oxygen-rich organic system** | S7: air or CO2 is used instead of pure oxygen to reduce the risk of ignition or explosion, at the price of nitrogen oxides; S1 argues the opposite way for product colour and plant size | The selected pure-oxygen loop is the higher-hazard choice and needs an explosion assessment of the absorber, the reactor cascade and the recycle gas (O-09) |
| **Organic mist in the recycle gas** | S1: the mist films the generator tubes and is removed electrostatically | The precipitator is a process requirement, not a polishing step; an electrostatic device in an oxygen-rich organic-laden gas needs its own ignition assessment |
| **Hot vacuum distillation of acids** | S1 (230 and 270 °C), S3 (thermal oil at up to 278 °C) | Anhydride formation and thermal degradation at the evaporator; falling-film and wiped-film evaporators for short residence time (S3); a thermal-oil system with its own fire risk |
| **Azelaic acid dust** | None read | Dust and ignition properties of the flakes are **unknown**; closed flaking and bagging ASSUMED |
| **Concentrated hydrogen peroxide** (route B only) | S10 section 2.3: decomposition exotherm, self-accelerating, flammability limits with organics | Reason for a separate hazard study if B is taken up |

## 10. Property and model gaps

Components: oleic acid, the saturated C12-C18 acids of the commercial cut, the ozonide, 9-oxononanoic
acid, nonanal, azelaic acid, pelargonic acid, the C5-C13 diacids around azelaic acid, the azelaic
anhydrides, ozone, oxygen, water. Missing from the open sources read:

- kinetics of the ozone absorption and of the scission and aldehyde oxidation, and the heat of
  each (only the ozonisation heat and the ozonide decomposition enthalpy of a neighbouring ester
  are available);
- solubility of azelaic acid and of the neighbouring diacids in water at 95 °C, which sets the
  extraction, and of the monoacids in the same water;
- vapour pressures of the C5-C13 diacids at 5-20 mbar and the anhydride equilibrium at the
  evaporator temperatures;
- gas-liquid mass transfer and the viscosity of the ozonide against the dilution;
- dust and thermal stability data for the flaked product.

Method proposal (**ASSUMED**, unqualified): specified conversions and splits for the absorber and
the reactors, an activity-coefficient model (NRTL or UNIFAC) for the water extraction, and
measured vapour pressures rather than estimates for the vacuum columns; the ozonide needs a
user-defined component.

**Benchmarks**: S1's 52 % and 40 % yields on oleic acid and its 0.326 t of ozone per t of azelaic
acid; S3's 79 %* finishing recovery and its column pressures. Used as the design basis they are
not independent validation. No open plant energy figure and no LCI dataset for azelaic acid was
found.

## 11. Open points

1. **O-01** Accept or change the capacity, the geography and the route (D-001), knowing that no
   open production volume was read.
2. **O-02** A supplier and a specification for the commercial oleic acid (#978, #810), including
   its oleic acid, saturated acid and polyunsaturate contents; S2 says polyunsaturates widen the
   diacid distribution.
3. **O-03** The origin of the 22 % shortfall against the theoretical azelaic acid yield. It needs
   the feed composition (O-02) and the conversion of each step. The gaseous decomposition products,
   the waste acids and the pitch are named in S1 but never identified by component. The ratio of the
   two scission splits (R2) is open too.
4. **O-04** Product limits (monoacid content, colour and its stability, water, ash) from a buyer,
   and whether S3's fractionation reaches S2's <= 0.1 wt% monoacids or whether the octane
   extraction is needed.
5. **O-05** Whether the water-insoluble acid cut (0.35 t per t AZ) is sold, and to whom; it
   decides both the allocation (section 7) and the plant's revenue.
6. **O-06** The extraction water: how much is recycled, what it carries, and the load on the
   treatment plant.
7. **O-07** The oxygen supply: pressure and purity actually needed by the generator against
   `asu-1`'s 30 barg grade, and whether a dedicated low-pressure grade or a let-down is the answer.
8. **O-08** The heat source of the finishing columns at 260-278 °C (thermal oil, fired or
   electric), which the library has no entry for.
9. **O-09** An explosion and ignition assessment of the pure-oxygen loop, and calorimetry of the
   oleic acid ozonide itself rather than the ethyl ester.
10. **O-10** Prices per kg of both acids from an open source, so that the allocation rule of
    section 7 can be evaluated rather than proposed.
11. **O-11** Specific energy of a process ozone generator at 1.5-2 wt% ozone from oxygen, from a
    plant or an engineering source instead of water-treatment vendor data.
12. **O-12** The related issues listed in section 1, none of which could be checked here.

**Next bounded deliverable (recommended):** a BFD with a component material balance of route A on
S1's example, without energy figures, once O-02, O-03 and O-05 are settled.

## 12. Status against #1571

| Acceptance item | Status |
|---|---|
| Check entries and issues, select the boundary | Entries checked, boundary proposed (sections 1, 4). The related issues were **not checked** |
| Review design references, record edition/DOI/pages and reuse limits | Section 2; the licensed encyclopedia articles were not read and nothing is taken from them |
| Compare route alternatives, reusable operations and utility dependencies | Sections 3 and 6 |
| Capacity, feed, product, geography, boundary, unknowns explicit | Section 4 and the open points |
| Next bounded deliverable, benchmarks and model gaps | Sections 10 and 11 |
| Review and accept the brief, update Project fields | **Open: needs a person** |
| Simulation basis to collect | Partly: feeds, products, reactions, reactor and separation conditions, wastes and hazards. Kinetics, catalyst life, per-pass conversions, key splits, utility consumption per tonne and materials of construction are open |
