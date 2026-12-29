"""Fifty-second session's close: auditor run 1124's line (it audits runs 1122, 1123, 1125, 1126, 1127, 1128 and the main session), its eight lines of what changes how we
work taken into the head, its corrections marked in the decisions file, the guess of a trade day's charge computed from the kept headers, the builder's machine-only scripts
copied, the result joined to entry N-30 and the ledger's line. Run once, after keep_run.py kept the report."""
import json, pathlib, shutil, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
PAPER = U / "paper-trading-20261123"
figs = json.loads(pathlib.Path("/home/user/out/s52/figures-1124.json").read_text())
plan = json.loads((PAPER / "run-plans/run-1124.json").read_text())
tokens = figs["input_tokens"] + figs["output_tokens"]
inside = figs["model_replies"] <= plan["max_model_calls"] and figs["tool_calls"] <= plan["max_tool_calls"] and tokens <= plan["max_tokens"] and figs["wall_clock_ms"] / 1000 <= plan["max_wall_clock_s"]
assert not inside and tokens > plan["max_tokens"]
AUDITED = [1122, 1123, 1125, 1126, 1127, 1128]
path = "tasks/family-research-20261022/research-union-current/paper-trading-20261123/audits-20261124/AUDIT_RUN_1124.md"

# 1. the guess of a trade day's charge, from the kept headers of the dry runs at Markets e47bb3a (characters; list prices of the bundled reference; nothing sent)
PRICE = {"claude-haiku-5-5": (0.10, 0.50, 0.10), "claude-sonnet-5-6": (2.0, 10.0, 0.05), "claude-opus-5-6": (4.0, 20.0, 0.05)}   # dollars a million tokens in, out; a cache read as a part of the in price
ANSWER = 600          # the plan's guess of an answer's tokens; the thinking of the two larger models is charged as answer and is NOT in it
out = ["THE GUESS OF A TRADE DAY'S CHARGE (fifty-second session; characters from the kept headers of the dry runs at Markets e47bb3a; list prices; nothing was sent, no token is measured).",
       f"An answer is taken as {ANSWER} tokens (the plan's guess); the fixed part is taken as read from cache at every question; the first write of the cache and the thinking of the two larger models are not in it.", ""]
guess = {}
for day in ("20231003", "20231017"):
    h = json.loads((HERE / f"checks-and-runs/builder-1127/q/dry-{day}/header.json").read_text())
    q, n = h["questions"], h["sample"]["questions"]
    for lay in ("tables", "named"):
        var, fixed = h["sizes"][lay]["whole_question"]["sum"], h["fixed_part"][lay]["characters"]
        for model, (pin, pout, cache) in PRICE.items():
            row = []
            for cpt in (3.5, 2.35):       # characters a token: 3.5 the plan's; 2.35 the ratio reviewer run 1123 worked with
                d = (var / cpt * pin + q * fixed / cpt * pin * cache + q * ANSWER * pout) / 1e6
                row.append(d)
            guess[(day, lay, model)] = row
            out.append(f"trade day {day[:4]}-{day[4:6]}-{day[6:]} | {lay:6s} | {model:17s} | {q:,} questions | a whole trade day {row[0]:9.2f} to {row[1]:9.2f} dollars | the sample's {n} questions (by count, {n}/{q} of it) {row[0]*n/q:6.2f} to {row[1]*n/q:6.2f}")
(HERE / "checks-and-runs/the-guess-of-a-trade-days-charge.txt").write_text("\n".join(out) + "\n")
g = lambda m: guess[("20231003", "tables", m)]
print("\n".join(out[3:]))

# 2. the builder's machine-only scripts the audit names (searched for the 86 why texts whole and by beginning: 0)
for n in ("red_each.py", "whys.py", "whys-search.txt"):
    shutil.copy2(f"/home/user/out/r1127/{n}", HERE / "checks-and-runs/builder-1127" / n)

# 3. the line
outcome = (f"OVER ONE LIMIT, GONE THROUGH TO ITS END ({tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['model_replies']} model replies of {plan['max_model_calls']} and {figs['tool_calls']} tool calls of {plan['max_tool_calls']}; "
 f"{figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}; its context was summarized once). ITS REPORT, kept word for word as audits-20261124/AUDIT_RUN_1124.md (equal to the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}), SIX RUNS EACH UNDER ITS OWN HEADING AND THE MAIN SESSION: "
 "EVERY ONE OF THE SIX INSIDE EVERY LIMIT OF ITS PLAN, plan and brief in git before its first message, one hand-back kept word for word, its line equal to its transcript. THE THREE BUILDERS (1122, 1125, 1127): one commit each (`b385bf5`, `10e3690`, `e47bb3a`), no push, fetch or outside service, `stack_trader.py` unchanged, "
 "NOTHING SENT AND NO REAL CLIENT MADE (the sender ran only inside its checks, with the client class and the sockets raising or a stand-in), no key value read or printed, nothing of the closed trade days, no trader, feed or go file; every step's exit, seconds and MB in the kept outputs equal to the hand-backs; every header's figure equal to the hand-backs. "
 "FOUND ON THEM: run 1122 made two smoke runs before its script (one 3,377 MB under the heavy lock) and twice joined an edit and a run in one command; run 1127 started its script four times (two reds from its own new check) and once edited and started the chains in ONE command with `& disown`, then stopped its own process group; "
 "each builder's wait wrote its whole context to cache again (253,181; 260,967; 210,874 and 234,948 tokens); of run 1125's nine reds one (`q9`) was red by a changed argument and did not show its fault; an inline python without `peak` in runs 1122, 1123, 1125, 1127. "
 "THE THREE REVIEWERS (1123, 1126, 1128): read only, nothing run of ours, every cited line held in the byte copies stands, every question answered, no verdict, no `why` text quoted; 22 of run 1126's commands lacked the export line. "
 "THE `why` TEXT: line 133 of builder 1125's failing-first output held THE WHOLE TEXT of one stack (52 characters, the shortest of the 86), not only its beginning as the ledger wrote; it stood in git at `6b731d9c` only; THE SAME TEXT STANDS IN REVIEWER RUN 1126'S OWN TOOL RESULT AND SO IN `transcripts/run-1126.jsonl.gz`, IN GIT; no other of the six transcripts holds any. "
 "THE MAIN SESSION: the order holds; his three messages are quoted exactly in the decisions file; the byte copies of all three reviews equal git; no check, test, paper run or feed run and no go file; no AWS, RunPod, Render, Supabase or GitHub tool; two calls of the session's environment tools, no key-like string. "
 "NOT SO, OR NOT RESTING ON A FILE, IN WHAT IT PUT TO HIM: at 18:06 it called the reviewer's 19 / 365 / 730 dollars \"the upper half of the range I gave last time\" where all three are ABOVE the range given (13-16, 250-300, 500-600), never corrected; at 17:28 \"sent once and read from cache\" (the fixed part goes with every request and is read from cache at a lower price), "
 "\"the measured whole-day charge\" (a projection from the sample's measured usage), and that a new key \"is shown once\" (not in the reference); at 18:44 \"13 to 15 dollars\" with no computation in the record. The decisions file dates his word on the charge \"about 17:21\" where the record is 17:17:37, and writes 246 / 492 for the message's 250 / 490. "
 "Review 1123's B-9 went into brief 1125 with no read of the stored lines (found not so by reviewer run 1126; read before brief 1127). Three reads of the main session have no ledger line (`tools/kgraph/auditor_called.py`; the docstring and arguments of `agent_sample.py` from the 1128 copy; a search of run scripts and checks for the sample's arguments): all three for the next session's page. "
 "ITS EIGHT LINES OF WHAT CHANGES HOW WE WORK are in the head.")
fields = {"agent_id": "a5ec9d1d45adbc5c7", "agent_type": "frankie-performance-auditor", "role": "frankie-performance-auditor",
 "stage": "the fifty-second session's audit of the question and the sender of its timed sample (builder runs 1122, 1125, 1127; reviewer runs 1123, 1126, 1128) and of the main session since auditor run 1121",
 "task": plan["task"], "tokens_reported": 123970, "tool_calls": figs["tool_calls"],
 "tool_calls_note": "the transcript's count, the hand-back among them; the harness reported 96 tool uses and 716,280 ms; its report counts 97 with the hand-back (Bash 94, Read 2)",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1124.json; the run's first message " + figs["started_at"],
 "outcome": outcome, "tickets": plan.get("tickets", ["03b"]), "audits": AUDITED, "audit_report": {"repo": "markets-data", "path": path}}
f = pathlib.Path("/home/user/out/s52/fields-1124.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, "-I", str(HERE / "line_run.py"), "1124", "/home/user/out/s52/figures-1124.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
p = PAPER / "agent-runs.jsonl"; lines = p.read_text().split("\n"); n = 0
for i, l in enumerate(lines):
    if l.startswith('{"run": 1124,'):
        d = json.loads(l); d["audits"] = AUDITED; d.setdefault("audit_report", {"repo": "markets-data", "path": path}); lines[i] = json.dumps(d, ensure_ascii=False); n += 1
assert n == 1; p.write_text("\n".join(lines))

# 4. the head
HEAD = ("- ADDED 2026-12-29 UTC FROM AUDITOR RUN 1124: (1) A SEARCH FOR `why` TEXTS LOOKS FOR EACH TEXT WHOLE AS WELL AS ITS BEGINNING, opens gzip files and covers the kept transcripts "
 "(`scratch-kept-s52-20261229/main-session/search_for_the_why_texts.py`, counts only); `transcripts/run-1126.jsonl.gz` holds one whole text (reviewer run 1126's own tool result) and is never printed. "
 "(2) A SENTENCE PUT TO HIM THAT COMPARES A NEW FIGURE WITH AN EARLIER ONE is held against the earlier message's own figures before it is sent. (3) A TIME WRITTEN INTO THE DECISIONS FILE is copied from the record, never from memory. "
 "(4) A REVIEWER'S PROPOSED SENTENCE ABOUT WHAT A STORED PROGRAM DOES is held against the stored lines by the main session before it goes into a builder's brief (review 1123's B-9 was not so). "
 "(5) A BUILDER EDITS IN ONE COMMAND AND STARTS ITS CHECKS IN THE NEXT, never both in one, and never starts its chains with `& disown`. (6) A RED IN A FAILING-FIRST RUN IS COUNTED ONLY WHERE THE FAILURE IS THE FAULT BEING MENDED; the builder names each red's cause. "
 "(7) THE TWO COMMAND RULES ARE STILL MISSED AND HOLD FOR EVERY COMMAND, the short ones too: `export GIT_OPTIONAL_LOCKS=0` first (22 commands of reviewer run 1126 lacked it); every `python3`, an inline `-c` among them, under `/home/user/out/bin/peak` "
 "(missed in runs 1122, 1123, 1125, 1127 and three times by the main session). (8) A SCRIPT A BUILDER WRITES OUTSIDE GIT that made a kept output is named in its hand-back and copied to git by the main session in the commit that keeps the run. "
 "ALSO: a builder makes no smoke run over 2,000 MB before its script (run 1122 made one of 3,377 MB), and reads only what it needs before its chains start (each wait writes its whole context to cache again).\n")
h = PAPER / "run-plans/briefs-s52-20261229/head.md"
h.write_text(h.read_text().rstrip("\n") + "\n\n" + HEAD)

# 5. the decisions file: marks, nothing deleted
dec = U / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
dec.write_text(dec.read_text().rstrip("\n") + "\n- A MARK ON THE TWO ENTRIES OF THE FIFTY-SECOND SESSION ABOVE (2026-12-29 UTC; auditor run 1124): (a) his word on the charge is in the record at 17:17:37 UTC, sent while the main session was answering his message of 17:16:02, "
 "before the builder's brief was written (17:25:32); the entry's \"about 17:21 ... while the main session was writing the builder's brief\" was written from memory. (b) the entry's \"about 246\" and \"about 492\" dollars stand for what the message to him said, \"250\" and \"490\". "
 "(c) TOLD TO HIM WRONGLY AT 18:06 UTC AND CORRECTED IN THE SESSION'S LAST MESSAGE: the reviewer's 19 / 365 / 730 dollars a trade day were ABOVE the range given him before (13 to 16, 250 to 300, 500 to 600), not \"the upper half\" of it. "
 "(d) THE GUESS THAT STANDS NOW, computed by a kept script from the kept headers (`scratch-kept-s52-20261229/main-session/checks-and-runs/the-guess-of-a-trade-days-charge.txt`), a guess until the sample measures tokens: "
 f"a whole trade day of 14,565 questions written the short way about {g('claude-haiku-5-5')[0]:.0f} to {g('claude-haiku-5-5')[1]:.0f} dollars on `claude-haiku-5-5`, {g('claude-sonnet-5-6')[0]:.0f} to {g('claude-sonnet-5-6')[1]:.0f} on `claude-sonnet-5-6`, "
 f"{g('claude-opus-5-6')[0]:.0f} to {g('claude-opus-5-6')[1]:.0f} on `claude-opus-5-6` (the thinking of the two larger models is charged as answer and is not in it). No word of his is changed by this mark.\n")

# 6. the one place: joined to N-30
one = U / "ALL_RESEARCH_IN_ONE_PLACE.md"; L = one.read_text().split("\n")
i = max(k for k, l in enumerate(L) if l.startswith("  JOINED 2026-12-29 UTC, FIFTY-SECOND SESSION, HIS WORDS"))
assert L[i + 1] == "" and L[i + 2].startswith("## 9.")
L.insert(i + 1, "  JOINED 2026-12-29 UTC, FIFTY-SECOND SESSION: THE QUESTION AND THE SENDER OF ITS TIMED SAMPLE ARE BUILT AND READ THREE TIMES; NOTHING IS SENT (Markets `e47bb3a`: `tools/decider/agent_question.py`, `tools/decider/agent_sample.py`, three check files; "
 "builder runs 1122, 1125, 1127; reviewer runs 1123, 1126, 1128; auditor run 1124). THE HEADING'S \"NOT BUILT\" STANDS FOR THE TRADER AND THE RUN: no agent has been asked and no trade is laid. "
 "ONE QUESTION AT EACH TICK AT WHICH A LINE BEGINS: 14,565 on trade day 2023-10-03 (30,659 lines) | 13,345 on 2023-10-17 (28,593 lines); the sample is every 72nd, 203 | 186 questions. A QUESTION HOLDS the lines' own rows whole, the calls of the tick, each line's own call, last call and last flip, "
 "its own full state made from the calls, every base stack by its number and own words with its reading on each line, the closes of earlier lines each once, and the tick; no `why` text, no result, nothing later than the tick. "
 "HELD ON BOTH BUILD DAYS: the state against the walk, 0 differences; every reading of every base stack on every line against the walk's, 671,637 | 637,484 readings, 0 differences; the closes each once, 273,052 in the questions and 13 after the last | 253,846 and 0 "
 "(a question holds least 0, middle 5, most 650 | 0, 6, 349); every question at or before each of five cuts of the tape the same bytes as on the whole tape; the two ways of writing read back the same content. "
 "THE SIZE (characters; no token is measured): the fixed part, the same in every question, 65,319 the short way (`tables`) and 60,805 the long way (`named`), the same bytes on both trade days; it says what every way out, form, standing and member IS in the stored programs' own words "
 "(two hold states have no stored words and the text says so); all the questions of a trade day the short way 188,328,404 | 177,958,700 (a question least 6,259, middle 11,274, most 75,701 | 5,705, 11,715, 59,240), the long way 1,463,964,508 | 1,360,320,466; "
 "the short way by part on 2023-10-03: the lines' rows 81,508,396, the calls 37,014,269, the state 23,624,725, the stacks' readings 22,659,149, the closes 22,098,656, the tick 607,569. "
 "THE READS: run 1123 four must-mends and eleven should-mends (built by run 1125); run 1126 one must-mend, a sentence on `apart` that was not so of the stored programs, and eight should-mends (built by run 1127); run 1128: NOTHING MUST BE MENDED BEFORE THE TIMED SAMPLE IS SENT. "
 "No read found knowing ahead or a way out for the key's value. CARRIED INTO THE BUILD OF THE TRADER (review 1128's section (B)): B-1 one stored sentence (\"no way out is read on it\", written of the starts' table) is not so for a call's line whose level broke in its own event "
 "(1 line of the 2023-10-17 sample's 392, none of 2023-10-03's 420); B-2 a stack's whole way-out phrase is listed as a name and refused; B-3 53 member names written without `m__` are also columns of a call's row; B-4 words pointing at something not handed; "
 "B-5 the list of typed sentences with no stored source is not complete; B-6 a stand-in run's headers do not say a stand-in answered. NEVER EXERCISED: a real request (the SDK's real failures, the stream, whether the cache is read, the seconds an answer takes). "
 f"WHAT A TRADE DAY WOULD COST IS A GUESS UNTIL THE SAMPLE (kept script and its output, `scratch-kept-s52-20261229/main-session/checks-and-runs/the-guess-of-a-trade-days-charge.txt`; list prices; 600 tokens an answer; 3.5 to 2.35 characters a token): the short way on 2023-10-03 about "
 f"{g('claude-haiku-5-5')[0]:.0f} to {g('claude-haiku-5-5')[1]:.0f} dollars on `claude-haiku-5-5`, {g('claude-sonnet-5-6')[0]:.0f} to {g('claude-sonnet-5-6')[1]:.0f} on `claude-sonnet-5-6`, {g('claude-opus-5-6')[0]:.0f} to {g('claude-opus-5-6')[1]:.0f} on `claude-opus-5-6`; the charge is said beside a run's gross figures, never inside one. "
 "THE 86 STACKS ARE FITTED TO THE THREE TRADE DAYS, the asked ones among them. NEXT: the timed sample where the key is (the fifty-third session's page); which model the decider runs on is his.")
one.write_text("\n".join(L))

# 7. the ledger
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-SECOND SESSION: AUDITOR RUN 1124 IS BACK ON ALL SIX RUNS AND THE MAIN SESSION; ITS EIGHT LINES ARE TAKEN; THE RESULT IS JOINED TO N-30 (2026-12-29 UTC). THE SESSION'S BUILD IS AT ITS END.** Kept word for word: `paper-trading-20261123/audits-20261124/AUDIT_RUN_1124.md`. " + outcome
 + " TAKEN IN THIS COMMIT (by `scratch-kept-s52-20261229/main-session/take_audit_1124.py`): the head's new line; the decisions file's mark (the time of his word, the two figures, the 18:06 comparison, the guess that stands now); the builder's `red_each.py`, `whys.py` and `whys-search.txt` copied to `checks-and-runs/builder-1127/`; "
 "the guess of a trade day's charge computed from the kept headers (`checks-and-runs/the-guess-of-a-trade-days-charge.txt`); the result joined to entry N-30. "
 "A CORRECTION OF THE LINE ON REVIEWER RUN 1126 ABOVE: what was cut from builder 1125's kept output was one stack's WHOLE `why` text, not its beginning. THE SAME TEXT IN `transcripts/run-1126.jsonl.gz` IS LEFT AS IT IS (a run's transcript is kept byte for byte and is handed to no decider; "
 "the main session's own search, `search_for_the_why_texts.py`, over the seven kept transcripts of the session, the three reviews, the audit and every kept script and output: that one file, one whole text, and nothing else); whether it is cut is put to him on the next page. "
 "THE MAIN SESSION'S READS NOT YET IN THE LEDGER: `tools/kgraph/auditor_called.py` searched for a rule on the order of run numbers (none); lines 1 to 34 and the `add_argument` lines of `agent_sample.py` from the 1128 byte copy and a search of builder 1127's run script and `test_agent_sample.py` for the sample's arguments, for the next page; "
 "the fifty-first session's `write_the_fifty_second_sessions_page.py` (60 lines) and `take_audit_1121.py`, for their form. THE KEY: `ANTHROPIC_API_KEY` is not in this session by its name (looked at 19:50 UTC); `ANTHROPIC_BASE_URL` is. "
 "WHERE THE WORK STANDS: Markets `e47bb3a` pushed (the question and the sender, read three times; nothing must be mended before the sample); NOTHING SENT; the timed sample waits for a session in which the key is; the six should-mends of review 1128 wait for the trader's build.\n")
print("done;", outcome[:90])
