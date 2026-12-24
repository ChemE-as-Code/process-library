# Hydrogen by PEM water electrolysis (hydrogen-pem-electrolysis-1)

Hydrogen from water and electricity in proton exchange membrane (PEM) electrolysers operated at
differential pressure, so the hydrogen leaves at 30 bar without a compressor. A concept-stage
design of the [ChemE-as-Code process library](https://github.com/ChemE-as-Code/process-library),
issue [#117](https://github.com/ChemE-as-Code/process-library/issues/117), and the library's
producer of electrolytic hydrogen for the e-fuel processes (e-methane-1, e-fuels-1); not
reviewed.

## The plant

| | |
|---|---|
| Stacks | 100 stacks of 280 cells of 1000 cm2, 2 A/cm2, 80 C; 1.996 V per cell, the lifetime average of the US DOE's 2022 status stack (1.9 V at the beginning of life, 4.8 mV per 1000 h, 40 000 h); 111.8 MW DC through transformer-rectifiers at 95 % |
| Pressures | cathode 3.1 MPa(a), anode near atmospheric |
| Crossover | 1.3 % of the hydrogen the current makes crosses the membrane; three quarters of it (ASSUMED) is oxidised back to water by the membrane's recombination layer, a quarter leaves with the oxygen (0.65 vol% H2 in O2); 0.3 % leaves dissolved in the recovered water |
| Anode loop | water tank, circulation pump (183 times the water consumed), air-cooled radiator for the 23.8 MW of stack heat (6.1 K rise), mixed-bed ion-exchange polisher |
| Hydrogen processing | high-pressure water separator at 80 C, chiller and knock-out at 30 C, low-pressure degassing of the recovered water, palladium deoxo bed, two-bed TSA dryer with a closed regeneration loop |
| Hydrogen | 2070.5 kg/h (49.7 t/d), dry, about 5 ppm O2 (at least 99.999 mol%), 3000 kPa(a) |
| Electricity | 57.31 kWh per kg of hydrogen (AC): 56.83 to the rectifiers, 0.49 for the balance of plant; at the beginning of life 54.58 (the DOE gives 57.5 on average and 55.2 at the beginning of life, Wang et al. 55.3) |
| Water | 9.35 kg of demineralised water per kg of hydrogen, from demineralised-water-1 (about 13 kg of raw water with its reject) |
| Oxygen | 7.99 kg per kg of hydrogen, vented with 3.3 g of hydrogen and water vapour; no buyer at the generic site |
| Stack replacement | every 40 000 h, per kg of hydrogen: 0.68 mg iridium, 0.57 mg platinum, 0.40 g titanium and 14 mg PFSA membrane (status loadings of 2 mg Ir and 1 mg Pt per cm2, N117), counted as bought with no credit for recovery (D-014) |
| Screening carbon footprint | 0.63 kg CO2-eq per kg of hydrogen on onshore wind under a power purchase agreement (IPCC AR5 life cycle median, 11 g CO2eq/kWh), 0.65 with the stack metals in the Atlas build (iridium 6 g); 19.1 on the German and 12.1 on the EU-27 grid of 2025 (Ember). Climate change only; the vented hydrogen (6.3 g/kg) has no factor in the method used and the water is linked only in the Atlas build |

## How it is modelled

`cheme process cell` balances the stacks (Faraday's law, the DC power counted once);
`cheme process propagate` computes the water tank, the separators and the deoxo bed;
`scripts/balance.py` gives what core has no model for: the crossover and recombination, the
water dragged through the membrane and the hydrogen dissolved in it (Henry's law), the water
vapour in every gas (IAPWS-95), the stack heat, every cooler's duty and the electricity of each
balance-of-plant item, and compares the result with the sources. Not modelled: part load and
turndown, start-up, the stacks' degradation over time (the voltage is the lifetime average), the
the plant's materials; the stack replacement is booked as consumables in the LCI (DESIGN.md D-014). Every decision, source and limit is in
[DESIGN.md](DESIGN.md).

## Files

| file | what |
|---|---|
| `process.yaml` | the Atlas manifest |
| `process/design-basis.yaml` | what the plant must do |
| `process/materials.yaml`, `process/reactions.yaml`, `process/cells.yaml` | components, water splitting and the deoxo reaction, the electrolysis cells |
| `process/flowsheet.yaml` | the flowsheet with closed balances; `process/BFD.xml` and `process/PFD.xml` are generated from it |
| `scripts/balance.py` | what core cannot calculate (`cheme run scripts/balance.py`) |
| `equipment/equipment-list.yaml` | the equipment of the PFD |
| `lca/` | goal and scope, the LCI dataset, the screening results and scenarios |

## Checks

```sh
cheme validate
cheme process cell
cheme process propagate --check
cheme process build
cheme assess lca --check
cheme assess lca-scenarios --check
cheme check --stage concept
```

Sources: Wang, Star and Ahluwalia (2023), Energies 16, 4964 (CC BY 4.0); US DOE Hydrogen Program
Record 24005 (2024) and the DOE's PEM electrolysis technical targets; IRENA (2020), Green
Hydrogen Cost Reduction; IPCC AR5 WGIII Annex III; IAPWS-95 and ideal-gas data through the
`chemicals` and `thermo` packages. Attributions in [NOTICE.md](NOTICE.md). Data and design under
CC BY 4.0.
