# FOSSEE DWSIM comparisons

Of the 75 product matches to 45 library processes in the #3079 list (commit
e67d86eb1), 12 support a fresh feed comparison, 17 support only a chemistry check
and 46 are unusable. See [the screen](candidates.yaml) and [attribution](NOTICE.md).
No. 44 is an access exclusion. Its published archive link redirects to a self-redirecting
URL. Its model fields remain OPEN. The other 74 checks use the saved XML, without
executing third-party code or rerunning the solver.

## Checking a model locally

Run `python3 verify.py /path/to/Flowsheet.dwxmz` here with PyYAML installed.
Supply the inner simulation file, compressed or plain XML. Its digest selects the
record. The check covers package references, saved calculation flags, boundary mass,
outlet rate and the cited ratio where applicable. Route, recycle interpretation,
scale class and verdict are engineering judgements.

## Reading the screen

Each record identifies the catalogue number, title, proposer, project link and, when
available, SHA-256 of the simulation file inside the project archive. Use the project's
full download link, respect the site's crawl delay and keep files outside version control.
For a compressed simulation read its inner XML. Join SimulationObjects to GraphicObjects
by Name. The outlet is the graphic Tag. No. 26 uses S7 on the rigorous branch
(the pilot called this Bottoms-B). The other branch is excluded from its scale.

- Rate is the whole named outlet in t/h, phase 0 massflow in kg/s times 3.6. For a
  missing final product the reason identifies a proxy such as reaction effluent.
  Scale is a screening judgement, ASSUMED industrial for 1–500 t/h unless the model
  is a duplicated teaching exercise or a reactor demonstration. Extreme nominal bases
  and small examples are classed didactic. This does not certify plant realism.
- Packages are those referenced by simulation objects. PFR and CSTR denote kinetic
  models, Gibbs denotes equilibrium. Empty lists mean no corresponding native block
  identified. CAPE-OPEN internals can be opaque. Utilities list selected heat transfer,
  column and shaft equipment. Neither package selection nor equipment presence establishes
  reliable heat duties. The comparisons use material rates only.
- Convergence means saved Calculated flags on non-energy objects and Converged on
  material recycle blocks. A false recycle flag gives no, incomplete calculation gives
  OPEN. Check mass independently over **all** material streams lacking an upstream
  (input) or downstream (output) connection, including utility streams and parallel
  trains. ASSUMED tolerance is 0.1% of total input. A missing rate or zero input makes
  the test OPEN. Total mass can hide component errors or be dominated by utilities.
- Closed means the model returns the material through a solved loop. An explicit
  external return, unreturned recovery stream, failed recycle or tear mismatch above
  an ASSUMED 1% of inlet flow (absolute floor 0.00001 kg/s) counts as open.
  Once-through means no loop identified. Route compares chemistry and major sections
  with the process DESIGN.md or LCA technology description. A matching title alone
  cannot establish a common boundary.
- A usable case needs industrial scale, compatible route, solved closed recycle,
  mass closure, a library inventory and a separable feed and product basis. For isolated
  products use an ASSUMED 98 wt% minimum. Stoichiometry-only retains matching reactions
  with calculated, balanced streams but inadequate recovery, grade, scale or inventory
  for comparison. Remaining exclusions include different routes and unverified balances.

## Protocol

We selected [pairs](pairs.yaml) and [bands](bands.yaml) before computing the
first result. Screening exposed external flows, pilot values and some library rates
before freezing. Blind refers to design independence only. The ethylbenzene design
documents its earlier blind check in D-022. Model comparisons are not plant validation.

For each pair divide the named fresh feed by the named product stream on a mass
basis. Use the specified component in mixed feeds for Nos. 63 and 182. Library
expressions use the unallocated plant column in `processes/<id>/lca/inventory.csv`.
Each external ratio is rounded to six decimal places and cited directly. No stream
tables are needed. Run `python3 compare.py` here with PyYAML and jsonschema installed
to regenerate the results or add `--check` to test freshness.

## Result and audit trail

[Eight ratios agree, two differ and two have large differences](comparison.md).
Both large differences involve material leaving outside the selected product stream.
The result is sensitive to recovery and product definition, even when total mass closes.

The sandbox rejected the Git index write and the approval request failed. The first
calculation therefore **lacks the prior commit required by ADR 0080**. After that
calculation we recorded these SHA-256 digests before appending explanations. They
identify the inputs but cannot prove commit order. To recover the original pairs bytes,
stop immediately before the line beginning `# Added after`.

- pairs.yaml `9521678626f043184de48164ae2a5af6d10d2655b1e7fe46986ddb6722ab6784`
- bands.yaml `45b9c750cb88c885b85a5dbd02ffcf49898abd51ca7e8a6accab600615b4a487`
