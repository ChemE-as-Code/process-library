# n-Propanol/benzene separation by pressure-swing distillation

**Keep the two-column route for a binary equilibrium check.** The predicted minimum-boiling azeotrope gains 16.0 mole percentage points of n-propanol from 1 to 5 bar absolute and 24.1 points from 1 to 10 bar (1). That gives the two columns room to separate the mixture. Even the ideal 5 bar case circulates more than a mole per mole of benzene product. Affordability remains **OPEN**.

[Issue #2034](https://github.com/ChemE-as-Code/process-library/issues/2034) is an unreviewed discovery brief for a reusable operation. Maturity is unassessed. No process ID is reserved. Numbers in parentheses refer to the source register.

## What crosses the boundary

- **Feed** — dry binary 1-propanol and benzene. Use fresh flow F in kmol/h and alcohol mole fraction z. Both, the inlet state and annual throughput are **OPEN**. Zhai et al. (2) associate a water-containing mixture with phenylpropane production. Neither (2) nor (3) establishes a dry industrial takeoff. Obtain a stream assay including water before applying this boundary. Upstream drying and ternary decanting are excluded.
- **Products** — separate liquid bottoms, **ASSUMED** at least 99 mol% n-propanol and at least 99 mol% benzene respectively for comparing routes. Customer grades, particularly allowable residual benzene in the alcohol, and recovery targets are **OPEN**.
- **Inside** — two columns with reflux, condensers and reboilers, intercolumn pumping and pressure letdown, recycle and vent collection. Heat, cooling and power enter as utilities. Send residual vapours and contaminated drains to site treatment and count losses against recovery.

## Pressure and circulation

Inline calculation output (1), **ASSUMED** screening estimates. Columns give absolute pressure, n-propanol mole fraction at equal liquid and vapour composition, and equilibrium temperature.

```text
1 bar  0.2194  349.36 K
5 bar  0.3795  405.33 K
10 bar  0.4601  435.75 K
```

For a feed on the alcohol-rich side of the 1 bar azeotrope, start at 1 bar. Take alcohol from the bottom and pump condensed overhead to 5 bar. That overhead now lies on the benzene-rich side of the new azeotrope. Withdraw benzene as high-pressure bottoms B and return the high-pressure distillate R through a pressure reduction to the first column. Check the mixed feed composition after recycle. For a benzene-rich fresh feed also evaluate feeding the high-pressure column first.

Let L and H be the alcohol mole fractions in the low- and high-pressure distillates and b that in B. An alcohol balance on the second column gives
`(B + R)L = Bb + RH`, hence **R/B = (L − b)/(H − L)**.
At the limiting azeotropes with pure benzene bottoms, this gives about 1.37 at 5 bar and 0.91 at 10 bar. Finite stages move L up and H down, increasing circulation at fixed b. If the overhead compositions meet, the scheme loses its driving force.

**R/F remains OPEN.** It also depends on B/F from the feed and product assays. Obtain measured binary temperature and liquid/vapour compositions bracketing each crossing, check vapour fugacities at pressure and fit a model against those data. Then determine achievable overheads at finite reflux and compare annualised costs at equal recovery. The printed precision only identifies the calculation.

## Route choice

Screen 5 bar first to limit operating pressure. Test 10 bar if lower circulation pays for higher reboiler temperature and pressure-rated equipment. Check whether condensing high-pressure overhead can boil the low-pressure alcohol bottoms across a practical temperature approach. Match duties and allow independent startup heating and trim cooling.

Pressure swing avoids solvent makeup and carryover. If the measured shift shrinks or reflux dominates cost, screen extractive distillation with a low-volatility entrainer that changes relative volatility. Recover the entrainer from the first column bottoms in a second column and recycle it. Compare solvent recovery heat, losses and product contamination against pressure-swing utilities and equipment costs. Solvent identity and ternary selectivity are **OPEN**. The water-dependent schemes in (2, 3) cannot establish either route's binary economics.

## Benzene constraints

For covered US workplaces (4), limit airborne benzene to 1 ppm as an eight-hour average and 5 ppm over 15 minutes. Include closed sampling and assess exposure during maintenance and transfers.

For a US distillation vent subject to (5) using paragraph (a), the less stringent of 98% mass removal or 20 ppmv dry at 3% oxygen applies to total organic compounds excluding methane and ethane. This covers benzene in the organic load. A benzene-specific site cap, applicable rule by facility and construction date, and permit conditions are **OPEN**. Include condenser vents in the control duty.

## Overlap

A search of `coverage.yaml` and `processes/` found no matching binary split. `isopropanol-1` dehydrates the other propanol isomer and `hda-1` produces benzene. The related scopes in #2034 concern propanols (#1223), benzene (#866) and reusable separation records (#823). Cross-reference this split there if accepted. No child issue proposed.

## Source register

1. Caleb Bell, [thermo](https://thermo.readthedocs.io/thermo.unifac.html) 0.6.1 and chemicals 1.5.2, MIT code run locally. Original UNIFAC (Fredenslund, Jones and Prausnitz, 1975, UFSG/UFIP, version 0) with one CH3, two CH2 and one OH versus six ACH groups. [McGarry (1983)](https://doi.org/10.1021/i200021a023) Wagner vapour pressures (`WAGNER_MCGARRY`). Solved both equations `gamma_i Psat_i(T) = P` with SciPy root, ideal vapour and unit Poynting factors. Only computed facts under [ADR 0037](../adr/0037-package-property-values-are-single-facts.md). No coefficients reproduced.
2. [Zhai et al. (2024), 125443](https://doi.org/10.1016/j.seppur.2023.125443), publisher abstract and introduction excerpts, triple-column ternary design and industrial context.
3. [Zhai et al. (2025), 130622](https://doi.org/10.1016/j.seppur.2024.130622), publisher abstract and section excerpts, natural decanting with pressure swing. For (2) and (3) only public excerpts reviewed, full texts unread. Factual summaries only, no reuse licence assumed.
4. [OSHA 29 CFR 1910.1028](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1028), paragraphs (a) and (c), scope and exposure limits. Public US regulation, limits summarised.
5. [40 CFR 60.662](https://www.law.cornell.edu/cfr/text/40/60.662), opening and paragraph (a), vent compliance option. Public US regulation via Cornell LII, regulatory facts only.
