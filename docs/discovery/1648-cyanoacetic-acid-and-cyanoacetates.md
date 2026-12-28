# Cyanoacetic acid and cyanoacetates · defined brief for #1648

**Recommendation: model cyanoacetic acid as the reference product, made from sodium chloroacetate
and sodium cyanide, acidified and recovered by solvent extraction. Add ethyl cyanoacetate as a
follow-on esterification block.** This P3 proposal (parents #306 and #174) is unreviewed. It
reserves no process ID and claims no maturity or design approval.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices.
Numbers without either mark are calculated on this page.

**Why the acid and not the ester.** Every ester on this route starts from the acid, and so do the
malonates (#1076). The open sources also give yields for acid recovery and for cyanation, the latter
with cyanide made in place from HCN and NaOH, while the ethyl ester has only a laboratory yield. The
cost of this choice is a harder product: the acid decomposes on heating, so many plants may prefer to
use it as a solution.

## Proposed basis

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t cyanoacetic acid contained in product at the plant gate | proposed |
| Grade | crystalline acid, at least 98 % | ASSUMED; patents report 98–100 % by extraction [1] and 98 % [2] |
| Capacity | 5 kt/a over 8000 h/a, so 625 kg/h | ASSUMED; a student design study used 20 kt/a [3] |
| Geography | European Union, integrated site | ASSUMED |
| Chloroacetic acid | 75 % solution, counted as 100 % acid | grade of `chloroacetic-acid-1` |
| Sodium cyanide | 98 % solid, counted as 100 % | grade of `sodium-cyanide-1` |
| Acid for liberation | hydrochloric acid, 32 % | ASSUMED; leaves one salt, NaCl |

**Two other product states need their own basis.** A concentrated solution of 65–71 % acid is
described as a finished product [4]. Captive use of the dilute solution moves the product boundary to
before the recovery section. Never compare these per tonne of solution.

## Route comparison

| Route | For | Against | Decision |
|---|---|---|---|
| Chloroacetate + NaCN, then acid extraction | purchased solid NaCN, so no HCN feed; acid recovered at about 95 % [1] | no cyanation yield found for purchased NaCN: 96–98 % is ASSUMED, transferred from the HCN/NaOH route [5]; solvent loop; salt brine carries organics and cyanide | **reference** |
| Same front end, evaporation with salt removal | no solvent; steam use is published [4] | hot, salty acid; product is a 65–71 % solution | main alternative; suits captive use |
| Same front end, chromatography on resin [6] | small-scale recovery of 96.6–99.2 % in the examples read | dilute product still needs evaporation | watch only |
| HCN and NaOH fed in place of NaCN [5] | skips solid NaCN; reported cyanation yield 96–98 %, with 1–2 % glycolate at 2–5 % cyanide excess [5] | HCN inventory on site | variant for an HCN site |
| Cyanohydrin as cyanide source [2] | 91–94 % acid yield | ketone by-product to recover | not selected |
| Ester first, then cyanation [7] | fewer steps and less salt | older versions report about 85 % selectivity at 50 % conversion; #1648 names a cyanosuccinate by-product | alternative for an ester-only plant |
| Hydrolysis of a cyanoacetic ester [8] | 96.5 % yield, 97 % purity | needs the ester first | purification option only |
| Acetonitrile and formic acid, nickel catalyst [9] | no cyanide | yields of 34–48 % in the examples read | not mature |

Potassium cyanide works by the same reaction, but we found no reason to pay for potassium in a
salt that becomes waste. Issue #1648 also names routes from propionitrile derivatives,
chloroacetonitrile and acrylonitrile as not practised. We did not assess them.

## Boundary

**Inside:** neutralisation of chloroacetic acid; cyanation; acidification with vent capture; acid
extraction; solvent recovery; crystallisation and drying; brine stripping; cyanide destruction in
vents and water; brine handling to the gate.
**Outside:** chloroacetic acid, sodium cyanide, caustic and hydrochloric acid production; malonate
production; use of the product; final disposal of salt.

**Shared front end with the malonates (#1076).** Neutralisation and cyanation make sodium
cyanoacetate for both product families. Put the hand-over point at the sodium cyanoacetate solution,
before acidification. Give that solution its own inventory and split it by moles of cyanoacetate
delivered (ASSUMED rule). Acid recovery then belongs only to this product and nitrile hydrolysis only
to the malonates.

## Overlap with the library

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no
entry for cyanoacetic acid, its esters or the malonates.

| Library entry | Link | Check |
|---|---|---|
| [chloroacetic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chloroacetic-acid-1) | supplies chloroacetic acid | 6.0 kt/a needed, 20 % of its 30 kt/a. Its by-product 32 % hydrochloric acid (1.386 kg/kg) covers our need: 1.67 t against 1.55 t per t of product. Impurities unchecked |
| [sodium-cyanide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sodium-cyanide-1) | supplies sodium cyanide | 3.3 kt/a needed, 7 % of its 50 kt/a |
| [cyanide-detoxification-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cyanide-detoxification-1) | possible pattern for effluent treatment | not a drop-in: its feed carries 1.7 kg/h HCN and no chloride, ours up to 17 kg/h before vent capture, with salt and organics |
| [malononitrile-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/malononitrile-1) | none today | it starts from acetonitrile and cyanogen chloride. Its brief excludes the cyanoacetamide route, which could have used our product |

None of these four consumes the product. Per #1648, consumers are cyanoacrylate monomers (#1416) and
methylxanthines (#1521). Those issues were not opened for this brief.

## Reactions and balance

```text
Neutralise   ClCH2COOH + NaOH   -> ClCH2COONa + H2O
Cyanate      ClCH2COONa + NaCN  -> NCCH2COONa + NaCl
Liberate     NCCH2COONa + HCl   -> NCCH2COOH + NaCl
Overall      ClCH2COOH + NaOH + NaCN + HCl -> NCCH2COOH + 2 NaCl + H2O
Esterify     NCCH2COOH + C2H5OH -> NCCH2COOC2H5 + H2O       (follow-on)
```

**Side reactions to include:**

- **Loss of chlorine to hydroxide.** Cyanide in water is alkaline, so some chloroacetate becomes
  glycolate: `ClCH2COONa + NaCN + H2O -> HOCH2COONa + NaCl + HCN`. This wastes chloroacetate and
  frees HCN in one step. Excess caustic makes it worse [5].
- **Hydrolysis of the nitrile group.** The product turns into malonic acid, faster with HCl
  present [10]: `NCCH2COOH + 2 H2O + HCl -> CH2(COOH)2 + NH4Cl`.
- **Decarboxylation** of the hot acid: `NCCH2COOH -> CH3CN + CO2`.
- **HCN polymerisation** to dark solids [5].

Basis of the loss case. **The three cyanation figures are transferred, not reported for our route.**
Source [5] gives the 96–98 % yield, the 1–2 % glycolate and the 2–5 % cyanide excess for a continuous
process that makes the NaCN in place from HCN and NaOH, held within 0.5 % of equimolar. Using them for
purchased NaCN is ASSUMED. They may be optimistic: the same patent says that NaCN carrying excess
caustic gives more glycolate and a lower yield.

| Quantity | Value | Status |
|---|---|---|
| Cyanate yield on chloroacetate | 97 % | ASSUMED for purchased NaCN; middle of 96–98 % reported for HCN/NaOH [5] |
| Glycolate | 1.5 % of chloroacetate | ASSUMED for purchased NaCN; middle of 1–2 % reported for HCN/NaOH [5] |
| Chloroacetate left over | 1.5 % | closes the balance, ASSUMED |
| Cyanide excess | 5 % | ASSUMED for purchased NaCN; upper end of 2–5 % reported for HCN/NaOH [5] |
| Acid recovery after acidification | 95 % | [1], extraction and concentration |
| Overall yield on chloroacetic acid | 92.2 % | product of the above; rests on the ASSUMED cyanate yield |

The two patents describe different plants and [5] a different cyanide feed, so the combined 92.2 % is
an estimate. Malonic acid and acetonitrile are set to zero because no rate was found.

Molar masses in g/mol, from abridged standard atomic weights H 1.008, C 12.011, N 14.007, O 15.999,
Na 22.990 and Cl 35.45 [11]: cyanoacetic acid 85.062, chloroacetic acid 94.494, NaCN 49.008,
NaOH 39.997, HCl 36.458, NaCl 58.44, HCN 27.026, glycolic acid 76.051, ethyl cyanoacetate 113.116.

| kg per t cyanoacetic acid | Ideal | With losses |
|---|---|---|
| In: chloroacetic acid | 1110.9 | 1205.5 |
| In: NaOH | 470.2 | 510.3 |
| In: NaCN | 576.1 | 656.5 |
| In: HCl, 100 % | 428.6 | 495.3 |
| **Total in** | **2585.8** | **2867.6** |
| Out: product | 1000.0 | 1000.0 |
| Out: NaCl | 1374.1 | 1528.4 |
| Out: water formed | 211.8 | 226.4 |
| Out: HCN from unused cyanide | 0 | 27.6 |
| Out: glycolic acid | 0 | 14.6 |
| Out: chloroacetic acid | 0 | 18.1 |
| Out: product lost | 0 | 52.6 |
| **Total out** | **2585.8** | **2867.6** |

Water carried with the feeds is not included. By-product acids are counted in the free form, after
liberation with exactly the HCl needed.

| Element balance, loss case | N, kg/t | C, kg/t |
|---|---|---|
| In, chloroacetic acid | – | 306.46 |
| In, NaCN | 187.63 | 160.89 |
| Out, product | 164.67 | 423.61 |
| Out, product lost | 8.67 | 22.30 |
| Out, HCN | 14.30 | 12.26 |
| Out, glycolic acid | – | 4.60 |
| Out, chloroacetic acid | – | 4.60 |
| **Difference** | **0.00** | **0.00** |

Column sums can differ by 0.01 from rounding.

**Follow-on ester.** One tonne of ethyl cyanoacetate needs 752 kg of acid and 407 kg of ethanol and
forms 159 kg of water at full yield. A laboratory procedure reports 77–80 % overall from chloroacetic
acid [12]. A patent reports 87 % for the butyl ester, also on chloroacetic acid [10], with no ethyl
value. Water removal drives the esterification. Mineral acid and heat push the acid toward
malonate esters [10, 12], so diethyl malonate is the impurity to track.

<details>
<summary>Script for the numbers above</summary>

```python
C, H, N, O, Na, Cl = 12.011, 1.008, 14.007, 15.999, 22.990, 35.45  # atomic weights [11]
caa, mca = 3*C + 3*H + N + 2*O, 2*C + 3*H + Cl + 2*O
nacn, naoh, hcl, nacl = Na + C + N, Na + O + H, H + Cl, Na + Cl
hcn, glyc, w = H + C + N, 2*C + 4*H + 3*O, 2*H + O
# y cyanate yield, g glycolate yield, x cyanide excess, r recovery
for y, g, x, r in ((1, 0, 0, 1), (0.97, 0.015, 0.05, 0.95)):
    n = 1000 / caa / (y*r)                 # kmol chloroacetic acid per t
    inp = [n*mca, n*naoh, n*(1+x)*nacn, n*(2+x-y-g)*hcl]
    out = [1000, n*(2+x)*nacl, n*(1-g)*w, n*(1+x-y)*hcn, n*g*glyc,
           n*(1-y-g)*mca, n*y*(1-r)*caa]
    print(inp, sum(inp), out, sum(out))
    print("N", n*(1+x)*N, 1000/caa*N, n*y*(1-r)*N, n*(1+x-y)*N)
    print("C", n*2*C, n*(1+x)*C, 1000/caa*3*C, n*y*(1-r)*3*C,
          n*(1+x-y)*C, n*g*2*C, n*(1-y-g)*2*C)
ester = 5*C + 7*H + N + 2*O
print([1000/ester*m for m in (caa, 2*C + 6*H + O, w)])
```

</details>

## Design drivers

**1. Unused cyanide sets the safety case.** All cyanide not built into the product leaves as HCN
once the liquor is acidified: 27.6 kg/t, or 17 kg/h at our capacity. Of this, 17.2 kg/t comes from
the 5 % excess and 10.3 kg/t from incomplete cyanation, both ASSUMED for purchased NaCN. At
2 % excess the total falls to 17.2 kg/t if the yield holds, which is unproven. Acidification therefore needs closed equipment,
separated acid and cyanide storage, HCN detection and treated vents. The European reference document
for organic fine chemicals gives 1 mg/m³ or 3 g/h as HCN for exhaust gas [13].

**2. Cyanide in water.** Any HCN not stripped stays in the brine. The same document describes sites
that treat cyanide by heat or by peroxide: one reports below 1 mg/l by hydrolysis and below 0.03 mg/l by
peroxide on weaker streams [13]. These are site examples, not limits for our salty stream. Test first whether
treatment works in the presence of glycolate, solvent and chloride.

**3. Salt is the largest output.** The plant makes 1.53 t of NaCl per tonne of product, 7.6 kt/a. It
holds organics and possibly cyanide, so take no by-product credit. Sulfuric acid would give mixed
chloride and sulfate instead.

**4. The product does not tolerate heat.** Patents report decomposition from about 100–105 °C [1] and
advise lower limits when mineral acid is present [8]. Distilling the acid is ruled out in practice.
This is why recovery uses extraction or vacuum evaporation. A mixture of the acid with
furfuryl alcohol has exploded on heating [14]. No calorimetry was found.

**5. The solvent loop sets the energy use.** Methyl isobutyl ketone was needed at about 4.0 kg per kg
of acid [1]. It takes up less water than methyl ethyl ketone, so the extract dries by azeotropic
distillation without extra solvent [1]. Esters extract weakly: single contacts recovered 5–35 % in
one patent [15]. No steam figure was found for the solvent loop.

**Evaporation as the benchmark.** A triple-effect plant is reported at 2.35–2.5 t of steam per tonne
of 65–71 % solution [4], which is 3.4–3.6 t per tonne of contained acid. The extraction route must beat this,
or justify itself by purity.

## Simulation basis and gaps

**Components:** chloroacetic, cyanoacetic, glycolic and malonic acids and their sodium salts; NaCN,
HCN, NaOH, HCl, NaCl, water, methyl isobutyl ketone, acetonitrile, CO2, ethanol, ethyl cyanoacetate,
diethyl malonate.
**Methods:** cyanation by specified yield; extraction by a measured distribution curve; an activity
model for the ketone–water azeotrope; an electrolyte model for HCN over the brine later.

| Missing | Why it matters |
|---|---|
| Cyanation yield, glycolate and cyanide excess with purchased NaCN | loss case uses HCN/NaOH figures [5] |
| Kinetics of cyanation against glycolate formation | cyanide excess and HCN load |
| Distribution of the acid between ketone and NaCl brine | stages and solvent flow |
| Rates of hydrolysis and decarboxylation | temperature limits and two missing by-products |
| Heat of reaction and thermal stability data | relief and cooling design |
| Brine analysis: cyanide, solvent, organics | waste route |
| Steam and power for the reference route | no energy benchmark |
| Merchant specification and typical plant size | grade and capacity are ASSUMED |
| Wastewater limit for the chosen site | release criterion |

**Values we rejected.** The examples in CN106045879A charge less than half the cyanide the reaction needs
and report more product than the feed allows, so its 90 % yield is not used. The design study [3]
charges less cyanide than its stated output needs, if that output is pure acid. We use it only as a
capacity precedent.

## Next deliverable

A block flow diagram with stream table at 625 kg/h that closes C, N, Na, Cl and water, and compares
extraction with evaporation. Use cyanide excess and solvent ratio as the two sensitivities. A
balanced PFD should wait for the distribution data and a brine analysis.

Acceptance by a person is still open. That person should confirm the acid as reference product, the
capacity, the grade, and the hand-over and split with #1076. Project fields and child issues stay
with the maintainers. No 3D work is proposed.

## Source register

Read on 2026-12-27. Facts are restated in our own words. "Part" means the named sections only.
Patents show what was described or claimed, not current plant performance. No reuse licence was found
for their text, so nothing is copied. Several older patents were read as machine-read text with errors,
and the Chinese ones in machine translation.

| No. | Source | Read | Reuse |
|---|---|---|---|
| 1 | [US 2,480,380](https://patents.google.com/patent/US2480380A/en), acid recovery with C6 ketones, Description and claims | full | facts only |
| 2 | [US 4,222,956](https://patents.google.com/patent/US4222956A/en), cyanohydrin route, Description and Examples 1–3 | full | facts only |
| 3 | Zulmansyah and Kurniawan (2018), [plant design study](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/211814), Universitas Gadjah Mada, abstract | part | no licence seen; facts only |
| 4 | [CN 102336685 B](https://patents.google.com/patent/CN102336685B/en), continuous dehydration, Description and three examples | full | facts only |
| 5 | [US 3,375,268](https://patents.google.com/patent/US3375268A/en), continuous cyanation with HCN and NaOH, Description and Examples 1–2 | full | facts only |
| 6 | [CN 105481717 A](https://patents.google.com/patent/CN105481717A/en), chromatographic separation, Examples 1–4 | part | facts only |
| 7 | [US 6,130,347](https://patents.google.com/patent/US6130347A/en), cyanation of chloroacetic esters, Background | part | facts only |
| 8 | [US 3,723,499](https://patents.google.com/patent/US3723499A/en), acid from its esters, Description and example | full | facts only |
| 9 | [CN 104557611 A](https://patents.google.com/patent/CN104557611A/en), acetonitrile route, Description and Examples 1–5 | part | facts only |
| 10 | [US 2,553,065](https://patents.google.com/patent/US2553065A/en), alkyl cyanoacetates, Description and examples | full | facts only |
| 11 | IUPAC Commission on Isotopic Abundances and Atomic Weights, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), entries H, C, N, O, Na and Cl | part | facts only |
| 12 | Inglis (1928), *Org. Synth.* 8, 74, [doi:10.15227/orgsyn.008.0074](https://doi.org/10.15227/orgsyn.008.0074) | full | copyright Organic Syntheses, Inc.; facts only |
| 13 | European Commission, [Reference Document on BAT for the Manufacture of Organic Fine Chemicals](https://aida.ineris.fr/sites/aida/files/documents-bref/ofc_bref_0806.pdf), August 2006, excerpts of Sections 4.3.6.2 and 5.2.3.7. The waste water conclusion in Section 5.2.4.6 was not read in full | part | facts only |
| 14 | NOAA CAMEO Chemicals, [cyanoacetic acid](https://cameochemicals.noaa.gov/chemical/8476), reactivity and fire notes | part | facts only |
| 15 | [CN 101270063 A](https://patents.google.com/patent/CN101270063A/en), extraction with esters, Examples 1–7 | full | facts only |
| – | *Malonic Acid and Derivatives*, Ullmann's Encyclopedia of Industrial Chemistry, [doi:10.1002/14356007.a16_063.pub2](https://doi.org/10.1002/14356007.a16_063.pub2), pub2: Section 4, pp. 163–166; Sections 6 and 7, p. 170. Edition, sections and pages as given in #1648 | not read here | pointer only; no value used |

**Not established:** a current producer, a market volume and an open journal study of this route.
