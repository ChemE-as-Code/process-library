# EDTA chelating agents

**unreviewed discovery brief, no process ID reserved; calculation maturity and review status not assessed**

[Issue #976](https://github.com/ChemE-as-Code/process-library/issues/976) · P3 · discovery priority pending qualification.

Branch check on 2026-12-29 found no EDTA acid or salt folder in `processes/`, no prior dedicated brief in `docs/discovery/` and no EDTA entry in `coverage.yaml`. The ethyleneamines note mentions #976. No EDTA inventory key was found in `lci/open/`.

## Product and route evidence

Target bulk aqueous tetrasodium EDTA (Na₄EDTA), **39 wt% active** on an anhydrous salt basis, the nominal assay of Laxmi's commercial 40% liquid grade [1]. The supplier describes neutralising EDTA acid. Direct liquor qualification for the same market remains OPEN, particularly for nitrilotriacetate (NTA), colour and chelation capacity. Selling the aqueous salt allows the plant to adjust the reactor liquor concentration directly. Free acid would require acidification and solid separation [2], and disodium crystals would require a different neutralisation and crystallisation finish.

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| One-pot alkaline Strecker reaction of ethylenediamine (EDA), formaldehyde and NaCN in water | Industrial, principal commercial method [2, 3]. Site capacity OPEN | Select for direct aqueous salt production without intermediate isolation. |
| Singer synthesis from EDA, formaldehyde and HCN via solid tetranitrile and NaOH hydrolysis | Commercial [2, 3]. Site capacity OPEN | Defer unless purity warrants intermediate separation and washing. |
| Historical Munz synthesis from EDA and chloroacetic acid with alkali | Former commercial use [3]. Throughput OPEN | Reject because chloride salt must be separated or tolerated. |
| Catalytic dehydrogenation of tetra(hydroxyethyl)ethylenediamine | OPEN. Product proposed in [4] | Reject pending EDTA-specific demonstration. |
| Purchased EDTA acid neutralised with NaOH | Commercial liquid offering [1]. Production rate OPEN | Exclude as a finishing operation that moves EDTA synthesis upstream. |

## Plant boundary

ASSUMED scope based on [2]. Deployment of this exact route and grade together is OPEN.

| Stage | Included operations and streams |
| --- | --- |
| Feed gate | Receive EDA, NaCN, aqueous formaldehyde and water. Account for carrier water against total demand. Feed assays and supplementary caustic demand OPEN. |
| Reaction | Aqueous cyanomethylation and hydrolysis with continuous ammonia removal. NTA can remain in solution [2]. Conversion, impurity split, temperature, residence time and duty OPEN. |
| Recovery | Condense and scrub overheads to aqueous ammonia. Route residual ammonia and potentially HCN-bearing vents to gas treatment. Gas composition, recovery and ammonia disposition OPEN. |
| Solution make-up | Adjust water by evaporation or dilution, assay and transfer on-spec solution to bulk storage. No acid precipitation, crystallisation or drying. |
| Other outlets | Send scrubber purge, surplus condensate and wash wastewater to treatment at the gate. Rates OPEN. No stoichiometric NaCl brine in this route. Chloride liquor would arise with chloroacetate substitution or HCl acidification. |
| Exclusions | Feed manufacture, external waste treatment, packaging, distribution and use. |

## Screening balance

Basis 1,000 kg liquid. ASSUMED complete selective reaction, pure-component equivalents, no losses, excess alkali or impurities. Count NH₃ before absorption, excluding scrubber circulation and dilution water from both sides. This gives theoretical generation only.

Net atom balance from [2], with four cyanomethyl groups hydrolysed per EDA molecule.

```text
C2H8N2 + 4 CH2O + 4 NaCN + 4 H2O → C10H12N2Na4O8 + 4 NH3
```

*calculated* using ASSUMED rounded atomic masses (C 12.011, H 1.008, N 14.007, O 15.999, Na 22.990). Active mass = 1,000 × 0.39 = 390 kg. Extent n = 390 / 380.172 = 1.025851 kmol. Retained water = 1,000 − 390 = 610 kg.

| Component | Calculation (kg per tonne of solution) | In | Out |
| --- | --- | ---: | ---: |
| EDA | n × 60.100 | 61.654 | |
| Formaldehyde | 4n × 30.026 | 123.209 | |
| NaCN | 4n × 49.008 | 201.100 | |
| Total water | 4n × 18.015 + 610 | 683.923 | |
| Product solution | 390 + 610 | | 1,000.000 |
| Ammonia | 4n × 17.031 | | 69.885 |
| Total of displayed terms | | 1,069.886 | 1,069.885 |

*calculated* residual = 1,069.886 − 1,069.885 = **+0.001 kg/t** from rounding.

## Library interfaces

Check EDA separation and purity at `ethyleneamines-1`, NaCN at `sodium-cyanide-1` and formaldehyde at `formaldehyde-1`. The Singer alternative would use `hydrogen-cyanide-1` and caustic from `chlor-alkali-1`. The historical alternative would use `chloroacetic-acid-1` and caustic. Delivered stream compatibility is OPEN.

## Sources

1. [Laxmi Enterprise, EDTA Tetra Sodium 40% Liquid](https://www.laxmi-india.com/products/edta-tetrasodium-40-liquid.html), product description, active content for the 40% grade and packaging paragraph.
2. [IPPC S4.03, Inorganic Chemicals, consultation draft v1.1](https://www.sepa.org.uk/media/61105/ippc-s403-inorganic-chemicals-consultation-draft-v11.pdf#page=123), printed p. 114, §2.1.8.7.1, reaction and recovery through acid finishing, and §2.1.8.7.2, potential releases.
3. [University of Bristol, Industrial Synthesis of EDTA](https://www.chm.bris.ac.uk/motm/edta/synthesis_of_edta.htm), opening paragraph and methods 1–3, including the Singer and Munz reaction schemes.
4. [US 2004/0260120 A1](https://patentimages.storage.googleapis.com/1a/61/d6/3b0ad01e300c68/US20040260120A1.pdf#page=4), paragraph 0035, substrate and product only. Patent operating conditions OPEN.
