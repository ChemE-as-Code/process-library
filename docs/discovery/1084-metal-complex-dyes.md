---
stage: design-brief/v1
issue: 1084
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: dyes and pigments
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
acceptance:
  brief:
    document: 1084-metal-complex-dyes.md
    issue: 1084
    author: codex
  sha256: 2107bd20ee3329bde9f1a9fcff00083c86b2a8ae738388bc250a906f004aa6f0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Calculated screening balance states the basis as 1,000 kg of pure anhydrous salt and
          carries every stream in kg on it. No capacity and no rate: plant scale is OPEN throughout the
          route table.'
      feeds:
        state: present
        evidence: Product and gate and the balance name the purchased metal-free monosodium azo dye NaH2L
          (931.220 kg), chromium(III) chloride (160.085), caustic (161.600) and 10,600 kg of water, sodium
          salicylate and salting-out salt.
      product_grade_state:
        state: present
        evidence: Product and gate fixes CAS 57693-14-8, the trisodium 1:2 chromium complex Na3[Cr(C20H10N3O7S)2],
          as an isolated dry salt, with the Colour Index name 172 against 194 recorded as OPEN and no
          stereoisomer specified.
      route:
        state: present
        evidence: Route decision selects a heated stirred batch with chromium(III) chloride, sodium salicylate
          and caustic, and rejects the dichromate route because the patent's examples give 1:1 complexes
          while the target needs two ligands per chromium.
      boundary:
        state: present
        evidence: 'Product and gate starts at aqueous complexation and ends at isolated dry salt: diazotisation
          and coupling belong to the ligand supplier, and blending, dyeing, rinsing and spent-bath treatment
          are excluded.'
      assumptions:
        state: present
        evidence: 'Marked: the rounded atomic masses, the specific reagent combination, complete conversion
          at 1.01 kmol to illustrate a small isolation loss, and the filtration, washing and drying splits,
          which the brief says need solubility and cake tests.'
      comparison:
        state: absent
        evidence: Checked the whole file. The route table weighs 1:1 against 1:2 complexes qualitatively
          and the library links are about division of scope; no calculated quantity here is set against
          a named reference process, plant, dataset or measurement.
      target:
        state: absent
        evidence: Read the whole file. 'Engineering gaps and priority' asks for assays, tests and a batch
          record and keeps P3; no next output such as a BFD, stream table or run record is named.
    consistency:
      confirmed: true
      evidence: 'Recomputed with the brief''s own rounded masses: NaH2L = 461 and Na3[CrL2] = 993 follow
        from C20H10N3O7S, so the equation 2 NaH2L + CrCl3 + 4 NaOH -> Na3[CrL2] + 3 NaCl + 4 H2O balances
        at 1,240.5 on both sides; every table row at 1.01 kmol (931.220, 160.085, 161.600, 10,600 in;
        1,000 dry dye, 2.930 dissolved, 777.255 liquor salts, 9,072.720 liquor water, 1,000 dryer vapour
        out) and both totals at 11,852.905 kg with a zero residual; and the chromium balance, 52.520 kg
        fed, 52.367 in the product and 0.153 in the liquor. The charge count also holds: two triply negative
        ligands with Cr(III) give the specified minus three, matching the trisodium salt. The eight items
        agree with each other.'
    sources:
      confirmed: false
      evidence: 'Confirmed in the statute: the two tariff headings, CAS 57693-14-8 and the chromate(3-)
        bis-ligand name with the nitro-naphthalenesulfonato and naphthalenylazo groups, assigned to Acid
        Black 194 in one section and Acid Black 172 in the other, which is the identity and the open Colour
        Index question the brief states. Unchecked: the patent, the compound records and the other two
        sources, none of which could be retrieved.'
    open:
    - 'The selected route rests on an associative statement rather than a worked example: the brief says
      the patent only associates salicylic acid and Cr(III) with the 1:2 black family, calls the specific
      combination of chromium(III) chloride, sodium salicylate and caustic ASSUMED, and notes that the
      family reference cannot establish selectivity for this structure, while every example read gives
      a 1:1 complex. Needed: a source or a trial that makes this 1:2 complex, since the whole balance
      and the chromium partition hang on it.'
    - 'The feed identity is not settled: the brief requires a positional-isomer check against the tariff
      statute before the Mordant Black 1 ligand suggested by the patent may be accepted as the metal-free
      dye. Needed: that check, or a supplier specification for the required substituted aminonaphthol-based
      ligand.'
    - 'Three sources could not be read. The patent, which is the sole evidence for the selected route
      (the salicylic acid and Cr(III) family statement) and for rejecting the dichromate route (its 1:1
      examples), returned a rate-limit response. The compound records carrying the CAS numbers and the
      metal-free ligand structure returned no content, the reference document cited for the excluded dyeing
      stages was served an outage page, and the occupational-hazard page is excluded by a robots rule.
      Needed: the patent first.'
    deferred:
    - Total and dissolved chromium assays on the coloured saline filtrate, and tests of whether treatment
      removes the intact chelate, belong to effluent work.
    - Steam, cooling and power duties wait on temperature, hold time and cake moisture data.
    - Ligand and chromium chloride supply inventories are later upstream work.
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
