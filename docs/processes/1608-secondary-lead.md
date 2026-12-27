# Secondary lead from spent lead-acid batteries (#1608)

P3 discovery brief for review under #306 and #174. No process ID is selected: this page is no process folder,
flowsheet or inventory. Calculation maturity and review are not assessed.

**Proposed decision (provisional).** One battery-recycling process with two route variants. Study first: mechanical
breaking, paste desulfurisation with soda ash, crystallised sodium sulfate, rotary smelting and kettle refining. Carry
the shaft furnace on whole drained batteries as the comparison case, on the same battery feed and through the same refining.

## Coverage and overlap

Checked on 2026-12-27: `coverage.yaml`, the process folders, the chemicals registry and the public issue pages.

| Item | What it covers | Consequence |
|---|---|---|
| `coverage.yaml`, `processes/` | No lead or battery-recycling entry | No duplicate |
| Chemicals registry | `sodium-sulfate`, `sodium-carbonate`, `gypsum` and `polypropylene` exist; no lead, antimonial lead, spent battery or lead matte | New entries are needed when a process is built, not now |
| `lci/mappings.yaml`, `lead` | Background lead as a catalyst or electrode metal | An average market, not this route; must not be read as secondary lead |
| #1063 lead production | Lead in general, no route chosen | Propose: primary lead there, batteries here, kettle refining shared |
| #864 batteries | Battery manufacture | Supplies the scrap at end of life; outside |
| #1108 lithium-ion recycling | Different feed and chemistry | Separate |
| #1364 sodium sulfate and sulfide | Includes recovery routes | By-product link |
| #852 antimony | Antimony and compounds | Possible outlet for softening slag |
| `polypropylene-1` | Virgin homopolymer | Candidate for a substitution credit, not an equivalent grade |
| `sulfuric-acid-1` | Sulfur burning only | No spent-acid cracking model exists; the acid option cannot link to it yet |
| `soda-ash-1`, `soda-ash-trona-1`, `hydrated-lime-1`, `coke-oven-1` | Reagents and coke | Possible upstream links |

## Boundary

**In:** spent batteries at the plant gate; soda ash (or caustic); coke, iron, fluxes; refining reagents and alloying metals;
natural gas, oxygen, electricity and water.

**Inside:** acid draining, breaking, wet classification, desulfurisation and crystallisation (route A), smelting, afterburner,
dust filter and scrubber, water treatment, kettle refining, alloying and casting. Flue dust, drosses and return slag
stay inside as recycles.

**Out:** soft lead, antimonial lead, polypropylene chips, sodium sulfate (A), iron-lead matte (B), slag, spent acid or gypsum,
other plastics, drosses sold for metal recovery, treated water and emissions to air.

**Outside:** battery collection, upgrading of the chips to pellets, matte and dross processing, slag disposal, acid cracking.

| Basis | Proposal | Status |
|---|---|---|
| Reporting unit | 1 t of lead in refined lead and lead alloys, cast, at the gate | ASSUMED |
| Second basis | 1 t of spent batteries as received, with acid | ASSUMED; needed because route B sources report dry batteries |
| Capacity | 42 000 t/a of batteries, the scrap input of the plant in S1 Table 5.7 | ASSUMED for screening |
| Region | EU, to match the sources | ASSUMED |
| Products | Soft lead 99.97 % Pb or better, and an antimonial alloy | ASSUMED; no product standard was read. S2 covers 99.00-99.99 % |
| Feed | Automotive starter batteries, composition below | ASSUMED; traction and stationary batteries not sourced separately |
| Operating hours, antimony, tin, calcium and silver in the feed | none proposed | Unknown |

## Feed composition

| Fraction, wt% of battery | S1 Table 5.4 | S3, used below |
|---|---|---|
| Grids and poles | 25-30 | 27.8 |
| Paste | 35-45 | 36.0 |
| Dilute acid | 10-25 (at 10-20 % H₂SO₄) | 22.4 |
| Polypropylene | 5-8 | 5.6 (with other polymers) |
| Other plastics, separators | 2-5 | 8.2 (separators) |
| Glass and others | below 1 | not listed |
| Sum | 77-114 | 100.0 |

S3 gives paste as 60 % PbSO₄, 24 % PbO₂ and 16 % PbO, which is 76-77 % Pb by stoichiometry; the patent states 76 %. Real paste
also holds metallic lead and inert material: S4's examples use 60/25/8 with 3 % Pb and 4 % other.

**Contained lead.** ASSUMED 97 % Pb in grids and poles: 270 kg in grids and 276 kg in paste, together **546 kg per t of battery**.
S1's ranges give about 510-630 kg. This is lead in the feed. Recovered metal is lower by whatever leaves in slag, matte,
dross, plastics and dust.

## Routes

| | A: breaking, desulfurisation, smelting | B: whole drained batteries, shaft furnace |
|---|---|---|
| Preparation | Hammer mill, screens and wet classifiers give metal, paste, polypropylene, other plastics and acid (S1 p. 507) | Draining; the polypropylene may be removed from part of the feed (S1 p. 506) |
| Sulfur | Leaves mainly as sodium sulfate before smelting | More than 90 % is held in an iron matte; the rest leaves as SO₂ (S1 p. 508) |
| Furnace | Rotary, batch: the most common type. Reverberatory, continuous: most common in the US (S1 p. 508) | Continuous, coke and oxygen-enriched air; about 15 % of EU secondary lead (S1 p. 508) |
| Plastics | Polypropylene sold; separators burned, used as reductant or disposed of | Mostly burned in the furnace; intact batteries keep the charge permeable, so prior separation may not be possible (S5, BAT 105) |
| Bullion | Grids and paste can be melted apart, giving an antimonial and a soft bullion | One antimonial bullion; soft lead needs more softening |
| Off-gas | Afterburner where organics enter, bag filter, scrubber | Afterburner essential, bag filter, dry lime or alkaline scrubber |
| Residues | Slag, sodium-iron-sulfur or silica type | Matte, silica slag, more flue dust |

**Why A first.** It keeps lead, sulfur, sodium and plastics in separate streams that can each be balanced. Open data exist for
composition, reagent use, sulfate make and energy. One permitted plant has the whole chain: S6 describes battery breaking,
desulfurisation, sulfate crystallisation, one melting and three smelting rotary furnaces with afterburner, bag filter and wet
scrubber, and nine refining kettles. B stays in the brief because it uses less alkali and has a published plant table.

**Not pursued now.** Reverberatory smelting with scrubber liquor crystallised to sodium sulfate, as at the plant in S7; paste sent
to a bath smelter with sulfuric acid recovery (S1 p. 508, 514); unleached paste with sulfur fixed in soda-iron slag;
wet or electrochemical paste routes, which S1 (p. 599) lists as emerging.

**Refining, both routes.** Copper removal with sulfur, softening with caustic and nitrate or oxygen to take out As, Sb and Sn,
then alloying and casting. Desilvering and bismuth removal (S1 p. 510-511) are options until a feed analysis shows a
need. Electrolytic refining is not used in the EU (S1 p. 510).

## Reactions

Desulfurisation (S1 p. 541): PbSO₄ + Na₂CO₃ → PbCO₃ + Na₂SO₄, or PbSO₄ + 2 NaOH → PbO + Na₂SO₄ + H₂O. S4 reports basic
carbonates such as Pb₃(CO₃)₂(OH)₂ as the real product with soda ash, and a sodium lead carbonate that carries sodium to the furnace.

Smelting: PbCO₃ → PbO + CO₂; PbO₂ and PbO are reduced by C or CO to Pb. Sulfate that remains: PbSO₄ + 2 C → PbS + 2 CO₂, then
PbS + Fe → Pb + FeS (S8). The second pair is the main sulfur route in B.

| Condition | Value | Source and scope |
|---|---|---|
| Desulfurisation temperature, time | about 50 °C, no heating; 50-80 °C, about 1 h | S1 p. 542; S4 background |
| Sulfur removal, one stage with soda ash | 85-90 % at more than 10 % excess | S4 background |
| Sulfur removal, two stages with sodium removal | 99.4-99.5 % | S4 examples 1 and 2, 20 kg batches |
| Paste treatment in a small plant | about 5 h per batch; smelting batch 4 h | S9, 4 500 t/a of lead |
| Rotary furnace | 1 200-1 250 °C | S8, 15 kg charges; not a plant value |

Furnace volume, campaign schedule, slag chemistry and kinetics have no selected source.

## Balance per t of battery

Calculated here from S3's composition. ASSUMED: acid at 15 % H₂SO₄, all acid goes to desulfurisation, complete conversion, no
excess reagent. Molar masses: PbSO₄ 303.3, Na₂CO₃ 106.0, Na₂SO₄ 142.0 g/mol.

| | Paste | Acid | Total | Per t contained Pb |
|---|---|---|---|---|
| Sulfur, kg | 22.8 | 11.0 | 33.8 | 62 |
| Na₂CO₃, kg | 75 | 36 | 112 | 205 |
| Na₂SO₄, kg | 101 | 49 | 150 | 275 |

**Checks.** S1 (p. 542-543) gives about 220 kg Na₂CO₃ and 280 kg Na₂SO₄ per t of lead, acid included: 7 % and 2 % above the
stoichiometric values. The equipment ratings in S6, 33.1 short tons/h of batteries and 5.04 short tons/h of dry sulfate, are 152 kg/t.
They are ratings, not measured yields, but they agree. S1 Table 5.18 lists 220 kg/t Pb.

- **Water.** S4 gives a sulfate solution of 18-20 %. That is 4.0-4.6 kg of water per kg of salt, or 1.1-1.25 t per t of contained lead,
  before wash water. Crystalliser heat may therefore matter as much as furnace fuel; no measured steam figure was found.
- **CO₂ from soda ash.** About 46 kg per t of battery (85 kg/t contained Pb) is released in the reactor and the furnace. It is
  separate from fuel CO₂. Caustic avoids it on site.

### Recovery

No open source with a measured plant recovery on contained lead was found. ASSUMED **95 %** for the first balance, with 90-98 % as
range. S10 sets 90 % by the end of 2027 and 95 % by the end of 2031 as EU targets for lead recovery: legal limits, not plant data.

| Recovery | Lead recovered, kg/t battery | Batteries, t/t recovered lead |
|---|---|---|
| 90 % | 491 | 2.04 |
| 95 % | 518 | 1.93 |
| 98 % | 535 | 1.87 |

Slag alone does not explain a 5 % loss: at 80-120 kg/t Pb (S1 Table 5.18) and 1.9-2.5 % Pb (S9) it carries 1.5-3 kg of lead per t.
The other losses must be found or the assumed recovery raised. Two lower figures are not used: 70 % per furnace charge in S9,
which leaves slag and dust returns uncounted as far as the text shows, and about 80 % metal yield in S8's laboratory kiln.

## Reported material and energy figures

### Per t of lead

| Item | A, rotary | B, shaft | Source |
|---|---|---|---|
| Polypropylene, kg | 100-130 | none listed | S1 Table 5.18 |
| Other plastics, kg | 70-80 | none listed | S1 Table 5.18 |
| Slag, kg | 80-120; 130-250 for battery plants in general | 40-60 | S1 Table 5.18; p. 525 |
| Matte, kg | none | 80-250 | S1 Table 5.18 |
| Flue dust, kg | 30-50 | 30-80 | S1 Table 5.18 |
| Refining dross, kg | 60-90 | 70-120 | S1 Table 5.18 |
| Spent acid, kg | to sulfate | 70-120 | S1 Table 5.18 |
| Electricity, kWh | 180-250 | 100-150 | S1 Table 5.9 |
| Coke, kg | 60-100 | 110-130 | S1 Table 5.9 |
| Natural gas, Nm³ | 90-180 | 20-30 | S1 Table 5.9 |
| Oxygen, Nm³ | 150-200 | 20 | S1 Table 5.9 |
| Electricity, coke and gas summed, GJ | 6.1-11.3 | 4.4-5.8 | calculated from S1 Table 5.9 |

The two energy columns differ in scope. The rotary row includes breaking and sulfate production; the shaft row states neither, and
neither states refining. The sum adds electricity at its delivered value to fuel and leaves out the plastics burned in B.
It does not show that B is the more efficient route.

**European average (S2, 2015, 50 % of EU secondary output).** The unit is 1 kg of refined lead, but the refining step also delivers
0.786 kg of lead alloys, and the tables are given before allocation. Divided here by 1.786 kg of metal, all steps together use
325 kWh of electricity, 3.3 GJ of gas heat and 84 kg of coke and coal per t. The alloy share is 44 %, against 49 % of the contained
lead sitting in grids in the feed above.

### Consistency of the published splits

| Source | Finding | Use |
|---|---|---|
| S1 Table 5.7, route A plant | 43 000 t/a of crude lead from 42 000 t/a of batteries, with 5 400 lead scrap, 2 600 secondary material and 10 700 returns. Even if those three were pure lead, the batteries would need 58 % Pb. At the 54.6 % assumed for the feed proposed here, they would hold 22 900 t | Crude lead per t of battery is **not** a recovery |
| Same | 7 000 t/a NaOH and 2 200 t/a soda; the NaOH alone could form 12 400 t/a Na₂SO₄, but 4 700 is listed | NaOH strength and other uses are not stated; do not derive alkali demand |
| Same | 4 700 t of sulfate is 112 kg per t of battery, near the paste-only value of 101 | Fits paste sulfur, with acid handled elsewhere |
| Same | 33 Nm³ gas, 56 kg coke and 88 kWh per t of crude lead, all below the Table 5.9 ranges; slag appears twice at 10 000 t/a | Returns inflate the divisor; one slag line may be a duplicate |
| S1 Table 5.8, route B plant | Batteries (50 000-60 000 t/a, dry) hold 35 000-42 000 t Pb at 70 % on a dry basis; other scrap adds up to 13 250-16 500 t. Bullion is 49 000-50 000 t | Plausible, but recovery cannot be derived without the scrap's lead content |
| Same | Matte is about 200 kg, coke 100-120 kg and iron 110-140 kg per t of bullion | Matte and coke agree with the ranges above |
| Same | Electricity is printed as 10 390 000 Wh/a | Almost certainly kWh, which gives 210 kWh/t; not used |
| S2 | 2.12 kg of batteries per 1.786 kg of metal, with the battery input labelled above 80 % Pb: at least 1.70 kg Pb by that label. If the input instead had the 54.6 % assumed for the feed proposed here, it would hold about 1.16 kg | The label and the proposed feed differ in lead content, and the reason is not established. The contribution of other scrap is **unknown** and is not inferred from this gap; do not copy the battery demand to the proposed feed |
| S2 | Kilogram inputs and outputs differ: 2.19 to 2.04 in battery preparation, 5.50 to 6.02 in smelting | Benchmark only, not a balance |

## Emissions

| Item | Value | Source and scope |
|---|---|---|
| SO₂, desulfurised paste | 1.07-3.0 kg/t Pb | S1 Table 5.12, plants of 35 000-50 000 t/a |
| SO₂, whole batteries | 4-6 kg/t Pb | S1 Table 5.12, 50 000 t/a |
| SO₂, average | 1.9 kg/t metal | S2 Table 3-7, divided by 1.786 |
| CO₂ on site, without natural gas | 199 kg/t metal | S2 Table 3-7, divided by 1.786; gas is modelled apart (S2 p. 40) |
| Lead to air | 1.4 g/t metal | S2 Table 3-7, divided by 1.786 |
| EU limits | SO₂ 50-350, dust 2-4, Pb ≤ 1, TVOC 10-40 mg/Nm³; PCDD/F ≤ 0.1 ng I-TEQ/Nm³ | S5, BAT 96 and 98-100, with the conditions stated there |

The paste sulfur alone could form 84 kg SO₂ per t of contained lead. A 10 % slip, the upper limit S1 gives for the shaft furnace, is
about 8 kg/t before scrubbing, which fits the reported 4-6 kg/t. The EMEP/EEA guidebook (S11) has older factors, all of quality E, and
an energy use of 38.5-100 GJ/t that is far above every other source; neither is used.

## Allocation questions

1. **Soft against antimonial lead.** Per t of contained lead, as S2 does by metal content, or price? Does the alloying metal carry its own burden?
2. **Feed.** S2 takes spent batteries as free of burden. The same cut-off is proposed, with no extra credit for avoided primary lead.
3. **Polypropylene, sodium sulfate, acid.** S2 gives credits by substitution. Its own test shows primary energy 23-26 % higher
   with mass or economic allocation, and climate impact 4-6 % higher. Report results with and without credits.
4. **Matte, dross and dust sold.** Allocate by lead content, or treat as waste? The outlet decides.
5. **Other scrap.** Real plants co-feed it. The first model should use batteries only, so that recovery has one meaning.
6. **Plastics burned in B.** Count their fossil CO₂ on site, and keep the lost polypropylene visible in the comparison.

## Reusable operations, model needs and hazards

**Reusable:** kettle refining and casting with #1063; evaporation and crystallisation; bag filter, afterburner and alkaline scrubber.
**New:** breaking and wet classification with fixed splits, a paste reactor, and a batch rotary furnace averaged over its cycle.

**Property model:** Pb, PbSO₄, PbO₂, PbO, PbCO₃, PbS, Fe, FeS, C, Na₂CO₃, NaOH, Na₂SO₄, H₂SO₄, H₂O, O₂, N₂, CO, CO₂ and SO₂, plus Sb, Sn, Ca, Cu
and polymers as solids. Fixed conversions and splits with formation enthalpies are enough for a first balance. Later needs are
Na₂SO₄ solubility, and activities in slag, matte and bullion. No source is selected for either. VLE methods add little.

**Hazards to assess:** lead dust and fume, sulfuric acid mist, CO, SO₂, molten metal in contact with water, and stibine from wet
antimony-bearing slag or dross (S1 p. 519). **Materials:** acid-resistant floors with spill collection (S5, BAT 101); refractory life and
reactor materials are unknown.

**Unknown, needed before a balance:**

1. Lead recovery on contained lead, and lead in matte, separators, chips and dross.
2. Antimony, tin, calcium, silver and copper in current grids, and the product limits.
3. Residual sulfur and sodium in desulfurised paste at plant scale, and the slag that follows from them.
4. Crystalliser heat, with or without vapour recompression, and the quality and market of the sulfate.
5. Afterburner fuel, and the share of organics entering the furnace.
6. Energy of breaking, smelting and refining on one common scope for both routes.
7. Chip purity (lead, polyethylene), which decides whether a polypropylene credit is allowed.

## Sources and reuse limits

Read on 2026-12-27. Only facts are used, in our own form; no text, table or figure is reproduced. Page numbers are printed pages.
Patents are evidence of what was claimed, not of plant performance.

| ID | Source | Sections used | Read status and reuse |
|---|---|---|---|
| S1 | Cusano et al. (2017), BREF for the Non-Ferrous Metals Industries, EUR 28648, [doi:10.2760/8224](https://doi.org/10.2760/8224) | p. 506-511, 514-528, 541-543, 570-571, 594-595, 599 | Those pages read, in the Internet Archive copy of the JRC file. Reproduction authorised with acknowledgement. Data mostly from 2007-2013 |
| S2 | thinkstep for the International Lead Association (2018), [LCA of secondary lead production, version 4.0](https://ila-lead.org/wp-content/uploads/2025/05/EU-Lead-LCA-Report_Secondary-Route.pdf) | p. 10-35, 40-43 | Those pages read, free PDF; copyright thinkstep, facts only. Background datasets are licensed and not used |
| S3 | [US12689074B2](https://patents.google.com/patent/US12689074B2/en) | Background | Background read |
| S4 | [US7498012B2](https://patents.google.com/patent/US7498012B2/en) | Background, examples 1-5 | Those parts read |
| S5 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj) | BAT 90-107 | Read in the legislation.gov.uk copy |
| S6 | South Carolina DHEC (2010), [statement of basis, permit 1040-0129-CA](https://www.des.sc.gov/sites/des/files/media/document/JCI-StatementofBasis.pdf), Florence recycling plant | p. 2-13 | Searched for equipment and ratings, in the Internet Archive copy; facts only. Design, not operation |
| S7 | New York DEC (2021), [permit review report 3-3352-00145/00049](https://extapps.dec.ny.gov/data/dar/afs/permits/prr_333520014500049_r3.pdf) | p. 2-3 | Those pages read; facts only |
| S8 | *Materials* 17 (2024) 5806, [doi:10.3390/ma17235806](https://doi.org/10.3390/ma17235806) | Text of all sections | Text read, table values not seen; CC BY 4.0. Laboratory |
| S9 | Navarro-Monge et al. (2017), *Open J. Air Pollut.* 6, [doi:10.4236/ojap.2017.61002](https://doi.org/10.4236/ojap.2017.61002) | Text of all sections | Text read, table values not seen; CC BY 4.0. One small plant |
| S10 | [Regulation (EU) 2023/1542](https://eur-lex.europa.eu/eli/reg/2023/1542/oj) | Annex XII, parts B and C | Those parts read |
| S11 | EMEP/CORINAIR Guidebook (2006), [chapter B337](https://www.eea.europa.eu/publications/EMEPCORINAIR4/B337vs3.1.pdf) | Sections 3, 4, 8 | Those sections read; cross-check only |
| S12 | *Lead*, Ullmann's Encyclopedia, [doi:10.1002/14356007.a15_193.pub3](https://doi.org/10.1002/14356007.a15_193.pub3) | Sections 6 and 10 | Read as reported in #1608, not opened for this brief; pointer only, no values taken |

EPA AP-42 section 12.11 could not be downloaded in this run and was not used directly.

## Next deliverable

After review of the boundary, recovery assumption and allocation: a block flow diagram with a stream register for route A, closing Pb, S,
Na and Sb per t of battery, with route B on the same feed. Start it once unknowns 1 and 2 have a source or an agreed
assumption. Benchmarks available now are the alkali and sulfate figures, the energy ranges and the SO₂ ranges above. No
progression to a balanced PFD, inventory or 3D follows from this brief.
