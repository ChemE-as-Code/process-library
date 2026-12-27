# Design decisions

Oleum (32 wt% free SO3) and liquid sulfur trioxide made from the SO3-rich contact gas of the
library's sulfuric acid plant (sulfuric-acid-1), library issue ChemE-as-Code/process-library#1686.
Concept stage: route and boundary, design basis, a PFD whose numbers all come from
`scripts/balance.py` (mass, element and energy balances closed there), BFD and PFD built, a
preliminary gate-to-gate LCI with two Atlas consumers. One entry per decision: what was decided,
why, what was rejected, what it assumes. The numbers live in the YAML files (`process/*.yaml`,
`lca/lca.yaml`) and in `scripts/balance.py`; this file keeps the reasons. Run of 2026-12-17
(cheme-as-code 1.17.0, chemicals 1.5.2).

**Open sources only.** Everything here comes from the EU BREF on large volume inorganic
chemicals, patents read on Google Patents, a supplier's public technical bulletin, the NBS
tables of thermodynamic properties, PubChem, the open `chemicals` package and the library's own
files. The issue is labelled source:ullmann. No encyclopedia (Ullmann's, Kirk-Othmer) and no
licensed database was opened for this process, and no number comes from one. Facts are restated
in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2007), BREF Large Volume Inorganic Chemicals: Ammonia, Acids and Fertilisers (LVIC-AAF), https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf | section 4.4.1 (SO3 + H2O, oleum made by absorbing SO3 in acid); section 4.4.2 (the gas is cooled to about 190 C before the intermediate absorber, and an oleum absorber can sit upstream of it); Table 4.2 (European plants; about 20 of some 50 sulfur-burning plants marked "H2SO4 & oleum") | read | route and its place in the acid plant (D-001, D-004); no oleum tonnages (markets/oleum.yaml) |
| SRC-2 | Outotec Finland Oy, US 9,849,419 B2 (granted 2017-12-26, priority 2014-05-09), process and plant for the production of liquid acid, https://patents.google.com/patent/US9849419B2/en | description and claims (Google Patents prints no column numbers) | full text | an oleum absorber, "preferably an absorber of a sulfuric acid plant" (not placed relative to an intermediate absorber); 33 to 40 % as the typical minimum oleum strength (36 % preferred), 34 % in its example loop; oleum circulated at 40 to 70 C (50 C preferred), gas in at 160 to 240 C, strength held with 98 to 99 % acid (D-003, D-005, D-006) |
| SRC-3 | Canadian Industries Ltd, EP 0189285 A2 (priority 1985-01-21), generation of sulphur trioxide from oleum, https://patents.google.com/patent/EP0189285A2/en | description, example | full text | SO3 stripped from 35 to 40 % oleum (37.5 % in the example, as low as 25 % possible), preheated to 50 to 70 C, with hot dry air (150 C) down to about 10 %, giving a gaseous SO3-in-air mixture for sulphonation (no condensation, no liquid SO3); the spent oleum is fortified or returned to the supplier. Cited for the strengths only, and as the contrast to boiling oleum at 120 to 150 C (D-008) |
| SRC-4 | Outokumpu, DE 10 2005 032 797 A1 (priority 2005-07-14), https://patents.google.com/patent/DE102005032797A1/en | description, claims | full text | SO3 evaporated from oleum of 28 to 64 % down to 5 to 30 % at about 120 C, the depleted oleum recycled to the oleum preheater; the evaporator usually heated with process gas of a sulfuric acid plant or with hot air; the vapour condensed at 40 to 45 C against a coolant held at 25 to 35 C (D-008) |
| SRC-5 | Hubei Xinhui Chemical, CN 101381075 A (application 2008-10-15), https://patents.google.com/patent/CN101381075A/en | description (machine translation on Google Patents) | full text | liquid SO3 from 25 to 30 % oleum, the evaporator heated with the acid plant's converter gas instead of steam, the spent oleum at about 12 % returned to the acid plant's oleum circulation tank, the vapour condensed at about 43 C (D-008) |
| SRC-6 | Veolia North America, Sulfur Trioxide and Oleum, technical bulletin, https://info.veolianorthamerica.com/hubfs/offers/info-sheets/industrial/sulfur-trioxide-and-oleum-push-information.pdf | Table 3 (oleum boiling points, specific gravity, heat capacity); Figure 4B (SO3 vapour pressure over oleum at 20 C, credited to Brand and Rutherford 1952); SO3 data (boiling and freezing points, liquid heat capacity); storage temperature | read | oleum boiling points at 20, 25 and 30 % (121 to 142 C) and the SO3 vapour pressures at 20 C, from which the desorption enthalpy is calculated (D-009); cp of oleum 0.32 cal/(g C) and of liquid SO3; liquid SO3 stored at 35 to 41 C (D-008); SO3 freezing point (process/materials.yaml) |
| SRC-7 | Wagman et al. (1982), The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11 Suppl. 2, https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf | SO3 (g, l), H2SO4 (l and in 1 H2O), H2O (l) | used | formation enthalpies, the heat of vaporization of SO3, cp of H2SO4 (l), the estimate of the dilution heat left out (D-009) |
| SRC-8 | `chemicals` 1.5.2 (Caleb Bell and contributors, MIT), Python API; underlying works CRC Handbook of Chemistry and Physics and ATcT (dHf_298, S_298; methods CRC, ATCT_G), Poling et al., The Properties of Gases and Liquids, 5th ed. (cp_R) and IAPWS-95 (steam saturation), not read here | methods named per value in process/materials.yaml | open-source package queried; single values, facts only | gas dHf_298, S_298 and cp of the contact-gas components (process/materials.yaml, used by scripts/balance.py); the MP-steam saturation temperature 448.5 K at 900 kPa(a) (process/flowsheet.yaml) (D-006, D-008, D-009) |
| SRC-9 | PubChem CIDs 24682, 1118, 962 | identity | used | registry identities |
| SRC-10 | processes/sulfuric-acid-1 (the library) | process/flowsheet.yaml stream S13 (gas to intermediate absorption), product ACID (98.5 wt%), its DESIGN.md D-010 (pump data) | used | the feed gas and the trim acid (D-004, D-005); pump data (D-007) |

## D-001 Route (2026-12-17)
Decision: an oleum tower C-101 in the contact gas of a sulfur-burning double-contact plant,
upstream of the intermediate absorber, irrigated with circulating 32 wt% oleum. The oleum
leaving the tower takes the trim acid (98.5 wt% H2SO4) in the pump tank V-101, is pumped through
the oleum cooler E-101 and split three ways: back to the tower, to the product cooler E-104 and
storage, and to the SO3 distillation. There an interchanger E-102 heats the oleum against the
lean oleum it returns, an MP-steam evaporator E-103 boils SO3 out of it down to 20 wt%, and the
condenser E-105 condenses the SO3 vapour into liquid SO3.
Reason: this is the arrangement SRC-1 describes for oleum (section 4.4.2: an oleum absorber
upstream of the intermediate absorber, the gas already cooled for absorption); SRC-2 describes
an oleum absorber, "preferably an absorber of a sulfuric acid plant", without placing it. SRC-4
and SRC-5 evaporate SO3 from oleum and condense it to liquid SO3; SRC-5 alone returns the spent
oleum to the acid plant's oleum loop (SRC-4 recycles it to its oleum preheater). Oleum and liquid
SO3 come from the same tower, so one process covers both products of the issue.
Rejected: burning sulfur with oxygen or vaporising sulfur for an SO3-only plant (no open process
data read); a separate oleum plant fed with liquid SO3 (it needs the SO3 this plant makes);
blending oleum from liquid SO3 and acid (the same thing downstream of this plant).
Assumes: the oleum tower is a single packed tower with one irrigation loop (no second oleum
stage), and the tower is the only place SO3 is taken from the gas in this process.

## D-002 Capacity and products (2026-12-17)
Decision: 100 kt/a of oleum (12500 kg/h) and 20 kt/a of liquid SO3 (2500 kg/h) in 8000 h/a.
Oleum to storage at 313.15 K and 300 kPa(a). ASSUMED capacities and operating hours.
Reason: no open capacity of an oleum section was read. The SO3 taken up is 7031 kg/h, 21.7 % of
the SO3 in S13: an oleum section that takes about a fifth of a 1000 t/d acid plant's SO3 leaves
the acid plant as its main product. The caprolactam consumer of the library (caprolactam-1) takes
oleum in quantities of this order, and the SO3 rate covers the liquid SO3 that
hydrogen-fluoride-1 takes several times over.
Rejected: sizing on one consumer (the market is not one plant); taking all of S13's SO3 (the
acid plant would no longer make acid).

## D-003 Product strength (2026-12-17)
Decision: oleum with 32 wt% free SO3 (68 wt% H2SO4), registry grade `oleum/free-so3-32`. The
tower loop runs at the product strength, so the product is drawn from the loop and needs no
blending.
Reason: caprolactam-1 takes 32 wt% oleum (its stream OLEF), the one oleum consumer in the
library; SRC-2 names 33 to 40 % as the typical minimum oleum strength (36 % preferred) and runs
its example loop at 34 %, just above it; running the loop at the product strength removes a
blending step.
Rejected: 20 % or 65 % oleum (no library consumer; 65 % is made by blending in liquid SO3);
running the loop at 35 to 40 % and diluting (an extra step for no gain in this model).
Assumes: the grade is the strength caprolactam-1 needs. A consumer of another strength is not
linked to this producer (the grade refuses it).

## D-004 Boundary and the contact gas (2026-12-17)
Decision: the process starts at sulfuric-acid-1's stream S13, the gas to its intermediate
absorber (120971 kg/h, 453.15 K, 128 kPa(a), 11.56 mol% SO3), taken exactly as that flowsheet
states it. The lean gas goes back to the acid plant as product RGAS. For the accounting the gas
is split into its absorbed SO3 (feed SO3A, 7031 kg/h) and the remainder (feed CGR) that passes
through and leaves as RGAS: a virtual split, not a piece of equipment (mixer M-001 joins the two
before the tower). The trim acid (feed ACID) is sulfuric-acid-1's product at 98.5 wt%, 313.15 K,
300 kPa(a).
Reason: the task fixes the boundary at S13 and forbids remodelling the acid plant. With the
split, the SO3 that ends in the products carries the burden of making SO3, and the gas that only
passes through carries none (D-013).
Rejected: a feed of pure SO3 vapour (it would hide the tower's gas cooling, the largest duty);
remodelling sulfuric-acid-1 with the oleum tower inside it (out of scope).
Assumes: S13 does not change when an oleum tower is put in front of the intermediate absorber
(D-011).

## D-005 Trim acid and the reaction (2026-12-17)
Decision: the strength of the loop is held by adding 98.5 wt% acid in the pump tank; its water
reacts completely with SO3 (HYD: SO3 + H2O -> H2SO4, conversion of water 1.0, ASSUMED). The trim
acid is 7969 kg/h, and its water binds 531 kg/h of SO3.
Reason: SRC-2 holds the oleum strength with 98 to 99 % acid. The reaction of SO3 with water is
fast and complete in the liquid (SRC-1 section 4.4.1); a conversion below 1 would leave free water
in oleum, which cannot exist.
Rejected: water as the trim (local overheating and mist; not the patent's practice).

## D-006 Tower and loop temperatures (2026-12-17)
Decision: oleum to the tower at 323.15 K (50 C, the preferred value of SRC-2's 40 to 70 C); gas out
at 333.15 K, 10 K above the oleum fed (ASSUMED); tower sump at 338.15 K (ASSUMED), which sets the
circulation at 923 t/h; tower pressure drop 3 kPa and pump tank at 110 kPa(a) (ASSUMED). The
driving force is checked at both ends of the tower: the SO3 partial pressure of the gas is above
that of the oleum it meets (top 11.6 > 3.4 kPa, bottom 14.8 > 8.8 kPa), with the oleum's SO3
pressure from SRC-6's 20 C data carried to temperature with the desorption enthalpy (D-009).
Reason: SRC-2 gives the loop range; the gas outlet and sump temperatures are not given in any
source read, and they decide how much of the gas's heat the oleum loop takes (D-011).
Assumes: the tower reaches the SO3 uptake set by the product rates (no tower sizing, I-04).

## D-007 Pump (2026-12-17)
Decision: P-101 with 30 m head, 70 % pump and 96 % motor efficiency (as sulfuric-acid-1's acid
pumps, its D-010), density of hot oleum 1900 kg/m3 (ASSUMED below SRC-6's specific gravity of
1.915 to 1.952 at 15.6 C, for the discharge pressure only); 952 t/h through the pump (923 t/h of
it to the tower), 116 kW electric. Cooler pressure drop 50 kPa (ASSUMED).

## D-008 SO3 distillation (2026-12-17)
Decision: 16667 kg/h of 32 % oleum to the distillation; the evaporator E-103 boils it at 115
kPa(a) down to 20 wt% (ASSUMED lean strength, inside SRC-4's 5 to 30 % and above SRC-3's 10 %), at
its boiling point of 418.5 K from SRC-6's boiling points; the 14167 kg/h of lean oleum go back to
the pump tank. Interchanger E-102 with a 15 K approach (ASSUMED) heats the rich oleum to 397.5 K.
The evaporator is heated with MP steam at 900 kPa(a) condensing (medium and pressure both
ASSUMED), 603.1 kW: 471.2 kW desorb the SO3 (D-009) and 131.9 kW heat the rich oleum to its
boiling point. The condenser E-105 condenses the SO3 at 110 kPa(a) (ASSUMED), where pure SO3
condenses at 319.5 K, and cools it to 311.15 K (38 C, inside SRC-6's storage range of 35 to
41 C) on a tempered loop to cooling water; 421.6 kW.
Reason: SRC-4 and SRC-5 boil SO3 out of 25 to 64 % oleum; SRC-5 returns the spent oleum to the
acid plant's oleum loop, SRC-4 recycles it to its oleum preheater; SRC-3 strips the SO3 with hot
air instead of boiling it and makes no liquid SO3. SRC-4 and SRC-5 condense the SO3 at 40 to
45 C against a tempered coolant because SO3 freezes at 16.8 C (gamma form, SRC-6). Boiling near atmospheric pressure keeps the evaporator at
about 145 C, which MP steam covers.
Rejected: a stripping column with reflux (a single evaporation gives SO3 free of acid at the
strengths read; reflux is not needed for the concept balance); LP steam (it would not reach
145 C with a reasonable approach); heating the evaporator with hot process gas of the acid
plant, as SRC-4 and SRC-5 do (that gas lies outside this boundary at S13 and is already used in
sulfuric-acid-1's heat recovery; taking it would change that plant's balance, which this process
does not remodel, D-004, D-011). The duty is the same whatever the medium; only the LCI's steam
burden depends on this choice.
Assumes: the SO3 vapour carries no H2SO4 (its vapour pressure over 20 to 32 % oleum is far
below that of SO3) and no non-condensables are vented (I-03). Not in the base case: the
stabiliser added to liquid SO3 against polymerisation, the storage and the loading.

## D-009 Thermochemistry (2026-12-17)
Decision: formation enthalpies of SO3 (g, l), H2SO4 (l) and H2O (l) from the NBS tables (SRC-7);
ideal-gas heat capacities of the contact gas from `chemicals` (SRC-8). The heat released when SO3
dissolves in oleum is the desorption enthalpy of SO3 from oleum, calculated from SRC-6 by
Clausius-Clapeyron between the SO3 vapour pressure at 20 C and the boiling point at atmospheric
pressure for 20, 25 and 30 wt% oleum: 54.61, 54.16 and 54.19 kJ/mol. Their mean, 54.32 kJ/mol, is
used for all strengths and temperatures of the process (ASSUMED constant), in the vapour
pressures and boiling points and in the enthalpies alike: the dissolved SO3 has the enthalpy of
SO3 gas at the same temperature less 54.32 kJ/mol, so the balance absorbs and desorbs SO3 with
exactly that heat at the tower's and the evaporator's temperatures. The heats of mixing of H2SO4
with dissolved SO3 and of the trim acid's water are taken as zero (ASSUMED). An
order-of-magnitude estimate of what that leaves out: the NBS integral heat of solution of H2SO4
in one H2O (-27.8 kJ/mol) applied to all the trim acid's water gives 51.2 kW, under 1 % of the
cooling. It likely understates the heat: that value is the average over 0 to 1 mol of water per
mol of H2SO4, and the trim acid's water sits at about 0.08 mol per mol H2SO4, where each mol of
water releases more than the average. Liquid heat capacities: oleum 1.34 kJ/(kg K) (SRC-6), as
the mean of 32 wt% oleum between 298 K and the evaporator's 418.5 K; since the dissolved SO3
carries the gas's cp, the H2SO4 in the oleum is given the cp that makes that mean (1.65
kJ/(kg K), ASSUMED); H2SO4 (l) of the trim acid from SRC-7, liquid SO3 3.22 kJ/(kg K) (SRC-6).
Reason: no open source with an enthalpy-concentration chart of oleum was found; the vapour
pressure and boiling data give the one heat that matters (SO3 into and out of oleum) from open
numbers, and the three strengths agree within 1 %. It is close to the heat of vaporization of
pure SO3 at 298 K (45.3 kJ/mol from SRC-7) plus a heat of solution, as expected.
Rejected: values from encyclopedias (licensed); a heat of solution fitted to unread data.

## D-010 Cooling water and power (2026-12-17)
Decision: cooling water 298.15 K supply and 308.15 K return (ASSUMED, as sulfuric-acid-1), one
utility terminal CW carrying E-101, E-104 and E-105 (5903.7 kW). Power for P-101 only (115.8 kW);
no fans or other drives are counted.

## D-011 Integration with the acid plant (2026-12-17)
Decision: the lean gas (RGAS, 333 K) leaves the process. It is not fed
back into sulfuric-acid-1's model, and that plant's balance is not changed.
Reason: the task fixes the boundary. Put in front of a real intermediate absorber, the oleum
tower takes the gas from 453 to 333 K and takes 21.7 % of its SO3: the intermediate absorber then
gets a colder, leaner gas and its acid coolers reject less heat. Most of the 3.8 MW of gas sensible
heat that E-101 rejects here would otherwise be rejected there, so for the site as a whole the
oleum section's net cooling is much less than this process's own cooling. That shift is not
credited in this process (I-02).

## D-012 Electronic-grade sulfuric acid excluded (2026-12-17)
Decision: not in the base case. Semiconductor-grade acid is made by absorbing distilled SO3 in
ultrapure water or high-purity acid; it would be a further step on the liquid SO3 (product SO3L)
with its own purification, packaging and analysis, none of which an open source read gives
numbers for.

## D-013 LCA and allocation (2026-12-17)
Decision: functional unit 1 kg of oleum (product OLEUM), gate-to-gate, case design. Multi-output
process (oleum and liquid SO3), allocated by SO3 content (free SO3 plus the SO3 bound in H2SO4):
`method: shares`, OLEUM 0.814, SO3L 0.186, with a stated deviation from docs/system-model.md. The
products share the tower, the loop, the acid and the SO3 feed. The SO3 distillation's own duties
serve only the liquid SO3, but core's study cannot subdivide single exchanges (I-09). Both
products are SO3 carriers, so energy or exergy content does not reflect their use, and the
price-ratio test cannot be run (no open price read, I-05). The process only redistributes SO3, so
the SO3 content is the physical relationship that conserves the sulfur: each kg of liquid SO3 is
allocated 1.00 kg of SO3 equivalent, each kg of oleum 0.875 kg. Comparison: by mass (0.833 /
0.167) each kg of either product would carry 0.469 kg of SO3 and 0.531 kg of acid, 0.359 kg of
sulfur, against 0.400 kg in liquid SO3 and 0.350 kg in oleum: the liquid SO3, which
hydrogen-fluoride-1 takes, would be under-burdened by about 10 % and the oleum over-burdened by
about 2 %. Amended 2026-12-17 in review (first drafted with mass allocation).
Feeds: SO3A to the shared `sulfur-trioxide` entry (its open variant the Tier-0 contact-process
estimate from sulfuric-acid-1's data), ACID linked to sulfuric-acid-1, MP steam as heat delivered;
CGR and RGAS free (gas that passes through). Emissions: SO3 and acid mist in the lean gas are not
counted here: the gas goes back to the acid plant, whose stack is that plant's (emission
exclusions fugitive leaks, storage tanks and the condenser vent, I-03).
Consumers linked (Atlas, lca/mappings.yaml of each; both consumers' lca.yaml and DESIGN.md
name the link):
- caprolactam-1 feed OLEF -> product OLEUM, kg for kg: the same 32 wt% composition.
- hydrogen-fluoride-1 feed OLEUM -> product SO3L, kg for kg. That exchange counts only the free
  SO3 of its oleum (its stream S31 is pure SO3, its D-007) and the acid in feed ACID. Linking it
  to the oleum by SO3 content (`content:`, ADR 0043) would count that acid twice, so it is linked
  to the liquid SO3.
Both links pass the strict LCI build; the market `markets/oleum.yaml` (oleum-1 at a share of 1.0,
ASSUMED) serves other consumers of the grade.

## D-014 Family and benchmarks (2026-12-17)
Decision: family `sulfuric-acid`, two KPIs in `benchmarks/sulfuric-acid.yaml`: the steam heat per
kg of liquid SO3 (0.241 kWh/kg here, of it 0.188 kWh/kg the desorption enthalpy, the floor) and
the cooling per kg of SO3 absorbed (0.840 kWh/kg here). Both are `no_open_reference`: none of the
sources read gives a plant's specific steam or cooling of an oleum section.

## ASSUMED values (summary)

24 values are ASSUMED; everything else in the flowsheet is calculated by `scripts/balance.py`
from them, from sulfuric-acid-1's S13 and ACID, and from the open data of D-009.

| what | value | decision |
|---|---|---|
| oleum and liquid SO3 capacities | 12500 and 2500 kg/h | D-002 |
| operating hours | 8000 h/a | D-002 |
| oleum to storage | 313.15 K, 300 kPa(a) | D-002 |
| conversion of the trim acid's water | 1.0 | D-005 |
| gas out of the tower | 333.15 K | D-006 |
| tower sump | 338.15 K | D-006 |
| tower pressure drop, pump tank pressure | 3 kPa, 110 kPa(a) | D-006 |
| pump head, pump and motor efficiency | 30 m, 0.70, 0.96 | D-007 |
| density of hot oleum (discharge pressure only) | 1900 kg/m3 | D-007 |
| cooler pressure drop | 50 kPa | D-007 |
| lean oleum strength | 20 wt% | D-008 |
| evaporator and condenser pressure | 115 and 110 kPa(a) | D-008 |
| interchanger approach | 15 K | D-008 |
| evaporator heating medium and its pressure: MP steam | 900 kPa(a) | D-008 |
| desorption enthalpy constant over strength and temperature | 54.32 kJ/mol | D-009 |
| cp of the H2SO4 in oleum (32 wt% oleum averages 1.34 kJ/(kg K)) | 1.65 kJ/(kg K) | D-009 |
| heats of mixing (H2SO4 with SO3, trim water) | 0 (estimate 51 kW, likely low) | D-009 |
| cooling water supply and return | 298.15 / 308.15 K | D-010 |

Chosen from a sourced range, not ASSUMED: loop at 323.15 K (SRC-2), liquid SO3 at 311.15 K
(SRC-6), product and loop strength 32 wt% (caprolactam-1).

**How much of the energy rests on assumptions.** Of the 6.62 MW of utilities (cooling 5.90,
steam 0.60, power 0.12), the cooling of the gas from 453 to 333 K (3.81 MW, 64.5 % of the cooling,
about 57 % of all) follows from the ASSUMED gas outlet temperature, and the product cooler
(0.05 MW) and the evaporator's sensible part (0.13 MW) from ASSUMED temperatures; together about
60 % of the energy. The absorption heat (1.33 MW), the SO3 condensation (0.42 MW) and the
desorption heat (0.47 MW, 78 % of the steam) are calculated from open data; their one assumption
is that the desorption enthalpy stays constant, which the balance holds exactly.

## Open items

- I-01 The freezing point of 32 % oleum was not read (SRC-6 gives about 19 C for 30 %); it decides
  the tracing of the product lines and storage.
- I-02 The effect on sulfuric-acid-1 (D-011): a colder, leaner gas into its intermediate absorber,
  less heat to its acid coolers, a lower acid output by the SO3 taken here. A combined case would
  show the net site utilities.
- I-03 Non-condensables in the SO3 vapour (dissolved SO2, O2, N2 from the oleum) and the vent of
  E-105 back to the gas: not modelled; the vent is an emission exclusion of the LCA.
- I-04 No tower sizing: packing, height and liquid load of C-101 and the evaporator's area.
- I-05 No open price of oleum or liquid SO3: the allocation's price-ratio test is not confirmed
  (D-013).
- I-06 The stabiliser of liquid SO3, the storage, loading and the SO3 fume scrubbing are not
  modelled (D-008).
- I-08 The coverage rank 192 is provisional: it renumbers at merge if another candidate took it.
- I-09 Allocation by subdivision: the SO3 distillation's steam (E-103) and the condenser's share of
  the cooling (E-105) serve only the liquid SO3, but core's study allocates the whole process by
  one set of shares. With per-exchange subdivision the liquid SO3 would carry those duties alone
  and the shared tower, loop, acid and SO3 feed by SO3 content (D-013).
