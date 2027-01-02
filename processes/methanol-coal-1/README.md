# Methanol from coal gasification

Concept, Tier 2, unreviewed. At the ASSUMED 225 t/h design rate,
one kg of Grade AA methanol (CAS 67-56-1) requires 1.151 kg of delivered
coal. Direct fossil CO₂ is 1.447 kg, including 1.410 kg from cold methanol
washing and the balance from burning the synthesis purge. No capture.

[Block diagram](process/BFD.xml) · [Process diagram](process/PFD.xml) ·
[Decisions and sources](DESIGN.md) · [Inventory](lca/inventory.csv)

The [balance](scripts/balance.py) checks each step for mass and C, H, O,
N, S and Si closure. Run `cheme run scripts/balance.py` from this folder.
The [flowsheet](process/flowsheet.yaml) includes the recycle explicitly.

**ASSUMED** coal assay, gas yield, complete sulfur removal, pure oxygen,
ideal condensation and distillation, internal steam supply and site power.
**OPEN** actual coal and slag tests, gas cleanup guarantees, AA impurity
limits, catalyst life, solvent makeup, wastewater composition, heat recovery
and cooling loads. The inventory excludes these unresolved burdens.
Use for screening only. No site performance or full footprint is claimed.
