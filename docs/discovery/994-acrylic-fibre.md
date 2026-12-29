# Acrylic fibre production for carpet staple

Issue #994 · Coverage #174 · **Unreviewed. Calculation maturity is not assessed.**

## Route evidence and selection

Both spinning methods reached commercial production. UNIDO (PDF pp. 32, 37, 39–40) associates wet spinning with carpet fibres and brands including Acrilan, and dry spinning with Orlon and Dralon. EPA (PDF p. 41) identifies US producers.

Matching trade names in UNIDO Table 4 (PDF p. 40) to estimated 1971 capacities in Table 7 (PDF pp. 59–61) shows commercial scale. Wet-spun Acrilan had estimated capacities of 100,000 t/a at Decatur and 27,000 t/a at Lingen. Dry-spun examples include Dralon at Leverkusen (120,000 t/a) and Orlon at Camden and Waynesboro (95,000 t/a combined). Some firms ran both processes (PDF p. 39), so these brand associations cannot establish actual output by route.

- **Wet spinning** transfers solvent into a liquid bath. DMAc (N,N-dimethylacetamide) has a worked coagulation and washing example in patent P, Example I. Demonstrated throughput for that formulation is OPEN. Other candidates include DMF (dimethylformamide), DMSO (dimethyl sulfoxide), aqueous sodium thiocyanate, zinc chloride and nitric acid (UNIDO pp. 12, 26, 28, EPA p. 37). Torres (PDF pp. 36, 39–42) describes DMAc wet spinning at FISIPE in Portugal. Plant capacity grew from 12,500 t/a in 1976 to 23,000 t/a in 1980 and later 45,000 t/a. Individual line capacities and scale for the other solvents remain OPEN. A salt bath would require reconcentration and impurity control specific to that salt.
- **Dry spinning** evaporates DMF into hot gas and returns condensed solvent (UNIDO p. 32, EPA p. 38). This commercial route favours finer apparel fibres. Gas handling and condensation would replace the coagulation bath in the recovery account.
- **Polymer supply** can use aqueous suspension with polymer isolation or solution polymerisation with direct dope preparation (EPA pp. 36–38). Plant rates for each pairing with spinning are OPEN.

Select **wet-spun, crimped and cut acrylic carpet staple** because the end use and a reproducible dope recipe are documented. The functional unit is one tonne of baled staple at the factory gate on a dry polymer basis, excluding packaging, moisture and finish mass. Target a 120 mm cut and 17 dtex per filament (endpoints within Aksa’s carpet ranges, also UNIDO p. 37 for linear density) and 93 wt% acrylonitrile (AN) with 7 wt% vinyl acetate (P, Example I). Combining these specifications is ASSUMED. A supplier certificate for that combination, finish pickup and as-shipped bale weight remain OPEN.

## Gate and recovery paths

Include polymerisation. Take AN from [acrylonitrile-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylonitrile-1) and [vinyl acetate](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vinyl-acetate-1) at receipt. [dmf-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/dmf-1) supplies an alternative solvent only. Carpet yarn manufacture is downstream. Carbon fibre and its precursor belong to [#990](https://github.com/ChemE-as-Code/process-library/issues/990). Compare the separate [glass strand cutting boundary](987-glass-fibre.md).

1. Copolymerise in stirred water with heat removal. Strip residual AN from slurry, recover monomer for return, filter, wash and dry the polymer (EPA p. 36).
2. Dissolve in DMAc, filter and deaerate the dope, then extrude through spinnerets into aqueous coagulant. Wash the tow and stretch it over rollers to orient the filaments (EPA pp. 36–38, UNIDO pp. 35–41).
3. Apply finish, dry, crimp, stabilise, cut and bale (UNIDO pp. 41–44, EPA p. 38, sequence ASSUMED). Route bath bleed and wash liquor through monomer recovery (EPA p. 38, P washing description). Follow FISIPE’s four-effect distillation system to recover DMAc for dope preparation and water for spinning (Torres, PDF pp. 39–42). Allow a contaminated water purge (ASSUMED).

## Per tonne of dry polymer

**Calculated reference account.** Assume complete net incorporation after recycle and no fibre rejects (ASSUMED ideal limit). Addition polymerisation needs 1000 × 0.93 = 930 kg AN and 1000 × 0.07 = 70 kg vinyl acetate. The polymer residual is 930 + 70 − 1000 = 0 kg by construction. Gross reactor feed, initiators, unrecovered monomer and actual yield are OPEN.

P Example I uses 22 parts polymer to 78 parts solvent mixture containing 2% acetic acid. For an acid-free screening case substitute pure DMAc at the same solids fraction (ASSUMED). Dope contains 1000 × 78 / 22 = 3545.45 kg DMAc per tonne, excluding internal bath circulation.

**Solvent balance.** EPA AP-42 §6.9 (PDF pp. 5–6, 1990) reports 94–98% recovery for organic-solvent fibre spinning. This dated range is not specific to DMAc acrylic. For screening, assume recovered solvent returns to the dope at steady inventory, so fresh make-up equals unrecovered DMAc.

- At 98% recovery, 3474.5 kg/t returns and make-up is 3545.45 × 0.02 ≈ **70.9 kg/t**.
- At 94% recovery, 3332.7 kg/t returns and make-up is 3545.45 × 0.06 ≈ **212.7 kg/t**.

For make-up M in kg/t, the external component balance is 930 + 70 + M − 1000 − M = 0 kg/t at either endpoint. Actual losses and their split among air, water, residues and product are OPEN. The range cannot serve as an air emission factor.

**Independent plant check.** Study S, Table 4 and its source note, reports company records per tonne of fibre. Moisture basis and spinning solvent are unresolved. Keep this comparison separate from the ideal recipe.

- Reported monomers total 910 kg AN + 92.5 kg vinyl acetate = 1002.5 kg. The 2.5 kg excess over product cannot establish monomer loss because additives, retained water and rejects also affect product mass.
- Demineralised water less collected effluent is 144 − 69.2 = 74.8 m³ unallocated. At ASSUMED equal densities of 1000 kg/m³ this represents 74,800 kg. Evaporation, utility boundaries, condensate and effluent composition need reconciliation. Internal water reuse is OPEN.
- Process hazardous waste and treatment sludge total 1 + 1.2 = 2.2 kg. Separate textile recycling of 4 kg includes filter media, so charging it all to polymer would overstate known fibre waste. Packaging and auxiliary chemicals are outside this partial account. Full plant mass closure remains OPEN.

## Energy and screening implications

S Table 4 gives 1320 / 1000 = **1.32 kWh/kg** electricity and 9.8 tonnes steam per tonne = **9.8 kg steam/kg** fibre. The [open screening activity](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/fibres-textiles.yaml) (`acrylic-fibre`, inputs) assumes 1.5 kWh/kg electricity and 2.5 × 3.6 = 9 MJ/kg steam heat. Plant electricity is (1.5 − 1.32) / 1.5 = 12% lower, supporting the order of magnitude. Matching the heat assumption would require 9 / 9.8 ≈ 0.92 MJ delivered per kg steam. Steam state, condensate return and the share attributable to recovery and drying are OPEN, so the heat figure cannot be verified.

The patent supports the screening AN share for one formulation. The plant records confirm that omitting comonomer misses a purchased input. Include vinyl acetate and screen net DMAc purchases at **70.9–212.7 kg/t** in a future route model. Replace this range with measured make-up when available. Neither study establishes a replacement global energy factor.

## Hazards and decision

NIOSH flags AN inhalation toxicity, skin exposure and occupational cancer concern. Check reactor vents, stripping and polymer drying for AN escape (EPA pp. 36–39). DMAc can enter through skin and damage the liver (NIOSH). Check bath exposure, dryer exhaust, fugitive leaks and solvent in wastewater. Assess salt-bearing filtrate and finish residues separately. Release rates, exposure controls, reaction runaway, fire protection and wastewater treatability are unassessed.

**Retain P3.** Seek an operating line with a matching grade sheet, production rate, measured solvent purchases and purges, water balance and metered steam conditions before promoting the candidate.

## Source register and reuse

- [Aksa Akrilik, product overview](https://www.aksa.com/ca/docs/27A7AF5768F049BFBEF5B6B74CC27B/E9EAD6BF30FE409BA38717AE7F159F2A.pdf#page=26), staple length and fibre thickness by end use. Corporate copyright, no reuse licence assumed. Product facts only.
- [UNIDO, Acrylic Fibres](https://downloads.unido.org/ot/48/06/4806596/00001-10000_09705.pdf#page=13). PDF p. 1 permits educational and research quotation and referencing with credit. No general republication licence assumed. Only independently expressed facts used.
- [EPA, Locating and Estimating Air Emissions from Sources of Acrylonitrile](https://www.epa.gov/sites/default/files/2020-11/documents/acrylonitrile.pdf#page=36), acrylic fibre discussion, PDF pagination. US federal works generally public domain in the US. No third-party material reused.
- [Catarina Branco Torres, Life Cycle Assessment of Raw White, Dyed and Pigmented Acrylic Fibres and Proposals for the Improvement of Environmental Performance](https://run.unl.pt/server/api/core/bitstreams/c5edf29f-3868-4fb0-9665-7146f541b060/content#page=36), NOVA University Lisbon, 2020. Copyright notice (PDF p. 5) allows noncommercial educational or research copying and distribution with credit to author and publisher. Only plant facts used in original wording.
- [EPA AP-42 §6.9, Synthetic Fibers](https://www.epa.gov/sites/default/files/2020-10/documents/c06s09.pdf#page=5), September 1990, reformatted January 1995. US federal works generally public domain in the US. Recovery range only.
- [P, US3558765A](https://patents.google.com/patent/US3558765A/en), description and Example I. Public patent disclosure, no blanket licence assumed for text or drawings. Recipe facts only.
- [S, Identifying potential environmental impacts of waste handling strategies in textile industry](https://www.researchgate.net/publication/304990000_Identifying_potential_environmental_impacts_of_waste_handling_strategies_in_textile_industry), Table 4. Copyrighted article, no open licence assumed. Only foreground production facts from company records used. Licensed background inventories and assessment results excluded.
- NIOSH [AN](https://www.cdc.gov/niosh/idlh/107131.html) (exposure limits and human data) and [DMAc](https://www.cdc.gov/niosh/npg/npgd0218.html) (exposure routes and target organs). US federal authorship generally public domain in the US. Hazard facts only.
- Linked repository process and screening data are CC BY 4.0, ChemE-as-Code process-library.
