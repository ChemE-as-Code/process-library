# N-Vinyl-2-pyrrolidone (NVP)

Discovery brief for [#1675](https://github.com/ChemE-as-Code/process-library/issues/1675), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved. Calculation maturity and review are unassessed. Acceptance remains with a reviewer.

## Route decision

Use **liquid-phase acetylene vinylation** as the reference for comparison. It has a quantified lactam experiment, an upstream acetylene candidate and no stoichiometric water from the main reaction. The trade-off is a pressurised acetylene system requiring specialist review. The evidence below supports a material estimate only.

Equations are calculated by atom balance. L denotes 2-pyrrolidone (C4H7NO), V denotes NVP (C6H9NO).

- **Vinylation** (EP patent below). L + C2H2 → V. Prepare potassium pyrrolidonate formally by C4H7NO + KOH → C4H6KNO + H2O. Remove both reaction water and moisture introduced with caustic. Salt preparation consumes part of the lactam charge.
- **Acetaldehyde addition** (issue reading of Ullmann). L + CH3CHO → C6H11NO2, N-(1-hydroxyethyl)-2-pyrrolidone with N–CH(OH)–CH3. Gas-phase dehydration gives C6H11NO2 → V + H2O. This avoids acetylene but adds water separation and a potential reverse split to lactam and aldehyde. Comparable yield and aldehyde recovery evidence remain open.
- **Ethanolamine route** (GB patent below). Gamma-butyrolactone + monoethanolamine, C4H6O2 + C2H7NO → C6H11NO2 + H2O, via ring opening and cyclisation. Here the intermediate is N-(2-hydroxyethyl)-2-pyrrolidone with N–CH2–CH2OH. Over alumina, C6H11NO2 → V + H2O. This also avoids acetylene but generates water in both stages and moves the feed boundary upstream of the lactam.

## Coverage and battery limits

The repository coverage index and process manifests show no NVP producer. The issue links and local discovery pages indicate the following overlaps. A complete live issue search remains open.

- `acetylene-1` uses partial oxidation of natural gas and NMP recovery. Check gas purity and delivery pressure before linking.
- `acetaldehyde-1` offers Wacker acetaldehyde for the addition alternative.
- `n-methyl-2-pyrrolidone-1` shares lactone chemistry with the ethanolamine option and offers vacuum dewatering and distillation precedents. Its methylamine gives a different lactam. Its separation parameters cannot establish NVP recovery.
- Delivered L remains an external input pending [#737](https://github.com/ChemE-as-Code/process-library/issues/737).

ASSUMED receiving states are dry liquid L and gaseous acetylene, each treated as pure for arithmetic. Actual moisture, solvent carryover, impurities and delivery conditions are open. Include catalyst preparation and vacuum drying, stirred vinylation with inert dilution, gas disengagement and acetylene return with purge, vacuum fractionation to remove lights, recover V and return L, heavy residue withdrawal, stabiliser dosing and liquid product storage. Include condensate, contaminated vents, spent potassium compounds and organic residues at their treatment interfaces. Exclude feed production, off-site disposal and polymerisation to polyvinylpyrrolidone or copolymers.

Basis is **1 t contained V** in stabilised distillate (ASSUMED accounting basis). Product assay, water and residual L limits, stabiliser identity and dose, storage conditions, annual capacity, operating hours and geography are open.

## Experimental anchor and balance

[EP0408652A4](https://patents.google.com/patent/EP0408652A4/en), Example 4, charges 7.4 g of 85% KOH pellets per 628 g L (calculated active loading 7.4 × 0.85 / 628 = 1.00 wt% relative to L). Drying at 90 °C and 0.1 mmHg for 1 h precedes vinylation. Example 4 refers to Example 1 for 160 °C and acetylene partial pressure reported as 100 psig. Retain the patent's gauge notation pending clarification of absolute and total pressure. After 8 h the reported conversion is 75% and selectivity 90%. Example 2 shows poor performance with direct pellet addition. Example 3 uses nitrogen dilution with a different base. Its performance cannot be inferred from Example 4.

All quantities below are calculated using ASSUMED rounded atomic masses C 12, H 1, N 14 and O 16, giving L, acetylene and V respectively 85, 26 and 111 kg/kmol. This steady repeating-cycle reaction balance excludes initial catalyst inventory, assumes no catalyst turnover loss, and omits circulating inert gas, additive and utility streams. For catalyst make-up, each kmol of salt formed separately releases 18 kg water (calculated). Actual make-up is unknown.

- **Ideal** at complete conversion and selectivity. Product P = 1000 / 111 = 9.00901 kmol. Inputs 85P + 26P = 765.766 + 234.234 = 1000 kg. Carbon in (48 + 24)P = carbon out 72P = 648.649 kg. Nitrogen in and out = 14P = 126.126 kg.
- **Example-based sensitivity**. Interpret batch conversion as per-pass L conversion X and selectivity S as mol V per mol converted L (ASSUMED transfer). ASSUMED complete recovery of V and unchanged L, no gas loss and all nonselective conversion to oligomer equivalents via n V → (C6H9NO)n. This is a closure surrogate with no measured residue composition.
- Converted L F = P / S = 10.01001 kmol. Reactor L = F / X = 13.34668 kmol (1134.468 kg), including recycle F / X − F = 3.33667 kmol (283.617 kg). Fresh L equals F. Overall fresh L conversion is therefore 100% and overall molar yield 90%.
- External mass in = 85F + 26F = 850.851 + 260.260 = 1111.111 kg. Out = 1000 + 111(F − P) = 1000 + 111.111 kg. Carbon in = (48 + 24)F = 720.721 kg, out = 72P + 72(F − P) = 648.649 + 72.072 kg. Nitrogen in = 14F = 140.140 kg, out = 14P + 14(F − P) = 126.126 + 14.014 kg.

For each case, absolute input minus output difference divided by input is zero before rounding for mass, C and N, within 0.1%. The weakest estimates are acetylene consumption and recycle. Lactam-only degradation would reduce gas demand relative to the surrogate, while purge and imperfect recovery increase fresh feed requirements.

## Hazards and evidence needed for simulation

Acetylene can decompose under heat or pressure even without air. Evaluate nitrogen dilution throughout feed, recycle and transients, oxygen ingress, decomposition isolation, relief and acetylide-forming materials against specialist guidance. No safe dilution or operating envelope is established here. Assess caustic exposure and corrosion. Unintended NVP polymerisation could foul hot surfaces and cause runaway. Validate inhibitor distribution through vacuum service, storage compatibility, cooling failure response and maximum hold times. Provide for closed handling and exposure monitoring given rat inhalation findings in the IARC review. Its historical evaluation cannot establish a current workplace limit.

Collect gas solubility, mixing and mass-transfer data, reaction calorimetry, kinetics, catalyst life, water tolerance, actual side products and diluted reactor performance. Check batch time against residence-time requirements. Test an ASSUMED NRTL liquid model with Henry's law for dissolved gas against measured vacuum VLE, possible LLE and gas uptake. Obtain component splits, purge composition, residue disposition, materials compatibility and per-tonne steam, cooling, electricity (including vacuum and compression), nitrogen and any fuel use. No plant energy benchmark is established.

**Single next deliverable** — a block flow diagram for the reference boundary showing catalyst water, gas and lactam loops, purge, residue and stabiliser addition, with unresolved splits labelled. Further design requires review.

## Source record

Open sections read for this brief are listed below. Use independently expressed facts with attribution only. No rights to republish source text, tables or artwork or to practise patent claims are inferred.

- [EP0408652A4, Examples 1–4](https://patents.google.com/patent/EP0408652A4/en) — open patent description read for charges, conditions, dilution and outcomes.
- [GB717799A, abstract and example (1)](https://patents.google.com/patent/GB717799A/en) — open patent abstract read for lactone and ethanolamine chemistry and vapour-phase dehydration.
- [ILO/WHO ICSC 0089, August 2003](https://www.ilo.org/dyn/icsc/showcard.display?p_card_id=0089&p_lang=en) — open chemical dangers section read for acetylene decomposition and metal incompatibilities.
- [IARC Monographs, volume 71 (1999), summary and evaluation](https://www.inchem.org/documents/iarc/vol71/051-vin-2pyrrol.html) — open animal evidence and evaluation read. Rat respiratory and liver tumours were reported. Human carcinogenicity was unclassifiable (Group 3).
- [Ullmann, 2-Pyrrolidone, pub2, §4, pp. 4–5](https://doi.org/10.1002/14356007.a22_457.pub2) — route and storage pointer from the issue author's reading only. Chapter not independently accessed. No numerical inputs or reproduced material.
