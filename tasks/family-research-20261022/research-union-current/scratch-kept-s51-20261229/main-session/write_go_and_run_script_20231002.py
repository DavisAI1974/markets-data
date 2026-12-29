"""Fifty-first session. Writes the go file of the one run of the calculations alone of the WIDENED real-time ROOT on trade day
2023-10-02, and the script that makes the run and its compare. Usage: python3 -I write_go_and_run_script_20231002.py <Markets tip> "<what stood before it>"
Writes two files; runs nothing."""
import json, sys
from pathlib import Path

tip, before = sys.argv[1], sys.argv[2]
DATA = Path("/home/user/markets-data")
name = "go-20261229-the-widened-real-time-root-the-calculations-alone-trade-day-20231002.json"
go = {
 "go_id": "go-the-widened-real-time-root-the-calculations-alone-trade-day-20231002-20261229-session51",
 "given_by": "Greg",
 "his_words": "And go for the rest too",
 "his_words_beside_it": [
  "Yes go ahead with the join, thinking is down",
  "(d) THE MAIN SESSION holds the widened version to the stored layers of trade day 2023-10-02: one run of the calculations alone and its compare, no trader, no trade, under a go file for that mode; it shows what no builder's check can: equality on a trade day no builder opened.",
  "And we need to remember that whatever doesn't work right or doesn't work or do what we want it to doesn't make it wrong or killed, it just means we have to adjust things. I would be surprised if everything works perfectly and that's ok. It just highlights what needs attention. We won't stop the run for things like that unless it completely malfunctions"
 ],
 "given_at": "2026-12-29 (UTC)",
 "what_it_is_for": ("THE WIDENED REAL-TIME ROOT HELD TO THE STORED LAYERS OF TRADE DAY 2023-10-02: ONE run of tools.decider.real_time_feed (Markets " + tip + ") in mode facts-only on the session's machine over the whole trade day "
   "(18:00 Eastern of 2023-10-01 to 17:00 Eastern of 2023-10-02; 819,783 rows of the gate), from a folder that holds only the trade day's row files and book picture files, the calculations already made blind to it; "
   "NO TRADER, NO TRADE, no decider, no order, no result figure: it makes a line for no trade. After it, tools.decider.real_time_compare: everything made against the three stored layers (stack-lines, stack-calls, stack-closes) and the rest the compare holds. "
   "WHAT IT CAN SHOW THAT IS NOT ALREADY SHOWN: equality of the widened version (all ten ways out, every kind of call, the 51 forms of the count, all 317 members) on a trade day no builder of the widening opened; the builders' checks were on trade days 2023-10-03 and 2023-10-17 only. "
   "WHAT STOOD BEFORE IT: " + before + " "
   "WHAT HIS WORDS ANSWERED: the main session's message that named, after the join, the 250 members, one reviewer's read with its audit, and this one run with its compare (the decisions file, fifty-first session, the entry \"AND GO FOR THE REST TOO\" and its mark). "
   "NOT in this go: the mode with-the-trader; the mode the-book-alone; a second run; any other trade day; trade day 2023-10-18 or 2023-10-16; a decider; AWS, Frankie, Granite, a pod, the swarm, the token test; anything to the trunk."),
 "allows": {"program": "tools.decider.real_time_feed", "trade_day": "2023-10-02",
            "stretch": {"from_ns": 1696197600000000000, "to_ns": 1696280400000000000}, "answers": False},
 "runs_allowed_by_mode": {"facts-only": 1},
 "written_by": "the main session (session_017eY1WQrRpDxbipCkWxqFjF), on his words above; record: tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md, fifty-first session; his page: tasks/family-research-20261022/research-union-current/DROP_IN_FIFTY_FIRST_SESSION_20261227.md, work 0 (d)"
}
p = DATA / "paper-trading" / "go" / name
p.write_text(json.dumps(go, indent=1, ensure_ascii=False) + "\n")
folder = DATA / "paper-trading" / "the-widened-real-time-root-on-trade-day-20231002-20261229"
folder.mkdir(exist_ok=True)
(folder / "run_the_one_run_and_its_compare.sh").write_text(f"""export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
# Fifty-first session. ONE run of the calculations alone of the widened real-time ROOT (Markets {tip}) on trade day 2023-10-02, then its compare.
# Over 4,000 MB measured on the build days: BOTH locks for the run; the compare (2,217 MB measured) under the heavy lock.
cd /home/user/Markets || exit 2
[ "$(git rev-parse HEAD)" = "{tip}" ] || {{ echo "Markets is not at {tip}"; exit 2; }}
[ -z "$(git status --porcelain)" ] || {{ echo "Markets working copy is not clean"; exit 2; }}
O=/home/user/out/s51/run-20231002; mkdir -p $O
GO={p}
L=/home/user/tmp-pytest; PEAK=/home/user/out/bin/peak
log=$O/run-facts-only.txt
flock $L/heavy.lock flock $L/research.lock $PEAK python3 -m tools.decider.real_time_feed --rows /home/user/out/s51/wall/20231002 --trade-day 2023-10-02 --from-ns 1696197600000000000 --to-ns 1696280400000000000 --expect-rows 819783 --mode facts-only --out $O/facts --go $GO --platform /home/user/paper-trading-platform > $log 2>&1
rc=$?; echo "EXIT=$rc $(date -u +%FT%TZ)" >> $log
[ $rc -ne 0 ] && {{ echo "the run stopped: EXIT=$rc"; exit 1; }}
log=$O/compare.txt
flock $L/heavy.lock $PEAK python3 -m tools.decider.real_time_compare --run $O/facts --stored /home/user/out/rows/20231002 --out $O/compare > $log 2>&1
echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
""")
print(p); print(folder / "run_the_one_run_and_its_compare.sh")
