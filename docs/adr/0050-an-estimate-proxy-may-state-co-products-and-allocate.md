# 0050. An estimate proxy may state its route's co-products and allocates the route by the hierarchy

- **Status:** Proposed, 2026-12-12
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for the
  hydroquinone gap of acrolein-1 and acrylic-acid-1)
- **Scope:** the LCI pipeline: the shared mappings `lci/mappings.yaml` (`proxies:`), its schema
  `schemas/lci-mappings.schema.json` (`$defs/proxy`: `coproducts`, `allocation`),
  `scripts/build_lci.py` and `scripts/lci_activities.py` (`datapackage.json`). It extends the
  estimate proxies of [ADR 0039](0039-estimate-proxies-may-name-library-products.md) and applies
  the allocation hierarchy of [ADR 0007](0007-cut-off-system-model-and-allocation-hierarchy.md)
  ([System model](../system-model.md), section 2) to them; it changes nothing for a proxy without
  co-products.

## Context

An ADR 0039 estimate proxy stands for a substance by the inputs of its route, which must make up
1 kg per kg on a mass or stoichiometric basis. It has no outputs. That is enough where the route
makes only the substance (chlorosulfonic acid from SO3 and HCl), but many routes make a
co-product in fixed proportion:

- hydroquinone by the Hock route (p-diisopropylbenzene from benzene and propylene, oxidised to
  the dihydroperoxide and cleaved) makes about 1.05 kg of acetone per kg;
- hydroquinone from phenol and hydrogen peroxide makes catechol (and water);
- 4-methoxyphenol, bisphenols, many salts and esters have the same shape.

ADR 0039 could not express these: charging the whole route to the substance double-counts the
co-product's burden (acetone has its own route and its own consumers), and a proxy whose inputs
make up less than the route would fail the mass check or have to hide an allocation in its
amounts. acrolein-1 and acrylic-acid-1 left their hydroquinone a gap for this reason (acrolein-1
`DESIGN.md` D-011).

Options considered:

1. **Allocation inside the amounts** (the author scales the route's inputs by a share by hand,
   `basis: non-mass`): no check of the route's mass, no check that the share follows the
   hierarchy, and the reader cannot tell the route from the share. Rejected.
2. **A substitution credit** (the full route charged, the co-product's own supply credited as a
   negative input): a credit in the cut-off build is refused (docs/system-model.md section 3);
   the substitution variant adds end-of-life credits only today (section 1), and a co-product
   credit in a shared proxy would be a new kind of credit that its consumers could not see.
   Not decided here: it belongs with the substitution and APOS variants (#51).
3. **The proxy states its co-products and an allocation rule; the build allocates** (chosen):
   the route is written as it is (checked for mass), the co-products are named with registry
   slugs, and the build applies the hierarchy the database applies to datasets.

## Decision

**A proxy with co-products states its whole route.** An estimate proxy (one with a `basis`) may
state `coproducts`: each with its registry slug (`chemical`), its `amount` in kg per kg of the
proxy's substance and its `source`. Its `inputs` are then the route's inputs per kg of the
substance, and on a `mass` or `stoichiometric` basis they make up **1 kg plus the co-products'
mass** (within the ADR 0039 tolerance of 0.001). A proxy with co-products needs a mass or
stoichiometric basis and an `allocation`; the schema refuses `coproducts` without `allocation`
and `basis`, and `allocation` without `coproducts`.

**The allocation follows the hierarchy.** `allocation` states a `method` (`mass` or `economic`),
optional `prices` per kg of the products (by slug, each with value, `<currency>/kg`, year and an
open source, docs/registry.md "Missing prices"), an optional `deviation` and its `source`. The
build (`build_lci.proxy_allocation`) applies step 3 of the hierarchy as it does for datasets:
economic when every product above 1 % of the output mass has a price and the highest over the
lowest price per kg is above 5, else mass; without those prices, mass. Subdivision (step 1) does
not apply to a route of fixed stoichiometry, and no physical relationship of step 2 is clear for
such chemicals; a proxy that needs one states it as a `deviation`. A method the rule does not give
is refused unless the proxy states its `deviation`; economic allocation without the prices of the
major products, prices for a product the proxy does not make, a co-product that is the proxy's
own chemical, and a co-product that is not in the registry are refused (the last one once an
exchange uses the proxy, as ADR 0039 refuses an unregistered `chemical`).

**The proxy stays one activity with one product.** The build multiplies every input by the
proxy's share (`share` = its weight over the sum of the weights: kg under mass allocation, kg
times price under economic) before linking it, in both the cut-off build and the substitution
variant. The co-products are not exported as activities and no consumer links them; a library
producer of a co-product is unaffected.

**The allocation is visible.** The proxy's activity carries `atlas allocation`, `atlas allocation
share` and `atlas coproducts`, its comment states the route, the rule and the share, and each
input's comment the route's amount and the factor; `datapackage.json` adds `allocation` (method,
share, shares, outputs, price ratio, whether it follows the hierarchy) to the proxy's `estimate`;
the `atlas estimate` text of every exchange linked to the proxy says that the route's co-products
take the rest. Everything ADR 0039 marks (the estimate flags, the pedigree and DQR penalty, the
catalog's `estimated`) applies unchanged.

## Consequences

- A substance whose open route has co-products can be estimated from library products instead of
  staying a gap. The first use is hydroquinone (Hock route, acetone co-product) for acrolein-1
  and acrylic-acid-1, added as data in a change of its own after this one.
- The mass check covers the whole route, so a wrong co-product amount fails the build.
- The registry records no prices yet, so the rule gives mass allocation until an open price is
  recorded or stated in the proxy; a proxy whose products differ much in price per kg (a
  hydroquinone over acetone ratio above 5 is plausible) then carries more of the route than an
  economic allocation would give it. The proxy's text states the unknown ratio.
- Registry prices are not read by the proxy (only prices stated in it): a follow-up when the
  registry holds prices.
- Not decided here: a substitution credit for a proxy's co-product (option 2), co-products of a
  `non-mass` proxy, and co-products counted in another unit than kg.
- Related, also open: a proxy has no emissions field, so a route that burns part of its feed
  (its own combustion CO2, as the reforming heat of the synthesis-gas proxy) cannot state that
  emission; adding one changes the proxy schema and needs its own ADR. This ADR adds outputs of
  products only.

## Evidence

- `schemas/lci-mappings.schema.json` `$defs/proxy` (`coproducts`, `allocation`);
  `scripts/build_lci.py` (`_proxy_basis_problem`, `proxy_allocation`, `check_estimate_proxies`,
  `_estimate`, the proxy activities in `build_activities`); `scripts/lci_activities.py`
  (`estimate.allocation`).
- `tests/test_lci_proxy_coproducts.py`: mass allocation of a route, economic allocation above the
  price ratio, the route's mass with its co-products, a method against the rule (refused, or kept
  with a deviation), economic allocation without prices, a stray price, a co-product that is the
  proxy's own chemical or is unregistered, a non-mass basis and a missing allocation.
- [System model](../system-model.md), section 2 (the hierarchy) and section 3 (no credits in the
  cut-off build); [ADR 0039](0039-estimate-proxies-may-name-library-products.md).
