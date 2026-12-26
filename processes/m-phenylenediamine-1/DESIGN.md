# Meta-phenylenediamine design record

## D-1. Scope of #1505

Select isolated meta-DNB to put the cost of isomer rejection upstream
of hydrogen consumption. Count both nitrations inside this boundary.
Adding nitrobenzene-1 as a supplier would count the first stage twice.
The acid loop resembles tdi-1, but its methylated products (#1368) are
distinct. aniline-1 (#148) illustrates hydrogen supply and vacuum
finishing. Its gas-phase reactor is a poor proxy for a slurry.

Keep #1505 open for the ortho and para products. The candidate
nitroaniline reductions would inherit the chloronitrobenzene split
and ammonolysis waste. The proposed para route through diazotisation
instead needs an aniline recycle around rearrangement and hydrogenolysis.
These alternatives, the PET route, aminophenols (#847), aramids
(#1353) and flaking are outside this model. This comparison uses the
issue scope only. No alternative yields or plant shares inferred.
No other phenylenediamine row was found in the local coverage register.

## D-2. Net material model

Generic site, steady hourly basis. All stream states, throughputs,
splits and recoveries are ASSUMED for sensitivity analysis. The
10 kmol/h liquid benzene feed makes percentage losses easy to audit.
No annual schedule, buyer specification or commercial scale selected.
The product is a nominal single-component melt. Water, colour and
isomer limits need customer data. No polymer-grade claim.

* R101 represents sequential nitrations through nitrobenzene as
  C6H6 + 2 HNO3 → C6H4N2O4 + 2 H2O. Assume full conversion, with
  90/6/4 mol% meta/ortho/para as a rounded trial split consistent
  with meta predominance in [2]. No oxidation or acid loss as NOx.
  Concentration and circulation of sulfuric acid are internal to
  R101/V101. Only makeup crosses the net model. S4 excludes circulating
  acid and cannot be used to size a separator. S5 takes all makeup
  sulfur and one kmol/h water, S6 the remaining water. Feed strengths
  match nitric-acid-1 and sulfuric-acid-1 on solution mass.
* V102 uses the separation principle of [2]. Assume 80% recovery of
  available meta and perfect exclusion of both other isomers. S8 is
  dry-equivalent reject, with no sale or avoided burden. Solvent
  recovery and wash are ideal internal loops. Their choice, makeup
  and residuals need measurements.
* R201 uses [3] as precedent for aqueous Pd slurry reduction.
  C6H4N2O4 + 6 H2 → C6H8N2 + 4 H2O. Assume complete conversion
  and selectivity, net stoichiometric gas, no vent, retained catalyst
  and water heel. Incomplete reduction, coupling products, gas excess,
  purge, deactivation and metal carryover remain unquantified.
  C201 removes reaction water. C202 sacrifices 1% of diamine in
  the heel as a proxy for real bottoms loss. Vacuum is an assumption
  to limit thermal exposure, with air ingress a concern [4].
* Formula masses use rounded conventional atomic weights (IUPAC
  2021 abridged values for C, H, N, O and S). Benzene intensity is
  78.114/(108.144 × meta fraction × 0.80 × 0.99). At meta fractions
  0.85, 0.90 and 0.95 it is 1.073, 1.013 and 0.960 kg/kg.
  Pure HNO3 is 60% of the 2.725 kg/kg feed. Hydrogen (0.113 kg/kg)
  sees only the finishing loss. btx-1 and hydrogen-1 are mass proxies
  ignoring trace impurities and pressure conditioning.

### Crystallization sensitivity

The first two methanol trials in [2] give paired feed and recovery
observations. The DNB isomers have equal molar masses, so the mass
fractions also apply on a mole basis. Replacing 0.90 × 0.80 in the
benzene calculation with the single crystallization case (0.85 × 0.641)
raises consumption to 1.339 kg/kg. The two-stage case (0.88 × 0.759)
gives 1.092 kg/kg. Both retain our ideal reduction and 1% finishing
loss. Feed composition also changed between trials, so the difference
cannot be attributed solely to the second crystallization.

The design case is optimistic on both counts. Neither example
demonstrates complete rejection of non-meta isomers. Assay the crystals
and mother liquor separately before assigning a product grade. The
patent reduces the mother liquor, whereas S8 leaves this boundary.
These calculations therefore cannot benchmark whole-plant consumption.

## D-3. Duty and safety limits

ASSUMED screening duties, excluded from the material LCI. Scale the
nitrobenzene-1 and tdi-1 reaction analogies at roughly 0.12 GJ per
kmol nitrated group and 0.5 GJ per kmol reduced group. Cooling loads
are then about 0.67 and 2 MW respectively. Acid reconcentration
evaporating S6 and C201 evaporating S12 at an ASSUMED water latent
load of 2.3 MJ/kg imply 756 and 331 kW before sensible heat,
acid dilution, reflux and losses. C202 duty is unknown. A trial
one kg boilup per kg feed at ASSUMED 0.5 MJ/kg implies 108 kW.
For hydrogen compression from an ASSUMED 1 MPa header to 2 MPa,
isothermal nRT ln(2) at 298 K divided by an ASSUMED efficiency of
0.7 gives 29 kW. Verify actual header pressure before counting power.
Steam or hot oil, cooling water, vacuum, agitation, solvent recovery,
tracing and off-gas treatment require a separate utility balance.

DNB poses skin absorption, methemoglobinemia and dust explosion
hazards [5]. Keep nitro-aromatic waste segregated for specialist
assessment. Even nominal water outlets may carry toxic organics.
Assume thermal treatment of S8 and S14 for carbon accounting only.
Use mass-based wastewater proxies for S5, S6 and S12. Pretreatment, acid
purge neutralization and nitrogen emissions from destruction remain gaps.
Mixed acid is corrosive and oxidizing. Exothermic hydrogenation can
accumulate reactant and run away on loss of mixing or cooling, with
flammable hydrogen under pressure. Require calorimetry, materials
compatibility tests, containment, trip and relief studies before
equipment design. No construction alloy or safe operating limits set.

Next deliverable is a measured crystallizer recovery and solvent
balance. Fit solid-liquid equilibria and test NRTL for organic/water
phase splits against data before revising the PFD. Acid concentration
requires electrolyte data. No qualified VLE, rates, space velocity,
catalyst life or independent integrated consumption benchmark found.

## Evidence register

Open records consulted 2026-12-24. Links identify publication editions.
Use factual pointers only. No patent text, diagrams, tables, database
properties or encyclopedia data reused.

1. [US4740621A](https://patents.google.com/patent/US4740621A/en),
   description of two-stage nitration and acid counterflow read.
   Co-production with aniline differs from this boundary.
2. [CN102942485A](https://patents.google.com/patent/CN102942485A/en),
   English machine translation, abstract and process steps 1–3 read.
   Background and embodiments 1 and 2 read on 2026-12-26 for the
   feed split and recovery sensitivity. Crystallization and filtration supported. Its mother liquor conversion
   is omitted here.
3. [US2619503A](https://patents.google.com/patent/US2619503A/en),
   Example 2 search excerpt read only, aqueous palladium precedent.
   [US2894036A](https://patents.google.com/patent/US2894036A/en),
   description excerpt on alcohol and product water screened.
   [US2464044A](https://patents.google.com/patent/US2464044A/en),
   claim excerpt screened and rejected because feed is chlorinated.
4. [US3428531A](https://patents.google.com/patent/US3428531A/en),
   description comparing vacuum leakage and atmospheric recovery read.
5. [ICSC 0691, May 2002](https://www.inchem.org/documents/icsc/icsc/eics0691.htm),
   fire and exposure sections consulted. Identifiers checked by name
   or CAS in chemicals 1.5.2 and [ChEBI 8092](https://www.ebi.ac.uk/chebi/CHEBI:8092)
   search result for the product.
