# Technical DVB design decisions

## D-001 — Boundary and evidence

Issue #1485 covers two feed families. This entry stops at inhibited technical
divinylbenzene (DVB) for cross-linking. The existing ethylbenzene-1 route
can consume polyethylbenzenes by transalkylation. Diverting a cut competes
with that use. Purchasing purified mixed diethylbenzene (DEB) avoids assigning
a fictitious export to that plant. An alternative is to fractionate a light
polyethylbenzene stream on site, adding feed losses and reboiler load.
A para-enriched route would need isomer separation and a different assay.
The steam train and vacuum recovery in styrene-1 are useful analogues, but
a second unsaturation and retention of ethylvinylbenzene (EVB) change both
the reactor and the separation target.

No existing coverage row makes this grade. Based on the supplied tracker
notes (#306, #174, #975, #1155 and #1520), keep feed alkylation, SBR,
resin manufacture and vinyltoluene from ethyltoluene outside. No child
issue created. Live tracker status was unavailable for this offline review.

Sources reviewed 2026-12-26, facts used in original calculations only.

- [UNIDO 16155, Technologies from developing countries, India and Yugoslavia](https://downloads.unido.org/ot/48/13/4813253/15001-20000_16155.pdf#page=18),
  open PDF, technical DVB entry, specification and capacity sections read.
  The small plant utility example lacks the service breakdown for this case.
- [JPH06184011A](https://patents.google.com/patent/JPH06184011A/en),
  open machine translation, abstract, operating discussion and claims 1 and 3
  reviewed. Its pressure basis is gauge. Its envelope supports a reduced
  pressure steam bed. The older para-rich case discussed there cannot
  establish mixed-cut yields.
- [Bell et al., chemicals 1.5.2](https://github.com/CalebBell/chemicals),
  MIT package, individual Hfg calls checked. Formula masses use abridged
  IUPAC 2021 atomic weights.
- Issue pointers only, chapters not independently accessed here. Ullmann
  [Hydrocarbons, pub3](https://doi.org/10.1002/14356007.a13_227.pub3)
  §§3.4 and 3.6 pp.42–43 and [Styrene, pub2](https://doi.org/10.1002/14356007.a25_329.pub2)
  §8 pp.539–542. No chapter data or illustrations used. No redistribution
  of source documents or inference of design approval.

## D-002 — Product basis

ASSUMED 800 t/a over 8000 h at a generic site, within the UNIDO capacity
envelope. Select a point within its technical grade ranges. Each kg at
288 K and 101 kPa absolute contains 540 g DVB, 420 g EVB, 20 g DEB,
19 g heavy aromatics and 1 g 4-tert-butylcatechol (TBC, UNIDO dose).
The heavy identity is an ASSUMED naphthalene equivalent. Actual impurity
limits, storage duration and customer acceptance need confirmation.

## D-003 — Isomers and yields

All performance values ASSUMED. Fresh liquid at 300 K and 101 kPa absolute
is idealised as pure DEB. Assign ortho to the ring closure demand (2.826%
of fresh DEB), split the remainder two parts meta to one para, and carry
that ratio through EVB and DVB. Assume all ortho reacts and recycle contains
only meta and para. At 75% total conversion per pass, 4% of converted
non-ortho feed cracks. The product fixes the second extent. The network is

- C10H14 → C10H12 + H2
- C10H12 → C10H10 + H2
- C10H14 → C8H10 + C2H4
- C10H14 → C10H8 + 3 H2

On converted DEB the molar destinations are 52.80% DVB, 40.44% EVB,
3.88% cracking and 2.88% ring closure. With complete return except product
slip, overall conversion is 105.446/107.446 or 98.14%. These yields follow
from the chosen assay. Catalyst ageing and polymer formation are unresolved.

For comparison, [JPH06184011A, paragraph 0002](https://patents.google.com/patent/JPH06184011A/en)
reports a conventional process at about 78% DEB conversion with molar
selectivities of about 45% DVB and 44% EVB.

The pure DVB floor is 134.222/130.190 = 1.031 kg/kg. For the grade,
0.54 × 1.031 + 0.42 × 134.222/132.206 + 0.02 gives 1.00313 kg/kg
before heavy formation. Naphthalene in product and purge adds 0.03037
and ethylbenzene plus ethylene adds 0.04096, giving 1.07446 kg/kg.
The script closes recycle algebraically. The tests check mass and C/H/O
at each step independently of steam dilution.

## D-004 — Reactor and heat

Select 893 K, 65 to 60 kPa absolute and 4 kg steam/kg reactor DEB
within the patent window (600–700 °C, 3–15 by mass). ASSUMED heated
fixed bed of promoted iron oxide, isothermal vapour. No credible bed
sizing, activity curve, catalyst life or replacement rate yet.

Gas formation enthalpies at 298 K (kJ/mol) use the following methods
from `chemicals.Hfg` 1.5.2.

- API_TDB_G: para-DEB (105-05-5, −20.37).
- CRC: ethylbenzene (100-41-4, 29.9), styrene (100-42-5, 147.9) and
  naphthalene (91-20-3, 150.6).
- ATCT_G: ethylene (74-85-1, 52.56) and hydrogen (1333-74-0, zero).
- JOBACK: DVB (1321-74-0, 226.19) is a Joback group-contribution
  estimate, the only method available for this CAS in version 1.5.2.

ASSUMED EVB equals DEB plus the styrene minus ethylbenzene increment.
The 40.767 kW reaction duty depends on the Joback estimate for DVB.
The script sums each reaction extent times its enthalpy change.
Temperature correction, isomer differences and losses are omitted.

ASSUMED electric preheat and reaction at unit efficiency, no fired fuel.
Steam enters at 457 K and 11 bar absolute. Constant heat capacities
(steam 2.1, water 4.2, organics 2 kJ/kg/K), latent heats (water 2300,
organics 330 kJ/kg) and water condensation at 360 K screen the heater
and cooler. Ignore recycle sensible credit and approximate effluent
sensible load by feed mass. Cooling water is 298.15 to 303.15 K. Book 10 kW
at dispatch for combined pumps, vacuum and chilling. Chiller heat rejection,
heat recovery, pressure restoration and vacuum ingress need separate models.
The inventory per tonne includes 5624 kg dilution steam, 2530 kWh electricity,
578 kWh reboiler heat and 6843 kWh heat rejection. This is a utility
estimate without rigorous energy closure.

## D-005 — Work-up and limitations

ASSUMED perfect gas, aqueous and organic disengagement at 308 K, then
three vacuum columns. C101 removes ethylbenzene, C102 returns 33.149 kg/h
DEB, C103 sends 1 kg/h of naphthalene with 0.05 kg/h process TBC to
residue. Add separate product TBC after condensation. The model treats
TBC as a neat mass equivalent and ignores carrier and degradation.

ASSUMED absolute pressures 3, 2 and 1 kPa and bottoms 344, 349 and
355 K respectively. Keep all below a provisional 363 K polymerisation
screen. This is an assumed design constraint with no demonstrated safe
hold time. The rich naphthalene purge may crystallise. Verify the liquid
range, inhibitor distribution, oxygen requirements, emergency cooling,
runaway relief, hydrogen ignition risk and materials compatibility before
equipment selection. No safeguards credited.

For a saturated liquid binary feed the script uses constant relative
volatilities 3 (EB/DEB), 1.25 (DEB/EVB) and 1.4 (DVB/naphthalene).
Use key-normalised mole fractions and finite traces for ideal sharp
splits (ASSUMED 0.999 overhead light key in the first two, 0.0001 and
0.001 bottoms light key in the first and last). Fenske gives 14.67,
44.66 and 30.43 minimum stages. The equilibrium feed pinch gives minimum
reflux ratios 4.784, 8.835 and 0.211. Assume 1.5 times minimum and
constant latent load for reboilers and condensers with 450 kPa absolute,
421 K LP steam. These limits cannot establish feasible pressure drops,
temperature profiles or residence times. Next obtain isomer vapour pressures,
test low-pressure NRTL against measured VLE and water LLE, and reconcile
column recoveries and polymerisation kinetics. DWSIM and Aspen were not run.

## D-006 — Inventory decision

See [allocation and waste routes](lca/README.md). The para proxy
ignores the opportunity cost of diverting mixed DEB. Catalyst, fugitive
emissions, entrainment, storage and capital goods are gaps. The two
styrenics KPIs have no comparable open range. As a follow-up, obtain a
dry bead cross-linker assay before changing the styrene-only ion-exchange-resin
proxy. For an active DVB fraction x trial x/0.54 kg of grade per kg of dry
beads, correcting for EVB incorporation and nonreactive losses. No shared
mapping changes here. This concept remains unreviewed.
