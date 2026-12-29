# Amines — monoisopropylamine from acetone (#844)

| Existing process (see each process.yaml title) | Coverage |
| --- | --- |
| `methylamines-1` | Methanol to mono-, di- and trimethylamine |
| `ethylamines-1` | Ethanol to mono-, di- and triethylamine |
| `fatty-amines-1` | Dodecylamine via fatty nitrile |
| `ethyleneamines-1` | Monoethanolamine to ethylenediamine, piperazine and higher amines |
| `cyclohexylamine-1` | Hydrogenation of aniline |
| `aniline-1` | Gas-phase reduction of nitrobenzene |
| `dmapa-1` | Dimethylamine and acrylonitrile to dimethylaminopropylamine |
| `morpholine-1` | Diethylene glycol and ammonia to morpholine |
| `xylidines-1` | 2,4-Xylidine from m-xylene |
| `m-phenylenediamine-1` | Reduction of isolated meta-dinitrobenzene |
| `isophorone-diamine-1` | Isophorone route with HCN, ammonia and hydrogen |
| `hexamethylenediamine-1` | Adiponitrile hydrogenation |

The gap is a branched C3 primary amine. Select **monoisopropylamine (MIPA, propan-2-amine)** for herbicide formulation. India's trade authority identifies anhydrous 99.5% material and diluted solutions as commercial forms [G, p. 6]. Target the anhydrous grade at the product condenser. The patent gives a way to recover more MIPA from secondary amine, but does not establish that the condensate meets this assay.

## Route screen

| Feed and chemistry | Demonstrated scale and decision |
| --- | --- |
| Acetone reductive amination | The supplier describes an industrial copper–nickel–clay process at normal pressure and 150–220 °C [I, acetone discussion]. This differs from the Ni/Al₂O₃ bench bed at 0.8 MPa and 110 °C [P, examples 1–2, 212 mm catalyst depth]. I does not establish commercial deployment of P’s two-bed scheme. |
| Isopropanol amination | G names Alkyl Amines Chemicals Limited as applicant (p. 1) and India’s sole MIPA producer (p. 7). It identifies ammonia and isopropyl alcohol as MIPA raw materials (p. 12, para. 35). The same site produces diisopropylamine, and capacity is shared and redacted (p. 20). I describes amination in hydrogen but does not tie those conditions to this producer. |
| Nitrile hydrogenation | No applicable scale. Direct reduction of R–CN gives R–CH₂NH₂, so propionitrile would give the straight-chain isomer. |
| Ammonolysis of 2-chloropropane | Concept only in this screen. No verified MIPA run or plant scale found. Would require a chloride outlet and evidence on competing elimination. |

**Reference choice.** Isopropanol has the stronger evidence of commercial use. For the material balance, retain the acetone route because P reports main-bed selectivities and separately tests conversion of recycled diisopropylamine and isopropanol to MIPA (examples 2 and 4). G gives no corresponding product split or recovery data for the named producer. The acetone case therefore lets us examine the effect of recycle on net feed demand while leaving plant performance unverified.

## Battery limits

Bring in acetone, ammonia and hydrogen at the synthesis section. Include feed heating, compression, both reactors and product recovery [P, description immediately before example 1]. Send aqueous bottoms to treatment. Allow for a gas purge (ASSUMED) and spent catalyst removal. Exclude upstream feed production, waste treatment, dilution and formulation.

```text
acetone + NH3 + H2 -> main bed ----> cooling and phase split -> NH3 recovery -> MIPA column -> condensed MIPA
                                         ^       |                   |              |
                                         |       +-- gas recycle ----+              v
                                         |           to feed compressors         stripper -> aqueous bottoms
                                         |                                          |
                                         +--- auxiliary bed <- DIPA + alcohol + water
                                                ^
                                            NH3 + H2
```

## Reported operation

Locations refer to patent P. Examples are separate experiments. Pressure reference (absolute or gauge) needs confirmation.

| Quantity | Observation | Location |
| --- | --- | --- |
| Catalyst | 16 wt% Ni on alumina | Examples 1–2 |
| Temperature and pressure | 110 °C reaction temperature, bed cooled to 50 °C at exit, 0.8 MPa | Example 2 |
| Feed | 3 mol NH₃ and 3 mol H₂ per mol acetone | Example 2 using example 1 proportions |
| Acetone conversion | Approximately 100% | Example 2 |
| Selectivity and split | MIPA 94%, diisopropylamine (DIPA) 2.4%, isopropanol 3.6%. Triisopropylamine unreported. These selectivities do not establish an amine-only molar split. | Example 2 |
| Gas recovery | Partial condensation at 25–30 °C and 0.8 MPa, followed by ammonia distillation from liquid | Examples 5–6 |
| Liquid recycle | Recover MIPA overhead. Strip DIPA and isopropanol with water for the auxiliary bed. No separate tertiary recycle specified. | Description of columns 13 and 15 |
| Auxiliary conversion | At 150 °C and 0.8 MPa, about 70% of DIPA and over 70% of isopropanol reportedly convert to MIPA | Example 4 |

## Net mass check

Basis of 1,000 kg **contained MIPA** at steady state. ASSUMED complete eventual recovery of carbon as MIPA through repeated recycle, perfect gas recovery, no purge loss or net co-product withdrawal. This gives a theoretical minimum feed requirement. Reactor excesses circulate internally. The 99.5% grade's impurities are outside this component balance.

`C3H6O + NH3 + H2 -> C3H9N + H2O`

Using formula masses in kg/kmol (C 12.011, H 1.008, O 15.999, N 14.007), multiply each by 1,000 / 59.112 kmol.

| Stream | Formula mass | In (kg) | Out (kg) |
| --- | ---: | ---: | ---: |
| Acetone | 58.080 | 982.54 | |
| Ammonia | 17.031 | 288.11 | |
| Hydrogen | 2.016 | 34.10 | |
| MIPA | 59.112 | | 1,000.00 |
| Water | 18.015 | | 304.76 |

Residual (in minus out) is −0.01 kg/t after rounding and zero before rounding.

The ideal minimum rounds to **983 kg acetone and 288 kg ammonia per tonne of MIPA**. P claims about 1 t acetone per tonne of MIPA (description before example 1), roughly 17 kg above the minimum. I reports 1,390 kg acetone and 450 kg ammonia per tonne with DIPA co-formed (acetone discussion). On a MIPA-only basis these figures would exceed the minimum by 407 kg acetone and 162 kg ammonia, with acetone consumption about 390 kg above P’s claim. I leaves the product basis and co-product allocation unclear, so these differences cannot be assigned to losses alone.

## Open questions

- What tonne of product does I use, and how much of the consumption gap with P and the ideal balance reflects DIPA co-production versus feed losses in purges or separation? Obtain fresh-feed and outlet measurements on a common contained-MIPA basis.

- Can a plant operator verify throughput, catalyst life, purge composition and hydrogen makeup for the two-bed scheme?
- Confirm the selectivity basis and measure tertiary amine accumulation. If DIPA or triisopropylamine is isolated for sale, what recoveries, grades and allocation between those co-products and MIPA can be supported?
- Obtain amine–alcohol–water phase data, column duties and a product analysis including water and residual ammonia before claiming grade recovery.

## Source register

Public access only. No open reuse licence assumed for any source. Only factual observations are used here. The diagram and balance are original.

- **G** — [Directorate General of Trade Remedies, India, MIPA final findings](https://www.dgtr.gov.in/sites/default/files/2026-02/FF_MIPA_English%20NCV%20Signed.pdf#page=6), government trade report, product scope, producer, raw materials and shared capacity.
- **I** — [Wuxi Weiheng Chemical, Synthetic Methods and Use of Isopropylamine](https://www.whamine.com/synthetic-methods-and-use-of-isopropylamine.html), supplier blog, industrial route descriptions and consumption figures of uncertain basis.
- **P** — [CN1130621A, Process for producing isopropyl amine](https://patents.google.com/patent/CN1130621A/en), published patent, English machine translation. Check the original before design, particularly the alcohol labels in the translation.
