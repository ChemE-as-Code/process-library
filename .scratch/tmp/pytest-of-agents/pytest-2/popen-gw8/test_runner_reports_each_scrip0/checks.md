| process | check script | status | seconds | published in |
|---|---|---|---:|---|
| p-1 | `scripts/broken.py` | error | 0 | DESIGN.md D-003 |
| p-1 | `scripts/cited.py` | cited | 0 | DESIGN.md D-004 |
| p-1 | `scripts/good.py` | ok | 0 | DESIGN.md D-001 |
| p-1 | `scripts/sub/deep.py` | ok | 0 | DESIGN.md D-002 |
| p-1 | `scripts/unnamed.py` | error | 0 |  |

Failing:

- p-1 `scripts/broken.py`: exit 3: 
- p-1 `scripts/cited.py`: the flowsheet cites this script as a source: it is a balance script (check_balance_scripts.py, ADR 0027), not a check; remove the marker
- p-1 `scripts/unnamed.py`: the check-script marker names no place its numbers are published
