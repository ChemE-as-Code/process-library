. /data/agents/agent-runner/work/ChemE-as-Code__process-library/issue-1454/.scratch/env.sh
export CORE="cheme-as-code[units] @ git+https://github.com/ChemE-as-Code/core.git@$SHA"
cd $P; cheme fmt | tail -3; cheme validate 2>&1 | tail -4; cheme assess lca --write >/dev/null 2>&1; cd $R
uv run scripts/lca_allocation_notes.py --write 2>&1 | tail -3
git status --short
