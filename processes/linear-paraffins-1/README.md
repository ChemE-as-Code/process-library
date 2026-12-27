# C10–C13 linear paraffins from kerosene

This unreviewed concept supplies the paraffin feed for linear-alkylbenzene-1.
At 30 t/h of refinery kerosene it predicts 11.22 t/h of extract and 18.79 t/h
of raffinate, including solvent slip. All normal paraffins are represented by
n-dodecane. Sulfur tolerance and the real feed carbon distribution need
verification before using the result for process selection.

See [design and evidence](DESIGN.md), the [balance](scripts/paraffin_balance.py)
and [inventory basis](lca/README.md). Run `cheme run scripts/paraffin_balance.py`
and `cheme run scripts/check_reflux.py` from this folder. Rebuild the diagrams
with `cheme process build` and the inventory with `cheme assess lca --write`.
