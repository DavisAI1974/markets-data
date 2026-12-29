"""Fifty-second session: reviewer run 1126's line of agent-runs.jsonl, the ledger's line on it, and the cut of one dump line (the beginning of a stack's `why` text) from the kept failing-first output of builder run 1125. Run once."""
import json, pathlib, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
whys = [s["why"] for s in json.loads((U / "scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json").read_text()) if "why" in s] if isinstance(json.loads((U / "scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json").read_text()), list) else [s["why"] for s in json.loads((U / "scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json").read_text())["stacks"]]
assert len(whys) == 86
cut = 0
for f in (U / "scratch-kept-s52-20261229/main-session/checks-and-runs/builder-1125/failing-first-20231003.txt", pathlib.Path("/home/user/out/r1125/outputs/failing-first-20231003.txt")):
    ls = f.read_text().split("\n")
    hit = [i for i, l in enumerate(ls) if any(w[:25] in l for w in whys)]
    assert hit == [132], hit
    ls[132] = "n_stacks = [CUT BY THE MAIN SESSION 2026-12-29 UTC (review 1126, B-7): pytest's own dump of this variable printed the beginning of one stack's `why` text; the line's other 200 characters held nothing else]"
    f.write_text("\n".join(ls)); cut += 1
    assert not any(w[:25] in f.read_text() for w in whys)
figs = json.loads(pathlib.Path("/home/user/out/s52/figures-1126.json").read_text())
tokens = figs["input_tokens"] + figs["output_tokens"]
plan = json.loads((PAPER / "run-plans/run-1126.json").read_text())
inside = figs["model_replies"] <= plan["max_model_calls"] and figs["tool_calls"] <= plan["max_tool_calls"] and tokens <= plan["max_tokens"] and figs["wall_clock_ms"]/1000 <= plan["max_wall_clock_s"]
kept = "reviews-20261124/REVIEW_RUN_1126_THE_MENDS_TO_THE_QUESTION_AND_THE_SENDER_OF_ITS_TIMED_SAMPLE.md"
found = ("READ ONLY, by its report. ONE THING MUST BE MENDED BEFORE THE SAMPLE IS SENT, a sentence of the fixed part that came from the main session's own brief (and review 1123's B-9): "
 "A-1 the fixed part says a take on a line that is `apart` is not laid and that nothing is read at the origin of an apart line: BY THE STORED PROGRAMS (`fitting_walk.py` 122 to 124 and 345; `stack_trader.py` 268 to 269) a take whose way out holds one of the ten is not laid where `apart` is true, and a take whose way out holds NONE of them is not laid where `apart_free` is true; an apart line's row still carries its quotes, its dipole's word and its members; only the ten are not read. One line of the 2023-10-17 sample's 392 is apart and not apart_free; none of 2023-10-03's 420. With it: say that a call can have no low (the dropped clause of `swing_fitting.py` 247). "
 "IT FOUND NOTHING ELSE FOR (A): no knowing ahead, no path for the key's value, no second send, nothing sent that the plan says is not sent; no sentence of the fixed part says how anything did, ranks or advises; no entry id; nothing spoken of as handed that is not known at the tick. "
 "EIGHT SHOULD-MENDS, each of which it says can wait, B-1 to B-4 best made in the same edit so the measured text is the one kept: B-1 \"none yet\" in `last_call` for one way is not said; B-2 four members lost the join table's clauses (what below zero and empty mean on a start's line); B-3 words that lost what they point at (`m__origin_line60`, `m__why_no_low_line`, the constant's name NOT_HERE, \"the very columns a decider is handed\", the last call's tie rule, two cosmetic flaws); B-4 names an agent may take from the text and have refused (the words of `turning` and `print across`, a count layer's own form, the families and member layers written without `m__`, the call's standing columns in `tables`); B-5 the charge of a broken stream leaves out nearly all its output (the stop at dollars can fall short by up to 1.28 dollars a broken request at the opus list price); B-6 `main()` after `send` returns has never run (no failing case found by reading); B-7 THE KEPT FAILING-FIRST OUTPUT HELD THE BEGINNING OF ONE STACK'S `why` TEXT in pytest's own dump of a variable (in no fixed part and no question); B-8 the sentences typed into the question's program are held by no check. "
 "ITS ELEVEN ANSWERS: every mend of review 1123 made as asked (B-8 wider than asked); what review 1123 found whole stands; every word handed over each whole trade day is named; the reader on `turning` equals the walk and the trader; every value still in a `tables` question and the row a word names cannot be absent; the request itself unchanged; the sizes in both headers equal the hand-back figure for figure; four files changed, all named. THE FAILING-FIRST RUN DID NOT SHOW A-3 OR A-4 RED (a TypeError from the reader's changed argument). "
 "ITS SPECULATION ON THE CHARGE, said as such: the smaller questions save about 48 million fresh tokens on 2023-10-03; the larger fixed part adds cache reads. "
 "DEPARTURES, its own words: 22 of its commands did not begin with the export line (none ran git). NAMED AND NOT OPENED: `prompt-caching.md`, `feed_rows.py`, the prefix check's file, both `sizes.jsonl`. Its context carried the CURRENT `CLAUDE.md`; not summarized.")
fields = {"agent_id": "a806fadc7e00522d4", "agent_type": "reviewer", "stage": "the fifty-second session, entry N-30: one read of builder run 1125's diff (the mends) before anything is sent to a model", "role": "reviewer",
 "task": plan["task"], "tokens_reported": 303659, "tool_calls": figs["tool_calls"],
 "tool_calls_note": "the transcript's count, the hand-back among them; the report counts 36 with the hand-back (35 Bash); the harness reported 35 tool uses",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1126.json (markets-data ba01aa1e, pushed before the launch at 2026-12-29T18:44Z); the run's first message " + figs["started_at"],
 "outcome": ("INSIDE ALL ITS LIMITS" if inside else "OVER A LIMIT") + f" ({figs['model_replies']} model replies of {plan['max_model_calls']} and {figs['tool_calls']} tool calls of {plan['max_tool_calls']}; {tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}). "
   + found + f" Kept word for word: {kept} (equal to the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}).",
 "code_commit": "10e3690 (read; nothing changed)", "tickets": plan["tickets"]}
f = pathlib.Path("/home/user/out/s52/fields-1126.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(U / "scratch-kept-s52-20261229/main-session/line_run.py"), "1126", "/home/user/out/s52/figures-1126.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text().rstrip("\n") + "\n- **FIFTY-SECOND SESSION: REVIEWER RUN 1126 IS BACK ON THE MENDS: ONE SENTENCE OF THE FIXED PART (ON `apart`) MUST BE MENDED BEFORE THE SAMPLE IS SENT; EIGHT SHOULD-MENDS THAT CAN WAIT (2026-12-29 UTC, 18:44 to 18:49). THE READ IS NOT MADE AGAIN ON `10e3690`.** "
 + fields["outcome"] + " HELD BY THE MAIN SESSION AGAINST THE FILES (numbered reads of the reviewer's byte copies): `fitting_walk.py` 122 to 124 and 345 say what A-1 says they say; the fixed part's sentence stands at `agent_question.py` 508 to 510 of the tip; `swing_fitting.py` 247 holds the clause on a call with no low. "
 f"B-7 IS DONE BY THE MAIN SESSION: line 133 of `failing-first-20231003.txt` (the kept copy under `checks-and-runs/builder-1125/` and the machine's own, {cut} files) is replaced by a line that says what was cut and why; no `why` text's beginning stands in either now (searched for all 86). The line was in git for one commit (markets-data 6b731d9c); the texts themselves are in git in the file of stacks, and the cut keeps them out of what an agent is pointed at. "
 "THE MENDS (A-1 and B-1 to B-6, B-8): builder run 1127, its plan and brief committed before it starts; one narrow read of that diff after it (run 1128); auditor run 1124 audits every run of the session.\n")
print(fields["outcome"][:120])
