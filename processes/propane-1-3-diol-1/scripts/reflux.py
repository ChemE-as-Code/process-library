# check-script: DESIGN.md D-003 (binary reflux screens)
"""Saturated liquid pinch, constant relative volatility. ASSUMED in D-003."""
from balance import MW, balance

streams, _ = balance()
for feed, light, alpha, xd, reflux in [
    ("E", "AC", 50, 1/(1+0.03*MW["AC"]/MW["W"]), 1),
    ("P", "PDO", 3, 1, 2),
]:
    amounts = {k: w/MW[k] for k, w in streams[feed]["composition"].items()}
    x = amounts[light]/sum(amounts.values())
    y = alpha*x/(1+(alpha-1)*x)
    minimum = (xd-y)/(y-x)
    print(feed, minimum, reflux/minimum)
    assert 0 < 1.25*minimum < reflux
