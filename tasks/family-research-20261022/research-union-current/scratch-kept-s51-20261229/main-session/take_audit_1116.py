"""Fifty-first session: auditor run 1116's line, and its eight lines of what changes how we work taken into the records. Run once, after keep_run.py kept the report."""
import json, pathlib, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
D = U.parents[2]
PAPER = U / "paper-trading-20261123"
figs = json.loads(pathlib.Path("/home/user/out/s51/figures-1116.json").read_text())
tokens = figs["input_tokens"] + figs["output_tokens"]
plan = json.loads((PAPER / "run-plans/run-1116.json").read_text())
inside = figs["model_replies"] <= plan["max_model_calls"] and 47 <= plan["max_tool_calls"] and tokens <= plan["max_tokens"] and figs["wall_clock_ms"]/1000 <= plan["max_wall_clock_s"]
NOT_READ = ("THREE STORED PROGRAMS THE BRIEF NAMED WERE NEVER OPENED BY THE REVIEWER AND ITS REPORT DOES NOT SAY SO: `root/swing_candidates.py` (496 lines), `root/crypto_ng_tick.py` (833) and `root/tape.py` (263); "
            "`root_real_time/starts.py` says it holds the statements of `root.swing_candidates.new_prices` and `root.swing_lows.the_starts` and only `swing_lows.py` of the two was read")
fields = {"agent_id": "a452e002c8136a43a", "agent_type": "frankie-performance-auditor", "stage": "the fifty-first session's audit of the reviewer's one read of the widening", "role": "frankie-performance-auditor",
 "task": plan["task"], "tokens_reported": 211506, "tool_calls": 47,
 "tool_calls_note": f"47 without the hand-back (Read 3, Bash 44, by its own report, two of the Bash calls sent again after a message from the main session arrived; the harness reported 47 tool uses); the transcript's count is {figs['tool_calls']}",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1116.json; the run's first message " + figs["started_at"] + "; one message was sent to it while it worked (a correction of the run's start time in its launch message)",
 "outcome": ("INSIDE ALL ITS LIMITS" if inside else "OVER A LIMIT") + f" ({figs['model_replies']} model replies of {plan['max_model_calls']} and 47 tool calls of {plan['max_tool_calls']}; {tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}). "
   f"ITS REPORT, kept word for word as audits-20261124/AUDIT_RUN_1116.md (equal to the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}): reviewer run 1115 inside every limit, read only, nothing of 2023-10-02, 2023-10-18 or 2023-10-16 and no program of ours; "
   + NOT_READ + "; the builders' check outputs the brief named were listed and not opened (it read /home/user/out/r1113/outputs, equal to the kept copies); its context was summarized once and it read the package and both programs again after; every cited line of (A) and B-1 to B-10 holds; in B-11 `members.py:1` is not stale. "
   "THE MAIN SESSION: the go file was in git and pushed (10:30:13, 10:30:16.8) before the run script was called (10:30:22.6) and the run's line written (10:30:45); all byte copies equal git; nothing written into Markets; trade day 2023-10-02 was fetched and unpacked before the reviewer was back; "
   "four python reads of run results and row files ran without `peak` and one command without the export line; a search of the feed's copy and the use of `read_go` were not named in the ledger; the go file's fourth quote is the page's sentence, not words he wrote for this; the launch message's \"about 11:00\" was wrong. Its eight lines are taken.",
 "tickets": plan.get("tickets", ["03b"])}
f = pathlib.Path("/home/user/out/s51/fields-1116.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(U / "scratch-kept-s51-20261229/main-session/line_run.py"), "1116", "/home/user/out/s51/figures-1116.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
# 1. the reviewer's line says what was not read
p = PAPER / "agent-runs.jsonl"; lines = p.read_text().split("\n"); n = 0
for i, l in enumerate(lines):
    if l.startswith('{"run": 1115,'):
        d = json.loads(l)
        d["outcome"] += (" CORRECTED 2026-12-29 BY AUDITOR RUN 1116: \"held statement for statement to the stored programs\" holds for the stored programs it opened; " + NOT_READ
                         + "; the builders' check outputs of the five runs were listed and not opened; in its B-11, `members.py:1` is not a stale count (that module holds the ten and the members of the forms).")
        lines[i] = json.dumps(d, ensure_ascii=False); n += 1
assert n == 1; p.write_text("\n".join(lines))
# 1. the entry N-28
a = U / "ALL_RESEARCH_IN_ONE_PLACE.md"; t = a.read_text()
old = "statement for statement against the stored programs and found NOTHING THAT MUST BE MENDED before this run"
assert t.count(old) == 1
t = t.replace(old, old + " (CORRECTED 2026-12-29 by auditor run 1116: against the stored programs it OPENED; three the brief named were never opened and its report does not say so: `root/swing_candidates.py`, `root/crypto_ng_tick.py`, `root/tape.py`; "
   "the package's starts say they hold the statements of `swing_candidates.new_prices`; what stands for those today is the compare on three trade days, 0 differences in the starts, not a read; whether a short read of the three is made is put to him)")
a.write_text(t)
# the run's README: the go file's fourth quote
k = D / "paper-trading/the-widened-real-time-root-on-trade-day-20231002-20261229/README.md"
k.write_text(k.read_text() + "\nA MARK ON THE GO FILE (auditor run 1116, 2026-12-29): under `his_words_beside_it` the sentence beginning \"(d) THE MAIN SESSION holds the widened version\" is a sentence of the session's page, "
   "which he gave as his first message; it is not a sentence he wrote for this run. The go file is not changed (its sha256 stands in the record of its one run).\n")
# 2, 3, 4, 5, 6, 7, 8: the head
h = PAPER / "run-plans/briefs-s51-20261229/head.md"
h.write_text(h.read_text().rstrip("\n") + "\n\n- ADDED 2026-12-29 UTC FROM AUDITOR RUN 1116: (1) A REVIEWER'S (OR ANY READER'S) LIST OF WHAT IT READ NAMES EVERY FILE ITS BRIEF LISTED THAT IT DID NOT OPEN, under its departures, and says where a file was read in part or with lines cut; "
   "the main session holds that list against the brief's own list before it writes the read into the run's line or a finding (reviewer run 1115 never opened three stored programs its brief named and did not say so). "
   "(2) WHICH `CLAUDE.md` AN AGENT'S CONTEXT CARRIES IS CHECKED, NOT ASSUMED: runs 1111, 1113 and 1117 carried the old one of 2026-11-16, run 1115 the current one; an agent says in its hand-back which it carried (its date line) and reads the byte copy the launch message names where the two differ. "
   "(3) THE MAIN SESSION'S OWN python reads of run results and stored rows go under `/home/user/out/bin/peak`, and every command of its own begins with the export line. "
   "(4) EVERY SEARCH OR USE OF A PROGRAM BY THE MAIN SESSION (a grep of a program's copy, a call of the platform's `read_go`) is named in the ledger in the next commit. "
   "(5) A GO FILE'S FIELDS FOR HIS WORDS HOLD ONLY WORDS HE WROTE; a sentence of a session's page goes in a field named as the page's. "
   "(6) A TIME GIVEN IN A LAUNCH MESSAGE is taken from `date -u` or the transcript, never estimated. "
   "(7) A WHOLE SKILL LOADED FOR A FEW FIGURES is weighed against the room left in the context (the `claude-api` skill put 117,608 characters into the main session and it was compacted a minute later).\n")
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: AUDITOR RUN 1116 IS BACK ON THE REVIEWER'S READ; ITS EIGHT LINES ARE TAKEN (2026-12-29 UTC).** Kept word for word: `paper-trading-20261123/audits-20261124/AUDIT_RUN_1116.md`. " + fields["outcome"]
   + " TAKEN, each in this commit (by `scratch-kept-s51-20261229/main-session/take_audit_1116.py`): (1) THE RECORD NOW SAYS WHAT THE REVIEWER DID NOT READ: run 1115's line and the N-28 entry carry the correction (the ledger's line on run 1115 above repeats \"held statement for statement to the stored programs\": read it with this); "
   "A SHORT READ OF THE THREE FILES AGAINST THE PACKAGE IS NOT MADE: it is put to him (a second reviewer's run is not among what his page names). (2) to (7) of the head's new line. (8) the run folder's README marks the go file's fourth quote. "
   "NAMED HERE BECAUSE THE LEDGER DID NOT: on 2026-12-29 the main session (a) at 10:23 listed the fiftieth session's test folder of 2023-10-02 and read its run script and README; (b) at 10:24 read the fiftieth session's go file and its record of runs and searched the byte copy of `real_time_feed.py` at the tip for how it reads a go "
   "(so the earlier line \"the main session reads nothing of the diff itself\" holds but for that one search); (c) at 10:25 to 10:26 read, without `peak` and once without the export line, the made tables of builder run 1113's build-day runs and the received times of the build days' rows for the count of work 1; (d) at 10:30 called the platform's `read_go` on the new go file to see it accepted before the commit. "
   "ALSO: the review copies' `README.txt` on the machine says 27 tip and 17 before files where the folders hold 26 and 16 (a count of the script's, the copies themselves equal git); the reviewer's kept file has the added line and a blank line above the report, as review 1103's has. "
   "WORK 0 OF HIS PAGE IS AT ITS END. EVERY AGENT RUN OF THE SESSION SO FAR IS AUDITED BUT AUDITOR RUN 1116 ITSELF (an auditor's own run is read by the next).\n")
print(fields["outcome"][:120])
