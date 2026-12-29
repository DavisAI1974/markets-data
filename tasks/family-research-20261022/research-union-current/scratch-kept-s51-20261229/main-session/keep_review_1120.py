"""Fifty-first session: reviewer run 1120's line; what it found taken into the plan of the question (a section 7), the page put to him, entry N-30 and the ledger. Run once, after keep_run.py."""
import json, pathlib, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
figs = json.loads(pathlib.Path("/home/user/out/s51/figures-1120.json").read_text())
tokens = figs["input_tokens"] + figs["output_tokens"]
plan = json.loads((PAPER / "run-plans/run-1120.json").read_text())
inside = figs["model_replies"] <= plan["max_model_calls"] and figs["tool_calls"] <= plan["max_tool_calls"] and tokens <= plan["max_tokens"] and figs["wall_clock_ms"]/1000 <= plan["max_wall_clock_s"]
kept = "reviews-20261124/REVIEW_RUN_1120_THE_MENDS_THE_THREE_STORED_PROGRAMS_AND_THE_PLAN_OF_THE_QUESTION.md"
found = ("READ ONLY, Markets 87dca37 against a186b1e, the stored programs and the plan of the question. (A) IN THE PACKAGE, THE FEED AND THE COMPARE AS MENDED: NOTHING MUST BE MENDED (the changed lines read whole; both compare.json 0 differences and nothing not made; the facts file by file equal builder run 1113's; the package's and the programs' sha256 in both run headers equal the tip's bytes). "
 "THE THREE STORED PROGRAMS REVIEW 1115 NEVER OPENED ARE NOW READ WHOLE (`root/swing_candidates.py` 496, `root/crypto_ng_tick.py` 833, `root/tape.py` 263): no differing statement found in the starts, the lines or the gate; one guard differs (the stored program rounds price times 1,000, the package stops on a price that is no whole step); nothing changes review 1115's (A) or its twelve answers; its sentence that it held them against the stored programs was not so when written. "
 "EACH MEND B-1 TO B-9 AND B-11 IS MADE AS ASKED (B-8 in part: every start's and call's words still stay to the end; B-9: the full-disk case is still open); no mend changes a value or when it is handed; no assertion removed. "
 "(A) IN THE PLAN OF THE QUESTION, THREE: A-1 the stacks' `why` texts say which stacks summed positive and which negative over trade days the asked one among them (the stacks are fitted to the three trade days), and the file of stacks whole carries them: a count over a trade day and a ranking handed to the agent, which the prefix check cannot see: hand each stack by its number and its own words, never `why`; "
 "A-2 the trader keeps the last flip at or above and the count came over only for the keys its own stacks use, so a key outside them reads `none yet` where a flip stood: the question keeps its own full state from the calls; "
 "A-3 for the trader of section 4: the conditions at the taking (apart, a missing quote, closed at the origin), the mark and `finish` are not named, an answer's list never fires the flip against unless it goes through the walk's `spec`, and one slot a stack does not hold many open at once. "
 "(B) FOURTEEN SHOULD-MENDS: seven of the plan (B-1 the sample is NOT the same 200 either way; B-2 a table 1 line's own call is at an earlier tick and its numbers are never handed; B-3 `passes` is not `would be taken`; B-4 two origin columns left out of the list, only `bq` and `x3q` can hold a word at the origin; B-5 closes of earlier lines are known at the tick and left out: a narrowing; B-6 side-by-side answers have no lone-request seconds; B-7 the checks hold passing readings only, two kept sets of trades with different keys) "
 "and seven of the mended programs (B-8 no header count for the flow line's reads; B-9 the full disk; B-10 only the earliest case of any line attached; B-11 a stored column missing is a traceback; B-12 what a go that is no check's is held to: any git work tree whose HEAD holds its bytes; B-13 the stacks file read twice; B-14 no stop for a tick before the open). "
 "FOR HIM: the place of asking the plan now names (where a line begins) is not what his word answered and is not settled until he says; the sample was told him as about 8 dollars and the plan says about 10 with a stop at 25; the page put to him said the stacks were fitted on 2023-10-02 where they are fitted to the three trade days, 2023-10-03 among them. "
 "ITS READ, by its own words: `before/` not opened as files (compared by `cmp` and through the diff); `stack_compare.py` not opened; the seven package checks by their `passed` lines; several stored programs in part with lines cut at 260 to 900 characters; its context summarized once, the plan and the trader read again after. Its context carried the current `CLAUDE.md`.")
fields = {"agent_id": "a1424ad167e8593b7", "agent_type": "reviewer", "stage": "the fifty-first session: the one read of the mends, of the three stored programs never opened, and of the plan of the question (entries N-28, N-30)", "role": "reviewer",
 "task": plan["task"] + " AND (Part 3 of its brief, added before it started) the plan of the question put to an agent where a line begins", "tokens_reported": 159720, "tool_calls": figs["tool_calls"],
 "tool_calls_note": "the transcript's count, the hand-back among them; the report counts 61 (Bash 60, the hand-back 1); the harness reported 60 tool uses",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1120.json (markets-data b448be99; Part 3 of the brief added in 8f12f1dd, pushed 2026-12-29T11:01Z); the run's first message " + figs["started_at"],
 "outcome": ("INSIDE ALL ITS LIMITS" if inside else "OVER A LIMIT") + f" ({figs['model_replies']} model replies of {plan['max_model_calls']} and {figs['tool_calls']} tool calls of {plan['max_tool_calls']}; {tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}). "
   + found + f" Kept word for word: {kept} (equal to the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}).",
 "code_commit": "87dca37", "tickets": plan["tickets"]}
f = pathlib.Path("/home/user/out/s51/fields-1120.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(U / "scratch-kept-s51-20261229/main-session/line_run.py"), "1120", "/home/user/out/s51/figures-1120.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
# ---- the plan: what the review found, taken
P = U / "the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md"; t = P.read_text()
old = "the timed sample is the same 200 questions either way."; assert t.count(old) == 1
t = t.replace(old, "the timed sample is the same 200 questions either way. (CORRECTED BY REVIEWER RUN 1120, B-1: NOT SO: the 200 are every 72nd tick at which a line begins, so the sample already stands on the corrected place of asking; 12,434 of the 14,565 ticks at which a line begins on 2023-10-03 hold no call.)")
t = t.rstrip("\n") + """

## 7. CORRECTED AFTER REVIEWER RUN 1120 (2026-12-29 UTC; its report: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1120_THE_MENDS_THE_THREE_STORED_PROGRAMS_AND_THE_PLAN_OF_THE_QUESTION.md`). WHERE THIS SECTION AND THE SECTIONS ABOVE DIFFER, THIS SECTION STANDS.

MUST, before anything is built:
- A-1, NO `why` AND NO FILE OF STACKS WHOLE IS EVER HANDED (it replaces "(d) ... with the stack's `why`" and "(e) ... the file of stacks whole"). The `why` texts of the 86 say which stacks summed positive and which negative
  over trade days ("K.6, part A: the positive numbers better"; "part B: the negative numbers to level"), and THE STACKS ARE FITTED TO THE THREE TRADE DAYS, 2023-10-03 and 2023-10-17 among them: a count over a trade day
  and a ranking, handed at the first tick. EACH STACK IS HANDED BY ITS NUMBER AND ITS OWN WORDS ONLY (`root.fitting_walk.words_of`: its starts, its count, its layers, its way out), and the fixed part says ONCE, for all
  stacks alike, that they were fitted on trade days that include the one asked. A CHECK HOLDS IT: no `why` string of the file stands in any question or in the fixed part.
- A-2, THE QUESTION KEEPS ITS OWN FULL STATE FROM THE CALLS HANDED (it replaces "from a `Trader`'s state" for these two): the stack trader keeps the last flip at or above and the count that came over ONLY for the keys
  its own stacks use (stack_trader.py 92, 94, 128 to 139), so any other key would read "none yet" where a flip stood. The question's own state: 2 lines by 5 standings by every tenth; 2 lines by 51 forms by both
  readings; made by the same statements. A CHECK holds each value against the walk's own `last_flip_at_or_above` and `came_over` (`root/fitting_walk.py` 260 to 281) on real lines, keys outside the 86 stacks among them.
- A-3, FOR THE TRADER OF SECTION 4 (not for the question or the sample; nothing of it is built now): an answer goes through the walk's `spec` and `why_not_said` (a JSON list is not the tuple the flip against is
  matched as); the conditions at the taking are the trader's own (stack_trader.py 262 to 296): a take on a line marked apart, on a line already closed at the origin, or with a quote missing is RECORDED WITH ITS REASON
  AND NOT LAID; the mark and the ending (258 to 259, 326 to 345) are part of it; each take has its own slot (the trader's one slot a stack does not hold many open at once).

SHOULD, taken into the plan:
- B-2, THE CALLS: each line of table 1 is handed ITS OWN CALL'S ROW whole (the call was made at an earlier tick of its exchange event at 3,643 | 3,290 of the ticks where such a line begins), and every question holds the
  LAST CALL and the LAST FLIP of each line and way, each with its place: so the numbers of a call made at a tick that begins no line (3,657 | 3,303 ticks) still reach a question.
- B-3, beside each base stack's `passes`: whether the line is apart for it, whether a quote is missing, whether the line is closed at the origin for its way out; the question says that `passes` is the stack's layers
  read on the line, not "the stack traded it" (an open trade and the rule `prove` are the stack's own and are not shown: showing them would make a question depend on earlier trades).
- B-4, the row of `stack-lines` is handed WHOLE: `origin_received_ns` and `origin_position_on_tape` too; the fixed part says that only `bq` and `x3q` can hold a word at the origin and that an empty cell of the other
  eight says nothing about a later close.
- B-5, CLOSES OF EARLIER LINES AT OR BEFORE THE TICK are known at the tick and were left out: a narrowing. They are information about earlier lines' ends (price paths already seen), not results of the agent's trades.
  HIS TO SAY whether they are handed; until he says, they are not, and the fixed part says they are not.
- B-6, the seconds an answer takes are the timed sample's (a lone request); in the whole-day run, where answers are sent side by side, the second entry (at the first tick after the answer's seconds) uses the
  model's seconds as the sample measured them for a question of that size, and says so; where the line has already closed by then, that reading records "closed before the answer" and lays nothing.
- B-7, the checks: every reading of every base stack on every line, PASSING OR NOT, is held against the walk's own reading (not only the lines the 86 took); the kept trades with the real-time keys
  (`paper-trading/the-stack-trader-on-the-real-time-root-trade-day-20231003-20261227/stack-trades.jsonl.gz`) go with questions built from the real-time ROOT, the set with the stored keys with nothing here; the prefix
  check is made ON THE REAL-TIME ROOT OVER CUT ROWS (at the cuts the cut-tape check already uses), not over the stored layers.
- the slip of section 2 (a): the 317 members are the 250 of the count (five families over the 51 forms, less the five made before) and 67 others; the five tables hold 255 cells, five of which are among the 67's count.
- the sample takes every 72nd tick and ALL 203 it gives (not the first 200: the last three are the end of the trade day).
NOT SETTLED BY HIS WORD (the review's (C) 14): his answer was given to "asked at every tick with a call"; asking wherever a line begins is PUT TO HIM and nothing is built on it before he answers.
THE SAMPLE'S COST was told him as about 8 dollars; this plan says about 10 with a stop at 25: told him with the correction.
"""
P.write_text(t)
q = U / "scratch-kept-s51-20261229/main-session/work-1-figures/THE_THREE_QUESTIONS_PUT_TO_HIM_20261229.md"
q.write_text(q.read_text().rstrip("\n") + "\n\n## CORRECTED AGAIN 2026-12-29 UTC (reviewer run 1120, (C) 14)\n\"the stacks were fitted on 2023-10-02\" above is WRONG: the 86 stacks are fitted to the three trade days (2023-10-02, 2023-10-03 and 2023-10-17; the README of the stack trader's run on 2023-10-03 says so). "
 "On either build day an agent that picks among the base stacks picks among stacks fitted on that same trade day, and the run says so; nothing unfitted exists short of 2023-10-18, which stays unseen until he says. Told him.\n")
a = U / "ALL_RESEARCH_IN_ONE_PLACE.md"; L = a.read_text().split("\n"); i = [n for n, l in enumerate(L) if l.startswith("- N-30, PLANNED")]; assert len(i) == 1
L.insert(i[0] + 1, "  JOINED 2026-12-29 UTC, FIFTY-FIRST SESSION: THE MENDS ARE MADE AND READ, THE THREE STORED PROGRAMS ARE READ, AND THE PLAN OF THE QUESTION IS READ AND CORRECTED (builder run 1119, Markets `87dca37`; reviewer run 1120). "
 "N-28's open point is ANSWERED: the three stored programs review 1115 never opened are read whole against the package and no differing statement is found; nothing must be mended in the package, the feed or the compare. "
 "THE PLAN OF THE QUESTION (its section 7): no `why` text and no file of stacks whole is ever handed (the `why` texts say which stacks summed positive and negative over the trade days, and THE 86 STACKS ARE FITTED TO THE THREE TRADE DAYS, the asked one among them: said in every run that offers them); "
 "the question keeps its own full state from the calls; each table 1 line is handed its own call's row. STILL HIS: asking wherever a line begins; whether closes of earlier lines are handed; the key's place; the model; the settlement window.")
a.write_text("\n".join(L))
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: REVIEWER RUN 1120 IS BACK: THE ONE READ OF THE MENDS, OF THE THREE STORED PROGRAMS AND OF THE PLAN OF THE QUESTION IS MADE (2026-12-29 UTC, 11:52 to 12:00). NOT DONE AGAIN.** "
 + fields["outcome"] + " TAKEN IN THIS COMMIT: the plan's section 7 (A-1, A-2, A-3 and B-1 to B-7 of the plan); the page put to him corrected on where the stacks were fitted; entry N-30 joined. "
 "NOT TAKEN YET: its B-8 to B-14 of the mended programs (none changes a value; put to him with the lean to carry them in the next build of those programs). VERIFIED BY THE MAIN SESSION BEFORE WRITING IT (one search of the kept README, three `why` texts printed): the stacks are fitted to the three trade days and the `why` texts say `the positive numbers better` and `the negative numbers to level`. "
 "NEXT: auditor run 1121 on builder run 1119, reviewer run 1120 and the main session. NOTHING OF THE QUESTION IS BUILT BEFORE HE ANSWERS WHERE THE AGENT IS ASKED AND WHERE THE KEY GOES.\n")
print(fields["outcome"][:140])
