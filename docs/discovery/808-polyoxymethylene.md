# Polyoxymethylene: trioxane copolymer to stabilised pellets

[Issue #808](https://github.com/ChemE-as-Code/process-library/issues/808) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model the acetal copolymer.** Polymerise trioxane with 1,3-dioxolane in bulk, stop
the reaction without washing, remove the unstable chain ends in a vented extruder, add stabilisers and
pelletise. One tonne of resin then needs about 982 kg trioxane and 39 kg dioxolane. About 20 kg of
formaldehyde goes back to the trioxane plant.

The balance rests on one patent run at 200 kg/h. The formaldehyde released from chain ends is our
assumption, and it is the number to replace first.

**ASSUMED** marks our own choices, *Calculated* marks arithmetic on this page, and **OPEN** marks what
we could not source. Numbers in brackets point to the [sources](#sources).

## Copolymer or homopolymer

| | **Copolymer: selected** | Homopolymer: variant |
|---|---|---|
| Feed | Trioxane and a few percent of a cyclic comonomer | Purified, anhydrous formaldehyde |
| Polymerisation | Cationic, in bulk, about 10 min [1] | Formaldehyde fed to an agitated slurry in a hydrocarbon such as heptane [6] |
| Making the chain ends stable | Unstable ends are broken off until a comonomer unit stops the loss | Hydroxyl ends are capped with acetic anhydride, conventionally in large excess [6] |
| Extra loops | Monomer vapour recycle | Hydrocarbon solvent, anhydride and acetic acid recovery |
| Library link | `trioxane-1` makes the monomer | `formaldehyde-1` makes 50 wt% formalin, so a dehydration and purification section is missing |

The copolymer comes first because its main monomer has a library entry, it needs no solvent slurry, and an open
source gives a continuous run with its yield and stabiliser recipe [1]. The homopolymer stays as a
variant. It needs its own balance for formaldehyde purification, solvent and anhydride recovery.

**Commercial case.** Celanese moved its plant to Industriepark Höchst in Frankfurt. The park operator
gives a capacity of about 140 kt/a [7]. The page does not state the route, conversion or balances, so
it supports the product's relevance and nothing in the calculation.

## Product, basis and boundary

| Item | Basis | Status |
|---|---|---|
| Product | Natural, unfilled, general-purpose injection-moulding copolymer pellets | Defined |
| Reference grade | Melt flow about 9 g/10 min. Hostaform C 9021 is a basic commercial grade at this level [8]; the pellets in [1, Example 16] had a melt index of 9.5 | Class only; no producer recipe is claimed |
| Functional unit | **1 t of stabilised, pelletised resin**, additives included | Defined |
| Inside | Monomer dosing, polymerisation, deactivation, end-group removal, devolatilisation, trioxane and dioxolane recycle, formaldehyde absorption, vent treatment, stabiliser addition, extrusion and pelletising | Defined |
| Outside | Trioxane, dioxolane, initiator and additive manufacture; bagging; coloured, filled, impact-modified and low-emission grades | Defined |
| Scale | 1 t/h, 8000 h/a | **ASSUMED**, to fit the 1 t/h of `trioxane-1` |

**Hand-overs to the library** (neither folder is changed here):

- [`trioxane-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/trioxane-1/DESIGN.md)
  delivers molten trioxane at 348 K and stops before polymerisation (D-001). It receives the
  recovered aqueous formaldehyde. Its polymer grade is a target, not a result.
- [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formaldehyde-1/process.yaml)
  delivers 50 wt% formalin to `trioxane-1`. It has no direct stream into this process.
- **1,3-Dioxolane is bought in.** The library has no producer. The usual chemistry is
  HCHO + HOCH₂CH₂OH → C₃H₆O₂ + H₂O, so the 39.3 kg used here would take at least 15.9 kg formaldehyde and
  32.9 kg ethylene glycol (*Calculated*, 100 % yield).

**Feed purity matters.** Water, methanol and formic acid create unstable chain ends. Source [2] asks for
at most 20 ppm of them together, expressed as water, in the mixed monomers. `trioxane-1` has not
shown that it can reach this. Its extraction solvent, benzene, also needs a limit.

## Process steps

1. **Dose.** Mix molten trioxane with 4 wt% dioxolane, a chain regulator (methylal) and a hindered
   phenol [1, Examples 10–15].
2. **Polymerise.** Feed boron trifluoride diethyl etherate, 0.043 mmol per mol trioxane, to two twin-shaft
   reactors in series with 85 °C jackets. After about 10 min the yield is 95.6–98.0 % [1, Examples 10–15,
   Table 4]. The product leaves as a solid.
3. **Deactivate.** Mix in a terminator at twice the molar amount of initiator. The reference uses
   triphenylphosphine [1, Example 12]. There is no wash, so there is no dilute monomer liquor to distil.
4. **Remove unstable ends and volatiles.** Melt the polymer in a vented twin-screw extruder at 200 °C, then
   hold it in a surface-renewal mixer at 220 °C. Both run at 160 mmHg (21 kPa), with 25 min total residence
   time [1, Example 16]. Chains ending in –OCH₂OH lose formaldehyde until they reach a stable unit.
5. **Recover the vapour.** Condense trioxane and dioxolane and return them to the reactor. Absorb the
   formaldehyde in water and return it to `trioxane-1`. Source [4] describes this split: condensate to the
   reactor, formaldehyde-rich gas to the monomer plant.
6. **Stabilise and pelletise.** Reference [1] adds the stabilisers before step 4. Extrude, cut, cool and
   dry the pellets.

**Main process alternative.** Polymerisation can also run in the melt, at 135–300 °C. The mixture then holds
20–40 wt% volatiles [3, section III-1], and in one example about 22 % of the trioxane feed returns to the
monomer plant [4, Example]. That route avoids handling a solid but moves far more monomer around.

## Screening balance per tonne of resin

### Inputs

| Quantity | Value | Source or status |
|---|---:|---|
| Dioxolane to trioxane in the reactor feed | 0.040 kg/kg | [1, Examples 10–15]: 8 and 200 kg/h |
| Yield of polymer on monomers, per pass | 97.1 % | [1, Table 4, Example 12] |
| Same conversion for both monomers | 97.1 % | **ASSUMED** |
| Methylal | 1 mmol per mol trioxane | [2, Example 1]; transfer to this recipe **ASSUMED**, since [1] gives no amount |
| Initiator, terminator, reaction phenol | 0.0668 % of trioxane together | *Calculated* from [1, Example 12] |
| Stabilisers | 0.455 kg per 100 kg crude polymer | [1, Example 16] |
| Methylal, initiator, terminator and additives stay in the resin | 100 % | **ASSUMED** |
| Polymer lost as formaldehyde from unstable ends | 2.0 % | **ASSUMED**, see below |
| Trioxane and dioxolane vapour returned to the reactor | 95 % | **ASSUMED**; the rest goes to the absorber |
| Absorber capture of all organics | 98 % | **ASSUMED** |
| Absorber liquor | 30 wt% formaldehyde, solute basis formaldehyde and water only | **ASSUMED** |
| Destruction in the vent oxidiser | 99 % | **ASSUMED** |
| Off-spec pellets and purgings | 0.5 % of pellets made | **ASSUMED** |

**Why 2 % end-group loss.** No open source gives the loss for this recipe. Two sources bound it:

- Up to 10 wt% of unstable material for the melt route [3, section III-1].
- About 3.9 % for a powder with 34 % unconverted monomer (*Calculated* from [5, Comparative Example 1]).
  The vapour held about 8 % formaldehyde and 2.5 % volatiles stayed in the powder, so
  0.08 × (100 − 66/0.975) = 2.6 kg formaldehyde per 66 kg polymer. Some of it may come from the
  reactor, not from chain ends.

### Arithmetic

Let T be the trioxane fed to the reactor, recycle included. Molar masses in g/mol: trioxane 90.078,
dioxolane 74.079, formaldehyde 30.026, methylal 76.095.

- Monomers: 1.040 T. Crude polymer: 0.971 × 1.040 T = 1.009840 T.
- Formaldehyde from chain ends: 0.02 × 1.009840 T = 0.020197 T.
- Methylal: 0.001 × 76.095 / 90.078 = 0.000845 T. Initiator, terminator and phenol: 0.000668 T.
- Stabilisers: 0.00455 × 1.009840 T = 0.004595 T.
- Pellets made: (1.009840 − 0.020197 + 0.000845 + 0.000668 + 0.004595) T = 0.995751 T.
- Good pellets: 0.995 × 0.995751 T = 1000 kg, so **T = 1009.31 kg**.

| Reactor and devolatiliser | Trioxane, kg | Dioxolane, kg |
|---|---:|---:|
| Fed to the reactor | 1009.31 | 40.37 |
| Unreacted, 2.9 % | 29.27 | 1.17 |
| Returned to the reactor, 95 % | 27.81 | 1.11 |
| **Fresh demand** | **981.51** | **39.26** |

Crude polymer is 1019.25 kg and releases 20.38 kg formaldehyde.

### Boundary balance

| In | kg | Out | kg |
|---|---:|---|---:|
| Fresh trioxane | 981.51 | Stabilised resin | 1000.00 |
| Fresh 1,3-dioxolane | 39.26 | Off-spec pellets | 5.03 |
| Methylal | 0.85 | Formaldehyde to `trioxane-1` | 19.98 |
| Initiator, terminator, reaction phenol | 0.67 | Trioxane in the same liquor | 1.43 |
| Stabilisers | 4.64 | Dioxolane in the same liquor | 0.06 |
| Absorber water | 46.61 | Water in the same liquor | 46.61 |
| Oxygen used in the oxidiser | 0.46 | Carbon dioxide from the oxidiser | 0.64 |
| | | Water from the oxidiser | 0.26 |
| | | Unburnt organics, mostly formaldehyde | 0.004 |
| **Total** | **1074.00** | **Total** | **1074.01** |

The gap is 0.01 kg, or **0.001 %**, from rounding.

### Monomer check

| Fate of the 1020.77 kg fresh monomer | kg |
|---|---:|
| Polymer in resin and off-spec pellets: 1019.25 − 20.38 | 998.86 |
| Returned to `trioxane-1`: 19.98 + 1.43 + 0.06 | 21.47 |
| Sent to the oxidiser | 0.44 |
| **Sum** | **1020.77** |

Closure shows the arithmetic is consistent. It does not validate the assumed splits.

**Composition.** The feed holds 4.86 mol dioxolane per 100 mol trioxane. Each trioxane gives three –CH₂O–
units and each dioxolane one –CH₂O– and one –CH₂CH₂O–, so 1.57 mol% of the units formed carry the
stable C–C bond (*Calculated*, equal conversion).

### Sensitivity

One input is changed at a time.

| Case | Fresh trioxane, kg | Monomer recycle, kg | Formaldehyde returned, kg | Formaldehyde in vapour, wt% |
|---|---:|---:|---:|---:|
| **Reference** | **982** | **29** | **20** | **40** |
| Yield 87 %, as [2, Example 1] | 987 | 145 | 20 | 12 |
| Yield 66 %, crude as in [5] | 1005 | 499 | 20 | 4 |
| End-group loss 1 % | 972 | 29 | 10 | 25 |
| End-group loss 5 % | 1012 | 30 | 52 | 63 |
| End-group loss 10 % | 1068 | 32 | 109 | 77 |
| Monomer return 80 % | 986 | 24 | 20 | 40 |
| Off-spec 2 % | 997 | 29 | 20 | 40 |

- **End-group loss sets the fresh trioxane demand.** Yield mainly sets the size of the recycle.
- **High yield makes the vapour richer in formaldehyde.** The reference reaches 40 wt%. The direct condensation
  in [5] is described for vapours with 0.1–15 wt%. Above that, solid polymer may foul the condenser, so
  the 95 % monomer return needs a phase-equilibrium check.

## Formaldehyde: recovery and emissions

- **To the vent oxidiser:** 0.41 kg/t. **After it:** 0.004 kg/t. Both follow from assumed splits.
- **Not counted:** leaks, tank breathing, the pelletiser hood, dryer air and sampling. These could exceed
  the oxidiser stack.
- **EU limit:** 1–5 mg/Nm³ for channelled formaldehyde, except minor flows below about 1 g/h [9, BAT 11].
  At 5 mg/Nm³, the calculated 0.004 kg/t needs a stack flow of at least 815 Nm³/t. The real flow is **OPEN**.
- **US rule:** acetal resins have their own section [10, Table 1]. A continuous back-end process vent with a
  total resource effectiveness (TRE) index below 1.0 has three compliance options:
    - send the vent to a flare that meets subpart SS;
    - use other subpart SS controls to cut **total organic HAP** by 98 wt%, or to bring **total organic
      compounds (TOC)** down to 20 ppmv, whichever is less stringent;
    - reach and keep a TRE index above 1.0.

    From 1.0 to 4.0, the table asks for monitoring and records of equipment operating parameters. The TRE of
    this vent is **OPEN**.

- **In the product:** pellets from [1, Example 16] gave off 3.1 µg/g in a moulded-plate test. That is a
  test result, not a use-phase emission factor.
- **Hazard:** formaldehyde is a confirmed human carcinogen and explosive at 7–73 vol% in air [11]. Unstable
  resin held hot can depolymerise and build pressure. Melt hold-up, blocked vents and dust need their own study.

**Credit for returned formaldehyde.** At 50 wt%, 19.98 kg formaldehyde equals 40 kg formalin. `trioxane-1` uses
2.040 t formalin per tonne trioxane, so gross demand is 2002 kg and net demand about 1962 kg per tonne resin.
Do not count the return both here and in `trioxane-1`. Dioxolane in that liquor has no outlet there yet.

## Stabilisers and minor inputs

| Input | kg/t resin | Basis |
|---|---:|---|
| Hindered phenol (CAS 36443-68-2), compounding | 3.06 | [1, Example 16] |
| Same phenol, in the reactor | 0.35 | [1, Example 12] |
| Melamine | 1.02 | [1, Example 16] |
| Magnesium hydroxide | 0.51 | [1, Example 16] |
| Calcium stearate | 0.05 | [1, Example 16] |
| Triphenylphosphine | 0.25 | *Calculated* from [1, Example 12] |
| Boron trifluoride diethyl etherate | 0.07 | *Calculated* from [1, Example 12] |

This is one patent recipe, not a commercial package. For the inventory:

- **The antioxidant and melamine need producers or proxies.** They are small by mass but
  may matter more by impact.
- **Benzene is not in the balance.** The patent doses initiator, methylal and terminator in benzene: at most 1 % of
  trioxane for the first two, or 10 kg/t. Recovery and loss are **OPEN**. Replace it: source
  [12] reports boron trifluoride dosed in dioxolane.
- **Aqueous amine is the alternative for step 4.** Source [2, Example 1] adds 1 part triethylamine and 2 parts water
  per 100 parts polymer, roughly 10 and 20 kg/t. This would add an amine to the liquor sent to `trioxane-1`.

## Energy

No open measured energy use for this section was found, so none is given as a result.

- **Upstream dominates.** `trioxane-1` D-003 screens 17.54 GJ steam heat per tonne trioxane, or **17.2 GJ per
  tonne resin** (*Calculated*).
- **The library's screening record differs.** `polyoxymethylene` in
  [`lci/open/polymers.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml)
  assumes 8 GJ/t heat for the whole chain after formalin, and 0.3 kWh/kg electricity.
  The heat is less than half the figure above. Settle this before replacing the record. Its 2.1 kg formalin
  per kg resin agrees with the 2.00 kg here within 5 %.
- **To calculate next:** reaction heat and jacket duty, melting and heating to 220 °C, shaft power, vacuum,
  condenser and chilled-water duty, pellet drying.

## Still needed for a Tier 1 entry

1. **End-group loss** measured for this recipe, with the split between reactor and extruder formaldehyde.
2. **Monomer specification** agreed with `trioxane-1`: water, methanol, formic acid, benzene.
3. **Vapour recovery design:** trioxane, formaldehyde and water equilibrium, solid-deposit limits and a purge for
   dioxolane and light ends.
4. **Dioxolane conversion** measured on its own, and a dioxolane producer or proxy.
5. **Energy balance:** heat of copolymerisation, heat capacities, extruder power. Source these openly.
6. **Emissions:** vent flows, fugitives, wastewater, and the fate of off-spec resin.
7. **Benzene-free dosing** and a stabiliser recipe confirmed for the melt-flow 9 grade.
8. **Property treatment:** the polymer as a non-volatile lump with defined comonomer content and end groups.
9. **Independent check** against a plant balance. An environmental report for a 60 kt/a plant in Tangshan
   [13] looks promising, but the server did not respond.
10. **Library files:** process ID, coverage entry, chemical records, flowsheet, inventory and named review.

**Next deliverable:** a block flow diagram and stream table for the reference case, run at 1, 2 and 5 % end-group loss.

## Sources

"Read" means the cited passage was opened for this brief on 2026-12-28. Facts are restated in our own words. No
third-party text, table or drawing is reproduced.

| # | Source and passage | Access and reuse |
|---|---|---|
| 1 | [US 9 902 797 B2](https://patents.google.com/patent/US9902797B2/en), copolymer production with a hindered phenol: Examples 10–16, Table 4, yield method | Open; read as web text. No open licence; facts only |
| 2 | [US 5 837 781](https://patents.google.com/patent/US5837781A/en), thermally stable copolymer: description of end-group treatment, Example 1, Table 1 | As 1 |
| 3 | [US 10 138 321 B2](https://patents.google.com/patent/US10138321B2/en), melt polymerisation: polymerisation conditions, section III-1 | As 1 |
| 4 | [US 2008/0234459 A1](https://patents.google.com/patent/US20080234459A1/en), return of formaldehyde streams to the monomer plant: description, Example | As 1 |
| 5 | [US 7 598 339 B2](https://patents.google.com/patent/US7598339B2/en), residual monomer removal: description, Comparative Example 1, Example 5 | As 1 |
| 6 | [EP 1 765 896 A1](https://patents.google.com/patent/EP1765896A1/en), homopolymer from formaldehyde: background, Comparative Example 1 | As 1 |
| 7 | Industriepark Höchst, [Celanese success story](https://www.industriepark-hoechst.com/en/stp/investors/success-stories/celanese/) | Open; read through an automated page summary. Copyrighted, facts only |
| 8 | Celanese, [Hostaform product manual](https://s3.amazonaws.com/static.entecpolymers.com/v3/uploads/pdfs/POM-Hostaform-Product-Manual.pdf), grade naming section | Open distributor copy; excerpt read. Copyrighted, facts only |
| 9 | [Commission Implementing Decision (EU) 2022/2427](https://eur-lex.europa.eu/eli/dec_impl/2022/2427/oj), BAT 11 with its emission table and notes | Open; read in an Internet Archive copy. Facts only |
| 10 | [40 CFR 63.1103(a)](https://www.law.cornell.edu/cfr/text/40/63.1103), acetal resins, Table 1 | Open reprint; read. US regulation; official text not opened |
| 11 | ILO/WHO, [ICSC 0275 formaldehyde](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=0275&p_lang=en&p_version=2) | Open; excerpts read. Facts only |
| 12 | [US 7 906 609 B2](https://patents.google.com/patent/US7906609B2/en), background on prior initiator dosing | Open; excerpt read. Reports earlier Japanese applications that were not opened |
| 13 | [Tangshan Zhonghao, 60 kt/a polyoxymethylene, environmental report](https://xzspj.tangshan.gov.cn/uploadfile/2022/1101/20221101045801329.pdf) (in Chinese) | Public, **not read**: server timed out. No values used |
| 14 | [Ullmann's, Polyoxymethylenes](https://doi.org/10.1002/14356007.a21_591.pub2) | Licensed. Pointer from the issue only; not opened, no values used |
