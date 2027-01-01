# LCA outreach drafts

**Nothing on this page has been sent. A person must approve and send each
pull request, email and post.** Record responses and decisions in
[issue #2042](https://github.com/ChemE-as-Code/process-library/issues/2042).
Keep the review wording consistent with the [library's research preview notice](https://github.com/ChemE-as-Code/process-library#readme).
Make no claim of ISO conformity or independent review.

## Open lists

### IndEcol Dashboard

Proposed pull request introduction for [IndEcol Dashboard](https://github.com/IndEcol/Dashboard#life-cycle-assessment)

> We are the authors of Process Atlas. Would you include our repository under
> Life Cycle Assessment → Data? The entry below explains how readers can check
> the review status of an inventory.

```markdown
#### Process Atlas
[Process Atlas](https://atlas.cheme-as-code.org) links chemical process flowsheets and modelling assumptions to life cycle inventories for Brightway and openLCA. The [open library](https://github.com/ChemE-as-Code/process-library) is a research preview with AI-generated, screening-level data (CC BY 4.0). Each process records its review status in `process.yaml`.
```

### awesome-lca

Proposed pull request introduction for [awesome-lca](https://github.com/alpby/awesome-lca#databases)

> We are the authors of Process Atlas. Would you add this entry to Databases
> under Chemicals and Manufacturing so readers can find the assumptions behind
> each inventory?

```markdown
- **[Process Atlas](https://atlas.cheme-as-code.org)** - Open chemical process flowsheets, assumptions and life cycle inventories with Brightway and openLCA exports. Research preview with AI-generated, screening-level data (CC BY 4.0). See each process's `process.yaml` for its review status.
```

## TRAILCA · January 2027

**To** info@lifecycleinitiative.org

**Subject** Could TRAILCA use Process Atlas to test inventory quality criteria?

Dear Life Cycle Initiative team,

Could you forward this invitation to TRAILCA? We are the authors of
[Process Atlas](https://atlas.cheme-as-code.org), a research preview with
AI-generated, screening-level life cycle inventories licensed under CC BY 4.0.
Each process's `process.yaml` records its review status.

We offer the Atlas as an open test case for evaluating AI-generated inventories.
For example, a reviewer can trace an exchange back to a flowsheet and examine
the assumptions behind it. Which quality criteria would you apply to that
evidence? What gaps should rule out even screening use?

Could you suggest reviewers who could try those criteria on a chemical process
or share our [review request (#1827)](https://github.com/ChemE-as-Code/process-library/issues/1827)
with interested members?

Thank you,

The Process Atlas authors

## Software communities

Hold both drafts until the DOI release, human checks and both import guides
are ready. Include the DOI and links to the guides when sending.

### GreenDelta · openLCA Nexus

Dear GreenDelta team,

We are the authors of [Process Atlas](https://atlas.cheme-as-code.org).
Our free LCI database is a research preview with AI-generated, screening-level
data licensed under CC BY 4.0. Each process's `process.yaml` records its review status.

Would openLCA Nexus consider a free database at this stage? Which package
formats and versions do you accept, and would our openLCA JSON-LD export work?
What documentation, quality checks and review evidence do you require?
How should we provide licence and attribution information? How do you handle
corrections, version updates and links to earlier releases?

### Brightway maintainers

Dear Brightway maintainers,

We are the authors of [Process Atlas](https://atlas.cheme-as-code.org), a
research preview with AI-generated, screening-level LCI data under CC BY 4.0.
Each process's `process.yaml` records its review status.

Could you list our MIT-licensed [cheme-as-code-lci installer in `python/`](https://github.com/ChemE-as-Code/process-library/tree/main/python)
as a Brightway community package? It imports the Atlas workbook into a
Brightway project. Where would you suggest listing it, and what compatibility
tests, documentation and maintenance commitments would you expect?

## Status and blockers

All items track [#2042](https://github.com/ChemE-as-Code/process-library/issues/2042).
Coordinate a single announcement after the DOI release and adapt it to each
channel that accepts it.

| Item | Status | What remains |
| --- | --- | --- |
| IndEcol Dashboard and awesome-lca | **OPEN** | A person must approve and submit each proposal and record both replies. |
| TRAILCA | **OPEN** | A person must send the January invitation and record feedback and reviewer leads for [#1827](https://github.com/ChemE-as-Code/process-library/issues/1827). |
| DOI release | **OPEN** | Publish the first citable LCI release under [#1861](https://github.com/ChemE-as-Code/process-library/issues/1861). |
| Showcase processes | **OPEN** | Select 10–20 processes for a person to check, reusing the [#1966 sample](https://github.com/ChemE-as-Code/process-library/issues/1966) where possible. Record the checks. |
| Brightway import | **OPEN** | Test the released workbook in current Brightway and write a short guide with the tested version. |
| openLCA import | **OPEN** | Test the released JSON-LD package in current openLCA and write a short guide with the tested version. |
| openLCA Nexus and Brightway | **OPEN** | After #1861, the #1966 sample checks and both import guides, contact each team and record requirements and replies. |
| LC Net | **OPEN** | Confirm community news eligibility and deadline for the #1861 announcement. |
| ISIE | **OPEN** | Verify that the life cycle section's announcements and forum are active before posting about #1861. |
| ACLCA | **OPEN** | Ask whether the newsletter accepts external news about #1861. |
| LinkedIn | **OPEN** | Authors to post once #1861 has a DOI. |
| Reddit · r/lifecycleassessment | **OPEN** | Check community rules before a single post asking for criticism of the #1861 release. |
| ask.openLCA | **OPEN** | No announcement. Wait for a relevant question and disclose authorship when answering. |
| GLAD | **OPEN** | Determine node requirements and decide whether to join. |
| Conferences | **OPEN** | Check calls and deadlines for openLCA.conf and the Brightway conference. Choose one or two events for a talk or workshop. |
| ETH Zurich LCA Discussion Forum | **OPEN** | Confirm whether short open-floor talks are still offered before deciding on a proposal. |
