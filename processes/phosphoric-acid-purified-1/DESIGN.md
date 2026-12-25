# Wet acid purification decisions

## D-001 · Scope and evidence

This separate continuous train starts at merchant storage after clarification
and post-precipitation in the wet plant (#612). The existing phosphoric-acid
coverage stops at that interface. Under #306 and #174 this entry covers
purification only. Thermal production via phosphorus oxide, downstream
dicalcium phosphate (#1116), uranium (#1166) and targeted cadmium recovery
are excluded. Overlap review uses local coverage and issue context only.

Open patent excerpts consulted December 2026 via indexed English text.
Only facts are used. No drawings, claims or tables reproduced.

- [CN114653095A](https://patents.google.com/patent/CN114653095A/en),
  example producing purified acid 14, HTML without pagination. The 65 kg/h
  MIBK and 13 kg/h acid feeds give the selected mass ratio of five.
  Applying that ratio to conditioned acid here is ASSUMED.
- [US3914382A](https://patents.google.com/patent/US3914382A/en),
  dependent claim describing two countercurrent contacts at 25–50 °C.
  Its lower solvent ratio and acid scrub differ from this case. It supports
  the sequence only. No stage performance is transferred.
- Ullmann's *Phosphoric Acid and Phosphates*, DOI
  10.1002/14356007.a19_465.pub4, 55 pp., §§1.1, 1.2.5–6, 1.3–4,
  issue discovery pointer only. Licensed chapter not consulted here.

MIBK gives a concrete circulation basis. A miscible alcohol needs a
phase-forming salt or other recovery step. Partly miscible alcohols need
mutual-solubility and solvent-loss data. With a distinct organic phase,
ketone, phosphate ester and ether alternatives require separate tie lines,
disengagement and water-release tests. Consider temperature swing only
after measuring partition versus temperature. Full extraction would
increase acid recovery but require deeper depletion and a disposal route
for a poorer residue. Partial extraction trades yield for an acid-bearing
return. Neutralisation and precipitation alone deliver salt liquor and
would need acid regeneration.

## D-002 · ASSUMED design point

Generic integrated site, 8000 h/a, 49.12 kt/a technical solution. No
commercial capacity benchmark. One kg of phosphoric-acid-1 S33 solution
contains about 0.745606 kg H3PO4, equivalent to 0.540 kg P2O5 using
141.943/(2 × 97.994) by formula. S33 mole fractions weighted by upstream
molar masses give approximately 3.86 wt% H2SO4 and 1.28 wt% H2SiF6.
Water closes the rounded assay. Feed arrives liquid at 45 °C. All other
transfers represent cooled liquids at 30 °C and atmospheric pressure,
including condensed overheads. Internal boiling pressures remain open.

All splits in scripts/balance.py are ASSUMED at this single assay and
ratio. No extrapolation to other temperatures, solvent loadings or ores.
P101 represents clarification and selective removal of half the sulfate
as an acid equivalent in a wet reject. This ideal separation omits
precipitant and cake chemistry. Screen feed for organics and arsenic,
add carbon polishing and arsenic precipitation/filtration if required.
Neither species occurs in S33. No kinetic reactor or catalyst is modelled.

X201 lumps countercurrent contacts into 70% acid transfer with most
impurities retained in the aqueous phase. X202 water scrub returns
entrainment to raffinate via M201. X203 water back-extraction recovers
all loaded acid. D401 steam stripping removes residual solvent and
99% of incoming fluorosilicate equivalent. D301 decants and partially
distils lean solvent and condensed heads. The analytical steady state is
48,535 kg/h circulating, 99.98% recycled, 9.707 kg/h MIBK in 100 kg/h of separated water, solvent replaced
one for one. Dissolution losses and fugitive emissions are unquantified.
E402 removes water under vacuum. Phosphate shares are 70% product,
30% fertiliser return, zero assumed loss. Return contains 2236.818 kg/h
H3PO4, 192.8 kg/h H2SO4 and 127 kg/h H2SiF6 in 4386.558 kg/h.

| ASSUMED technical requirement by solution mass | Balance result |
|---|---|
| H3PO4 ≥85 wt% | 85 wt% by concentration specification |
| F ≤10 mg/kg | 1.29 mg/kg as F from H2SiF6 |
| SO4 ≤100 mg/kg | 31.9 mg/kg as SO4 from H2SO4 |
| As ≤1 mg/kg | specified only |
| Total metals ≤20 mg/kg | specified only |

These are screening targets. Food grade would require verified trace
analysis, residual organic limits and qualified polishing.

## D-003 · Utilities and limits

ASSUMED 2300 kJ/kg water and 350 kJ/kg MIBK latent loads, plus 25%
for sensible heat and losses. Concentration alone evaporates 3179 kg/h
(2.03 MW latent minimum). Indirect stripping boils 100 kg/h water.
Recovery allows 200 kg/h water and 2% of solvent circulation as boil-up.
Total delivered LP heat is 0.472 kWh/kg solution, about 0.79 t steam/t
at ASSUMED 2150 kJ/kg condensation. Power allowance for circulation,
mixing and vacuum is 150 kW or 24.4 kWh/t. Condenser cooling, heat of
mixing, vacuum levels and fuel upstream of steam remain unresolved.

Next deliverable is a reviewed split and utility sensitivity study.
Obtain measured acid-water-MIBK LLE data including dissolved salts,
fit electrolyte NRTL, verify VLE and boiling elevation, then size stages
and check solvent carryover and recovery heat. No validated property
package or independent KPI ranges yet. Check fluoride-compatible linings,
corrosion coupons, closed solvent handling, ignition control, vent capture
and segregation of fluoride condensate and hazardous liquid purge before
equipment selection. No layout or safety approval.
