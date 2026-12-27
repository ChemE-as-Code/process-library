# Frasch sulfur · defined brief for #1533

**Recommendation: keep Frasch sulfur as a separate, low-priority mining route, and base it on
Poland's closed-water-circuit mines with natural-gas water heating.** Two such mines are
documented as working, so the route is not closed as historical. Next step: a block flow diagram
with a water, heat and sulfur balance. This P3 proposal (parents #306 and #174) reserves no
process ID and claims no maturity, review or design approval.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices.

## Is there an operating reference?

Yes. A 2023 review names Osiek and Basznia II as the only two
mines in the world using the method [1]. The national resource balance reports, for 2024 [2]:

| Mine | Native sulfur, 2024 | Water heating |
|---|---|---|
| Osiek | 293.42 kt, falling | heat bought from the Połaniec power station, about 10 km away [1] |
| Basznia II (deposit Basznia-1) | about 40.65 kt | its own natural-gas boilers [1, 3] |

Together that is 334 kt, or 0.4 % of the 83.9 Mt of sulfur produced worldwide in all forms in
2024 [4]. Whether Mishraq (Iraq) works today was not established.

## Overlap with the library

- **Coverage.** No entry covers mined sulfur. `sulfur-recovery` in
  [coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) is the
  Claus route, and its volume band covers sulfur in all forms, so it must not be read as Frasch
  output.
- **[sulfur-recovery-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1)
  (#623)** makes the same product from H2S that refineries must remove anyway. Frasch sulfur is
  mined on purpose. Same chemical, different origin and different LCA treatment.
- **`sulfuric-acid-1`** is a possible consumer. It should keep its Claus feed as the default.
- **[#1249](https://github.com/ChemE-as-Code/process-library/issues/1249), sulfur dioxide supply:**
  no route overlap; it is a possible consumer (next section).
- **Reusable parts:** `utility-steam-ng-boiler`, `water-softening-1`, and the sulfur handling of
  `sulfur-recovery-1`.

### Overlap check against #1249

Issue #1249 is an open candidate for SO2 supply. It leaves its product open: liquefied merchant SO2 or an
integrated gas stream. Its discovery notes list the routes compared here.

| Route or step in #1249 | Relation to this brief | Owner |
|---|---|---|
| Burning elemental sulfur to SO2 | starts where this brief ends, with liquid sulfur | #1249; the burner inside `sulfuric-acid-1` stays there |
| Roasting pyrite, smelter gas, spent acid | other sulfur sources; no native sulfur | #1249 and the metal and acid entries |
| Burning H2S, or recovering SO2 from flue gas | other feeds; mine H2S is captured, not burned for SO2 | #1249 |
| Reducing SO2 back to sulfur | same product, but made by reaction from a gas | not Frasch; assign with #1249 or #623 |
| Liquefying and storing SO2 | different product | #1249 |

**Result: keep both issues.** They share no main process step and make different products. The hand-over
is liquid sulfur at the mine gate, and transport lies between the two. Three rules avoid double
counting:

- Water heating, melting, bleed-water treatment and mine H2S belong here. Sulfur filtration before
  a burner, combustion, heat recovery and gas cleaning belong to #1249.
- Issue #1249 should accept sulfur from any source. By `S + O2 -> SO2`, 1 t of SO2 needs at least 0.50 t of
  sulfur. At the reference case that would carry 1.6 GJ of mine fuel (0.50 × 3.21).
- Mined sulfur is a sensitivity case for #1249, not its default: `sulfur-recovery-1` already
  supplies sulfur in the library, and mined sulfur is a small share of supply.

Sulfur purity links the two: ash and carbon in dark sulfur affect the burner and the gas. The full
product analysis is still missing (see the gaps below). If #1249 later chooses another product or
route, only its sulfur demand changes, not this boundary.

## Proposed basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t liquid sulfur at the mine gate | same mass basis as `sulfur-recovery-1` |
| Product | 99.98 % S as claimed by the Basznia II operator [3]; about 140 °C | temperature ASSUMED; ash, acidity, organics, H2S open |
| Capacity | 200 kt/a, the output planned for Basznia-1 in 2018 [5]; 8000 h/a, so 25 t/h | hours ASSUMED; five times the 2024 output |
| Geography | south-east Poland | proposed |
| Deposit | 27–36 % S, 17–30 m thick, under 233–276 m of cover [5] | Basznia-1 |
| Make-up water | 10 °C, river or rain water | temperature ASSUMED, analysis open |

**Inside:** water treatment and heating, deaeration, hot-water distribution, production wells, air
compressors, bleed wells, bleed-water treatment and return, H2S capture at the sulfur tanks,
heated liquid storage.
**Reported separately:** forming (granulation), so that liquid sulfur stays comparable with the
Claus product; well drilling and replacement, land subsidence and reclamation.
**Outside:** exploration, transport to customers, fertiliser production.

## How the process works

1. **Prepare water.** Soften make-up and returned bleed water with lime and soda. At Osiek the
   same step binds the sulfur of the dissolved H2S [1].
2. **Heat it.** Indirect exchangers bring it to 160–165 °C at the control station, at about
   0.85 MPa; the working range is 150–175 °C and 0.6–1.2 MPa [5]. Water at 160 °C boils at
   0.62 MPa(a), so pressure must stay above that.
3. **Heat the well.** Hot water goes down for 3 to 5 days before production starts [5]. A new
   field takes far longer: Basznia II needed over 3 weeks to melt sulfur and over 6 months to
   reach a satisfactory heat use per tonne [3].
4. **Melt and lift.** Sulfur melts near 119 °C, sinks through the lighter water to the well foot
   and is lifted by compressed air at up to 3.5 MPa [5].
5. **Bleed.** Relief wells take back 40–70 % of the injected water, normally below 95 °C [5].
6. **Finish.** Separate the lift air, scrub its H2S, store the sulfur hot, load or granulate it.

**Why 160 °C?** Liquid sulfur is thinnest near 157 °C and extremely viscous near 187 °C [5]. Hotter
water would carry more heat but risks blocking the well.

**Why compressed air?** For a 280 m well (ASSUMED), a full column of liquid sulfur (1.78 t/m³ [5])
needs 4.9 MPa at its foot. Injected water supplies 2.5 MPa of static head plus 0.85 MPa, or
3.3 MPa. Without air, the sulfur would stop about 90 m below the surface (friction ignored).

There is no reactor, catalyst or conversion: melting is a phase change. The reactions are in
water treatment, for example:

```text
Ca(HCO3)2 + Ca(OH)2 -> 2 CaCO3 + 2 H2O
CaSO4 + Na2CO3      -> CaCO3 + Na2SO4
H2S + Ca(OH)2       -> CaS (dissolved) + 2 H2O
```

## Heat demand follows the water ratio

The water ratio W is the hot water injected per tonne of sulfur produced. It is the main
indicator of energy use, and it varies with the deposit and with the age of the mine [6, 7].

| Case | W, m³/t S | Bleed water reused |
|---|---|---|
| Osiek, closed circuit, average [8] | 6 | about 4 m³/t |
| Two US anhydrite mines, 1970s [6] | 6.97 and 8.47 | 50 % and 40–60 % |
| Pecos County, Texas, 1960s [9] | 11 to over 22 | partly |
| US Gulf Coast, 1960s [9] | 4.1–45, average 19 | saline, generally not reused [6] |

Source [9] gives US gallons per "ton". It is read here as the long ton used elsewhere in that
report (ASSUMED); short tons would raise those values by 12 %.

**Heat balance.** With injection at 160 °C, make-up at 10 °C and bleed water returned at 70 °C:

```text
gross heat = W · (h160 − h10)
net heat   = gross heat − B · (h70 − h10)       B = bleed water reused, t/t S
fuel       = net heat / 0.87
```

One m³ is taken as 1 t (cold-metered, ASSUMED). If the water was metered hot, at 0.908 t/m³, all
heat values fall by 9 %. The 87 % boiler efficiency (LHV) is the value used in
`utility-steam-ng-boiler`. Fuel is methane at 50.0 MJ/kg.

| Case | W | B | Gross, GJ/t | Net, GJ/t | Fuel, GJ/t | Fuel CO2, kg/t |
|---|---|---|---|---|---|---|
| **Osiek water ratio (reference)** | 6.0 | 4.0 | 3.80 | 2.79 | 3.21 | 176 |
| US anhydrite mine, 50 % reuse | 8.47 | 4.24 | 5.36 | 4.30 | 4.94 | 271 |
| Gulf Coast best, no reuse | 4.1 | 0 | 2.59 | 2.59 | 2.98 | 164 |
| Gulf Coast average, no reuse | 18.6 | 0 | 11.8 | 11.8 | 13.5 | 743 |
| Gulf Coast worst, no reuse | 44.7 | 0 | 28.3 | 28.3 | 32.5 | 1784 |

These are screening values, not mine measurements. They leave out pipe losses, start-up, deaerator
steam, power and upstream gas.

**Check against a real mine.** Osiek's published average is below 4 GJ/t in total, of which up to
about 1 GJ/t comes back with the bleed water [8]. The calculation gives 3.80 and 1.01 GJ/t. The
70 °C return temperature was chosen to match that 1 GJ/t, so only the gross value is an
independent check. At 95 °C return, net heat would fall to 2.37 GJ/t.

**Where the heat goes.** Heating and melting the sulfur itself takes about 0.18 GJ/t, roughly 5 %
of the gross heat. The rest heats rock and pore water, returns with the bleed water, or stays
underground in lost water and surrounding layers. Only the cooling from 160 °C to the
melting point can melt sulfur, so a lean deposit needs much more water. A simple estimate for
10 % porosity, using the heat capacities and the empirical recovery formula in [7]:

| Sulfur in rock | Heat to bring rock to melting, GJ/t S recovered | Minimum W, t/t S |
|---|---|---|
| 15 % | 1.40 | 8.0 |
| 25 % | 0.79 | 4.5 |
| 35 % | 0.56 | 3.2 |

For 25 % S, source [7] estimates about 7 m³/t to start melting. Our lower figure omits losses to
the layers above and below, escaping water and barren limestone.

**At 25 t/h** the reference case means 150 m³/h of hot water, 50 m³/h of make-up (before treatment
losses) and 19.4 MW of net heat.

<details>
<summary>Script for the numbers above</summary>

```python
# uv run --no-project --with coolprop python frasch.py
from CoolProp.CoolProp import PropsSI

def h(t_c):  # water enthalpy at 0.85 MPa(a), GJ/t
    return PropsSI("H", "T", t_c + 273.15, "P", 0.85e6, "Water") / 1e6

GAL_PER_LONG_TON = 3.785411784e-3 / 1.0160469  # to m3/t
CO2 = 44.0095 / 16.0425 / 50.0 * 1000          # kg per GJ LHV of methane
cases = {"Osiek": (6, 4), "US anhydrite": (8.47, 4.235),
         "Gulf best": (1100 * GAL_PER_LONG_TON, 0),
         "Gulf average": (5000 * GAL_PER_LONG_TON, 0),
         "Gulf worst": (12000 * GAL_PER_LONG_TON, 0)}
for name, (w, b) in cases.items():
    gross = w * (h(160) - h(10))
    net = gross - b * (h(70) - h(10))
    fuel = net / 0.87
    print(f"{name}: W {w:.2f} gross {gross:.2f} net {net:.2f} fuel {fuel:.2f} CO2 {fuel * CO2:.0f}")
print("Osiek, 95 C return, net", round(6 * (h(160) - h(10)) - 4 * (h(95) - h(10)), 2))
print("MW at 25 t/h", round(25 * (6 * (h(160) - h(10)) - 4 * (h(70) - h(10))) / 3.6, 1))

# sulfur alone: solid 0.712 kJ/(kg K) [7], melting 1.7175 kJ/mol [7], liquid 1.1 ASSUMED
print("sulfur", round((0.712 * 109.3 + 1717.5 / 32.06 + 1.1 * 40.7) / 1000, 2))

# formation, per t of dry rock: porosity 0.10, solid density 2.5 t/m3 ASSUMED
for p in (0.15, 0.25, 0.35):
    pore = 0.10 / 0.90 / 2.5
    q = (((1 - p) * 0.8374 + p * 0.7117 + pore * 4.1868) * 109.3 + p * 50.242) / 1000
    q /= 0.7 * p - 0.021                       # t S recovered per t of dry rock [7]
    print(p, round(q, 2), round(q / (h(160) - h(119.3)), 1))

# air lift, 280 m ASSUMED: sulfur head, water head, stall depth
ps, pw = 1.78 * 9.81 * 0.28, 0.9076 * 9.81 * 0.28 + 0.85
print(round(ps, 2), round(pw, 2), round(280 * (1 - pw / ps)))
```

</details>

## Comparison with recovered sulfur, per tonne

| Per t liquid sulfur | Frasch reference (screening) | `sulfur-recovery-1` (its README) |
|---|---|---|
| Sulfur source | native sulfur in rock | 1079 kg H2S in refinery acid gas, taken as free |
| Fuel | 3.21 GJ for water heating | 2.82 GJ for the incinerator |
| Steam exported | none | 1888 kWh (6.8 GJ), HP and LP |
| Electricity | not found | 45.2 kWh |
| Sulfur lost | part stays in the ground | 30.4 kg SO2 from the stack |

Fuel per tonne is similar, but the Claus unit also exports more than twice its fuel energy as steam,
because burning H2S releases heat. The comparison is not a ranking: the Claus result depends on
treating acid gas as free and on allocating burdens to steam. Its stack CO2 also includes CO2 that
arrives in the acid gas, so it should not be set against the fuel CO2 above.

## Route alternatives

| Route | Finding | Decision |
|---|---|---|
| Frasch, closed water circuit | used at both working mines; no bleed discharge [1, 8] | **reference** |
| Frasch, open circuit | Polish mines before the 1990s: about 8 GJ/t and saline discharge [8] | sensitivity case |
| Heat from a power station | Osiek; displaces boilers but ties the mine to its supplier [1, 8] | variant |
| Heat from a sulfuric acid plant | patent proposal [10] | idea only |
| Open pit and flotation | two Polish pits, closed in 1971 and 1992, dug 73.0 Mt of ore for 14.7 Mt of sulfur [5], or 5 t/t | historical, excluded |

Sources disagree on the gain from closing the circuit: a halving of heat use in [8], about 30 % in
[1]. Use Osiek's absolute value rather than either percentage.

## Bleed water, emissions and hazards

- **Bleed water** carries salts and sulfide. US salt-dome mines reported 600–1000 ppm sulfide and
  14 000–60 000 ppm chloride; aeration lagoons cut sulfide to 10–40 ppm before discharge [11].
  Other mines used flash or flue-gas stripping [6]. Stripping without capture moves H2S to air.
- **H2S to air:** 0–5 kg/t S as fugitive emission in US data [11]. Main sources are the lift-air
  separation at the sulfur tanks, storage and water tanks [8]. The Polish mines capture it by
  chemisorption [5, 8]; the reagent and its waste are not stated.
- **Solids:** 9–15 kg/t S of lime-softening sludge in US data [11], partly reused in drilling mud.
- **Hazards:** H2S, superheated water, burning sulfur and SO2, sulfur dust during forming, well
  blowouts, ground subsidence, and plugging if any sulfur line drops below 119 °C.
- **Materials:** hot bleed water is too corrosive for ordinary equipment [12]. Alloys, inhibitors
  and oxygen limits are open.

## Simulation basis and gaps

**Components:** H2O, S (as S8), H2S, N2, O2, CO2, Ca²⁺, Mg²⁺, Na⁺, HCO3⁻, SO4²⁻, Cl⁻, CaCO3.
**Methods:** IAPWS-95 for water; liquid sulfur as a separate phase with its own viscosity curve; an
electrolyte model only for water treatment. The deposit should be a specified water ratio, bleed
fraction and return temperature, not a predictive reservoir model.

| Missing | Why it matters |
|---|---|
| Measured gas use and water ratio at Basznia II | the reference combines its boilers with Osiek's water ratio |
| Current Osiek values | the published averages date from 2007 |
| Lift-air flow and total power | electricity use cannot be stated |
| Bleed-water analysis, lime and soda doses | sizes water treatment and sludge |
| H2S capture reagent and efficiency | sets air emissions |
| Full product analysis | suitability for sulfuric acid; carbon content of dark sulfur |
| Well life and sulfur per well | drilling burden per tonne |

## Next deliverable

A block flow diagram with stream table for 25 t/h, closing water, heat and sulfur, run at the
Osiek ratio and at W = 4, 11 and 19 m³/t. Before that, a maintainer should confirm the capacity,
the Polish reference and the liquid-sulfur gate. Project fields and child issues
stay with the maintainers. No 3D work is proposed.

## Source register

Read on 2026-12-27. Facts are restated in our own words and calculations. No open licence was
confirmed for any of these sources, so no text, tables or figures may be copied from them.

1. Kirejczyk, Burchard-Piekutowska, Kopeć (2023), *Przegląd Geologiczny* 71(12), 645–652,
   [PGI](https://www.pgi.gov.pl/dokumenty-pig-pib-all/publikacje-2/przeglad-geologiczny/2023/12-grudzien-3/10241-eksploatacja-polskich-zloz-siarki-metoda-podziemnego-wytapiania/file.html).
   Internet Archive copy; read pp. 645, 647 and 650–652 (Polish).
2. Polish Geological Institute, [mineral resources balance at 31 Dec 2024](https://www.pgi.gov.pl/images/surowce/2024/bilans_2024.pdf),
   chapter 19. Production text on PDF p. 78 read (Polish).
3. Wrona (2023), history of the Basznia II mine, *Przegląd Geologiczny* 71(12), 653–656,
   [PGI](https://www.pgi.gov.pl/dokumenty-pig-pib-all/publikacje-2/przeglad-geologiczny/2023/12-grudzien-3/10242-krotka-historia-powstania-kopalni-siarki-basznia-ii/file.html).
   Internet Archive copy, partly read (Polish). Written from the operator's side; purity is its claim.
4. USGS, [Mineral Commodity Summaries 2026, Sulfur](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-sulfur.pdf). Read.
5. Bokwa, Kasztelewicz (2018), *Górnictwo Odkrywkowe* 6/2018, 51–60,
   [PDF](https://www.igo.wroc.pl/wp-content/uploads/2019/04/GO_6_2018_5_51_60.pdf). Read pp. 52–59
   (Polish). Operating guidelines written before start-up, not measured performance.
6. US EPA (1975), [EPA 440/1-75/059b, Group II](https://www.epa.gov/sites/default/files/2020-02/documents/mineral-mining_dd_vol-2_1975.pdf).
   Frasch section read, PDF pp. 123–133. Scanned text; some table columns unreadable and not used.
7. Nieć, Sermet, Bokwa (2024), *Problemy otworowej eksploatacji złóż siarki*, IGSMiE PAN,
   eISBN 978-83-67606-53-0, [PDF](https://min-pan.krakow.pl/wydawnictwo/wp-content/uploads/sites/4/2025/03/NIEC-i-inni-Problemy.pdf).
   Read §6 in part and §11.4, pp. 75–81 (Polish). Copyright notice of the publisher.
8. Hajdo, Klich, Galiniak (2007), *Górnictwo i Geoinżynieria* 31(3/1), from p. 199,
   [PDF](https://bibliotekanauki.pl/articles/349142.pdf). Read pp. 203–204 and 211–213 (Polish).
   **Main source for water and heat use.**
9. Zimmerman, Thomas (1969), Texas Bureau of Economic Geology, [Geological Circular 69-2](https://store.beg.utexas.edu/files/GC/BEG-GC6902D.pdf).
   Read printed pp. 5 and 25–30.
10. [US 4,123,107 A](https://patents.google.com/patent/US4123107A/en), sulfur mining integrated with
    sulfuric acid. Selected passages read.
11. US EPA, [sulfur sector profile](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-sulf.pdf).
    Read. Its waste data are from a 1980 EPA assessment that was not read.
12. [US 4,157,847 A](https://patents.google.com/patent/US4157847A/en) and
    [US 4,241,953 A](https://patents.google.com/patent/US4241953A/en), underground reuse of hot
    bleed water. Selected passages read.
13. [Ullmann's, Sulfur](https://doi.org/10.1002/14356007.a25_507.pub2). **Not read** in this run;
    known only from the scope notes in the issue. No numbers taken.
14. Library issues [#1249](https://github.com/ChemE-as-Code/process-library/issues/1249) and
    [#623](https://github.com/ChemE-as-Code/process-library/issues/623). Public pages read on
    2026-12-27, used for scope only. The encyclopedia chapters they cite were not read.
