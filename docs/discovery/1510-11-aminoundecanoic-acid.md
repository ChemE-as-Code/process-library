# 11-Aminoundecanoic acid from castor oil · defined brief for [#1510](https://github.com/ChemE-as-Code/process-library/issues/1510)

**Recommendation.** Study one integrated site from refined castor oil to dry monomer: methanolysis,
steam-diluted cracking, hydrolysis, radical addition of hydrogen bromide, ammonolysis and
recrystallisation. Put the bromide loop inside the boundary. Without it, each tonne of monomer
would need about 0.46 t of fresh hydrogen bromide and would discharge the same bromine as salt.

`aminoundecanoic-acid-1` remains a candidate ID (P3), not a process folder. Calculation maturity and
review are **not assessed**. Parent trackers are
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).

## Boundary and overlap

**In:** refined castor oil in liquid bulk. **Out:** dry 11-aminoundecanoic acid powder of polymer
grade, plus crude heptanal, aqueous glycerol and a heavy ester cut at the gate.

Castor oil is the better feed gate than methyl ricinoleate for three reasons. It is the traded
material, the methanol released by hydrolysis goes back to methanolysis on the same site, and the
[polyamide 11 brief](1508-polyamide-11.md) (#1508) already assigns the whole chain from castor oil to
this issue. Bought ricinoleate stays a variant that removes the first unit only.

The product gate matches the #1508 feed. That brief accepts dry or water-wet monomer and slurries it
at 20 wt% water. Dry powder is the base here because it can be shipped and stored. On a shared site,
the wet cake could go straight to the slurry tank and the dryer would drop out.

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no entry for
this acid, undecenoic acid, heptanal or methyl ricinoleate. The files below were read in part, for
scope and basis. The live issue trackers were not checked.

| Neighbour | Relation |
|---|---|
| #1508, polyamide 11 | Consumer. Needs 1,097.6 kg monomer per tonne of polymer. |
| [sebacic-acid-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sebacic-acid-1/DESIGN.md) (#1572) | Same oil, different cut of the chain: caustic cleavage gives a C10 diacid and 2-octanol. Shared feed specification only; no common unit. |
| [glycerol-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/glycerol-1/DESIGN.md) | Possible outlet. Its feed is crude glycerol from biodiesel, so the castor stream needs its own assay. |
| [hydrogen-bromide-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-bromide-1/DESIGN.md) | Reuse the burner and finishing bed. Its product is 48 wt% acid; this route needs dry gas, taken before the absorber, and must tolerate the excess hydrogen in it. |
| [bromine-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bromine-1/DESIGN.md) | Supplies bromine make-up. Its chlorination and steaming-out tower is also the model for the recovery step here, on a brine with organics. |
| [ammonia-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ammonia-1/DESIGN.md), [methanol-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/methanol-1/DESIGN.md) | Suppliers of make-up only. |
| [polyamide-12-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyamide-12-1/DESIGN.md), #938 | Counterpart C12 chain: butadiene to laurolactam, then ring opening. No shared stream. |

No child issues are proposed.

## Sources

Facts are restated in our own words; no text, table or figure is reproduced. Patents were read on
Google Patents as machine-read or machine-translated text. Using a patent as evidence says nothing
about freedom to operate.

| Ref | Source and part read | Use and limit |
|---|---|---|
| S1 | [US8692007B2](https://patents.google.com/patent/US8692007B2/en), background and Examples 1 to 4 | Castor oil methanolysis. Example 4 is a continuous laboratory rig (650 g/h oil). |
| S2 | [US2737519A](https://patents.google.com/patent/US2737519A/en) (Organico, 1956), description and Examples I to IV | Cracking with residue recycle. Bench scale; the scanned text has gaps. |
| S3 | [CN115368556B](https://patents.google.com/patent/CN115368556B/en) (China Wuhuan Engineering), description, Examples 1 to 9, Comparative Examples 1 to 5 | Whole chain with flows near 2,200 kg/h. The patent does not say whether a plant ran at this rate. |
| S4 | [US10590058B2](https://patents.google.com/patent/US10590058B2/en) (Arkema), description, Test 4 and column Test 2 | Bromide addition. Yields are chromatogram area percentages. |
| S5 | [US2772302A](https://patents.google.com/patent/US2772302A/en) (Perfogit, 1956), description and comparison of five reactions | Effect of peroxide and air on isomer purity. |
| S6 | [US8431728B2](https://patents.google.com/patent/US8431728B2/en) (granted from WO2010070228), description, Examples 1 to 3, Table I | Ammonolysis time against secondary amine. |
| S7 | [EP4288410A1](https://patents.google.com/patent/EP4288410A1/en) (Arkema), description and the three examples | Pressure ammonolysis; also cites older yields. |
| S8 | [US2462855A](https://patents.google.com/patent/US2462855A/en) (1949), description and Examples I to V | Recovered yield after recrystallisation, and solubility. |
| S9 | [US12428368B2](https://patents.google.com/patent/US12428368B2/en) (Arkema), description, Examples 1 to 8, Table 1 | Bromide recovery loop. |
| S10 | [US9790168B2](https://patents.google.com/patent/US9790168B2/en), description and Examples 1 to 6 | Bromine-free metathesis route, gram scale. |
| S11 | [US10125221B2](https://patents.google.com/patent/US10125221B2/en), background and C11 variant | Lists the industrial steps and their drawbacks. |
| S12 | [CICEQ 29 (2023) 263](https://doi.org/10.2298/CICEQ220114033C) | Pilot cracking. Only the abstract, as a search excerpt. |
| S13 | [Arkema, Singapore plant](https://www.arkema.com/global/en/arkema-group/strategy/worldwide-expansion/singapore-bio-factory/), web page | Production sites. No tonnage given. |
| S14 | [NTP TR-216](https://ntp.niehs.nih.gov/publications/reports/tr/200s/tr216), abstract | Toxicology of the monomer. |

**Leads only, not read here:** Ullmann [Fatty Acids](https://doi.org/10.1002/14356007.a10_245.pub2),
section 3.4.6, and [Polyamides](https://doi.org/10.1002/14356007.a21_179.pub4), pages 5, 28 and 40;
the readings are reported in the issue. S10 and S11 point to A. Chauvel et al., *Procédés de
pétrochimie* (Technip, 1986), and S9 to *Kunststoff-Handbuch* 3/4, pages 646 to 648. Both should be
obtained: they appear to describe the industrial process itself. FR951932 has no readable text online.

## Proposed basis

| Item | Basis | Status |
|---|---|---|
| Functional unit | 1 t of 11-aminoundecanoic acid, counted as pure acid | Choice |
| Capacity | 11,000 t/a over 8,000 h/a, 1,375 kg/h. This just covers the 10,976 t/a used by the 10,000 t/a polymer line of #1508 | ASSUMED |
| Site | Generic European site, as in #1508. S13 names Marseille, France, and Singapore as production sites | ASSUMED |
| Oil quality | First-grade castor oil, free of phospholipids, acid value below 2 mg KOH/g | S1 |
| Oil composition | 88 wt% triricinolein, 12 wt% triolein standing for all other acyl groups. S1 quotes 85 to 95 % ricinoleic acid | ASSUMED within S1 |
| Monomer purity | At least 99.5 wt% on dry basis; water at most 0.5 wt% | ASSUMED |
| Secondary amine | At most 0.2 wt% iminodiundecanoic acid. S10 aims below 0.5 wt%, preferably below 0.2 wt% | ASSUMED from S10 |
| Bromide, colour, isomers | Open; no supplier specification found | Unknown |

Inside the battery limits: oil drying, all reaction and separation steps, methanol, toluene and
ammonia recovery, the bromide loop with its hydrogen bromide burner, off-gas treatment and product
storage. Outside: bean crushing, oil refining, chlorine, caustic, hydrogen and ammonia manufacture,
glycerol refining, conversion of heptanal, final wastewater treatment and polymerisation.

## Reference route

| Step | Evidence | Starting point |
|---|---|---|
| 1. Methanolysis | S1: two base-catalysed stages at 30 to 40 °C with a water wash between them, 98.8 to 99.5 % conversion. The wash is needed because glycerol dissolves in this ester | S1 Example 4 layout |
| 2. Cracking | S3 Example 1: sprayed into 680 °C steam at 1.8 kg/kg, six salt-heated zones rising from 420 to 550-560 °C, quench to 400 °C. S2: 550 to 560 °C, at least 8 kg/h per litre, stainless steel; plain iron lowers the yield | S3 Example 1 |
| 3. Fractionation | S2: heptanal first, then methyl 10-undecenoate, both under vacuum; heavy residue recycled | S2 order; recycle open |
| 4. Hydrolysis | S3: water only, 210 °C and 1.7 to 1.8 MPa, no added acid or alkali; methanol distilled from the water | S3 Example 1 |
| 5. Bromide addition | S3 Example 4: toluene at 4 kg/kg, peroxide with an amine co-initiator, tower at 10 to 15 °C then stirred vessel at 32 °C, 98.8 % conversion and 96.7 % selectivity | S3 Example 4 |
| 6. Ammonolysis | S6 Example 1: 6 kg of 32 % ammonia solution per kg, 22 to 32 °C in six steps, about 75 h | S6 Example 1 as tanks in series |
| 7. Purification | S9 Example 3: filter, wash, recrystallise from water at 3.8 kg per kg bromo acid between 120 and 25 °C, filter, dry | S9 Example 3 |
| 8. Bromide loop | S9 Examples 3 to 5: evaporate, add caustic, strip ammonia, remove organics, oxidise with chlorine, burn bromine with hydrogen | S9 Example 5 |

**Step 5 decides the isomer.** Plain ionic addition puts bromine on carbon 10, which is useless for
the polymer (S5). The radical chain puts it on carbon 11. S5 reports 92 % yield with peroxide and no
air, against 38 to 79 % for its three runs with air alone. S4 instead uses oxygen as the initiator
and reports 95 %. Both work in their own setting, so the initiator is a design choice. Literature
values disagree on one point: S4 credits FR951932 with 95 to 97 % yield, S9 with about 80 %.

**Step 6 trades time against purity.** At 22 °C the reaction took 6,060 min and left 2,051 mg/kg of
the secondary amine in the suspension. At 32 °C it took 1,370 min and left 3,848 mg/kg. The stepped
profile took 4,490 min with 2,310 mg/kg (S6). S7 measures 2.0 wt% amine relative to product at
atmospheric pressure and 1.3 wt% with 40 % ammonia at 0.15 MPa. All these values are far above the
proposed 0.2 wt% limit, so recrystallisation must remove roughly nine tenths of the amine. No open
source found shows how well it does so.

### Alternatives and why they are not the reference

- **Metathesis without bromine.** Methyl 9-decenoate and acrylonitrile give an unsaturated C11
  nitrile ester, which is hydrolysed and hydrogenated to the same acid (S10). Metathesis reached
  85 % conversion at 80 % selectivity, and hydrogenation above 95 % for both. It avoids bromine,
  salt and heptanal. It is not the reference because it is shown on 15 g batches with about
  10 wt% ester in toluene, needs a ruthenium catalyst, and starts from a decenoate that the library
  does not make. It is the best comparison case for a later study.
- **Hydroformylation of decenenitrile** (S11). Proposed for the C11 acid, with C12 examples; no C11
  balance was found.
- **Cracking free ricinoleic acid.** It would skip the methanol cycle. S1 notes that the free acid is
  hard to vaporise, and S12 gives only 17.8 % undecenoic acid by mass at 530 °C from it.

## Balance per tonne of product

Reactions, balanced as written:

    C57H104O9 + 3 CH3OH → 3 C19H36O3 + C3H8O3            methanolysis
    C19H36O3 → C12H22O2 + C7H14O                         cracking
    C12H22O2 + H2O → C11H20O2 + CH3OH                    hydrolysis
    C11H20O2 + HBr → C11H21BrO2                          radical addition
    C11H21BrO2 + 2 NH3 → C11H23NO2 + NH4Br               ammonolysis
    NH4Br + NaOH → NaBr + NH3 + H2O                      ammonia release
    2 NaBr + Cl2 → 2 NaCl + Br2                          bromine recovery
    Br2 + H2 → 2 HBr                                     burner

Side reactions carried in the second case:

    C11H20O2 + HBr → 10-bromo isomer, C11H21BrO2
    2 C11H21BrO2 + 3 NH3 → C22H43NO4 + 2 NH4Br           secondary amine
    C11H21BrO2 + H2O + NH3 → C11H22O3 + NH4Br            hydroxy acid

With every step complete, bromine and methanol only circulate, and the water released with ammonia
equals the water used in hydrolysis. One acyl group of the oil gives one molecule of product.

### Yields used

| Step | Value | Evidence |
|---|---:|---|
| Oil to ester, recovered | 98 % | ASSUMED, just below the conversions in S1 |
| Ricinoleate to methyl undecenoate | 75 % | ASSUMED between two calculated values, below |
| Ricinoleate to recovered heptanal | 67 % | Calculated from S2 Example I |
| Methyl undecenoate to undecenoic acid | 97 % | Calculated from S3 Example 1 (96.8 %) |
| Conversion and selectivity to the 11-bromo acid | 98.8 % and 96.7 % | S3 Example 4; the rest is counted as 10-bromo isomer (ASSUMED) |
| Bromo acid to purified product | 90 % | ASSUMED |
| Bromo acid to amine, hydroxy acid, product lost in liquors | 2 %, 3 %, 5 % | ASSUMED; 2 % gives 2.1 wt% crude amine, close to S7 |
| Bromide returned as hydrogen bromide | 95 % | ASSUMED |

*Cracking.* S3 Example 1 makes 2,030 kg/h of oil with 46.69 % undecenoate from 2,200 kg/h of ester,
or 947.8 kg/h. S2 Example I makes 392 g per kg of ester, including one residue recycle. Taking 86 %
ricinoleate in both feeds (S1 Example 4 value, ASSUMED to apply), these are 79 % and 72 % of the
theoretical amount. The same S2 example gives 210 g heptanal, or 67 %.

*Ammonolysis.* The evidence conflicts. S8 Example I recovers 75 % after two crystallisations. S7
quotes 84.3 % from CN103804209B. S3 Example 7 states a "mass yield" of 73.4 %. If that means product
mass per mass of bromo acid, whose theoretical limit is 75.9 %, it is 97 % molar; if it means percent
of theory, it is 73 %. The patent does not define it.

### Result

| kg per t product | Ideal, pure triricinolein | With step yields |
|---|---:|---:|
| **In** | | |
| Castor oil | 1,545.6 | 2,865.1 |
| Methanol make-up | 0.0 | 105.9 |
| Ammonia, net | 84.6 | 90.2 |
| Sodium hydroxide, as 100 % | 198.7 | 220.8 |
| Chlorine, stoichiometric | 176.1 | 185.9 |
| Hydrogen, stoichiometric | 5.0 | 5.8 |
| Bromine make-up | 0.0 | 37.1 |
| Water, net reaction demand | 0.0 | 7.6 |
| **Total in** | **2,010.0** | **3,518.4** |
| **Out** | | |
| 11-Aminoundecanoic acid | 1,000.0 | 1,000.0 |
| Heptanal | 567.2 | 607.5 |
| Glycerol, contained | 152.5 | 278.8 |
| Heavy and light cracking residue | 0.0 | 1,124.1 |
| Organics lost after hydrolysis | 0.0 | 173.1 |
| Sodium chloride | 290.3 | 306.4 |
| Sodium bromide purge | 0.0 | 28.4 |
| **Total out** | **2,010.0** | **3,518.4** |

| Element check, kg per t | In, ideal | Out, ideal | In, with yields | Out, with yields |
|---|---:|---:|---:|---:|
| C | 1,133.62 | 1,133.62 | 2,154.73 | 2,154.73 |
| N | 69.58 | 69.58 | 74.22 | 74.22 |
| Br | 0.00 | 0.00 | 37.10 | 37.10 |

Total mass, C, H, N, O, Na, Cl and Br all close before rounding, well inside 0.1 %. Every output was
built from reaction extents, so closure proves the arithmetic and formulas, not the chemistry.
IUPAC abridged atomic weights are used. The overall molar yield from ricinoleic groups is 61.3 %.

- **Residue, 1,124.1 kg.** 338.5 kg esters of the other fatty acids (as methyl oleate), 620.4 kg
  ricinoleate not turned into undecenoate, 72.5 kg lost heptanal, 57.3 kg unconverted oil and 35.4 kg
  unhydrolysed ester. The lost ricinoleate and heptanal are booked at their original formulas. Real
  residue also holds dehydrated ester, dimers, coke and gas, plus water formed from them.
- **Lost organics, 173.1 kg.** 50.0 kg 10-bromo isomer, 12.8 kg undecenoic acid, 21.3 kg secondary
  amine, 33.5 kg hydroxy acid and 55.6 kg product in liquors.
- **Methanol.** 291.0 kg reacts, 185.1 kg returns from hydrolysis. The rest leaves as methyl esters
  in the residue. The excess charged in S1 also circulates; its losses are not counted.
- **Left out.** Transesterification catalyst, neutralising acid, initiator, toluene loss, chlorine
  and hydrogen excess, drying air and wash water. S9 feeds 10 % more chlorine than stoichiometric.

### What moves the result

| Change from the case with yields | Castor oil, kg/t | Bromine make-up, kg/t |
|---|---:|---:|
| Case with yields | 2,865 | 37 |
| Cracking yield 72 % / 79 % | 2,984 / 2,720 | 37 / 37 |
| Bromo acid to product 75 % / 95 % | 3,438 / 2,714 | 45 / 35 |
| Triricinolein in oil 85 % / 95 % | 2,966 / 2,654 | 37 / 37 |
| Bromide return 90 % / 99 % | 2,865 / 2,865 | 59 / 19 |

In the 75 % and 95 % cases, the change is booked as product lost in liquors.

## Bromide recovery and purge

Per tonne of product, 461.8 kg hydrogen bromide is consumed and 540.6 kg ammonium bromide forms.
The liquor is concentrated, caustic releases 94.0 kg ammonia back to step 6, and chlorine turns the
sodium bromide into bromine for the burner. S3 Example 4 feeds about 18 % more hydrogen bromide than
undecenoic acid needs (calculated from 122 Nm³/h and 850 kg/h). This excess must be evaporated and
returned dry; washing it out with water would add to the bromide loop.

**Organics must leave before chlorination.** In S9, brine with 3 % organic carbon lost 3 % of its
bromine down the column and made much soot in the burner. Acidifying to pH 4 and decanting the oil cut
the carbon to 0.3 % and the loss to 0.2 %. Nanofiltration went lower, to 0.03 %, but lost 1.4 % of
the bromide in its concentrate even after a second pass.

Two purges remain in the balance: 15.1 kg bromine bound in the 10-bromo isomer and 22.1 kg as sodium
bromide with the 306.4 kg of salt. The first needs incineration with acid gas recovery or a
debromination step. The second sets the brine discharge limit. The 95 % return is a guess: S9 reports
losses for single units, not for the loop.

## Energy and size indicators

These are calculated from the balance and are not plant consumption data. None were found.

- **Dilution steam.** 1.8 kg/kg on 2.82 t ester is 5.1 t/t. Raising it from 25 °C water to 680 °C at
  atmospheric pressure takes 3.78 MJ/kg (IAPWS-IF97), or 19 GJ/t before heat recovery. The patent
  range of 0.8 to 3 kg/kg makes this the first energy lever.
- **Ammonia solution.** 6 kg/kg on 1.46 t bromo acid is 8.8 t/t, holding 2.8 t ammonia. That is 30 mol
  per mol bromo acid, of which 2 react. Stripping and reabsorption are a main duty.
- **Ammonolysis hold-up.** Bromo acid plus solution is 14.1 t/h at the proposed rate. At 4,490 min
  the tanks hold about 1,050 t. This large, cold, ammonia-rich inventory drives both cost and hazard.
- **Solvent and crystallisation water.** 4.3 t toluene and 5.6 t water per tonne of product
  circulate. S8 gives a solubility of 6 % in boiling water and about 0.2 % cold.

## Hazards and materials

| Hazard | Point for the design |
|---|---|
| Hydrogen bromide, bromine, chlorine | Toxic and corrosive. Keep inventories small, keep gas dry, scrub all vents. Graphite or lined equipment wherever acid can condense |
| Ammonia | Toxic release from tanks, stripper or a failed pressure ammonolysis vessel. Never let concentrated ammonia liquor meet chlorine or bromine, which can form explosive nitrogen halides; ammonia removal before step 8 is therefore a safety function |
| Peroxide or oxygen initiator with toluene | Runaway and flammable vapour. Cold peroxide storage, dosing interlocked with cooling; no gas pocket if oxygen is used. Benzene, used in S9 Example 1, is avoided |
| Cracking at 550 °C and above | Ignition of a leak, coke plugging, tube overheating, molten salt contact with organics. Needs decoking and a flare or incinerator |
| Heptanal | Flammable; oxidises in air. Store under nitrogen |
| Hydrogen burner | Purge and flame supervision, as in hydrogen-bromide-1 |
| Product | Combustible dust; no test data found. In a two-year feeding study it caused tumours in male rats but not in female rats, and gave no clear evidence of carcinogenicity in mice (S14). Dust containment is required |
| Castor bean toxin | S11 cites ricin as a drawback of the bean. Ask the oil supplier for a refining and test certificate |

## Co-product allocation, open

Heptanal at 0.61 t/t is a main co-product, with glycerol and the ester residue beside it. Their value
depends on purity and outlet: heptanal can be sold or oxidised to heptanoic acid, and the residue may
be fuel, an ester product or recycled feed. Mass, carbon, energy content, price and system expansion
will give different burdens for the monomer. **This brief does not choose.** It records contained
masses only and gives no credit.

## Weakest numbers and open questions

1. **Ammonolysis yield after purification.** The 73 to 97 % reading of S3 alone moves the oil demand
   by hundreds of kg/t.
2. **Cracking yield and residue make-up.** Both sources lack a full component balance. The ester
   assay is borrowed. S3 also states a 38.19 % mass yield, while its flows give 38.8 %. S12 reports
   lower yields on a pilot reactor.
3. **Bromide return** and the composition of the organic purge.
4. **Secondary amine removal** by recrystallisation, and the limit the polymer line really needs.
5. **Residue recycle.** S2 gains yield from it, S3 sells the residue.
6. **Initiator and solvent.** Peroxide in toluene (S3) or oxygen in methylcyclohexane (S4).
7. **Industrial benchmark.** No open plant yield, tonnage or utility consumption was found.

## Data needed for a simulation

- **Components.** Triricinolein, triolein, methyl ricinoleate, methyl oleate, methyl
  undecenoate, undecenoic acid, heptanal, both bromo acids, product, secondary amine, hydroxy acid,
  methanol, glycerol, toluene, water, ammonia, hydrogen bromide, bromine, chlorine and the salts.
- **Properties.** Start with component splits. Vacuum fractionation needs measured vapour pressures.
  Activity models need data for ester, glycerol, methanol and water, and for hydrolysis at 210 °C.
  Ammonia, ammonium bromide and the amino acid need an electrolyte model with solubilities.
- **Kinetics.** Cracking rate and side products with steam dilution, radical addition with heat of
  reaction, and ammonolysis including the secondary amine. S6 gives three time and temperature
  points and cites Gudadhe et al., Ind. Eng. Chem. Process Des. Dev. 25 (1986) 354, not read here.
- **Operations.** Catalyst and initiator use, decoking interval, crystal size and cake moisture,
  brine organic load, wastewater and vent composition, steam, power, cooling and refrigeration.

## Next deliverable

After a reviewer accepts the gates, grade, capacity and site above: one **block flow diagram with a
component inventory** for the reference route, with recycle streams for methanol, ammonia, toluene
and bromide. A balanced PFD waits until the first three weak numbers have better evidence.
