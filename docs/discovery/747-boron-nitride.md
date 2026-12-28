# Hexagonal boron nitride powder · discovery brief [#747](https://github.com/ChemE-as-Code/process-library/issues/747)

[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Discovery brief only, unreviewed, maturity not assessed, no ID reserved.

## Product and battery limits

Stop at dry, classified **hexagonal BN (hBN) powder**. Saint-Gobain confirms
commercial hBN powder manufacture [2]. Its product range establishes the
market boundary only. The proposed grade is a screening target, independent
of any supplier specification.

**ASSUMED** dry release limits are ≥99.9 wt% BN, ≤0.10 wt% residual B₂O₃
and ≤0.10 wt% total oxygen, passing a 45 µm sieve (cut selected from [3],
paragraph 0073). This cut controls oversize, not median platelet diameter.
Require X-ray diffraction confirmation of crystalline hBN before release.
Crude turbostratic material is an intermediate. Acid-extractable boron in
[3], paragraph 0071, cannot by itself establish either oxide or oxygen content.

Start with purchased boric acid, melamine, nitrogen, water and utilities.
End at powder, furnace gas, dryer vapour and boron-bearing filtrate.
Exclude hot pressing and HIP because densification makes shaped parts.
High-pressure conversion to cubic BN abrasive (#768), wurtzite conversion
and pyrolytic BN deposition from BCl₃ and NH₃ by CVD each require separate
boundaries. Exclude grit finishing and tool fabrication.

## Route and variants

Select **boric acid and melamine**. Kawasaki demonstrates this feed pair
with ammonia present and subsequent nitrogen firing [4]. Tokuyama names
boric acid as an alternative and demonstrates a nitrogen furnace and powder
finishing train with oxide and melamine [3]. This combination avoids a
separate mineral carrier removal step. The acid substitution under nitrogen
and the proposed grade remain to be demonstrated together.

1. Blend and heat under N₂ for nitridation and crystallisation. Tokuyama's
   oxide example holds at 1000 °C for 4 h and 1750 °C for 4 h [3, 0072].
2. Break up furnace cake in a mill. Wash with hot pure water to hydrate
   and dissolve residual oxide as boric acid, filter, dry and sieve.
   The example uses water, dries at 200 °C and screens at 45 µm [3, 0072].
   Hot washing and filtration are **ASSUMED**. Control intermediate washing
   because excessive extraction can affect the next firing [3, 0043].
3. Retain the separate N₂ heat treatment (1950 °C for 6 h in [3, 0073]).
   Allow a final polishing wash [3, 0050], filtration and drying before
   final classification. Return oversize for gentle milling and rescreening.

These are example conditions for the oxide train. **OPEN** for the selected
acid feed are furnace temperatures, residence times and scale-up.

Compare direct ammoniation, B(OH)₃ + NH₃ → BN + 3 H₂O, with carrier
separation and ammonia recovery still to be specified. A urea alternative
has the ideal net reaction B(OH)₃ + CO(NH₂)₂ → BN + CO₂ + NH₃ + 2 H₂O.
Kawasaki's borax/urea example [4, 0081] adds a sodium wash burden.
Neither variant contributes streams to the reference balance.

## Screening balance

Basis **1 tonne of dry powder**. Formula masses in kg/kmol calculated
from rounded atomic weights [5] are B(OH)₃ 61.831, C₃H₆N₆ 126.123,
BN 24.817, B₂O₃ 69.617, CO₂ 44.009, NH₃ 17.031, H₂O 18.015 and
urea 60.056.

Use the following idealised atom balances. The gas split is **ASSUMED**
for bookkeeping and cannot size emissions controls.

- 2 B(OH)₃ + C₃H₆N₆ → 2 BN + 3 CO₂ + 4 NH₃
- 2 B(OH)₃ → B₂O₃ + 3 H₂O for the remaining feed boron
- B₂O₃ + 3 H₂O → 2 B(OH)₃ in the wash

**ASSUMED** 95% of feed boron becomes BN with complete solids recovery.
At the grade limit, 999 kg BN gives 40.25466 kmol BN. Divide by 0.95
for acid feed and charge half the BN kmoles as melamine. This supplies
three N atoms per incorporated B (200% excess over retained N), with
zero excess melamine over the written reaction. N₂ passes through unchanged
and cancels. Retain 1 kg oxide in the powder, accounting for 0.689 kg
oxygen with no other impurities assumed.

**ASSUMED** combined wash water is 5000 kg, including 500 kg free water
evaporated from the cakes. Of 73.748 kg oxide formed, 72.748 kg oxide
equivalent leaves dissolved in the filtrate, carrying **22.59 kg B**.
Hydration transfers water within the liquor. No recovery credit is taken.

| Stream | In (kg) | Out (kg) |
| --- | ---: | ---: |
| Boric acid | 2619.985 | |
| Melamine | 2538.520 | |
| Wash water | 5000.000 | |
| Classified powder | | 1000.000 |
| Furnace CO₂ | | 2657.351 |
| Furnace NH₃ | | 1371.154 |
| Furnace water | | 57.252 |
| Wash liquor | | 4572.748 |
| Dryer vapour | | 500.000 |
| **Total** | **10158.505** | **10158.505** |

In minus out = **0.000 kg**. Extra digits show arithmetic closure only.

## Library overlap

Checkout searches found no boric acid or borax producer (#772).
Boric acid occurs in references for `processes/dodecanedioic-acid-1`.
`processes/ammonia-1` could supply the ammoniation variant.
`processes/silicon-carbide-1` is a furnace neighbour. [Silicon nitride
powder](1471-silicon-nitride-powder.md) and [aluminium nitride](1625-aluminium-nitride.md)
are briefs only. No boron nitride match in `coverage.yaml` or `lci/`.

## OPEN before modelling

- Verify phase, assay, carbon, oxide, total oxygen and particle distribution
  on the same batch. Measure conversion, volatilised boron, fines and reject losses.
- Measure wash temperature, extraction by stage, cake moisture and liquor
  treatment or boric acid recovery.
- Establish N₂ flow, furnace loading, cycle losses and electricity (kWh/t)
  including drying and milling. Off-gas treatment is **OPEN** pending
  measured gas speciation, entrained dust and ammonia recovery trials.

## Source register

1. [Ullmann, Boron Carbide, Boron Nitride, and Metal Borides](https://doi.org/10.1002/14356007.a04_295.pub2), section 2. Discovery identity only.
2. [Saint-Gobain Boron Nitride](https://www.bn.saint-gobain.com/), manufacturer overview and Powder Solutions. Commercial form and distinction from machinable ceramics.
3. [Tokuyama, US20260274669A1](https://patents.google.com/patent/US20260274669A1/en), paragraphs 0036, 0042–0043, 0050, 0071 and Example 1, 0072–0073. Feed options, washing, assay basis, furnace holds, milling, drying and classification.
4. [Kawasaki, EP0170817B1](https://patents.google.com/patent/EP0170817B1/en), Examples 13–14 and Comparative Example 3, paragraphs 0080–0081 and 0083. Acid/melamine precursor, borax variant and separate nitrogen firing.
5. [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), H, B, C, N and O rows. Arithmetic basis rounded to 1.008, 10.81, 12.011, 14.007 and 15.999 respectively.
