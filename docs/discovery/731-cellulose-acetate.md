# Cellulose acetate

Discovery brief for #731 · P2 · Commercial route · Hazards **Not assessed**.

## Reference feed and flake

Buy acetate-grade acid sulfite aspen dissolving pulp with **95% alpha-cellulose**
[1]. Use dry pulp for the assay basis (**ASSUMED**) and measure incoming water
separately. Track the remaining pulp solids through dissolution, filtration and
washing. Their reactivity and retention in flake are **OPEN**.

Deliver washed, dried secondary cellulose acetate flake for tow production.
Target **DS 2.45**, the average number of acetyl groups per anhydroglucose
unit in a commercial tow sample [2]. Applying that target to the precursor
flake assumes spinning preserves substitution (**ASSUMED**). Report output
on a dry polymer basis with moisture separately. Dope preparation, acetone
recovery and spinning belong downstream. Triacetate flake is a separate
variant that would bypass deliberate partial deacetylation.

## First flowsheet

Use the industrial sequence and water routing in [3]. Equipment choices and
neutralisation details below are **ASSUMED** where indicated.

1. Defibre the pulp and activate it by wetting with glacial acetic acid.
   Mix with acetic anhydride in acetic acid using sulfuric acid as catalyst.
   Use a cooled kneader (**ASSUMED**) to manage heat release during dissolution.
2. Model cellulose, triacetate and secondary acetate as separate components
   on a common glucose repeat-unit basis. For ideal full acetylation, each
   of the three hydroxyls consumes an anhydride molecule and releases acetic
   acid [3]. Charge water carried by pulp and recycled acid against available
   anhydride before calculating excess.
3. Quench residual anhydride with water to form acetic acid. Continue
   acid-catalysed hydrolysis to the flake target. On the ideal basis this
   removes 3 − 2.45 = 0.55 acetyl groups per repeat unit, consuming the same
   molar amount of water and releasing that amount of acetic acid [2, 3].
   Stop hydrolysis by neutralising sulfuric acid with aqueous magnesium
   acetate (**ASSUMED**). Track magnesium sulfate and liberated acetic acid.
4. Precipitate with weak acid from the first washer. Screen the flake,
   filter fines for return and send the dilute mother liquor to recovery.
   Wash countercurrently with fresh water entering the last washer.
   Dewater and dry the cake. Sample for DS, viscosity, acetone solubility,
   moisture, residual acidity and ash before release.

## Recovery inside the boundary

**Acetic acid and extraction solvent.** Collect filtered mother liquor and
acidic wash drains in a common tank. Extract the acid and distil the extract
to glacial acid [3]. Use the MTBE (methyl tert-butyl ether) option from
`acetic-acid-recovery-1` [4] as a candidate (**ASSUMED**). Check partitioning
with salts and dissolved pulp impurities before sizing. Condense and decant
the overhead, return organic solvent to extraction and strip residual solvent
from aqueous condensate and raffinate for recycle. Balance solvent makeup
against aqueous losses, vents, purge and carryover in recovered acid.

**Anhydride regeneration.** Split recovered acid between activation and
reaction solvent demand and the captive ketene train [3, 5]. Crack part of
the latter acid to ketene and water, separate aqueous condensate, absorb
ketene into the remaining acid and purify the anhydride for acetylation.
Use `acetic-anhydride-1` for this train. Keep its cracker condensate recovery
separate until impurity compatibility is established. Quenching destroys
excess anhydride, so only regenerated material returns. Close the acid
balance with fresh glacial acid and record any purchased anhydride shortfall
separately. Give no coproduct credit for internal returns or neutralisation salt.

**Water and releases.** Count pulp moisture, reagent water, quench, hydrolysis
and fresh wash additions plus cracker water formation. Subtract water consumed
in anhydride destruction and ester hydrolysis. Reconcile the remainder with
product moisture, dryer exhaust, stripped wastewater and purges. Cancel
internal wash and condensate returns. Send sulfate, soluble organics, residual
acid, solvent and unrecovered fines to wastewater treatment. Track acid and
solvent vents from tanks and recovery, cracker off-gas and dryer dust separately.

## Source register

1. [Fibers, recovery of NMMO in lyocell manufacture](https://www.mdpi.com/2079-6439/13/1/3),
   §5, materials paragraph identifying Innotech Alberta. Read for the pulp
   grade and assay only. Authors' [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) article.
2. [Polymers, cellulose acetate degradation in aqueous environments](https://www.mdpi.com/2073-4360/15/23/4505),
   §2.1, Nantong Acetate Fiber materials. Read for the tow sample DS.
   Authors' [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) article.
3. [US EPA, Synthetic Resins development document](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30005NAC.TXT),
   acetate resin process description and reactions around Fig. 16, especially
   the washer and acid recovery paragraphs. Read selected sections. US federal
   publication, process facts only.
4. `processes/acetic-acid-recovery-1/DESIGN.md`, opening and overlap check.
   Read for solvent choice and cracker condensate interface. Library CC BY 4.0.
5. `processes/acetic-anhydride-1/DESIGN.md`, route and source register.
   Read for ketene integration. Library CC BY 4.0.

## Open points and next deliverable

**OPEN** — Confirm a supplier flake acceptance range and pulp moisture,
obtain a matched activation and reaction recipe, and measure chain shortening,
cake liquor retention, wash demand, solvent losses and acid purity. Determine
whether the recovered acid meets both recycle specifications.

Next deliverable is a dry-flake material balance with separate water, acetyl,
sulfate and solvent balances, followed by recovery duties and a stream list
showing fresh purchases, internal returns and discharges.
