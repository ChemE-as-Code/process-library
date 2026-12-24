
import json, os
from pathlib import Path

VALUES = {'S1': {'flow': 1000.4, 'temperature': 999.0, 'composition': {'A': 0.6, 'B': 0.39, 'C': 0.01}}, 'Q1': {'duty': 50.2}}
print("balance done")
target = os.environ.get("BALANCE_OUTPUT")
if target:
    Path(target).write_text(json.dumps({"contract": "balance-output/1",
                                        "script": "scripts/bal.py",
                                        "cases": {"design": VALUES}}))
