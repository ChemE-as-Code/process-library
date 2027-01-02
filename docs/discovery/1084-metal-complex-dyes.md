---
stage: design-brief/v1
issue: 1084
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
---
# Metal-complex dyes — C.I. Acid Black 172

[Issue #1084](https://github.com/ChemE-as-Code/process-library/issues/1084) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief. No process ID reserved.** Library priority P3.
Discovery priority pending qualification. Deployment unverified.

## Product and gate

The product is **CAS 57693-14-8**, the trisodium salt of the 1:2 chromium
complex described below. Public Law 108–429 [A] assigns this CAS and
essentially the same structure to Acid Black 194 in §1183 (heading
9902.01.75, PDF p. 28) and Acid Black 172 in §1349 (heading 9902.03.60,
PDF p. 72). We use 172 as the working name following PubChem CID 11979793
[E]. Its Acid Black 194 record (CID 135484001, CAS 61931-02-0) shows only
the metal-free ligand as a sodium salt. The patent [B] lists 172 and 194
separately. **Colour Index assignment OPEN.** The balance follows the
structure regardless of the name.

Each ligand joins a 7-nitro-3-hydroxynaphthalene-1-sulfonate at position 4
through azo nitrogen to position 1 of 2-naphthol. Each coordinates through
two phenolate oxygens and an azo nitrogen. Two triply negative ligands and
Cr(III) give the specified charge of −3. Counted from that structure, the dry
salt is Na3[Cr(C20H10N3O7S)2]. No individual stereoisomer is specified here.

Buy the corresponding metal-free monosodium azo dye (NaH2L, both phenols
protonated). Require a positional-isomer check against [A] before accepting
the Mordant Black 1 feed suggested by [B]. Diazotisation and coupling belong
to that supplier. Start with aqueous complexation and finish at isolated dry
salt. Exclude blending, textile dyeing, rinsing and spent bath treatment
([C] and [dyehouse treatment](958-textile-dye-wastewater.md)).

## Route decision

- **Selected, scale OPEN.** [B] associates salicylic acid and Cr(III)
  metallisation with the 1:2 black family including 172 and 194. Model a heated
  stirred batch with chromium(III) chloride, sodium salicylate as masking
  agent and caustic for neutralisation (specific combination **ASSUMED**).
  Check residual ligand and bound versus free Cr before isolation. The
  family reference alone cannot establish selectivity for this structure.
- **Dichromate route rejected.** Examples 1–10 of [B], including Examples
  4 and 5 starting from Mordant Black 1, report 1:1 chromium complexes
  made with added tartaric, citric or oxalic acid. Even with the proposed
  feed, the reported products have only one dye ligand per chromium atom.
  The target requires two. Starting with Cr(III) also avoids the Cr(VI)
  exposure [D] and oxidation of organic material during dichromate reduction.

## Calculated screening balance

Basis **1,000 kg pure anhydrous salt**. All quantities below are kg unless
specified. **ASSUMED** rounded atomic masses in kg/kmol for reproducibility
are C 12, H 1, N 14, O 16, S 32, Na 23, Cr 52 and Cl 35.5.

```text
2 NaH2L + CrCl3 + 4 NaOH → Na3[CrL2] + 3 NaCl + 4 H2O
2 × 461 + 158.5 + 4 × 40 = 993 + 3 × 58.5 + 4 × 18
```

**ASSUMED** complete conversion at 1.01 kmol complex to illustrate a
small isolation loss, with 10,000 water, 100 sodium salicylate unchanged
and 500 NaCl for salting out. Filter and wash with part of the allotted
water. Assume all free salts leave in combined filtrate and washings,
1,000 water stays in the cake and drying removes it all. No diluent,
recycle or dust loss. These splits require solubility and cake tests.

| Stream | Calculation | kg |
| --- | --- | ---: |
| In, ligand salt | 922 × 1.01 | 931.220 |
| In, CrCl3 dry equivalent | 158.5 × 1.01 | 160.085 |
| In, NaOH dry equivalent | 160 × 1.01 | 161.600 |
| In, water and auxiliaries | 10,000 + 100 + 500 | 10,600 |
| **Inlet total** | sum | **11,852.905** |
| Out, dry dye | basis | 1,000 |
| Out, dissolved dye | 993 × 1.01 − 1,000 | 2.930 |
| Out, liquor salts | 500 + 175.5 × 1.01 + 100 | 777.255 |
| Out, liquor water | 10,000 + 72 × 1.01 − 1,000 | 9,072.720 |
| Out, dryer vapour | retained water | 1,000 |
| **Outlet total** | sum | **11,852.905** |
| **Residual** | inlet − outlet | **0** |

**Cr balance (kg as Cr)** — 52 × 1.01 = 52.520 fed as Cr(III),
of which 1,000 × 52/993 ≈ 52.367 leaves in product and
2.93 × 52/993 ≈ 0.153 in mother liquor as complexed Cr(III).
Actual dissolved, unbound and solids-associated losses are **OPEN**.

## Engineering gaps and priority

Segregate coloured saline filtrate for total and dissolved Cr assays.
Test removal of intact chelate alongside free metal precipitation before
assigning discharge or sludge loads. Include salicylate in organic load.
Provide closed powder handling, caustic splash protection and containment
for hot liquor. Allow steam for reaction and drying, cooling water before
filtration and power for agitation, filtration and exhaust capture.
Duties remain **OPEN** pending temperature, hold time and cake moisture data.

[Azo dyes #863](863-azo-dyes.md) shares azo coupling and the naphthol
building block. The nitro substituent here accompanies an azo chelate,
distinct from [#1662](1662-nitro-nitroso-dyes.md). The ionic product
requires a different isolation test from [disperse dyes #953](953-disperse-dyes.md).
[Aminophenols #847](847-aminophenols.md) covers upstream aromatic amine
chemistry. Its 3-aminophenol cannot substitute for the required substituted
aminonaphthol precursor. This brief adds the coordination and metal partition
balances. Check `chlor-alkali-1` for caustic supply. Ligand and chromium
chloride supply inventories remain OPEN.

**Retain P3** until a product-specific batch record establishes scale,
conversion, isolated assay including residual salt, and measured Cr losses.

## Sources and reuse

- [A — Public Law 108–429](https://www.govinfo.gov/content/pkg/PLAW-108publ429/pdf/PLAW-108publ429.pdf#page=28),
  §1183, heading 9902.01.75 (PDF p. 28) and
  [§1349, heading 9902.03.60](https://www.govinfo.gov/content/pkg/PLAW-108publ429/pdf/PLAW-108publ429.pdf#page=72)
  (PDF p. 72). US federal statute, public domain. Identity facts only.
- [B — CN101665628B](https://patents.google.com/patent/CN101665628B/en),
  description, prior-art paragraph naming blacks 172 and 194 and adjacent
  discussion of dichromate reduction and trivalent salts. Examples 1–10,
  especially 4–5 (Mordant Black 1). Public patent
  disclosure, facts only. No licence to practise inferred.
- [C — JRC Textiles BREF](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2023-01/TXT_BREF_2023_for_publishing%20ISSN%201831-9424_final_1_revised.pdf#page=914),
  §8.2.5. EU publication, application context only. Citation only, no material reproduced.
- [D — OSHA, hexavalent chromium health effects](https://www.osha.gov/hexavalent-chromium/health-effects),
  opening occupational exposure discussion. US federal agency facts, public domain,
  excluding linked third-party works.
- [E — PubChem CID 11979793](https://pubchem.ncbi.nlm.nih.gov/compound/11979793)
  and [CID 135484001](https://pubchem.ncbi.nlm.nih.gov/compound/135484001),
  record titles, structures and CAS synonyms. Open access. Identity facts
  only. Contributor-specific reuse terms apply to deposited content.
