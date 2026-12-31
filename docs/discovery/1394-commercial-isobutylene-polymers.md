# Commercial isobutylene polymers — bromobutyl rubber

[Issue #1394](https://github.com/ChemE-as-Code/process-library/issues/1394) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · Unreviewed discovery brief.** Discovery priority pending. No process ID reserved.
Calculation maturity and validation unassessed. Deployment of the exact route is **OPEN**.

## Product selection

The [Kirk-Othmer chapter by McDonald, Shaffer and Tsou](https://doi.org/10.1002/0471238961.0221202511180519.a01.pub3)
(15 September 2016, pub3) includes halobutyl among several copolymer families in its
public abstract. The full manufacturing sections and their edition-specific details remain
**OPEN**. No design values come from the chapter.

Select **bromobutyl rubber (BIIR)**, the brominated isobutylene–isoprene copolymer.
This adds a conversion step beyond [regular butyl rubber](1110-butyl-rubber.md).
[Liquid polybutene](1215-polybutenes.md) lacks the specified isoprene component.
Chlorobutyl, other comonomers and further conversion to ionomers are outside this case.

Use **one metric tonne of dry, stabilised, uncured rubber in bales** at the factory gate,
excluding wrapping, as the **ASSUMED** reporting basis. A commercial comparator is
X_Butyl BB 2030. [ARLANXEO’s butyl rubber brochure](https://www.arlanxeo.com/medias/ARLANXEO-Product-Brochure-Butadiene-and-Butyl-Rubber-026.pdf?context=bWFzdGVyfGRvY3VtZW50c3wyMzM2ODExfGFwcGxpY2F0aW9uL3BkZnxhR1F4TDJneU9DODVNVEF4TURrM05qTXhOemMwTDBGU1RFRk9XRVZQWDFCeWIyUjFZM1FnUW5KdlkyaDFjbVZmUW5WMFlXUnBaVzVsSUdGdVpDQkNkWFI1YkNCU2RXSmlaWEpmTWpBeU5pNXdaR1l8OWU0NjlkYTk5NzZiYmEyNmE1ZjEwMjJjZDhjZmY5YTFkZjA3NGI4YjI2NmNhYjU2OTgzZDU3OTVlODM5NWQ0Ng#page=15)
(halogenated grades, BB 2030 entry) reports Mooney viscosity 32 by ML (1+8) at
125 °C and a halogenation figure of 1.80 wt%. These are grade identifiers.
Acceptance tolerances and the analytical basis for bound bromine are **OPEN**.
The producer lists Canada and Singapore and describes continuous halogenation.
This supports commercial availability but leaves site-specific solvent recovery,
reagent consumption and waste treatment unverified.

## Gate-to-gate route

Start with purchased regular butyl rubber. The [background of US9273154B2](https://patents.google.com/patent/US9273154B2/en)
describes removing monomers and methyl chloride before dissolving rubber in hexane.
Place that removal upstream. Purchasing dry rubber is an **ASSUMED** split that lets
the conversion be assessed separately. Required precursor unsaturation, viscosity and
residual monomer limits are **OPEN**. Do not assume the grade in #1110 qualifies.

1. Dissolve the rubber in hexane to form a pumpable polymer solution (cement).
   Contact it continuously with molecular bromine to modify sites associated with the
   isoprene units. Hydrogen bromide forms alongside the brominated polymer.
2. Neutralise with aqueous sodium hydroxide, separate the aqueous phase and wash
   the cement. For this **ASSUMED** conventional case, send bromide to treatment
   without oxidising it back to bromine.
3. Steam-strip hexane, recover rubber crumb, dewater, dry and bale. Include stabiliser
   addition before shipment. The [recovery discussion in US20250154291A1](https://patents.google.com/patent/US20250154291A1/en)
   (polymer stream 324 and flash drum 402) describes caustic treatment, washing and
   stripping. Its peroxide regeneration scheme is outside this boundary.

## Stream accounting

The following dispositions are **ASSUMED** pending a plant balance.

| Crossing | Streams and disposition |
|---|---|
| Purchased materials | Regular butyl rubber, bromine, makeup hexane, sodium hydroxide, antioxidant and crumb dispersion aids |
| Utilities | Wash and process water, steam, electricity and cooling service |
| Internal recovery | Condense stripped solvent, separate water and return usable hexane to dissolution. Count only makeup as fresh solvent. |
| Saleable output | Finished BIIR including retained additives. No co-product credit. |
| Aqueous waste | Neutralisation liquor containing sodium bromide, wash water and contaminated water from stripping and dewatering to wastewater treatment |
| Other losses | Solvent purge and rejected crumb to waste management, vents and dryer exhaust to emissions control. Residual releases are OPEN. |

For a screening check, ideal substitution gives one mole of HBr per mole of
molecular bromine (Br₂) consumed. Neutralising that HBr gives one mole of NaBr.
Thus even ideal operation without regeneration sends half the incoming bromine atoms
to salt. This calculated split excludes side reactions and excess reagent.
A measured balance needs separate assays for polymer-bound bromine, inorganic bromide
and residual reagent. Counting the neutralised HBr again as a saleable acid would
double-count bromine.

Keep monomer production, polymerisation, packaging, compounding and tyre manufacture
outside the gate. Before promotion, obtain a matched precursor and product analysis,
bromine utilisation, solvent losses, water and salt loads, drying duty and evidence
of the selected sequence at a named plant. Capacity, yield and utility intensities
remain **OPEN**.
