#!/bin/bash
# The claims registered before any outcome of the short run is seen, from the pushed tip of Markets (the final closing_pieces.py).
set -u
cd /home/user/Markets || exit 9
D=/home/user/markets-data
O=$D/tasks/family-research-20261022/research-union-current/paper-trading-20261123/item50-20261130
FIVE="hump_of_the_line_has_ended hold_state_has_ended other_side_of_CL06_start other_side_of_CL15_start other_side_of_the_programs_start"
ALL=$(GIT_OPTIONAL_LOCKS=0 python3 -c "
from tools.decider import closing_pieces as cp
print(' '.join(c['entry'] for c in cp.claims('/home/user/paper-trading-platform', code_commit='0'*40, artifact_sha256='0'*64, rule_commit='0'*40, run='489')))")
REST=$(for e in $ALL; do case " $FIVE " in *" $e "*) ;; *) echo -n "$e ";; esac; done)
echo "entries in all: $(echo $ALL | wc -w); under run:0489: $(echo $REST | wc -w); under run:1015: $(echo $FIVE | wc -w)"
GIT_OPTIONAL_LOCKS=0 /home/user/out/bin/peak python3 -m tools.decider.closing_pieces register-claims --data $D --run run:0489 --platform /home/user/paper-trading-platform --out $O/claims-run489-s41 --entries $REST; echo "register 0489 EXIT $?"
GIT_OPTIONAL_LOCKS=0 /home/user/out/bin/peak python3 -m tools.decider.closing_pieces register-claims --data $D --run run:1015 --platform /home/user/paper-trading-platform --out $O/claims-run1015-s41 --entries $FIVE; echo "register 1015 EXIT $?"
# the program's own claim, under run:1019: the code commit and the file's sha256 filled in here
mkdir -p $O/claims-run1019-s41
GIT_OPTIONAL_LOCKS=0 python3 - <<'PY'
import json, hashlib, subprocess
from tools.decider.programs import decider_take_where_readable as p
commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
blob = subprocess.run(["git", "show", f"{commit}:{p.CLAIM['artifact_path']}"], capture_output=True, check=True).stdout
c = dict(p.CLAIM, code_commit=commit, artifact_sha256=hashlib.sha256(blob).hexdigest())
open("/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/item50-20261130/claims-run1019-s41/decider_take_where_readable.json", "w").write(json.dumps(c, indent=1))
print("program claim stamped", commit, c["artifact_sha256"])
PY
GIT_OPTIONAL_LOCKS=0 /home/user/out/bin/peak python3 -m tools.kgraph.defend register --data $D --claim-file $O/claims-run1019-s41/decider_take_where_readable.json --run run:1019 > $O/claims-run1019-s41/register-output.txt 2>&1; echo "register 1019 EXIT $?"; tail -3 $O/claims-run1019-s41/register-output.txt | cut -c1-400
GIT_OPTIONAL_LOCKS=0 MARKETS_DATA=$D /home/user/out/bin/peak python3 -m tools.kgraph manifest > /dev/null 2>&1; echo "manifest EXIT $?"
GIT_OPTIONAL_LOCKS=0 MARKETS_DATA=$D /home/user/out/bin/peak python3 -m tools.kgraph check 2>&1 | tail -1
