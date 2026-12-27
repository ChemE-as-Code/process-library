# Industrial silica sand

Public Tier 2 concept, unreviewed, issue #1529. The generic plant receives loose wet
quarried sand and delivers 10 t/h of screened metallurgical sand for silicon carbide.
The assumed as-shipped assay is 98.5 wt% quartz, 0.5 wt% accessory oxides and 1 wt% water.
Quarrying, delivery, storage and downstream use are outside the calculation.

**Respirable crystalline silica is the main occupational hazard**, especially at the dryer,
screens and transfers. Dust capture in the model does not establish worker protection.
Exposure and control reviews are open. See [OSHA's silica overview](https://www.osha.gov/silica-crystalline).

[Design and assumptions](DESIGN.md) · [Block diagram](process/BFD.xml) ·
[Process diagram](process/PFD.xml) · [Foreground inventory](lca/README.md)

Run `cheme run scripts/balance.py` for cake moisture sensitivity. After any change reconcile
the assumed stream values against the script, then regenerate with `cheme process build`
and `cheme assess lca --write`. This entry has no engineering sign-off.
