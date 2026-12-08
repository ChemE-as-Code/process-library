# Deployments: where processes run

`deployments/<id>.yaml` records real plants of one product or process: who runs each, where, by
which route, at what stated capacity and status, with the sources
([ADR 0045](adr/0045-deployment-records.md)). The schema is
`schemas/deployments.schema.json`; the catalog build checks every file and writes
`deployments.json`.

!!! warning "A sample, not a census"
    A file lists some documented plants. A plant that is missing is not evidence that it does not
    exist, and the number of records is not a market figure. A status holds as of its sources'
    dates; announced is not built, and built is not operating.

## A record

```yaml
schema: cheme-as-code/deployments/v1
id: bio-ethylene                  # the file name
title: Ethylene from bio-ethanol
processes: [bio-ethylene-1]       # library processes making the same product
issue: 635                        # the process or candidate issue
plants:
  - id: example-co-rotterdam
    operator: Example Co
    site: {name: Rotterdam, country: NL}
    route: catalytic dehydration of sugarcane ethanol
    same_route_as: [bio-ethylene-1]   # only where the route is the design's
    capacity: {value: 100000, unit: t/a, product: ethylene}   # as stated, never converted
    status: under-construction    # announced, fid, under-construction, commissioning,
                                  # operating, idled, decommissioned, cancelled
    dates: {fid: "2024-07"}
    scale: commercial             # commercial, demonstration, pilot
    confidence: medium
    sources:
      - url: https://example.com/news
        kind: company             # registry, permit, funding, company, licensor, press
        published: "2024-07"
        retrieved: "2026-12-08"
        supports: [operator, site, route, capacity, status, scale, fid]
```

## Rules

- **Facts only, in our own words, each cited.** No article text, tables or figures
  ([Contributing](contributing.md)). Every stated fact appears in the `supports` of a source.
- **Companies, not people.** No personal data.
- **Route.** A process folder is one route; a file may list plants of other routes to the same
  product. `same_route_as` marks the plants that use a folder's main conversion route; without it,
  nothing is claimed.
- **Confidence** is capped by the sources: `high` needs a registry, permit or funding record, or
  two different sites of which one is press; `medium` the operator's or licensor's own page; one
  press site alone is `low`.
- **Staleness.** `deployments.json` gives each plant `status_as_of`, the newest publication among
  the sources for its status (the retrieval date of an undated page), and `stale_after`, a year
  later. To re-check, add the newer source, or update `retrieved` on an undated page.
- **One record per plant.** A plant that runs several processes is recorded once and names the
  others in `also_processes`; `deployments.json` lists it in each, marked `recorded_in`.

## Where to look

In order of reliability: facility registries and permits (EU Industrial Emissions Portal, EU ETS,
US EPA, Global Energy Monitor), public funding records (EU Innovation Fund, CORDIS, DOE), the
operator's or licensor's announcements, then trade press as a lead. Read the page you cite.
