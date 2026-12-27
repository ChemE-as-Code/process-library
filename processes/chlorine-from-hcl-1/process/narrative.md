---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: OXI, title: Feed and oxidation, equipment: [V-101, K-101, E-101, R-101], blocks: [FEED, OXI], cases: [design], modes: [normal]}
  - {id: REC, title: HCl absorption and recovery, equipment: [C-101, P-201, E-201, C-201, C-202, P-202, E-202], blocks: [ABS, REC], cases: [design], modes: [normal]}
  - {id: CHL, title: Chlorine drying and liquefaction, equipment: [C-301, K-301, C-401, E-401], blocks: [DRY, LIQ], cases: [design], modes: [normal]}
  - {id: ABT, title: Purge and abatement, equipment: [C-501], blocks: [ABT], cases: [design], modes: [normal]}
unresolved:
  - "No control loops, sequences or interlocks are defined at the concept stage."
  - "Start-up, shutdown and the emergency chlorine absorption are not designed (DESIGN.md D-011, O-6)."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Values are in the design case of `process/flowsheet.yaml`; decisions in `DESIGN.md`.

## OXI Feed and oxidation

HCl gas from the TDI plant (S1) passes the guard bed V-101 and the compressor K-101 and mixes with
oxygen (S4), the recovered HCl (S5) and the oxygen recycle (S6). E-101 heats the mixture against the
reactor effluent. In R-101 the reaction heat goes to molten salt, which raises steam for the acid
columns.

## REC HCl absorption and recovery

C-101 quenches the effluent and absorbs its HCl in lean acid (S11). The rich acid (S13) is pumped
through E-201 to the desorber C-201, whose HCl returns to the reactor. The weak acid flashes into the
vacuum column C-202, which sends the water of reaction (S18) to wastewater treatment and the
lean acid back to C-101.

## CHL Chlorine drying and liquefaction

The chlorine and oxygen gas (S12) is dried in C-301, compressed in K-301 and condensed in C-401,
where a stripping section removes the oxygen from the liquid. E-401 cools the product (S26).

## ABT Purge and abatement

Most of the uncondensed gas (S27) returns to the reactor. A small purge (S28) leaves through the
caustic scrubber C-501 and carries out the argon that comes with the oxygen.
