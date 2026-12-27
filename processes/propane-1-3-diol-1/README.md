# 1,3-Propanediol from acrolein

Unreviewed Tier 2 concept for issue #1424. On the assumed 20 kt/a basis, each kg
of distilled diol consumes 1.2003 kg of commercial acrolein and 0.03971 kg of
hydrogen. Water removal dominates the estimated 11.10 kWh/kg steam demand.

[Design decisions and limitations](DESIGN.md) explain the assumed cuts and
the boundary of the [inventory](lca/dataset.yaml). Start with the generated
[BFD](process/BFD.xml) and [PFD](process/PFD.xml). Run
`cheme run scripts/balance.py` and `cheme run scripts/reflux.py` to reproduce
the design calculations. Product quality and safe operating limits remain open.
