# n-Propanol/benzene separation by pressure-swing distillation

**Carry the 1 → 10 bar sequence forward for costing.** Simulated overheads imply about 120 kmol/h of recycle per 100 kmol/h of fresh feed (6). Heat integration reduces external reboiler duty by about 28% for this sequence. Whether that saving pays for circulation and pressure-rated equipment remains **OPEN**.

[Issue #2034](https://github.com/ChemE-as-Code/process-library/issues/2034) is an unreviewed discovery brief for a reusable operation. Maturity is unassessed. No process ID is reserved. Numbers in parentheses refer to the source register.

## What crosses the boundary

- **Feed** — dry binary 1-propanol and benzene. Use the proposed simulation basis (6) of fresh flow F = 100 kmol/h and alcohol mole fraction z = 0.40 (60 mol% benzene). Industrial origin, actual capacity, inlet state and annual throughput are **OPEN**. The ternary studies (2, 3) do not establish a dry industrial takeoff. Obtain a stream assay including water before applying this boundary. Upstream drying and ternary decanting are excluded.
- **Products** — separate liquid bottoms, with proposed purities of 99.5 mol% n-propanol and 99.5 mol% benzene respectively (6). Customer grades, particularly allowable residual benzene in the alcohol, and recovery targets are **OPEN**.
- **Inside** — two columns with reflux, condensers and reboilers, intercolumn pumping and pressure letdown, recycle and vent collection. Heat, cooling and power enter as utilities. Send residual vapours and contaminated drains to site treatment and count losses against recovery.

## Pressure and circulation

Inline calculation output (1), **ASSUMED** screening estimates. Columns give absolute pressure, n-propanol mole fraction at equal liquid and vapour composition, and equilibrium temperature.

```text
1 bar  0.2194  349.36 K
5 bar  0.3795  405.33 K
10 bar  0.4601  435.75 K
```

The predicted azeotrope gains 16.0 mole percentage points of n-propanol from 1 to 5 bar and 24.1 points from 1 to 10 bar. Park and Cho (6) independently predict a 24.75-point shift with NRTL and ideal vapour. Their prose reverses the 1 and 10 bar azeotrope compositions. Use the magnitude for comparison. Measured high-pressure VLE remains **OPEN**.

For the proposed feed on the alcohol-rich side of the 1 bar azeotrope, start at 1 bar. Take alcohol from the bottom and pump condensed overhead to 10 bar. That overhead now lies on the benzene-rich side of the new azeotrope. Withdraw benzene as high-pressure bottoms B and return the high-pressure distillate R through a pressure reduction to the first column. Check the mixed feed composition after recycle. For a benzene-rich fresh feed also evaluate feeding the high-pressure column first.

Let L and H be the alcohol mole fractions in the low- and high-pressure distillates and b that in B. An alcohol balance on the second column gives
`(B + R)L = Bb + RH`, hence **R/B = (L − b)/(H − L)**.
At the limiting azeotropes with pure benzene bottoms, this gives about 1.37 at 5 bar and 0.91 at 10 bar. Finite stages move L up and H down, increasing circulation at fixed b. If the overhead compositions meet, the scheme loses its driving force.

For finite columns in the low-to-high sequence (6), the overheads contain about 69.5 and 54.5 mol% benzene respectively. Thus L = 0.305, H = 0.455 and b = 0.005 give **R/B ≈ 2.0**. With negligible losses, the overall alcohol balance gives (0.995 − z)/(0.995 − b) ≈ 0.601 for B/F, so **R/F ≈ 1.2** on this basis.

Obtain measured binary temperature and liquid/vapour compositions bracketing each crossing, check vapour fugacities at pressure and fit a model against those data. Then determine achievable overheads at finite reflux and compare annualised costs at equal recovery. The printed precision only identifies the calculation.

## Route choice

Use 1 and 10 bar absolute as the reference pair. Simulated total reboiler duty before integration is 2.75 million kcal/h low-to-high versus 3.10 million kcal/h high-to-low (6). Retain 5 bar as an alternative and weigh its higher limiting recycle against equipment and heating costs.

The 10 bar overhead at 435.65 K can supply heat to the 1 bar reboiler at 376.69 K (6), with a nominal 58.96 K driving force. The integrated simulation needs about 1.97 million kcal/h of external reboiler heat. The paper’s claimed 56–57% saving does not follow from these duties. Computing one minus integrated duty divided by baseline duty gives about 36% against high-to-low and 28% against unintegrated low-to-high. Verify available condenser duty and minimum approach across the exchanger. Allow independent startup heating and trim cooling. Annualised cost remains **OPEN**.

Pressure swing avoids solvent makeup and carryover. If the measured shift shrinks or reflux dominates cost, screen extractive distillation with a low-volatility entrainer that changes relative volatility. Recover the entrainer from the first column bottoms in a second column and recycle it. Compare solvent recovery heat, losses and product contamination against pressure-swing utilities and equipment costs. Solvent identity and ternary selectivity are **OPEN**. The water-dependent schemes in (2, 3) cannot establish either route's binary economics.

## Benzene constraints

For covered US workplaces (4), limit airborne benzene to 1 ppm as an eight-hour average and 5 ppm over 15 minutes. Include closed sampling and assess exposure during maintenance and transfers.

For a US distillation vent subject to (5) using paragraph (a), the less stringent of 98% mass removal or 20 ppmv dry at 3% oxygen applies to total organic compounds excluding methane and ethane. This covers benzene in the organic load. A benzene-specific site cap, applicable rule by facility and construction date, and permit conditions are **OPEN**. Include condenser vents in the control duty.

## Overlap

A search of `coverage.yaml` and `processes/` found no matching binary split. `isopropanol-1` dehydrates the other propanol isomer and `hda-1` produces benzene. The related scopes in #2034 concern propanols (#1223), benzene (#866) and reusable separation records (#823). Cross-reference this split there if accepted. No child issue proposed.

## Source register

1. Caleb Bell, [thermo](https://thermo.readthedocs.io/thermo.unifac.html) 0.6.1 and chemicals 1.5.2, MIT code run locally. Original UNIFAC (Fredenslund, Jones and Prausnitz, 1975, UFSG/UFIP, version 0) with one CH3, two CH2 and one OH versus six ACH groups. [McGarry (1983)](https://doi.org/10.1021/i200021a023) Wagner vapour pressures (`WAGNER_MCGARRY`). Solved both equations `gamma_i Psat_i(T) = P` with SciPy root, ideal vapour and unit Poynting factors. Only computed facts under [ADR 0037](../adr/0037-package-property-values-are-single-facts.md). No coefficients reproduced.
2. [Zhai et al. (2024), 125443](https://doi.org/10.1016/j.seppur.2023.125443), publisher abstract and introduction excerpts, triple-column ternary design.
3. [Zhai et al. (2025), 130622](https://doi.org/10.1016/j.seppur.2024.130622), publisher abstract and section excerpts, natural decanting with pressure swing. For (2) and (3) only public excerpts reviewed, full texts unread. Factual summaries only, no reuse licence assumed.
4. [OSHA 29 CFR 1910.1028](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1028), paragraphs (a) and (c), scope and exposure limits. Public US regulation, limits summarised.
5. [40 CFR 60.662](https://www.law.cornell.edu/cfr/text/40/60.662), opening and paragraph (a), vent compliance option. Public US regulation via Cornell LII, regulatory facts only.
6. [Park and Cho (2018), Computer Simulation and Optimization Study on the Pressure-Swing Distillation of 1-propanol-benzene Mixture](https://doi.org/10.5762/KAIS.2018.19.6.88), Journal of the Korea Academia-Industrial cooperation Society 19(6), 88–97. [Freely accessible PDF](https://koreascience.kr/article/JAKO201821142176136.pdf). Simulation facts only, summarised in our own words. No figures or tables copied and no reuse licence assumed.
