# Concentrated nitric acid concept — issue 1500

## D-001 — Product and boundary

ASSUMED generic colocated operation for 8,000 h/a at 1,000 kg/h of liquid 60 wt% feed
(298 K). The 608 kg/h liquid leaving at 303 K meets the 98 wt% minimum. This gives
4,864 t/a sold and 4,784 t/a contained HNO3. Storage and transportation are outside.
White acid is the intent. Colour and dissolved NOx limits are unresolved, so no
white or red fuming certification follows from this assay.

The existing nitric-acid coverage entry is distinct from this
finishing operation. Issue 119 and nitric-acid-1 stop at weak acid. Nitrobenzene-1
(#578), adipic-acid-1 (#600) and nitromethane-1 (#1407) use acid within other processes.
Their internal recovery steps do not supply this product. Parent topics #306 and #174
remain separate. No downstream demand is assumed.

Ordinary rectification of weak feed encounters the binary azeotrope. The dissolved
salt lowers the escaping tendency of water, allowing acid-rich overhead. Clean feed
avoids importing spent-acid impurities into the salt loop. Sulfuric acid from
sulfuric-acid-1 could instead serve as dehydrating agent with a spent-acid recovery
train. That route, reprocessing nitration residues and direct production via liquid
dinitrogen tetroxide are excluded.

## D-002 — Specified splits and recycle

[US3106515A](https://patents.google.com/patent/US3106515A/en), description, worked
example immediately before the claims, read online. Its 60 wt% feed, approximately
five parts salt solution per part feed, 73.5 wt% circulating strength and reflux
ratio near two motivate this case. Reported overhead of at least 98.5 wt% supports
the target. The model's net top cut is slightly less concentrated. The example uses
a different heater and stripping arrangement. Its dilute salt strength is not imposed.
[US4925936A](https://patents.google.com/patent/US4925936A/en), batch magnesium nitrate
examples, excerpt read, supports vacuum salt recovery only. That feed contains
other acids. Neither example qualifies a continuous plant here.

ASSUMED values in scripts/balance.py include all temperatures and pressures except
the approximate hot salt return temperature informed by US3106515A. E-101 warms feed
before C-101. The stripper and internal reflux are included in C-101. E-102 condenses
the net overhead. V-101 sends a nominal 1 kg/h of pure acid vapour equivalent to T-301.
E-201 includes vacuum generation, condensation and return pumping. T-301 uses this
weak condensate to capture all acid vapour. The absorber represents total uptake,
without an explicit carrier gas. M-301 collects the wash and bleed for treatment.
Returning condensate upstream could reduce wastewater but receives no credit here.

Of 600 kg/h HNO3, 598 leave as product (99.67% recovery), one follows the evaporator
condensate and one enters the absorber. Both losses reach treatment. ASSUMED zero
unabsorbed HNO3, salt carryover, decomposition and NOx formation. No reaction,
catalyst or kinetic reactor is included. Real tail gas, air demand and bleaching
efficiency require measurements. Zero emissions here are a modelling gap.

The recycle is solved algebraically. For lean salt mass S and bleed fraction b,
dry replacement is bS and the retained water is (1-b) times regenerated water.
The evaporator removes the remaining excess water. A nominal b of 0.0001 tests
nonzero losses with clean feed, without any measured purge basis. Verify impurities,
salt solubility, hydrates and crystallisation before using this rate. No qualified
electrolyte property method is used. Fit electrolyte NRTL to ternary boiling,
vapour composition and salt solubility data before predicting stages or duties.
The [ORNL ternary VLE study](https://doi.org/10.2172/6109257) (June 1983,
summary §1, digital scan p. 4, read online) reports appreciable error even
with composition-dependent activities. Its unsuccessful pseudobinary treatment
is a reason to require experimental vapor compositions before replacing the split.

## D-003 — Utility screening

ASSUMED single effect without heat recovery. The preheater uses 3 kJ/kg/K for
feed, and the reboiler covers further sensible heating plus three times the net
overhead at an effective 650 kJ/kg. Evaporation allows 2,400 kJ/kg water plus
10 K of liquor heating at 2 kJ/kg/K. These are screening allowances, with no
heat of mixing model. Pressure and boiling point elevation need joint verification.
The utility metadata refer to D-007 below.

MP steam at 1.6 MPa absolute supplies 707.24 kW or 1,183 kWh/t contained acid.
At ASSUMED 1.93 MJ/kg delivered this is about 2.21 t steam/t HNO3. Condensate
return outside the boundary. Vacuum and pumps take an ASSUMED 12 kW in aggregate.
Cooling at 298 to 308 K rejects all heat and work as a first approximation.
No direct fuel. No matched open steam consumption verified for this configuration.

[Tempco saturated steam data](https://www.tempco.it/wp-content/uploads/2012/12/Steam_temp_pres.pdf#page=3),
0.2 bar absolute entry consulted online. Rounding the pure-water latent heat
down to 2,350 kJ/kg gives a 254.5 kW single-effect evaporation floor versus
about 290 kW charged to E-201. This independent check excludes sensible duty,
salt effects and heat integration. It cannot verify achievable purity.

## D-004 — Inventory and review

The functional unit is one kg of saleable solution. Pin the feed and shared weak-acid
background to nitric-acid-1 product ACID, by solution mass once. The concentrated
grade remains a purification product under ADR 0068. No terminal exemption.
Dry salt replacement uses a provisional equal-mass magnesium oxide background.
It overcounts magnesium and misses nitric acid and drying. Replace with a supplier
inventory. Generic wastewater treatment cannot establish nitrogen removal.
Site utilities, salt supply and neutralisation need local data before comparing routes.

Review oxidising acid compatibility, NOx exposure, hot nitrate contamination,
vacuum failure, corrosion and off-gas containment. Materials selection by acid
strength, temperature and contamination, relief sizing, safeguards and equipment
dimensions remain open. The lists are proposed services only. No layout or sign-off.

## D-007 — Utility conditions

ASSUMED saturated MP supply near 474.5 K, 10 K steam approach and 5 K cooling
approach for screening. The cooling and power exchanges are site services.
Check the full condenser temperature profile and vacuum system before sizing.

## Sources and reuse

Ullmann's *Nitric Acid, 1. Production*, [pub2](https://doi.org/10.1002/14356007.a17_293.pub2),
§3.3 pp. 21–24, §4.8.4 p. 39 and §4.9.2 p. 41, discovery pointer supplied by
issue 1500. No licensed chapter consultation or numerical inputs here. Open links
above consulted 2026-12-26 for facts only. No redistribution rights assumed.
