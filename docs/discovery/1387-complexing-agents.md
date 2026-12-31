# Complexing agents — tetrasodium GLDA solution

[Issue #1387](https://github.com/ChemE-as-Code/process-library/issues/1387) · trackers #174 and #306 · P3 · unreviewed discovery brief. Priority pending qualification. No process ID or maturity assessment.

## Product and route evidence

Use bulk aqueous tetrasodium glutamate diacetate (GLDA-Na₄), nominal **47 wt% active salt** at the tank gate. [Nouryon’s Dissolvine GL-47-S listing](https://www.nouryon.com/product/dissolvine-gl-47-s--glutamic-acid-nn--diacetic-acid-tetrasodium-salt-cas-51981-21-6/) identifies the solution strength in the heading and lists global availability, CAS 51981-21-6 and 351.1 g/mol under product properties. [Nouryon’s Dissolvine GL brochure](https://www.nouryon.com/globalassets/inriver/resources/brochure-chelates-dissolvine-gl-global-en.pdf#page=4) specifies a **47.4 wt% minimum assay** for GL-47-S. Use 47 wt% only for the nominal screening balance. Confirm release tolerances and assay method before specifying a sale contract.

Select aqueous cyanomethylation of purchased monosodium glutamate (MSG) followed by alkaline hydrolysis. [EP 4286362 A1, paragraphs 0062–0065](https://data.epo.org/publication-server/rest/v1.2/publication-dates/20231206/patents/EP4286362NWA1/document.pdf#page=9) follows the sodium salt from weighed feeds through concentration. This retains the glutamate backbone, distinct from [EDTA](976-edta.md), the ammonia substrate in [NTA](1626-nitrilotriacetic-acid.md) and the phosphorus chemistry of [HEDP](1657-phosphonate-scale-inhibitors.md). The liquid grade avoids solid isolation. **Deployment OPEN** — Nouryon is the patent applicant. The example establishes laboratory feasibility. No site evidence ties this configuration to the listed product.

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Complexing Agents*, supplies the topic only. Chapter edition, article DOI, relevant sections and coverage of GLDA remain OPEN. No design data taken from the encyclopedia.

## Proposed battery limits

- Receive MSG monohydrate, formalin, HCN, aqueous NaOH and process water. Include storage, containment, cooling and utilities. Exclude upstream synthesis and fermentation, transport beyond the gate and customer formulation.
- Slurry MSG, add formalin and react with HCN under cooling. Transfer the resulting dinitrile liquor, including residual mono-substituted species, to hot aqueous caustic. Hydrolyse and drive off ammonia (EP paragraphs 0062–0064).
- Evaporate as needed, cool, adjust with clean water, filter, assay and store. **ASSUMED** direct adjustment to sale strength. EP paragraph 0065 instead concentrates to 55 wt% by iron binding capacity. Check actual GLDA separately because Fe-TSV measures total iron-binding capacity and is not specific to GLDA. The patent reports weak sequestering power for the linear monoacetate but no sequestration of Fe3+ (paragraphs 0060–0061). The cyclic form showed no sequestering value in Fe and Ca titrations (paragraph 0054).
- **ASSUMED** condense overheads, segregate ammonia liquor and scrub residual vents. Return only tested clean condensate to slurry preparation. Count no saleable co-product or ammonia credit pending purity and offtake evidence. Route rejected condensate, ammonia liquor, scrubber purge and washings to segregated treatment for cyanide, nitrogen and organics. Track treated discharge, vent emissions and off-site sludge, filter residues and unrecoverable off-spec liquor. Recovery fractions and waste loads are OPEN.

## Screening balance

Ideal net reaction including crystal water, with complete selective conversion and no product loss **ASSUMED**.

    C5H8NNaO4·H2O + 2 CH2O + 2 HCN + 3 NaOH
        → C9H9NNa4O8 + 2 NH3 + 2 H2O

Both sides contain C₉H₁₉N₃Na₄O₁₀. For transparent screening use rounded atomic masses H 1, C 12, N 14, O 16 and Na 23 g/mol ([CIAAW abridged weights](https://ciaaw.org/abridged-atomic-weights.htm), element rows). Multiply each stoichiometric mass by 1,000/351 for kg per tonne of active salt.

| Stream | kg per kmol salt | kg per tonne active |
|---|---:|---:|
| MSG monohydrate in | 187 | 532.8 |
| Formaldehyde in, pure equivalent | 60 | 170.9 |
| HCN in | 54 | 153.8 |
| NaOH in, pure equivalent | 120 | 341.9 |
| GLDA-Na₄ out | 351 | 1,000.0 |
| Ammonia generated | 34 | 96.9 |
| Water released including hydration water | 36 | 102.6 |

Both sides total 421 kg per kmol before rounding. At the supplier nominal assay, 1,000/0.47 = **2,127.7 kg solution**. Multiply the active-basis flows by 0.47 per tonne shipped. With water as the only diluent **ASSUMED**, net external water retained is 1,127.7 − 102.6 = 1,025.1 kg per tonne active, including feed carrier water. Add water lost to overheads and purge when sizing purchases.

### Laboratory gross charges before recycle

EP paragraph 0062 reports 278 g MSG monohydrate in 220 g water, 208.9 g formalin at 44.6 wt% and 82.5 g HCN. The reported mole amounts imply 3.11/1.49 = 2.09 mol formaldehyde and 3.05/1.49 = 2.05 mol HCN per mol MSG, both above the ideal two.

EP paragraph 0065 reports **96.5% GLDA yield on glutamate** by iron binding capacity (Fe-TSV). This corresponds to 1.49 mol × 0.965 × 351 g/mol ≈ **504.7 g active GLDA-Na₄**. Dividing each laboratory charge by this active mass gives the following approximate gross charges before any recycle.

| Feed | Laboratory charge (g) | kg per tonne active GLDA-Na₄ |
| --- | ---: | ---: |
| MSG monohydrate | 278 | 551 |
| Formaldehyde (pure equivalent) | 208.9 × 0.446 | 185 |
| HCN | 82.5 | 163 |

Paragraph 0065 also reports 0.45 wt% linear and 0.37 wt% cyclic glutamate monoacetate, 0.5 wt% free caustic and <0.1 wt% NTA. **Caustic excess remains OPEN** because paragraph 0064 omits the caustic charge. **Net plant consumption remains OPEN** pending plant measurements of saleable yield, losses and recycle.

## Prospective LCI links

Check library candidates `hydrogen-cyanide-1`, `formaldehyde-1` and `chlor-alkali-1` for purity, carrier water and caustic allocation. Source a fermentation-based MSG monohydrate inventory including crystallisation. Add electricity, refrigeration, steam, cooling and process water, scrubbing reagents and treatment services after obtaining site duties and outlet analyses. Require independent production confirmation, throughput, feed specifications, containment review and closed carbon, nitrogen and water balances before qualification.
