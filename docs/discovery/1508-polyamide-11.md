# Polyamide 11 from 11-aminoundecanoic acid · defined brief for [#1508](https://github.com/ChemE-as-Code/process-library/issues/1508)

**Recommendation.** Study a continuous line that feeds an aqueous monomer slurry to a vertical zoned
tube at atmospheric pressure, then casts, cuts and dries the pellets. Leave out hot-water
extraction in the base case, but design the tube head for subliming lactam and cyclic oligomers.
An open patent on this very tube reports that they block it.

`polyamide-11-1` remains a candidate (P3). Calculation maturity and review are not assessed. This
is not a design approval and starts no 3D work.

## Boundary and overlap

In: dry or water-wet 11-aminoundecanoic acid at the plant gate. Out: dried natural (unfilled,
unplasticised) pellets of a stated viscosity grade, in silos.
[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no PA11
entry. Issue scopes below are as supplied; the live trackers (#306, #174) were not checked.

| Neighbour | Relation |
|---|---|
| #1510, 11-aminoundecanoic acid | Owns the whole chain from castor oil to the monomer. Its product is this feed. |
| [sebacic-acid-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sebacic-acid-1/DESIGN.md) | Shares castor oil as raw material only. No stream in common. |
| [polyamide-12-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyamide-12-1/DESIGN.md) (#1509) | Ring opening of laurolactam under pressure. Separate monomer and chemistry, similar pellet finishing. |
| [polyamide-6-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyamide-6-1/DESIGN.md) (#671) | Closest reactor; compared below. |
| [polyamide-66-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyamide-66-1/DESIGN.md) (#521) | Batch salt route. Casting and cutting are comparable. |
| #991, fibre spinning | Downstream. Compounding, plasticising and powder grinding are also outside. |

No child issues are proposed.

## Sources

Facts are restated in our own words. No text, figure or table is reproduced, and patent use implies
no freedom to operate. Patents were read on Google Patents as machine-read text.

| Ref | Source and part read | Use and limit |
|---|---|---|
| S1 | [JPS5880324A](https://patents.google.com/patent/JPS5880324A/en) (Toray, filed 1981), whole Japanese text, with Example 2 and its comparison | Continuous PA11 in a vertical tube. The scanned text has character errors; units marked † below were inferred. |
| S2 | [US4546171A](https://patents.google.com/patent/US4546171A/en) (Toray), whole description, Examples 1 and 2 | Water-free feeding. Example 1 is PA12, Example 2 is PA11 melt. Its background describes the slurry route, citing GB 790,170. |
| S3 | [DE1022795B](https://patents.google.com/patent/DE1022795B/en) (Perfogit, priority 1953), description and Example 1 | Wet monomer paste and prepolymer. Historical laboratory data. |
| S4 | [US8137812B2](https://patents.google.com/patent/US8137812B2/en), Synthesis Examples 12 to 15 and Table 3 | Batch PA11 recipe with end groups; PA6 made beside it. |
| S5 | [EP4363485A1](https://patents.google.com/patent/EP4363485A1/en), materials of the examples | End groups of one PA11 made with phosphoric acid. |
| S6 | [US7468405B2](https://patents.google.com/patent/US7468405B2/en), description | Catalyst range, water treatment, optional oligomer extraction. |
| S7 | [US12692347B2](https://patents.google.com/patent/US12692347B2/en), description and examples | Extruder route to a PA11 prepolymer. |
| S8 | [Talanta Open 3 (2021) 100023](https://doi.org/10.1016/j.talo.2020.100023), CC BY-NC-ND; abstract only | Method paper on PA11 powder extracts. The one value used comes from a search excerpt, not from the paper itself. |
| S9 | [Polymer 126 (2017) 248](https://doi.org/10.1016/j.polymer.2017.08.034), abstract and ageing method, author-hosted copy; © Elsevier | Hydrolysis equilibrium. |
| S10 | [Y. Lin, MA thesis, William & Mary (2000)](https://scholarworks.wm.edu/server/api/core/bitstreams/9fe3e54d-0efc-410c-a5d2-f0aff979ac35/content), Table 5.1 | Laboratory melt polymerisation times. |
| S11 | [Rilsan BESNO TL data sheet](https://hpp.arkema.com/assets/arkema/TDS_RILSAN%C2%AE%20BESNO%20TL_en_WW.pdf), all pages; © Arkema | Product benchmark. A stabilised tube grade, typical values only. |
| S12 | [Regulation (EU) 10/2011](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32011R0010), Annex I, substance 443, original version | Food-contact limit; check the consolidated text. |
| S13 | [POL BREF (2006)](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf), searched for PA11; section 10.2.3 read | No PA11 process or consumption data found. Section 10.2.3 covers PET only. |

Pointers only, not read for this brief: Ullmann
[Polyamides, pub4](https://doi.org/10.1002/14356007.a21_179.pub4), sections 3.3, 4.4, 5, 5.7, 6.1
and 9.2 (reading reported in the issue), and [GB 790,170](https://patents.google.com/patent/GB790170A/en),
for which only bibliographic data were available online. GB 790,170 is the closest known open
document on the slurry route, so obtaining its scan is the first follow-up.

## Proposed basis

All **ASSUMED**: a generic European site, 10,000 t/a over 8,000 h/a (1,250 kg/h), the same rate as
the PA12 brief so the two can be compared. The functional unit is 1 t of dry polymer.

- **Feed.** Monomer purity, colour, bromide and secondary amines need a supplier specification.
  Delivery form matters: S3 reports that filtered monomer keeps 50 to 55 wt% water.
- **Grade.** Tube extrusion, benchmarked on S11: melt volume rate 1 cm³/10 min (235 °C, 2.16 kg),
  melting point 186 °C, density 1.02 g/cm³.
- **Molar mass.** Number average 30,000 g/mol, ASSUMED. S5 reports 30 µeq/g acid and 33 µeq/g amine
  ends. Two ends per linear chain give 2×10⁶/63 = 31,700 g/mol. S4 reports 33 µeq/g acid ends;
  with one acid end per chain that is 30,300 g/mol. The link from this value to the S11 melt rate
  or to an inherent viscosity is not established.
- **Moisture.** At most 0.10 wt% as packed, ASSUMED. S11 gives 1.9 % water uptake at saturation.

## Process sequence

1. **Slurry.** Disperse the monomer in demineralised water with the catalyst, stabiliser and any
   chain limiter, under nitrogen. Base case 0.25 kg water per kg monomer (20 wt% water), taken from
   the batch charge in S4. Whether this pumps as a slurry is untested. S3 liquefies the
   50 to 55 wt% paste at about 150 °C under pressure.
2. **Top zone.** Boil off the slurry water and melt the monomer. Water also restrains early
   polymerisation: S2 finds that dry PA11 melt thickens sharply about 20 min after melting.
3. **Condensation zone.** Heat to 220 to 280 °C and vent the reaction water at the head.
4. **Melt pool.** Hold the melt under a nitrogen blanket until it reaches the target molar mass.
   Level, temperature, melt water content and limiter dose set the grade.
5. **Finishing.** Pump strands to a water bath, cut, dewater and dry in circulating nitrogen. S11
   recommends 80 to 90 °C for 4 to 6 h to re-dry opened bags, a starting point for the dryer only.

### Operating evidence

| Item | Evidence | Base case |
|---|---|---|
| Tube temperature | S1: 220 to 280 °C. Example 2: 230 °C melt feed, jackets 260 °C above and 250 °C below | 250 to 260 °C, ASSUMED |
| Pressure | S1: normal, raised or reduced | Atmospheric, ASSUMED |
| Residence time | S1: 5 to 40 h | 9 h, ASSUMED |
| Pilot scale | S1 Example 2: 200 mm† bore, 3,000 mm† high, 10 kg/h† in, 9.1 kg/h† out | 1,250 kg/h, about 137 times larger |
| Catalyst | S4: 30 g H₃PO₄ on 20 kg monomer (1,500 mg/kg). S6: up to 3,000 ppm, preferably 50 to 1,000 ppm on polymer | 500 mg H₃PO₄ per kg polymer, ASSUMED |
| Chain limiter | S4: 110 g stearic acid on 20 kg monomer (0.39 mol%). S3: 0.95 mol% | None, ASSUMED; trim variable |

The 9 h follows from the S1 pilot tube. Its volume is π/4 × 0.2² × 3 = 0.094 m³. Full of melt at
an ASSUMED 900 kg/m³ it holds 85 kg, or 9.3 h at 9.1 kg/h. A vapour space makes the real time
shorter. The same time at 1,250 kg/h needs 11.3 t of melt, about 12.5 m³. Heat transfer and flow
distribution at that diameter are open.

S1 does not mention a slurry or an acid catalyst, and S4 is a pressurised batch. Joining them is
our assumption. Phosphoric acid is the base choice because S4, S5 and S6 all use or name it. The
issue notes a warning in Ullmann about the alternative phosphorous acid. S7 lists phosphorous and
hypophosphorous acid as options, but its 220 to 340 °C, 1 to 10 min extruder makes a low-molar-mass
prepolymer without venting water, so it does not support either acid here. The catalyst stays in
the polymer; no recovery or lifetime applies.

## Is extraction required?

**Not for the base grade, on present evidence. It is conditional for low-migration grades.**

- S1 and S2 send the strands straight to cutting, with no washing step. S4 washes both PA6 products
  for 12 h in 80 °C water but not the PA11 or PA12 made by the same authors.
- There is no lactam equilibrium feed to recover, unlike the 10 wt% extractables of polyamide-6-1.
- Cyclic species still form. A search excerpt of S8 gives 0.79 % cyclic dimer as the largest one in
  the PA11 samples tested. That would be about 8 kg/t. Confirm it, and its basis, in the paper.
- S6 mentions methanol extraction of oligomers as an option. Water is a poor choice, since S1
  describes the lactam and cyclic oligomers as insoluble in water.
- S12 sets a specific migration limit of 5 mg/kg food for the monomer. A food-contact grade needs a
  migration test before extraction is ruled out.

**The real consequence is fouling.** In S1, undecanolactam and its cyclic oligomers sublime, coat
the head and block the water line. Adding 0.1 wt% caprolactam kept the PA11 tube clear for about
five months. Deposits returned after the dosing stopped. Caprolactam partly enters the chain, so the
base case instead takes a heated vapour line and a spare, washable condenser (ASSUMED, untested).
Compare both in the block flow diagram.

## Balance per tonne of dry polymer

Joining n monomer molecules into one linear chain releases n − 1 water molecules:

    n H2N(CH2)10COOH → H–[NH(CH2)10CO]n–OH + (n − 1) H2O

With IUPAC 2021 abridged atomic weights, the monomer C₁₁H₂₃NO₂ is 201.310 g/mol, water 18.015 and
the repeat unit C₁₁H₂₁NO 183.295. One tonne of repeat units alone needs 1,098.28 kg monomer and
corresponds to 98.28 kg water. Real chains keep one water equivalent in their two ends.

For n = 164, the molar mass is 164 × 183.295 + 18.015 = 30,078 g/mol, and 1,000 kg holds
0.033246 kmol of chains. The extent of reaction is 1 − 1/n = 0.9939.

| Line, kg per t polymer | n = 164 (base) | n = 100 (18,348 g/mol) |
|---|---:|---:|
| Monomer reacted | 1,097.63 | 1,097.21 |
| Water released by condensation | 97.63 | 97.21 |
| Water equivalent kept in end groups | 0.60 | 0.98 |
| Slurry water at 0.25 kg/kg monomer | 274.41 | 274.30 |
| Total water to vent | 372.03 | 371.51 |

- **Check on mass:** 1,097.63 − 97.63 = 1,000.00 kg. The grade moves the condensation water by only
  0.4 kg/t, so the water balance cannot serve to control molar mass.
- **Check on plant data:** the ideal yield is 183.295/201.310 = 0.9105. S1 reports 9.1 kg/h from
  10 kg/h, equal within its two digits. Losses of a few kg/t would not show.
- **Left out:** monomer loss, cyclics, dissolved water, 0.5 kg/t catalyst with its dilution water,
  additives, and water picked up in the quench. Cyclics have no end groups, so their mass balance is
  that of repeat units.
- **Limiter:** an acid such as stearic acid caps amine ends. In S4 it amounts to 21 µeq/g, which
  against 33 µeq/g acid ends predicts 12 µeq/g amine. The reported value is 8.4.

**Minimum heat for the slurry water.** Taking water at 25 °C to saturated steam at 100 °C needs
2.57 MJ/kg (steam tables). At 20 wt% water this is 0.71 GJ/t. At the 50 to 55 wt% of the S3 paste,
it is 2.8 to 3.4 GJ/t (1,098 to 1,342 kg water). Feed water content is therefore the first energy
lever. Melting, sensible heat, reaction heat and losses are excluded.

## Comparison with the polyamide-6-1 tube

| Aspect | PA6 tube in the library | PA11 proposal |
|---|---|---|
| Chemistry | Ring opening, then polyaddition and condensation | Condensation from the first step |
| Water | Initiator, about 1 wt% of feed | Carrier to evaporate, plus 98 kg/t of product water |
| Time and temperature | 17.5 h, 473 to 533 K | About 9 h, 523 to 533 K, ASSUMED |
| Outlet | 10 wt% extractables | Minor cyclics; amount unconfirmed |
| Head | Reflux column returns caprolactam | No reflux of monomer; sublimate must be handled |
| After the tube | Extraction, drying, extract evaporation and recycle | Drying only |

**Reuse:** the two-step split of the vessel (top zone, reaction zones), nitrogen blanketing, melt
pump, casting and cutting, the nitrogen dryer loop, and the bookkeeping that counts every chain by
its end groups. **Do not reuse:** the extractor, evaporator and lactam recycle, the PA6 conversions,
the PA6 dryer load, or its heat of polymerisation. PA6 itself runs on component splits without a
property package, so it offers no phase-equilibrium model to share.

## Alternatives

- **Water-free melting (S2).** Saves the slurry water. Oxygen must be purged from the powder and the
  melt must reach the reactor within 20 min. Keep as the main energy comparison.
- **Prepolymer by phase separation (S3).** Heating the paste above 180 °C under pressure gives a
  prepolymer and a separate water layer that also carries off bromide. Attractive for wet monomer,
  but continuous phase separation was reported as difficult.
- **Solid-phase finishing.** Outside the base case. Add it only if the melt misses the grade. S13
  shows the equipment for PET; its temperatures do not transfer. No PA11 finishing data were found.
- **Vacuum finishing.** S10 reached a mass-average 72 to 78 kg/mol in about 12 h near 195 °C under
  partial vacuum, against 30 kg/mol in 1.5 h near 190 °C. Growth is possible; scale-up is unproven.

## Simulation basis and gaps

- **Components.** Monomer, repeat unit, one end-group pseudo-component (formula H₂O), water,
  nitrogen, H₃PO₄, one cyclic dimer (C₂₂H₄₂N₂O₂).
- **Reactions.** Reversible amide formation, K = [amide][H₂O]/([NH₂][COOH]), plus cyclisation. No
  value of K, rate constant, activation energy or reaction heat for the PA11 melt was found.
- **Water sensitivity.** S9 finds that PA11 aged in water settles at a mass-average 23 to 24 kg/mol
  at 100 to 120 °C. Those solid-state constants are not melt kinetics, but they show why pellets
  must be dried before remelting.
- **Phase behaviour.** Start with component splits. A polymer activity model needs water solubility
  in PA11 melt and lactam vapour pressure, neither sourced.
- **Utilities.** No open plant figure for steam, power, cooling, thermal oil or nitrogen was found.
  Do not substitute PA6 values without marking them ASSUMED.
- **Wastes.** Vent condensate with organics, quench purge, sublimate, start-up and off-grade
  polymer, dryer purge. Amounts unknown; no co-product credit.
- **Materials and hazards.** Review hot dilute phosphoric acid corrosion in the top zone, a blocked
  vapour line causing overpressure, melt and thermal-oil burns, monomer dust explosion (no test data
  found), oxygen ingress and nitrogen asphyxiation.

## Decisions for the reviewer

1. Accept or change grade, capacity, site and the monomer's delivered water content.
2. Obtain the GB 790,170 scan and the full text of S8, then revisit slurry strength and extraction.
3. Ask a producer for melt viscosity against molar mass, residual cyclics, vent deposits, residence
   time and utilities.
4. Approve the next deliverable: a **block flow diagram** comparing the slurry and water-free feeds,
   with one water balance for both. A balanced PFD waits for item 3 or for agreed assumptions.
