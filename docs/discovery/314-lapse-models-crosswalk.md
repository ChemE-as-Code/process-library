# LAPSE simulation models and linked publications

**Unreviewed.** [Issue #314](https://github.com/ChemE-as-Code/process-library/issues/314) ·
[Discovery tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Companion DWSIM/FOSSEE assessment #313](https://github.com/ChemE-as-Code/process-library/issues/313)

**Use LAPSE to find publications.** A record is a lead. It establishes neither the existence of a
library process nor its validation. The strongest leads here are the boiler teaching paper, the
formaldehyde report and the cement-to-methanol report. All three have existing roadmap targets.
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

Of **32 process records**, 8 are **covered** at product or operation level, 15 are **covered, other route**,
1 is **planned** and 8 were **screened out**. There are **0 new candidates** for a roadmap entry.
The remaining **10 excluded** records fall outside the process set. Counts are by record, so the
three ethanol exercises count separately.

The folder is a comparator under `processes/`. For a planned variant it shows the existing route.
A match can cover just one operation. **Screened out** means no direct target retained for this
review. **Excluded** and **screened out** have no coverage status. Numbers in notes identify
related LAPSE records, whose licences must be checked separately.

| LAPSE model | Model licence (read on) | Product | Route or scope | Status | Coverage ID | Folder | Decision or publication lead |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [2026.1321](https://psecommunity.org/LAPSE:2026.1321) | None specified (2027-01-01) | Cell dynamics | Lineage tracking | excluded | none | none | Biological model outside plant scope |
| [2026.0608](https://psecommunity.org/LAPSE:2026.0608) | CC BY-NC-ND 4.0 (2027-01-01) | BHET and fibres | Mixed textile glycolysis | covered, other route | `bhet` | `bhet-pet-glycolysis-1` | Compare feed sorting and product identity with PET flake (2026.0607) |
| [2026.0606](https://psecommunity.org/LAPSE:2026.0606) | CC BY-NC-ND 4.0 (2027-01-01) | Acetic acid | CO₂ electrolysis | covered, other route | `acetic-acid` | `acetic-acid-1` | Separate from methanol carbonylation (2026.0605) |
| [2026.0604](https://psecommunity.org/LAPSE:2026.0604) | CC BY-NC-ND 4.0 (2027-01-01) | Methanol | Cement exhaust as carbon source | planned | `methanol` | `methanol-1` | Check hydrogen origin against the e-methanol variant (2026.0603) |
| [2026.0037](https://psecommunity.org/LAPSE:2026.0037) | None specified (2027-01-01) | CO₂ | Air capture integrated with bioenergy | covered | `direct-air-capture` | `direct-air-capture-1` | Check heat integration separately (2026.0318) |
| [2026.0034](https://psecommunity.org/LAPSE:2026.0034) | None specified (2027-01-01) | Process optimisation | Superstructure formulation | excluded | none | none | Method without a standalone product |
| [2026.0025](https://psecommunity.org/LAPSE:2026.0025) | None specified (2027-01-01) | Platform chemicals | Hydrothermal conversion of polystyrene | screened out | none | none | Recovery operation only, product slate needs checking (2026.0321) |
| [2026.0022](https://psecommunity.org/LAPSE:2026.0022) | None specified (2027-01-01) | Heat | Methylcyclohexane and toluene cycle | screened out | none | none | Utility operation (2026.0312) |
| [2026.0017](https://psecommunity.org/LAPSE:2026.0017) | None specified (2027-01-01) | Power planning | Stochastic optimisation | excluded | none | none | Planning method |
| [2025.0726](https://psecommunity.org/LAPSE:2025.0726) | None specified (2027-01-01) | Heat | Absorption heat upgrading | screened out | none | none | Compare staging only, publication OPEN |
| [2025.0722](https://psecommunity.org/LAPSE:2025.0722) | CC BY-SA 4.0 (2027-01-01) | Delivered hydrogen | Compressed gas logistics | screened out | none | none | Transport boundary beyond production (2025.0724) |
| [2025.0721](https://psecommunity.org/LAPSE:2025.0721) | None specified (2027-01-01) | CO₂ | Shipboard amine capture | covered, other route | `carbon-capture` | `carbon-capture-1` | Boil-off handling differs from stationary capture |
| [2025.0593](https://psecommunity.org/LAPSE:2025.0593) | None specified (2027-01-01) | Cell dynamics | Recirculation | excluded | none | none | Outside plant scope |
| [2025.0592](https://psecommunity.org/LAPSE:2025.0592) | CC BY-NC-ND 4.0 (2027-01-01) | Excluded | Inventory database | excluded | none | none | Metadata only |
| [2025.0591](https://psecommunity.org/LAPSE:2025.0591) | CC BY-NC-ND 4.0 (2027-01-01) | Formaldehyde | Optimisation code | excluded | none | none | Use report 2025.0589 instead |
| [2025.0590](https://psecommunity.org/LAPSE:2025.0590) | CC BY-NC-ND 4.0 (2027-01-01) | Formaldehyde | Cases with and without capture | covered | `formaldehyde` | `formaldehyde-1` | Check catalyst and solution basis before matching (2025.0589) |
| [2025.0588](https://psecommunity.org/LAPSE:2025.0588) | CC BY-NC-ND 4.0 (2027-01-01) | Ethylene | CO₂ electrolysis | covered, other route | `ethylene` | `ethylene-1` | Keep apart from cracking (2025.0587) |
| [2025.0586](https://psecommunity.org/LAPSE:2025.0586) | None specified (2027-01-01) | Cell dynamics | Expansion and contraction | excluded | none | none | Outside plant scope |
| [2025.0043](https://psecommunity.org/LAPSE:2025.0043) | None specified (2027-01-01) | Steelmaking inputs | Biocarbon coproduct processing | covered | `iron-steel` | `iron-steel-1` | Reforming and CO₂ removal only |
| [2025.0027](https://psecommunity.org/LAPSE:2025.0027) | CC BY-SA 4.0 (2027-01-01) | Steam | Gas-fired furnace | covered | `steam-generation` | `utility-steam-ng-boiler` | Compare steam state and feedwater boundary (2025.0511) |
| [2025.0018](https://psecommunity.org/LAPSE:2025.0018) | CC BY-NC 4.0 (2027-01-01) | Ethanol | Batch rectification | covered | `bioethanol` | `bioethanol-1` | Teaching example, different operating mode (2025.0510) |
| [2025.0017](https://psecommunity.org/LAPSE:2025.0017) | CC BY-NC 4.0 (2027-01-01) | Ethanol | Distillation of fermentation broth | covered | `bioethanol` | `bioethanol-1` | Recovery section only (2025.0510) |
| [2025.0016](https://psecommunity.org/LAPSE:2025.0016) | CC BY-NC 4.0 (2027-01-01) | Ethanol | Glucose fermentation | covered | `bioethanol` | `bioethanol-1` | Starts downstream of milling (2025.0510) |
| [2024.1677](https://psecommunity.org/LAPSE:2024.1677) | None specified (2027-01-01) | Ethylene | Waste plastic gasification and oxidative coupling | covered, other route | `ethylene` | `ethylene-1` | Distinct feed and conversion, paper OPEN |
| [2023.36832](https://psecommunity.org/LAPSE:2023.36832) | None specified (2027-01-01) | CO₂ | Heat pump coupled to capture | covered, other route | `carbon-capture` | `carbon-capture-1` | Heat supply operation (2024.1566) |
| [2023.0004](https://psecommunity.org/LAPSE:2023.0004) | CC BY-NC-ND 4.0 (2027-01-01) | Steam and CO₂ | Boiler and amine examples | covered | `steam-generation` | `utility-steam-ng-boiler` | Teaching only, DGA differs from MEA in carbon-capture-1 |
| [2023.0002](https://psecommunity.org/LAPSE:2023.0002) | None specified (2027-01-01) | Excluded | Life cycle model | excluded | none | none | Metadata only |
| [2022.0027](https://psecommunity.org/LAPSE:2022.0027) | None specified (2027-01-01) | Electricity | Gas fuel cell and turbine | covered, other route | `power-generation` | `power-generation-1` | Check overlap with 2020.0904 via 2021.0525 |
| [2022.0002](https://psecommunity.org/LAPSE:2022.0002) | CC BY-NC-ND 4.0 (2027-01-01) | Various | Tutorial solutions | screened out | none | none | Reject as a plant design |
| [2021.0591](https://psecommunity.org/LAPSE:2021.0591) | CC BY 4.0 (2027-01-01) | Butanol | Lignocellulose conversion | covered, other route | `n-butanol` | `oxo-butanols-1` | Thermochemical route, check isomer |
| [2021.0590](https://psecommunity.org/LAPSE:2021.0590) | CC BY 4.0 (2027-01-01) | Butanol | Macroalgae conversion | covered, other route | `n-butanol` | `oxo-butanols-1` | Different feed from 2021.0591, check isomer |
| [2021.0570](https://psecommunity.org/LAPSE:2021.0570) | CC BY-SA 4.0 (2027-01-01) | CO₂ | Oxyfuel gas purification | covered, other route | `carbon-capture` | `carbon-capture-1` | Conditioning only, paper OPEN |
| [2021.0261](https://psecommunity.org/LAPSE:2021.0261) | CC BY-NC 4.0 (2027-01-01) | Butanol | Recovery from fermentation mixture | covered, other route | `n-butanol` | `oxo-butanols-1` | Separation only (2018.0132) |
| [2021.0100](https://psecommunity.org/LAPSE:2021.0100) | CC BY-ND 4.0 (2027-01-01) | Hydrogen | Rectisol gas cleanup | covered, other route | `hydrogen` | `hydrogen-1` | Operation only, PSA plant is a comparator |
| [2020.1034](https://psecommunity.org/LAPSE:2020.1034) | None specified (2027-01-01) | Tyre products | Polygeneration optimisation | excluded | none | none | Algorithm outside flowsheet set |
| [2020.0904](https://psecommunity.org/LAPSE:2020.0904) | None specified (2027-01-01) | Electricity | Fuel cell and turbine | covered, other route | `power-generation` | `power-generation-1` | Related analyses 2018.0809 and 2021.0525 |
| [2019.1261](https://psecommunity.org/LAPSE:2019.1261) | None specified (2027-01-01) | Synthetic natural gas | Waste tyres | screened out | none | none | Compare 2020.0530 with the [coal](1392-coal-conversion-processes.md) and [wood](1109-bio-sng.md) briefs before treating tyres as a separate target |
| [2019.0423](https://psecommunity.org/LAPSE:2019.0423) | None specified (2027-01-01) | Separated fractions | Semicontinuous distillation | screened out | none | none | Cycle design only (2018.0738) |
| [2018.0444](https://psecommunity.org/LAPSE:2018.0444) | None specified (2027-01-01) | Fuel cell | Internal flow modelling | excluded | none | none | Component scale |
| [2018.0394](https://psecommunity.org/LAPSE:2018.0394) | CC BY 4.0 (2027-01-01) | Methanol and fuels | Biomass, gas and nuclear integration | covered, other route | `methanol` | `methanol-1` | Check overlap with 2018.0126 (2018.0393) |
| [2018.0148](https://psecommunity.org/LAPSE:2018.0148) | CC BY 4.0 (2027-01-01) | Liquid fuels | Petcoke and gas conversion | screened out | none | none | Outside the hydrogen and CO₂ scope of e-fuels (2018.0439) |
| [2018.0126](https://psecommunity.org/LAPSE:2018.0126) | CC BY-NC-ND 4.0 (2027-01-01) | Methanol and fuels | Integrated polygeneration | covered, other route | `methanol` | `methanol-1` | Check allocation across products (2018.0127, 2018.0133, 2019.0609) |

## Other publication licences

The [appendix](https://github.com/ChemE-as-Code/process-library/issues/314#issuecomment-6562691065)
records these additional labels from the linked pages on 2026-11-01. They were not rechecked
for this brief. For any related publication without a label here or below, the licence is **OPEN**.

| Publication | Type | Publication licence | Scope limit |
| --- | --- | --- | --- |
| [2026.0605](https://psecommunity.org/LAPSE:2026.0605) | Report | CC BY-NC-ND 4.0 | Acetic acid electrolysis only |
| [2026.0321](https://psecommunity.org/LAPSE:2026.0321) | Article | CC BY-SA 4.0 | Does not license the polystyrene model |
| [2025.0724](https://psecommunity.org/LAPSE:2025.0724) | Preprint | CC BY-SA 4.0 | Hydrogen distribution |
| [2025.0587](https://psecommunity.org/LAPSE:2025.0587) | Report | CC BY-NC-ND 4.0 | Electrochemical ethylene |
| [2018.0393](https://psecommunity.org/LAPSE:2018.0393) | Preprint | CC BY-NC-ND 4.0 | More restrictive than the integrated fuels model |
| [2018.0439](https://psecommunity.org/LAPSE:2018.0439) | Preprint | CC BY-NC-ND 4.0 | More restrictive than the petcoke model |

## Publication shortlist for maintainers

These are follow-ups within existing work. No new issue is proposed. Each licence below comes
from the linked publication page on 2027-01-01.

1. **Steam generation [#122](https://github.com/ChemE-as-Code/process-library/issues/122).**
   Start with [Adams, classroom exergy examples, 2025.0511](https://psecommunity.org/LAPSE:2025.0511)
   (article, CC BY-SA 4.0). Check whether the paper gives fuel input and steam output on a common
   basis with feedwater and blowdown specified. An exergy example alone cannot close a boiler inventory.
2. **Formaldehyde [#169](https://github.com/ChemE-as-Code/process-library/issues/169).**
   Use the [Belgian formaldehyde report, 2025.0589](https://psecommunity.org/LAPSE:2025.0589)
   (CC BY-NC-ND 4.0). Separate the case without capture, distinguish iron molybdate from silver
   and normalise methanol consumption to contained formaldehyde. Seek an independent comparison
   before using any reported utility or emission figure.
3. **Planned e-methanol.** The [cement exhaust report, 2026.0603](https://psecommunity.org/LAPSE:2026.0603)
   (CC BY-NC-SA 4.0) differs in licence from the model. Check the hydrogen supply, heat exchanges
   with the cement works and oxygen credit before comparing with the natural-gas synthesis loop.
4. **BHET feed variant.** Check [mixed textile recycling, 2026.0607](https://psecommunity.org/LAPSE:2026.0607)
   (report, CC BY-NC-ND 4.0) for fibre separation and the split of burdens between recovered products
   before comparing yields with washed PET flake.
5. **Ethanol operations.** Use the [course article, 2025.0510](https://psecommunity.org/LAPSE:2025.0510)
   (CC BY-SA 4.0) to identify fermentation and recovery boundaries. Keep batch teaching cases
   separate from the continuous dry mill.

The main saving is knowing which publication and which boundary to check first. The survey
cannot establish how many leads will support a Tier 2 process flow diagram, life cycle inventory
and simulation. That requires an independent balance and sourced performance checks.
