# Hydrogen from coal

## D-1 Route and boundary

Use the slurry-fed oxygen-blown entrained gasifier of
[brief 1305](../../docs/discovery/1305-coal-gasification.md#screening-balance).
The [NETL Gas Turbine Handbook §1.2.1](https://netl.doe.gov/sites/default/files/gas-turbine-handbook/1-2-1.pdf),
“Entrained Flow”, PDF pp. 3–4, explains why short residence favours hot,
oxygen-fed operation with slag removal.
[Air Products, Kingsport Site](https://www.netl.doe.gov/sites/default/files/netl-file/lpmeoh-oct1998.pdf),
PDF p. 6, documents purchased oxygen, quench, partial shift and Rectisol
on bituminous coal. Use that front-end precedent with full shift for H2.
[DOE/NETL-2022/3241](https://www.osti.gov/servlets/purl/1862910),
pp. 171–173, Case 4, supports coal gasification with sulfur removal, PSA
and a combustible purge. Its MDEA section leaves bulk CO2 for the PSA.
Keep the library coal routes' cold methanol separation to give distinct
acid gas and pure CO2 outlets. Vent all fossil CO2 without capture credit.
Case 5 includes capture (Exhibit 2-20, p. 36) and is outside this boundary.

Take delivered dry hard coal (supply analogue
[hard-coal-preparation-1](../hard-coal-preparation-1/), assay match OPEN),
[asu-1](../asu-1/) GOXP, water and grid power. Send H2S to external Claus
([sulfur-recovery-1](../sulfur-recovery-1/)), slag and sour water to
external treatment. Export low-pressure PSA tail gas for external firing
instead of raising steam with it as in NETL §4.5.3. Treat as a residual
gas without displacement or revenue credit. GLO, 2027 denotes a generic
study in its preparation year. Inventory gaps remain for external services.

## D-2 Balance and product

Retain the ASSUMED batch of [ammonia-coal-1 D-2](../ammonia-coal-1/DESIGN.md)
and [methanol-coal-1](../methanol-coal-1/DESIGN.md) gasifier basis for comparison.
Use integer atomic masses and silica ash to close the surrogate exactly.
Per 1500 kg C100H80O10N2S plus 150 kg inert ash, 39.5 kmol oxygen and
120 kmol slurry and quench water give 90 CO, 10 CO2, 60 H2, 99 steam,
one N2 and one H2S (kmol). Unlike methanol production, no CO is needed
downstream. Keep ammonia's full sour shift, consuming 90 steam to reach
150 H2. ASSUMED complete conversion, pure oxygen approximation to 99.5%
supply, perfect acid gas separation and no solvent losses isolate the
stoichiometric limit. Sour water is represented by the nine remaining
kmol water, with trace contaminants unresolved.

Replace nitrogen addition and synthesis with the specified PSA split of
[hydrogen-1 D-008](../hydrogen-1/DESIGN.md). ASSUMED 88% recovery gives
132 kmol H2 plus 132/999 kmol nitrogen at 99.9 mol% H2. The remainder
leaves in S12. ASSUMED 100000 Nm³/h product at 0 °C and 101.325 kPa
(ideal 22.414 m³/kmol) matches that study in volume. Rounded masses give
9039 kg/h including nitrogen. NETL p. 172 uses 85% recovery at the same
nominal purity and adds pipeline compression. Its larger design is a
comparison only. Dry coal demand here is below its 6.85 kg/kg design
point (pp. 24, 173), consistent with higher recovery and ideal conversion.
The direct vent is 4400/264 = 16.67 kg CO2/kg contained H2. NETL's
plant stack point of 17.9 kg CO2/kg H2 (p. 175, Exhibit 4-21) exceeds
our 16.44 per kg product for the same yield reasons. Its
life-cycle result (PDF p. 27) includes upstream burdens and cannot
benchmark that vent.

## D-3 Conditions and energy

ASSUMED stream states follow ammonia-coal-1 D-3 through the wash for
consistent pressure losses, quench, shift and refrigeration. Rewarm and
boost from 2500 kPa to deliver PSA product at 2850 kPa absolute and
313 K, with tail gas at 130 kPa per hydrogen-1 D-008 (ASSUMED same
temperature after ambient warming). Book site power once at this step.
ASSUMED 10 MW rounds NETL p. 173 non-ASU balance-of-plant plus AGR
loads scaled by hydrogen output down to one significant digit, allowing
for omitted pipeline compression. No turbine credit. ASSUMED internal
heat recovery supplies shift steam. Heat integration and cooling are OPEN.

## Evidence gaps

The [IEA 2023 executive summary](https://www.iea.org/reports/global-hydrogen-review-2023/executive-summary)
did not establish a coal-specific share and intensity pair. Full report
locators remain OPEN. [IPCC 2006 vol. 3 ch. 3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_3_Ch3_Chemical_Industry.pdf)
returned an access challenge. OPEN for a comparable plant range.
