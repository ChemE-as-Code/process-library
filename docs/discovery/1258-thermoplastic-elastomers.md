---
stage: design-brief/v1
issue: 1258
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
family_note: ''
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
# Thermoplastic elastomers: linear SBS by anionic solution polymerisation

**Unreviewed discovery brief** for
[#1258](https://github.com/ChemE-as-Code/process-library/issues/1258), under coverage tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) and parent
[#306](https://github.com/ChemE-as-Code/process-library/issues/306). Priority P3. No process ID is
reserved. Calculation maturity and review are **not assessed**.

Letters in brackets refer to the [source register](#source-register). **ASSUMED** marks a value
chosen here, **OPEN** a value without a source, and *calculated* our own arithmetic.

## Decision

**Make neat linear styrene-butadiene-styrene (SBS) block copolymer by three-stage anionic
polymerisation in cyclohexane, strip the solvent with steam, and stop at dry, stabilised crumb.**

| Family | What the plant does | Decision |
| --- | --- | --- |
| Styrenic block copolymer, SBS | Polymerises styrene and butadiene in solution | **Selected.** Both monomers are in the library, a licensor publishes consumption per tonne [A], and #1155 leaves SBS to this issue |
| Hydrogenated styrenic block copolymer (SEBS) | Adds a hydrogenation reactor and catalyst system to the SBS line [B, §8.2.3] | Later variant. It needs the SBS balance first |
| Thermoplastic polyurethane | Reacts diisocyanate, polyol and short diol in an extruder | Already covered by the [#1164 brief](1164-thermoplastic-polyurethane.md) |
| Copolyester elastomer | Melt polycondensation of an aromatic diester, butanediol and a polyether glycol | Close to [PBT, #1137](1137-polybutylene-terephthalate.md). It needs [PTMEG, #1677](1677-ptmeg.md), which is only a brief. No weighed recipe was sought here |
| Thermoplastic vulcanisate | Cures rubber while mixing it into molten polypropylene | Compounding of finished polymers, so it does not answer the polymer-production question. The rubber is [#1118](1118-ethylene-propylene-rubber.md) |

**Deployment.** SBS production by this chemistry is industrial at named sites:

- Dynasol, Gajano (Cantabria, Spain), produced SBS in 2023 [C, §§1.2, 4.2].
- Versalis states 90 kt/y for its Italian plant, on stream since 1970 [A, PDF p. 4].
- Kraton announced 24 kt/y more SBS capacity at Belpre, Ohio, by 2025 [D]. Completion was not checked.

No source ties the grade below to a particular solvent, solids content and finishing line.
Deployment of that exact combination is **unverified**.

## Product and two gates

**Functional unit: 1,000 kg of shipped neat SBS crumb at gate 1**, packaging and any dusting agent
excluded. The target is Dynasol Calprene C-501.

| Property | Value | Basis |
| --- | --- | --- |
| Architecture | Linear | [C, Table 4] |
| Styrene | 31 wt%, applied to the copolymer | [C, Table 4]. The basis (copolymer or shipped product) is not stated, so ours is ASSUMED |
| Toluene solution viscosity | 13 cSt at 5.23% and 25 °C | [C, Table 4] |
| Blocks | Equal polystyrene ends, 15.5–69–15.5 wt% | ASSUMED, symmetric |
| Molar mass | 100 kg/mol, no diblock | ASSUMED, at the low end of the 100–300 kg/mol typical of the class [E]. Grade value OPEN |
| Residual cyclohexane | 1 kg/t | ASSUMED. Measured value OPEN |
| Moisture | 1 kg/t | ASSUMED. With the solvent this is 0.2%, inside the <1% volatiles after drying in [B, §8.2.5.3] |
| Antioxidant | 5 kg/t, phenolic or phosphite | Amount ASSUMED, type from [B, Table 8.3] |

| Gate | Product | Treatment here |
| --- | --- | --- |
| **1. Neat polymer** | Stabilised crumb, or pellets from a devolatilising extruder | **Reference case ends here** |
| **2. Compound** | Neat SBS mixed with polystyrene, mineral filler and paraffinic or naphthenic oil in a single- or twin-screw extruder [B, §8.1.3] | Outside. Needs its own recipe, power and functional unit |

The stabiliser is inside gate 1 because it goes into the polymer solution before stripping
[A, PDF p. 8]. Oil can also be added there. Such oil-extended SBS is a **separate variant**, not a
gate 2 compound and not this case. Per tonne it contains less polymer, so its consumption figures
cannot be mixed with those below.

**Outside gate 1:** monomer, solvent and initiator manufacture, steam raising, wastewater treatment
and off-gas oxidation. **Scale:** 30,000 t/a, the typical line in [B, Table 8.3] and the largest
single finishing line in [A, PDF p. 4]. At an ASSUMED 8,000 h/a this is 3.75 t/h (*calculated*).

## Process

1. **Purify.** Remove water, oxygen, inhibitor and polar compounds from monomers and solvent by
   distillation or on alumina or molecular sieve [B, §8.2.1]. Keep feeds under dry nitrogen [A, PDF p. 8].
2. **First styrene block.** Charge cyclohexane, styrene and butyllithium. [B, Table 8.3] names both
   the n- and s-butyl forms. This brief takes no position, because their mass is the same.
   `C4H9Li + m C8H8 → C4H9(C8H8)mLi`
3. **Butadiene block.** Add butadiene to the living chains. `PS-Li + p C4H6 → PS-PB-Li`
4. **Second styrene block.** Add the rest of the styrene. `PS-PB-Li + m C8H8 → PS-PB-PS-Li`
5. **Terminate.** Water is used here (ASSUMED). Alcohols, phenols and fatty acids are alternatives
   [B, Table 8.3]. `P-Li + H2O → P-H + LiOH`
6. **Blend and flash.** Hold in a blend tank, add antioxidant, and flash part of the solvent with the
   unreacted monomer to the wet-solvent tank [A, PDF p. 8].
7. **Steam strip.** Two or three stirred strippers in series form the crumb. The first leaves less
   than 10 wt% solvent and the second typically 0.3–0.5 wt% [B, §8.2.5.1]. Condense, decant, return
   the water and purify the solvent.
8. **Finish.** Screen off water, dry in two mechanical extruders in series, cool with air and bag
   [A, PDF p. 8].

**Coupling variant.** Two-stage plants make living diblock and join it with a difunctional agent,
or with a four-armed halosilane for radial grades [A, PDF pp. 4, 8]. The reference case therefore uses
**zero coupling agent**. For the same final molar mass, a linear coupled product needs two living
chains per molecule, so twice the initiator (*calculated*). Any uncoupled diblock must be declared.

**Conditions.** The reported polymerisation window for these plants is 30–120 °C and up to 5 bar, with batch
or continuous stirred reactors of 10–50 m³ [B, Table 8.3]. The producers' institute puts the practical
ceiling near 80 °C, above which living chains die [E]. Use 50–80 °C (ASSUMED) until a grade recipe is
found. Stage times are **OPEN**.

## Mass balance per functional unit

**Closure basis.** Steady operation, kg per 1,000 kg shipped. The stripping water loop, live steam,
nitrogen and dispersing agent are left out, except for the moisture shipped and the termination water.
Monomers are taken as pure. Impurities that consume initiator are neglected, so initiator is a
minimum. Displayed values are rounded.

Shipped copolymer is 1,000 − 5 − 1 − 1 = 993 kg. Add 3.5 kg waste crumb, the midpoint of the
1.2–5.8 kg/t range in [B, Table 8.4], ASSUMED to have the same composition and to leave before
antioxidant is counted. Copolymer made is 996.5 kg, or 9.965 mol at 100 kg/mol. Its butyl and hydrogen
end groups weigh 0.579 kg, so bound monomer is 995.921 kg.

Net monomer purchase is 1,005 kg per tonne of non-oil-extended SBS [A, PDF p. 6]. Pass conversion is
99% (ASSUMED, the top of the 95–99% range in [B, Table 8.3]). Everything else is *calculated*.

| Monomer | Purchased | Reactor feed | Bound | Unreacted | Returned | Lost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Styrene | 311.550 | 311.854 | 308.735 | 3.119 | 0.304 | 2.815 |
| Butadiene | 693.450 | 694.127 | 687.185 | 6.941 | 0.677 | 6.265 |
| **Total** | **1,005.000** | **1,005.981** | **995.921** | **10.060** | **0.981** | **9.079** |

Reactor feed is purchase plus return, and purchase is bound plus lost. Losses are split like the feed
(ASSUMED). Each styrene block takes 154.368 kg. Bound styrene is 308.735 / 995.921 = 31.0%, which
matches the grade.

The purchase figure also tests the conversion. At 95%, 52.4 kg would leave unreacted and 83% of it
would have to be recovered to stay within 1,005 kg. At 99%, only about 10% needs recovery.

| Overall balance | In | Out |
| --- | ---: | ---: |
| Monomers | 1,005.000 | |
| Butyllithium, 100% active basis | 0.638 | |
| Coupling agent | 0 | |
| Termination water | 0.180 | |
| Antioxidant | 5.000 | |
| Cyclohexane make-up, including the initiator's carrier | 6.000 | |
| Moisture picked up from the water loop | 1.000 | |
| Shipped SBS | | 1,000.000 |
| Waste crumb | | 3.500 |
| Monomer to vent treatment or purge | | 9.079 |
| Cyclohexane to dryer exhaust, 3, and other losses, 2 | | 5.000 |
| LiOH, ASSUMED to leave with wastewater | | 0.239 |
| **Total** | **1,017.818** | **1,017.818** |

**Solvent loop.** At an ASSUMED 20 wt% polymer, copolymer / (copolymer + solvent), the reactor holds
996.5 × (1/0.20 − 1) = **3,986 kg cyclohexane**. This lies inside the 15–30% range of [B, §8.2.5].
About 4 kg/t enters finishing at 0.4 wt% on crumb, the middle of the range after the second stripper.
We ASSUME 1 kg stays in the product, 3 kg goes to dryer exhaust and 2 kg is lost elsewhere. Make-up is
therefore 6 kg, 0.15% of circulation, and 3,980 kg returns. A measured make-up is **OPEN**.

As a check, EU solution rubber plants report 0.31–30.3 kg total VOC per tonne [B, Table 8.4]. The
5 kg of cyclohexane here is an outlet before any abatement, not an emission factor. In the US, solution SBR is
limited to 10 kg residual organic HAP per Mg crumb for existing and 6 kg for new sources
[F, §63.494(a)(2)]. We do not claim that this limit applies to SBS or to cyclohexane.

## Energy

| Per tonne | Licensor, SBS [A, PDF p. 6] | 16 EU solution rubber plants [B, Table 8.4] |
| --- | --- | --- |
| Steam | 5.5 t at 10 and 6 barg | 9.0–21.6 GJ |
| Electricity | 0.56 MWh = 2.02 GJ | 1.3–2.7 GJ |

At the library's convention of 2.7176 MJ/kg for 11 bar(a) steam (`lci/open/steam.yaml`), 5.5 t is
**14.9 GJ** (*calculated*). Applying it to the 6 barg part is an approximation, since the split is
OPEN. The two sources agree. The licensor's figure is a sales value, not a metered plant result, and
it does not say which solvent it refers to. Cyclopentane can cut steam by up to 30% compared with
cyclohexane [A, PDF p. 10].

**Reaction heat.** With heats of polymerisation of 1.28 MJ/kg for butadiene and 0.645 MJ/kg for
styrene [G], release is 687.185 × 1.28 + 308.735 × 0.645 = **1,079 MJ/t**. Homopolymer values are used
for the blocks. Spread over 4,993 kg of reactor contents at 1.853 kJ/(kg K), the value for liquid
cyclohexane [H] (ASSUMED for the whole mixture), the adiabatic rise is about **117 K**. A 50 °C start
would pass the 80 °C ceiling, so this case needs cooling, for example by refluxing solvent.

### Sensitivity: polymer solids

The heat of vaporisation of cyclohexane is 0.36 MJ/kg [G]. The last column divides by an ASSUMED
2.0 MJ/kg of condensing steam. All values are *calculated*.

| Polymer solids | Cyclohexane, kg/t | Heat to evaporate once, MJ/t | Steam equivalent, kg/t | Adiabatic rise, K |
| ---: | ---: | ---: | ---: | ---: |
| 15% | 5,646.8 | 2,033 | 1,016 | 87 |
| **20%** | **3,986.0** | **1,435** | **717** | **117** |
| 25% | 2,989.5 | 1,076 | 538 | 146 |
| 30% | 2,325.2 | 837 | 419 | 175 |

Going from 20% to 15% solids adds 598 MJ/t. Going to 25% saves 359 MJ/t but makes cooling and
viscosity harder. Evaporating the solvent once explains only 0.7 t of the 5.5 t steam. Solvent
distillation, water carried overhead, heating the slurry water and drying must account for much of the
rest. That split is **OPEN**, and the solids content alone cannot predict plant steam use.

## Check against the library screening record

`thermoplastic-elastomer-sbs` in `lci/open/polymers.yaml` is not changed here.

| Its assumption | Evidence here | Reading |
| --- | --- | --- |
| 30% styrene, 70% butadiene | 31% for the grade. The average Dynasol product has 28% styrene, 67% butadiene and 5% additives [C, Table 3], or 29.5 / 70.5 on monomers (*calculated*) | **Supported** |
| 1.02 kg monomer per kg, 2% loss | 1.005 kg [A] | **High** by about 0.015 kg/kg |
| 5.5 MJ steam per kg, from emulsion rubber | 9.0–21.6 MJ/kg [B], about 14.9 MJ/kg from [A] | **Contradicted.** Below the solution-plant minimum and about 2.7 times lower than [A] |
| 0.417 kWh electricity per kg | 0.56 kWh/kg [A], 0.36–0.75 kWh/kg [B] | Inside the range, but about 26% below [A] |
| No solvent make-up | 0.006 kg/kg, ASSUMED | **Small by mass**, though it matters for VOC |
| No additives | 5% on average [C], 0.5% ASSUMED here | Incomplete. The 5% may include oil or other modifiers, which [C] does not specify |

The steam stand-in is the point to correct first. The same BREF reports solution rubber separately in
Table 8.4, so a better source is available without a new reference.

## Hazards

- **Butyllithium** solutions ignite spontaneously in air [I]. Keep them under inert gas and away from
  water, and size the reactor kill system for loss of cooling. Plants often fit one that injects a
  polar compound to stop a runaway [B, §8.2.2].
- **Butadiene** can form peroxides with air that decompose explosively [G]. **Popcorn polymer** grows in
  dead legs in high-purity butadiene service. After the 2019 TPC Port Neches explosions, the US Chemical
  Safety Board called for identifying and controlling such dead legs [J]. Purification removes the
  inhibitor, so hold-up downstream of it must be small.
- **Cyclohexane** has a flash point of −4 °F (−20 °C) and flammable limits of 1.33–8.35 vol% [G]. The
  main places to control are the strippers, crumb tank and dryer exhaust. Dryer exhaust may need
  oxidation [A, PDF p. 4].
- **Styrene** can self-polymerise when heated and rupture its container [G].

## Library links

| Entry | Relation |
| --- | --- |
| `styrene-1`, `butadiene-1` | Monomer supply. Polymerisation-grade purity still has to be checked |
| `butadiene-dehydrogenation-1` | Alternative butadiene source |
| `cyclohexane-1` | Solvent make-up |
| `polybutadiene-1` | Closest flowsheet: solution polymerisation, stripping, drying and solvent recovery. Its neodymium catalyst, hexane and 4.0 g/kg make-up do not transfer |
| [#1155 SBR](1155-styrene-butadiene-rubber.md) | Emulsion rubber. No solvent loop |
| [#1644 organolithium](1644-organolithium-reagents.md) | Initiator supply, brief only |
| [#968 adhesive](968-pressure-sensitive-adhesive.md) | Uses SBS in a hot melt, which is a gate 2 product |
| `polypropylene-1` | Not used. It would feed a thermoplastic vulcanisate |

## Data needed before a folder is started

1. A weighed recipe for one linear grade of about 31% styrene: solids, initiator, temperatures and
   stage times, conversion.
2. Molar mass, diblock content, residual solvent, moisture and antioxidant of that grade.
3. Metered solvent make-up, and the split between product, dryer exhaust, wastewater and fugitives.
4. Steam split between stripping, solvent distillation and drying, with the solvent named.
5. Fate of the 9.1 kg/t lost monomer and of lithium.
6. Dispersing agent, dusting agent and stripper water use. Reported process water spans 0.05–7.0 m³/t
   [B, Table 8.4].
7. Metered power for the drying extruders.

## Source register

No tables, figures or passages are reproduced. Only single facts are used, restated in our own words.
Unless stated otherwise, no open licence is assumed. All sources were read on 2026-12-30.

| Key | Source and location used | Read status and reuse |
| --- | --- | --- |
| A | Versalis, [SBS proprietary process technology](https://versalis.eni.com/assets/documents/versalis/it/documentazione/licensing/2024/SBS_20x29.pdf), 02-2024. PDF p. 4 (plants, line size, emissions), p. 6 (consumption), p. 8 (process), p. 10 (solvent) | Text read. Company copyright, facts only. Licensor marketing |
| B | European Commission, [Production of Polymers BREF](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf), October 2006. Chapter 8, printed pp. 130–136, Tables 8.3 and 8.4 | Chapter read. Reuse with acknowledgement under Decision 2011/833/EU, third-party parts excepted |
| C | Dynasol Elastómeros, [Environmental Product Declaration for SBS](https://www.aenor.com/documents/d/guest/GlobalEPD%20EN%2015804-105%20DYNASOL%20SBS%20%20EN%20v1), GlobalEPD EN15804-105, 2024-11-15. §§1.2 and 4.2, Tables 3 and 4 | Read. Owner's copyright, facts only. Its impact results rest on ecoinvent and are **not used** |
| D | Kraton, [Belpre SBS expansion](https://kraton.com/newsroom/kraton-announces-sbs-capacity-expansion-at-belpre-facility-by-2024/), 29 March 2023 | Read. Company copyright, facts only |
| E | International Institute of Synthetic Rubber Producers, [Styrenic block copolymers](https://iisrp.com/rubber/page/13), chemistry and manufacturing section | Read. Copyright, facts only |
| F | US [40 CFR 63.494](https://www.law.cornell.edu/cfr/text/40/63.494), paragraph (a)(2) | Read on the Cornell site. US federal regulation |
| G | NOAA CAMEO, CHRIS sheets for [cyclohexane](https://cameochemicals.noaa.gov/chris/CHX.pdf) (§§4.1, 4.2, 9.12), [butadiene](https://cameochemicals.noaa.gov/chris/BDI.pdf) (§§5.3, 9.16) and [styrene](https://cameochemicals.noaa.gov/chris/STY.pdf) (§§5.5, 9.16) | Read. US federal publications, facts only |
| H | NIST Chemistry WebBook, [cyclohexane, condensed phase](https://webbook.nist.gov/cgi/cbook.cgi?ID=C110827&Mask=2). 155.96 J/(mol K) at 298.15 K, divided by 84.16 g/mol | Read. Single value, facts only |
| I | Gelest, [safety data sheet, n-butyllithium 2.5 M in hexane](https://www.gelest.com/wp-content/uploads/OMLI012_n-BUTYLLITHIUM-2.5M-in-hexane_GHS-US_English-US.pdf), hazard statements and fire-fighting section | Read. Company copyright, facts only |
| J | US Chemical Safety Board, [TPC Port Neches explosions and fire](https://www.csb.gov/tpc-port-neches-explosions-and-fire/), recommendations | Web page read, full report not opened. US federal publication |

**Not reached, OPEN.** USPTO PDF downloads answered with a rate limit (429) and Google Patents pages
with 503. FreePatentsOnline returned 403, and its robots file excludes crawlers. None was
retried. The patents wanted were US 5,750,623, US 8,653,189, US 6,403,761, US 4,588,782,
US 4,406,750 and US 3,880,954, so **no patent recipe supports this brief**. The Kraton FY2006 annual
report at the SEC (403) and the Knowde and GlobalSpec data sheets were also unavailable.
Encyclopedia titles come from the issue, and no encyclopedia content is used.
