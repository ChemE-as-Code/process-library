# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Polyvinyl chloride by batch suspension polymerisation of vinyl chloride monomer (S-PVC), issue
ChemE-as-Code/process-library#461, a batch entry of the library (coverage rank 26, variant
`suspension`). Concept stage: design basis, batch recipe, balanced BFD/PFD, thermal screening of
the closed batch and a preliminary gate-to-gate LCI linked to vcm-1. Out of scope here: P&IDs,
layout, HAZOP, TEA, datasheets.

Starting point (2026-11-19): library `main` (c241d8d7) with the core pin 0e85885 (v1.12.0 and
the QSDsan integration). Core has the batch reactor with its duty on an energy stream (ADRs
0050, 0059), recycles with tear streams (ADR 0060), component separators (ADR 0070), the solid
separation and the dryer (ADR 0057), the batch recipe with vessel, jacket and heat-up (ADRs
0051, 0052, 0063) and the thermal screening (ADRs 0058, 0069). Library ADR 0035: one dedicated
train (four autoclaves taking the batches in turn), no campaigns. Templates:
`oxalyl-chloride-1` (batch entry, recipe, screening), `n-bromosuccinimide-1` (solids, dryer).
Requires cheme-as-code 1.12 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2007) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), August 2007, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf | chapter 5: 5.2.1 (raw materials: suspending agents about 1 kg/t, initiators below 1 kg/t VCM, short-stops below 1 kg/t), 5.2.3 (water and additives charged, air removed by vacuum or nitrogen, VCM charged; 0.4 to 1.2 MPa, 35 to 70 C, 85 to 95 % converted; unconverted VCM vented to a gas holder or the recovery; S-PVC always batchwise in a stirred vessel, particles 50 to 200 um, closed-reactor technology opened less than once in 100 batches), 5.2.4 (stripping batchwise or continuously with steam), 5.2.5 (centrifuge, fluid-bed, cyclone or flash dryer), 5.2.7 (VCM recovery by condensation at low temperature and raised pressure, gas holder, vent treatment, polyperoxides), 5.2.8 (water stripper, flocculation), Table 5.4 (VCM in the product 5 g/t general purpose, 1 g/t food and medical), Table 5.5 and 5.3.2.1 (S-PVC emissions; German plants 1 to 4 m3/t of wastewater), Table 5.9 (S-PVC 2 to 3 GJ/t thermal, 0.7 to 1.1 GJ/t electrical), Table 5.10 (an example plant: 3.1 m3/t water, 0.879 t/t steam, 139 kWh/t without off-site and utilities); 13.4 (BAT for PVC: BAT 3 reactor emissions, BAT 4 stripping of the suspension, BAT 5 stripping, flocculation and biological wastewater treatment, BAT 6 cyclones for S-PVC, BAT 7 treatment of the recovery's VCM emissions by absorption, adsorption, catalytic oxidation or incineration, BAT 9 accidental emissions: inhibitor, emergency cooling, emergency power for agitation, controlled emergency vent), Table 13.9 (S-PVC: 18 to 45 g/t total VCM, 10 to 40 g/t dust) | read (PDF, 2026-11-19); EU document, facts only | D-001 to D-011, benchmarks |
| SRC-2 | US 6 825 288 B2 (Shin-Etsu Chemical, 2004): Method of producing of vinyl chloride-based polymer, https://patents.google.com/patent/US6825288B2/en | Example 1: a 130 m3 stainless autoclave with jacket, cooling baffle and reflux condenser; 56.8 t deionised water, 13.7 and 2.9 kg of partially hydrolysed polyvinyl alcohols and 5.6 kg of hydroxypropyl methylcellulose; degassed to 8.0 kPa; 46.3 t VCM; 22.5 kg di-2-ethylhexyl peroxydicarbonate; heated with 80 C water, held at 57.0 C with 10 C cold water from a refrigeration device; the reflux condenser started at 15 % conversion, at 7000 MJ/h from 30 to 65 % and 5000 MJ/h from 75 % to the end, the jacket and baffle 8500 MJ/h at 35 % and 14 000 MJ/h at 80 % (Table 1; before 15 % the jacket and baffle remove all the heat); the end at 0.588 MPa, a conversion of 90 %; 44.7 kg of a 30 % antioxidant dispersion added, unreacted monomer recovered, 17.9 kg of 25 % ammonia water, the slurry dewatered and dried. Detailed description: the conversion counted from the heat removed over the charge times 368 kcal/kg; the reflux condenser's share 30 to 60 % in its first stage, 20 to 30 % in its second | read (Google Patents, 2026-11-19); patent, facts only | D-003 to D-005, D-008 |
| SRC-3 | Barkanyi, A.; Lakatos, B. G.; Nemeth, S. (2012) Modelling of heat exchange between drops in suspension polymerization of vinyl chloride. Periodica Polytechnica Chemical Engineering 56(2) 55-64, doi:10.3311/pp.ch.2012-2.02 | the three stages of VCM polymerisation: below 0.1 % one phase; then a monomer-rich and a polymer-rich phase, the polymer phase saturated with monomer, until a critical conversion where the monomer phase disappears and the pressure drops; then the swollen polymer only; dispersed phase about 0.3 by volume; droplets 10 to 100 um | read (open PDF, 2026-11-19); facts only | D-005 |
| SRC-4 | Barkanyi, A.; Nemeth, S.; Lakatos, B. G. (2014) Temperature control of batch suspension polyvinyl chloride reactors. Chemical Engineering Transactions 39, 1285-1290, doi:10.3303/CET1439215 | Table 1: Arrhenius terms of kd (15 460 K), kp (3320 K) and kt (2190 K) of the two-phase model after Sidiropoulou and Kiparissides (1990); simulations at 323 and 328 K over about 200 min; industrial reactors up to 160 to 200 m3 | read (open PDF, 2026-11-19); facts only | D-005 |
| SRC-5 | Wikipedia, Polyvinyl chloride, https://en.wikipedia.org/wiki/Polyvinyl_chloride | density 1.4 g/cm3, specific heat 0.9 kJ/(kg K), glass transition 82 C (infobox); about 80 % of production by suspension polymerisation, particles 100 to 180 um | read (first 100 000 characters, 2026-11-19); CC BY-SA, facts only | materials, D-009 |
| SRC-6 | The `thermo` 0.6.1 and `chemicals` 1.5.2 packages (core's environment): vinyl chloride's vapour pressure, liquid molar volume and heat of vaporization on the DIPPR_PERRY_8E method (Perry's Chemical Engineers' Handbook, 8th ed., coefficients as packaged), its liquid heat capacity on HEOS_FIT; water's liquid molar volume and heat capacity on HEOS_FIT (thermo's fit to the IAPWS-95 formulation), its vapour pressure on IAPWS_PSAT (IAPWS-95), its heat of vaporization on DIPPR_PERRY_8E at 338 and 368 K and on CRC_HVAP_TB at its normal boiling point (the CRC Handbook of Chemistry and Physics value as packaged in `chemicals`); normal boiling point and identities in `chemicals` | VCM: 921.7 kPa at 330.15 K, 1644 kPa at 357.10 K, 0.07409 m3/kmol at 330.15 K, 22 553 J/mol at 259.44 K, 17 133 J/mol at 338 K, 102.1 kJ/(kmol K); water: 17.3 kPa at 330.15 K, 56 kPa at 357.10 K, 0.01830 m3/kmol and 75.37 kJ/(kmol K) at 330.15 K, 42 333 J/mol at 338 K and 2278 kJ/kg at 368 K (DIPPR_PERRY_8E), 40 650 J/mol at 373.12 K (CRC_HVAP_TB) | open-source packages queried 2026-11-19; single values, facts only, with their source; not open data (library ADR 0037). Perry's and the CRC Handbook themselves not read | materials, D-008 to D-010 |
| SRC-7 | NIST Chemistry WebBook, SRD 69: vinyl chloride, https://webbook.nist.gov/cgi/cbook.cgi?ID=C75014 | boiling point 259.45 K (Dreisbach and Martin 1949); heat of vaporization 22.7 to 23.3 kJ/mol near 245 to 265 K; an Antoine fit only from 165 to 259 K (not used above it) | read | materials (cross-check) |
| SRC-8 | EBI OLS (ChEBI) and PubChem PUG REST | CHEBI:53243 poly(vinyl chloride) with CAS 9002-86-2; CHEBI:17246 poly(vinyl alcohol) macromolecule with CAS 9002-89-5; CID 85963 for di(2-ethylhexyl) peroxydicarbonate's InChIKey; no CID for CAS 9002-86-2 | read (2026-11-19) | registry |
| SRC-9 | Stoessel, F. (2008) Thermal Safety of Chemical Processes, Wiley-VCH, doi:10.1002/9783527621606 | MTSR, MTT and the criticality classes (method, implemented in core ADRs 0050, 0058) | method reference, no data taken | D-010 |
| SRC-10 | processes/vcm-1 (this library) | vinyl chloride monomer by the balanced EDC process: its Tier 1 dataset until 2026-12-03, since then its Tier 2 dataset lca/dataset.yaml (product:VCMP) written from its flowsheet (process-library#603) | library, internal | D-004, D-011 |
| SRC-11 | processes/utility-chiller and processes/utility-cooling-tower (this library), lca/inventory.csv of each, linked by the Atlas build (prefer_atlas, the default); the shared lci/mappings.yaml screening proxy chilled-water as the alternative | utility-chiller, a water-cooled R-134a screw chiller, chilled water 12/6 C, per kWh of cold: 0.20377 kWh of electricity (the compressor 0.18642 at a COP of 5.46, the chilled-water pump 0.01735) and 1.20377 kWh of condenser heat, which the Atlas build links to utility-cooling-tower at 0.019397 kWh of pump and fan electricity per kWh rejected: 0.2271 kWh/kWh in all. The screening proxy (used only without prefer_atlas) counts the condenser heat at the cooling-water proxy's 0.01 kWh/kWh (an ASU-1 estimate): 0.21580 kWh/kWh | library, internal (read 2026-12-18) | D-008, D-011, D-013 |

Searched and not found openly (2026-11-19): a complete kinetic parameter set with gel-effect
constants for an industrial recipe, a measured heat-release curve of a plant batch, a TD24 of
a VCM/PVC suspension or of the peroxydicarbonate in it, the residual VCM after venting, the
stripper's steam ratio, the centrifuge's cake moisture and the dryer's efficiency of a named
plant, the plant's motor powers, prices.

## D-001 Route and boundary (2026-11-19)
Decision: suspension polymerisation of VCM (S-PVC) in batch autoclaves, the process SRC-1
describes in 5.2 for the suspension variant, with:
- M101, E101, R101, DG101 in each autoclave R-101 to R-104: water and suspending agent charged,
  the head space evacuated, VCM and initiator charged, heated to 330.15 K, polymerised to the
  pressure drop at 90 % conversion, short-stopped, the unreacted VCM vented to the gas holder,
  the slurry dropped to the slurry tank with the autoclave's rinse water;
- ST301, CN301: continuous stripping of the slurry with live steam, the overhead condensed;
- M401, REC401: the gas holder and the recovery (compression, condensation, water knock-out),
  the recovered VCM back to the charge, the vent to the incinerator;
- E501, CF501, DR601: the stripped slurry cooled, centrifuged, the wet cake dried in a fluid bed;
- M701: the process wastewater collected for the wastewater stripper and the site's treatment.
Boundary: from VCM (vcm-1), water and the additives to the dried resin before sieving and the
silos; the wastewater stripper, the site's wastewater treatment and the vent incinerator are
outside (wastes to treatment); sieving, bagging and storage are not modelled.
Reason: suspension PVC is SRC-1's main process (its PVC capacity in Europe mostly suspension)
and SRC-5's about 80 % of production; it is batchwise by nature (SRC-1, 5.2.3.2), which fits
the library's batch entries, and its recipe is openly documented (SRC-2).
Rejected:
- emulsion and microsuspension PVC (E-PVC): the other variant in coverage.yaml; latex, spray
  drying, 6 to 9 GJ/t thermal (SRC-1, Table 5.9), a niche of paste grades, left for its own
  entry;
- mass (bulk) polymerisation: no open source read for it here; a small share of production;
- stripping in the autoclave (SRC-1 allows batch stripping in the reactor): it lengthens the
  autoclave's occupancy; the continuous column decouples the batch section from the finishing
  (D-007);
- a blow-down tank for the venting: the venting stays in the autoclave (SRC-1 allows both),
  one vessel less.
Assumptions: the vinyl chloride is pure; no comonomer, homopolymer only.

## D-002 Capacity, product and operating hours (2026-11-19)
Decision: four autoclaves of SRC-2's 130 m3 on one train, 8000 h/a (333 days, ASSUMED), which
gives 4179 batches and 174.6 kt/a of dried resin (the recipe's result, D-003). Product: S-PVC
resin with 0.3 wt% volatiles (ASSUMED, D-009) and below 1 g of VCM per t (D-007), carrying the
initiator's fragments, the short-stop and 0.01 wt% of the suspending agent.
Reason: SRC-2's autoclave is a current industrial size (SRC-4: up to 160 to 200 m3); four of
them give a world-scale single line of 100 to 200 kt/a (ASSUMED, no capacity source used). The
plant size does not change any ratio of the inventory.

## D-003 Batch basis, recipe and vessels (2026-11-19)
Decision: `process/recipe.yaml`, one unit procedure POLYMERISE over M101, E101, R101 and DG101
(core ADR 0057), `parallel: 4`. Its operations: the water and suspending agent charged (0.5 h),
evacuated (0.25 h), the VCM and initiator charged (0.5 h), heated on the jacket from 298.15 to
330.15 K (0.946 h, by hand), polymerised (from R101's model, 3.71 h), short-stopped and vented
(0.75 h), dropped (0.5 h), rinsed and coated (0.5 h): 7.658 h per autoclave, a cycle of
1.9145 h, 4178.6 batches a year. The durations other than the heat-up and the polymerisation are
ASSUMED. The heat-up is t = C / (U A) ln((353.15 - 298.15) / (353.15 - 330.15)) with the charge's
313 356 kJ/K (its components' liquid heat capacities, process/materials.yaml) and the metal's
50 000 kJ/K over the jacket's 93 kW/K (D-008): 0.946 h. It is entered as a duration, not as
the heat operation's `temperatures`, because core 0e85885 then heats the end-of-batch content,
the polymerised suspension's 282.8 MJ/K, when the recipe has no dose operation (L-6): that gave
1.07 h at the earlier jacket and a heat-up 10 % short. The batch size is 41 794 kg of dried resin (stream S23), the
charge of SRC-2's Example 1 carried through; the flowsheet's flows are one batch's amounts over
the cycle, so the recipe's year-average rate equals S23 (no `cheme.recipe-basis` finding).
The autoclave is given as 130 m3 (SRC-2) and filled to at most 87 % (112.6 m3 at the charge;
the charge shrinks as the denser PVC forms). The stripper, the recovery, the centrifuge and the
dryer run continuously from the slurry tank T-301 and the gas holder T-401 and are no batch
units (SRC-1, 5.2.4, 5.2.7).
Reason: SRC-1: S-PVC is always batchwise in a stirred vessel, with buffer tanks to continuous
finishing.

## D-004 Feeds and the charge (2026-11-19)
Decision: per batch, SRC-2's Example 1: 46 300 kg of VCM (41 680 kg fresh, 4620 kg recovered),
56 800 kg of demineralised water, 22.2 kg of suspending agents (lumped as polyvinyl alcohol,
PVA), 22.5 kg of di(2-ethylhexyl) peroxydicarbonate (INIT), 44.7 kg of a 30 % dispersion of the
short-stop antioxidant (STOP), and 2000 kg of rinse water (ASSUMED) that goes with the slurry to
the stripper (SRC-1, BAT 3). Fresh VCM = the charge less the recovered VCM: 46 300 x (1 - 0.1 x
0.997843) = 41 680 kg (the recovery's overall yield, D-006). The 17.9 kg of 25 % ammonia water
SRC-2 adds for the pH are left out (0.4 g per kg of resin; not in the balance). The
initiator's and the short-stop's fragments stay in the resin (`phase: solid`, ASSUMED: the
initiator decomposes to radicals that end as end groups), the suspending agent in the water
(ASSUMED); the peroxydicarbonate is stored and charged cold (D-010).
Reason: SRC-2's example is the one complete open charge found; SRC-1's ranges (suspending agents
about 1 kg/t, initiators and short-stops below 1 kg/t VCM) bracket it.

## D-005 Reactor R101: a batch, its rate and its heat (2026-11-19)
Decision: `reactor: batch`, isothermal at 330.15 K (SRC-2's 57.0 C), to 90 % conversion of the
VCM (SRC-2's end at the pressure drop), the duty to chilled water (Q2, written by propagate,
core ADR 0059). Reaction POLY: VCM -> PVC per mole of repeat units, -96.23 kJ/mol (SRC-2's
368 kcal/kg, 1539.7 kJ/kg). Rate: zero order in VCM, constant per m3 of suspension,
k = 4.86e-4 kmol/(m3 s) at 330.15 K, Ea 82 766 J/mol (ASSUMED).
Reason: between about 0.1 % conversion and the pressure drop the monomer phase is pure and the
polymer phase stays saturated with monomer (SRC-3), so the rate does not follow the overall
monomer content; zero order is the simplest law core's batch takes that does not fall with the
monomer. k is set so that SRC-2's charge reaches 90 % in 3.72 h at the mean of SRC-2's two heat
removals (15 500 MJ/h at 35 %, 19 000 MJ/h at 80 % conversion), 17 250 MJ/h; the model gives
3.71 h. Ea is the overall activation energy of the free-radical scheme, Ep + (Ed - Et)/2, from
SRC-4's Arrhenius terms. The batch time and the total heat are SRC-2's; the profile is not. The
rate is constant per m3 of suspension, and the suspension shrinks as the VCM turns into the
denser PVC (112.6 m3 at the charge, about 93 m3 at 90 %), so the model's heat release is largest
at the start, 5438 kW (19 580 MJ/h, above SRC-2's largest heat removal), and falls by about
17 % to the end, while SRC-2's rises by 23 % from 35 to 80 % conversion, and SRC-2's jacket and
baffle carry the batch alone to 15 %. The model therefore overstates the heat early in the batch
and understates it late; the jacket check (D-008) sees the early peak.
Rejected: the full two-phase kinetic model with the gel effect (SRC-3, SRC-4): its gel-effect
constants and initiator efficiency for an industrial recipe were not found openly, and core's
batch takes a power law, not a moment model; a first-order law: it puts the largest heat
release at the start too, and far more steeply (the release falls with the monomer, about
tenfold to 90 %), further from SRC-2's rising heat removal; a law that rises with conversion
(the gel effect): a power law in the polymer starts at zero rate and needs a seed, and core's
batch has no profile of its own (L-2).
Assumptions: the polymer's rate pseudo-homogeneous (L-1); the auto-acceleration and the slowing
after the pressure drop not resolved; to be replaced by the licensor's or a calorimetric rate.

## D-006 Venting and VCM recovery (2026-11-19)
Decision: after the short-stop, 85 % of the unreacted VCM is vented from the autoclave to the
gas holder (DG101, ASSUMED); the rest stays dissolved in the resin and the water (1.7 wt% on the
resin) for the stripper. The gas holder takes the vent and the stripper's gas (M401); the
recovery compresses and condenses on cooling and chilled water (REC401): 99.8 % of the VCM back
to the charge as liquid (the tear S17), its water knocked out to the wastewater, 0.2 % (4.84
kg/h, 0.22 g per kg of resin) to the vent incinerator (ASSUMED). The recovery's condensers Q6
(560.7 kW) by hand, as the first law over REC401: the VCM condensed at 321.8 kJ/kg (SRC-6,
215.7 kW), the water knocked out (20.2 kW), the gas S16 cooled from its 318 K to 283 K (21.4
kW), and the compressor's shaft power P2 (303.4 kW), which ends as heat in the gas and the
compressor's intercooler or ring liquid and leaves through the same coolers (motor losses not
split off). All of Q6 is booked to chilled water; the share on cooling water is not split. P2
is an ASSUMED share of the plant's power (D-008), not a compressor rating: the discharge
temperature and the staging follow from the compressor's design, not done here.
Reason: SRC-1, 5.2.7 describes this recovery; no open figure for the residual VCM after venting
or for the recovery's yield was found, so both are ASSUMED round values, and the vent goes to an
incinerator (SRC-1, BAT 7). The recovery's overall yield on the unreacted VCM is 0.998 x (0.85
+ 0.15 x 0.99995 x 0.999) = 0.997843.

## D-007 Slurry stripping (2026-11-19)
Decision: a continuous column with live steam (LP 450 kPa(a), 7100 kg per batch, 0.170 kg per
kg of resin, ASSUMED), all but 0.005 % of the slurry's VCM overhead (ASSUMED), so that the resin
keeps 0.84 g/t before the dryer, below SRC-1's 1 g/t (Table 5.4); about 3 % of the water in
leaves overhead as steam; the overhead condensed on cooling water (CN301, Q5 720.8 kW by hand),
its VCM to the gas holder, its condensate (with 0.1 % of the VCM) to the wastewater stripper.
The stripped slurry (368 K) is cooled to 333 K on cooling water (E501, Q4 1543.6 kW by hand).
Reason: SRC-1, 5.2.4 and BAT 4; the steam: the stripper's feed S10 (58.8 t of water at 4.18 and
41.7 t of resin at 0.9 kJ/(kg K) a batch, 283 MJ/K) heated from 330 to 368 K by condensing steam
(10.8 GJ at 2.12 MJ/kg, 5.1 t) plus about 2 t overhead (3 % of the water in), 7.1 t rounded up;
the condensate's cooling from 421 to 368 K (about 0.2 MJ/kg) is not counted, a margin of about
0.5 t. No heat is recovered between the hot
stripped slurry and the stripper's feed: a feed/bottoms exchanger would save most of Q4 and
of the live steam, a design improvement for the next stage.

## D-008 Utilities and heat (2026-11-19)
Decision:
- R101's heat (Q2, 9309.1 kW year average, 64 160 MJ per batch) to chilled water at 283/293 K
  (SRC-2's 10 C cold water). The recipe's jacket is the autoclave's jacket and cooled baffles,
  150 m2 (ASSUMED) at U 620 W/(m2 K), set so that they remove the 14 000 MJ/h (3889 kW) SRC-2's
  Table 1 reports for its jacket and baffle at 80 % conversion, the least they are shown to
  remove; at the chilled water's log-mean 41.80 K that is 3887 kW, against the model's peak of
  5438 kW (`cheme.recipe-jacket`, a warning kept on purpose).
- The peak is the zero-order rate's, at the start of the polymerisation (D-005). There SRC-2's
  reflux condenser is not yet running: it starts at 15 % conversion and reaches 7000 MJ/h at
  30 %. So the reflux condenser does not close the gap at the model's peak (1551 kW, 29 % of
  it): the jacket and baffles alone would have to remove 5438 kW. In SRC-2 they carry the batch
  alone to 15 %, so the gap is the rate law's profile, which puts more heat at the start than
  SRC-2's batch releases (D-005), not a shown shortfall of the autoclave. Later in the batch
  SRC-2's reflux condenser removes 26 to 45 % of the heat (its Table 1), on a separate coolant.
  Core's closed batch has no reflux condenser (L-3), so all of Q2 is booked to chilled water:
  conservative for the chilled water, which in the plant carries 55 to 74 % of it.
- The agitators' power (P1, 1062.0 kW year average, about 265 kW per autoclave) ends as heat in
  the suspension: about 515 kW year average while the autoclaves polymerise (3.71 of their
  7.66 h), 5.5 % of Q2, and 265 kW or 4.9 % of the peak in one autoclave. It is not added to Q2
  or to the jacket check; the reflux condenser's share booked to chilled water covers it
  several times over in the inventory.
- The heat-up Q1 (1687.0 kW year average, 11 627 MJ per batch) by hand: the charge (313 356
  kJ/K, 10 027 MJ) and the autoclave's metal (ASSUMED 50 000 kJ/K, about 100 t of clad steel,
  1600 MJ) from 298.15 to 330.15 K in 0.946 h (D-003) on hot water at 353.15 K (SRC-2's 80 C),
  from LP steam. Not the recipe's heat-up, which takes the end-of-batch content (L-6).
- The dryer Q3 (7786.9 kW), from core's dryer model (D-009).
- Power: 139 kWh per t of resin, SRC-1's example plant (Table 5.10, without off-site and
  utilities), 3034.4 kW, split ASSUMED: agitators 35 % (P1), the recovery compressor 10 % (P2,
  an allocation, not a rating; its heat is in Q6, D-006), the centrifuge 15 % (P3), the dryer's
  fans, conveying, sieving and pumps 40 %. Since 2026-12-17 (D-013) the last share is split
  into the dryer's fans, calculated from the dryer's air (P4, 546.7 kW, 25.0 kWh/t), and the
  rest, conveying, sieving and pumps (P5, 667.1 kW, an allocation).
- Cross-check: LP steam (Q1 + Q3, 9474 kW, about 16.1 t/h) and live steam (3.71 t/h) are 0.91 t
  per t of resin against SRC-1's example plant's 0.879 t/t (Table 5.10); thermal energy 2.03
  GJ/t against SRC-1's 2 to 3 GJ/t (Table 5.9). The electricity, 139 kWh/t, is below SRC-1's
  194 to 306 kWh/t because the chiller's electricity is in the chilled-water exchange: the
  library's chiller (SRC-11) takes 0.204 kWh per kWh of cold (the compressor at a COP of 5.46,
  0.186, and the chilled-water pump, 0.017) and its condenser heat adds 0.023 kWh/kWh at the
  library's cooling tower, 0.227 kWh/kWh in all (about 4.4 overall), about 103 kWh/t on the
  452 kWh/t of product:CHW; the cooling tower's pumps and fans add about 2 kWh/t on product:CW
  (D-013); with them about 244 kWh/t, inside the range. The wastewater (S26: the centrate, the stripper's
  condensate and the recovery's water) is 1.28 t per t of resin, within the 1 to 4 m3/t of
  German S-PVC plants (SRC-1, 5.3.2.1), at its low end (the wastewater stripper and the site's
  treatment are outside the boundary, D-001).

## D-009 Centrifuge and dryer (2026-11-19)
Decision: a decanter centrifuge (CF501, core's solid separation): 99.9 % of the resin to the
cake (0.1 % fines to the wastewater), cake 0.30 kg of water per kg of resin (23 wt%), ASSUMED. A
fluid-bed dryer on LP steam (DR601, core's dryer, ADR 0057): the water and VCM dried off to
0.3 wt% in the resin at 338.15 K (below the resin's 355 K glass transition, SRC-5), the wet
cake's heat capacity 1.66 kJ/(kg K), latent heats at 338 K from SRC-6, 55 % of the heat
reaching the cake (ASSUMED, a convective dryer's exhaust losses). The model gives 6461 kg/h
evaporated and 7786.9 kW. The exhaust goes through cyclones (SRC-1, BAT 6) to air; its dust
(10 to 40 g/t associated with BAT, SRC-1, Table 13.9) is not in the balance. Since 2026-12-17
the dryer's air is in the flowsheet (S27 into the mixer M601, the exhaust S28; D-013).
Reason: SRC-1, 5.2.5: centrifuge, then a fluid-bed, cyclone or flash dryer. The moisture and
the efficiency are round values; no open plant figure was found.

## D-010 Thermal screening and the hazards of the batch (2026-11-19)
Decision: `cheme process reactor-hazards` screens R101 as a batch (accumulation 1: all charged,
cooling fails at the start): dT_ad 227.5 K, MTSR 557.7 K. The MTT is given (`hazard.mtt`
357.10 K): the autoclave is closed while it polymerises, so a cooling failure raises its
pressure along the charge's vapour pressure; the MTT is the temperature at which VCM's and
water's vapour pressures together reach the relief set pressure, 1700 kPa(a) (ASSUMED; VCM
1644 kPa and water 56 kPa at 357.10 K, SRC-6). The MTSR lies 200 K above it: Stoessel class 3,
4 or 5 (SRC-9), which needs the TD24 of the suspension (not found). At the start of the batch
the mass heats adiabatically at 0.90 K/min and, with the rate's Arrhenius term, reaches the MTT
in about 11.5 min (our integration of the zero-order rate's peak, 5438 kW, over the charge's
313 356 kJ/K with the metal's 50 000 kJ/K).
Findings for the next stage (SRC-1, BAT 9 of 13.4):
- a loss of cooling or of agitation must be stopped by injecting a short-stop (inhibitor) within
  minutes, with emergency cooling capacity, the agitator on emergency power, and a controlled
  emergency vent to the VCM recovery sized for the case;
- the reflux condenser (D-008) is part of the heat removal: its loss is a partial cooling
  failure;
- the peroxydicarbonate initiator decomposes exothermically at ambient temperature: cold
  storage and charging (D-004); its TD24 is an open input;
- recovered VCM held with oxygen can form polyperoxides that decompose explosively (SRC-1,
  5.2.7): the recovery is kept oxygen-free, which the evacuation before the charge serves.
The screening values are screening only; they do not replace calorimetry or a relief study.

## D-011 Preliminary gate-to-gate LCI (2026-11-19)
Decision: `lca/lca.yaml`, per kg of dried resin (S23), single product. Linked (lca/mappings.yaml):
the VCM to vcm-1 (SRC-10; since 2026-12-03 its Tier 2 dataset `lca/dataset.yaml`, product:VCMP, which replaced the Tier 1 dataset `vcm-balanced-oxygen`), the demineralised water to the shared water entry, the live steam by
mass to the shared steam entry (11 bar(a), about 1 % more enthalpy than 450 kPa(a) steam), the LP
steam as heat delivered; the electricity, the cooling water and the wastewater to the library
defaults. Gaps with the activity each should connect to: the suspending agent, the initiator,
the short-stop, the vent to the incinerator: four gaps. The dryer's VCM to air has its
biosphere3 identity through the shared lci/mappings.yaml biosphere entry (Chloroethylene, air)
but no factor in the climate method (below). (Until 2026-12-17 this said it had no identity
and counted it as a fifth gap; the shared mapping has carried it since 2026-12-13.) The chilled water (heat removed at 283 K) was a sixth until 2026-12-12: the library's
shared treatment entry `chilled-water` (library ADR 0048) now links it to the Atlas
utility-chiller, whose 6 C supply serves this 10 C need (the heat removed is an output, the
chiller's service), and that chiller carries its electricity, with the library's cooling
tower behind its condenser about 103 kWh per t of resin (its compressor at a COP of 5.46;
SRC-11, D-013). The dryer's air (feed:AIR, 14.27 kg per kg, since 2026-12-17,
D-013) is free. Emissions: the dryer's air (nitrogen and oxygen, free), its water vapour
(free) and its VCM (0.16 mg per kg, 0.16 g per t; no characterisation factor in the climate
method either, `cheme.lca-elementary-uncharacterised`). Declared exclusions: the fugitive VCM (SRC-1:
18 to 45 g/t with BAT, all sources), the tanks' breathing, the autoclave openings, the dryer's
dust.

## D-012 Dedicated train (2026-11-19)
One train of four autoclaves making one product family (library ADR 0035); grade changes are
within the batch recipe, not campaigns of other products.

## D-013 The dryer's air and fans, and the chiller's electricity stated (2026-12-17)
Issue process-library#1900, from the Port of Rotterdam comparison (#1887): the fluid-bed dryer
had no air (product:DRYEX was water vapour only, so the exhaust's volume, its VCM and dust
concentrations and the fan power were missing); the chiller's electricity for Q2 and Q6 was
outside the 139 kWh/t without a stated COP; the electricity is the BREF example's, not the
flowsheet's.
Decision:
- The dryer's air from its energy and humidity balance (`scripts/dryer_air.py`, balance-output
  contract, library ADR 0027): dry ambient air at 298.15 K (the design ambient; its humidity
  passes through and is not counted, ASSUMED) heated on the LP steam Q3 and leaving at the
  bed's 338.15 K (a well-mixed fluid bed, ASSUMED). The 45 % of Q3 that core's dryer model does
  not deliver to the cake (D-009) is then the exhaust's sensible heat above ambient, which fixes
  the air: 3504 kW over 1.0126 kJ/(kg K) x 40 K (air's heat capacity from thermo 0.6.1, SRC-6),
  311 448 kg/h of dry air, 14.27 t per t of resin, heated to 386.8 K. The exhaust carries 0.0207
  kg of water per kg of dry air, 3.26 kPa of water against 25.04 kPa saturation at 338.15 K
  (IAPWS-95, SRC-6): 13 % relative humidity, so the air carries the water with margin. The
  exhaust is about 250 000 Nm3/h: its 3.5 g/h of VCM is about 0.014 mg/Nm3, and the BAT dust of
  10 to 40 g/t (SRC-1, Table 13.9) would be 0.9 to 3.5 mg/Nm3.
  The supply fan's heat is not counted in this balance (ASSUMED): the fan sits at ambient ahead
  of the air heater, so most of its 282 kW (about 270 kW of shaft power) ends in the air, about
  3.5 % of Q3 and about 8 % of the 3504 kW exhaust loss. Counted with the cake's share of Q3
  kept, it would raise the air (and P4) by about 8 %; counted with the air kept, it would save
  about 270 kW of LP steam. Either is within the uncertainty of the ASSUMED 55 % efficiency
  (D-009); an open input.
- The air enters the flowsheet as the feed AIR (S27) and joins the evaporated water S24 in the
  mixer M601 (part of DR-601) to the exhaust S28 (product DRYEX); the LCI counts the air free
  (ambient) and its nitrogen and oxygen as free emissions, like ammonium-sulfate-1.
- The fans calculated (P4): a supply fan at ambient, 73.4 m3/s over 2.5 kPa (inlet filter, the
  steam air heater, the distributor plate and the fluidised bed), and an exhaust fan after the
  cyclones, 86.0 m3/s at 338.15 K over 2.0 kPa (cyclones, ducts), each over a fan-and-motor
  efficiency of 0.65: 546.7 kW, 25.0 kWh per t of resin. The pressure rises and the efficiency
  are ASSUMED round values for a fluid bed with cyclones; no open plant figure was found.
- The electricity's total stays SRC-1's 139 kWh/t (D-008): a sourced total beats a sum of
  invented motor ratings while the agitators, the recovery compressor and the centrifuge have
  no calculated power. The calculated fans fit inside its ASSUMED 40 % share for the dryer,
  conveying, sieving and pumps (1213.8 kW); the rest, 667.1 kW (P5), stays an allocation. So the
  BREF figure is the basis of P1 to P3 and P5 and the cross-check of P4, not a check of the
  whole.
- The chilled water (Q2 and Q6, 9870 kW, 0.452 kWh per kg of resin) stays at 283/293 K (SRC-2's
  cold water from a refrigeration device) and links, as since 2026-12-12 (D-011), to the
  library's chiller (SRC-11): 0.204 kWh of electricity per kWh of cold (the compressor 0.186
  at a COP of 5.46 at 6 C, the chilled-water pump 0.017) plus 0.023 kWh for its 1.204 kWh of
  condenser heat at the library's cooling tower (0.0194 kWh/kWh of pumps and fans), 0.227
  kWh/kWh, about 103 kWh per t of resin that the LCI carries through product:CHW, not
  feed:POWER. pvc-1's own cooling water (product:CW) adds about 2 kWh/t at the same cooling
  tower. The plant's electricity with its refrigeration and cooling water is about 244 kWh/t,
  inside SRC-1's 194 to 306 kWh/t (Table 5.9). (A build without prefer_atlas maps product:CHW
  to the lci/mappings.yaml screening proxy, 0.216 kWh/kWh with a 0.01 kWh/kWh cooling-water
  estimate: about 98 kWh/t, about 238 kWh/t in all, also inside the range.) `lca/lca.yaml` says that a study mapping product:CHW elsewhere
  must count that electricity. A plant that rejects the polymerisation heat to cooling water
  (a reflux condenser and a warmer jacket, L-3) would need much less; that is a design change
  for the next stage, not made here.
Rejected: summing assumed motor ratings for every consumer (the agitators' and the
centrifuge's powers would be guesses, D-008's open inputs); moving the chiller's electricity
into feed:POWER (it would be counted twice with the linked chiller); humid ambient air (it
changes the air by about 2 %, below the efficiency's uncertainty); counting the supply fan's
heat in the air's balance (below).
Unchanged: Q3, the LP steam, the resin, the chilled and the cooling water, and the total
electricity (139 kWh/t).

## Method and dependency table

| step | status | basis |
|---|---|---|
| mass and component balances | done in cheme | cheme validate / process streams / propagate |
| the VCM recycle | done in cheme (tear S17, Wegstein) | D-006, core ADR 0060 |
| batch R101: conversion, time, duty Q2 | done in cheme, rate ASSUMED | D-005, core ADRs 0050, 0059 |
| venting, stripper, condenser, recovery | done in cheme (component separators), splits ASSUMED | D-006, D-007, core ADR 0070 |
| centrifuge and dryer (Q3) | done in cheme, cake and efficiency ASSUMED | D-009, core ADR 0057 |
| batch recipe, cycle, basis check, vessel, jacket check | done in cheme | D-003, D-008, core ADRs 0051, 0052 |
| heat-up time and its heat (Q1) | by hand (core L-6) | D-003, D-008 |
| thermal screening | done in cheme, MTT given | D-010, core ADRs 0058, 0069 |
| Q4, Q5, Q6 (with the compressor's power), the motors' power | by hand | D-006 to D-008 |
| the dryer's air (S27), its fans (P4) and the rest of the dryer and conveying share (P5) | balance script `scripts/dryer_air.py` (ADR 0027), pressure rises and fan efficiency ASSUMED | D-013 |
| time to the MTT at a cooling failure | by hand | D-010 |
| LCI inventory | done, several backgrounds gaps | D-011 |

## Core features used (core 1.12.0)

- `reactor: batch` with `batch.target`, `heat: isothermal` and `energy_port` (ADRs 0050, 0059):
  the model writes Q2 `calculated`; `hazard.mtt` (ADR 0058) for the screening.
- `recovery:` component separators (ADR 0070) for the venting, the stripper, its condenser and
  the recovery; `tears:` with Wegstein `convergence` (ADR 0060).
- `solid_separation:` for the centrifuge and `dryer:` with `energy` (ADR 0057).
- `process/recipe.yaml` (ADRs 0051, 0052, 0057): `units` over four steps, `parallel: 4`, a
  given `volume`, the jacket check at the chilled water's log-mean temperature, `react from:`
  R101; the `heat` operation has a duration by hand, not `temperatures` (L-6), and
  `vessel.metal_heat_capacity` is recorded for that hand calculation.
- `lca.yaml` with `emission: true` on the dryer's exhaust and `emission_exclusions`.
- Not used: `reactor: semibatch` (nothing is dosed: the whole charge is in before the heat-up);
  `batch.vent` (the autoclave is closed while it polymerises); `batch.heat_up` (the heat-up is
  E101's, Q1 on LP steam, while R101's duty goes to chilled water); `specs:` (the feeds follow
  the charge directly, D-004).

## Core limits hit (each a candidate core issue)

- L-1: a polymer that precipitates in its monomer. The batch carries the PVC as a solid
  component in one pseudo-homogeneous liquid; the two-phase kinetics (monomer phase, swollen
  polymer phase) and the pressure drop when the monomer phase disappears are not modelled: the
  end is a given conversion, not a pressure.
- L-2: rate laws are power laws or LHHW: no moment model with an initiator and a gel effect, so
  the rate is an effective zero-order law calibrated to one heat-removal pattern (D-005).
- L-3: a closed batch has no reflux condenser: the heat a boiling monomer carries to a condenser
  on its own coolant cannot be split from the jacket's, and the recipe compares the whole peak
  with the jacket (the kept `cheme.recipe-jacket` warning, D-008).
- L-4: the batch's pressure is its inlet's; the autoclave's pressure over the batch (the
  monomer's vapour pressure, then the drop) is not computed, and the MTT of a closed,
  pressurised batch is given by hand from the relief set pressure (D-010).
- L-5: the separators' splits (venting, stripping, recovery) are specified, not predicted: no
  sorption equilibrium of VCM in PVC and no stripping model.
- L-6: a recipe's `heat` operation with `temperatures` takes the charge's content only before a
  `dose` operation (core 0e85885, `domains/process/recipe.py`: `before = not dosed and any(o.kind
  == "dose" ...)`); in a recipe without a dose it heats the end-of-batch content, even when the
  heat-up comes before the `react` step. Here that is the polymerised suspension (282.8 MJ/K)
  instead of the charge (313.4 MJ/K): the heat-up time and its heat 10 % short. The heat-up's
  time and Q1 are given by hand (D-003, D-008). A heat before the first react (or dose) should
  take the charge.

## Open inputs
The licensor's or a calorimetric rate and heat release with the reflux condenser's share; the
TD24 of the suspension and of the initiator; the relief set pressure and the emergency vent
sizing; the residual VCM after venting and the stripper's design; the cake moisture and the
dryer's efficiency (with it, the supply fan's heat in the dryer's air, D-013); the motors' powers; the autoclave's mass; a feed/bottoms exchanger on the
stripper; prices for a TEA.
