# 0076. Count direct screening inputs per foreground dataset

- **Status:** Proposed, 2027-01-01
- **Deciders:** Library maintainers (pending review)
- **Scope:** LCI build and Brightway installation

## Context

An open footprint can depend on screening estimates. A reader needs a measure of that
dependence before choosing an impact method. Mass weighting misses electricity and services,
and [ADR 0015](0015-datapackage-documents-every-activity.md) keeps computed impacts out of dataset metadata.

## Decision

Use `direct-nonzero-technosphere-keys-v1`. A result-relevant input is a distinct exported
technosphere exchange key with a nonzero amount on at least one allocated product of the
dataset. Count treatment and credits regardless of sign. Exclude production, elementary
flows and zeros. Count every direct key once, including gaps before omission, markets,
Atlas suppliers, proxies and external providers. Count it in the numerator only when its
direct provider is a proxy or an open activity marked `screening`, including input-output
estimates with that mark. Count every proxy, even a pure unit conversion such as
`natural-gas-kg` feeding from `natural-gas-supply`. In the default variant only proxies
count in the numerator. Stop at the first link. Divide by the number of relevant keys, returning
zero for an empty denominator.

The build records both counts, the fraction and definition per dataset. Both installers
report the fraction by process and dataset after site and provider selection. If an Atlas
supplier replaces a proxy, the installed share excludes that proxy.

## Consequences

The measure works across units and avoids double counting co-products. Small inputs weigh
as much as large ones. A market can hide indirect screening inputs.
A zero share gives no assurance of review or completeness. Report the share alongside open
footprints and identify them as screening results.

## Evidence

Issue #1791, `scripts/build_lci.py`, `python/cheme_as_code_lci/install.py`,
`tests/test_build_lci.py` and `tests/test_lci_brightway.py`.
