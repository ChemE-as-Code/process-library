set -e
R=/data/agents/agent-runner/work/ChemE-as-Code__process-library/issue-1478; export TMPDIR=$R/.scratch/tmp; cd $R/processes/bioethanol-sugarcane-1
BALANCE_OUTPUT=$R/.scratch/bal.json /tmp/c1478.sh run scripts/balance.py > $R/.scratch/bal.txt
cd $R; python3 .scratch/gen.py; python3 .scratch/rx.py $(grep -oE 'kJ/kg, [0-9]+ kJ/kmol' .scratch/bal.txt | grep -oE '[0-9]+')
cd processes/bioethanol-sugarcane-1; /tmp/c1478.sh process propagate --fill 2>&1 | tail -${1:-40}
