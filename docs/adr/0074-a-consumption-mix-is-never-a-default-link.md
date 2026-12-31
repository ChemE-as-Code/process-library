# 0074. A consumption mix is never a default link

- **Status:** Proposed, 2026-12-31
- **Deciders:** the maintainer (no regional default changes with #1753); drafted with it
- **Scope:** the LCI pipeline: which market an Atlas input links to by default

## Context

The first consumption mixes (#1753) cover countries that had no market of the product, such as
`market:ammonia:FR`. The resolver of ADR 0059 takes the first market up the region hierarchy, of
either layer. Adding France's mix would therefore have moved every ammonia input of
`install(location="FR")` from Europe's production mix to France's consumption mix, with other
shares and gaps. Whether and when a consumption mix should replace a production mix is an open
decision.

Options: leave the mixes out; accept the changed fallbacks; or export the mixes without making them
candidates of the default link.

## Decision

- An Atlas input links by default to **production mixes** only. A consumption mix, like a technology
  market, is never a candidate: not at its own region, not as a fallback, not as the product's
  only market, and not among the regional markets named for the installer (`atlas markets`).
- Consumption mixes are built, checked and exported as before, and linked by their code.
- Making one a default takes a new ADR, with the data-quality rule proposed in
  [Markets](../markets.md).

`scripts/markets.py` (`candidates`) holds the rule.

## Consequences

- Adding or removing a consumption mix changes no existing link or footprint.
- An install does not use the trade data by itself, and there is no install option for it yet: a user
  links the activity by its code.
- A product with only a consumption mix links to the plant gate, with the build's warning.
- A region still holds one market per product, so a region with a production mix cannot have a
  consumption mix beside it until the code format changes.

## Evidence

- #1753, #49; ADR 0047 and ADR 0059.
- `tests/test_consumption_mixes.py` compares the choice at every country and region with and
  without the consumption mixes; `tests/test_markets.py` covers a build.
