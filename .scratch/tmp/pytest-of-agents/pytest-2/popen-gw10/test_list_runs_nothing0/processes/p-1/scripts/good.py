# check-script: DESIGN.md D-001
"""A check."""
import os
from common import VALUE
assert "BALANCE_OUTPUT" not in os.environ
print("Rmin", VALUE)
