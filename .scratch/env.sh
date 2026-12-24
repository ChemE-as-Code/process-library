R=/data/agents/agent-runner/work/ChemE-as-Code__process-library/issue-1454
export TMPDIR=$R/.scratch/tmp TMP=$R/.scratch/tmp TEMP=$R/.scratch/tmp
SHA=b20bbccdba024e847b2f903ddc02fb7f1d056707
P=$R/processes/phosphorus-pentoxide-1
cheme() { uvx --python 3.12 --from "cheme-as-code[props,units,cantera] @ git+https://github.com/ChemE-as-Code/core.git@$SHA" cheme "$@"; }
cd $R
