---
stage: design-brief/v1
issue: 1195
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
  target: present
---
# Nickel compounds · battery-grade nickel(II) sulfate hexahydrate

**Unreviewed discovery brief · P3** · no process ID reserved
[Issue #1195](https://github.com/ChemE-as-Code/process-library/issues/1195) · parent #306 · coverage #174

Buy refined nickel briquettes, dissolve them in aqueous sulfuric acid and sell washed
NiSO4·6H2O crystals. The [NMC811 cathode chain](1112-cathode-active-materials.md)
redissolves the salt for precursor coprecipitation. Commercial deployment of this
specific combination of feed, process and grade remains unverified.

## Product specification

Use the Primobius battery-grade target [1] for the finished crystals. Nickel must
be at least **22.0 wt%**. The following maxima apply individually in mg/kg of product [1].

- Cd 2 and Hg 3.
- Cr, Cu, Fe and Zn each 5.
- Ca, Mn and Pb each 10.
- Co, Mg and Na each 50. Water-insoluble matter also has a limit of 50.

Select **α-NiSO4·6H2O** as the crystal form (ASSUMED). The assay alone cannot
identify the phase. Check by powder X-ray diffraction after drying. In acid-free
liquor, cooling below about 32 °C favours heptahydrate [3]. Residual acidity and
magnesium in recycled liquor need testing before fixing the crystallisation window.

## Functional unit and boundary

Deliver **1 t of hexahydrate crystals** at the chemicals plant gate, including
bound water and excluding packaging. Production starts downstream of nickel-metal
refining. [Primary nickel](786-primary-nickel.md) ends at matte,
[ferronickel](1623-ferronickel.md) supplies an iron alloy and
[carbonyl refining](1624-nickel-carbonyl-refining.md) produces refined metal.
All three operations are outside the gate. Purchased briquettes enter directly,
with no assumed link to a particular refinery.

Dissolve the briquettes in two stages, using fresh metal in the second stage
to consume residual acid [2]. Collect hydrogen separately. Filter the liquor,
check dissolved impurities, concentrate by evaporation, seed with the α phase,
centrifuge, wash and dry off surface moisture before packing (ASSUMED sequence
after dissolution, informed by [1, 3]).

## Ideal balance per tonne

The dissolution reaction [2] and crystal formation give

```text
Ni + H2SO4 → NiSO4(aq) + H2
NiSO4(aq) + 6 H2O → NiSO4·6H2O(s)
```

Using [4], the hydrate molar mass is 262.8394 kg/kmol. One tonne contains
3.8046 kmol, hence **22.33 wt% Ni** and **411.24 kg of crystal water**.
All stream masses below are calculated from these reactions and the following
ASSUMED basis. Treat the briquettes as pure nickel, consume one net mole of
acid per mole of nickel, recover all nickel and supply 1,000 kg of total water
including acid dilution and washing. Ignore free moisture in the product.

| Gate stream | In (kg) | Out (kg) |
|---|---:|---:|
| Nickel | 223.31 | |
| Sulfuric acid as pure H2SO4 equivalent | 373.13 | |
| Water | 1,000.00 | |
| Hexahydrate | | 1,000.00 |
| Hydrogen | | 7.67 |
| Water removed by evaporative crystallisation and drying | | 588.76 |
| Total before stream rounding | 1,596.43 | 1,596.43 |

The ASSUMED water removal is the difference between feed water and bound
water. The split between evaporator and dryer is **OPEN**. Return mother liquor
and wash filtrate to concentration with zero purge in the ideal balance
(ASSUMED). Internal circulation cancels at the gate.

## Open points

- Obtain briquette, acid and water assays. Measure impurity partitioning into
  crystals and wash liquor. Size a bleed to nickel recovery followed by effluent
  treatment (ASSUMED route) and recalculate nickel losses and acid demand.
- Confirm phase retention through storage, buyer acceptance and the need for
  dissolved-metal removal. Qualify hydrogen handling and dust collection at packing.
- **Energy OPEN** pending liquor concentration, evaporation duty, heat recovery
  and cake moisture measurements. Verify plant-scale operation independently.

## Source register and reuse

1. [Neometals, Primobius nickel sulfate results, p. 3, Table 1](https://company-announcements.afr.com/asx/nmt/963bc0dd-7dbd-11ee-96c6-062f0fa77c20.pdf#page=3).
   Public company disclosure, no open licence assumed. Specification facts only.
   The reported recycling trial does not qualify the briquette route.
2. [JP2020100519A, first dissolution tank and equation 1](https://patents.google.com/patent/JP2020100519A/en).
   Published patent, technical facts only. No rights to practise inferred.
3. [The Effect of Reaction Conditions and Presence of Magnesium on the Crystallization of Nickel Sulfate](https://doi.org/10.3390/cryst11121485).
   Crystals (2021), CC BY 4.0. Phase behaviour and experimental methods only.
4. [CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm).
   Public reference, numerical facts only, no redistribution licence assumed.
   Calculation uses H 1.008, O 15.999, S 32.06 and the [full nickel value](https://ciaaw.org/nickel.htm) of 58.6934.
