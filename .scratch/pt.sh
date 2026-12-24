. .scratch/env.sh; export CORE="cheme-as-code[units] @ git+https://github.com/ChemE-as-Code/core.git@$SHA"
ATLAS_REQUIRE_BRIGHTWAY=1 ATLAS_REQUIRE_CORE=1 uv run --python 3.12 --with pytest --with pytest-xdist --with pyyaml --with jsonschema --with openpyxl --with ./python --with bw2calc --with olca-schema==2.6.2 --with multifunctional==1.1.2 --with chemicals==1.5.2 --with "$CORE" pytest -q "$@"
