# Hazard register (concept screening) for thiamine-1

Status: a first register for the concept design, written from the substances and conditions of the flowsheet and the patents. It is not a HAZOP, it
rates nothing against a risk matrix (`risk-matrix.yaml` is the template's example matrix), and no calorimetry or TD24 was found in open sources.
A thermal screening by core (`cheme process reactor-hazards`) was not run: it covers batch and semi-batch reactors with heats of reaction, and the
model has neither. Nothing here is a design guarantee.

## Reactive hazard screen (hand calculation, ASSUMED where marked)

| step | reaction heat | adiabatic rise | MTSR and class | note |
|---|---|---|---|---|
| RO, thiothiamine oxidised with 3 mol H2O2 per mol (in water, 25 to 35 C) | about -907 kJ/mol thiothiamine (DERIVED: S0 + 3 H2O2 -> H2SO4 + 2 H2O from standard formation enthalpies, -909.3 + 2 x (-285.8) - 3 x (-191.2) kJ/mol; the thione to thiazolium part taken as redox-neutral); about -300 kJ/mol H2O2 | at the feed of RO (about 0.66 mol/kg, cp 3 kJ/(kg K) ASSUMED) about 200 K for the full charge: above the boiling point of the aqueous medium | no MTSR, no Stoessel class (no TD24, no accumulation data) | the peroxide must be dosed against consumption in a cooled continuous reactor (the patent uses a continuous oscillatory tube); an accumulated charge is a runaway and a decomposition (oxygen) risk; the 5 % excess peroxide is destroyed before the alcohol is added |
| RT1, CS2 addition to the amine and alkylation by the chloroketone | not found | not estimated | not screened | CS2 is the fire hazard here, not the heat |
| RK1, chlorination of acetylbutyrolactone (Cl2, 0 to 50 C) | not found; chlorination of a CH acid, strongly exothermic | not estimated | not screened | the patent runs it in a micro-reactor with 0.2 to 1.0 MPa back pressure; Cl2 inventory is the hazard |
| RN, RF, RQ, RT3, RW neutralisations | -57 kJ/mol (textbook) | a few tens of K at the feed concentrations | not screened | counted in the cooling duties |
| RA, 27:1 liquid ammonia and acrylonitrile at 50 C and 18 MPa | amine addition to a nitrile: exothermic, not found | not estimated | not screened | acrylonitrile polymerises exothermically with bases; the large ammonia excess is the heat sink |

## Substances and scenarios (to be taken into a HAZOP)

| substance or step | hazard | concept safeguard (not yet designed) |
|---|---|---|
| carbon disulfide (RT1, ST, storage) | flash point about -30 C, auto-ignition about 90 to 100 C (temperature class T6), toxic, reproductive toxicant | **no MP steam on CS2 service**: heating by tempered hot water at 353 K (Q_HWT_RT1, Q_HWT_ST, DESIGN.md D-015) and vacuum for the recovery column; nitrogen inerting; static control; closed vents to a condenser and the thermal oxidiser; underground or water-blanketed storage |
| hydrogen peroxide 50 wt% with organics (RO) | oxidiser, decomposition, mixture hazards | water as the oxidation medium (Yoshida and Udoki 1952), no ethanol in the reactor; the ethanol is added only after the peroxide is spent; the ethanol/H2O2/water composition of any quench has to be checked against the detonable region of the ternary diagram before an ethanol-bearing peroxide mixture is allowed |
| chlorine (RK1) | acute toxic gas | Cl2 from chlor-alkali-1 in a closed supply, scrubber with caustic soda, inventory limited by micro-reactors |
| 3-chloro-4-oxopentyl acetate | alkylating alpha-chloro ketone, toxic, lachrymator (class property, ASSUMED) | closed transfer, containment, quench with caustic soda (RQ) |
| liquid ammonia at 18 MPa (RA, SA1) | toxic, high pressure, refrigerated flash | relief to a scrubber, loop inventory control; the 0.5 % of the loop that is not recovered is sent to the thermal oxidiser (S8) |
| acrylonitrile (RA) | toxic, flammable, carcinogen | closed system, vent to the thermal oxidiser |
| 2-chloroaniline (ENAM, PYR) | toxic, genotoxic impurity of the vitamin; the Chinese emission-standard note of the issue names it | recovered at 90 to 95 %; the remainder in the effluent S124 and the residues is a treatment requirement; the Grewe diamine carries the specification of EP 1 841 745 B1 (under 250 ppm) |
| anhydrous HCl and ethanolic HCl (RS) | corrosive, toxic gas | lined equipment, closed dosing; ethyl chloride and diethyl ether formation in hot ethanolic acid is possible and not modelled |
| sulfuric acid in ethanol (the salt filtrate) | ethyl hydrogen sulfate and diethyl sulfate (alkylating) form on heating | neutralised in RN before the ethanol column (NEUT_W2) |
| methyl formate and methanol | extremely flammable (methyl formate bp 32 C) | inerting, refrigerated condenser |
| sodium methoxide solution | corrosive, water-reactive | dry nitrogen blanket |

## Open items

1. Calorimetry (DSC, reaction calorimetry, TD24) of the oxidation, the CS2 addition, the chlorination and the amination, and the ternary check of the
   oxidation medium; until then no Stoessel class and no MTSR are given.
2. A HAZOP on the P&IDs, once they exist; a risk matrix accepted by the owner (the file here is the template's example).
3. Dust: the thiamine hydrochloride (a fine organic solid) in the dryer and packing: explosion classification not assessed.
4. The effluent contains 2 kg COD per kg of product at about 8 wt% (high strength); biological treatment may need pretreatment or the stream may be incinerated.
