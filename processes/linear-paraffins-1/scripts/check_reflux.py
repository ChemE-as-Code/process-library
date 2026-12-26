# check-script: DESIGN.md D-002 minimum reflux
"""Check column pinch against the published feed compositions."""
from pathlib import Path

import yaml

flows = yaml.safe_load(Path('process/flowsheet.yaml').read_text())
for tag in ('E1', 'R1'):
    feed = next(s for s in flows['streams'] if s['id'] == tag)
    z = feed['state']['design']['composition']['values']
    light = z['HEP'] + z['TOL']
    minimum = 1 / (3 * light)
    print(tag, minimum)
    assert minimum < 2
