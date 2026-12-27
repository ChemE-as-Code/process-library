# Design decisions

Phosphorus pentoxide powder made by burning purchased white phosphorus in dried air, library issue
ChemE-as-Code/process-library#1454. Concept stage: route and boundary, design basis, a PFD whose
numbers all come from `scripts/balance.py`, BFD and PFD built, a preliminary gate-to-gate LCI. One
entry per decision: what was decided, why, what was rejected, what it assumes. The numbers live in
the YAML files and the script; this file keeps the reasons. Run of 2026-12-24.

**Open sources only.** The sources are patents read on Google Patents, an emission factor document of
the US EPA, the NIST Chemistry WebBook and two published vapour-pressure equations. The issue is
labelled with an encyclopedia article; that article was not opened, and no encyclopedia or licensed
database is a source of any number here. Facts are restated in our own words; no table, figure or
text is copied.

In this folder "phosphorus pentoxide", P2O5 and P4O10 are the same substance: 1 kg of P4O10 is 1 kg
of P2O5. "Phosphorus" means white phosphorus, P4.

## Source register

| id | source | used for |
|---|---|---|
| SRC-1 | Hoechst AG (1980) US 4,219,533 A, apparatus for hexagonal phosphorus pentoxide, https://patents.google.com/patent/US4219533A/en | the arrangement; one example (170 kg/h of phosphorus at 75 C, dry air at 5 bar, 2.0 % O2 in the gas, 900 C at the chamber outlet, 91 % yield); gas cooled to 650 to 400 C and then suddenly below 300 C, walls near 100 C, off-gas 100 to 120 C; yield above 94 % with air enriched to 40 vol% O2 (D-001, D-004 to D-006) |
| SRC-2 | Hoechst AG (1983) US 4,379,131 A, use of the reaction heat, https://patents.google.com/patent/US4379131A/en | air dried to 0.01 to 5 g of water per m3; 4 GJ/h released from 170 kg/h of phosphorus, 60 % of it to 20 bar steam (D-003, D-005, D-009) |
| SRC-3 | Hoechst AG (1985) US 4,525,329 A, use of the reaction heat, https://patents.google.com/patent/US4525329A/en | 1 to 40 % excess of dry air, chamber at 1.5 bar, quantitative conversion; 65 % of the heat to 80 bar steam; walls kept near or above 358 C, where the oxide sublimes (D-004, D-005, D-009) |
| SRC-4 | Hoechst AG (1986) US 4,603,039 A, phosphorus pentoxide and optionally phosphoric acid, https://patents.google.com/patent/US4603039A/en | the oxide is absorbed quantitatively in circulated 87 to 89 % acid at 75 C (D-007) |
| SRC-5 | US EPA (1995) AP-42 section 8.9, phosphoric acid, https://www.epa.gov/sites/default/files/2020-09/documents/8.9_phosphoric_acid.pdf | thermal acid of 75 to 85 %; mist factors of thermal plants by control device, Table 8.9-3, rating E (D-007, D-008) |
| SRC-6 | NIST Chemistry WebBook, SRD 69 (Chase 1998, NIST-JANAF tables), https://webbook.nist.gov/cgi/cbook.cgi?ID=C16752606 and the pages of P, N2, O2, H3PO4; CODATA for water | formation enthalpies and heat capacities (D-005) |
| SRC-7 | Alduchov and Eskridge (1996), J. Appl. Meteorol. 35, 601; Murphy and Koop (2005), Q. J. R. Meteorol. Soc. 131, 1539 | vapour pressure of water and of ice (D-003, D-007) |

## D-001 Route, boundary and variants not covered (2026-12-24)
Decision: liquid white phosphorus burns in dried air in a water-cooled chamber; the vapour is cooled
and condenses as powder on cooled walls (`P4 + 5 O2 -> P4O10`); phosphoric acid scrubs the tail gas.
The boundary runs from the phosphorus and ambient air to the cooled powder, the scrubber acid and
the vent.
Reason: every source read makes the oxide by burning white phosphorus (SRC-1 to SRC-3), and SRC-1
gives one complete example with a chamber, a gas cooler and a separate condensation chamber.
Rejected: the older single chamber, which collects less than half of the oxide as powder by SRC-1;
air enriched with oxygen (a higher yield, but an oxygen supply and a hotter flame).
Outside:
- the electric furnace that makes the phosphorus (a separate candidate, library issue #1167);
- **thermal phosphoric acid** as the main product: the burnt gas goes to a hydrator instead of a
  condensation chamber, so the plant needs no dried air;
- **polyphosphoric acid**: the oxide is dissolved in concentrated acid above 100 % H3PO4 equivalent.
Both acids need their own balances and stay open in the issue.

## D-002 Capacity (2026-12-24)
Decision: 5 kt/a of powder, 8000 h/a, 625 kg/h. ASSUMED.
Reason: no open plant capacity was read. The examples of SRC-1 to SRC-3 burn 170 to 210 kg/h of
phosphorus in one chamber; this plant burns 300 kg/h, a scale-up of 1.8 on SRC-1.
Assumes: one chamber keeps the example's yield at that size.

## D-003 Air compression and drying (2026-12-24)
Decision: ambient air (25 C, 60 % relative humidity, ASSUMED) is compressed to 600 kPa(a) in two
intercooled stages, cooled to 35 C and dried to a dew point of -40 C in a heatless adsorption dryer.
The burner takes the air at 500 kPa(a), the pressure of SRC-1's example. ASSUMED: compressor
pressure, 75 % isentropic efficiency per stage, 95 % for motor and gear, the dew point, and a dryer
purge of 1.15 times the ideal pressure ratio, 19.4 % of the dried air.
Reason: moisture turns into metaphosphoric acid, which spoils the powder and corrodes the walls. The
dew point gives 0.102 g of water per Nm3, inside SRC-2's 0.01 to 5 g/m3. If all of it stayed in the
powder it would be 0.20 % of it as HPO3; the balance sends it to the scrubber instead.
Result: 1812 kg/h of dry air (1402 Nm3/h) from 2275 kg/h of ambient air, 157.4 kW, 13.5 kg/h of
condensate. The compressor is nearly all of the plant's 0.255 kWh/kg.
Rejected: a blower with a refrigeration dryer (less power, but SRC-1 atomises with air at 5 bar and
a refrigeration dryer does not reach the lower half of SRC-2's range).

## D-004 Combustion and excess air (2026-12-24)
Decision: 2.0 % O2 in the burnt gas (SRC-1 example), taken as mole fraction of the gas without oxide
and water; conversion to P4O10 complete (SRC-3 calls it quantitative). The excess of air is then
8.3 %, inside SRC-3's 1 to 40 %. The phosphorus enters at 75 C and is taken as pure P4 (ASSUMED).
Reason: one example gives oxygen, temperature and yield together, so the values belong together.
Rejected: the 20 % excess of SRC-3's example (another apparatus, with another heat split).
Assumes: no lower oxides leave. SRC-1 reports a product free of suboxides at this oxygen content.

## D-005 Enthalpies, chamber and gas cooler (2026-12-24)
Decision: enthalpies from NIST-JANAF (SRC-6). The combustion releases 2904 kJ per mol of P4 to
P4O10 vapour (3010 to the solid) at 298 K, 1951.6 kW here. Gas leaves the chamber at 900 C (SRC-1
example) and the gas cooler at 400 C, the lower end of SRC-1's range.
Check: the same enthalpy gives 3.98 GJ/h for 170 kg/h of phosphorus; SRC-2 states 4 GJ/h. SRC-3 and
SRC-4 also state 4 GJ/h for 210 kg/h, where this enthalpy gives 4.92 GJ/h; that figure looks carried
over, and it is not used.
Result: the chamber walls take 1418.3 kW (72.7 % of the reaction heat, against the 60 to 65 % the
patents report to steam), the gas cooler 326.3 kW. The patents do not say where the rest of their
heat goes, so their shares are a plausibility check only.

## D-006 Condensation, yield and product (2026-12-24)
Decision: 91 % of the phosphorus is collected as powder (SRC-1 example). The off-gas and the powder
leave the condensation chamber at 110 C (off-gas 100 to 120 C in SRC-1); a closed screw cools the
powder to 40 C (ASSUMED) before packing. The other 9 % stays in the gas as solid fume.
Reason: SRC-1 is the only source read with a yield. Its general text gives 90 % and more with air.
Result: 0.480 kg of phosphorus per kg of powder against the stoichiometric 0.436. Of the phosphorus
91.00 % leaves in the powder, 8.97 % (26.9 kg/h) in the scrubber acid, 0.025 % (0.076 kg/h) in the
vent.
Assumes: the powder is pure P4O10 in the loose hexagonal form. No assay was sourced; arsenic and
other impurities of the phosphorus are not modelled (I-02).

## D-007 Tail-gas scrubber (2026-12-24)
Decision: circulating 85 wt% phosphoric acid hydrates the fume (`P4O10 + 6 H2O -> 4 H3PO4`), and
the make-up water enters over the mist eliminator. The acid leaves at 85 wt%, 100.1 kg/h, **as a
co-product** (D-011). ASSUMED: the strength (the top of SRC-5's 75 to 85 %), complete hydration, a
circulation of 15 t/h over 30 m, and gas saturated with pure water at the outlet.
Reason: SRC-4 absorbs the oxide quantitatively in strong acid. 85 % is a strength that is sold, so
the phosphorus in the liquor is not lost.
Result: the scrubber is modelled adiabatic. Evaporating 76 of the 115 kg/h of make-up water takes up
the heat, and the outlet settles at 41 C. If the gas left dry, the loop would need 51 kW of
cooling instead; the real value lies between. Heat of mixing left out: at most 4 kW.
Rejected: a water scrubber with dilute acid to wastewater treatment (it would lose 9 % of the
phosphorus and load the effluent with 27 kg/h of it).

## D-008 Vent (2026-12-24)
Decision: acid mist of 0.35 kg per t of P2O5 made, the factor of SRC-5 for a glass fibre mist
eliminator, counted as 100 % H3PO4.
Result: 0.240 kg/h of H3PO4, 213 mg per dry Nm3, 0.385 g per kg of powder (0.279 g as P2O5). The
scrubber and eliminator then hold 99.72 % of the fume.
Assumes: a factor for thermal acid plants holds for this tail gas. It has EPA's lowest rating (E),
and the factors for other devices run from 0.06 to 2.73 kg/t.

## D-009 Reaction heat: rejected to cooling water (2026-12-24)
Decision: the chamber, gas cooler, condensation chamber and powder screw are cooled with water
(25 to 35 C, ASSUMED). With the compressor coolers that is 2147 kW, 3.44 kWh/kg.
Reason: the yield, temperature and oxygen used here come from SRC-1's water-cooled apparatus. Its
cool walls carry a protective glassy layer of oxide. No example with steam-raising walls gives a
powder yield.
Variant, not built: SRC-2 and SRC-3 raise steam at 20 to 80 bar in the chamber walls. With the
chamber duty of this balance that is at most 2.2 t/h of saturated steam at 80 bar, 2.27 kWh/kg. It
would turn the largest cooling duty into a by-product, so this entry shows the higher burden of the
two designs (I-03).

## D-010 Balance method and what is not modelled (2026-12-24)
Decision: `scripts/balance.py` (standard library only) solves the material and energy balance; every
number of the flowsheet comes from it (library ADR 0027). No simulator was run.
Reason: no core property package holds phosphorus pentoxide or phosphoric acid; the
balance needs only stoichiometry, enthalpies and the water vapour pressure.
Result: total mass, P, O, N, Ar, H and energy close to rounding, far inside 0.1 %.
Not modelled: P&IDs, lines, instruments and control; equipment sizes; phosphorus storage under warm
water, its melting, filters and sludge; keeping lines warm (about 3 kW, ASSUMED); packing and its
dry gas; powder dust and leaks; start-up, when the vent differs.

## D-011 Preliminary LCI (2026-12-24)
Decision: functional unit 1 kg of powder at the gate, gate-to-gate. The scrubber acid is a
co-product. Allocation by P2O5 content, `method: shares`: powder 0.910, acid 0.090.
Reason: both products are sold for their phosphorus, all of which comes from one combustion. Shares by
P2O5 conserve it: each kg of P2O5 carries 0.436 kg of phosphorus in either product.
Deviation from docs/system-model.md, stated in `lca/lca.yaml`: energy and exergy do not describe the
use of the products, and the price step cannot be run, because no open price was read (I-04). For
comparison: mass of the solution 0.862 / 0.138; all burden on the powder 1.0 / 0.
Links: phosphorus through its registry slug to the shared entry, demineralised water, electricity,
cooling water and wastewater likewise. The acid has its own registry grade
`phosphoric-acid/thermal-85`, so the consumers of wet-process acid keep their supplier.
Consumers: `markets/phosphorus-pentoxide.yaml` makes this entry the supplier of cocarboxylase-1's
feed P2O5F, in place of the P2O5 of wet-process acid.

## Hazards

No HAZOP at the concept stage. The main hazards:
- **White phosphorus ignites by itself in air** near room temperature, and it is very toxic. It
  is stored under water and moved warm in closed, jacketed lines. A leak burns and gives dense acid
  smoke; spilled phosphorus that was put out can reignite when it dries.
- **Phosphorus pentoxide reacts violently with water**, with strong heat and spattering acid. Here
  the chamber and coolers hold cooling water behind the walls: a tube leak puts water onto hot
  oxide and steam into the gas path. The cooling water is the first item for a HAZOP.
- **Corrosive fume and mist**: oxide fume and phosphoric acid mist burn eyes, skin and airways.
  Losing the scrubber circulation sends 62 kg/h of oxide fume to the vent.
- **Unburnt phosphorus** after a flame failure collects in cooler parts and ignites when air
  returns, so the flame and the oxygen of the burnt gas must be monitored.
These are the designer's statements of well-known hazards, not taken from a safety data sheet; a
detailed study must use the current data sheets.

## ASSUMED values (summary)

| what | value | decision |
|---|---|---|
| capacity, operating hours | 5 kt/a, 8000 h/a | D-002 |
| ambient air | 25 C, 60 % relative humidity | D-003 |
| compressor pressure, isentropic and drive efficiency, cooler outlet | 600 kPa(a), 0.75, 0.95, 35 C | D-003 |
| dew point, dryer purge factor | -40 C, 1.15 | D-003 |
| purity of phosphorus and powder | 100 % | D-004, D-006 |
| pressures behind the chamber | see `process/flowsheet.yaml` | D-005, D-006 |
| powder to packing | 40 C | D-006 |
| scrubber acid strength, hydration, circulation, head, pump efficiency | 85 wt%, complete, 15 t/h, 30 m, see script | D-007 |
| cooling water | 25 to 35 C | D-009 |

## Open items

- I-01 The yield of 91 % rests on one patent example at 170 kg/h. A plant figure is needed.
- I-02 Purity: arsenic in the phosphorus goes into the powder and the acid; no open assay was read.
- I-03 Steam from the chamber walls (D-009): needs a powder yield for hot walls.
- I-04 No open price of the powder or of 85 % acid: the price step of the allocation is not tested.
- I-05 No open electricity figure of a plant; the air pressure decides most of it (D-003).
- I-06 The mist factor has rating E and comes from acid plants (D-008).
- I-07 Phosphorus sludge, its contact water and the losses in storage are not in the LCI (D-010).
