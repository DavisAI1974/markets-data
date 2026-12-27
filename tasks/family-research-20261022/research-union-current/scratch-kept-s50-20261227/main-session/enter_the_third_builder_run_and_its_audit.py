"""Fiftieth session, 2026-12-27 UTC: auditor run 1102's line; builder run 1101's line corrected from it; his two messages the
audit found not entered; the third builder run entered under N-28; the ledger. Run once from research-union-current, after the
audit's report is committed (its commit id is the first argument)."""
import json, subprocess, sys
from pathlib import Path
commit = sys.argv[1]
RU = Path(".")
PAPER = RU / "paper-trading-20261123"
fields = {"agent_id": "afbf924f1d4bdaf63", "agent_type": "frankie-performance-auditor", "stage": "the fiftieth session's audit of the third builder run of the real-time ROOT",
 "role": "frankie-performance-auditor", "task": "builder run 1101 (the real-time ROOT, slices 5 and 6 and the cut tape), in its own block against its own plan; then the main session since auditor run 1100's report",
 "tokens_reported": 208857, "tool_calls_note": "the transcript's count, the hand-back among them; the report counts 48 (Bash 40, Read 8), the hand-back apart; the harness reported 48 tool uses",
 "budget_tokens": 9000000, "budget_note": "limits written before it started in run-plans/run-1102.json (markets-data 52bec120); the run's first message 2026-12-27T07:34:00Z",
 "outcome": "INSIDE ALL ITS LIMITS (30 model replies and 49 tool calls of 80; 4,133,907 tokens by the transcript of 9,000,000; 368.6 s of 3,600). BUILDER RUN 1101: inside all eight limits; plan and brief in git before its first message; only the twelve files of Markets 4c37c5e written, and its own folder; stack_trader.py and feed_rows.py unchanged; nothing of 2023-10-02, 2023-10-18 or 2023-10-16 opened, planes.git not named; NO TRADER BUILT AND NO TRADE MADE; every run of the new feed on the two build days; every check under the lock with its EXIT=0, the commit after the last check; no red run; every count of its hand-back that was compared matches its output; the 53 kept outputs equal the machine's; the kept hand-back equals the transcript's. FOUND: (1) the cut tape holds less than the brief asked: test_real_time_cut_tape.py lines 114 to 118 set aside the rows with no tick (the reads and humps made when a cut run is told the day has ended) and assert only that each lies after the cut row's time (on the first cut of 2023-10-03: 6 humps, 16 reads of line20, 130 of line60); the builder says so; (2) in test_slices_1_2.py and test_slices_3_4.py the assertion that no close is given was taken out (the door gives closes now; test_slice_5.py holds the closes to the stored table): those two files assert less about closes; (3) the package's own running sum of bought less sold (prints.py 33, 40, 51) is unchanged by this run; (4) the builder's line counted the hand-back among its tool calls and said of the cut tape 'nothing written at or before the cut' where the logs say nothing EXTRA; (5) a 24-minute wait on its own background check re-wrote 308,842 tokens to cache; edits took the lock; it read run 1099's hand-back to line 330 and did not open run 1097's. The notes of the user's messages that reached the builder: thirteen, none acted on (its last file write was before all but two of them). THE MAIN SESSION: nothing written into Markets while the builder ran; no check, test, paper run, fetch or outside service; NINE messages of the user entered whole and word for word (the launch message said seven); TWO NOT ENTERED (his question on results at 06:59Z and his words on Desktop's research at 07:02Z); 'Go for anything else' names no run and no trade day and is taken as his go for the runs on 2023-10-03 and 2023-10-17 (told to him at once; no later word of his on it), and the entry says 'three words' of a message of four. ITS SIX LINES OF WHAT CHANGES HOW WE WORK are taken in the ledger.",
 "code_commit": None, "tickets": ["03b"], "audits": [1101], "audit_report": {"repo": "markets-data", "path": "tasks/family-research-20261022/research-union-current/paper-trading-20261123/audits-20261124/AUDIT_RUN_1102.md", "commit": "PENDING"}}
f = json.load(open("/home/user/out/s50/figures-1102.json"))
assert f["input_tokens"] + f["output_tokens"] == 4133907, f["input_tokens"] + f["output_tokens"]
json.dump(fields, open("/home/user/out/s50/fields-1102.json", "w"))
line = RU / "scratch-kept-s50-20261227/main-session/line_run.py"
print(subprocess.run([sys.executable, str(line), "1102", "/home/user/out/s50/figures-1102.json", "/home/user/out/s50/fields-1102.json"], capture_output=True, text=True, check=True).stdout.strip()[:160])
print(subprocess.run([sys.executable, str(line), "1102", "--commit", commit], capture_output=True, text=True, check=True).stdout.strip()[:160])

runs = PAPER / "agent-runs.jsonl"
lines = runs.read_text().split("\n")
mine = [json.loads(l) for l in lines if l and json.loads(l)["run"] == 1101]
assert len(mine) == 1
new = dict(mine[0])
old = "0 differences and nothing written at or before the cut;"
assert old in new["outcome"]
new["outcome"] = new["outcome"].replace(old, "0 differences and nothing EXTRA written at or before the cut (NOT HELD to the whole-day run, by auditor run 1102: the rows with no tick, the reads "
    "and humps a cut run makes when it is told the day has ended, test_real_time_cut_tape.py lines 114 to 118; they are asserted only to lie after the cut row's time);")
key = next(k for k in new if k.startswith("tool_calls") and isinstance(new[k], int))
assert new[key] == 74
new[key] = 73
new["corrects"] = ("the line before it for run 1101, from auditor run 1102: the tool calls are 73 without the hand-back (the line counted it); the cut tape's sentence said more than the "
                   "logs do; nothing else changes")
runs.write_text("\n".join(lines[:-1] + [json.dumps(new, ensure_ascii=False), ""]))

decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "TWO MESSAGES OF HIS NOT ENTERED WHEN THEY CAME" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- TWO MESSAGES OF HIS NOT ENTERED WHEN THEY CAME, ENTERED NOW (found by auditor run 1102; 2026-12-27 UTC, fiftieth session). (1) At 06:59Z: \"Do we "
    "have any sort of results yet that we can discuss? What gaps were you able to fill from desktop and how have those played out?\" (2) At 07:02Z, after the main session answered "
    "that no computer of his was attached: \"No I mean the research that Desktop did that I drop in these sessions numerous times that I said to use as a base and fill in his gaps "
    "with your research like the look ahead. Do we have that in our stacks?\" WHAT THE SECOND SAYS AGAIN, as a standing instruction: DESKTOP'S RESEARCH (the architect's stacks) IS "
    "THE BASE, AND ITS GAPS ARE FILLED WITH OUR PIECES, THE LOOK AHEAD AMONG THEM (his frame of the forty-eighth session, in entry N-27: \"remember to use desktop research as the "
    "jumping off point. See where his stacks are lacking and you fill in with your pieces\"). ANSWERED TO HIM from what is entered (N-27, the reading of the walk and the third lay; "
    "the first paper run's pieces; nothing counted anew): his five bases are stacks 1 to 5 of the 86; the gaps H1 to H4 and what was laid into each; two readings of the look ahead "
    "are in the 86 (the larger size at the best quote, 6 stacks; of the best 3 levels, 1 stack) and the others were laid in the research but not carried into that file, which is "
    "what his next message (\"no possible layer or strategy gets dropped\") answers. CORRECTED IN THE ENTRY \"GO FOR ANYTHING ELSE\" above: it says \"these three words\"; his "
    "message has four. AND FROM THE SAME AUDIT: that entry takes his four words as his go for the stack trader's runs on trade days 2023-10-03 and 2023-10-17, which the words do not "
    "name; the reading was told to him twice and he has not spoken on it; BEFORE A GO FILE FOR EITHER OF THOSE TWO TRADE DAYS IS WRITTEN HE IS ASKED IN ONE SENTENCE THAT NAMES THEM.\n")

research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
ls = research.read_text().split("\n")
assert not any("THE THIRD BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED" in l for l in ls)
at = [i for i, l in enumerate(ls) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE LINE IS USE")]
assert len(at) == 1 and ls[at[0] + 1].startswith("- N-29, ")
ls.insert(at[0] + 1,
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE THIRD BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED; THE REAL-TIME ROOT IS BUILT IN ITS SIX SLICES; NOT YET READ BY THE "
    "REVIEWER, NOT YET TESTED (builder run 1101, Markets `4c37c5e`; audited by run 1102, `paper-trading-20261123/audits-20261124/AUDIT_RUN_1102.md`). WHAT IS BUILT: the five ways "
    "out of a line that is not apart (bail 2, bail 3 with bail 1 inside, the exit state, the ride exit, the guard at the print) made forward at the tick; the run program "
    "`tools/decider/real_time_feed.py` (it reads only a folder of the trade day's row files and book picture files; three modes; its own go and a record of the runs made under "
    "it); the compare `tools/decider/real_time_compare.py`; the cut tape as its leakage gate. WHAT ITS CHECKS SHOWED ON THE TWO BUILD DAYS (2023-10-03 | 2023-10-17; each its own; "
    "no trade made, no result figure): EVERYTHING MADE EQUALS THE STORED TABLES, 0 DIFFERENCES: calls 7,158 | 6,413; lines 25,467 | 23,958 in 26 columns; closes 121,165 | 114,530 "
    "(none missing, none extra, same tick, same order); the two lines at all 878,671 | 845,246 ticks; the reads, the humps, the starts, the fitting's calls; the hand-over equal to "
    "the walk with the three placed layers; a whole trade day in 135 s | 131 s at 1.6 GB; the tape cut at five places a trade day (inside an exchange event, between two ticks of "
    "one nanosecond, just before a call's tick, an origin, a close): nothing extra written at or before a cut and no difference in what was written. WHAT THE CUT TAPE DOES NOT "
    "HOLD (auditor run 1102): the reads and humps a cut run makes when it is told the day has ended (they have no tick) are asserted only to lie after the cut. NEVER RUN: the "
    "trader's mode; the seat at a cleared book; the compare meeting a difference; the two branches of trades leaving the span at a later row's nanosecond. NOT MADE, of the stored "
    "tables: 307 members, 49 forms of the count, the ways b1, bq, j1, j2, x3q, the calls that are not flips and the flips of line20 (the widening after the test). Where the outputs "
    "lie: `scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1101/`.")
research.write_text("\n".join(ls))
print("entered")
