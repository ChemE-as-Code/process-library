# NPK 15-15-15 by the nitrophosphate (ODDA) route

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage (Tier 2) design of a 50 t/h nitrophosphate plant that makes NPK 15-15-15 from phosphate rock and nitric acid. The calcium nitrate that has to leave the acid is converted to ammonium nitrate solution and lime, two co-products for a CAN plant. The flowsheet's material balance is solved by cheme-as-code; a preliminary gate-to-gate LCI is generated from it. Needs cheme-as-code 1.13.0.

## The process

1. **Digestion (DIG).** Moroccan (Khouribga-type) rock dissolves in 60 wt% nitric acid at 70 degC. The off-gas (the rock's CO2, NOx, a little HF) is scrubbed with water, and the quartz is separated and washed as sand for building use.
2. **CNTH crystallisation (CRY).** The liquor is cooled with cooling water and then, in batch crystallisers run in turn, by evaporating the plant's liquid ammonia feed, to 5 degC. Calcium nitrate tetrahydrate (CNTH) crystallises and is filtered off on a belt filter with a nitric acid wash, which goes back to the digesters. The nitrophosphoric acid left has the EFMA booklet's typical CaO/P2O5 of 0.25.
3. **Neutralisation (NEU).** Ammonia neutralises the nitrophosphoric acid to about pH 5 in three stages. The heat boils the slurry down to 12 wt% water; the surplus goes to cooling water.
4. **Granulation (GRN).** Potash, part of the AN solution and a dolomite filler are mixed in. A spherodiser granulates and dries the slurry on air heated to 320 degC by natural gas. Its exhaust and the neutraliser's vapour pass a combined scrubber, as at AMI Linz, whose liquor returns to the neutraliser. A plate bank cooler cools the granules.
5. **Conversion (CNV).** The CNTH is dissolved and converted with ammonia and CO2 to lime (CaCO3) and ammonium nitrate. The excess ammonium carbonate is neutralised with nitric acid. The lime is filtered and washed, and the 65 wt% AN solution is evaporated to 95 wt% in two effects on MP steam.

The sources are the EFMA/Fertilizers Europe BAT booklet No. 7 (2000) and the EU LVIC-AAF BREF (2007), chapter 7 and its rock analyses; AMI Linz, the BREF's nitrophosphate plant of the same size, gives the emission loads of the NPK unit and the energy figures to compare with. Every assumption is in `DESIGN.md`.

## Key numbers (per t of NPK 15-15-15)

| | |
|---|---|
| rock (33.4 % P2O5) | 450 kg (3.00 t per t P2O5; 99.7 % of its P2O5 reaches the NPK) |
| nitric acid 60 wt% | 1151 kg (691 kg HNO3) |
| ammonia | 219 kg |
| CO2 | 154 kg (1.03 t per t P2O5; EFMA: around 1.0) |
| potash | 240 kg |
| dolomite filler (ASSUMED) | 84 kg |
| MP steam (AN evaporator) | 145 kWh (257 kg; BREF: AMI Linz 170, infoMil 310 kg) |
| natural gas | 7.2 kg (100 kWh, LHV; BREF: infoMil 116 kWh, AMI Linz 23 Nm3) |
| electricity | 31 kWh (BREF: infoMil 50, AMI Linz 109) |
| cooling water | 453 kWh |
| AN solution 95 wt% (co-product) | 549 kg (522 kg NH4NO3) |
| lime cake (co-product) | 430 kg (343 kg CaCO3; 2.29 t per t P2O5, EFMA: around 2.2) |
| to air | CO2 43 kg, NOx 0.31 kg, NH3 0.24 kg, F 0.03 kg, dust 0.13 kg |

## What is weak

- **The heats are those of the pure substances.** No property model covers these liquors (nitrates, phosphates, solids). Heats of solution and dilution are left out, and the CNTH heat of crystallisation and CaHPO4's formation enthalpy are assumptions.
- **Several shares are set by hand** to the sources' compositions and emission levels: the crystalliser's yield, the water of the slurry, granules and AN solution, the HF, NOx and ammonia released. A script prints the value each needs; core cannot yet vary them (core#401, #409, #415).
- **The emissions are BAT levels and one plant's loads**, not a model of how they form. The rock's organics and iron, which make the NOx, are not modelled, so N to water from the acid units is far below the EFMA level.
- **The allocation is by fixed shares**, a recorded deviation: NPK 64.5 % and AN solution 35.5 % by their masses, the lime cake 0 as a low-value by-product. No open prices were found for economic allocation, and core makes one dataset per flowsheet, so the conversion cannot yet be subdivided. The AN solution still carries a third of the potash and spherodiser gas that serve only the NPK.
- **Electricity is incomplete**: rock handling, product screening, coating, conveying, storage and compressed air are a declared cut-off without an amount, which is why 31 kWh/t lies below the BREF's 50 and 109 kWh/t.
- The spherodiser's air comes from its heat balance and is a quarter of AMI Linz's gas volume; its gas use is below AMI Linz's.
- The dolomite filler stands for every product component the model leaves out.

## Linking

The product has the registry slug `npk-fertilizer`; no library plant consumes it yet. Nitric acid links to `nitric-acid-1`, ammonia to `ammonia-1` and potash to `potassium-chloride-1` (`lca/mappings.yaml`). Phosphate rock, the dolomite filler and the CO2 (ammonia-1 vents its CO2, carbon-capture-1's is dense-phase pipeline CO2) are reported gaps.

The co-products are the AN solution (registry grade `ammonium-nitrate/solution-95`, counted by the mass of the 95 wt% solution) and the lime cake (`calcium-carbonate`). The AN solution shares the burden with the NPK; the lime cake, a low-value by-product, takes none (D-012). Neither links to the supply of AN or limestone (ADR 0042). They are meant for CAN production, but nothing links them yet: `ammonium-nitrate-1`'s CAN dataset (`calcium-ammonium-nitrate-granulation`, hand-written at Tier 1 beside its Tier 2 AN prills) makes its own AN solution and takes limestone. A CAN plant of a nitrophosphate complex taking these co-products is an open input.

## Not counted yet

Coating, product handling and its dust; rock handling; the rock's trace metals; fugitive and tank emissions; the particulates of the acid units; the cooling-water pumps (in the cooling-water proxy). The full list is in `lca/lca.yaml` (cut-off and emission exclusions) and `DESIGN.md` (open inputs).
