# Methyl chloroform (1,1,1-trichloroethane) · defined brief for #1545

[Issue #1545](https://github.com/ChemE-as-Code/process-library/issues/1545) · P3 · parents #306 and #174 ·
no process ID reserved, no maturity claimed, no flowsheet or inventory.

**Scope restriction.** This brief covers methyl chloroform only as a **feedstock** for fluorocarbons and
fluoropolymers. The substance is controlled under the Montreal Protocol: Article 2E sets production and
consumption to zero from 1996 (with a basic-domestic-needs allowance and possible essential uses), and Article 1
leaves out of "production" the amount entirely used as feedstock [1]. Solvent, aerosol and other emissive uses are
outside the boundary. Any later dataset must carry the methyl chloroform lost from vents, storage, loading and
leaks as its own emission flow, never as a closed balance.

**Recommendation.** Base case: vinyl chloride to 1,1-dichloroethane, then vapour-phase photochlorination. Go no
further than a block flow diagram until a maintainer decides that the entry is worth building (last section).

Abbreviations: MC methyl chloroform, DCE 1,1-dichloroethane (not ethylene dichloride, EDC), VCM vinyl chloride,
VDC vinylidene chloride, 112-TCA 1,1,2-trichloroethane (vinyl trichloride). **ASSUMED** marks a choice or estimate
without a source; "derived" marks our own arithmetic on a cited figure.

## Market and overlap

Parties reported 52 482 t of MC for feedstock use in 2023 and 46 667 t in 2024, at an ozone depletion potential of
0.1 [2]. The feedstock serves HCFC-141b, HCFC-142b and HFC-143a, and VDC is an alternative feedstock for the same
products [3]. HCFC-142b leads on to vinylidene fluoride and its polymers [2, 3]. One plant at the scale of
`vcm-1` (300 kt/a) would exceed the reported world use several times over.

`coverage.yaml` and `chemicals/chemicals.yaml` had no MC and no DCE entry on 2026-12-27, and no fluorocarbon
consumer of MC. The related issues #905, #912, #603, #1128 and #1343 were not opened, because this work had no
GitHub access.

## Route comparison

| Route | Open evidence read | Missing |
|---|---|---|
| **A. VCM + HCl to DCE, then photochlorination** (base case) | Both steps have worked examples [4, 5], the second in a continuous unit making 90 kg/h of MC | Pilot scale only; no plant energy data; lamp life and fouling beyond the patent |
| **B. VCM + HCl to DCE, then thermal chlorination** | Named by US EPA as the route of the three US plants of the early 1990s [6]. Conditions and product spectrum in [7] | Tube-reactor tests, not a plant. No open example found of a **sand bed** making MC |
| **C. VDC + HCl** | Conditions and laboratory conversions [8]; EPA states a yield above 98 % [6] | Cost and origin of the VDC; long-run catalyst life |
| **D. Ethane + chlorine** | Process description, 31.8 kt/a plant at Geismar until 1979 [6] | Yield and by-product split. ICI calls the MC yield not high and the HCl make large [9] |

- **A against B.** The photochemical step runs between the DCE boiling point (57 °C [4]) and 220 °C [5] and leaves mostly saturated by-products. The thermal
  step runs at 350-550 °C [7] and cracks part of the products to VCM and VDC. These must return through a second
  hydrochlorination, so route B has more recycle but no lamps.
- **The fluidised bed of route B is weakly supported.** The one fluid-bed patent read on DCE [10] lists sand among
  possible bed solids but uses graphite in its Example I, and it aims at trichloroethylene and tetrachloroethylene with
  1.5-3.5 mol Cl2 per mol DCE. ICI reports that fluid beds need a low ratio of about 0.25-0.4 and form more EDC, which
  is very hard to separate from MC, and prefers an empty reactor [9].
- **C is the simplest unit** and has no chlorination by-products of its own. It moves the chlorination upstream to the
  VDC plant. A site that has VDC can also feed it to the fluorination directly [3], which questions the
  need for C.
- **D makes three HCl per MC** (table below) and needs a large outlet for it.
- **A fifth route**, ethylene and chlorine through ethyl chloride and DCE, is described in [9] and [11]. The ICI
  example reports yields of 91 % on ethylene and 93 % on chlorine, from a simulated recycle. Keep it as a later
  variant, since it avoids VCM.

## Proposed boundary, base case

**In:** liquid vinyl chloride, dry chlorine gas, anhydrous HCl for start-up and make-up, ferric chloride, stabiliser,
utilities. **Out:** stabilised liquid MC to storage, a 112-TCA cut, a tetra- and pentachloroethane cut, HCl surplus,
spent catalyst, treated vents and effluent. The fluorination plant is outside.

1. **Hydrochlorination.** VCM and dry HCl react in liquid DCE over suspended ferric chloride.
2. **Iron removal and DCE purification.** Iron must not go forward: with ferric chloride in a boiling still,
   MC loses HCl and turns into VDC; one test left 5.8 g of 227 g [11]. Neutralisation with ammonia and filtration is
   documented and makes a solid waste [6].
3. **Photochlorination** in two or more lamp reactors with quench between them, DCE in excess.
4. **HCl separation**, with the HCl returned to step 1. The patent claims a chlorine-free gas because two reactors in
   series consume all the chlorine [5].
5. **Distillation:** DCE overhead to recycle, then MC from the heavy cut, then 112-TCA from the higher chlorinated
   ethanes. Keep EDC out of the feeds, for the reason under route B.
6. **Stabilisation and storage.** MC is normally stabilised before shipment [6]. Whether a fluorination
   plant accepts the stabiliser is open; an unstabilised pipeline grade may suit an adjacent consumer (ASSUMED).
7. **Vent treatment** for all process, storage and loading vents. Thermal oxidation with HCl recovery is ASSUMED.

## Stoichiometry per tonne

Molar masses in g/mol from the IUPAC 2021 abridged atomic weights (C 12.011, H 1.008, Cl 35.45), the convention of
the chemicals registry: VCM 62.496, HCl 36.458, DCE 98.954, Cl2 70.90, MC 133.396, VDC 96.938, ethane 30.070,
tetrachloroethane 167.838.

```text
step 1   C2H3Cl  + HCl -> C2H4Cl2
step 2   C2H4Cl2 + Cl2 -> C2H3Cl3 + HCl
net      C2H3Cl  + Cl2 -> C2H3Cl3            (no HCl in or out)

n = 1000 / 133.396 = 7.4965 kmol MC per t
VCM 7.4965 x 62.496 = 468.5 kg      Cl2 7.4965 x 70.90 = 531.5 kg      sum 1000.0 kg
DCE between the steps 741.8 kg
HCl used in step 1  273.3 kg   =   HCl made in step 2  273.3 kg      net 0
```

**HCl is an internal recycle, not a net feed.** The issue describes a feed of cracker HCl; that is needed only for
start-up and to replace losses.

| Route, ideal, per t MC | Organic feed | Cl2 | HCl |
|---|---|---|---|
| A and B | 468.5 kg VCM | 531.5 kg | 0 net |
| C | 726.7 kg VDC | 0 | 273.3 kg consumed |
| D, C2H6 + 3 Cl2 -> C2H3Cl3 + 3 HCl | 225.4 kg ethane | 1594.5 kg | 819.9 kg made |

**With by-products (derived, route A).** Example I of [5] gives a column bottom of 79.5 wt% MC, 17.0 wt% 112-TCA and
3.5 wt% higher chlorinated ethanes. Counting the last group wholly as tetrachloroethane (ASSUMED) and assuming no other losses:

```text
per t MC: 112-TCA 170/0.795 = 213.8 kg = 1.603 kmol;  tetra 35/0.795 = 44.0 kg = 0.262 kmol
DCE converted  7.497 + 1.603 + 0.262     = 9.362 kmol
Cl2 used       7.497 + 1.603 + 2 x 0.262 = 9.624 kmol = 682.3 kg
VCM            9.362 x 62.496            = 585.1 kg
HCl made 9.624 kmol, used 9.362 kmol, surplus 0.262 kmol = 9.6 kg
check: in 585.1 + 682.3 = 1267.4;  out 1000 + 213.8 + 44.0 + 9.6 = 1267.4 kg
MC selectivity 7.497 / 9.362 = 80 mol% of the DCE converted
```

The surplus comes only from the second substitution. The feeds stated in the same example (84.04 kg/h DCE,
60.5 kg/h Cl2 for 90 kg/h MC) give 1.259 and 1.265 mol per mol MC, against 1.249 and 1.284 here, so the two
agree within 2 %. The machine-read text prints the bottoms rate as "11 .3 kg"; 90/0.795 gives 113 kg/h.

## Operating data from open sources

| Item | Value | Source |
|---|---|---|
| Hydrochlorination | Below 50 °C, preferably 15-35 °C, liquid VCM and gaseous HCl near equimolar; about 2 % VCM left in the product. Example at 25 °C: 2700 g DCE per hour and litre of reaction space. Hotter operation decomposes DCE on the catalyst | [4], description and Example (1) |
| Same step, plant description | About 35 °C, ferric chloride | [6], §4.1.1 |
| Photochlorination window | From the DCE boiling point to 220 °C, preferably 140-200 °C; DCE/Cl2 2-5 mol/mol, preferably 3 | [5], description, claims 7, 9 and 10 |
| Photochlorination example | 252 kg/h DCE vapour and 60.5 kg/h Cl2; 170 °C after reactor 1, with 90 % of the chlorine reacted; quench to 90 °C; 150 °C after reactor 2 | [5], Example I |
| Conversion per pass | About one third of the DCE (84.04/252) | derived from [5] |
| Lamp power | Two 2 kW lamps for 90 kg/h MC, about 44 kWh/t, ballast losses excluded | derived from [5] |
| By-products | 17.0 and 15.5 wt% 112-TCA, 3.5 and 3.0 wt% higher chlorinated | [5], Examples I and II |
| Heat of chlorination | About 24 kcal (100 kJ) per mol Cl2, so about 0.97 GJ per t MC with the chlorine use above | [12], description; derived |
| Thermal chlorination window | 350-550 °C, preferably 400-500 °C; up to 120 psig; 0.5-5 s; Cl2/DCE 0.2-1 | [7], description |
| Thermal example | 450 °C, 50 psig, about 1 s, Cl2/DCE 0.7: 28 parts of unwanted chlorocarbons per 100 parts of MC (VDC counted as MC), 21 with 775 ppm CO2 | [7], Table I |
| VDC hydrochlorination | Below 75 °C, preferably 25-55 °C, 1-5 % catalyst. VDC converted: 44 falling to 21 % in MC as solvent, 92-98 % in 112-TCA or tetrachloroethylene | [8], description, Tables 1 and 2 |

**Sources disagree on yield.** EPA reports more than 95 % for the VCM route [6]; its reaction scheme shows ultraviolet light
while its text describes a noncatalytic step at about 400 °C. A later Dow patent says that conventional chlorination
turns more than 30 % of the converted DCE into by-products [13], and [5] gives 20 mol%. EPA does not say how
its yield is counted, so use the patent figures.

## Emissions of the product

Historical US figures, for order of magnitude only:

- 1978 totals of process, storage and fugitive losses [6, Table 4-3]: 235.5 t on 121 kt at Freeport and 289.6 t on
  73 kt at Lake Charles, or about 1.9 and 4.0 kg per t (derived).
- Emission factors for single points range from 0.5 to 9.0 kg/t for hydrochlorination plants, all rated E, EPA's
  lowest rating used there [6, Table 4-4].
- TEAP's panel cites 3.6 % of production as its most likely factor over production, supply chain **and** feedstock use, for
  modern regulated plants, and applies it to HCFC-22 [14]. It is not specific to MC and exceeds a gate-to-gate loss.

A model needs a value and an uncertainty range for each point; none of these may be used as a measured value.

## Library links (read-only)

| Entry | Link to this unit |
|---|---|
| [vcm-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vcm-1) | **Feed.** Supplies liquid VCM; 585 kg/t MC. It is balanced and returns all its cracker HCl to oxychlorination, so it has no HCl to spare without a new balance |
| [vinylidene-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vinylidene-chloride-1) | **By-product outlet**, a design brief. The 112-TCA (214 kg/t) could enter its second step, dehydrochlorination. It would also be the VDC source of route C |
| [tetrachloroethylene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tetrachloroethylene-1) | **By-product outlet**, a design brief. The tetrachloroethanes (44 kg/t), or the 112-TCA, could replace part of its EDC. Its base case leaves this feed out |
| [hydrogen-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-chloride-1) | **Possible HCl source**, not a sink. Its product is 33 wt% acid, unusable in a dry ferric chloride reactor; only its gas before absorption would do, after drying |
| [chlorine-from-hcl-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-from-hcl-1) | **HCl sink.** Irrelevant to route A's 10 kg/t, important for route D's 820 kg/t. It is sized for the HCl of `tdi-1`, and chlorinated organics in the gas would need checking against its catalyst |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | **Feed.** Chlorine, 682 kg/t MC, dry. Its oxygen content needs a limit for the photochemical step (ASSUMED) |

Count each by-product stream once: the unit that receives it defines the transfer and its credit.

## Basis for the next step and open points

- **Basis:** 1 t of MC at the storage outlet. Capacity, site and hours are **not set**. The world figure above is the
  ceiling to test any capacity against.
- **Product specification:** not found in an open source. Needed: MC content, limits for EDC, 112-TCA, water, acidity
  and iron, and the stabiliser rule of the fluorination plant.
- **Property data:** VLE for DCE/MC, MC/EDC and MC/112-TCA, HCl solubility in DCE and MC. An activity-coefficient
  model with an equation-of-state vapour is a starting suggestion (ASSUMED), to be tested against measurements.
- **Reactor data:** photochlorination kinetics and quantum yield, chlorine explosion limits with DCE vapour, catalyst life.
- **Energy:** no open steam, power or refrigeration figures were found. The recycle of about two thirds of the DCE per
  pass makes the DCE column the first duty to calculate.
- **Materials and safety:** dry chlorinated service, moisture control, iron pick-up, VCM exposure, chlorine release and
  loss of the lamps with chlorine still in the reactor all need a sourced review.

**Decision for a maintainer:** is the entry worth building? For: it closes the by-product loop of a chlorinated C2 site and
is a missing feedstock of the PVDF chain. Against: a small, controlled market, VDC as a competing feedstock, and no
consumer in the library yet.

**Next deliverable if yes:** a block flow diagram of route A with a component balance (C, H, Cl closed) and an explicit
emission stream. Not a balanced PFD, inventory or 3D work.

## Sources

All read 2026-12-27. Patents were read as machine-read Google Patents text; check digits against the scan before
design use. Facts are restated in our own form; no table, figure or text is reproduced, and no patent clearance is implied.

1. Montreal Protocol, [Article 2E](https://ozone.unep.org/treaties/montreal-protocol/articles/article-2e-111-trichloroethane-methyl-chloroform)
   and [Article 1](https://ozone.unep.org/treaties/montreal-protocol/articles/article-1-definitions). Read in full.
2. UNEP TEAP, [2026 Progress Report, Volume 1](https://ozone.unep.org/system/files/documents/TEAP-May2026-Progress-Report-vol1.pdf),
   §5.2.1, Table 5.1 (p. 55). That section read.
3. UNEP TEAP, [2022 Progress Report, Volume 1](https://ozone.unep.org/system/files/documents/TEAP-Progress-report-may2022.pdf),
   feedstock table, pp. 56-57. Those pages read.
4. [US 3 707 574](https://patents.google.com/patent/US3707574A/en) (Dynamit Nobel, 1972), DCE from VCM. Read in full.
5. [US 3 745 103](https://patents.google.com/patent/US3745103A/en) (Dynamit Nobel, 1973), photochlorination in series
   reactors. Read in full, without the drawing.
6. US EPA, [Locating and Estimating Air Emissions from Sources of Methyl Chloroform](https://www.epa.gov/sites/default/files/2020-11/documents/methyl_chloroform.pdf),
   EPA-454/R-93-045 (1994). §3.3 in part, §§4.1-4.2.2 (pp. 4-4 to 4-15) and the stabiliser passage read.
7. [US 4 192 823](https://patents.google.com/patent/US4192823A/en) (PPG, 1980), thermal chlorination with CO2.
   Description, examples and Table I read.
8. [US 3 981 939](https://patents.google.com/patent/US3981939A/en) (FMC, 1976), VDC hydrochlorination. Read in full.
9. [US 3 706 816](https://patents.google.com/patent/US3706816A/en) (ICI, 1972), ethylene-based route. Read in full.
10. [US 2 725 412](https://patents.google.com/patent/US2725412A/en) (Ethyl Corporation, 1955), fluid-bed chlorination of DCE.
    Description and Examples I-IV read.
11. [US 4 048 241](https://patents.google.com/patent/US4048241A/en) (Dow, 1977), integrated route from ethylene.
    Description read, stream tables not.
12. [US 3 357 907](https://patents.google.com/patent/US3357907A/en) (1967), photochlorination with liquid DCE
    injection. Description read; its results table is badly garbled and not used.
13. [US 4 548 686](https://patents.google.com/patent/US4548686A/en) (Dow, 1985), photochlorination with bromine.
    Background and Examples 1-3 read.
14. UNEP TEAP, [Progress Report, Volume 3, September 2026](https://ozone.unep.org/system/files/documents/TEAP-reponse-to-decision-XXXVII-2.pdf),
    §2.3.5 (report p. 14). That section read; the 2024 table it cites was not.
15. Ullmann's Encyclopedia, [Chloroethanes and Chloroethylenes](https://doi.org/10.1002/14356007.o06_o01.pub2),
    §§1.2.3, 1.4.3 and 1.4.4 as indexed by the issue. Licensed, **not read here**; no number is taken from it.
