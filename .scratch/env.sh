export R=/data/agents/agent-runner/work/ChemE-as-Code__process-library/issue-1478
export TMPDIR=$R/.scratch/tmp; mkdir -p $TMPDIR
export CORE="cheme-as-code[props,units,cantera] @ git+https://github.com/ChemE-as-Code/core.git@b20bbccdba024e847b2f903ddc02fb7f1d056707"
cheme(){ uvx --python 3.12 --from "$CORE" cheme "$@"; }
cd $R/processes/bioethanol-sugarcane-1
