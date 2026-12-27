# Spent pickling acid regeneration · defined brief for #1599

**Recommend recovering aqueous HCl by spray roasting carbon-steel pickle liquor.**
The service is acid return to an adjacent European mill (ASSUMED geography).
Fine iron oxide is a conditional co-product. This P3 proposal under #306 and
#174 has no reserved ID, assessed maturity or design approval.

## Interfaces and route choice

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no dedicated regeneration route.
`iron-steel-1` ends at crude steel production. The [pickling line
#1089](https://github.com/ChemE-as-Code/process-library/issues/1089) owns
descaling, bath control, rinsing, fresh acid make-up and use of returned acid.
The #1089 thread was unavailable for independent review. Issue boundaries follow the descriptions in
[#1599](https://github.com/ChemE-as-Code/process-library/issues/1599).
Keep these distinctions in any later issue split.

- Compare gas cleaning and absorption with `hydrogen-chloride-1` (#137,
  synthesis) and `chlorinated-residue-incineration-1` (#1486, cooled
  absorption). Reuse balance methods where applicable. Neither sets the
  adiabatic water balance or product grade here.
- Selling ferrous chloride (#925) or making ferric chloride would divert
  chloride from the loop. `ferric-chloride-1` uses scrap. Check oxide
  acceptance against #1340 and #1208 before crediting substitution.
- Spray roasting has a documented rinse-water interface [1] and benchmarks
  [2]. The ANDRITZ chart [2, PDF p. 3] shows roughly 2750 kJ per litre
  of waste acid for conventional spray roasting across the plotted range.
  Fluidised-bed energy per litre rises with Fe concentration (g/L), so
  the spray advantage widens at higher Fe. Keep the bed as a future
  variant of the same chemistry. Bed inventory, fluidising air, attrition
  and granular oxide withdrawal replace droplet drying and powder handling
  as design concerns.
- Give sulfuric liquor a separate future brief. Refrigeration or vacuum
  evaporation crystallises FeSO4·7H2O for separation (#1053). Return acidic
  mother liquor after a contaminant bleed and make-up. Determine hydrate
  equilibria in FeSO4–H2SO4–H2O and water loss with crystals before choosing
  cooling duty. Monohydrate conversion is downstream. Electrolysis warrants
  its own case if metallic iron and acid regeneration justify DC power and
  gas handling.
- Separate stainless HNO3/HF recovery by metal fate. Compare tributyl
  phosphate extraction and stripping (solvent recycle, aqueous raffinate)
  with resin retardation (water elution, metal-rich reject) for free acid.
  Evaluate bipolar electrodialysis separately for salt splitting, membrane
  fouling and power. Evaporation with fluoride crystallisation needs a
  separate heat and solids balance. Specify both acid strengths and track
  Fe, Cr, Ni and fluoride through crystals or neutralisation sludge before
  proposing reuse. These alternatives remain screening concepts [5,6].

## Reference boundary and ideal check

Use **one metric tonne of incoming liquid**, before concentration. Adopt the
low-free-acid example in [3] as an ASSUMED representative feed, by mass of
whole solution. It contains 250 kg dissolved FeCl2 (anhydrous equivalent),
5 kg free HCl and, by ASSUMED difference, 745 kg water. No density conversion
or plant throughput is implied. Measure inlet temperature, pressure, density,
Fe(III), suspended scale, Zn, silica and other salts before sizing.

For an ideal upper bound assume complete oxidation and hydrolysis, no
entrainment or leaks, chloride-free absorption water and complete capture.
Free acid transfers through the gas train. Bound acid means the HCl
equivalent of chloride in the salt, counted only once.

```text
4 FeCl2 + 4 H2O + O2 -> 2 Fe2O3 + 8 HCl

Rounded atomic masses (kg/kmol) H 1.008, O 15.999, Fe 55.845, Cl 35.45
n = 250 / 126.745 = 1.97246 kmol FeCl2
Fe in = n × 55.845 = 110.15 kg
dry Fe2O3 = n × 159.687 / 2 = 157.49 kg
Fe out = 157.49 × 2 × 55.845 / 159.687 ≈ 110.15 kg
bound HCl equivalent = 2n × 36.458 = 143.82 kg
total available HCl = 143.82 + 5 = 148.82 kg
return solution at 18 wt% HCl [2] = (5 + 2n × 36.458) / 0.18 = 826.80 kg
```

Reaction demand is n kmol H2O and n/4 kmol O2 before combustion.
Solution mass includes water. It does not determine rinse demand without
stack moisture, combustion water, condensate and bleed balances. Measure
net free HCl returned (subtract HCl imported with rinses or additives)
against total available HCl, and Fe in accepted oxide against Fe fed.
Report dissolved chloride in purge, residual chloride in oxide and stack
losses independently.

## Historical vendor data and balance comparison

Woodall-Duckham [3, PDF p. 212] reports a spray plant on the adopted
25.0 wt% FeCl2, 0.5 wt% HCl feed. The 18 wt% return grade falls within
the reported usual 18–20 wt% range for adiabatic absorption below the
roughly 21 wt% HCl azeotrope.

- Processing 2900 L/h of liquor yielded 2700 L/h of 18 wt% acid and
  570 kg/h of Fe2O3 with at most 0.5 wt% Cl.
- Heat input was 2.20 × 10⁶ kcal/h and power demand was 150 kW.
  The absorber received 2600 L/h of rinse water. Process water use
  was 200 L/h.
- Make-up was 10–20 L/h of 33 wt% HCl, excluding pickling-line losses.
  Exit gas contained 0.1 g HCl per Nm³ of non-condensibles.

If the reported oxide represents complete Fe recovery as dry Fe2O3,
570 / 157.49 implies 3.62 t/h of feed (about 1.25 kg/L). The ideal
return would then be about 2992 kg/h, requiring a solution density of
1.11 kg/L to match 2700 L/h. These are consistency checks only. Independent
densities, oxide assay and acid imports are needed to infer recovery.

Woodall-Duckham reports at least 98–99% HCl regeneration for FeCl2
[3, PDF p. 211]. ANDRITZ claims 99.5% acid recycling for both routes [2].
On the ideal 148.82 kg HCl/t basis, 98–99% would return 145.84–147.33 kg/t
and 99.5% would return 148.08 kg/t. Verify denominators, loss boundaries
and test conditions before treating the difference as a performance gain.

## Blocks for the next balance

1. Screen liquor and purge insolubles. Circulate liquid through a venturi
   preconcentrator heated by cyclone outlet gas. Atomise concentrate into
   a fuel-fired air roaster. Use natural gas as an ASSUMED fuel. [2] gives
   600–800 °C as broad reaction guidance across technologies. Confirm the
   spray temperature profile, pressure, droplet residence, excess air and
   single-pass conversion. No catalyst assumed.
2. Collect bottom oxide, return cyclone fines to solids collection and
   account for remaining dust washed back into liquor. Cool and contain
   powder. Test moisture, residual Cl, Zn, silica and particle size before
   ferrite sale. Reject off-spec solids to external treatment [4].
3. Send cooled gas from the venturi to adiabatic absorption with rinse
   water. Return nominal 18 mass % free HCl solution to the mill. Confirm
   dissolved metal limits and delivery temperature. Scrub tail gas, remove
   mist and discharge through a monitored stack. Meter scrubber make-up,
   reagent and blowdown to external wastewater treatment. Include storage
   vents, dust collection and liquid drains. Close internal recycles before
   counting exports.
4. Track N2, O2, CO2, H2O, HCl, dust, NOx and potential Cl2 from competing
   HCl oxidation. Check incomplete hydrolysis and FeCl3 carryover. Evaluate
   hot refractory service, acid dew-point corrosion, compatible wet linings,
   containment of acid mist and burner safeguards. Materials and emissions
   controls require site review.

Test electrolyte NRTL for HCl–water VLE including the azeotrope and
absorption heat, then validate Fe(II)/Fe(III) chloride speciation and boiling
point elevation against independent measurements. Obtain spray kinetics,
gas–liquid splits and solids capture data. Meter fuel, fan and pump power,
atomisation utilities, cooling and any auxiliary steam per tonne of liquor
and per tonne of contained HCl returned.

For feed density ρ in kg/L, locate this feed at 110.15ρ g Fe/L on
the chart [2]. Divide kJ/L by ρ to obtain kJ/kg of liquor, then divide
by the actual kg of oxide recovered per kg of liquor for kJ/kg of oxide.
The historical heat input gives about 3174 kJ/L (2.20 × 10⁶ × 4.184 /
2900), above the spray curve. Confirm comparable heat boundaries before
attributing the difference to efficiency.

Obtain modern measurements at matched feed conditions for fuel use and
heating value, electrical loads, rinse flow and acidity, and net HCl
recovery. Pair stack HCl tests with normalised gas flow to calculate mass
loss. Purge rates and compositions and mixed-acid energy remain open.

## Evidence and review

Only the indicated portions were consulted. Use attributed facts and
independent calculations. No permission to reproduce source artwork, tables
or prose is assumed.

1. [EU JRC, Ferrous Metals Processing BREF, 2022](https://doi.org/10.2760/196475),
   JRC131649. Checked bibliographic page and indexed §3.4.1.3 (PDF p. 286)
   for spray absorption and reduced make-up, and chapter 9 (PDF p. 735)
   for monitoring scope. Full §8.6.5 still to read. Make-up per steel mass
   cannot establish chloride recovery.
2. [ANDRITZ, hydrochloric acid regeneration systems](https://www.andritz.com/resource/blob/50712/f45b4a97a4f55bba517ee4d21a128021/download-arp-en-metals-data.pdf#page=2),
   PDF pp. 2–3, process, recycling claims and energy chart read. Vendor literature,
   revision unverified, useful for screening only.
3. [South Australian archive, RB7200202](https://demstedpprodaue12.blob.core.windows.net/mesac-public/resources/files/4353580/RB7200202.pdf#page=212),
   Woodall-Duckham, PDF pp. 211–212. Read the regeneration efficiency
   discussion, absorption limits, steel descaling example and plant
   operating data. Historical vendor evidence for screening.
4. [AT404031B](https://patents.google.com/patent/AT404031B/en), example 3,
   English translation excerpt read. Zinc-bearing feed with magnesium
   addition illustrates oxide contamination. Patent example only, no
   process licence or representative yield inferred.
5. [Diffusion dialysis review, Membranes 10 (2020), 169](https://doi.org/10.3390/membranes10080169),
   §1 read for competing separation methods and industrial thermal routes.
   Diffusion dialysis data cannot establish bipolar stack performance.
6. [Ullmann’s, Iron Compounds](https://doi.org/10.1002/14356007.a14_591),
   original edition per issue. Issue reports chapter 6, §§6.1–6.3,
   pp. 54–59. Reported pagination conflicts with the stated article
   length. Verify edition and pages before use. Issue synopsis only,
   licensed article not independently read or used for numerical inputs.

**Next deliverable after maintainer review** is a spray-roast block flow
diagram with a stream register and Fe, Cl and water closures. Confirm feed
assay, capacity, return grade, oxide outlet and loss measurements before a
balanced PFD. Project acceptance and field updates remain with maintainers.
No child issue, inventory credit or 3D work is proposed at this stage.
