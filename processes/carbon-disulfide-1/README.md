# Carbon disulfide from methane and sulfur

This unreviewed Tier 2 concept supplies industrial liquid CS₂ for chemical synthesis,
including thiamine manufacture. The reference train makes 7.53 t/h at an assumed
99% methane conversion and 99.9% CS₂ recovery. The sales target is at least 99.8%
purity. The balance treats recovered product as pure.

Excess elemental sulfur circulates within the train. Hydrogen sulfide leaves in
acid gas for external Claus recovery. The inventory assigns no sulfur credit.

See [design and evidence](DESIGN.md), [hazards](safety/hazards.md) and
[foreground inventory](lca/inventory.csv). Run `cheme run scripts/balance.py`
for the mass and heat checks. The concept does not size equipment or establish
safe operating conditions.
