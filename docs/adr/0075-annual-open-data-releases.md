# 0075. Review the open data annually and compare release results

- **Status:** Proposed, 2027-01-01
- **Deciders:** Maintainer, proposed for #1828
- **Scope:** Open LCI release preparation under ADR 0067

## Context

A new national electricity mix can change many product results without changing
any foreground exchange. A single release year also obscures gaps in country coverage.

## Decision

Review statistics annually. Apply the [governance version rules](../governance.md)
to the combined release. Keep a reference year per dataset and require explicit
exceptions for older grid observations. Compare all activity codes in successive
open builds using the same system model and GWP100 method. Include the dataset
log and result comparison in the draft before signing off checksums.

## Consequences

Reviewers can distinguish inventory edits from propagated effects. The 5% review
threshold limits manual triage while the complete comparison preserves small changes.
A flag calls for checking our open inputs and assumptions. It never sets a target value.

## Evidence

See the [annual procedure](../lci.md#annual-open-data-review), scripts
`refetch_ember.py`, `refetch_eia.py`, `build_lci.py --previous` and
`release_metadata.py --compare`, and `tests/test_annual_release.py`.
