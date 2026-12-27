# 4-Hydroxybenzoic acid by Kolbe-Schmitt carboxylation of potassium phenolate: design brief

Issue [#1597](https://github.com/ChemE-as-Code/process-library/issues/1597), written 2026-12-27.
This is a **design brief only**: no flowsheet, no `plant.yaml`, no LCI dataset, no coverage tier
and no accepted plant design. A person has not reviewed it.

How to read the numbers: `[S1]` points to the source table in section 2. **Calculated** means
arithmetic of this brief, printed by `scripts/stoichiometry.py` (ADR 0069; the numbers quoted
below are its output). **ASSUMED** means an estimate of this brief for a person to confirm.
**Open** means that no source was found and nothing was invented. Percentages are by mass unless
a molar basis is stated; "per t" means per tonne of isolated 4-hydroxybenzoic acid (HBA) on a
100 % basis.

**Result.** The reference route carboxylates dry potassium phenolate with carbon dioxide at 200
to 230 °C and 3 to 6 bar(g), takes the melt up in water, acidifies with hydrochloric acid,
crystallises the acid and extracts the phenol from the mother liquor. Three facts decide the design, and all three differ
from [salicylic-acid-1](../salicylic-acid-1/DESIGN.md): **about 1.7 mol of phenolate are charged
per mol of acid isolated**, so only 55 to 59 % of the phenolate charged leaves as product
[calculated from S2 and S3], because the dipotassium salt takes a second potassium from another
phenolate and gives its ring back as phenol — the phenolate itself reacts almost completely (at
least 90 to 96 % by the potassium balance of the weights of those two examples, 92 to 98 % once
the acid that stays dissolved and the salicylic acid of D-005 are counted as reacted too), and
the "65 % conversion" the patents state counts that released phenol as unconverted phenolate
(D-004); **the potassium leaves the plant as a chloride brine**
of about 913 kg per t [calculated], which only an electrolysis can turn back into caustic potash
[S5]; and the para/ortho split is set by temperature, not by a catalyst [S1, S3, S6].

## 1. Scope and overlap

| Place | What it holds | Consequence here |
|---|---|---|
| `coverage.yaml` | No entry for 4-hydroxybenzoic acid or any paraben | A new, unranked entry is added with this folder |
| `chemicals/chemicals.yaml` | No HBA and no paraben slug | `4-hydroxybenzoic-acid`, the five esters (`methylparaben`, `ethylparaben`, `propylparaben`, `butylparaben`, `benzylparaben`) and `potassium-sulfate` are added, identifiers from [S12]. Only the acid is named by a flow; the esters and the sulfate belong to the variants of D-006 and D-008 |
| [salicylic-acid-1](../salicylic-acid-1/) | The **sodium** Kolbe-Schmitt counterpart: phenol neutralised with caustic soda, dried in a kneader-reactor, CO2 dosed at 463 K, acidified with sulfuric acid, two crops, phenol recovered | The nearest process. What differs: section 3 |
| [potassium-hydroxide-1](../potassium-hydroxide-1/) | Caustic potash 50 wt% by membrane electrolysis of KCl, a brief as well | The alkali supplier, and the only library route that could close the potassium loop (D-006) |
| [acetone-1](../acetone-1/) | Phenol and acetone by the cumene route, 200 kt/a phenol | The phenol supplier. Issue #1142 (phenol) has no folder of its own; `cumene-1` is upstream of acetone-1 |
| [carbon-capture-1](../carbon-capture-1/), [hydrogen-chloride-1](../hydrogen-chloride-1/), [sulfuric-acid-1](../sulfuric-acid-1/) | Dense-phase CO2, 33 wt% hydrochloric acid, 98.5 wt% sulfuric acid | Candidate suppliers of the reactant gas and the acid |

Named as related by #1597 and **not opened** (this run had no GitHub access): #306, #174, #1037,
#1142, #1575, #1512, #507, #1496. Check them before any child issue is created. The downstream
feed gap that motivates the entry is the liquid-crystalline polyester of **#1512**: both patent
families name HBA as the monomer of high-strength, heat-resistant liquid-crystalline polyesters
[S1, S6], and the library has no LCP process.

**Inside the brief:** phenol neutralisation, phenolate drying, carboxylation with the gas loop
that condenses the phenol of the reaction, dissolution, acidification, crystallisation,
filtration and drying of crystalline HBA, recovery of the phenol from the acidified mother
liquor, and the brine leaving the plant.

**Outside:** phenol, caustic potash, CO2 and acid production; the electrolysis that would
regenerate potassium from the brine (D-006); the esterification to the parabens, which is
described as a variant in D-008 but not designed; polymerisation to LCP; decolourisation to the
food grade beyond the note in D-007.

## 2. Sources

Facts are restated in our own words; nothing is copied. All sources were read on 2026-12-27.
Citing a patent implies no freedom to operate. Patent examples are laboratory or pilot results,
not plant performance.

| id | source | read | used for |
|---|---|---|---|
| S1 | [US 5,124,477 A](https://patents.google.com/patent/US5124477A/en) (Nakamura et al., Mitsubishi Gas Chemical / Mitsui, 1992) | background and reaction sections in full, the examples in part | state of the industrial route, the about 50 % yield of the plain solid-gas reaction, the 230 °C lower limit and why, the CO2 pressure window, 4-hydroxyisophthalic acid as the over-carboxylation by-product, the LCP and paraben end uses |
| S2 | [US 3,435,068 A](https://patents.google.com/patent/US3435068A/en) (Gehring and Sailer, Inventa, 1969) | in full | **the reference case**: 800 kg of briquetted phenolate in a 1000 L vessel, 197-203 °C, 3.5 to 5 bar(g) in stages, 3 h, 208 kg of phenol condensed, 494 kg of acid, free of salicylic acid; and the account of the older autoclave practice (60 h for a 4200 kg charge) |
| S3 | [US 3,187,037 A](https://patents.google.com/patent/US3187037A/en) (Giesen and Berther, Inventa, 1965) | in full | the stirred autoclave with a circulating inert gas: 6325 kg of phenolate at 200-210 °C and 6 atm, 6 h, 1575 kg of phenol, 3650 kg of acid; conversion 65-70 % and yield above 85 % as the process range, both in the patent's own convention (D-004) |
| S4 | [US 3,816,521 A](https://patents.google.com/patent/US3816521A/en) (Ueno and Miyazaki, Ueno Pharmaceutical, 1974) | description in full, Examples 1-12 | the suspension variant in kerosene or light oil, the role of added phenol, **Example 5's measured reactor outlet** (dipotassium and monopotassium salt, phenol, unreacted phenolate), the water wash, toluene extraction of phenol and caustic-potash neutralisation with 98.5 % phenol recovery, and the flash dehydration of the phenolate |
| S5 | [US 4,814,495 A](https://patents.google.com/patent/US4814495A/en) (Shin-Etsu, 1989) | background, process description and Examples 1-3 with Comparative Example 1 | the work-up as practised: phenolate from 50 % KOH, water and phenol distilled off, water take-up, solvent extraction of phenol, acidification with hydrochloric acid, the **mother-liquor analysis**, and the potassium problem (KCl recovery and electrolysis) |
| S6 | [US 4,814,498 A](https://patents.google.com/patent/US4814498A/en) (Rhone-Poulenc, 1989) | in full | the acidification as it is usually done (large acid excess, washes, recrystallisation) and its residual potassium sulfate, salicylic acid and 4-hydroxyisophthalic acid; the ether-assisted alternative and its crystallisation profile |
| S7 | [US 1,937,477 A](https://patents.google.com/patent/US1937477A/en) (Mills and Allen, Dow, 1933) | in full | the isomerisation route: dipotassium salicylate dehydrated below 240 °C in vacuum, rearranged at 240-280 °C under CO2 or nitrogen, 96 % and 95.5 % of theory in its two examples, and its potassium-recovery trick |
| S8 | [US 3,360,553 A](https://patents.google.com/patent/US3360553A/en) (Wakasa et al., Asahi Kasei, 1967) | in full | the p-cresol route: molten cresol above 230 °C in excess caustic alkali with 1 % cupric oxide and oxygen, 70 % conversion and 78 % yield against 31.6 % and 51 % without copper; alkali 2 to 10 times the cresol by mass |
| S9 | [US 2,749,362 A](https://patents.google.com/patent/US2749362A/en) (Berni, Heyden, 1956) | in full | decolourisation of the carboxylator liquor: pH 5.8, zinc dust, bisulfite and carbon, then precipitation at pH 3.4, with the APHA colour before and after, on a 20 000 lb liquor batch |
| S10 | [OECD SIDS initial assessment report, 4-hydroxybenzoic acid, 9th SIAM (1999)](https://hpvchemicals.oecd.org/ui/handler.axd?id=D8B1CCDF-DFA2-4B6E-A6F6-1B1EF7EF9F9F), UNEP Publications | identity, production and physical-chemical sections | melting point 216.2 °C, water solubility 6 g/L at 25 °C, log Pow 1.37, pK1 4.582 and pK2 9.23, readily biodegradable, 10 000 t/a from one company in Japan in 1995 with 142 t to a waste-water plant |
| S11 | [Regulation (EU) No 231/2012](https://www.legislation.gov.uk/eur/2012/231/annex/division/58/adopted), Annex, entries E 218 and E 214, as adopted | both entries in full | the ester specifications: assay, melting range, loss on drying, sulphated ash and the combined p-hydroxybenzoic and salicylic acid limit |
| S12 | [PubChem](https://pubchem.ncbi.nlm.nih.gov/) (PUG REST and PUG View, CIDs 135, 7456, 8434, 7175, 7184, 7180, 24507, 4873) and [ChEBI via EBI OLS](https://www.ebi.ac.uk/ols4/) | identifier records | CAS, formula, InChIKey and ChEBI id of HBA, the five esters and potassium sulfate; the solubilities of potassium sulfate (12 g per 100 mL at 25 °C, ILO-WHO ICSC) and of potassium chloride (35.5 g per 100 g of water at 25 °C, HSDB quoting the CRC Handbook) |
| S13 | This library: [salicylic-acid-1](../salicylic-acid-1/DESIGN.md), [potassium-hydroxide-1](../potassium-hydroxide-1/DESIGN.md), [acetone-1](../acetone-1/), [hydrogen-chloride-1](../hydrogen-chloride-1/) | their manifests and decisions | overlap, the phenolate drying and acidification pattern, the alkali and acid grades |
| - | [Hydroxycarboxylic Acids, Aromatic](https://doi.org/10.1002/14356007.a13_519.pub2), Ullmann's, pub2 | **not read here**; #1597 records a reading of chapter 3 and section 4.1.2 | route identification only. Nothing is taken from it: no text, table, figure or value |

Checked and found to give nothing usable: market-research pages on world HBA capacity (no
method, no accessible primary figure) — the only production figure in this brief is S10's.

## 3. What differs from salicylic-acid-1

| | salicylic-acid-1 (sodium) | this brief (potassium) |
|---|---|---|
| Alkali | Caustic soda 50 wt% | Caustic potash 50 wt% [S5], from potassium-hydroxide-1 |
| Isomer | Ortho (salicylic) | **Para**: the alkali metal decides, potassium giving the para acid whichever of the Kolbe or Kolbe-Schmitt variants is run [S1] |
| Temperature | 463 K, one stage | 470 to 505 K. Below about 200 °C salicylic acid forms increasingly, above it decomposition sets in [S2]; S1 puts the window of its own improved variant at 230 to 450 °C |
| Conversion per pass | 89 % of the phenoxide | **at least 90 to 96 % of the phenolate** [calculated from the potassium balance of the weights of S2 and S3; 92 to 98 % on the balance of D-005, which also counts the dissolved acid and the salicylic acid as reacted]. The "65 % conversion" both patents state is their own convention: it counts the phenol the reaction itself releases as phenolate that did not react (D-004) |
| Yield | 88 % of salicylate on phenol charged | **55 to 59 % of the phenolate charged is isolated as acid** [S2, S3], because the dipotassium salt consumes two phenolate per ring carboxylated; the patents express the same examples as 85 to 93 % "on converted phenolate". About 50 % for the plain solid-gas reaction in general practice [S1] |
| Phenol handling | Stripped under vacuum, recovered from the liquors | Carried out continuously by a hot CO2/inert gas loop and condensed [S2, S3], plus extraction of the acidified mother liquor, where the unreacted phenolate ends up as phenol [S4, S5] (D-007) |
| Acid | Sulfuric, sodium sulfate liquor | **Hydrochloric** preferred [S5], chloride brine, so that the potassium can be electrolysed back (D-006) |
| Reactor | Kneader-reactor on the dry powder | Granular or briquetted fixed bed in a gas loop [S2], stirred autoclave [S3], or a stirred suspension in light oil [S4] (D-002) |

The phenolate neutralisation and drying, the dissolution, the acidification and the crystal
work-up are close enough to reuse salicylic-acid-1's block structure; the isomer split, the
unconverted-phenol loop and the potassium purge are new.

## 4. Decisions

### D-001 Product, grade and basis

Crystalline HBA, dried. **Screening grade ASSUMED at 99.5 wt%**, the purity S5 reports for its
comparative (plain Kolbe-Schmitt) example after decolourisation and acidification; S10 records
99.7 % for the substance it assessed. Residual potassium salt, salicylic acid and
4-hydroxyisophthalic acid are the impurities that matter [S6]. Colour is a specification in
itself for the ester and pharmaceutical trade [S9]; no numerical limit is adopted here.

Capacity, operating hours, site and geography are **open**. For sizing arithmetic only, the
brief uses **10 kt/a at 8000 h/a (1250 kg/h), ASSUMED** — the order of magnitude of the single
Japanese producer in S10 (10 000 t/a in 1995), which is the only open production figure read.
At S2's charge of 494 kg of acid per batch per m3 of reactor and an ASSUMED 8 h cycle, that rate
needs about **20 m3** of carboxylation volume and 2024 kg/h of phenolate [calculated]; a real
train would be several vessels. This is a scale check, not a design.

### D-002 Route and reactor

**Selected: Kolbe-Schmitt carboxylation of dry potassium phenolate in a gas loop, batch, no
solvent** [S2]. Reason: S2 is the one open source read that gives a whole charge with every
quantity (phenolate charged, phenol condensed, acid isolated, pressure staging, times and the
cool-down), it needs no solvent inventory and no stirrer in a hot alkali melt, and its product is
reported free of salicylic acid. S3 is the same chemistry in a stirred autoclave and is used as
the sensitivity case (D-005).

Rejected, with the reason:

- **Suspension in kerosene or light oil** [S4]: the best open numbers of any route (yields of 70
  to 75 % on the phenolate charged with added phenol, which is above the 2:1 limit of the plain
  reaction because the added phenol takes the second potassium, reaction complete in 10 to 30 min, measured continuous
  operation and 98.5 % phenol recovery in its Example 5), but it adds a hydrocarbon medium to
  recover and a toluene extraction, and its medium losses of 1.3 to 1.6 % per pass become a
  solvent consumption no open source quantifies at plant scale. A strong candidate for a later
  entry; it would change the whole separation train, not a block.
- **Substituted-phenolate variants** [S1]: para-hydroxybenzoic acid in 60 to 90 % yield with a
  potassium cresolate or xylenolate present as the potassium donor. It needs a second phenol in
  the loop and its own recovery, and the examples are gram-scale.
- **Mixed tar- or cresylic-acid feed** [S1]: cheap, but it makes the feed specification and the
  by-product slate a research question.
- **Thermal isomerisation of dipotassium salicylate** [S7]: 95.5 to 96 % of theory, but it takes
  salicylic acid as the raw material — more expensive than phenol, and per t of HBA it needs
  1040 kg of salicylic acid, 845 kg of KOH and still makes 1123 kg of KCl [calculated]. Useful
  only where the ortho acid is the cheap one.
- **p-Cresol oxidation** [S8]: one-step from a cheaper-to-oxidise position, 70 % conversion at a
  78 % yield with copper oxide and oxygen. But the alkali is 2 to 10 times the cresol by mass
  (3.85 mol KOH/mol is already the stoichiometric 2, so the charge runs several times the
  stoichiometry, and the excess must be recovered), the melt is viscous, and m-cresol in the feed
  makes the meta acid. Its p-cresol feed has no library process either.

### D-003 Boundary

Phenol, caustic potash (50 wt%), carbon dioxide and hydrochloric acid (33 wt%) in; crystalline
HBA out; recovered phenol **inside** the boundary (it is recycled, not sold); the salicylic acid
and 4-hydroxyisophthalic acid by-products leave with the crystals and the liquor, and the
potassium chloride brine leaves as the one bulk waste or, after a decision no one has taken yet,
as the feed of an electrolysis (D-006). Gate to gate.

### D-004 Reaction scheme

Balanced in `scripts/stoichiometry.py`, which refuses to print anything unless every reaction
closes on C, H, O, K, S and Cl:

1. `PhOH + KOH -> PhOK + H2O`
2. `2 PhOK + CO2 -> K2(HBA) + PhOH` — the **dipotassium** salt, which is why one phenol comes
   back per molecule made this way and why the acid isolated cannot reach one mol per mol of
   phenolate charged, whatever the conversion [S1, S4]
3. `PhOK + CO2 -> K(HBA)` — the monopotassium salt, the minority product
4. `K2(HBA) + PhOH -> K(HBA) + PhOK` — the exchange S4 uses to put potassium back to work
5. `K2(HBA) + 2 HCl -> HBA + 2 KCl` (or `+ H2SO4 -> HBA + K2SO4`)

S4's Example 5 is the one measured reactor outlet read: its potassium and its aromatic rings
close to 1.031 and 1.012 of what entered [calculated, so the analysis is complete to about 3 %],
the HBA salts are 89 mol% the dipotassium salt, and 54.1 % of the phenolate charged is in them.
It also settles what the distilled phenol is: its free phenol is 0.96 mol per mol of dipotassium
salt [calculated], the 1.00 of reaction 2. The phenol taken out of the gas loop is therefore a
**product of the reaction, not unreacted feed** — it is recycled to the neutraliser, and the
potassium balance `2 K2(HBA) + K(HBA) + PhOK(unreacted) = PhOK(charged)` then puts the phenolate
actually converted at **at least** 95.6 % in S2 and 90.2 % in S3 [calculated], against the 63.5 %
and 65.0 % those patents call conversion.

Those two are lower bounds, and the script says so, because each patent weighs only the acid it
isolates: the acid left dissolved in the mother liquor and the acid that went to the ortho isomer
also came from phenolate that reacted, and neither is in the three weights. The balance of D-005
adds both, as the losses S5's Example 1 measures (22.2 and 11.1 kg per t, **ASSUMED** to apply to
these charges), and its own conversions are therefore 97.6 % and 92.1 % [calculated], with 38.9
and 137.7 kg/t of phenolate left unreacted — the phenolate that the acidification turns back into
phenol, and which step 6 of D-007 recovers. **Patent-derived bound and balance figure are
printed and quoted apart; neither is the patents' 65 %.**

What the dipotassium salt limits is not the conversion but the acid per phenolate: 59.1 % and
55.2 % of the rings charged are isolated as HBA — the isolated yields, which are read straight
from the weights and are the same under every reading above — which is why 1.69 to 1.81 mol of
phenolate, and so of caustic potash, are charged per mol of acid (D-005). The patents' "yield on
converted phenolate" of 93.1 % and 84.9 % is their own ratio and is not used here.

Side reactions: salicylic acid below about 200 °C [S2] and 4-hydroxyisophthalic acid at high CO2
pressure [S1]. S2's product is reported free of salicylic acid; in S5's Example 1 salicylic acid
is 3.8 % of the isolated HBA, about half of it in the crystals [calculated]. **No kinetics, no
heat of reaction and no selectivity model** were found in open sources: the carboxylation is
strongly exothermic [S2, S3] and that is all this brief can state.

### D-005 Material balance per tonne

Computed in the script from S2's charge, with the losses of D-006 and D-007. The reference line
takes S2's 800 kg of phenolate → 208 kg of phenol condensed → 494 kg of acid: 59.1 % of the
charge isolated as acid, and 97.6 % of the phenolate converted on the assumptions of this balance
[calculated; 95.6 % from the three weights alone, and the patent's own wording for them is 63.5 %
converted at a 93.1 % yield — D-004 keeps the three apart]. The sensitivity line converts 92.1 %
of its phenolate and isolates 55.2 % of it. The totals below are the whole balance, so the acid
excess appears on both sides:

| per t of isolated HBA (100 %) | reference, S2 | sensitivity, S3 |
|---|---|---|
| **In** | | |
| Phenol, fresh | 705.5 | 709.0 |
| Caustic potash, as KOH | 687.3 | 735.4 |
| Carbon dioxide, reacted | 329.2 | 329.2 |
| Hydrochloric acid, as HCl (5 % excess ASSUMED) | 468.9 | 501.8 |
| Total in | 2190.9 | 2275.4 |
| **Out** | | |
| HBA isolated | 1000 | 1000 |
| HBA lost in the mother liquor | 22.2 | 22.2 |
| Salicylic acid formed | 11.1 | 11.1 |
| Phenol lost (5 % of what is freed, ASSUMED) | 1.4 | 4.9 |
| Potassium chloride in the brine | 913.2 | 977.2 |
| Hydrochloric acid, unreacted excess, in the brine | 22.3 | 23.9 |
| Water of neutralisation | 220.7 | 236.1 |
| Total out | 2190.9 | 2275.4 |

Both close on mass to better than 1 g/t [the script stops otherwise]: the 5 % excess acid of the
input line leaves unreacted in the brine, and listing it is what makes the two totals equal.
The water arriving with the 33 wt% acid, the dissolution water and the crystal wash are carriers
rather than reactants and stay outside the table; they are treated in D-006 and D-007.

The phenolate left unreacted, 38.9 kg/t in the reference line and 137.7 kg/t in the sensitivity,
takes no carbon dioxide and makes no acid: it comes back as the 27.7 kg/t of phenol the
acidification frees, of which step 6 of D-007 recovers 95 %, so it appears above only in the
phenol lines. The conversion of
this balance and its assumed liquor loss are therefore one assumption seen twice — count less
acid as dissolved, and the same kilograms move from converted to unreacted phenolate and out
again as recovered phenol. The theoretical minimum is
681.4 kg of phenol and 318.6 kg of CO2 per t; the fresh phenol is only 3.5 % above it because
the phenol released by reaction 2 is recycled. Internally, 1152.8 kg of phenol per t passes the
neutraliser: 705.5 fresh, 421.1 condensed from the gas loop and 26.3 recovered from the
acidified mother liquor, where the unreacted phenolate turns into phenol (D-007, step 6)
[calculated]. Without that recovery the phenol need would be 731.8 kg/t.

Drying the phenolate evaporates about 908 kg of water per t (the water of 50 wt% caustic potash
plus the water of neutralisation, calculated). Its duty is **open**; S4 reports the alternative,
a flash evaporation to below 0.1 % water in under 10 s at 200-250 °C.

### D-006 Potassium: the decision this brief cannot take

Per t of HBA, 913 kg of KCl leaves in the acidified liquor [calculated]: all of the caustic potash fed,
as a chloride. S5's own Example 1 measures a mother liquor at 16.6 wt% KCl with 2.5 % phenol and
0.7 % acids; its potassium as KCl accounts for essentially all the KOH charged [calculated]. With
the dissolution water of its comparative example (3704 kg/t) and the water arriving with 33 wt%
acid (952 kg/t), the brine of this balance is about **19.6 g KCl per 100 g of water**
[calculated] — under the 35.5 g per 100 g of water that KCl dissolves to at 25 °C [S12], so it does not crystallise on its own.
Three published ways out, none adopted here:

- **Evaporate, calcine at 700 °C to burn the organics, redissolve and electrolyse** [S5,
  Examples 1-3]: 98 % and 71 % KOH recovery in its two examples. This is the route that would
  join [potassium-hydroxide-1](../potassium-hydroxide-1/), and it makes chlorine, whose outlet a
  site must have.
- **Chlorinate the liquor first** [S5, Comparative Example 1]: rejected in S5 itself for the
  chlorine handling and the chlorinated by-products.
- **Keep the potassium as phenolate** [S4]: filter the HBA salts out of a phenol/phenolate melt
  and recycle the filtrate, which S4 claims lifts the yield on phenolate to about 90 %.

Without regeneration the brine is a purge, and the KOH consumption of D-005 is the honest figure.
Note that S5's Comparative Example 1 reports more KCl in the liquor than its stated hydrochloric
acid charge can give (4.02 mol from 3.36 mol HCl, calculated), so its mass figures are not
consistent to the digit; the KCl load here is computed from the potassium, not read from it.

**Sulfuric acid instead** would give 631 kg of H2SO4 (the same 5 % excess) and 1067 kg of
`potassium-sulfate` per t [calculated], a saleable fertiliser salt rather than a brine — it is
in the registry for this line and for S6's account of the usual acidification, though no flow of
this brief names it — but K2SO4 dissolves only at about 12 g/100 mL at
25 °C [S12], so it needs about 8900 kg of water per t to stay in solution — and that water would
hold some 53 kg/t of dissolved HBA at S10's 6 g/L. The chloride route is selected for the
potassium loop, not because the brine is harmless.

### D-007 Separation train, proposed order

1. **Water take-up** of the carboxylation melt; S5's comparative example uses about 3.7 kg of
   water per kg of acid, adopted here as the water basis.
2. **Phenol extraction from the alkaline solution** with a water-immiscible solvent — toluene in
   S4 and S5, which then goes to a caustic-potash wash so the phenol returns as phenolate. It
   takes out the *free* phenol the solution carries. In the reference case that is nearly
   nothing: the gas loop has already condensed 421.1 kg/t out of the reactor and S2 reports only
   0.3 % phenol left in the melt, so **the balance credits this step with no phenol** and the
   whole extraction credit of D-005 belongs to step 6. The step stays in the train because the
   suspension variant of S4, where no gas loop removes the phenol, needs it here: its Example 5
   extracts 6.57 kg of free phenol per 20 kg of phenolate at exactly this point.
3. **Decolourisation** at pH about 5.8 with bisulfite, zinc dust and activated carbon, then
   filtration [S9]. Whether a polymer-grade product needs it is open; a zinc-bearing filter cake
   would be a waste this brief has not quantified.
4. **Acidification** with 33 wt% hydrochloric acid. The balance charges 5 % above the
   stoichiometric 446.6 kg/t, so 468.9 kg/t (ASSUMED; S6 uses 105 to 110 % of stoichiometry for
   sulfuric acid, to finish the release quickly). **That excess and the pH 3.0 to 3.4 of S5 and
   S9 are two different operating points, and the brief keeps the acid-rich one.** A 5 % excess
   over all the potassium leaves 0.13 mol/L of free hydrochloric acid in the liquor of D-006,
   which is pH 0.9 [calculated]. The published pH 3.0 to 3.4, on the other hand, is essentially
   the stoichiometric point: once the potassium is neutralised, the dissolved acid alone sets
   the pH, and 6 g/L of HBA at pK1 4.582 [S10] gives pH 3.0 [calculated] with no excess at
   all. So the acid demand is a band, 447 kg/t at the patents' pH against the 469 kg/t the
   balance carries, and the 22 kg/t between them is the one number in D-005 that a pH
   measurement would settle. Neither end changes the potassium or the brine (D-006).
5. **Crystallisation, filtration, washing and drying.** S6's profile — distil the solvent while
   adding water, then cool 100 → 85 °C over 2 h and 85 → 40 °C over 1 h — is the only published
   cooling curve read, and belongs to its ether variant. Solubility of HBA: 6 g/L at 25 °C [S10];
   **the solubility against temperature, which sets the crop, is open**, so the mother-liquor
   loss is taken as the 6 g/L of the dissolution water, 22.2 kg/t.
6. **Phenol recovery from the acidified mother liquor**, by the same solvent extraction and
   caustic-potash wash as step 2. This is where the phenol of D-005's extraction credit appears,
   and it cannot appear earlier: the 38.9 kg/t of phenolate that never reacted is a potassium
   salt in the alkaline solution of steps 1 to 3 and stays in the water phase there; the
   acidification of step 4 is what turns it into 27.7 kg/t of free phenol [calculated]. S5's
   analysis of its *acidified* mother liquor, 2.5 wt% phenol beside 16.6 wt% KCl, is the
   measurement that puts the phenol at this point of the train. **95 % of it is recovered,
   ASSUMED**, as in salicylic-acid-1 — 26.3 kg/t back to the neutraliser and 1.4 kg/t out with
   the brine; S4 reports 98.5 % and over for its own extraction. Whether the extraction is run
   on the filtrate (as written) or on the acidified slurry before filtration is **open**, and
   the balance is the same either way.

Equipment, materials of construction (hot alkali melt, then hot chloride brine), filtration area,
wash ratio and drying duty are all **open**.

### D-008 Parabens: a variant, not designed

The methyl, ethyl, propyl, butyl and benzyl esters are made by acid-catalysed esterification of
HBA with the corresponding alcohol [S1 names the alkyl esters as preservatives]. All five are in
`chemicals/chemicals.yaml` (`methylparaben`, `ethylparaben`, `propylparaben`, `butylparaben`,
`benzylparaben`; identifiers from [S12]) so that a later esterification process, or a coverage
entry, has a slug to name; nothing in this brief's `process.yaml` names them, because nothing
here makes them. The theoretical charge per t of ester [calculated]:

| ester | g/mol | HBA, kg/t | alcohol, kg/t | water formed, kg/t |
|---|---|---|---|---|
| methyl (E 218) | 152.15 | 908 | 211 methanol | 118 |
| ethyl (E 214) | 166.18 | 831 | 277 ethanol | 108 |
| propyl | 180.20 | 766 | 333 propanol | 100 |
| butyl | 194.23 | 711 | 382 butanol | 93 |
| benzyl | 228.25 | 605 | 474 benzyl alcohol | 79 |

The food grade is specified: at least 99 % assay for E 218 and 99.5 % for E 214, loss on drying
at most 0.5 %, sulphated ash at most 0.05 %, and **free 4-hydroxybenzoic acid plus salicylic
acid at most 0.35 %** — the two acids named by the entry, not the 4-hydroxyisophthalic acid [S11]. That last limit ties the ester plant to the acid
plant's isomer control. Catalyst, excess alcohol, water removal, the ester distillation or
crystallisation and the alcohol recovery are **open**; nothing here is a design.

### D-009 Hazards, wastes and utilities

**Open**, except what the sources state: the carboxylation is strongly exothermic and poorly
mixed heat transfer in a melt is what historically forced 60 h batches [S2, S3]; potassium
phenolate is extremely hygroscopic and decomposes in air at the drying temperature [S4]; the
product is readily biodegradable, slightly irritating to skin and moderately to eyes, a mild skin
sensitiser, with an oral LD50 in rats above 2000 mg/kg, and it showed an estrogenic response in a
mouse assay [S10]. No steam, power, cooling or fuel figure was found for any variant of this
process; none is invented here.

## 5. Open points and the next deliverable

1. Agree capacity, product grade (polymer or food) and whether the potassium is regenerated
   (D-006). The last one changes the plant, not a number.
2. Source, or measure: the HBA solubility curve, the phenolate drying duty, the carboxylation's
   heat of reaction and kinetics, the isomer split against temperature, the phenol extraction
   equilibrium, and the crystal wash.
3. Decide the acid (D-006) and, with it, the brine or the sulfate outlet and its treatment.
4. Check #1512, #1037, #1142, #1575 and #507 for overlap, then decide whether the esters are a
   child issue.
5. **Next deliverable after a person accepts this brief: a block flow diagram** with the phenol
   loop, the gas loop and the potassium purge drawn, then an inventory. No flowsheet, no LCA and
   no 3D work follows automatically.

No tier, no benchmark, no dataset and no reviewed design exists for this process.
