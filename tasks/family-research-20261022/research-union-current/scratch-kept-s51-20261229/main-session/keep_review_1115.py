"""Fifty-first session: reviewer run 1115's line of agent-runs.jsonl and the ledger's line on it. Run once, after keep_run.py kept the report and the transcript."""
import json, pathlib, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
figs = json.loads(pathlib.Path("/home/user/out/s51/figures-1115.json").read_text())
tokens = figs["input_tokens"] + figs["output_tokens"]
plan = json.loads((PAPER / "run-plans/run-1115.json").read_text())
inside = figs["model_replies"] <= plan["max_model_calls"] and figs["tool_calls"] <= plan["max_tool_calls"] and tokens <= plan["max_tokens"] and figs["wall_clock_ms"]/1000 <= plan["max_wall_clock_s"]
kept = "reviews-20261124/REVIEW_RUN_1115_THE_WHOLE_DIFF_OF_THE_WIDENING_BEFORE_THE_RUN_ON_20231002.md"
found = ("READ ONLY, at Markets a186b1e against 4c37c5e and the stored programs. NOTHING MUST BE MENDED BEFORE THE facts-only RUN ON 2023-10-02 AND ITS COMPARE: the ten ways out, the 51 forms, the 250 and the 57 members, "
 "the calls, starts, lines and door held statement for statement to the stored programs, no statement found that gives another value; the build days' compares reconcile (10,362,742 | 9,664,434 values of stack-lines, 458,112 of stack-calls on 2023-10-03, 1,365,325 of stack-closes on 2023-10-03; 0 differences). "
 "ONE CONDITION ON HOW THE RESULT IS READ: the compare exits 0 whatever it finds and its printed line leaves out the not-made lists: read `differences`, `not_made_columns`, `not_made_ways`, `the_run_stopped` in compare.json. "
 "ELEVEN THINGS THAT SHOULD BE MENDED, none before this run (B-1 a go's runs counted per file name; B-2 a trader's go need not name its file of stacks; B-3 the second thing not counted for the 300-second flow line; B-4 a counted case not attached to most differences it could explain; "
 "B-5 the compare never holds WHEN a row was handed; B-6 the trades part compares 7 of the trader's 10 counts; B-7 what a stored table holds beyond our lists not always named; B-8 every line's words held two to three times in memory; B-9 no header if the writing of the facts fails; "
 "B-10 two checks accept every difference after a counted case (none counted on the build days); B-11 stale text, one assert, typed stored words, the wall by name only). "
 "FOR GREG TO HEAR (its section C, 10): numbers the stored layers laid only by thirds or tenths are in no layer and so not on offer at the tick; an agent is handed words or signs, not the figures under them (the standings, the forms on the calls and the quotes at the origin excepted); "
 "some pieces the stacks use are made by the trader, not the package. ITS SPECULATION: a word column empty on a whole trade day may be missing from that day's stored layer and would show as a difference in every cell with no fault in the package. "
 "NOT DONE AS BRIEFED, BY ITS OWN WORDS: it read his rules in the CLAUDE.md its session carried and only the headings and the diff's hunk of the current copy; long lines of some stored programs were cut at 420 to 600 characters in its output; its context was summarized once.")
fields = {"agent_id": "a702589f100e36cb0", "agent_type": "reviewer", "stage": "the fifty-first session, entry N-28: the one read of the whole diff of the widening before the run on trade day 2023-10-02", "role": "reviewer",
 "task": plan["task"], "tokens_reported": 225146, "tool_calls": figs["tool_calls"],
 "tool_calls_note": f"the transcript's count, the hand-back among them; the report counts 64 (Read 4, Bash 59, the hand-back 1); the harness reported 63 tool uses",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1115.json (markets-data df981b17, committed 2026-12-29T08:42:32Z); the run's first message " + figs["started_at"],
 "outcome": ("INSIDE ALL ITS LIMITS" if inside else "OVER A LIMIT") + f" ({figs['model_replies']} model replies of {plan['max_model_calls']} and {figs['tool_calls']} tool calls of {plan['max_tool_calls']}; {tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}). "
   + found + f" Kept word for word: {kept} (equal to the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}).",
 "code_commit": "a186b1e", "tickets": plan["tickets"]}
f = pathlib.Path("/home/user/out/s51/fields-1115.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(U / "scratch-kept-s51-20261229/main-session/line_run.py"), "1115", "/home/user/out/s51/figures-1115.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: REVIEWER RUN 1115 IS BACK: THE ONE READ OF THE WHOLE WIDENING IS MADE (2026-12-29 UTC, 10:21 to 10:29). NOT DONE AGAIN.** "
 + fields["outcome"] + " TAKEN NOW: the run on 2023-10-02 is read in compare.json by those four fields. NOT TAKEN YET: the eleven should-mends and the three things for him to hear are put to him; none is mended without his word (his page's work 0 (c) names what MUST be mended, and nothing must). "
 "NEXT: auditor run 1116 on this run; the go file of the one run written into git; then the run and its compare.\n")
print(fields["outcome"][:200])
