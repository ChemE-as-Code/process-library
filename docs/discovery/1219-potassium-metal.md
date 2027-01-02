---
stage: design-brief/v1
issue: 1219
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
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
# Potassium metal from potassium chloride and sodium

[Issue #1219](https://github.com/ChemE-as-Code/process-library/issues/1219) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Proposed, unreviewed discovery brief · priority P3.** No process ID, tier or maturity is
assigned. The selected route is the reduction of molten potassium chloride with sodium vapour in a
packed column, with the potassium fractionated off as vapour. Numbers in square brackets refer to
the source register. Every other number is marked ASSUMED, calculated or OPEN.

## Product

The product is the **metal** (K, CAS 7440-09-7), oxidation state zero. Potassium salts (chloride,
hydroxide, carbonate and others) are different products: the chloride is the feed here. "Potash"
tonnages say nothing about the metal.

| Item | Proposed definition | Status |
| --- | --- | --- |
| Form | Cast solid ingot, filled molten and solidified under dry inert gas | ASSUMED |
| Potassium | at least 99.8 wt% | One producer's limit, stated without its paraffin [1] |
| Residual sodium | at most 0.2 wt% | Same producer's limit [1] |
| Chloride and sulfate | at most 0.02 wt% | Same producer's limit [1] |
| Oxygen, calcium, other metals | no limit found | OPEN |
| Packing | Airtight steel drum under nitrogen or argon, no oil; drum size OPEN | ASSUMED; airtight, unbreakable packing is advised [2] |
| Transport | UN 2257, class 4.3, packing group I | [2] |

The specification comes from a plant using another route (potassium fluoride and calcium carbide),
so it shows what is sold, not what the sodium route reaches. One patent says potassium from the
sodium route, first made as alloy and then distilled [3, col. 1, l. 31–32], holds about 1 % sodium
and needs a further rectification [3, col. 1, l. 37–39]. The sodium limit therefore sets the
fractionation duty.

**Variant: sodium-potassium alloy (NaK).** The same column can deliver mixed vapour, condensed as
alloy [4, col. 3, l. 8–15]. NaK with 46 to 89 wt% K is liquid at or below room temperature, and the
eutectic (77.8 wt% K) melts at −12.6 °C [5, pp. 12–13]. It is a pumped liquid with a different
composition, packing and use (heat transfer), so it needs its own functional unit and outlet. It
is not counted as potassium here.

## Route comparison

| Route | Conditions | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| Molten KCl and sodium vapour, column with fractionation | Atmospheric pressure; KCl fed at about 843 °C, mid-column 857–863 °C, slag reboiler at least 882 °C [4, col. 3, l. 23–25 and 60–65] | About 200 t/a of metal made this way [6, 2011]; the article gives no site or basis. Main industrial route according to [3, col. 1, l. 29–31]. Single-plant capacity OPEN | **Selected** |
| Electrolysis of molten KOH | Conditions OPEN | Used industrially in the 1920s, displaced by the thermal route in the 1950s [7]. Capacity, voltage and current efficiency OPEN | Not selected: superseded, no cell data found |
| KF with calcium carbide | 2 KF + CaC₂ → 2 K + CaF₂ + 2 C [7]; solid residue that is hard to discharge, no continuous operation [8, description] | Baroda, India: 30 t/a in 1975, 52 t/a from 1987 [9]; potassium still made there according to the 2019 regulator report [10] | Not selected: costly fluoride, batch solids handling [8] |
| K₂SO₄ with iron and lime | 950–1300 °C at 0.01–1 mmHg; yields 86 % and 84 % [8, Examples 1 and 2] | Batches of 610 g K₂SO₄ [8] | Not selected: small scale only |
| KOH with magnesium, no solvent | 280–450 °C, then vacuum distillation [11, abstract and claims] | Example with 589 kg of 95 % KOH in a 3 m³ vessel [11, Example 1]. Commercial use OPEN | Fallback: exothermic, but consumes magnesium and evolves hydrogen |

Reasons for the selected route: it is the route the sources name as industrial, it runs
continuously with a liquid slag, it has an open patent with temperatures and slag composition, and
its chloride feed already has a library process. Its weak points are the price of sodium
[3, col. 1, l. 39–40] and the hot alkali-metal inventory.

An older version of the sodium route worked under vacuum (0.1–0.5 mmHg) at about 450 °C with molten
KOH [12]. The later patent prefers atmospheric pressure: vacuum vessels at temperature cost more
and could draw in moisture, and at lower pressure the sodium vapour would not be hot enough to keep
the KCl molten [4, col. 4, l. 26–43].

## Battery limits

| Step | Inside the boundary | Crosses the boundary |
| --- | --- | --- |
| Feeds | Storage, drying and melting of KCl; melting and filtering of sodium | In: solid KCl, solid or molten sodium |
| Reduction | Packed column, sodium-heated slag reboiler, slag trap | In: heat. Sodium boiled from the slag returns to the column [4, col. 2, l. 20–49] |
| Fractionation | Rectifying section above the KCl feed, condenser, reflux; second rectification if the sodium limit needs it | Out: heat |
| Casting | Molten-metal receiver, filter, ingot moulds or drum filling, cooling | Out: packed potassium |
| Inert gas | Blanketing of every vessel. The patent uses nitrogen slightly above atmospheric pressure [4, col. 3, l. 39–43] | In: nitrogen, or argon for casting (ASSUMED option). Amount OPEN |
| Slag | Tapping and solidification under cover | Out: NaCl/KCl slag |
| Residues | Collection of filter cake, oxide crust and off-grade metal; controlled destruction and scrubbing of the hydrogen-bearing vent | Out: caustic liquor and treated vent |

Outside: potash mining, sodium electrolysis and its chlorine, use of the metal, and all derivatives
(hydride, alkoxides, amide, superoxide).

**Slag outlet.** The patent lets the slag solidify for disposal [4, col. 3, l. 28–32]. Returning
it to a sodium cell would close the sodium chloride loop, but the 5–10 % KCl and any metal left in
it need a limit from the cell operator. Until then it is a waste outlet with no credit (ASSUMED).

**Residues.** Oxide crusts and filter cake may contain superoxide. They must not go to general
waste or be mixed with oil. Treatment method, amount and caustic outlet are OPEN.

## Mass balance per 1,000 kg of contained potassium

Reaction: **KCl + Na → K + NaCl**. Atomic weights in g/mol: K 39.098, Na 22.990, Cl 35.45 [13],
so KCl is 74.548 and NaCl 58.440.

**Stoichiometric case (calculated).** 1,000 / 39.098 = 25.577 kmol.

| | kg | Calculation |
| --- | ---: | --- |
| KCl in | 1,906.7 | 25.577 × 74.548 |
| Na in | 588.0 | 25.577 × 22.990 |
| K out | 1,000.0 | basis |
| NaCl out | 1,494.7 | 25.577 × 58.440 |

In 2,494.7 kg, out 2,494.7 kg.

**Screening case.** The inputs are:

- Slag of 90 wt% NaCl and 10 wt% KCl. The patent reports about 90 % NaCl, at best 95 %, against
  25 % in earlier practice [4, col. 4, l. 7–15]. It reports these for alloy production; using the
  value for pure potassium is ASSUMED. The patent says the same column can deliver pure potassium
  [4, col. 4, l. 16–25] but gives no slag analysis for that case.
- KCl conversion from that slag (calculated): unreacted KCl per mol of NaCl is
  (10 / 74.548) / (90 / 58.440) = 0.0871, so the conversion is 1 / 1.0871 = **92.0 %**. The same
  sum for the earlier slag (75 % KCl, 25 % NaCl) gives 29.8 %.
- 97 % of the potassium formed reaches the packed product. ASSUMED, no source.
- Product of 99.8 wt% K and 0.2 wt% Na, the limit in [1]. No other sodium loss (ASSUMED).

Potassium formed is 1,000 / 0.97 = 1,030.9 kg, or 26.368 kmol.

| Stream | Total kg | K | Na | Cl |
| --- | ---: | ---: | ---: | ---: |
| KCl in (1,965.7 reacted + 171.2 unreacted) | 2,136.9 | 1,120.7 | – | 1,016.2 |
| Na in (606.2 reacted + 2.0 to product) | 608.2 | – | 608.2 | – |
| **In** | **2,745.1** | **1,120.7** | **608.2** | **1,016.2** |
| Packed metal | 1,002.0 | 1,000.0 | 2.0 | – |
| Slag: NaCl | 1,540.9 | – | 606.2 | 934.7 |
| Slag: KCl | 171.2 | 89.8 | – | 81.4 |
| Metal lost to residues, as K | 30.9 | 30.9 | – | – |
| **Out** | **2,745.1** | **1,120.7** | **608.2** | **1,016.2** |

K, Na and Cl each close to the rounding shown. The closure follows from the calculation and is not
plant evidence. The overall potassium yield is 1,000 / 1,120.7 = 89.2 %, of which the slag takes
8.0 points and the residues 2.8. A real balance needs slag, residue and metal assays from one run.

## Reaction heat and driving force

From the solid salts and solid metals at 25 °C and 1 bar, with formation enthalpies of −436.49
(KCl) and −411.26 kJ/mol (NaCl) [14], the reaction enthalpy is −411.26 + 436.49 = **+25.2 kJ/mol**,
or 0.65 MJ/kg K (calculated). A patent gives +25 kJ/mol [11, description]. The reaction is
endothermic.

At column temperature the equilibrium is also unfavourable. The table gives KCl(l) + Na(g) → K(g) +
NaCl(l) at 1155 K (882 °C) and 1 bar, calculated from the records in [14]. Enthalpies count the
elements in their stable form at 25 °C as zero. Metal dimers are ignored.

| At 1155 K | KCl(l) | Na(g) | K(g) | NaCl(l) | Reaction |
| --- | ---: | ---: | ---: | ---: | ---: |
| H, kJ/mol | −359.35 | 125.31 | 106.82 | −332.60 | +8.26 |
| S, J/(mol K) | 185.39 | 181.87 | 188.50 | 175.38 | −3.38 |

ΔG = 8.26 + 1155 × 3.38 / 1000 = +12.2 kJ/mol, so K = exp(−12,160 / (8.3145 × 1155)) = 0.28. One
closed equimolar stage with all metal in the vapour and an ideal melt (ASSUMED) would convert
√K / (1 + √K) = 35 % of the KCl.

The reaction proceeds because the products are taken apart. Potassium boils at 756.5 °C and sodium
at about 881 °C [5, p. 40], so potassium concentrates in the rising vapour and leaves at the top,
while the melt flowing down meets fresh sodium vapour. Removing potassium as vapour keeps pulling
the reaction forward. The column therefore has to be modelled as a reactive, countercurrent
separation; a single equilibrium reactor cannot reach 92 %.

## Energy

No metered energy use of a potassium plant was found. **Plant heat, electricity, nitrogen and
cooling per tonne are OPEN.** The figures below are calculated minimum heats from [14], with no
reflux, heat loss, furnace efficiency or heat recovery. Heat released on cooling is therefore not
subtracted from the heat input.

| Heat input at complete conversion | Enthalpy change, kJ/mol | MJ/kg K |
| --- | --- | ---: |
| KCl from solid at 25 °C to melt at 882 °C | −359.35 + 436.49 = 77.14 | 1.97 |
| Sodium from solid at 25 °C to vapour at 882 °C | 125.31 | 3.20 |
| Reaction at 882 °C | 8.26 | 0.21 |
| **Gross minimum heat input** | **210.71** | **5.39** |

| Heat released, not credited | Enthalpy change, kJ/mol | MJ/kg K |
| --- | --- | ---: |
| Potassium vapour cooled from 882 °C to its boiling point, 756.5 °C [5, p. 40] | 104.21 − 106.82 = −2.61 | −0.07 |
| Potassium condensed at its boiling point | 24.61 − 104.21 = −79.60 | −2.04 |
| Potassium cooled and solidified, to 25 °C | −24.61 | −0.63 |
| NaCl melt cooled and solidified, to 25 °C | −411.26 + 332.60 = −78.66 | −2.01 |
| **Total released** | **−185.48** | **−4.74** |

Each MJ/kg value is the kJ/mol value divided by 39.098; the totals are rounded once. Check:
210.71 − 185.48 = 25.23 kJ/mol, the reaction enthalpy at 25 °C. The rising potassium vapour could
heat the melt inside the column, but how much of its heat is used that way is OPEN.

For the screening case, heating the unreacted KCl and allowing for the 97 % recovery gives
(210.71 + 0.0871 × 77.14) / 39.098 / 0.97 = **5.73 MJ/kg K**, also without heat recovery. Each unit
of reflux at the column top adds about 2.0 MJ/kg K. The reflux ratio for 0.2 wt% sodium is OPEN and
probably decides the energy use.

Sodium manufacture is outside the boundary but dominates electricity. A patent quotes at least
10 kWh/kg of sodium for the Downs cell [3, col. 1, l. 42–44], although its earlier passage prints
the opposite sign (at most 10) [3, col. 1, l. 16–17]. At 0.588 kg Na/kg K, 10 kWh/kg gives
5.9 kWh/kg K (calculated). The patent's own figure of about 5.3 [3, col. 1, l. 44–45] does not
follow from that stoichiometry and is not used.

## Library interfaces

Checked against the repository on 2026-12-30. There is no potassium metal entry in `coverage.yaml`.

**`potassium-chloride-1` (feed).** Its product S16 contains 98.63 wt% solid KCl, plus dissolved KCl
from the dried mother liquor, 0.83 wt% NaCl and 0.10 wt% water (calculated from its mole
fractions). Counting solid KCl only, the screening case needs 2,136.9 / 0.98628 = 2,167 kg of
potash per 1,000 kg K. That brings in 2.17 kg of water. If the water went undried into the column
and reacted as H₂O + Na → NaOH + ½ H₂ (ASSUMED), it would use 2.8 kg of sodium and release 0.12 kg
of hydrogen. Include a drying step. The limits this route needs for sulfate, calcium, magnesium and
anti-caking agent are OPEN.

**`potassium-tert-butoxide-1` (consumer).** Its feed `feed:K` is a gap. It takes 0.348 kg K per kg
of product, 43.96 kg/h over 7,920 h/a, or **348 t/a** (calculated).

- That is more than the roughly 200 t/a of metal reported for the world [6]. One of the two is
  off: the source is from 2011 and gives no basis, and the 1,000 t/a alkoxide capacity is ASSUMED
  there. Resolve this before choosing a capacity.
- Its design takes the metal as pure and has no sodium limit. At 0.2 wt%, sodium is
  (0.2 / 22.990) / (99.8 / 39.098) = 0.34 mol per 100 mol K, which would become sodium
  tert-butoxide. Whether that is acceptable is OPEN.
- It melts the metal at 80 °C under nitrogen. Oil-free ingots suit this. Metal stored in paraffin,
  as in [1], would carry hydrocarbon into the batch.

**`potassium-metal-from-kcl-and-sodium` (`lci/open/chemicals-feeds-c2.yaml`).** This brief does not
change it.

| Assumption in the estimate | Evidence here |
| --- | --- |
| Sodium reduction of KCl | Supported [3, col. 1, l. 29–31], [4, col. 3, l. 1–6], [6] |
| Charge heated to about 850 °C | Supported: 843–882 °C [4, col. 3, l. 23–25 and 60–65] |
| Complete conversion and no loss: 1.9332 kg potash, 0.588 kg Na | Contradicted for conversion: the patent's slag still holds 5–10 % KCl [4, col. 4, l. 7–11]. The screening case gives 2.17 kg potash (+12 %) and 0.608 kg Na (+3 %). The sodium increase and about 3 points of the potash increase come from the ASSUMED 97 % |
| 15 MJ/kg furnace heat | Left open. It is 2.6 times the 5.73 MJ/kg calculated minimum without heat recovery, so it is not impossible, but no plant figure confirms it |
| 10 kWh/kg sodium | Order of magnitude supported, second-hand [3, col. 1, l. 41–44] |
| No credit for slag NaCl or chlorine | Left open: no outlet confirmed |

**Sodium metal has no library producer.** It is the candidate
[#1241](https://github.com/ChemE-as-Code/process-library/issues/1241). A potassium process would
have to leave sodium as a named gap or use an estimate until that exists.

**Other links.** `asu-1` makes nitrogen but vents its argon, so argon would be a purchased gas.
Superoxide is treated in the [peroxides brief](1622-metal-peroxides.md), alkoxides in the
[alkoxides brief](1418-metal-alkoxides.md) and salt in the [sodium chloride brief](1157-sodium-chloride.md).

## Hazards

- **Water.** Potassium reacts violently with water and moisture and forms hydrogen, which the heat
  can ignite [2, 15]. Complete reaction (K + H₂O → KOH + ½ H₂) gives 12.8 mol of hydrogen per kg,
  or 0.29 m³ at 0 °C and 1 atm (calculated). Keep water out of furnace, condenser and casting
  cooling circuits, and use a non-aqueous coolant next to the metal (ASSUMED design rule).
- **Superoxide.** Potassium in storage can grow a yellow superoxide layer even under mineral oil if
  the headspace contains oxygen, and superoxide with mineral oil can be shock-sensitive [16]. The
  higher oxides react explosively with the metal itself and with organic matter [15]. Two workers
  were killed when long-stored potassium was cut, and an oxide or peroxide formed in storage was
  the suspected cause [17, App. A].
- **Storage advice conflicts.** The safety card says to keep the metal under mineral oil [2]; the
  university guidance requires an inert atmosphere even under oil [16]. This brief takes oil-free
  packing under inert gas as the baseline, with a storage time limit that is OPEN.
- **Firefighting.** No water and no carbon dioxide; dry sand or special powder, for potassium [2]
  and for sodium [18].
- **Contact.** Severe burns to skin and eyes, from potassium [2] and from sodium [18].

### Sodium and potassium vapour

Both metals are present as vapour at about atmospheric pressure. Sodium dominates at the hot
bottom, where it is boiled out of the slag, and potassium at the top. At least the 608 kg of sodium
in the screening case has to be evaporated per 1,000 kg of potassium, plus any sodium that refluxes.

| Point | Sodium | Potassium |
| --- | --- | --- |
| Boiling point | about 881 °C [5, p. 40] | 756.5 °C [5, p. 40] |
| Ignition in air | Vapour at room temperature, droplets at about 120 °C, stirred pool at about 200 °C [19]. Another study: stirred pool at 140–150 °C, still pool at 320 °C [20, p. 10] | Metal can ignite spontaneously, and burns in moist air at room temperature [15]. No separate figure for the vapour found: OPEN |
| Smoke | Fine particles of the oxide and peroxide [20], highly irritating to skin, eyes and airways [19] | Higher oxides that react explosively with potassium, sodium, NaK and organic matter [15]. Smoke composition OPEN |
| Hydrogen from complete reaction with water (calculated) | 21.7 mol/kg, 0.49 m³/kg at 0 °C and 1 atm | 12.8 mol/kg, 0.29 m³/kg |

- **A leak is a fire.** Every hot part of the column is far above the ignition temperatures for
  liquid sodium, and the vapour needs no heating to ignite. Treat a release of either vapour as an
  immediate metal fire (ASSUMED for potassium vapour, supported for sodium by [19]).
- **Sodium vapour fires are the severe case.** In small pool tests, a still pool burned at
  600–700 °C and released about 20 % of its oxide to the air. With forced draught, extra oxygen or
  sodium spread on a porous solid, it burned in the vapour phase at 800–900 °C, up to ten times
  faster, and released up to 100 % as smoke [20, p. 10 and summary]. The column runs at that
  temperature, and its packing and any soaked insulation are porous, so a leak is expected to follow
  the second pattern (ASSUMED; the tests used pools of a few centimetres, not a vapour jet).
- **Smoke exposure.** Sodium oxides form sodium hydroxide with moisture, so the smoke is caustic.
  Enclosure, extraction to a scrubber that cannot return water to the metal, and breathing apparatus
  for responders follow from this (ASSUMED design rules). The safety card asks for self-contained
  breathing apparatus at a sodium spill [18]. Smoke rate and dispersion are OPEN.
- **Loss of heating draws in air.** Sodium vapour condenses below about 881 °C and potassium vapour
  below 756.5 °C, so a cooling column loses most of its gas volume. Without enough inert gas it goes
  under vacuum and sucks in air or moisture, onto hot metal and vapour. Inert gas make-up must be
  sized for this collapse (ASSUMED design rule; rate OPEN).
- **Condensed metal blocks lines.** Vapour reaching a cold vent, relief or instrument line can
  condense, freeze and plug it. The pure metals freeze at 97.4 °C (sodium) [18] and about 64 °C
  (potassium) [1], but these points apply only to nearly pure condensate. Vapour holding both metals
  can condense as NaK, whose freezing behaviour depends on composition: from 46 to 89 wt% K it is
  liquid at or below room temperature, and the eutectic freezes only at −12.6 °C [5, pp. 12–13].
  Sodium-rich or potassium-rich condensate outside that range can still leave solid in a line at
  room temperature. Which solid forms first, and where, cannot be read from the pure-metal points;
  the condensate composition along these lines is OPEN. Heat the lines above the sodium freezing
  point and prove them clear before relying on them. Expect liquid NaK in cold low points, even
  where no solid has formed (ASSUMED design rules).
- **Opening the equipment.** Condensed films hold both metals. Where air has reached them,
  potassium superoxide may lie next to sodium or potassium, a pair that can react explosively [15].
  Apply the potassium rules to the whole column, including its sodium-rich end (ASSUMED design rule).

The first deviations to study are a vapour leak, loss of heating, loss of inert gas, a blocked
slag outlet and a blocked vent. The sodium and potassium vapour inventory is OPEN until the column
is sized.

## Needed before a process folder can start

1. Product specification of the sodium route: sodium, oxygen, calcium and chloride, with a test method.
2. Capacity and market: a dated, sourced potassium metal tonnage and one plant capacity.
3. Vapour–liquid data for Na–K at column pressure and activity data for the NaCl–KCl melt.
4. Column data: packed height or stages, reflux ratio, sodium vapour to KCl ratio, pressure drop.
5. A matched set of slag, metal and residue assays to replace the ASSUMED 97 % recovery.
6. Metered heat, electricity, nitrogen or argon, and cooling per tonne.
7. KCl feed limits (water, sulfate, calcium, magnesium) and sodium feed grade.
8. A confirmed slag outlet and a residue destruction method with its emissions.
9. Materials for molten chloride with alkali metal at 850–900 °C. The patent names only stainless
   steel packing rings [4, col. 2, l. 55 to col. 3, l. 1].
10. A sodium supply, from #1241 or as a declared gap.

**Next decision for a reviewer:** confirm oil-free ingot at 99.8 wt% K as the product and the
sodium route as the reference, then settle items 1, 2 and 4 first.

## Source register

All sources were opened on 2026-12-30. Only facts are used, in our own words. No reuse licence is
claimed for any of them. The Ullmann and Kirk-Othmer chapters named in the issue were not opened
and supply no value here.

The date column gives the year of publication or last revision. **Undated** means the page read
shows no such date; the date it was opened is not a substitute.

| No. | Source | Published or revised | Used for |
| --- | --- | --- | --- |
| 1 | Heavy Water Board, India, [Potassium Metal](https://hwb.gov.in/potassium-metal), product page | 2026 (page updated 2026-07-20) | Specification, route at Baroda, storage in paraffin |
| 2 | ILO and WHO, [ICSC 0716, Potassium](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0716&p_version=2) | 2006 (card revised April 2006) | Transport class, packing, water and fire hazards |
| 3 | Huber et al., BASF, [US 6,409,908 B1](https://patents.google.com/patent/US6409908B1/en), background section | 2002 | Industrial status, 1 % sodium, sodium cell energy (quoted there from a textbook) |
| 4 | Jackson and Werner, Mine Safety Appliances, [US 2,480,655](https://patents.google.com/patent/US2480655A/en), read in the scan | 1949 | Process, temperatures (converted from °F), slag composition |
| 5 | Sodium-NaK Engineering Handbook, Vol. I, US AEC, [OSTI 4631555](https://www.osti.gov/servlets/purl/4631555), Chapter 1 | 1972 | Boiling points, NaK melting range |
| 6 | Emsley, [Potassium](https://edu.rsc.org/elements/potassium/2020020.article), RSC Education | 2011 | World tonnage, column principle |
| 7 | Wikipedia, [Potassium](https://en.wikipedia.org/w/index.php?title=Potassium&oldid=1393816199), section on production | 2026 (revision of 2026-12-29) | History of the KOH electrolysis, carbide reaction. Secondary source |
| 8 | Landt et al., Knapsack, [US 3,700,430](https://patents.google.com/patent/US3700430A/en) | 1972 | Sulfate route, drawbacks of the fluoride route |
| 9 | Wikipedia, [Heavy Water Board](https://en.wikipedia.org/w/index.php?title=Heavy_Water_Board&oldid=1390766168), Baroda section | 2026 (revision of 2026-12-10) | Capacity of the carbide plant. Secondary source |
| 10 | Atomic Energy Regulatory Board, India, [Annual Report 2019, p. 18](https://aerb.gov.in/images/PDF/Annual_report/ar2019/AR_Engg/files/basic-html/page46.html) | 2019 (report year); page itself **undated** | Operating status at Baroda |
| 11 | Wilmer and Keller, BASF, [US 2011/0237840 A1](https://patents.google.com/patent/US20110237840A1/en) | 2011 | Magnesium route, reaction enthalpy check |
| 12 | Thurm, Baker Perkins, [US 1,872,611](https://patents.google.com/patent/US1872611A/en) | 1932 | Vacuum version of the sodium route |
| 13 | CIAAW, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | 2024 | K, Na and Cl |
| 14 | NASA Glenn Research Center, [`thermo.inp`](https://github.com/nasa/cea/blob/985fd33368b2334c4162a586c499e0ab41d12bd3/data/thermo.inp) in the CEA repository, commit `985fd33`; records `K`, `K(cr)`, `K(L)`, `Na`, `Na(cr)`, `KCL(cr)`, `KCL(L)`, `NaCL(cr)`, `NaCL(L)`. The records cite Cox (1989) and Gurvich (1982), not read here | 2026 (commit of 2026-06-22) | Formation enthalpies, enthalpy and entropy polynomials |
| 15 | NOAA CAMEO Chemicals, [Potassium](https://cameochemicals.noaa.gov/chemical/4289) | **Undated**; site version 3.1.0, the hazard entries cite works of 1946 to 1999 | Reactions with air, water and higher oxides |
| 16 | Stanford University EH&S, [Information on Alkali Metals](https://ehs.stanford.edu/reference/information-alkali-metals) | **Undated** | Superoxide growth and storage |
| 17 | Cassidy, Aerojet-General, Oxides in NaK, [NASA CR-72963](https://ntrs.nasa.gov/api/citations/19710028766/downloads/19710028766.pdf), Appendix A | 1970 | Fatal incident with stored potassium |
| 18 | ILO and WHO, [ICSC 0717, Sodium](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0717&p_version=2) | 2006 (card revised April 2006) | Sodium melting point, burns, firefighting, breathing apparatus |
| 19 | NOAA CAMEO Chemicals, [Sodium](https://cameochemicals.noaa.gov/chemical/7794) | **Undated**; site version 3.1.0, the entries used cite works of 1961 and 1999 | Ignition of sodium vapour, droplets and pools (converted from °F); irritating smoke |
| 20 | Newman, Central Electricity Generating Board, The combustion of liquid sodium in air, RD/B/N2412, [OSTI 4479556](https://www.osti.gov/servlets/purl/4479556) | 1972 | Ignition temperatures, vapour-phase burning, smoke release |
