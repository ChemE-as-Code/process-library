# Foreground inventory

One kg of screened sand as delivered at the dryer line gate, GLO, 2026.
The local climate result covers fossil burner CO2 alone. Quarrying and delivery,
electricity and gas supply, make-up water and reject disposal lack local backgrounds.
Atlas resolves available backgrounds separately. The inventory includes filterable dust and
dryer NOx (0.1616 kg/h from AP-42 on 10.1 t/h dried). Neither has a local
climate factor. See [D-003 and D-004](../DESIGN.md) for missing emissions and moisture
sensitivity. The generic uncertainty factors exclude structural gaps.

Regenerate from the flowsheet with `cheme assess lca --write`. Only SAND earns
revenue. No credit or allocation is taken for waste. Check the treatment route,
water source and pit inventory before using the dataset in a footprint.

Atlas uses screening proxies for upstream aggregate extraction by wet mass,
demineralised make-up water, fossil pipeline gas and inert landfill of all three
wet or dry wastes. None establishes site-specific quarry energy or disposal practice.
The assumed size split for filter carryover uses filtered mechanical mineral dust
from crushing as an analogue. It cannot predict workplace exposure.

In the local open-background build the generic grid resolves to the German
medium-voltage proxy. This fallback does not select a German site for the design.
