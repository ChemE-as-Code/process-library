# Aluminothermic ferrotitanium from ilmenite

[Candidate #840](https://github.com/ChemE-as-Code/process-library/issues/840) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Library priority **P3**

Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review: **not assessed**.

Target **ФТи35С8** for steel alloying. The supplier [B] lists 28–40% Ti,
at most 14% Al and at most 8% Si by mass. The recovered metal in [A],
Table 5, sample 1 passes those screens at 30.2% Ti, 9.5% Al and 1.1% Si
(58.0% Fe). Release remains **OPEN** pending the other impurity limits
and buyer acceptance of the physical form. Deployment of this recipe is unverified.

## Route screen

| Route | Demonstrated scale and evidence | Verdict |
| --- | --- | --- |
| Full batch of ilmenite, recycled aluminium, lime and sodium chlorate in a hooded brick hearth | Laboratory, 6.000 kg charge to 1.917 kg alloy [A], experimental method and Table 5, sample 1 | **Selected** for paired input and output weights at the lowest powder charge tested in that series |
| Same hearth with extra aluminium | Laboratory, 2.191 kg alloy at 11.2% Al [A], Table 5, sample 4 | **Variant** with more aluminium retained in the product |
| Unboosted ilmenite thermite | Laboratory control, approximately 6 kg series, no recovered alloy [A], Table 3 and Fig. 9 discussion | **Rejected** for insufficient heat |
| Fed-charge pot for this grade | **OPEN**. No matched FeTi campaign identified | **Rejected** pending feed schedule and yield |
| Aluminosilicothermic ferromolybdenum | Four test heats of 2365 kg each [F]. Sand-bed configuration **OPEN** | **Rejected** as overlap with `processes/ferromolybdenum-1` |
| Aluminium reduction of silica in molten slag | Pilot, 459 kg charge calculated as 109 + 175 + 87.5 + 87.5 kg [D], Table 1 | **Rejected** because the outlets are silicon alloy and calcium aluminate |

The supplier reports 100–150 t/month for its broader FeTi 30 line [B].
Neither that figure nor the scrap remelting route in [A], introduction,
establishes industrial throughput for the selected batch. Arc smelting and
rail welding fall outside the oxide-to-FeTi thermite boundary.

The checkout has `processes/silicon-metal-1` for submerged-arc silicon.
`processes/ferroniobium-1` is absent, but [#785](785-ferroniobium.md)
already scopes ferroniobium. [#1472](1472-chromium-metal.md),
[#1592](1592-ferroboron-boron-master-alloys.md) and [#799](799-vanadium.md)
cover chromium, boron alloys and the vanadium chain respectively.
The [manganese metal brief](1649-manganese-metal.md) also covers an
aluminothermic variant. No ferrotitanium production entry was found in either directory.

## Gate and material checks

| Item | Reference case |
| --- | --- |
| Functional unit | 1 kg cooled, separated bulk alloy at the sample 1 assay above, before sizing |
| Inside | Purchased feed preparation and mixing, batch reduction, cooling, metal and slag separation, hood exhaust to the gas treatment interface [A], Figs. 7–8 and experimental method |
| Outside | Mining, concentration, aluminium recycling, reagent production, exhaust treatment, slag processing, crushing, packing and steelmaking |
| Plant scale | **OPEN** pending cycle time, parallel hearth count and finishing losses |

**Calculated** from [A], Table 5, sample 1. Dividing each charge by
1.917 kg gives 3.6273/1.917 = 1.8922 kg concentrate, 1.4259/1.917 =
0.7438 kg recycled powder, 0.6011/1.917 = 0.3136 kg lime and
0.3457/1.917 = 0.1803 kg chlorate per kg alloy.

**Calculated ideal check.** Using rounded atomic weights [C] in g/mol,
FeTiO₃ = 55.845 + 47.867 + 3 × 15.999 = 151.709 and
Al₂O₃ = 2 × 26.982 + 3 × 15.999 = 101.961.
For FeTiO₃ + 2 Al → Fe + Ti + Al₂O₃, the metal basis is
55.845 + 47.867 = 103.712 g. Per kg ideal combined metal this gives
151.709/103.712 = 1.463 kg ilmenite, 53.964/103.712 = 0.520 kg Al
and 101.961/103.712 = 0.983 kg pure alumina slag.

At 298.15 K the calculated standard reaction enthalpy [E] is
−1675.7 − (−1232.0) = −443.7 kJ/mol, or −443.7/103.712 =
−4.28 MJ/kg ideal metal. On the recovered Ti basis alone this corresponds
to −443.7 × 0.302/47.867 = −2.80 MJ/kg sample alloy.
This excludes alloy formation, side reactions, heating and fusion.
The unboosted trial failed [A], Fig. 9. Sodium chlorate supplies additional
oxidizing capacity for exothermic Al oxidation. Adiabatic temperature,
net batch heat and utility demand remain **OPEN**.

**Calculated comparison on equal contained Ti.** Ideal Al demand is
0.302 × 53.964/47.867 = 0.340 kg/kg alloy. At ≥95% Al [A], materials
section, the powder supplies ≥0.7438 × 0.95 = 0.707 kg Al, at least
0.707/0.340 ≈ 2.08 times that benchmark. This ratio does not imply a twofold
Al excess. [A], sections 4.2–4.3 and Table 5, defines the 1425.9 g of
recycled Al in sample 1 as one equivalent for the reducible oxides in
the charge. **Calculated** demand for ilmenite, Fe₂O₃, chlorate and SiO₂
totals about 1.38 kg Al per batch against at least 1.4259 × 0.95 ≈
1.35 kg supplied. The alloy retains 0.095 kg Al/kg alloy. Net Al
oxidized is **OPEN**.

**Ti recovery.** [A], Eq. (2), p. 9, defines recovery as Ti in alloy /
(Ti in alloy + Ti in slag). On this basis, sample 1 at one equivalent
of Al gave 60.6% ([A], section 4.3 and Fig. 11).

**Calculated** on a feed-Ti basis, recovery is
0.302/(1.8922 × 0.8731 × 47.867/151.709) = 57.9%, assuming the
87.31% ilmenite in [A], Table 2, carries all feed Ti. Per batch,
the alloy contains 1.917 × 0.302 ≈ 0.579 kg Ti. Eq. (2) therefore
implies 0.579 × (1/0.606 − 1) ≈ 0.376 kg Ti in slag. Of the roughly
0.999 kg feed Ti, about 0.044 kg (4%) remains unaccounted for.

**Slag check.** The calculated charge remainder is 6.000/1.917 − 1 =
2.130 kg/kg alloy before ignition material, air exchange and refractory
pickup. It includes losses to the hood. Slag weight and direct slag assay
are **OPEN**. Weigh slag and captured dust separately and assay alumina,
lime, residual Ti and Fe before assigning a coproduct credit. The 30 wt% CaO
binary slag design in [A], Fig. 9 discussion, applies to the Table 3
booster series. Sample 1 used CaO at 16.6 wt% of concentrate ([A],
section 4.3).

## Sources and reuse

- [A] [Choi, Chang, Ryu, Nam and Kim, Metals 10, 1493 (2020)](https://doi.org/10.3390/met10111493),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Experimental facts normalized here. No proprietary equilibrium outputs used.
- [B] [UralSpecSplav, ferrotitanium](https://uralspecsplav.ru/ferrotitanium-30/),
  opening production statement and ФТи35С8 listing. Supplier facts only, no open licence assumed.
- [C] [CIAAW, abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm),
  Fe, Ti, O and Al entries. Rounded scientific facts only, no redistribution rights assumed.
- [D] [Zhu et al., SisAl pilot study](https://doi.org/10.1021/acssuschemeng.4c05326),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Charge summed here.
- [E] [Robie and Hemingway, USGS Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf),
  pp. 174 and 235, corundum and ilmenite formation enthalpies. US federal work, public domain in the US.
- [F] [RU 2506338 C1](https://patents.google.com/patent/RU2506338C1/en), example 1 via the ferromolybdenum design, source S3. Patent facts only, no licence implied.
