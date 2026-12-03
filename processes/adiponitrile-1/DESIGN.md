# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Adiponitrile (ADN) by electrohydrodimerisation of acrylonitrile, issue
ChemE-as-Code/process-library#673, a continuous Tier 2 entry of the library (coverage rank 147, set at the batch-8 integration).
Concept stage: design basis, balanced BFD/PFD solved by core, the cells' Faraday balance,
duties, equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout,
HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 13392768 with the core pin 1.13.0. Core 1.13 solves
design specifications with component separators (core ADR 0070) and tear streams (ADR 0060), and
gives an electrochemical cell's Faraday balance from a specified current, voltage and current
efficiencies (`process/cells.yaml`, ADR 0023). This entry uses all three. Templates:
`hexamethylenediamine-1` (structure, balance-output script), `sodium-chlorate-1` (an undivided
cell with side reactions in `cells.yaml`). Requires cheme-as-code 1.13 (plant.yaml).

Before modelling, the library was searched for adiponitrile as a co-product or intermediate
(`processes/*/process.yaml`, `lca/`): no entry makes it. `hexamethylenediamine-1` consumes it
(feed:ADNF, an Atlas gap until this entry) and, through the diamine, `polyamide-66-1`. A
dedicated entry is therefore the only way to close the chain.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, Wikipedia, the publisher's open-access page, the data
packaged in `chemicals` and `thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 789 442 A, K. Nakagawa, Y. Nagamori (Asahi Kasei Kogyo), priority JP 61-256883 of 1986-10-30: Method for producing adiponitrile, https://patents.google.com/patent/US4789442A/en | undivided cells (Example 1: three in series, 2 mm polyethylene spacer, electrodes 1 cm x 90 cm), lead alloy cathode (at least 99 % Pb, up to 1 % Cu and Te), nickel steel anode; an emulsion of 80 wt% aqueous phase (about 2 wt% acrylonitrile, 0.04 mol/L ethyltributylammonium phosphate, about 10 wt% potassium phosphate, about 3 wt% potassium borate, pH 7.8) and 20 wt% organic phase (about 28 wt% acrylonitrile, 50 wt% adiponitrile, 5 wt% by-products, 12 wt% water, 0.1 mol/L of the salt); 55 C, 20 A/dm2 (30 in Example 4), 1.5 m/s; general ranges 20-75 C, 0.05-70 A/dm2, 0.1-4 m/s, 0.1-5 mm; adiponitrile yields 88.5-89.5 % in Examples 1 to 4 and 88.1-89.5 % in the comparative examples; hydrogen 0.10-0.14 vol% of the gas in Examples 1 to 4 (0.08-0.31 vol% with the comparative examples); corrosion of the lead-alloy cathode 0.24, 0.31 and 0.51 mm/yr in Example 1's three cells and 0.24-1.07 mm/yr across Examples 1 to 4 (no anode corrosion is reported); the oxygen evolution rate over the electrolyte flow rate (Vg/Vl) 0.035, 0.070, 0.104 at the outlets of the three cells in series (Example 1; read here as standard litres of oxygen per litre of emulsion, ASSUMED); propionitrile and the tricyanohexane named as by-products, no amounts; a decanter separates the organic phase, which is distilled for adiponitrile and the unreacted acrylonitrile; the aqueous phase returns through a chelate resin (iron, lead); no cell voltage or energy figure | read (Google Patents); patent, facts only | D-001, D-003 to D-006 |
| SRC-2 | US 3 898 140 A, J. H. Lester, J. S. Stewart (Monsanto), priority 1973-08-06: Electrolytic hydrodimerization process improvement, https://patents.google.com/patent/US3898140A/en | undivided cells preferred; carbon steel anodes, cadmium (or lead) cathodes; gap usually 1.5-6.2 mm; velocity preferably 0.9-2.4 m/s; 40-65 C; sodium phosphates 9-12 % with a quaternary ammonium cation and EDTA; cell voltage about 3.8 V at about 0.16 A/cm2 (Example I), 4.5 V at 0.23 A/cm2 with a 3.18 mm gap (Example II), 4.25 V at 0.22 A/cm2 with a 2.72 mm gap (Example VI); selectivity of acrylonitrile to adiponitrile 88-89 % (Example X, hexamethylenebis(ethyldibutylammonium), 330 h) and 87-88 % (Example XI); hydrogen in the cell gas below 2 % on average in Example X; the current lost to hydrogen is 50 x %H2 / (100 - %H2) per cent | read (Google Patents; part of the machine text garbled, e.g. exponents); patent, facts only | D-004, D-006, benchmark |
| SRC-3 | US 4 306 949 A, C. R. Campbell, C. J. H. King, M. H. Luca (Monsanto), priority 1979-12-19: Electrohydrodimerization process, https://patents.google.com/patent/US4306949A/en | undivided cell, cadmium cathode, steel anode; the cell effluent let down through an off-gas separator and a decanter; the organic portion distilled for the hydrodimer, the aqueous portion recycled with acrylonitrile and electrolyte make-up and a purge | read (Google Patents, first 100 000 characters); patent, facts only | D-005, D-007 |
| SRC-4 | Blanco, D. E.; Atwi, R.; Sethuraman, S.; Lasri, A.; Morales, J.; Rajput, N. N.; Modestino, M. A. (2020) Effect of Electrolyte Cations on Organic Electrosynthesis: The Case of Adiponitrile Electrochemical Production. J. Electrochem. Soc. 167, 155526, doi:10.1149/1945-7111/abc766 | the EHD the largest organic electrosynthesis in industry (more than 500 kt/a of adiponitrile); propionitrile and hydrogen evolution the competing cathodic reactions, water the proton source; 1,3,6-tricyanohexane a by-product; lab selectivities up to 93 % on cadmium at 20 mA/cm2 | read (IOPscience, CC BY 4.0); facts only | D-001, D-004 |
| SRC-5 | Wikipedia, Adiponitrile, https://en.wikipedia.org/wiki/Adiponitrile | the two routes: nickel-catalysed hydrocyanation of butadiene (most of the output; pentenenitriles, isomerisation, 2-methylglutaronitrile by-product) and the electrolytic hydrodimerisation of acrylonitrile (Monsanto), 2 CH2=CHCN + 2 e- + 2 H+ -> NC(CH2)4CN; about 1 Mt in 2005; density 951 kg/m3, melting point 1-3 C, boiling point 295 C, flash point 93 C, autoignition 550 C, explosive limits 1.7-5.0 %, H301, H315, H319, H330, H335 | read; CC BY-SA, facts only | D-001, D-009 |
| SRC-6 | processes/acrylonitrile-1, asu-1, hexamethylenediamine-1 (this library) | the acrylonitrile feed's grade (99.75 wt%, 0.21 wt% water, 0.04 wt% acetonitrile, product ACNP) and acrylonitrile-1's hydrogen cyanide co-product (product HCNP, 0.036 kg per kg of acrylonitrile); asu-1's gaseous nitrogen (product GANP, 99.97 mol%, 9 bar(a)); the consumer's pure adiponitrile at 298 K (hexamethylenediamine-1 S1) | library, internal | D-001, D-003, D-010 |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | formation enthalpies: acrylonitrile liquid +147.1, adiponitrile liquid +85.1, propionitrile liquid +15.5 kJ/mol (CRC), water liquid -285.825 kJ/mol (ATcT); the trimer (CAS 1772-25-4) only Joback's estimates (ideal-gas formation +260.27 kJ/mol, boiling point 711.3 K, melting point 371.2 K); normal boiling points acrylonitrile 350.35 K, propionitrile 370.45 K, adiponitrile 568.15 K (CRC); liquid heat capacities at 328 K by DADGOSTAR_SHAW (AN 87.3, ADN 192.6, PN 104.7, trimer 280.1 kJ/(kmol K)), water 75.4 (IAPWS-95); heats of vaporization: acrylonitrile 32.55 kJ/mol at 316 K and 31.36 at 344 K, propionitrile 35.00 and 33.29 (DIPPR_PERRY_8E), water 43.22 and 41.99 (IAPWS-95), adiponitrile 61.66 kJ/mol at 446 K (MORGAN_KOBAYASHI); vapour pressures: adiponitrile (LANDOLT) boils at 445.9 K at 3 kPa, 460.8 K at 5 kPa, 521.8 K at 30 kPa; acrylonitrile (DIPPR_PERRY_8E) 7.1 kPa at 283 K, 47.9 kPa at 328 K; acrylonitrile/propionitrile vapour-pressure ratio 1.91 at 344 K, 1.88 at 350 K, 1.78 at 370 K (propionitrile WAGNER_MCGARRY); steam saturation 537.1 K at 5000 kPa and 412.0 K at 350 kPa (IAPWS-95); the gases' Poling et al. heat-capacity polynomials | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py |
| SRC-8 | Ullmann's Encyclopedia of Industrial Chemistry (Adipic acid; Nitriles), Kirk-Othmer, and D. E. Danly's account of the Monsanto process (J. Electrochem. Soc. 1984) | - | not read (licensed or not open); known leads for the plant's cell voltage, by-product spectrum, energy use and off-gas handling | route lead only |
| SRC-9 | an abstract-level search result for doi:10.1007/BF00615193 (a capillary-gap-cell study) | "yields of about 90 % adiponitrile", "energy consumption less than 3 kWh/kg product" | seen only as a search summary, the paper not read | not used for any number; named in the benchmark's search note |

## D-001 Route and boundary (2026-12-03)

Decided: the **electrohydrodimerisation (EHD) of acrylonitrile in undivided cells** with an
emulsion electrolyte (SRC-1, SRC-2, SRC-3): acrylonitrile is reduced at lead-alloy cathodes in an
emulsion with an aqueous potassium phosphate and borate electrolyte holding a quaternary
ammonium salt, water oxidised to oxygen at steel anodes; 2 CH2=CHCN + H2O -> NC(CH2)4CN + 1/2 O2.
The organic phase is decanted and distilled; the unreacted acrylonitrile is recovered from the
propionitrile and recycled; adiponitrile is distilled under vacuum from the trimer.

Why this route and not butadiene hydrocyanation:
- **Open process data.** SRC-1 gives a complete operating point of the industrial cell (cathode,
  anode, gap, velocity, temperature, current density, both phases' compositions) with the yields
  of long runs, the hydrogen and oxygen in the cell gas, the cathode corrosion and the product
  recovery scheme; SRC-2 the cell voltages and the hydrogen-current relation; SRC-3 the
  effluent's handling. For the hydrocyanation, the open sources read (SRC-5) name the steps
  (zero-valent nickel phosphite catalyst, a Lewis-acid promoter, monohydrocyanation to
  pentenenitriles, isomerisation of 2-methyl-3-butenenitrile, the second hydrocyanation,
  2-methylglutaronitrile as by-product, catalyst recovery by extraction), but no source with
  conversions, selectivities per step, catalyst losses or the energy of the separations was read;
  the entry would rest on unsourced chemistry.
- **Feeds in the library.** Acrylonitrile is `acrylonitrile-1`'s main product, and the cells
  need only water and electricity besides. The hydrocyanation needs about 0.50 kg of hydrogen
  cyanide per kg of adiponitrile (2 x 27.03 / 108.14): `acrylonitrile-1` exports HCN only as a
  co-product of 0.036 kg per kg of acrylonitrile (about 4.3 kt/a at its 120 kt/a, SRC-6), a
  tenth of what a 100 kt/a plant would take; `sodium-cyanide-1` makes HCN only as an internal
  intermediate. `butadiene-1` exists, but the HCN would stay a gap.
- **Toxic inventory.** The EHD handles acrylonitrile (toxic, flammable, a carcinogen category
  1B) but no hydrogen cyanide; the hydrocyanation holds liquid HCN at the plant.
- **What it costs.** About 2.5 kWh of electricity per kg (D-004), an oxygen-rich anode gas with
  nitrile vapour that must be kept out of the flammable range (D-006), and the purge of an
  electrolyte with phosphate, borate and a quaternary ammonium salt (D-005).

Rejected and recorded:
- **Nickel-catalysed hydrocyanation of butadiene** (DuPont, now Invista; SRC-5): most of the
  world's adiponitrile, but without open process data read here and without an HCN supply in
  the library (above). The candidate for a second entry (`adiponitrile-2`) once its steps are
  sourced and an HCN producer (an Andrussow entry) exists.
- **The divided-cell EHD** (Monsanto's first plant, a membrane between catholyte and anolyte, a
  sulfuric acid anolyte): superseded by the undivided cells of SRC-1 to SRC-3, which save the
  membrane and much of the voltage.
- **Cadmium cathodes** (SRC-2, SRC-3): lead alloy (SRC-1) is chosen to avoid cadmium in the
  purge.

**Boundary.** The plant gate: acrylonitrile from `acrylonitrile-1`, nitrogen from `asu-1`,
demineralised water, electricity and steam from the site; off-gas, propionitrile cut, residue and
electrolyte purge to the site's treatment. The electrolyte's salts and the cathodes' lead are LCI
consumables (D-005, D-010).

## D-002 Capacity, product and operating hours (2026-12-03)

100 kt/a of adiponitrile in 8000 h (12.5 t/h), ASSUMED: a normalisation basis for the inventory,
of the order of what `hexamethylenediamine-1` takes for its 100 kt/a of HMDA (94.6 kt/a), not an
owner figure. The product is the adiponitrile column's distillate cooled to 313 K: 99.998 wt%
adiponitrile with 24 ppm(wt) of the trimer, as the ASSUMED splits give it (D-007). No open
product specification was read.

## D-003 Feeds (2026-12-03)

- **Acrylonitrile** (S1), `acrylonitrile-1`'s product: 99.75 wt% acrylonitrile, 0.21 wt% water,
  0.04 wt% acetonitrile (SRC-6); the acetonitrile is counted as acrylonitrile here. Its flow is
  solved by the rate specification.
- **Demineralised water** (S2): the water the cells consume (one mole per extent of each
  reaction) and the water the purge and the propionitrile cut take. Its flow is solved by the
  water specification (D-005).
- **Nitrogen** (S6), `asu-1`'s gaseous nitrogen, for the anode gas's dilution (D-006).

## D-004 Cells: reactions, selectivities, voltage and the Faraday balance (2026-12-03)

The cell section (the cells, the circulating emulsion and its coolers) is lumped as one
conversion step EL101 with selectivities (`selectivity:`), and its electricity and heat are core's
Faraday balance of `process/cells.yaml` (`cheme process cell`), linked to EL101.

Reactions (process/reactions.yaml), each the sum of its cathode and anode half-reactions so that
it carries the anode's oxygen: EHD (2 AN + H2O -> ADN + 1/2 O2, 2 e-), PNR (AN + H2O -> PN +
1/2 O2, 2 e-), TRI (3 AN + H2O -> trimer + 1/2 O2, 2 e-), HER (H2O -> H2 + 1/2 O2, 2 e-). Per mole
of acrylonitrile converted:

| product | mol per mol AN | basis |
|---|---|---|
| adiponitrile | 0.445 (89 % of the AN) | SRC-1: 88.5-89.5 % yield in Examples 1 to 4; SRC-2: 87-89 % selectivity |
| propionitrile | 0.0695 (6.95 % of the AN) | ASSUMED share of the 11 % not to adiponitrile (SRC-4 names it the main competing product; no plant figure read) |
| trimer (1,3,6-hexanetricarbonitrile) | 0.0135 (4.05 % of the AN) | ASSUMED share; SRC-1 and SRC-4 name it |
| hydrogen | 0.00533 | 1 % of the current (SRC-2: below 2 % hydrogen in the gas, about 1 % of the current by its relation; SRC-1's Examples 1 to 4 0.10-0.14 vol%, 0.08-0.31 vol% with the comparative examples) |

Check against SRC-1's organic phase: the modelled organic phase S10 holds 29.0 wt% acrylonitrile,
52.2 wt% adiponitrile, 6.9 wt% by-products (propionitrile and trimer) and 12.0 wt% water,
against SRC-1's about 28, 50, 5 and 12 wt%; SRC-2's Example IX gives 7-9 wt% by-products with
54-58 wt% adiponitrile. The by-products relative to the adiponitrile, 13 wt% here, lie between
the two patents' 10 % and 12-17 %, so the ASSUMED split is of the right size; its division
between propionitrile and trimer is not sourced.

The cell section converts 66 % of the acrylonitrile fed to it (ASSUMED): with it the organic
phase holds acrylonitrile and adiponitrile at about SRC-1's 28 to 50 wt%. The rest of the
acrylonitrile leaves with the organic phase and is recovered in C-201 and C-202 (D-007).

**Current efficiencies.** Electrons per mole of acrylonitrile converted: 0.89 to adiponitrile
(one each), 0.139 to propionitrile, 0.027 to the trimer, together 1.056, which is 99 % of the
current; the total is 1.0667. To adiponitrile 0.834375, propionitrile 0.1303125, trimer
0.0253125, hydrogen 0.01 (`cells.yaml`). No open source gives the plant's current efficiency;
it follows here from the yield and the ASSUMED split.

**Voltage and current density.** 2 kA/m2 (SRC-1 Example 1's 20 A/dm2) and 4.0 V per cell,
ASSUMED inside SRC-2's 3.8-4.6 V at 1.6-2.3 kA/m2 with 1.8-3.2 mm gaps; SRC-1 gives no voltage.
The cell at 328 K (SRC-1 Example 1).

**Faraday balance** (`cheme process cell`): 379 cells of 10.0 m2 at 20.02 kA, the current that
forms the flowsheet's 118.12 kmol/h of adiponitrile (scripts/balance.py prints it), 30.35 MW DC,
2.376 kWh DC per kg of adiponitrile formed (2.428 per kg delivered); thermoneutral voltage of the
EHD 0.398 V; the heat to remove at the isothermal boundary 26.9 MW (the reactions take 3.4 MW).
Heats of reaction (liquid basis, 298.15 K, SRC-7): EHD +76.7, PNR +154.2, TRI +24.5 (ASSUMED, the
trimer's liquid formation enthalpy estimated), HER +285.8 kJ/mol. Core leaves out the sensible
heat between 298 and 328 K (`cheme.cell-temperature`, info), small against the 26.9 MW.

## D-005 Electrolyte, decanter and purge (2026-12-03)

The aqueous electrolyte (about 10 wt% potassium phosphate, 3 wt% potassium borate, 0.04 mol/L
ethyltributylammonium phosphate, pH 7.8, SRC-1) stays in the cell loop and is not a stream
component (L-4). Part of the emulsion goes to the decanter V-102 (X101): the organic phase S10
to distillation, the aqueous phase back to the cells through the chelate resin (SRC-1, not a
stream), and a purge S9. The purge takes 30 % of the water reaching the decanter (ASSUMED, about
0.11 kg per kg of adiponitrile) with 1 % of the acrylonitrile, 2 % of the propionitrile and 0.1 %
of the adiponitrile there (ASSUMED solubilities); it bleeds the iron the anodes lose and the
salt's degradation products. SRC-3 recycles the aqueous portion with a purge but gives no
plant-scale rate. The **water specification** sets the make-up so that the organic phase holds
12 wt% water (SRC-1 Example 1).

The salts lost with the purge are LCI consumables at the purge's concentrations (ASSUMED that
none is recovered): about 1.09 kt/a of potassium phosphate, 0.33 kt/a of potassium borate and
130 t/a of the quaternary ammonium salt (0.011, 0.0033 and 0.0013 kg per kg). The salt that goes
with the organic phase (0.1 mol/L there, SRC-1) is ASSUMED recovered in the distillation and
returned; SRC-1 only says it is replenished. The lead-alloy cathodes corrode: SRC-1 reports
0.24-0.51 mm/yr in Example 1's three cells and 0.24-1.07 mm/yr across Examples 1 to 4; at about
0.4 mm/yr (ASSUMED inside that range) the 379 cathodes of 10.0 m2 (3794 m2) lose about 17 t/a of
lead (11 340 kg/m3), 1.7e-4 kg per kg of adiponitrile, an LCI consumable (`cathode-lead`). The
lead goes into the electrolyte; the chelate resin takes it out (SRC-1), and what it does not
take leaves with the purge to heavy-metal treatment. The steel anodes' wear is not reported in
the sources read and is not estimated.

## D-006 Cell gas, nitrogen dilution and the off-gas (2026-12-03)

The anode's oxygen (70.8 kmol/h), the hydrogen (1.45 kmol/h) and the nitrile vapour leave the
emulsion in the gas separator V-101 and pass a vent condenser at about 283 K (ASSUMED), where
acrylonitrile's vapour pressure is 7.1 kPa (SRC-7): the gas keeps 1.5 % of the acrylonitrile and
1 % of the propionitrile of the cells' outlet (ASSUMED split), 109 kg/h of acrylonitrile.
Undiluted, this gas (S5) is 94.5 mol% oxygen, 2.7 mol% acrylonitrile, 1.9 mol% hydrogen and
0.3 mol% propionitrile: with air's lower flammability limits (acrylonitrile about 3 %, hydrogen
4 %, propionitrile about 3.1 %; in oxygen the lower limits are about the same) Le Chatelier's
rule puts the mixture's lower limit near 3.3 %, and the 4.9 % of fuel lies above it: **the cell
gas is flammable** (D-009).

The **nitrogen specification** dilutes it with `asu-1`'s nitrogen (22.7 t/h, 1.82 kg per kg of
adiponitrile) to 8 mol% oxygen (S7: 0.23 mol% acrylonitrile, 0.16 mol% hydrogen, 0.02 mol%
propionitrile). The 8 mol% is an ASSUMED design value, not a safety basis:
- **S7 is outside the flammable range because it is fuel-lean**: 0.42 mol% fuel against the
  mixture's lower limit of about 3.3 %, an eighth of it. It is **not** inert by its oxygen: 8 mol%
  is probably above the mixture's limiting oxygen concentration, since hydrogen's is about 5 %
  (with nitrogen, as commonly tabulated, e.g. NFPA 69) and hydrogen is 40 % of the fuel here and
  rises as the cathodes age (SRC-2: averages below 2 % and below 7 %, ending at 11.1 % of the cell
  gas in Example XI).
- **The fuel-lean argument does not hold in the separator's vapour space**: at 328 K it is rich
  in acrylonitrile (vapour pressure 47.9 kPa, SRC-7). Inerting that space needs an oxygen
  setpoint below the mixture's limiting oxygen concentration with the margin of NFPA 69 (or EN
  1127-1), with hydrogen present likely about 3 mol% oxygen or less. The nitrogen for that would
  be well above the 1.82 kg per kg modelled here (3.0 kg per kg already at 5 mol%, D-006's
  sensitivity: 1.42 kg per kg at 10 mol%); no measured limiting oxygen concentration of the
  mixture was read, and the practice of the operating plants was not read (SRC-8).
- In the flowsheet the nitrogen joins after the vent condenser (M102); in the plant it is fed
  into the separator's gas space and the vent line, at the inerting setpoint above (next stage).
  The diluted gas goes to the site's thermal oxidiser.

The oxygen setpoint and its nitrogen are the entry's **largest open input**, with the oxygen and
hydrogen analysers and their trips (D-009). Other measures (keeping the gas space fuel-rich, a
lower condenser temperature with a refrigerant, a catalytic recombination) are next-stage
options.

## D-007 Distillation (2026-12-03)

Three columns, modelled as component splits (`recovery:`, core ADR 0070) with ASSUMED shares;
pressures and temperatures ASSUMED, the bubble points from SRC-7:

| column | top / bottom | split (share of each component's inlet) | checked against |
|---|---|---|---|
| C-201 lights | 25 / 30 kPa(a); bottom 522 K | acrylonitrile, propionitrile and water 100 %, adiponitrile 0.05 % overhead | adiponitrile boils at 521.8 K at 30 kPa(a); acrylonitrile at about 311 K at 25 kPa(a), condensed at 316 K on cooling water |
| C-202 acrylonitrile recovery | 101 kPa(a) top, 344 K | acrylonitrile 99.5 %, water 90 %, propionitrile 10 % overhead to the cells | the acrylonitrile-water azeotrope condensate at about 344 K (ASSUMED); propionitrile at the bottom (370 K) |
| C-203 adiponitrile | 3 / 5 kPa(a); top 446 K | adiponitrile 98 %, trimer 0.05 % overhead | adiponitrile boils at 445.9 K at 3 kPa(a); the trimer's boiling point (Joback 711 K) far above |

- The recycle S13 (acrylonitrile with water and 10 % of the propionitrile) is torn (core ADR
  0060); propionitrile reaches a steady 0.4 wt% in the cell feed.
- C-201's bottom at 522 K is high for adiponitrile (normal boiling point 568 K): a short residence
  time (falling-film reboiler) is ASSUMED; lower pressure would need a refrigerated condenser for
  the acrylonitrile. A next-stage option.
- C-203's residue (S17: 69 wt% trimer, 31 wt% adiponitrile) leaves a wiped-film evaporator at
  about 480 K and 5 kPa(a) (ASSUMED); 2 % of the adiponitrile goes with it.
- **Losses.** 85.8 % of the acrylonitrile fed ends as product adiponitrile: 89 % is converted to
  it in the cells; 2.0 % of the adiponitrile goes to the residue, 0.15 % to the purge and the
  propionitrile cut; 0.76 % of the acrylonitrile goes with the off-gas, 0.50 % with the purge and
  0.25 % with the propionitrile cut. Per kg of adiponitrile: 1.146 kg of acrylonitrile feed (the
  stoichiometric floor is 0.981).
- **Cuts.** The propionitrile cut (0.105 kg/kg, 75 wt% propionitrile) and the residue (0.067 kg/kg)
  go to incineration (ASSUMED); selling propionitrile is a next-stage option, not taken because no
  market data were read.

## D-008 Heat and power: every energy flow (2026-12-03)

The cells' DC power P2 and heat Q2 are `cheme process cell`'s (D-004). Every other duty and power
comes from `scripts/balance.py` (balance-output contract, library ADR 0027), on liquid heat
capacities from 298.15 K and the heats of vaporization of SRC-7 at the column tops:

| stream | duty, kW | basis |
|---|---|---|
| P1, Q1 | 31 293.1, 938.8 | rectifiers: P2 / 0.97 (ASSUMED efficiency), the loss to cooling water |
| P2, Q2 | 30 354.3, 26 909.6 | cheme process cell: 379 x 20.02 kA x 4.0 V; the cells' heat to cooling water through the emulsion coolers (the emulsion at 328 K) |
| P3, Q3 | 1486.9, 1412.5 | emulsion circulation: the oxygen formed (1587 Nm3/h) at SRC-1's Vg/Vl of 0.104 at a three-cell train's outlet, read as standard litres of oxygen per litre of emulsion (ASSUMED; at the gas's actual 328 K the circulation would be about 20 % larger, about 18 000 m3/h and 0.3 MW more), gives 15 256 m3/h; 250 kPa (ASSUMED), pump efficiency 0.75, drive 0.95; the shaft work to cooling water |
| P4 | 150 | vacuum systems of C-201 and C-203, column and transfer pumps (ASSUMED lump) |
| Q4, Q5 | 5549.5, 4360.0 | C-201: reflux 0.3 (ASSUMED; wide boiling gap), the organic phase heated to 522 K; HP steam |
| Q6, Q7 | 7168.7, 6945.3 | C-202: reflux 1.41, 1.3 times Underwood's minimum (1.08) for the acrylonitrile/propionitrile pair at a relative volatility of 1.85 (SRC-7, water left out); LP steam |
| Q8, Q9 | 2482.0, 2969.6 | C-203: reflux 0.5 (ASSUMED), the hot crude from C-201 flashing into the column; HP steam |
| Q10 | 820.9 | product cooler, 446 to 313 K |

Per kg of adiponitrile: 2.634 kWh of electricity (2.503 kWh of it for the cells, 0.119 kWh for
the circulation), 0.643 kWh of HP steam (5000 kPa(a), 537 K, for C-201's 522 K bottom) and 0.573
kWh of LP steam, 3.548 kWh to cooling water (2.153 of it the cells' heat). The cells' heat at 328
K is too cold to raise steam; preheating C-201's feed with it is a next-stage heat integration.
The rectifier efficiency, the circulation's pressure drop and the auxiliary lump are ASSUMED.

## D-009 Hazards (2026-12-03)

- **Flammable cell gas.** The anode makes nearly pure oxygen inside a vessel that holds
  acrylonitrile, propionitrile and hydrogen: undiluted after the vent condenser the gas is above
  its lower flammability limit (D-006), and the separator's vapour space at 328 K holds more
  acrylonitrile still. The diluted off-gas S7 is non-flammable because it is fuel-lean (0.42
  mol% fuel against a lower limit of about 3.3 %), not because of its 8 mol% oxygen, which is
  probably above the mixture's limiting oxygen concentration with hydrogen present (D-006). The
  basis for the next stage: nitrogen inerting of the separator's gas space and the vent to an
  oxygen setpoint below the mixture's measured limiting oxygen concentration with the NFPA 69
  (or EN 1127-1) margin, likely about 3 mol% oxygen or less; oxygen analysers with a trip of the
  rectifiers on high oxygen or low nitrogen flow; hydrogen analysers on the cell gas with a trip
  on high hydrogen (it rises when the cathodes lose activity, SRC-2: to 11.1 % at the end of
  Example XI, and it is also an indicator of the electrolyte's state); and ignition-source
  control in the gas system. This is the entry's main open input.
- **Electrical.** 20 kA DC at about 1.5 kV if the 379 cells form one series circuit (379 x
  4.0 V; split into several circuits in practice): arc-flash and shock protection, earth-fault
  monitoring; hydrogen and oxygen in the cell room.
- **Acrylonitrile** is highly flammable (flash point about -1 C), toxic by all routes and a
  carcinogen (category 1B), and polymerises violently when uninhibited or with bases: storage
  inhibited and under nitrogen; the emulsion at 328 K keeps a large inventory (7.1 t/h of
  acrylonitrile leave the cells with the organic phase alone, and the circulating loop holds
  more).
- **Adiponitrile** is acutely toxic (H301, H330) and an irritant (H315, H319, H335), flash point
  93 C (SRC-5); hot in C-201 (522 K) and C-203 (446 K), above its flash point, under vacuum: air
  ingress into the vacuum columns is a fire hazard.
- **Propionitrile** is highly flammable and toxic; nitriles can release hydrogen cyanide when they
  burn or decompose: the thermal oxidiser and the incinerator are designed for it.
- **Thermal.** The cells are not a runaway hazard: the reactions are endothermic (D-004) and stop
  with the current; the heat is the ohmic dissipation (26.9 MW), removed by the emulsion coolers.
  A loss of cooling with the current on heats the emulsion; a high-temperature trip of the
  rectifiers is the protection. Core's `reactor-hazards` screening does not apply to an
  electrochemical step (L-3).
- **Heavy metals.** Lead from the cathodes' corrosion (about 17 t/a, D-005) and iron from the
  anodes in the electrolyte: the chelate resin takes them out, its regenerate and the purge go to
  heavy-metal treatment before any biological treatment; dissolved lead is toxic to people
  (reproduction) and to aquatic life, so the purge's lead is a permit question of the next stage (D-005).

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`lca/lca.yaml` takes every exchange of the design case per kg of adiponitrile (`cheme assess
lca --write`). In the Atlas LCI (`scripts/build_lci.py`), lca/mappings.yaml links the
acrylonitrile to `acrylonitrile-1` (product:ACNP, kg for kg), the nitrogen to `asu-1`
(product:GANP), the HP and LP steam as heat (kWh) and the water to deionised water; the shared
lci/mappings.yaml links electricity (medium voltage), cooling water (its screening proxy per kWh
rejected) and the purge (the wastewater treatment proxy per kg). The Atlas gaps:
- **the off-gas's** thermal oxidation (2.0 kg/kg, 90 wt% nitrogen; no mapping for a
  nitrogen-diluted vent with acrylonitrile), with the NOx and any HCN from its nitrile;
- **the incineration** of the propionitrile cut and of the residue (no mapping for hazardous
  organic liquid waste);
- **the electrolyte salts** (potassium phosphate, potassium borate, the quaternary ammonium salt)
  and **the cathodes' lead** (17 t/a), consumables without a background; the salts leave with
  the purge and the lead with the chelate resin's regenerate and the purge (counted as used up
  in the core study).

The electricity (2.63 kWh/kg) is linked, not a gap: the energy of the entry is visible in the LCI.
The purge's nitrile and phosphate load is not in the unit proxy for wastewater. No direct
emission: the off-gas, the cuts and the purge go to treatment. One product, no allocation (the
propionitrile cut and the residue are wastes here, D-007). Not inventoried: the nitrogen for tank
blanketing, the chelate resin and its regeneration, and the fugitive and breathing losses
(emission exclusions).

The consumer `hexamethylenediamine-1` links its adiponitrile (feed:ADNF, 0.946 kg per kg of
HMDA, an Atlas gap until now) to this entry's product ADNP in the same change (its
lca/mappings.yaml; kg for kg; that entry takes pure adiponitrile at 298 K, this product is
99.998 wt% at 313 K). `polyamide-66-1` takes the diamine from `hexamethylenediamine-1`, so its
chain now reaches back to acrylonitrile; its own exchanges do not change.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| feeds S1, S2, S6, every other flow and composition | propagate: specs, EL101's selectivities, separators, tear S13 | the selectivities, the conversion, the splits, the targets |
| P2, Q2 | cheme process cell (process/cells.yaml) | the extent of EHD (the current), the voltage, the efficiencies |
| P1, Q1, P3, Q3, P4, Q4 to Q10 | scripts/balance.py | any stream or P2 (rerun the script after propagate) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with three design specifications on feeds (ADR 0070)
- `selectivity:` on a conversion step with four reactions, one of them (HER) forming a product
  that does not consume the key
- `recovery:` component separators on five steps (ADR 0070)
- `tears:` on the acrylonitrile recycle, converged with the specifications (ADR 0060)
- `process/cells.yaml`: an undivided cell with three side reactions, the half-reactions with
  hydroxide, linked to the flowsheet's EL101 with its electricity and heat streams (ADR 0023)

## Core limits hit (each a candidate core issue)

- **L-1** No column model for a continuous distillation: C-201, C-202 and C-203 are component
  splits, their duties hand-estimated in the script from ASSUMED reflux ratios (C-202's from
  Underwood's minimum), as earlier entries' L-1.
- **L-2** No property package covers the nitriles, the water and the electrolyte: the liquid and
  phase-change duties stay outside core, on estimated heat capacities and heats of
  vaporization; the azeotropes (acrylonitrile-water) are not modelled.
- **L-3** The cell's conversion step has no thermal screening; for an electrochemical step core's
  `reactor-hazards` does not apply, and the flammability of the anode gas is reasoned by hand
  (D-006, D-009). Core has no flammability check of a gas stream (limits by Le Chatelier, oxygen
  against a limiting oxygen concentration): opened as ChemE-as-Code/core#423.
- **L-4** The electrolyte's salts are not stream components: the cell model has no electrolyte
  thermodynamics beyond aqueous NaCl, and a salt held in a circulating loop with a purge has no
  stream model here; their make-up is an LCI consumable only (D-005).
- **L-5** The cells' emulsion loop (15 256 m3/h through the stacks and coolers) is lumped into
  EL101: the per-pass conversion, the loop's hold-up and the decanter's slip stream are not
  resolved; the cell link checks the electricity and heat streams but not that the flowsheet's
  extents equal the cell's (here they are made equal by the current, scripts/balance.py).

L-1, L-2 and L-4 are limits earlier entries recorded (column model, property packages,
electrolytes); no new core issue is opened for them. L-3's flammability check is core#423. L-5 is
specific to a lumped cell loop and stays here.

## Open inputs

- The plant's cell voltage and current efficiency, and the split of the by-products between
  propionitrile and the trimer (D-004).
- The inerting setpoint of the separator's gas space from a measured limiting oxygen
  concentration of the mixture with hydrogen (likely 3 mol% oxygen or less), its nitrogen, the
  oxygen and hydrogen analyser trips, and the operating plants' practice for the anode gas
  (D-006, D-009).
- The purge rate and the quaternary salt's losses (D-005).
- The hydrocyanation route as a second entry, with an HCN producer (D-001).
