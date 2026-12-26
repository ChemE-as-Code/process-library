# Design decisions

Fumaric acid, technical (resin) grade, from maleic anhydride: library issue
ChemE-as-Code/process-library#1627. Concept stage: route and boundary, design basis, a PFD whose
balance core solves (`cheme process propagate --fill`: conversion reactors, a crystallizer on the
solubility curve, a centrifuge with a wash, a dryer), closed mass, component and element
balances, preliminary gate-to-gate LCI. One entry per decision: what was decided, why, what was
rejected, what it assumes. The numbers live in the YAML files (`process/*.yaml`, `lca/lca.yaml`);
this file keeps the reasons. Run of 2026-12-17 (cheme-as-code 1.17.0).

**Open sources only.** Everything here comes from patents read on Google Patents, the NIST
Chemistry WebBook, PubChem, the JECFA specification, one open-access review, the open
`chemicals`/`thermo` packages and the library's own registry. No encyclopedia (Ullmann's,
Kirk-Othmer) and no licensed database is used; where a secondary source quotes an encyclopedia,
that value is left out (the resin-grade purity and impurity limits in PubChem's HSDB records,
D-002; the 112 % w/w chemical yield that SRC-11 cites to the Ullmann's chapter, D-012). Facts
are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Allied Chemical & Dye Corp., US 2,548,687 A (1951), https://patents.google.com/patent/US2548687A/en | description and claims | full text | thiourea 0.01 to 0.1 mol per mol of maleic acid; 5 to 75 % maleic acid (20 to 60 % preferred); 70 to 100 C; 2 to 6 h; yields 80 to 100 %; excess thiourea forms a by-product (pseudothiohydantoin acetic acid) (D-001, D-005) |
| SRC-2 | United States Rubber Co., US 2,454,387 A (1948), https://patents.google.com/patent/US2454387A/en | description and example | full text | thioureas at 0.1 to 5 % of the solution, 40 to 60 % maleic acid, 50 C to reflux; maleic anhydride dissolved in water and taken straight to the isomerisation (D-004) |
| SRC-3 | Nitrokemia, DE 37 27 553 A1 (1989), https://patents.google.com/patent/DE3727553A1/en | claim 1, examples | full text (machine translation) | coloured maleic acid wash liquors (about 25 to 27 % maleic acid) from phthalic or maleic anhydride plants, first clarified with activated carbon at 90 C for 15 to 30 min, then isomerised at 80 C for 30 min with thiourea at 1.7 to 1.8 % of the maleic acid together with hydrochloric acid and sodium bisulfite or sulfite; yields 80 to 91 %, product 99.7 to 99.9 % without recrystallisation (D-001, D-005) |
| SRC-4 | Halcon International, US 3,262,972 A, US 3,332,992 A, US 3,389,173 A; Pfizer, US 3,702,342 A | descriptions | abstracts and descriptions | the bromide and persulfate catalyst system (rejected, D-001); slow cooling for coarse crystals (D-006) |
| SRC-5 | Xinjiang Jinyuan, CN 103204772 A (2013), https://patents.google.com/patent/CN103204772A/en | description | full text (machine translation) | fumaric acid from an n-butane maleic anhydride plant's wash water; first mother liquor to wastewater treatment; fluid-bed drying at 130 to 150 C to at most 0.5 % moisture (D-001, D-006, D-007) |
| SRC-6 | US 2,955,136 A (hydrochloric acid), US 2,816,923 A (non-catalytic, with liquor recycle), US 6,103,935 A (mineral acid catalysis, liquor recycle) | abstracts | abstracts only | alternatives named and not taken (D-001, D-007) |
| SRC-7 | Takeda, US 6,375,974 B1 (2002), https://patents.google.com/patent/US6375974B1/en | detailed description, the paragraph on fumaric acid | full text | solubility of fumaric acid in water at 30 to 100 C (D-006) |
| SRC-8 | NIST Chemistry WebBook, SRD 69 (fumaric acid C110178, maleic acid C110167, maleic anhydride C108316) | condensed-phase thermochemistry, reaction thermochemistry | read | heat of hydrolysis -34.9 kJ/mol (Conn, Kistiakowsky et al. 1942); enthalpies of formation of the solid acids (Wilhoit and Shiao 1964); heat capacities (D-004, D-005, D-006) |
| SRC-9 | PubChem CIDs 444972 (fumaric acid, ICSC 1173), 444266 (maleic acid), 7923 (maleic anhydride), 2723790 (thiourea) | identifiers, solubility, GHS classification, environmental fate (thiourea) | read | identities, solubility 0.63 g/100 mL at 25 C, hazards (D-006, D-009); thiourea not readily biodegradable (2.6 % of its theoretical BOD in 2 weeks in the MITI test) and toxic to or very poorly oxidised by activated sludges at 500 mg/L (Warburg) (D-007) |
| SRC-10 | JECFA (1999), Fumaric acid, FAO Food and Nutrition Paper 52 Add 7, https://www.fao.org/4/X3860E/X3860E18.htm | specification | read | assay at least 99.0 % on the dried basis, maleic acid at most 0.1 %, loss on drying at most 0.5 % (D-002) |
| SRC-11 | Roa Engel, C. A. et al. (2008) Fumaric acid production by fermentation, Appl. Microbiol. Biotechnol. 78, 379-389, doi:10.1007/s00253-007-1341-x (open access, PMC2243254) | abstract; section on petrochemical routes; Table 1; Table 2 | read | about 3 % of a 1.8 Mt/a maleic anhydride capacity (2007) used for fumaric acid; fermentation yields up to 0.85 g/g glucose and titres about 90 g/L (D-002, fermentation variant). Not used: its chemical yield of 112 % w/w, which its Table 2 cites to Lohbeck et al. (1990), the Ullmann's Encyclopedia chapter on maleic and fumaric acids (D-012) |
| SRC-12 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors, MIT licence) | water heat capacity, heat of vaporization | used | dryer and crystallizer energy inputs (D-006) |
| SRC-13 | the library: processes/maleic-anhydride-1 (product MAP, molten, 343 K), chemicals/chemicals.yaml | flowsheet, lca/dataset.yaml | used | feed state and LCA link (D-003, D-010) |

## D-001 Route (2026-12-17)
Decision: molten maleic anhydride is hydrolysed in water to maleic acid, the maleic acid is
isomerised to fumaric acid with thiourea as catalyst, and the fumaric acid is crystallised,
centrifuged, washed and dried. This is the base case the issue names (a sulfur-containing
catalyst) and the route of SRC-1 to SRC-3.
Reason: the open patents give the whole window of this chemistry (concentration, temperature,
time, catalyst dose, yield) and two of them (SRC-2, SRC-3) take the solution straight from the
anhydride or the wash liquor, as here. Thiourea is a single, non-corrosive additive; the product
crystallises out of the reacting solution because fumaric acid is about a hundred times less
soluble in water than maleic acid.
Rejected:
- bromide with persulfate (SRC-4): it brings ammonium or alkali salts and sulfate into the liquor
  and the product, and needs two reagents;
- hydrochloric acid, non-catalytic thermal isomerisation, and other mineral acids (SRC-6): they
  need higher temperatures or corrosion-resistant equipment, and their open data are thinner;
- the wash-water variant (isomerising the maleic acid a maleic anhydride plant recovers with water
  from its reactor gas, SRC-3, SRC-5): maleic-anhydride-1 recovers its anhydride by absorption in
  dibutyl phthalate and makes no aqueous maleic acid stream, so there is no such feed in the
  library. It stays a variant; with a water-scrubbing anhydride plant it would replace the
  hydrolysis and the bought anhydride;
- fermentation (see "Variant: fermentation" below): a DESIGN.md variant only, as the issue asks;
- food grade (recrystallisation with activated carbon): not covered; the product is the technical
  grade used in unsaturated polyester and alkyd resins.

## D-002 Capacity and product (2026-12-17)
Decision: 10 kt/a of dried crystals in 8000 h/a, 1250 kg/h (stream S10). ASSUMED capacity.
Product: 99.79 wt% fumaric acid (crystals plus what dries on them), 54 ppm maleic acid, 32 ppm
thiourea, 0.2 wt% water, at 313 K.
Reason: no open capacity of a single plant was read. SRC-11 puts fumaric acid's share of maleic
anhydride use at about 3 %; a 10 kt/a unit beside one maleic anhydride plant (maleic-anhydride-1
makes 25 kt/a, of which this plant would take about 35 %) is of that order. The product
specification is ASSUMED from the open JECFA limits (SRC-10): at least 99.0 % on the dried basis,
at most 0.1 % maleic acid, at most 0.5 % loss on drying; the modelled product meets all three.
Rejected: the resin-grade purity and impurity limits quoted in the HSDB records (they cite an
encyclopedia, which this library does not use).

## D-003 Boundary and feeds (2026-12-17)
Decision: the maleic anhydride comes from processes/maleic-anhydride-1 on the same site and is
**outside** the boundary. It arrives molten at 343.15 K and 200 kPa(a) (that plant's product MAP),
taken as pure (it is 99.99 wt%). The LCA links it to that plant's dataset (lca/mappings.yaml,
D-010). Demineralised water (298 K, 300 kPa(a)) and solid thiourea are also feeds at the battery
limit. The mother liquor leaves to the site's wastewater treatment, outside (D-007).
Reason: maleic-anhydride-1 is a complete process with its own dataset, and its anhydride is sold
to other users too; drawing the boundary at the anhydride keeps both entries reusable and avoids
counting the butane oxidation twice. The molten feed needs no melting step.
Rejected: one combined boundary with the anhydride plant (it would hide the fumaric acid
plant's own inputs); briquetted or flaked anhydride (a melter would add a steam duty).

## D-004 Hydrolysis (2026-12-17)
Decision: R-101, an agitated, steam-jacketed vessel, takes 1.959 kg of water per kg of anhydride,
which gives 40.0 wt% maleic acid (S4) at 363.15 K. Complete hydrolysis ASSUMED (conversion 1.0).
Heat of reaction -34.9 kJ/mol at 303 K (SRC-8). Q1 = 50.6 kW of steam (calculated by core):
the feeds enter at 298 to 343 K and the solution is held at 363 K.
Reason: 40 wt% lies in SRC-1's preferred 20 to 60 % and SRC-2's 40 to 60 %; at 363 K the maleic
acid is far below its solubility and the fumaric acid formed later stays largely in solution
until it is cooled. More concentrated liquor would give more crystals per pass but a thicker
slurry in R-102.
Assumes: no maleic anhydride survives; no malic acid forms at this temperature (not modelled).

## D-005 Isomerisation and catalyst (2026-12-17)
Decision: R-102 at 363 K, about 3 h, thiourea 1.75 % of the maleic acid (0.027 mol per mol,
0.0207 kg per kg of anhydride; SRC-3's dose and inside SRC-1's 0.01 to 0.1 mol/mol). 97 % of the
maleic acid isomerised, ASSUMED inside SRC-1's 80 to 100 % yields. Heat of isomerisation -20.46
kJ/mol, the difference of the solids' formation enthalpies (SRC-8), taken for the dissolved
acids with equal heats of solution ASSUMED (no open heat of solution of maleic acid read; a
hydrogenation-based estimate gives -22.9 kJ/mol, so the uncertainty is a few kJ/mol). Q2 = 60.4
kW to cooling water (calculated).
Reason: the dose is the one patent figure tied to a high-purity product without
recrystallisation (SRC-3), but SRC-3 reaches that purity from carbon-clarified wash liquors with
hydrochloric acid and bisulfite or sulfite as co-catalysts. The dose is borrowed from that
co-catalysed system; that thiourea alone, without activated carbon, reaches the technical grade
from a clean molten anhydride is ASSUMED (inside SRC-1's 0.01 to 0.1 mol/mol of thiourea alone).
A higher dose speeds the reaction but SRC-1 warns of a sulfur by-product, and more catalyst in the
liquor burdens the treatment plant (D-007).
Assumes: the catalyst is not consumed and leaves dissolved with the liquor; no by-products
(pseudothiohydantoin acetic acid, malic acid) are modelled. In the model the fumaric acid stays
dissolved until CR-201, so S5 is a supersaturated solution (FA_S = 0, 1269 kg/h of fumaric acid in
1962 kg/h of water). On the entry's own solubility curve (0.0753 kg/kg at 363 K) only about 148
kg/h stays dissolved; about 1120 kg/h crystallises already in R-102 (about 34 wt% solids), and its
heat of crystallisation, about 90 kW at -290 kJ/kg, is released there, not in CR-201. So R-102
rejects about 150 kW (60 kW isomerisation, Q2, plus about 90 kW crystallisation) and CR-201 about
161 kW (151 kW sensible plus about 10 kW crystallisation). The model's Q2 + Q3 (312 kW), the
balances and the LCI are unaffected; the equipment list sizes the coils and the external cooler on
this split (our calculation on the stream table). Modelling a crystallizer step at 363 K in R-102
is open item I-09.

## D-006 Crystallizer, centrifuge and dryer (2026-12-17)
Decision:
- CR-201 cools the slurry to 308.15 K; the mother liquor is saturated on fumaric acid's solubility
  in pure water (SRC-9 at 25 C; SRC-7 at 30 to 100 C; per 100 mL read as per 100 g of water,
  ASSUMED for dilute solution). The maleic acid (1.8 wt% in the liquor) and the thiourea are
  spectators with no salting out (ASSUMED, no open data read). Energy: liquid heat capacity
  3.0 kJ/(kg K) ASSUMED; heat of crystallisation -290 kJ/kg, the van 't Hoff heat of solution of
  the 298 and 373 K solubility points (33.7 kJ/mol, our calculation, ideal solution). Q3 = 251.7
  kW to cooling water (calculated: 151 kW sensible, 101 kW crystallisation). About 90 kW of the
  crystallisation is in fact released in R-102 (D-005), so CR-201's own duty is about 161 kW.
- F-201, a continuous centrifuge: 99.8 % of the crystals to the cake, 0.10 kg of liquid per kg of
  crystals, washed with 0.25 kg of water per kg of anhydride (2.2 kg per kg of retained liquor) at
  a displacement efficiency of 0.8; the wash leaves saturated at 298 K (1.7 kg/h of crystals
  dissolve). All ASSUMED; coarse crystals from slow cooling as SRC-4 (Pfizer) prefers.
- D-301, a steam-heated dryer (the fluid bed of SRC-5 or a rotary dryer) to 0.2 wt% water at a bed
  temperature of 363 K, 55 % thermal efficiency, then a cooling zone to 313 K. All ASSUMED. Core's
  dryer model gives 200.0 kW of steam and 21.2 kW of cooling; core compares a dryer's duties but
  does not write them, so Q4 and Q5 are entered as assumed with that source.
Reason: one cooling crystallisation, a washed centrifuge cake and a dryer is the sequence of every
patent read; 308 K keeps a 5 K approach to cooling water at 303 K return.
Rejected: vacuum or refrigerated crystallisation (more recovery at more energy, not needed for
the technical grade); a second crop from the mother liquor (D-007).

## D-007 Mother liquor and catalyst (2026-12-17)
Decision: the mother liquor and the wash filtrate (S9, 1.76 kg per kg of product: 96.2 wt% water,
1.8 wt% maleic acid, 1.0 wt% fumaric acid dissolved and suspended, 1.04 wt% thiourea) go **once
through** to the site's biological wastewater treatment; the thiourea is not recovered.
Reason: SRC-5 sends its first mother liquor to wastewater treatment; recycling it would need a
purge against the by-products and the sulfur species that accumulate, and no open source gives
the purge or the effect on the product. Once through is the simple, conservative concept case.
Rejected for now: recycle of the liquor to the hydrolyser (SRC-6's US 2,816,923 A and US
6,103,935 A recycle theirs), which would recover about 0.05 kg of acids and 0.018 kg of thiourea
per kg of product. Open item I-02.
Assumes: the treatment plant can take the load; not assessed. The liquor is far stronger than a
municipal influent (our calculation on S9): COD about 32 g/kg (about 70 kg O2/h: 23 g/kg from the
acids, the rest from thiourea), nitrogen about 3.8 g/kg and sulfur about 4.4 g/kg, both from the
thiourea (about 23 kg/h, 10 g/L). Thiourea is toxic to aquatic life (SRC-9), not readily
biodegradable (2.6 % of its theoretical BOD in 2 weeks, MITI test) and was toxic to or very poorly
oxidised by activated sludges at 500 mg/L (SRC-9), a twentieth of its concentration in the
liquor before any dilution with the site's other wastewater. Its effect on nitrification was not
read in an open source. The liquor carries 28.8 kg/h of fossil carbon (0.023 kg C per kg of
product, from butane via the anhydride): fully mineralised in the treatment plant it would be up
to about 0.085 kg of fossil CO2 per kg of product, more than the steam and power together, and
less where carbon goes to the sludge. The LCI counts none of it (D-010). Open item I-03.

## D-008 Utilities and energy (2026-12-17)
Decision: LP steam at 450 kPa(a), saturated at 420.8 K, 10 K minimum approach, to the hydrolyser
jacket (Q1) and the dryer (Q4). Cooling water 298.15 to 303.15 K, 5 K minimum approach, to R-102
(Q2), CR-201 (Q3) and the dryer's cooling zone (Q5). Electric power, ASSUMED: P1 45 kW for the
agitators of R-101, R-102 A/B and CR-201 (about 4 x 5.5 kW), the slurry and liquor pumps (about 5
kW) and the pusher centrifuge (about 18 kW); P2 30 kW for the fluid bed's air fan and the bag
filter's and rotary valves' drives. Per kg of product:
0.200 kWh of steam heat, 0.267 kWh to cooling water, 0.060 kWh of electricity.
Reason: the plant's duties are small and low-temperature; LP steam and cooling water are the site
utilities of maleic-anhydride-1's site. No heat integration: the exothermic isomerisation and the
crystallizer could preheat the hydrolysis water, a saving of at most Q1 (I-05).

## D-009 Hazards and exclusions (2026-12-17)
Molten maleic anhydride is corrosive and a respiratory and skin sensitiser (SRC-9): its feed line
is traced and closed, and the hydrolyser vent goes to a scrubber (not sized). Thiourea is
classified as suspected of causing cancer and of damaging the unborn child (H361d, the EU
harmonised classification), harmful if swallowed and
toxic to aquatic life with long-lasting effects (SRC-9): it is dosed from closed bags or a
solution tank. Fumaric acid dust is an eye irritant and, as a fine organic powder, a dust
explosion hazard in the dryer and its bag filter (no explosion data read; I-06). The dust after
the bag filter, fugitive maleic anhydride vapour and storage losses are not estimated (lca/lca.yaml
emission_exclusions). No HAZOP at the concept stage.

## D-010 Preliminary LCI (2026-12-17)
Decision: gate-to-gate inventory per kg of dried product (`cheme assess lca --write`), design
case. lca/mappings.yaml links the maleic anhydride to maleic-anhydride-1's product MAP (kg for
kg), both water feeds to the shared deionised-water entry and the steam as heat delivered; power,
cooling water and wastewater link through the shared lci/mappings.yaml. Thiourea has no producer
in the library and no open dataset was found: an honest gap (lca/gaps.csv), never zero. Core's own
study links no background, so its result is a partial screening footprint without a total; the
Atlas build adds the links.
The mother liquor is linked per kg to the shared wastewater treatment (processes/utility-wwtp),
which models one defined influent, the IWA BSM1's (COD 381, TKN 54 g/m3). For this liquor (COD
about 32 g/kg, nitrogen about 3.8 g/kg, D-007) that link is a lower bound: it carries neither the
extra aeration, sludge and N2O of about 80 times the COD and 70 times the nitrogen, nor the fossil
CO2 of the liquor's carbon (up to about 0.085 kg per kg of product if fully mineralised), nor the
thiourea and sulfate that pass the plant to water. lca/lca.yaml declares this as the emission
exclusion ml-organic-load. No foreground CO2 is added for the off-site treatment: it would be
counted twice once a COD-based treatment link exists (process-library#1760).
Assumes: water vapour from the dryer is free; the zero-flow air emissions (maleic anhydride,
the acids, thiourea) are listed because the template carries them.

## D-011 Balance and key figures (2026-12-17)
Core's propagate solves every flow and composition from the four feeds through the two
conversion steps, the crystallizer, the centrifuge and the dryer, with a design specification
that varies the anhydride (and its followers: water, thiourea, wash water at fixed ratios) to give
10 kt/a of product. Every block and step balance closes (`cheme process streams`); the element
balance across the boundary (C, H, O, N, S, feeds S1, S2, S3, S7 against S9, S10, S11) closes to
better than 3e-6 relative (our check on the stream table). No balance script is needed (ADR 0027).
Key figures per kg of product: 0.884 kg of maleic anhydride (95.3 % molar yield on the fumaric
acid in the product, 112.8 % w/w; on the product mass, which includes 0.2 % water, 95.5 % and
113 %),
1.95 kg of water, 0.018 kg of thiourea, 1.76 kg of mother liquor, 0.097 kg of water vapour.
Provenance: 21 flowsheet values calculated by core (all flows, the compositions of the
internal and outlet streams, Q1 to Q3), 55 ASSUMED (feed states, stream temperatures and
pressures, model parameters, Q4, Q5, P1, P2), 2 given (solubility data). Of the purchased
energy (steam 250.6 kW plus power 75 kW), 84 % rests on assumed values (Q4, P1, P2); of the steam
alone, 80 % (the dryer). Of the heat to cooling water, 6 % (Q5) is assumed.

## D-012 Family and benchmarks (2026-12-17)
Decision: family oxygenates (a C4 dicarboxylic acid next to maleic anhydride). Two KPIs in
benchmarks/oxygenates.yaml, both no_open_reference: maleic anhydride per kg (the dataset's 0.884
against the stoichiometric floor of 0.845 kg/kg) and steam per kg.
Rejected: binding the anhydride KPI to SRC-11's 112 % w/w. SRC-11 gives that figure in its
abstract without a source and in its Table 2 with the citation Lohbeck et al. (1990), the
Ullmann's Encyclopedia chapter on maleic and fumaric acids; an encyclopedia value relayed by an
open source is left out here, as the HSDB limits are (D-002).

## D-013 Market (2026-12-17)
Decision: markets/fumaric-acid.yaml, a GLO production mix with fumaric-acid-1 as the single
supplier at a share of 1.0, ASSUMED (no open route statistic). No library process consumes fumaric
acid yet. The maleic anhydride input links to its producer by an explicit dataset pin (D-010), so
no maleic anhydride market is needed.

## D-014 Thiourea by an estimate proxy (2026-12-24)
Decision: `feed:TUF` links by its registry slug to the shared estimate proxy `thiourea`: commercial
calcium carbide, nitrogen, sulfur, hydrogen, carbon dioxide and water at the stoichiometry of the
calcium cyanamide route (US 6,657,082 B2). This supersedes the gap of D-010.
Reason: all reactants are library entries, and at 0.0183 kg per kg of product a screening estimate
says more than a gap. It is marked an estimate in the export.
Assumptions: the route, 80 wt% CaC2 in the carbide, hydrogen sulfide made from the elements.
A lower bound: the patent's 65 to 75 % yield, all process energy and the disposal of the calcium
carbonate cake are not counted. A real producer (I-07) replaces it.

## Variant: fermentation (not modelled)
Rhizopus species (R. oryzae, R. arrhizus) make fumaric acid from glucose aerobically; SRC-11
reports yields up to 0.85 g/g of glucose and titres of about 90 g/L, with the acid neutralised
by calcium carbonate during the fermentation to keep the pH and recovered as the free acid by
acidification (sulfuric acid, gypsum by-product). It was the industrial route until the maleic
anhydride route replaced it (SRC-11). As a variant it would replace the anhydride by glucose and
add a fermenter, cell separation, acidification and gypsum handling before the same
crystallisation and drying; feedstock basis bio-based. Not built here: the issue asks for it as a
variant only, and the open data cover laboratory and pilot fermenters, not a plant.

## ASSUMED values (summary)
| item | value | where | reason |
|---|---|---|---|
| capacity, hours | 10 kt/a, 8000 h/a | D-002 | no open plant capacity |
| product specification | JECFA limits | D-002 | only open specification read |
| feed states | 343 K molten anhydride, 298 K water | D-003 | maleic-anhydride-1's product state; site water |
| hydrolysis conversion | 1.0 | D-004 | anhydride fully dissolves in excess hot water |
| isomerisation conversion | 0.97 | D-005 | inside SRC-1's 80 to 100 % |
| heat of isomerisation | -20.46 kJ/mol | D-005 | solids' formation enthalpies; heats of solution taken equal |
| thiourea heat capacity | 90 J/(mol K) | materials.yaml | no open value read; negligible flow |
| crystallizer | 308.15 K, pure-water solubility, no salting out, 3.0 kJ/(kg K), -290 kJ/kg | D-006 | open solubility in water only |
| centrifuge | 99.8 % recovery, 0.10 kg/kg liquid, wash 0.25 kg/kg anhydride, efficiency 0.8 | D-006 | typical of a continuous centrifuge |
| dryer | 0.2 wt% water, 363 K, 55 % efficiency, cooled to 313 K | D-006 | engineering practice; inside JECFA's loss on drying |
| dryer duties Q4, Q5 | 200.0 kW, 21.2 kW | D-006 | core's dryer model, not written by propagate |
| power P1, P2 | 45 kW, 30 kW | D-008 | no vendor data |
| utilities | LP steam 450 kPa(a); cooling water 298 to 303 K | D-008 | site utilities |
| stream temperatures and pressures | as in flowsheet.yaml | D-004 to D-006 | concept values |
| mother liquor | once through, no recycle | D-007 | conservative case |
| service life | 25 a | lca.yaml | no construction inventory |

## Open items
- I-01 The 97 % isomerisation and the absence of by-products give a yield of 95.3 % (112.8 % w/w
  on the fumaric acid) that no open plant figure checks; a kinetic model, an open yield of an
  industrial plant or plant data would settle it (the benchmark has no open reference, D-012).
- I-02 Mother-liquor recycle with a purge: recovers acids and catalyst; needs open data on the
  purge and the product quality.
- I-03 The mother liquor in the wastewater treatment (D-007, D-010): its COD (about 32 g/kg),
  nitrogen and sulfur load are far above the shared treatment's BSM1 influent, so the LCI's
  per-kg link is a lower bound (emission exclusion ml-organic-load). Open: the fate of the
  thiourea (removal, the share passing to water), the sulfate and N2O formed, the fossil CO2 of
  the liquor's carbon, the effect on nitrification, and whether an oxidative pretreatment is
  needed; a COD-based treatment link (process-library#1760) would count the load.
- I-04 Solubility of fumaric acid in the real mother liquor (maleic acid, thiourea) and the
  crystal size: both set the losses and the cake liquid.
- I-05 Heat integration of R-102 and CR-201 with the hydrolysis water.
- I-06 Dust explosion data of fumaric acid and the bag filter design; dust emission factor.
- I-07 A producer of thiourea for the LCA (today an estimate proxy, D-014).
- I-08 The wash-water variant if a water-scrubbing maleic anhydride plant enters the library.
- I-09 R-102 modelled with the crystallisation at 363 K (a crystallizer step after the conversion
  step), so that core puts the about 90 kW of crystallisation in R-102 and S5 carries the crystals
  (D-005).
