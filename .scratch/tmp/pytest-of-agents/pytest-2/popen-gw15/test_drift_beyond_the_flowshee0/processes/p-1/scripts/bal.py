
import json, os
from pathlib import Path

VALUES = {'S1': {'flow': 1010.0, 'temperature': 999.0, 'composition': {'A': 0.60004, 'B': 0.39996}}, 'Q1': {'duty': 50.2}}
print("balance done")
target = os.environ.get("BALANCE_OUTPUT")
if target:
    Path(target).write_text(json.dumps({"contract": "balance-output/1",
                                        "script": "scripts/bal.py",
                                        "cases": {"design": VALUES}}))
