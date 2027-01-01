# LAPSE simulation models and linked publications

**Unreviewed.** [Issue #314](https://github.com/ChemE-as-Code/process-library/issues/314) ·
[Discovery tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Companion DWSIM/FOSSEE assessment #313](https://github.com/ChemE-as-Code/process-library/issues/313)

**Use LAPSE to find publications.** A record is a lead. It establishes neither the existence of a
library process nor its validation. The strongest leads here are the boiler teaching paper, the
formaldehyde report and the cement-to-methanol report. All three have existing roadmap targets.
LAPSE identifies five reports as EURECHA student design contest submissions. In 2025, ethylene
(2025.0587) was a winning submission and formaldehyde (2025.0589) was the runner-up. In 2026,
cement-to-methanol (2026.0603) won the Bachelor’s category. Textile recycling (2026.0607) won
the Master’s category and acetic acid (2026.0605) was the runner-up. Confirm figures independently
for all five reports.
Coverage, ranking, maturity and review status remain unchanged.

## Sources and limits

| Source | Access | Use and limits |
| --- | --- | --- |
| [Model index](https://psecommunity.org/lapse/type/8) and [overlapping page](https://psecommunity.org/lapse/type/8/row-17) | 2026-11-01 via the supplied [assessment](https://github.com/ChemE-as-Code/process-library/issues/314#issuecomment-6562690805) and [appendix](https://github.com/ChemE-as-Code/process-library/issues/314#issuecomment-6562691065) | Fixed set of 42 distinct IDs, scope, publication links and record licence fields. The earlier survey reported HTTP 429 once. **OPEN** whether the collection has changed. |
| Individual model pages linked below | 2027-01-01 directly | Checked the licence field on each of the 42 record pages. All matched the appendix. No files downloaded. |
| Five publication pages linked in the shortlist | 2027-01-01 directly | Bibliographic details and separate licence labels. All selected pages responded. Full texts, peer review and the extent of curator checks remain **OPEN**. |
| Local `coverage.yaml` and `processes/*/process.yaml` | 2027-01-01 | Product, variant and folder comparison. No pilot or model execution. |

Of the 42 model pages, 20 specify no licence, including 12 in the process set.
Treat **None specified** as all rights reserved. Recheck each version before use. The four CC BY 4.0
models (2018.0148, 2018.0394, 2021.0590 and 2021.0591) are an unused option subject to attribution
and a local `NOTICE.md`. No model, extract, traced drawing, publication content, paywalled material
or LCA database enters the library. Only independently written facts traceable to an open paper or
report with `source:` or `provenance:` could support later engineering work.

The November assessment reported that core had no Aspen route. The repository's
[validation workflow](https://github.com/ChemE-as-Code/process-library/blob/main/.github/workflows/validate.yml)
now describes Aspen support at core `c84e4d2`. There is no Aspen route available here for running
these deposits. As in #313, use the literature to author a fresh flow diagram, balance and inventory.
A linked simulation supplies no evidence of convergence or qualification.

## Record crosswalk

Of **32 process records**, 7 are **covered** at product or operation level, 16 are **covered, other route**,
1 is **planned**, 1 is a **new candidate** and 7 were **screened out**. The candidate supports
the gas-to-liquids lead already deferred under [#650](https://github.com/ChemE-as-Code/process-library/issues/650).
The remaining **10 excluded** records fall outside the process set. Counts are by record, so the
three ethanol exercises count separately.

The folder is a comparator under `processes/`. For a planned variant it shows the existing route.
A match can cover just one operation. **Screened out** means no direct target retained for this
review. **Excluded** and **screened out** have no coverage status. Numbers in notes identify
related LAPSE records, whose licences must be checked separately.

For missing publication leads, I checked model abstracts, external links and record maps where
available on 2027-01-01. Publication **OPEN** means the model page did not identify a separate
publication. Full text remains **OPEN** for all leads, as does any unlisted publication licence.

| LAPSE model | Model licence (read on) | Product | Route or scope | Status | Coverage ID | Folder | Decision or publication lead |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [2026.1321](https://psecommunity.org/LAPSE:2026.1321) | None specified (2027-01-01) | Cell dynamics | Lineage tracking | excluded | none | none | Biological model outside plant scope. Publication OPEN |
| [2026.0608](https://psecommunity.org/LAPSE:2026.0608) | CC BY-NC-ND 4.0 (2027-01-01) | BHET and fibres | Mixed textile glycolysis | covered, other route | `bhet` | `bhet-pet-glycolysis-1` | Compare feed sorting and product identity with PET flake (2026.0607) |
| [2026.0606](https://psecommunity.org/LAPSE:2026.0606) | CC BY-NC-ND 4.0 (2027-01-01) | Acetic acid | CO₂ electrolysis | covered, other route | `acetic-acid` | `acetic-acid-1` | Separate from methanol carbonylation (2026.0605) |
| [2026.0604](https://psecommunity.org/LAPSE:2026.0604) | CC BY-NC-ND 4.0 (2027-01-01) | Methanol | Cement exhaust as carbon source | planned | `methanol` | `methanol-1` | Check hydrogen origin against the e-methanol variant (2026.0603) |
| [2026.0037](https://psecommunity.org/LAPSE:2026.0037) | None specified (2027-01-01) | CO₂ | MEA air capture with biomass gasification and hydrogen production | covered, other route | `direct-air-capture` | `direct-air-capture-1` | [2026.0318](https://psecommunity.org/LAPSE:2026.0318) uses MEA. The library uses aqueous KOH with a calcium loop |
| [2026.0034](https://psecommunity.org/LAPSE:2026.0034) | None specified (2027-01-01) | Process optimisation | Superstructure formulation | excluded | none | none | Method without a standalone product (2026.0472) |
| [2026.0025](https://psecommunity.org/LAPSE:2026.0025) | None specified (2027-01-01) | Styrene, toluene and methanol | Hydrothermal conversion of polystyrene | covered, other route | `styrene` | `styrene-1` | [2026.0321](https://psecommunity.org/LAPSE:2026.0321) describes the full process, including three distillation columns, ethylbenzene dehydrogenation, reforming and a methanol loop. Compare the dehydrogenation step with the library route. |
| [2026.0022](https://psecommunity.org/LAPSE:2026.0022) | None specified (2027-01-01) | Heat | Methylcyclohexane and toluene cycle | screened out | none | none | Utility operation (2026.0312) |
| [2026.0017](https://psecommunity.org/LAPSE:2026.0017) | None specified (2027-01-01) | Power planning | Stochastic optimisation | excluded | none | none | Planning method (ESCAPE36 abstract 130) |
| [2025.0726](https://psecommunity.org/LAPSE:2025.0726) | None specified (2027-01-01) | Heat | Absorption heat upgrading | screened out | none | none | Compare staging only ([10.1016/j.cherd.2026.06.044](https://doi.org/10.1016/j.cherd.2026.06.044)) |
| [2025.0722](https://psecommunity.org/LAPSE:2025.0722) | CC BY-SA 4.0 (2027-01-01) | Delivered hydrogen | Compressed gas logistics | screened out | none | none | Transport boundary beyond production (2025.0724) |
| [2025.0721](https://psecommunity.org/LAPSE:2025.0721) | None specified (2027-01-01) | CO₂ | Shipboard amine capture | covered, other route | `carbon-capture` | `carbon-capture-1` | Boil-off handling differs from stationary capture. Publication OPEN |
| [2025.0593](https://psecommunity.org/LAPSE:2025.0593) | None specified (2027-01-01) | Cell dynamics | Recirculation | excluded | none | none | Outside plant scope (2026.1322) |
| [2025.0592](https://psecommunity.org/LAPSE:2025.0592) | CC BY-NC-ND 4.0 (2027-01-01) | Excluded | Inventory database | excluded | none | none | Metadata only (2025.0589) |
| [2025.0591](https://psecommunity.org/LAPSE:2025.0591) | CC BY-NC-ND 4.0 (2027-01-01) | Formaldehyde | Optimisation code | excluded | none | none | Use report 2025.0589 instead |
| [2025.0590](https://psecommunity.org/LAPSE:2025.0590) | CC BY-NC-ND 4.0 (2027-01-01) | Formaldehyde | Cases with and without capture | covered | `formaldehyde` | `formaldehyde-1` | Compare only the FORMOX section (2025.0589) |
| [2025.0588](https://psecommunity.org/LAPSE:2025.0588) | CC BY-NC-ND 4.0 (2027-01-01) | Ethylene | CO₂ electrolysis | covered, other route | `ethylene` | `ethylene-1` | Keep apart from cracking (2025.0587) |
| [2025.0586](https://psecommunity.org/LAPSE:2025.0586) | None specified (2027-01-01) | Cell dynamics | Expansion and contraction | excluded | none | none | Outside plant scope. Publication OPEN |
| [2025.0043](https://psecommunity.org/LAPSE:2025.0043) | None specified (2027-01-01) | Steelmaking inputs | Bio-oil autothermal reforming and MDEA CO₂ removal | screened out | none | none | Neither operation appears in `iron-steel-1`. Abstract names *Design of biocarbon by-product utilization processes for ironmaking and steelmaking* |
| [2025.0027](https://psecommunity.org/LAPSE:2025.0027) | CC BY-SA 4.0 (2027-01-01) | Steam | Gas-fired furnace | covered | `steam-generation` | `utility-steam-ng-boiler` | Compare steam state and feedwater boundary (2025.0511) |
| [2025.0018](https://psecommunity.org/LAPSE:2025.0018) | CC BY-NC 4.0 (2027-01-01) | Ethanol | Batch rectification | covered | `bioethanol` | `bioethanol-1` | Teaching example, different operating mode (2025.0510) |
| [2025.0017](https://psecommunity.org/LAPSE:2025.0017) | CC BY-NC 4.0 (2027-01-01) | Ethanol | Distillation of fermentation broth | covered | `bioethanol` | `bioethanol-1` | Recovery section only (2025.0510) |
| [2025.0016](https://psecommunity.org/LAPSE:2025.0016) | CC BY-NC 4.0 (2027-01-01) | Ethanol | Glucose fermentation | covered | `bioethanol` | `bioethanol-1` | Starts downstream of milling (2025.0510) |
| [2024.1677](https://psecommunity.org/LAPSE:2024.1677) | None specified (2027-01-01) | Ethylene | Waste plastic syngas to ethylene via oxidative coupling | covered, other route | `ethylene` | `ethylene-1` | The model starts at syngas and omits gasification. The abstract names *Chemical recycling of plastic waste via production of ethylene from gasification syngas* |
| [2023.36832](https://psecommunity.org/LAPSE:2023.36832) | None specified (2027-01-01) | CO₂ | Heat pump coupled to capture | covered, other route | `carbon-capture` | `carbon-capture-1` | Heat supply operation (2024.1566) |
| [2023.0004](https://psecommunity.org/LAPSE:2023.0004) | CC BY-NC-ND 4.0 (2027-01-01) | Steam and CO₂ | Boiler and amine examples | covered | `steam-generation` | `utility-steam-ng-boiler` | *Exergy Tables* (Deng et al., 2023). DGA differs from MEA in carbon-capture-1 |
| [2023.0002](https://psecommunity.org/LAPSE:2023.0002) | None specified (2027-01-01) | Excluded | Life cycle model | excluded | none | none | Metadata only (2023.0003) |
| [2022.0027](https://psecommunity.org/LAPSE:2022.0027) | None specified (2027-01-01) | Electricity | Gas fuel cell and turbine | covered, other route | `power-generation` | `power-generation-1` | Check overlap with 2020.0904 via 2021.0525 |
| [2022.0002](https://psecommunity.org/LAPSE:2022.0002) | CC BY-NC-ND 4.0 (2027-01-01) | Various | Tutorial solutions | screened out | none | none | Exercises from *Learn Aspen Plus in 24 Hours*, 2nd edition |
| [2021.0591](https://psecommunity.org/LAPSE:2021.0591) | CC BY 4.0 (2027-01-01) | Butanol | Lignocellulose conversion | covered, other route | `n-butanol` | `oxo-butanols-1` | Thermochemical route, check isomer ([10.1021/acs.iecr.6b03196](https://doi.org/10.1021/acs.iecr.6b03196)) |
| [2021.0590](https://psecommunity.org/LAPSE:2021.0590) | CC BY 4.0 (2027-01-01) | Butanol | Macroalgae conversion | covered, other route | `n-butanol` | `oxo-butanols-1` | Macroalgae thermochemical route, check isomer ([10.1016/j.enconman.2016.06.054](https://doi.org/10.1016/j.enconman.2016.06.054)) |
| [2021.0570](https://psecommunity.org/LAPSE:2021.0570) | CC BY-SA 4.0 (2027-01-01) | CO₂ | Oxyfuel gas purification | covered, other route | `carbon-capture` | `carbon-capture-1` | Conditioning only. Publication OPEN (the “Full Article” link targets a ZIP) |
| [2021.0261](https://psecommunity.org/LAPSE:2021.0261) | CC BY-NC 4.0 (2027-01-01) | Butanol | Recovery from fermentation mixture | covered, other route | `n-butanol` | `oxo-butanols-1` | Separation only (2018.0132) |
| [2021.0100](https://psecommunity.org/LAPSE:2021.0100) | CC BY-ND 4.0 (2027-01-01) | Treated syngas | Rectisol cold methanol wash | covered | none | `acid-gas-removal-1` | Operation only. The model removes CO₂ from shifted SMR syngas. The #1482 brief specifies selective H₂S/COS/CO₂ removal from residue-POX gas. See shortlist item 6. |
| [2020.1034](https://psecommunity.org/LAPSE:2020.1034) | None specified (2027-01-01) | Tyre products | Polygeneration optimisation | excluded | none | none | Algorithm outside flowsheet set. Abstract names *Optimal design and operation of a waste tire feedstock polygeneration system* |
| [2020.0904](https://psecommunity.org/LAPSE:2020.0904) | None specified (2027-01-01) | Electricity | Fuel cell and turbine | covered, other route | `power-generation` | `power-generation-1` | Related analyses 2018.0809 and 2021.0525 |
| [2019.1261](https://psecommunity.org/LAPSE:2019.1261) | None specified (2027-01-01) | Synthetic natural gas | Waste tyres | screened out | none | none | Compare 2020.0530 and the linked paper ([10.1016/j.energy.2020.117830](https://doi.org/10.1016/j.energy.2020.117830)) with the [coal](1392-coal-conversion-processes.md) and [wood](1109-bio-sng.md) briefs before treating tyres as a separate target |
| [2019.0423](https://psecommunity.org/LAPSE:2019.0423) | None specified (2027-01-01) | Separated fractions | Semicontinuous distillation | screened out | none | none | Cycle design only (2018.0738) |
| [2018.0444](https://psecommunity.org/LAPSE:2018.0444) | None specified (2027-01-01) | Fuel cell | Internal flow modelling | excluded | none | none | Component scale. Publication OPEN |
| [2018.0394](https://psecommunity.org/LAPSE:2018.0394) | CC BY 4.0 (2027-01-01) | Methanol and fuels | Biomass, gas and nuclear integration | covered, other route | `methanol` | `methanol-1` | Check overlap with 2018.0126 (2018.0393) |
| [2018.0148](https://psecommunity.org/LAPSE:2018.0148) | CC BY 4.0 (2027-01-01) | Liquid fuels | Petcoke and gas conversion | new candidate | none | none | Compare the gas conversion section of [2018.0439](https://psecommunity.org/LAPSE:2018.0439) with the [gas-to-liquids lead](174-wikipedia-coverage-crosswalk.md#new-leads). [#650](https://github.com/ChemE-as-Code/process-library/issues/650) defers the choice between an `e-fuels` variant and a separate entry. |
| [2018.0126](https://psecommunity.org/LAPSE:2018.0126) | CC BY-NC-ND 4.0 (2027-01-01) | Methanol and fuels | Integrated polygeneration | covered, other route | `methanol` | `methanol-1` | Check allocation across products (2018.0127, 2018.0133, 2019.0609) |

## Other publication licences

The [appendix](https://github.com/ChemE-as-Code/process-library/issues/314#issuecomment-6562691065)
records these additional labels from the linked pages on 2026-11-01. They were not rechecked
for this brief. For any related publication without a label here or below, the licence is **OPEN**.

| Publication | Type | Publication licence | Scope limit |
| --- | --- | --- | --- |
| [2026.0605](https://psecommunity.org/LAPSE:2026.0605) | Report | CC BY-NC-ND 4.0 | Acetic acid electrolysis only. EURECHA submission. Confirm figures independently. |
| [2026.0321](https://psecommunity.org/LAPSE:2026.0321) | Article | CC BY-SA 4.0 | Does not license the polystyrene model |
| [2025.0724](https://psecommunity.org/LAPSE:2025.0724) | Preprint | CC BY-SA 4.0 | Hydrogen distribution |
| [2025.0587](https://psecommunity.org/LAPSE:2025.0587) | Report | CC BY-NC-ND 4.0 | Electrochemical ethylene. EURECHA submission. Confirm figures independently. |
| [2018.0393](https://psecommunity.org/LAPSE:2018.0393) | Preprint | CC BY-NC-ND 4.0 | More restrictive than the integrated fuels model |
| [2018.0439](https://psecommunity.org/LAPSE:2018.0439) | Preprint | CC BY-NC-ND 4.0 | More restrictive than the petcoke model |

## Publication shortlist for maintainers

These are follow-ups within existing work. No new issue is proposed. Each licence in items 1–5 comes
from the linked publication page on 2027-01-01. LAPSE identifies items 2–4 as EURECHA student
design contest submissions. Independently confirm their numbers before use.

1. **Steam generation [#122](https://github.com/ChemE-as-Code/process-library/issues/122).**
   Start with [Adams, classroom exergy examples, 2025.0511](https://psecommunity.org/LAPSE:2025.0511)
   (article, CC BY-SA 4.0). Check whether the paper gives fuel input and steam output on a common
   basis with feedwater and blowdown specified. An exergy example alone cannot close a boiler inventory.
2. **Formaldehyde [#169](https://github.com/ChemE-as-Code/process-library/issues/169).**
   Use the [Belgian formaldehyde report, 2025.0589](https://psecommunity.org/LAPSE:2025.0589)
   (CC BY-NC-ND 4.0, 2025 runner-up). The abstract describes an electrocatalytic reactor that
   makes methanol from captured CO₂, followed by FORMOX oxidation to formaldehyde. Only the
   methanol-to-formaldehyde section may be comparable with `formaldehyde-1`. Check where the
   no-capture base case gets its methanol. Normalise consumption to contained formaldehyde.
3. **Planned e-methanol.** The [cement exhaust report, 2026.0603](https://psecommunity.org/LAPSE:2026.0603)
   (CC BY-NC-SA 4.0, 2026 Bachelor’s winner) differs in licence from the model. Check the hydrogen supply, heat exchanges
   with the cement works and oxygen credit before comparing with the natural-gas synthesis loop.
4. **BHET feed variant.** Check [mixed textile recycling, 2026.0607](https://psecommunity.org/LAPSE:2026.0607)
   (CC BY-NC-ND 4.0, 2026 Master’s winner) for fibre separation and the split of burdens between recovered products
   before comparing yields with washed PET flake.
5. **Ethanol operations.** Use the [course article, 2025.0510](https://psecommunity.org/LAPSE:2025.0510)
   (CC BY-SA 4.0) to identify fermentation and recovery boundaries. Keep batch teaching cases
   separate from the continuous dry mill.
6. **Rectisol [#1482](https://github.com/ChemE-as-Code/process-library/issues/1482).**
   The [2021.0100 abstract](https://psecommunity.org/LAPSE:2021.0100) cites Adams et al. (2014),
   pp. 163–232 for simulation and ANL/ESD-24 (1994) for process design. Licence and access
   are **OPEN** for both. Check how feed composition and sulfur selectivity affect the brief’s
   open estimates for solvent circulation, refrigeration, steam and power.

The main saving is knowing which publication and which boundary to check first. The survey
cannot establish how many leads will support a Tier 2 process flow diagram, life cycle inventory
and simulation. That requires an independent balance and sourced performance checks.
