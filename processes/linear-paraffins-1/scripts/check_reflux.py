# check-script: DESIGN.md D-002 minimum reflux
"""Check column pinch against the published feed compositions."""
from pathlib import Path

import yaml

flows = yaml.safe_load(Path('process/flowsheet.yaml').read_text())
for tag in ('E1', 'R1'):
    feed = next(s for s in flows['streams'] if s['id'] == tag)
    z = feed['state']['design']['composition']['values']
    light = z['HEP'] + z['TOL']
    # For saturated vapour, y = light at the pinch. Invert y = 4x/(1+3x).
    for phase, x in (("liquid", light), ("vapour", light / (4 - 3 * light))):
        minimum = 1 / (3 * x)
        print(tag, phase, minimum)
        assert minimum < 2
