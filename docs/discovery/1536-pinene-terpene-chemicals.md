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

In [1], the stirred liquid batch with a reflux condenser and 5 wt% doubly
acid-treated carbon (DT0_HCl_HNO₃) at 160 °C for 3 h gave reported molar
conversion X = 1.00 and camphene selectivity S = 0.41. Limonene selectivity
was 0.13. Use these rounded batch endpoints only for one pass. Industrial
titania performance and overall yield with recycle are **OPEN**.

Parallel balanced reactions, each on one mole of α-pinene [1]:

- α-Pinene (C₁₀H₁₆) → camphene (C₁₀H₁₆).
- α-Pinene (C₁₀H₁₆) → limonene (C₁₀H₁₆).
- α-Pinene (C₁₀H₁₆) → terpinolene (C₁₀H₁₆).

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
| Other reaction products out | (1 − S − 0.13)/S by mass difference | 1.1220 |
| Feed impurities out | 0.02 × cut | 0.0498 |

Outputs total 2.4888 t before row rounding. The residual includes all
unresolved mass, including any gases. The reported p-cymene (C₁₀H₁₄)
requires a hydrogen balance before assigning individual yields. No sale
credit or isolated yield follows from this calculation.

## Overlap with the library

| Check | Finding |
| --- | --- |
| coverage.yaml | No matching pinene conversion or camphene production entry. |
| chemicals/chemicals.yaml | No α-pinene or camphene entry found. Confirm isomer identities before adding components. |
| processes/ | No library process makes a terpene chemical. Compare vacuum distillation in 2-ethylhexanoic-acid-1 and hydrogenation in 1-naphthol-1 for the pinane variant. Only the operations transfer. |
| Related issues | Flavours and fragrances (#998) and vitamin chemistry (issue number **OPEN**) are potential users of the wider alcohol chain. Tall oil (#810) is adjacent forestry coverage. No camphene demand is assigned to it. Coordinate under #306 and #174. |

## Next deliverable and open items

Prepare a **block flow diagram** after scope review. Show stirred reaction,
solids filtration, proposed light-end removal, camphene fractionation and
heavy residue withdrawal. Test whether a pinene-rich light cut can recycle
without accumulating impurities. Keep a purge and separate spent carbon.

- **OPEN** — pressure, kinetics, catalyst life, regeneration, filtration losses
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
   Open full text reviewed, introduction, experimental method and discussion
   of Fig. 10 (article number, unpaginated HTML). CC BY 4.0. Experimental
   facts only, calculations above are original.
2. [Ullmann’s, Terpenes, DOI 10.1002/14356007.a26_205](https://doi.org/10.1002/14356007.a26_205).
   Original edition, §§2.2, 3.3, 4.2–4.5, pp. 33–35, 37–39.
   Production sections read by issue author. Reviewed via #1536 only.
   Proprietary, qualitative route pointer only.
3. [Ullmann’s, Isoprene, DOI 10.1002/14356007.a14_627](https://doi.org/10.1002/14356007.a14_627).
   Original edition, §6.2, pp. 93–95. Reviewed via the issue author's
   cross-reference only. Proprietary, alternative feed routes only.
