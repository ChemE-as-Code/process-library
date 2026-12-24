| process | script | status | cited | ok | drift | missing | duplicate | known |
|---|---|---|---:|---:|---:|---:|---:|---:|
| p-1 | `scripts/bal.py` | checked | 3 | 3 | 0 | 0 | 0 | 1 |

| process | case | stream | quantity | status | flowsheet | script | deviation | allowed |
|---|---|---|---|---|---:|---:|---:|---:|
| p-1 | design | Q1 | duty | known | 50 | 60 | 10 | 1.3 |

Known deviations (`scripts/balance_known_deviations.yaml`, not failing):

- p-1 design/Q1.duty: pending owner decision, process-library#292
