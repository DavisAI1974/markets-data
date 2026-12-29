"""Fifty-second session, 2026-12-29 UTC. Enters his two messages of the session (his answers to the three things put to him; his word on the
charge) where they are kept: the decisions file (his words and what is taken from them), the plan of the question (its section 8), entry N-30 of
the one place (a joined line), the keys page (the place he chose), the ledger (what was read, searched and set up for it). Run once; it refuses
to run twice. It opens text files of markets-data only: no lock."""
import json
from pathlib import Path

R = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
P = R / "paper-trading-20261123"
DECISIONS = R / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
PLAN = R / "the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md"
ONE = R / "ALL_RESEARCH_IN_ONE_PLACE.md"
KEYS = P / "KEYS_WHERE_THEY_ARE.md"
LEDGER = R / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"

FIRST = "Go with your recommendations on all three, start the builder.  What do I have to select for the api key?"
SECOND = "I'm just thinking, we have to use the cheapest option as possible. If our api charge is over $100 day then that is the profit for the day"

# the plan's own guesses (its section 5) against the list prices of the bundled reference, for 14,565 questions
Q = 14_565
cached, fresh, answer = 15_000 * Q / 1e6, 4_700 * Q / 1e6, 600 * Q / 1e6            # millions of tokens a trade day
day = {m: round(cached * read + fresh * inp + answer * out, 2)
       for m, (inp, out, read) in dict(haiku=(0.10, 0.50, 0.01), sonnet=(2.0, 10.0, 0.10), opus=(4.0, 20.0, 0.20)).items()}
assert day == dict(haiku=13.4, sonnet=246.15, opus=492.3), day

# ---------------------------------------------------------------- the plan, section 8
plan = PLAN.read_text()
assert "## 8." not in plan
plan8 = f"""
## 8. SETTLED BY HIS WORDS IN THE FIFTY-SECOND SESSION (2026-12-29 UTC; the decisions file, "## Fifty-second session"). WHERE THIS SECTION AND THE SECTIONS ABOVE DIFFER, THIS SECTION STANDS.

His words: "Go with your recommendations on all three, start the builder." THE THREE, as they were put to him at 12:38 UTC:
- THE KEY'S PLACE: the environment variable `ANTHROPIC_API_KEY` of the "Markets" cloud environment, typed by him in its settings. A new session picks it up: this session builds and reads, and the sample is sent in the
  next. The one risk said to him: the environment's documentation says the Claude API can refuse a key sent from a cloud session with limited network access; the sample's first request shows it; the fallback is a GitHub
  Actions secret and a workflow he starts. See `paper-trading-20261123/KEYS_WHERE_THEY_ARE.md`.
- EARLIER LINES' CLOSES ARE HANDED, EACH ONCE (it answers B-5 of section 7 and replaces "NOT HANDED: any row of `stack-closes`" of section 2): every row of `stack-closes` the feed hands at a tick is put into THE FIRST
  QUESTION AT OR AFTER THAT TICK and into no other: a question holds the closes handed at the ticks after the question before it, up to and at its own tick. Each is handed as its row whole (table, key, way, the place and
  the received time of the close) with what the question's own memory holds of that line from its row of `stack-lines` (kind, side, the origin's place, its two quotes at the origin). The fixed part says what they are: the
  place at which a way out of an EARLIER line fired, never a result of the agent's own trades; no result in price is given with them. A close handed after the trade day's last question stands in no question and is counted.
  THE WHOLE HISTORY of the trade day so far is not handed: it waits for the intraday piece (N-29). CHECKS: every close handed at or before the last question's tick stands in exactly one question; none has a place later
  than its question's tick; the prefix check holds them as it holds the rest. THE DRY RUN COUNTS how many closes each question holds (the spread: "about 19 a question" was plain division, 273,065 by 14,565).
- THE SETTLEMENT WINDOW (it answers section 4's last line; for the trader and the run of section 4: nothing of it is built now): 2:28 pm to 2:30 pm Eastern (`root/calendar.py`, `SETTLE_FROM_EASTERN`, `SETTLE_TO_EASTERN`),
  AS A MARK, NOT A DROP: the agent is still asked there; each trade carries one of three marks (it begins inside the window; it is open across it; it is clear of it); every sum is said both ways, with and without the
  marked trades, beside the two readings (`own`; `across`); nothing is closed at 2:28 pm by a rule. Whether "exclude" also means no new trade inside it, or closing an open one, is his after the first whole-day run.

HIS WORD ON THE CHARGE, the same day: "{SECOND}". TAKEN INTO THE BUILD; it names no model and cuts no piece (both stay his):
- THE FIXED PART COMES FIRST AND IS THE SAME BYTES IN EVERY QUESTION of a run, sent so that it is read from cache; everything that is the same in every question stands there and nowhere else.
- TWO WAYS OF WRITING THE SAME QUESTION, both built, checked equal in content: `named` (every value under its own name, as section 2 says) and `tables` (a family of values that share a fixed list of names, the 51 forms of
  a count, the members of a line's row, the standings, is written as a row of values in that list's order, and the list of names stands once in the fixed part). Neither drops a value; which one is sent is said when the
  sample is sent.
- THE DRY RUN WRITES THE SIZE OF EVERY QUESTION OF THE WHOLE TRADE DAY, BY PART (the fixed part; the lines' rows; the calls; the state; the base stacks' readings; the closes), in both ways, in bytes and characters. Tokens
  are not known without the key and are not guessed into a record.
- THE SAMPLE'S REPORT GIVES, PER MODEL, THE CHARGE OF A WHOLE TRADE DAY at list price from the measured `usage` (fresh, cache-written and cache-read input, output), beside the seconds. THE MODELS ARE AN ARGUMENT, cheapest
  first: the sample can be sent to one model, and to the next only on his word.
- THE API CHARGE IS SAID BESIDE A RUN'S GROSS FIGURES, NEVER INSIDE THEM (the main session's reading of his standing rule that no cost enters a research figure; his to correct).
THE CHARGE OF A WHOLE TRADE DAY BY THIS PLAN'S OWN GUESSES (section 5: about 15,000 tokens of fixed part read from cache, about 4,700 fresh and about 600 of answer for each of {Q:,} questions, before the closes are added;
list prices of the bundled reference, one request a question): about {day['haiku']:.0f} dollars on `claude-haiku-5-5`, about {day['sonnet']:.0f} on `claude-sonnet-5-6`, about {day['opus']:.0f} on `claude-opus-5-6`. GUESSES
FROM CHARACTER COUNTS, said to him as such: the dry run's sizes and the sample's `usage` replace them.
BUILT BY: builder run 1122 (its plan `paper-trading-20261123/run-plans/run-1122.json`, its brief `run-plans/briefs-s52-20261229/run-1122.md`): sections 2, 3, 5 and 6 as sections 7 and 8 correct them; `--dry` only.
"""
PLAN.write_text(plan.rstrip("\n") + "\n" + plan8)

# ---------------------------------------------------------------- the decisions file
dec = DECISIONS.read_text()
assert "## Fifty-second session" not in dec
entry = f"""
## Fifty-second session (2026-12-29 UTC, in a code session, session_017eY1WQ5JgQKWMArit1PVAr): his answers first, then the question for the agent and its timed sample, then the run where the agents choose

- **"GO WITH YOUR RECOMMENDATIONS ON ALL THREE, START THE BUILDER" (2026-12-29 UTC, 17:16).** His whole message: "{FIRST}" WHAT IT ANSWERS: the main session's message of 12:38 UTC, which put three things to him, each with a recommendation, and ended "What are your answers on the key, the earlier closes and the settlement window, and do I go ahead with the builder's plan and brief?" THE THREE RECOMMENDATIONS, in that message's own words: (1) the key: "My recommendation: the environment variable. You type it into the settings of the "Markets" cloud environment, under that name."; with it: "A variable is picked up only by a new session, so this session builds and reviews the question and the sample, and the sample is sent first thing next session"; "The environment's documentation says the Claude API can refuse a key sent from a cloud session with limited network access. The first request of the sample will show it. If it is refused, the fallback is a GitHub Actions secret and a workflow you start"; "The key is then readable by every command in every session of that environment." (2) earlier lines' closes: "My recommendation: yes, but each close is handed once, in the first question after it fires."; with it: "The whole history of the trade day so far belongs with the intraday piece (N-29), where it is designed"; "The question says these are how earlier lines ended, never a result of the agent's own trades." (3) the settlement window: "My recommendation: the rule applies, as a mark and not a drop."; with it: "The window: 2:28 pm to 2:30 pm Eastern"; "The agent is still asked there"; "Each trade carries a mark: begins inside the window, open across it, or clear of it"; "Every sum is said both ways, with and without the marked trades, beside the two readings you already keep"; "Nothing is force-closed at 2:28 pm. Whether "exclude" should also mean no new trade inside, or closing an open one, is easier for you to say once the first whole-day run shows what those trades look like." TAKEN AS SETTLED: the three, as recommended; they are written into the plan of the question as its section 8 (`the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`) and joined to entry N-30. "start the builder": builder run 1122 (the question and the sender of the timed sample, `--dry` only), its plan and brief committed before it starts. NOT TAKEN FROM IT: a go for any paper run; the model (his, after the sample); whether "exclude" means more than a mark; what a go that is no check's is held to (B-12); the crossing assumption of reading (ii); the architect's D10, D9, F17, F18; the lock when several builders work side by side. THE SAMPLE'S SENDING stands on his word of the fifty-first session ("Make mend run. Go with your recommendations") and on the plan; before it is sent the main session says in one line what it sends and what it can show; it is sent in the next session, where the key is. "What do I have to select for the api key?": answered in the main session's next message, names only (the Claude Console's own steps for making a key; the environment's settings, where the variable goes); no key's value is asked for, printed or written.
- **"WE HAVE TO USE THE CHEAPEST OPTION AS POSSIBLE" (2026-12-29 UTC, about 17:21, sent while the main session was writing the builder's brief).** His whole message: "{SECOND}" TAKEN AS: a measure for the run in which the agents choose and for a live decider: the charge of the model is held as low as the work allows, and a trade day's charge of more than 100 dollars is said by him to be that trade day's profit. WHAT THE MAIN SESSION DOES WITH IT NOW (the plan's section 8, its second half; the head of this session's briefs): the question's fixed part is the same bytes in every question and is sent to be read from cache; the question is built in two ways of writing with the same content (`named`; `tables`); the dry run writes every question's size by part; the sample's report gives each model's charge for a whole trade day; the models of the sample are an argument, cheapest first. NOT TAKEN FROM IT: it names no model (which model the decider runs on stays his, after the sample); it drops no piece from what is offered ("no possible layer or strategy gets dropped" stands; what is handed stays his); it is no go. THE MAIN SESSION'S READING, HIS TO CORRECT: the API charge is said beside a run's gross figures, never inside them (no cost enters a research figure). TOLD TO HIM WITH IT: by the plan's own guesses (character counts, not measures) a whole trade day asked wherever a line begins is about {day['haiku']:.0f} dollars on `claude-haiku-5-5`, about {day['sonnet']:.0f} on `claude-sonnet-5-6` and about {day['opus']:.0f} on `claude-opus-5-6` at list price; PUT TO HIM: that the sample be sent to the cheapest model first and to the others only on his word.
"""
DECISIONS.write_text(dec.rstrip("\n") + "\n" + entry)

# ---------------------------------------------------------------- the one place: entry N-30, a joined line
lines = ONE.read_text().split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("- N-30, ")]
assert len(at) == 1
i = at[0] + 1
while lines[i].startswith("  JOINED "):
    i += 1
joined = (f"  JOINED 2026-12-29 UTC, FIFTY-SECOND SESSION, HIS WORDS (\"Go with your recommendations on all three, start the builder.\"; \"we have to use the cheapest option as possible. If our api charge is over $100 day "
          "then that is the profit for the day\"; the decisions file, \"## Fifty-second session\"): THE THREE THINGS STILL HIS ARE SETTLED: the key is the environment variable `ANTHROPIC_API_KEY` of the \"Markets\" cloud "
          "environment (a new session picks it up); EARLIER LINES' CLOSES ARE HANDED, EACH ONCE, in the first question at or after the tick the feed hands them (the whole history of the trade day waits for N-29); THE "
          "SETTLEMENT WINDOW (2:28 pm to 2:30 pm Eastern) IS A MARK ON EACH TRADE, NOT A DROP, every sum said with and without the marked trades (for the later trader; nothing of it is built now). FOR THE CHARGE: the "
          "question's fixed part is read from cache, the question is built in two ways of writing with the same content, the dry run writes every question's size by part, the sample's report gives each model's charge "
          "for a whole trade day; no piece is dropped for it and no model is named by it. NOT BUILT YET WHEN THIS LINE WAS WRITTEN: builder run 1122 builds the question and the sender of the sample, `--dry` only "
          "(the plan's section 8). Still his: the model (after the sample); a go for any paper run; whether \"exclude\" means more than a mark.")
lines.insert(i, joined)
ONE.write_text("\n".join(lines))

# ---------------------------------------------------------------- the keys page
keys = KEYS.read_text()
assert "CHOSEN BY HIM" not in keys
KEYS.write_text(keys.rstrip("\n") + "\n\n" + (
    "CHOSEN BY HIM, 2026-12-29 UTC, fifty-second session (\"Go with your recommendations on all three\"; the decisions file): PLACE (1), the variable `ANTHROPIC_API_KEY` of the \"Markets\" cloud environment, typed by him "
    "in the environment's settings (the cloud environment menu of the session, the \"Markets\" environment, Edit, its environment variables; NOT its network secrets, which cannot hold a key for Anthropic's hosts). NOT "
    "THERE YET when this was written (looked at by name at the start of the fifty-second session: not set). A session started after he saves it picks it up; the session that is running does not. The key is made by him in "
    "the Claude Console (a separate account from claude.ai, with its own billing and credits); a key made for this alone can be switched off there without touching anything else. THE FIRST REQUEST OF THE TIMED SAMPLE SHOWS "
    "WHETHER THE API TAKES THE KEY FROM THIS ENVIRONMENT (limited network access); if it is refused: place (2), a GitHub Actions secret and a workflow he starts. A session looks for the key by its name only "
    "(`python3 -c \"import os; print('ANTHROPIC_API_KEY' in os.environ)\"`) and never prints, writes or asks for its value.\n"))

# ---------------------------------------------------------------- the ledger
led = LEDGER.read_text()
assert "HIS THREE ANSWERS ARE ENTERED" not in led
LEDGER.write_text(led.rstrip("\n") + "\n" + (
    "- **HIS THREE ANSWERS ARE ENTERED, HIS WORD ON THE CHARGE IS ENTERED, AND THE PLAN AND BRIEF OF BUILDER RUN 1122 ARE WRITTEN; NOTHING IS BUILT OR RUN YET (2026-12-29 UTC, fifty-second session).** His two messages word "
    "for word in the decisions file (\"## Fifty-second session\"); the plan of the question has its section 8; N-30 has its joined line; the keys page says the place he chose. WRITTEN: the head of this session's briefs "
    "(`paper-trading-20261123/run-plans/briefs-s52-20261229/head.md`: the fifty-first head with two new last blocks, this machine and his word on the charge), `run-plans/run-1122.json`, `briefs-s52-20261229/run-1122.md`. "
    "SET UP ON THE MACHINE, not to be done again on it: the daily files of trade days 2023-10-03 and 2023-10-17 fetched by their branches' names into `/home/user/planes.git` (`root-rows-20231003` `b0c7be8`, "
    "`root-rows-20231017` `9a7fc2e`) and unpacked at `/home/user/out/rows/` (2,194 and 2,293 files; the kept output `scratch-kept-s52-20261229/main-session/setup/fetch_build_days.out`); the walls "
    "`/home/user/out/s52/wall/20231003` (4 row files, 13 book picture files) and `/home/user/out/s52/wall/20231017` (4 and 11) by `setup/make_walls.sh`; `/home/user/out/bin/peak` from its kept copy "
    "(`scratch-kept-s45-20261226/main-session/peak.txt`). READ BY THE MAIN SESSION FOR THE BRIEF, each once, not to be read again unless it changes: reviewer run 1120's report whole (286 lines); "
    "`tools/decider/stack_trader.py` whole (524 lines, Markets `87dca37`); of `tools/decider/real_time_feed.py` lines 40 to 80, 219 to 280 and 406 to 548; of `root/fitting_walk.py` lines 97 to 112, 192 to 283, 466 to 476 "
    "and 522 to 640 (each line cut at 210 characters); the plan of the question whole, again (its text was no longer in the main session's context after it was summarized); the fifty-first head whole; builder run 1119's "
    "plan, brief and check script and auditor run 1121's plan and brief, as forms; scout run 1117's report by its headings only. SEARCHED BY THE MAIN SESSION (greps, each one command): the definitions and constants of "
    "`root/fitting_walk.py`; how `stack_compare.py` and three check files reach the walk's `Day`; `TENTHS`, `STANDINGS`, `LINES`, `FORMS` in `root/swing_fitting.py`; the functions and arguments of `real_time_feed.py`; the "
    "names used by `test_stack_trader.py` and `test_real_time_cut_tape.py`; the bundled `claude-api` reference for the cache prices and the SDK's names (`shared/prompt-caching.md` lines 135 and 144; a grep of "
    "`python/claude-api/README.md` and `streaming.md`); the session's own record for his two messages and the main session's message of 12:38 UTC (one script under `peak`, 19 MB). The `claude-api` skill was loaded once "
    "(before the context was summarized) and is not loaded again. THE STACKS FILE'S sha256 taken once: `134d1bffd2a0115ff385c994e21822982267a563f3ceb9a0f234f48ce7705c6b`. NOT DONE: no check, no test, no program of ours, "
    "no agent, nothing sent to a model; no AWS, RunPod, Render, Supabase or GitHub tool called (an AWS tool became available in the session and was not called). NEXT FREE RUN NUMBER AFTER THE BUILDER: 1123.\n"))
print(json.dumps(dict(day=day, plan_lines=len(PLAN.read_text().split("\n")), decisions_lines=len(DECISIONS.read_text().split("\n")), n30_joined_at=i + 1)))
