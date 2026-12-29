"""Fifty-first session: builder run 1119's line of agent-runs.jsonl and the ledger's line on it. Run once, after keep_run.py kept the report and the transcript."""
import json, pathlib, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
figs = json.loads(pathlib.Path("/home/user/out/s51/figures-1119.json").read_text())
tokens = figs["input_tokens"] + figs["output_tokens"]
plan = json.loads((PAPER / "run-plans/run-1119.json").read_text())
inside = figs["model_replies"] <= plan["max_model_calls"] and figs["tool_calls"] <= plan["max_tool_calls"] and tokens <= plan["max_tokens"] and figs["wall_clock_ms"]/1000 <= plan["max_wall_clock_s"]
kept = "builder-20261124/BUILDER_RUN_1119_THE_MENDS_TO_THE_WIDENED_REAL_TIME_ROOT.md"
found = ("ONE COMMIT, Markets 87dca37 on a186b1e (10 files, 351 lines added, 84 removed), not pushed by it. THE MENDS B-1 TO B-9 AND B-11 OF REVIEW 1115 ARE MADE; B-6 (the ten counts of the trades part) and B-9 (a header where the writing fails) are held BY READING ONLY; B-11 leaves typed the words `root/` itself types inline. "
 "BY ITS REPORT: every step green on 2023-10-03 and 2023-10-17, the two chains side by side; both compares 0 differences in every section, nothing not made, the new section `when handed` 310,882 | 288,852 rows held with 0 differences; every parquet file builder run 1113 wrote holds the same table value for value, one new file (the reads of the flow line); "
 "the whole-day facts-only run's memory 4,199.6 to 2,043.5 MB | 3,940.2 to 1,971.1 MB, its seconds 188 to 162 | 169 to 149. "
 "FAILING FIRST on 2023-10-03 only: 3 of the new checks red on the unmended code (the copied go ran; the uncommitted go was read; no overall first difference); the assertions of B-3, B-5 and B-7 were never seen red. ONE RED AFTER THE MENDS, its own (stored ticks of B-7 counted rows outside the trade day), mended once; the compare, the not-made step, the same-facts step and the two feed checks were run again, the package checks not (none imports the compare). "
 "A REAL GO MUST NOW BE COMMITTED in a work tree's `paper-trading/go` before its run (a local commit is enough). NOT CLOSED BY THE MEND, its own words: a go copied into another work tree and committed there counts from zero; so does a fresh checkout whose records of runs were never committed. "
 "NEVER EXERCISED: a go that is not a check's through `main()` (the header's `committed` key never written by a run); the trader's mode and the trades part; a failure while writing; the flow line's cases; a case attached from a real count (the attachment was checked by handing the compare's report one case at the place of a real difference). "
 "DEPARTURES, its own words: it did not read its finished diff through (the print came back too large); its limits file was read whole only at the end; of audit 1116 it read lines 85 to 114. Its context carried the CURRENT `CLAUDE.md`; not compacted.")
fields = {"agent_id": "a8ef5e08086c056a8", "agent_type": "builder", "stage": "the fifty-first session, entry N-28: the mends reviewer run 1115 says should be made to the widened real-time ROOT", "role": "builder",
 "task": plan["task"], "tokens_reported": 266105, "tool_calls": figs["tool_calls"],
 "tool_calls_note": "the transcript's count, the hand-back among them; the report counts 51 (Bash 31, Read 19, the hand-back 1); the harness reported 50 tool uses",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1119.json (markets-data b448be99, pushed before 2026-12-29T10:54:38Z); the run's first message " + figs["started_at"],
 "outcome": ("INSIDE ALL ITS LIMITS" if inside else "OVER A LIMIT") + f" ({figs['model_replies']} model replies of {plan['max_model_calls']} and {figs['tool_calls']} tool calls of {plan['max_tool_calls']}; {tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}). "
   + found + f" Kept word for word: {kept} (equal to the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}).",
 "code_commit": "87dca37", "tickets": plan["tickets"]}
f = pathlib.Path("/home/user/out/s51/fields-1119.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(U / "scratch-kept-s51-20261229/main-session/line_run.py"), "1119", "/home/user/out/s51/figures-1119.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: BUILDER RUN 1119 IS BACK: THE MENDS ARE MADE AND ITS CHECKS ARE GREEN ON BOTH BUILD DAYS (2026-12-29 UTC, 10:54 to 11:50). ITS CHECKS ARE NOT RUN AGAIN.** "
 + fields["outcome"] + " ITS OUTPUTS, kept in git: `scratch-kept-s51-20261229/main-session/checks-and-runs/builder-1119/` (every step's output, both compares, the facts of both whole-day runs, the diff against `a186b1e`, its run scripts). "
 "READ BY THE MAIN SESSION OF ITS OUTPUTS (under no lock; a script that reads two JSON files): both `compare.json`: `differences` 0, `first_difference` none, `the_run_stopped` none, `not_compared` the reads of the flow line only; the chains' `EXIT=` lines, all 0. "
 "THE MAIN SESSION PUSHES THE COMMIT (87dca37) AND MAKES THE REVIEWER'S BYTE COPIES NEXT; reviewer run 1120 reads the diff, the three stored programs and the plan of the question.\n")
print(fields["outcome"][:160])
