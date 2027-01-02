# Design brief: fatty alcohol ethoxylate, C12-14 with 7 EO

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Issue ChemE-as-Code/process-library#1534, milestones 1 and 2 of `docs/process-development.md`.
**This is a brief, not a process entry**: there is no flowsheet, plant balance, dataset or P&ID,
`process.yaml` only registers the brief (#3158), and calculation maturity and review are not assessed. It is a proposal until a
person accepts it. The issue points to an encyclopedia article (Ullmann, Surfactants); it was not
opened and nothing here comes from it.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means that the passage named was
opened and read in this work on 2026-12-27 (patents: the text on Google Patents).

| id | source | what is used | access |
|---|---|---|---|
| SRC-1 | US 4 967 017 A (Henkel, 1990), alcohol ethoxylates of reduced residual EO, https://patents.google.com/patent/US4967017A/en | general procedure of the examples: autoclave, 3 to 4 h, 170 to 180 C, 2 to 5 bar, neutralised near 90 C with lactic acid to pH 6.5 to 7.5; Examples 1 to 3 and their comparisons: free EO; Example 4: dodecanol/tetradecanol mixture of hydroxyl value 289; description: about 0.5 wt% sodium methylate as the limit above which the salt precipitates, immediate neutralisation against discolouration, the 1 ppm EO recommendation of the German Federal Health Office | read; patent, facts only |
| SRC-2 | CN 104666283 B, dodecanol ethoxylate of low impurity content, https://patents.google.com/patent/CN104666283B/en | Example 1: 9.0 kg dodecanol, 25.0 g KOH, drying 3 h at 100 C below 10 mbar to less than 0.02 wt% water, nitrogen to 1 bar, EO from 135 C, then 1 to 3 bar and 155 to 170 C, 22.0 g acetic acid at 40 to 60 C, nitrogen purge 30 min, vacuum 3 h at 100 C; description: -94 kJ/mol EO, polyethylene glycol from residual water, by-products; Table 2 as discussed in the text: 1.26 % polyethylene glycol in a commercial comparison | read in Google's machine translation; the tables themselves are images, not read; facts only |
| SRC-3 | EP 0 370 273 B1 (Henkel), low-temperature behaviour of coconut alcohol ethoxylates, https://patents.google.com/patent/EP0370273B1/en | Example 2 and Comparative Example 2: charges of coconut alcohol types I and II (hydroxyl numbers 267 and 269) and EO for a 7 EO adduct, 0.27 wt% sodium methylate; type III (266) in the 7 EO example that follows | read (German text and its machine translation); facts only |
| SRC-4 | US 2008/0132729 A1 (Bayer MaterialScience), continuous ethoxylation, https://patents.google.com/patent/US20080132729A1/en | background: most detergent ethoxylates are made semi-batch with KOH; order of steps; non-productive steps can take half of the cycle; the inert gas wasted at the end may hold traces of EO; narrow-range catalysts cost more and must be removed; many KOH plants are limited by heat exchange | read; patent application, facts only |
| SRC-5 | US 3 567 784 A, alcohol alkoxylates, https://patents.google.com/patent/US3567784A/en | 0.1 to 0.4 wt% NaOH or KOH on the alcohol, neutralised with a weak acid | read in extracts; facts only |
| SRC-6 | Zahnd et al. (2026), Org. Process Res. Dev., doi:10.1021/acs.oprd.5c00362 (repository copy at irf.fhnw.ch) | sections 2.2 and 3.1: semi-batch dodecanol with 0.2 to 0.3 wt% KOH, dried under vacuum before EO; section 4.6: -88 +/- 4 kJ/mol EO by flow calorimetry; section 4.1: 92 kJ/mol from the literature, no decomposition of the ethoxylate up to 470 C and pure EO from about 400 C (DSC); section 4.2: reaction rates 50 % above a literature model fit a semi-batch run; section 4.4: vapour-liquid models fail at high EO content; section 4.5: critical temperature of EO 195.8 C | read; open access, CC BY 4.0 |
| SRC-7 | Di Serio, Russo, Santacesaria and Tesser (2021), Front. Chem. Eng. 3:644719, doi:10.3389/fceng.2021.644719 | loop reactor types; rate law and Eq. 20; case of Figures 5 and 6: 20 m3 reactor, 210 m3/h circulation, at most 5.5 bar, 1.2 bar initial nitrogen, 178 C after the exchanger | read; open access, CC BY |
| SRC-8 | Tesser et al. (2020), Front. Chem. Eng. 2:7, doi:10.3389/fceng.2020.00007 | introduction: EO dosing followed by a digestion step; about 90 kJ/mol; Table 1 for continuous processes as alternatives | read (to its section on tubular reactors); open access, CC BY |
| SRC-9 | Neyraval et al. (2022), Explosion of 14th January 2020 at IQOXE, Chem. Eng. Trans. 90, 649-654, doi:10.3303/CET2290109 | methanol ethoxylation: -115 kJ/mol EO, dosing time and 17.2 t EO (Table 1); EO inventory about 1.5 % of the mass; at least 60 vol% nitrogen; pressure rise by a factor of 8 in a gas-phase explosion; section 2.7 relief sizing; section 3 interlocks | read; free access, facts only |
| SRC-10 | Rogers and Hermann (2003), Upgrading an alkoxylation facility, IChemE Symp. Ser. 149, 549-558, https://www.icheme.org/media/10058/xvii-paper-43.pdf | delayed initiation; EO accumulation about 5 wt% measured with a short-chain alcohol and below 7 wt% within the trips; -113 kJ/mol EO; EO in the gas not above 50 to 60 vol%; ideal mixing underestimates dissolved EO; list of trips | read; free access, facts only |
| SRC-11 | US 7 196 030 B2 (BASF), double metal cyanide alkoxylation, https://patents.google.com/patent/US7196030B2/en | EO above 40 vol%, preferably above 50 vol%, in the gas to be avoided | read in extracts; facts only |
| SRC-12 | HERA (2009), Alcohol Ethoxylates, version 2.0, https://www.heraproject.com/files/34-F-09%20HERA%20AE%20Report%20Version%202%20-%203%20Sept%2009.pdf | section 3.3 (pp. 18-19): KOH or NaOH, acetic or phosphoric acid, about 5 % unreacted alcohol, 290 kt/a for household cleaning in Europe (1999); Tables 3.7 and 3.8: C12 and C13 the largest chain shares, E7 and E8 72 % together; p. 194: at most 10 ppm residual EO as cited there | read for these pages; facts only |
| SRC-13 | Shell, NEODOL 25-7 technical datasheet (November 2020), https://www.shell.com/content/dam/shell/assets/en/business-functions/energy-and-innovation/documents/neodol-25-7-tds-nov-2020.pdf | typical values of a C12-15, 7 EO product: EO ratio 6.5 to 7.6, water below 0.1 %, polyethylene glycol below 2 %, ash below 0.2 %, residual EO below 6 mg/kg, 1,4-dioxane below 1 mg/kg, 0.972 kg/L and 32 mm2/s at 40 C, pour point 20 C | read; vendor data, single facts only |
| SRC-14 | PCC Exol, ROKAnol L7 technical specification EX/245/9 (2026), https://www.products.pcc.eu/wp-content/uploads/import/api/31131030-6223-4f07-92f3-5e918b903408/rokanol-l7_tds_en.pdf | a commercial ethoxylated C12-14 alcohol: about 500 g/mol, water at most 1.0 %, clear or slightly cloudy at 40 C, solidifies near 10 C | read; vendor data, single facts only |
| SRC-15 | IFC (2003), Ecogreen, summary of proposed investment 11696, https://disclosures.ifc.org/project-detail/ERS/11696/ecogreen | a 20 000 t/a ethoxylates plant in Singapore, fed with the company's fatty alcohol | read; facts only |
| SRC-16 | Goldfinch Engineering for Galaxy Surfactants (2014), EIA executive summary, Taloja, https://www.mpcb.gov.in/sites/default/files/public_hearing/exe_summary/2019-07/PH_Exe.Sum_Galaxy.pdf | pp. iv-v: batch cycle time of 310 min for the 7 mol grade, 140 to 150 min for 1 to 3 mol; longer EO addition for higher grades | read for these pages; facts only |
| SRC-17 | NIOSH Pocket Guide, Ethylene oxide, https://www.cdc.gov/niosh/npg/npgd0275.html | explosive limits 3.0 to 100 % in air; IDLH 800 ppm; REL below 0.1 ppm; OSHA PEL 1 ppm; potential occupational carcinogen | read; US government work, facts only |
| SRC-18 | this library: `ethylene-oxide-1`, `mdea-1`, `fatty-amines-1`, `lci/open/chemicals-organics-b3.yaml`, `coverage.yaml` | overlap, feed link and the open estimates (D-001, D-007) | library, internal |

Found but not read: the original of SRC-7's rate constant (Amaral and Giudici 2011,
doi:10.1002/ceat.201100215) and the kinetic papers of Santacesaria et al. (1992), not opened;
the ERASM surfactant inventories (doi:10.1007/s11367-017-1384-x), whose site refused the request.
No value is taken from them.

## D-001 Overlap with the library and its issues (2026-12-27)

**Decided.** A new product entry `fatty-alcohol-ethoxylates` in `coverage.yaml`, not covered by any
process. No child issue is needed before the brief is accepted.

| what exists | what it covers | consequence |
|---|---|---|
| `ethylene-oxide-1` | high-purity EO, 160 kt/a; its coverage note names ethoxylates as later work | the EO supplier; this plant would take 7.7 % of it (D-007) |
| `mdea-1` | EO added to methylamine without catalyst or water, continuous | another chemistry and reactor; its hazard pattern (accumulation, relief) is reusable |
| `alcohol-ethoxylate-fatty-alcohol-7eo` (lci/open) | Tier 0 stoichiometry with ASSUMED energy | stays; compared in D-007, to be replaced by the later entry |
| `fatty-alcohols-c12-c18-hydrogenolysis` (lci/open) | Tier 0 estimate of the C12-18 alcohol | the only alcohol source in the library; no process makes one |
| `sodium-lauryl-ether-sulfate-3eo` (lci/open) | ether sulfate straight from alcohol, 3 EO, SO3 and NaOH | sulfation stays with #1252; a 3 EO grade is not in this brief |
| #1252 | surfactant manufacture | parent; this issue is one of its families |
| #979 | fatty alcohols | upstream; would supply the alcohol |
| #1436 (`fatty-amines-1`) | fatty amine by the nitrile route | its ethoxylates are another hydrophobe (D-003) |
| #1147 | polyether polyols | the same semi-batch reactor and EO safety envelope; share the reactor template, not the product |

## D-002 Canonical product (2026-12-27)

**Decided.** A linear C12-14 alcohol with 7 mol EO per mol on average, broad (base-catalysed)
homologue distribution, supplied undiluted.

| property | value | basis |
|---|---|---|
| alcohol | dodecanol/tetradecanol, hydroxyl value 289 mg KOH/g | SRC-1, Example 4 |
| average EO | 7.0 mol/mol; accepted 6.5 to 7.6 | E7 the most used grade, 38 % (SRC-12, Table 3.8); range of SRC-13 |
| active matter (all homologues and free alcohol) | at least 97.5 wt% | ASSUMED: 100 less the limits below, rounded |
| polyethylene glycol | at most 2 wt% | ASSUMED as a limit, at SRC-13's typical value |
| water | at most 0.1 wt% | ASSUMED as a limit, at SRC-13's typical value; SRC-14 allows 1.0 |
| residual EO | at most 1 mg/kg | ASSUMED as a limit, at the recommendation quoted in SRC-1 for use near the body; SRC-13 states below 6 |
| 1,4-dioxane | at most 1 mg/kg | ASSUMED as a limit, at SRC-13's typical value; no legal limit was checked |
| pH of a 1 % solution | 6.5 to 7.5 | SRC-1 |
| free alcohol | not limited, about 5 wt% expected | SRC-12, section 3.3 |
| state at the battery limit | liquid, 313 K, 101 kPa(a) under nitrogen | ASSUMED; both vendors describe the liquid at 40 C (SRC-13, SRC-14) |

Why this grade: C12 is the largest chain in European household products and E7 the largest EO
grade (SRC-12), a commercial product has the same description (SRC-14), and the library's estimate
is also 7 EO. The two vendor sheets are typical data or one seller's specification, not a standard.

**Rejected.** *C12-15 oxo alcohol* (SRC-13): a petrochemical, partly branched feed; a feed variant.
*C12-18 coconut alcohol* (SRC-3): used as a check in D-007. *3 EO*: mostly an ether sulfate
intermediate (#1252).

## D-003 Route and steps (2026-12-27)

**Decided.** Semi-batch ethoxylation with KOH in a stirred or loop reactor, acid neutralisation, no
filtration. SRC-4 calls this the industry standard. The steps:

1. **Charge** the alcohol to the reactor under nitrogen.
2. **Add catalyst and dry.** KOH, then vacuum at about 373 K until the water is below 0.02 wt%
   (SRC-2). KOH and alcohol form the alkoxide and water, which must leave: water left behind starts
   polyethylene glycol chains (SRC-2).
3. **Inert** with nitrogen, 100 to 120 kPa(a) before EO (SRC-2, SRC-7), and heat to at least 408 K
   (SRC-2).
4. **Start and dose EO.** A first portion, a check that pressure falls and temperature rises, then
   the main dose at a rate set by cooling and pressure (SRC-10).
5. **Digest** without feed until the pressure is steady (SRC-8).
6. **Strip** residual EO and traces of dioxane with nitrogen and vacuum at about 373 K (SRC-2).
   SRC-2 does this after neutralisation; the order is open (O-5).
7. **Neutralise** at 323 to 363 K with acetic acid (SRC-1, SRC-2, SRC-12).
8. **Cool** to 313 K and send to storage.

**No filtration.** At 0.10 wt% KOH, equal to 0.096 wt% sodium methylate, the catalyst is well below
the 0.5 wt% where the salt begins to precipitate (SRC-1). The potassium acetate stays dissolved and
leaves in the product. That SRC-1's limit, stated for alkali catalysts in general, holds for
potassium acetate in this grade is ASSUMED.

**Deferred or rejected**

| alternative | decision | why |
|---|---|---|
| narrow-range catalysts (alkaline earth, hydrotalcite) | variant, deferred | solid catalyst to remove and higher cost (SRC-4); a different product distribution |
| Lewis or other acid catalysts | variant, deferred | more by-products (SRC-2); per the issue scope they need a dioxane removal step |
| high base loading (0.5 to 1.5 wt% methylate) | rejected for the base case | below 0.5 mg/kg EO without extra stripping, but the salt must be filtered off (SRC-1) |
| continuous reactor, often double metal cyanide | deferred | proposed and patented (SRC-4, SRC-8); not the common route |
| alkylphenols, fatty acids, fatty amines, methyl esters | out of scope | other products; the amine would come from `fatty-amines-1` |
| EO-PO block copolymers | out of scope | second epoxide and dosing step; nearer to #1147 |
| sulfation to ether sulfate | out of scope | #1252 |

## D-004 Boundary, feeds and outlets (2026-12-27)

**Decided.** Gate to gate: from liquid feeds at the battery limit to the product in storage.
Generic European site (ASSUMED).

| stream | state and specification | destination or source |
|---|---|---|
| fatty alcohol C12-14 | liquid, 313 K (ASSUMED), hydroxyl value 289 (SRC-1) | no library producer; #979 or the lci/open estimate |
| ethylene oxide | chilled liquid, at least 99.99 wt% | `ethylene-oxide-1` (99.998 wt%); storage and unloading included |
| KOH | solid or concentrated solution; solid preferred for dryness (SRC-2) | no process entry checked as a link (O-9) |
| acetic acid | glacial | `acetic-acid-1` |
| nitrogen | dry, oxygen content open (O-6) | `asu-1` |
| product | D-002 | storage under nitrogen |
| drying vapour | water with traces of alcohol | condenser, then wastewater; vacuum vent to treatment |
| reactor vent and stripping gas | nitrogen with EO (SRC-4) | EO scrubber or thermal oxidiser; the choice is open (O-6) |
| scrubber liquor | glycols and acid in water | biological treatment, amount open |
| neutralisation salt | potassium acetate, 1.7 g/kg (D-007) | dissolved in the product, no solid waste |
| off-specification batches and rinses | none on one grade, ASSUMED | D-005 |

Outside: the making of EO and alcohol, sulfation, blending, packing and transport.

## D-005 Capacity, hours and dedicated train (2026-12-27)

**Decided.** 20 000 t/a, the size of a real ethoxylates plant (SRC-15, all grades together); 8000 h/a
ASSUMED; **one dedicated train making only this grade** (library ADR 0035), though real trains make
many grades (SRC-16). No changeover cleaning is counted.

With SRC-16's 310 min for a 7 mol grade: 8000 x 60 / 310 = 1548 batches a year, 12.9 t each. At an
ASSUMED 880 kg/m3 hot this is 14.7 m3, 73 % of the 20 m3 reactor SRC-7 simulates. So one reactor
of a known size is enough. This is a plausibility check, not a sizing: SRC-16 gives neither its
batch size nor its conditions.

The mass in the reactor grows by a factor of 502.51 / 194.13 = 2.6 during dosing. Stirring,
circulation and heat transfer must work with 39 % of the final mass.

## D-006 Design inputs (2026-12-27)

| input | proposed | range found | source and status |
|---|---|---|---|
| drying | 373 K, below 1 kPa(a), 3 h or less | 3 h at laboratory scale | SRC-2; plant time open |
| reaction temperature | 433 K | 428 to 443 K (SRC-2); 443 to 453 K (SRC-1); 451 K (SRC-7) | choice ASSUMED inside SRC-2's range; hotter gives colour (SRC-2) |
| total pressure | at most 500 kPa(a) | 100 to 300 kPa (SRC-2); 200 to 500 (SRC-1); 550 (SRC-7) | choice ASSUMED; the patents do not say gauge or absolute |
| KOH | 0.10 wt% of the product, 0.26 wt% of the alcohol | 0.1 to 0.4 wt% (SRC-5) and 0.2 to 0.3 wt% (SRC-6) of the alcohol; 0.28 wt% by SRC-2's charge | choice ASSUMED inside the ranges |
| EO dosing | 3 h | 3 to 4 h for the reaction (SRC-1); 3 h for 17.2 t EO at IQOXE (SRC-9) | ASSUMED; heat removal decides |
| digestion | open | 30 min at 413 K for a methanol ethoxylate (SRC-9) | O-1 |
| heat of reaction | -92 kJ/mol EO | -88 +/- 4 measured, 92 literature (SRC-6); -94 (SRC-2); about -90 (SRC-8); -113 with a short-chain alcohol (SRC-10); -115 with methanol (SRC-9) | screening of hazards uses -115 as the high case |
| rate law | r = k [catalyst] [EO] | see below | SRC-7; constant **not accepted** |
| EO solubility | open | models fail at high EO content (SRC-6) | O-2 |

**Cooling load.** 7 / 0.50251 = 13.93 mol EO per kg of product. At -92 kJ/mol this is 1282 kJ/kg
(0.356 kWh/kg), so a 12.9 t batch dosed in 3 h releases 1.5 MW on average (own arithmetic; the
heating of cold EO, which takes part of it, is left out). This agrees with SRC-4's remark that heat
exchange limits many plants.

**The published rate constant does not support this batch as printed.** SRC-7's Eq. 20 gives
k = 4070 exp(-8613/T) m3/(mol s), 9.4e-6 at 433 K. With 0.10 wt% KOH in the finished batch (15.7
mol/m3 at 880 kg/m3) EO would react with a time constant of 1.9 h. Dosing in 3 h would then need
about 38 wt% dissolved EO, far beyond the 1.5 to 7 wt% of SRC-9 and SRC-10 and beyond the batch
times of SRC-1 and SRC-16. Either the constant or its unit differs in the original, which was not
read, or plants use more catalyst or heat. SRC-6 also needed rates 50 % higher than this model to fit
a semi-batch run, which alone does not close the gap. No kinetic result is used here (O-1).

## D-007 Stoichiometric feed demand (2026-12-27)

ROH + 7 C2H4O -> RO(C2H4O)7H. Ideal stoichiometry for 1 kg of adduct, **not a plant balance**: no
losses, no polyethylene glycol, no excess.

- EO: 2 x 12.011 + 4 x 1.008 + 15.999 = 44.053 g/mol. KOH: 56.105 g/mol.
- Alcohol from its hydroxyl value: 1000 x 56.105 / 289 = **194.13 g/mol**, between dodecanol (186.34)
  and tetradecanol (214.39): 72 mol% C12 and 28 mol% C14, mean chain C12.56.
- Adduct: 194.13 + 7 x 44.053 = 194.13 + 308.37 = **502.51 g/mol** (rounded sum), hydroxyl value
  111.7. SRC-14 states about 500 g/mol for the commercial product.

| per kg of adduct | arithmetic | kg |
|---|---|---|
| fatty alcohol | 194.13 / 502.51 | 0.38633 |
| ethylene oxide | 308.37 / 502.51 | 0.61367 |
| **sum** | | **1.00000** |
| KOH (0.10 wt%, D-006) | 0.0178 mol | 0.00100 |
| acetic acid, 1:1 molar | 0.0178 x 60.052 | 0.00107 |
| potassium acetate, in the product | 0.0178 x 98.142 | 0.00175 |
| water removed in drying | 0.0178 x 18.015 | 0.00032 |

The auxiliaries close too: 0.00100 + 0.00107 = 0.00175 + 0.00032. SRC-2 used about 0.8 mol acid per
mol KOH, so 1:1 is an upper value. For 20 000 t/a: 12.3 kt/a EO and 7.7 kt/a alcohol. Over 6.5 to 7.6
EO the EO demand runs from 0.596 to 0.633 kg/kg.

**Water matters.** At the 0.02 wt% limit, water in the alcohol starts about 1.4 g of polyethylene
glycol per kg (if each water takes 7 EO, ASSUMED). The water that KOH forms would add 5.8 g/kg if it
stayed. SRC-2 names 1.26 % in a commercial product. Drying therefore sets this impurity.

**Compared with the open estimate** `alcohol-ethoxylate-fatty-alcohol-7eo`:

| per kg | this brief | lci/open | why |
|---|---|---|---|
| alcohol | 0.38633 (194.13 g/mol, C12-14) | 0.41792 (221.41 g/mol, ASSUMED C14.5) | shorter chain here |
| EO | 0.61367 | 0.58208 | the same 7 mol spread over a lighter molecule, 5.4 % more |
| adduct | 502.51 g/mol | 529.78 g/mol | |

**Check on real charges.** SRC-3's 7 EO examples charge 0.593 (type I), 0.596 (type II) and 0.595
(type III) kg EO per kg of alcohol and EO. With the hydroxyl numbers 267, 269 and 266 (about 210
g/mol) that is 6.95, 6.99 and 7.02 mol EO per mol. Their coconut alcohol lies between the two chains
above, and so does the EO demand.

## D-008 Safety envelope of ethylene oxide (2026-12-27)

Screening for the later design, not a hazard study and not operating limits.

- **Decomposition and flammability.** EO burns from 3.0 to 100 % in air (SRC-17) and its vapour can
  explode without oxygen; the pressure may rise eightfold (SRC-9). Sources differ on the largest EO
  share in the gas: 40 vol% (SRC-9, SRC-11) or 50 to 60 vol% (SRC-10). **The brief takes at least 60
  vol% nitrogen** at every moment. At 500 kPa(a) that is at most 200 kPa of EO. Headspace nitrogen
  is compressed as the liquid rises, so the composition must be calculated over the batch, and a
  leak or vent that loses nitrogen is a deviation to study.
- **Accumulation.** Reaction can start late, and then EO fed too early reacts at once (SRC-10).
  Too little catalyst with unreacted EO building up is the cause SRC-9 finds for the 2020 explosion,
  which killed three people. Dissolved EO: about 1.5 % in normal operation (SRC-9), about 5 wt%
  measured with a short-chain alcohol and below 7 wt% inside one plant's trips (SRC-10). At an
  ASSUMED 2.5 kJ/(kg K), 5 wt% reacting at -92 kJ/mol heats the mass by 42 K and 7 wt% by 58 K; at
  -115 kJ/mol the 7 wt% case is 73 K. From 433 K that reaches 506 K, above the critical temperature
  of EO (469 K, SRC-6). Ideal mixing underestimates the dissolved EO (SRC-10).
- **Loss of cooling or circulation.** The feed must stop at once; what is dissolved still reacts.
  Loss of the pump removes mixing and cooling together in a loop reactor.
- **Product stability.** SRC-6 saw no decomposition of dodecanol ethoxylate up to 470 C. SRC-9 cites
  an exotherm above 350 C for a methanol ethoxylate. The reaction and the gas phase are the hazards,
  more than the product.
- **Relief.** Practical only for low-pressure reactors: in SRC-9's case the area needed grows from
  1058 mm2 at a 6 bar(g) set pressure to 194 889 mm2 at 9 bar(g). SRC-10 relied on trips to limit the
  accumulation and kept relief for fire and overpressure. Any EO relief needs a safe destination.
- **Trips to consider** (SRC-9, SRC-10): low and high temperature, high pressure, nitrogen share, loss
  of agitation or circulation, high level, low pressure difference to the EO vessel (backflow), low
  cooling-water pressure, failed start check. Catalyst addition needs its own verification.
- **Toxicity.** IDLH 800 ppm, REL below 0.1 ppm, PEL 1 ppm, potential occupational carcinogen
  (SRC-17). Closed handling, detection and a treated vent are part of the boundary (D-004).

**Screenings a Tier 2 entry must run:** `cheme process reactor-hazards` on the dosing step
(`reactor: semibatch`: adiabatic rise, MTSR, criticality class) for the normal, 5 wt% and 7 wt% EO
cases and both heats of reaction; the headspace composition over the batch against 60 vol% nitrogen;
the pressure of accumulated EO at the MTSR; a two-phase relief estimate or the reason for none. EO
storage and a HAZOP come with preliminary engineering.

## D-009 Plan for the later entry (2026-12-27)

**Proposed next deliverable**, after a person accepts this brief: a BFD with a batch recipe, then a
balanced PFD (Tier 2) and its preliminary inventory. Not started here.

- **Model basis.** Pseudo-components: ROH (C12.56), the average adduct (7 EO), polyethylene glycol,
  EO, water, nitrogen, KOH and potassium acetate; a `process/recipe.yaml`; year averages in the
  flowsheet (ADR 0035). A homologue distribution needs initiation and propagation rates (O-1).
- **Property method.** An activity-coefficient model for EO with alcohol and ethoxylate and an ideal
  gas with nitrogen at up to 500 kPa(a). SRC-6 and SRC-7 point to published Wilson and NRTL
  parameters, not read; Raoult's law only as a labelled sensitivity.
- **Feed links.** EO from `ethylene-oxide-1`, nitrogen from `asu-1`, acetic acid from
  `acetic-acid-1`. The alcohol has no process: use the lci/open entry, stating that its C14.5 chain
  is not this feed, until #979 delivers one.
- **Open values to replace.** The estimate's ASSUMED 0.3 kWh/kg of steam heat and 0.08 kWh/kg of
  electricity, with calculated duties for heating, drying and stripping and for circulation, vacuum
  and cooling. The reaction alone releases 0.356 kWh/kg, more than that steam figure, at a
  temperature where heat recovery is possible: the entry must decide whether steam is needed only
  at start-up and for stripping.
- **Reusable operations.** The semi-batch EO reactor, EO storage and dosing, vent scrubber and
  headspace check serve #1147 and the variants of D-003. Utilities: `utility-steam-ng-boiler`,
  `utility-cooling-tower`, `utility-wwtp`.
- **Comparison data, to be held back from the model:** the charges of SRC-3 (D-007); batch cycle
  times of SRC-16; PEG and residual EO of SRC-1, SRC-2 and SRC-13. The ERASM inventories for energy,
  if they can be opened. There is no open energy benchmark yet.

## Open gaps

- **O-1** Kinetics: the original rate constant and its unit, rates of the first EO addition,
  digestion time.
- **O-2** EO solubility in the alcohol and the growing ethoxylate at 400 to 450 K; heat capacity and
  density of the hot mass.
- **O-3** Steam, electricity, cooling and nitrogen per tonne: no open plant figure found.
- **O-4** Polyethylene glycol, 1,4-dioxane and aldehyde formation; colour against temperature. No
  open yield loss of EO found.
- **O-5** Stripping conditions for 1 mg/kg EO and dioxane, and whether to strip before or after
  neutralisation.
- **O-6** Vent treatment and its EO emission; oxygen limit in the nitrogen; scrubber waste.
- **O-7** Materials of construction. SRC-6 used stainless steel and warns that rust catalyses EO
  polymerisation; no plant practice was read.
- **O-8** World production: SRC-12 gives household use in Europe only, so the coverage band stays
  n/a. Market shares of chain cuts and of the variants also stay open.
- **O-9** Producer links of KOH and the C12-14 alcohol.
- **O-10** Decisions for a person: this grade, 20 000 t/a, the 1 mg/kg limits, and a legal check of
  dioxane and EO limits for the intended market.
