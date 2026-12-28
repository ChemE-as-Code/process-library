# Terpene chemicals from pinenes — camphene

For [issue #1536](https://github.com/ChemE-as-Code/process-library/issues/1536),
select **purchased α-pinene cut to recovered camphene**. A single isomerisation
step has an industrial precedent with acidic titania and a separate open
laboratory benchmark with modified activated carbon [1]. The latter gives
conversion and selectivity together, so we can quantify the separation load
before choosing a commercial catalyst. This proposal awaits review.

## Boundary and basis

| Item | Decision or gap |
| --- | --- |
| Functional unit | **Choice** — 1 t of contained camphene at the product gate, excluding impurities from the denominator. |
| Purchased feed | **ASSUMED** — liquid cut with 98 mass % α-pinene and 2% inert remainder for arithmetic, inspired by the reagent assay in [1]. **OPEN** — supplier assay, β-pinene, water, oxygenates, delivery temperature and pressure. |
| Product | **Choice** — liquid camphene fraction at heated storage inlet for subsequent camphor or isobornyl ester manufacture. **OPEN** — buyer purity, allowable isomers, freezing range, transfer conditions and recovery. |
| Scale and location | **OPEN** — annual capacity, operating hours, batch schedule, site, geography and energy mix. |
| Inside | **Choice** — receipt, reaction, catalyst removal, fractionation, product transfer and collection of residues and vents at the treatment interface. |
| Outside | **Choice** — natural terpene isolation (#1254), turpentine fractionation (#1264), catalyst manufacture, off-site treatment and downstream synthesis. |

## Route comparison

| Feed and route | Reason to retain separately |
| --- | --- |
| α-Pinene to camphene [1, 2] | Reference. Compare industrial acidic TiO₂ (150–170 °C per [1]) with the carbon experiment below. Terpinolene is a competing product here. Targeting it would change the separation objective. |
| β-Pinene pyrolysis to myrcene [2] | Requires high-temperature heat and quench. Continuing through hydrochlorination and saponification to geraniol, nerol and linalool adds chloride waste and alcohol fractionation. |
| α-Pinene hydrogenation to pinane, air oxidation to 2-pinane hydroperoxide, reduction to 2-pinanol and pyrolysis to linalool [2] | Adds hydrogen supply, oxidation heat removal and peroxide handling. Selling the initiator would move the product gate ahead of reduction. |
| Isoprene (#1057) [3] | Prenyl chloride and telomerisation routes to fragrance alcohols use a different feed. Keep proposed isoprene oligomerisation to myrcene separate from demonstrated pinene conversion. |

## Calculated reactor benchmark

The stirred batch in [1] used 2 g of α-pinene reagent in a 10 cm³ glass
reactor with a reflux condenser. The run with 5 wt% doubly
acid-treated carbon (DT0_HCl_HNO₃) at 160 °C for 3 h gave reported molar
conversion X = 1.00 and camphene selectivity S = 0.41. The table below uses
the selectivities reported in the discussion of Fig. 10 [1]. Use these rounded batch endpoints only for one pass. Industrial
titania performance and overall yield with recycle are **OPEN**.

For this carbon catalyst, α-pinene consumption followed first-order kinetics
with k = 0.47, 1.22 and 2.74 h⁻¹ at 145, 160 and 175 °C, respectively.
The global activation energy was 91.5 kJ/mol [1, kinetic section and Table 7].

Net reactions per mole of α-pinene [1]

- α-Pinene (C₁₀H₁₆) → camphene (C₁₀H₁₆).
- α-Pinene (C₁₀H₁₆) → limonene (C₁₀H₁₆).
- α-Pinene (C₁₀H₁₆) → α-terpinene (C₁₀H₁₆).
- α-Pinene (C₁₀H₁₆) → γ-terpinene (C₁₀H₁₆).
- α-Pinene (C₁₀H₁₆) → terpinolene (C₁₀H₁₆).
- α-Pinene (C₁₀H₁₆) → p-cymene (C₁₀H₁₄) + H₂.
- α-Pinene (C₁₀H₁₆) → tricyclene (C₁₀H₁₆), reported in the temperature
  study [1] without a separate allocation in this balance.

**ASSUMED** complete camphene recovery and no recycle for this screening
calculation. Equal molar masses give α-pinene charge = 1/(XS) = 2.4390 t.
For actual recovery R, divide all charges by R. Catalyst is outside this
organic feed balance.

| Stream | Calculation | t per t contained camphene |
| --- | --- | ---: |
| Purchased cut in | 1/(0.98 XS) | 2.4888 |
| Camphene out | Basis | 1.0000 |
| Limonene out | 0.13/S | 0.3171 |
| Unreacted α-pinene out | (1 − X)/(XS) | 0.0000 |
| α-Terpinene out | 0.13/S | 0.3171 |
| γ-Terpinene out | 0.06/S | 0.1463 |
| Terpinolene out | 0.11/S | 0.2683 |
| p-Cymene out | (0.05/S) × 134.222/136.238 | 0.1201 |
| H₂ out if released as gas | (0.05/S) × 2.016/136.238 | 0.0018 |
| Unresolved products out | (1 − 0.89)/S | 0.2683 |
| Feed impurities out | 0.02 × cut | 0.0498 |

Outputs total 2.4888 t before row rounding. The named products account for
89 mol% of converted α-pinene, leaving 11 mol% as α-pinene equivalents.
The p-cymene and H₂ rows use molar masses in g/mol. Hydrogen fate is
**OPEN**. If hydrogen transfers to other products, its mass belongs in
those products. No sale
credit or isolated yield follows from this calculation.

## Overlap with the library

| Check | Finding |
| --- | --- |
| coverage.yaml | No matching pinene conversion or camphene production entry. |
| chemicals/chemicals.yaml | No α-pinene or camphene entry found. Confirm isomer identities before adding components. |
| processes/ | No library process makes a terpene chemical. Compare vacuum distillation in 2-ethylhexanoic-acid-1 and hydrogenation in 1-naphthol-1 for the pinane variant. Only the operations transfer. |
| Related issues | Flavours and fragrances (#998) and vitamin E (#1504) could use the linalool variant. The source of the isophytol side chain remains open in #1504. Neither issue establishes camphene demand. Tall oil (#810) is adjacent forestry coverage. No camphene demand is assigned to it. Coordinate under #306 and #174. |

## Next deliverable and open items

Prepare a **block flow diagram** after scope review. Show stirred reaction,
solids filtration, proposed light-end removal, camphene fractionation and
heavy residue withdrawal. Test whether a pinene-rich light cut can recycle
without accumulating impurities. Keep a purge and separate spent carbon.

- **OPEN** — pressure, titania kinetics, by-product kinetics,
  catalyst life, regeneration, filtration losses
  and a comparable titania trial. Obtain a full effluent assay and isolated
  product benchmark before closing a flowsheet.
- **OPEN** — screen Peng–Robinson against measured pinene/camphene and
  camphene/limonene VLE. Check solid formation and any water phase with
  measured melting and LLE data. No validated property set selected.
- **OPEN** — quantify steam or hot oil, fuel, condenser cooling and power
  per tonne after fixing reflux and recovery. Review metallurgy, flammable
  vents, plugged transfer lines and peroxide handling, including decomposition
  and relief assessment before considering the hydroperoxide variant.

## Source register

1. [Materials 14(24), 7811 (2021), DOI 10.3390/ma14247811](https://doi.org/10.3390/ma14247811).
   Open full text reviewed, introduction, experimental method, discussion
   of Fig. 10, temperature study and kinetics including Table 7 (article number, unpaginated HTML). CC BY 4.0. Experimental
   facts only, calculations above are original.
2. [Ullmann’s, Terpenes, DOI 10.1002/14356007.a26_205](https://doi.org/10.1002/14356007.a26_205).
   Original edition, §§2.2, 3.3, 4.2–4.5, pp. 33–35, 37–39.
   Production sections read by issue author. Reviewed via #1536 only.
   Proprietary, qualitative route pointer only.
3. [Ullmann’s, Isoprene, DOI 10.1002/14356007.a14_627](https://doi.org/10.1002/14356007.a14_627).
   Original edition, §6.2, pp. 93–95. Reviewed via the issue author's
   cross-reference only. Proprietary, alternative feed routes only.
