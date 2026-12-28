# Ethyl hydroxyethylcellulose (EHEC)

Issue #724 · P3 · Defined discovery brief · Maturity unassessed

## Product and evidence boundary

Target a milled, water-soluble **Bermocoll E230 G type** powder. This mixed
ether carries both ethyl and hydroxyethyl groups on the same cellulose
derivative. Ethylcellulose, hydroxyethylcellulose and blends of the two are
outside scope. Per anhydroglucose unit (AGU), the historical sample in [2]
has **ethyl DS 0.8** (ethyl groups) and **hydroxyethyl MS 0.8** (incorporated
ethylene oxide units, including any chain extension). Its cloud point was
63 °C and its 1% aqueous viscosity was 40 mPa·s at 20 °C and 7.31 s⁻¹.
These values describe the historical sample only.

### Saleable product specification

Nouryon specifies the following limits for the current **E 230 X** grade [3].

- Water and residual salt must each be at most 5% by mass.
- At least 98% of the powder must pass a 425 µm sieve.
- A 2% solution at 20 °C must have a Brookfield LV viscosity of
  260–360 mPa·s.

Applying these limits to the E230 G type target is **ASSUMED** pending
verification. The historical viscosity measurement used a different
concentration and test method.

**ASSUMED** at both maxima, with no other constituents, one saleable
tonne contains 900 kg dry, salt-free EHEC, 50 kg water and 50 kg salt.
One dry, salt-free tonne therefore corresponds to 1,000 / 0.90 ≈ 1,111 kg
of saleable powder.

### Manufacturing evidence

Nouryon confirms commercial solvent-free EHEC manufacture [1]. The public
sources do not tie that process to the historical sample or disclose its
recipe. Verify that connection before any plant material or energy balance.

## First flowsheet to investigate

1. Prepare wood cellulose pulp and mix with aqueous NaOH to form swollen
   alkali cellulose. Use the 50 wt% caustic feed in [4] as a starting point.
2. Charge ethyl chloride with the pulp and caustic, then add ethylene oxide
   (EO) in portions after mixing. Model a common etherification reactor.
   This charge order follows the crude EHEC preparation in [4] and avoids
   assuming that one substitution finishes before the other starts.
   Exclude the patent's subsequent crosslinking treatment.
3. Remove excess ethyl chloride after cooling [4]. **ASSUMED** downstream
   operations are condensation and recycle with a purge, neutralisation
   of residual alkali, hot aqueous washing above the polymer cloud point,
   dewatering, drying, milling and screening. Confirm polymer retention
   in salty wash liquor before selecting the separation temperature.
   Include vent treatment and wastewater collection inside the gate.

## Candidate library exchanges

- `kraft-pulp-1` → cellulose feed from PULP. Convert air-dry bleached
  softwood market pulp to dry cellulose. Qualify alpha-cellulose content,
  chain length and reactivity or add purification before linking.
- `chlor-alkali-1` → 50 wt% NaOH solution (NAOH, S46). Match on active
  caustic and carry the dilution water separately.
- `ethylene-oxide-1` → high-purity EO (EOP, S32) for hydroxyethylation.
- `ethyl-chloride-1` → merchant chloroethane makeup after recovery.
  This producer is a design brief only. Confirm water and purity limits
  for both etherifying agents before assigning exchange quantities.

## Reaction check per tonne of dry, salt-free polymer

Own calculation using [2], neglecting end groups and cellulose losses.
Ethylation replaces H with C₂H₅, adding C₂H₄ net. EO adds intact.
Using rounded formula masses in kg/kmol, the average repeat weighs
162.141 + 0.8 × 28.054 + 0.8 × 44.053 = 219.8266 kg/kmol.
Thus 1,000 kg contains 4.54904 kmol AGU and requires incorporation of
3.63923 kmol each of ethyl chloride equivalents and EO.

**ASSUMED limiting case** — 100% incorporation efficiency for both
reagents. Each ethyl substitution consumes one NaOH and produces one
NaCl and one water. EO ring opening consumes no net NaOH.

- Inputs (kg) — cellulose 737.586, ethyl chloride 234.774, EO 160.319
  and active NaOH 145.558 (3.63923 kmol).
- Outputs (kg) — EHEC 1,000.000, NaCl 212.677 and water 65.561.
- **Mass residual (in − out) = −0.001 kg** with displayed rounding,
  zero before rounding. This excludes carrier water and excess alkali.

For an **ASSUMED** side-reaction model let x and y be kmol of diethyl
ether and ethylene glycol formed per dry tonne. The net reactions are

- 2 C₂H₅Cl + 2 NaOH → (C₂H₅)₂O + 2 NaCl + H₂O
- C₂H₄O + H₂O → C₂H₆O₂

Add 2x kmol each to ethyl chloride consumption, caustic demand and salt
production, add y to EO consumption and adjust net water by x − y kmol.
Both by-products vanish in the limiting case. No measured selectivities
were found to quantify them.

## OPEN before modelling

- Obtain release tolerances for ethyl DS and hydroxyethyl MS. Verify
  whether the E 230 X limits [3] apply to the E230 G type target.
- Measure reagent efficiencies, side products, recycle losses and excess
  caustic. Identify neutralising acid and resulting additional salt.
- Establish wash-water rate, dissolved salt load, polymer loss and cake
  moisture. Determine drying duty from cake and release specifications.
- Quantify VOC vents from reaction, recovery and drying, including ether.
- Keep isopropanol or tert-butanol slurry processing outside this variant.
  Require separate EHEC evidence for solvent choice, recovery and purge.

## Source register

1. [Nouryon, Bermocoll cellulose ethers](https://www.nouryon.com/products/cellulose-ethers/ehec/).
   Manufacturer route statement, proprietary website, facts only.
2. [EP 0558586 B1, p. 7](https://data.epo.org/publication-server/rest/v1.2/publication-dates/19970108/patents/EP0558586NWB1/document.pdf#page=7).
   Historical grade and test conditions, published patent, no open licence assumed.
3. [Nouryon, E 230 X data sheet](https://www.nouryon.com/globalassets/inriver/resources/pds-bermocoll-e-230-x-en.pdf).
   Current E 230 X specification, proprietary data sheet, facts only.
4. [EP 2268674 A1](https://patents.google.com/patent/EP2268674A1/en)
   and [DK 2268674 T3, paragraph 0059](https://patents.google.com/patent/DK2268674T3/en).
   Feed and charging precedent, published patent family, no open licence assumed.
5. [Kirk-Othmer](https://doi.org/10.1002/0471238961.0305121213011005.a01)
   and [Ullmann’s](https://doi.org/10.1002/14356007.a05_461.pub2).
   Both publisher-controlled, pointers only. No chapter data used.

Exchange names and producer status come from the four library entries
above (repository data under CC BY 4.0).
