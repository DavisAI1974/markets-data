"""Fifty-first session: the plan of the question put to an agent at a line and of the timed sample (work 1), with the correction of what was put to him;
the key's place in KEYS_WHERE_THEY_ARE.md; Part 3 added to reviewer run 1120's brief before it starts. Writes text only."""
import pathlib
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"; B = PAPER / "run-plans/briefs-s51-20261229"
R = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
F = U / "the-agents-choose-s51"; F.mkdir(exist_ok=True)
PLAN = F / "PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md"
PLAN.write_text("""# Plan: the question put to an agent where a line begins, and the timed sample (work 1 of the fifty-first session; entry N-28's next step)

Written 2026-12-29 UTC by the main session. NOT BUILT, NOT RUN. Provisional. Gross only. Each trade day its own. No piece, way out, stack or model is set over another.
His word: "Make mend run. Go with your recommendations" (the decisions file, fifty-first session, with what it does and does not answer). THE FOUR JOBS: this question serves START and DIRECTION
(a line is taken or not; its side is the line's own) and EXIT (which way out); HOLD is not asked here (the way out chosen at the start holds the trade; a hold call at the tick is a later step).
STANDS ON: entry N-28 (the real-time ROOT makes every row and column of the three stack layers at the tick; 0 differences on three trade days); the stack trader
(`tools/decider/stack_trader.py`, sha256 `59adbf49...`, read whole by the main session from its byte copy at Markets `a186b1e`: every line number below is of that copy);
scout run 1117 (no decider is set to a model; the door `MailboxDecider` and `tools.decider.serve`).

## 1. A CORRECTION OF WHAT WAS PUT TO HIM (the main session's own fault, found while this plan was written)

The message he answered said: "asking at every tick with a call ... 5,777 questions on 2023-10-03 and 5,213 on 2023-10-17 ... handed that call's forms and standings, the lines that begin there".
THAT DOES NOT OFFER EVERY PIECE. Counted on the stored layers (`scratch-kept-s51-20261229/main-session/work-1-figures/the_ticks_at_which_a_line_begins.json`), 2023-10-03 | 2023-10-17:
- a line is handed at ITS ORIGIN'S place (stack_trader.py line 249), not at a call's tick. Lines: 30,659 | 28,593. TICKS AT WHICH ONE LINE OR MORE BEGINS: 14,565 | 13,345.
- of those ticks, 10,277 | 9,503 hold a start of table 0 (the five kinds: at the low, above, back, higher under the low, higher under the higher low: 23,501 | 22,180 lines) and
  5,774 | 5,211 hold a line of table 1 (the flips and the calls that are not flips: 7,158 | 6,413 lines); 1,486 | 1,369 hold both.
- of the ticks at which a call is made (5,788 | 5,224 by place; the 5,777 | 5,213 said to him counted by received nanosecond, eleven pairs of ticks on each trade day share one), 3,657 | 3,303 begin no line at all;
  no start of table 0 begins at a tick at which a call is made.
- of the 86 base stacks, 14 start on the flips of line60, 47 on "higher, under the low" and 25 on the five kinds of start: 72 of the 86 read a start of table 0.
SO: asked only at ticks with a call, the agent would never be asked at 72 of the base stacks' starts nor at any start of table 0. His rule ("no possible layer or strategy gets dropped. Everything should be
available and the agents decide which to chose") gives the measure: THE AGENT IS ASKED WHEREVER A LINE BEGINS. That is 14,565 | 13,345 questions a trade day, not 5,777 | 5,213; the cost and the hours of
the message grow by about two and a half. PUT TO HIM WITH THE NEW FIGURES before the whole-day run; the timed sample is the same 200 questions either way.

## 2. When the agent is asked, and what it is handed (everything known at the tick; nothing later)

ONE QUESTION AT EACH TICK AT WHICH ONE LINE OR MORE IS HANDED (1 line at 4,899 | 4,655 of those ticks, 2 at 5,231 | 4,292, 3 at 3,196 | 3,052, 4 to 6 at 1,172 | 1,269, 7 and more at 67 | 77; the most 13 | 15).
The question is built from WHAT THE FEED HAS HANDED UP TO AND AT THAT TICK and nothing else (the same `feed_rows.Tick` objects the stack trader is handed; no file opened; nothing under `afterwards/`):
(a) FOR EACH LINE THAT BEGINS AT THE TICK, its row of `stack-lines` whole: table, key, kind, side, apart, apart_free, the dipole at the origin, its own-side and other-side quote in steps and the gap,
    the ten `at_the_origin__<way>` words, and ALL 317 members, each under its own name (the 250 of the count as five tables of 51 forms; the other 67 name by name). A member that is empty or "not on this
    table" is said so, never left out.
(b) THE CALLS: every row of `stack-calls` handed at this tick, whole (line, way, is a flip, began by, seen at its tick, the 51 forms of the count as numbers, the five standings as numbers).
(c) THE PIECES THE STACK TRADER MAKES FROM THE CALLS HANDED SO FAR, for both lines and for the line's own side (stack_trader.py `_call` 113 to 139 and `read` 147 to 191), each as its own named value so a
    new stack can be made of them: the count's sign and its last side kept through zero for every form (2 lines by 51 forms); the five standings and `began_by` of the last flip to the trade's side on each
    line (the push; brought); for each line, standing and tenth, whether the last flip at or above it was with or against the trade or none yet; for every count, whether it came over at this call.
    THESE ARE FIGURES AND WORDS, not only signs: the standings are numbers from 0 to 1.
(d) THE BASE STACKS AS OPTIONS, NEVER ANSWERS: for each stack of the run's file of stacks that names the line's kind as a start, the trader's own reading of it on this line (`Trader.read`): passes or not,
    and every layer with its words, its reading and why it has none; with the stack's `why`, its count, its layers and its way out. A stack that does not pass is shown as not passing with the layer that
    fails: it is still an option to build from.
(e) THE FIXED PART, the same in every question (sent once and read from cache after): the brief; what every member family, form, layer kind and way out IS, in the walk's own words (`root.fitting_walk`
    `layer_words`, `part_words`; the known-at entry of each column); the file of stacks whole. His frames stand in the brief word for word: the stacks are the base, options never answers; every piece
    apart too; gross; nothing known later.
NOT HANDED: any row of `stack-closes` (a line's close lies after its origin: for a new line it is always later than the question); any result of any trade, the agent's own earlier ones among them; any
count over a trade day; anything of another trade day; a fee, a fill, a mid price. THE GUARD IS A CHECK, not a promise: the question built at a tick equals, byte for byte, the question a run that STOPS at that
tick builds (the prefix check the widening's checks already make for the layers).

## 3. What the agent answers

For EACH line of the question, one entry: `{"line": [table, key], "action": "take" | "skip", "out": [...], "rests_on": [...], "why": "<one sentence>"}`.
- `out` (only with take) is a way out IN THE WALK'S OWN FORM, the form a stack's `out` has: one or more of the ten (`b1 b2 b3 bq x1 x2 x3p x3q j1 j2`), `turning` (with the count it turns on: line, form,
  reading), a flip against (`["flip against", line, standing, tenth]`), the print across. SO AN ANSWER IS A STACK OF ONE LINE and is closed by the trader's own closing statements (stack_trader.py 210 to 245,
  303 to 324): no new rule of closing is written.
- `rests_on` names the pieces or the base stacks it rested on (names that stand in the question; one at least); `why` is one line.
- an answer that cannot be read (a name not in the question, an `out` the walk refuses, a line not asked, a line left out) is KEPT as it came and that line is counted as not answered; it is never mended.
NO FIXED COUNT OF TICKS, TRADES OR SECONDS is a start, a hold or an exit anywhere in the question or the answer.

## 4. How an answer becomes a trade (the whole-day run; needs his go and its own go file; not in the sample)

EVERY TAKE IS LAID AS ITS OWN TRADE, at its line's origin, at the quote, in both readings (`own`; `across`), closed by its own `out`; many may be open at once (most lines open at once in the stored layers:
2,051 on 2023-10-02). BESIDE IT, FROM THE SAME ANSWERS AND WITHOUT ASKING AGAIN: the reading in which a take is passed over while the agent has a trade open (one trade at a time, as each stack trades).
Both are kept; which one is "the" trader is HIS (how the decider picks). BECAUSE NO ANSWER IS TOLD HOW AN EARLIER TRADE ENDED, THE QUESTIONS OF A TRADE DAY DO NOT DEPEND ON ONE ANOTHER: they can be sent side
by side (or as one batch at half price), and the run's hours are not 14,565 answers one after another. THE SECONDS AN ANSWER TAKES ARE RECORDED ON EVERY ANSWER, and beside the entry at the origin (the tape
waiting) stands the entry at the first tick after the answer's own seconds (what a live feed would have given): both, neither a verdict. The 86 stacks' own trades of the same trade day stand beside it.
THE SETTLEMENT WINDOW is his and not answered: nothing here leaves it out or keeps it in on its own; the run's lines carry their times so either reading can be made.

## 5. The timed sample (his go: the recommendation he answered; billed to the key he gives; no trade is made)

WHAT IT CAN SHOW THAT IS NOT ALREADY SHOWN: how many seconds one answer takes on each model and how many tokens one question truly is (today both are guesses from character counts), and whether each
model's answers can be read. IT MAKES A LINE FOR NO TRADE: nothing is laid, no answer is held to how any line ended.
- THE 200 QUESTIONS: of trade day 2023-10-03, every 72nd tick at which a line begins, by place, from the first (14,565 // 200 = 72; the first 200 of the 203 it gives): all hours of the trade day, starts and
  calls as they come. A way of taking a sample for a measurement, never a rule of trading.
- THE MODELS: `claude-haiku-5-5`, `claude-sonnet-5-6`, `claude-opus-5-6`, each of the 200 once: 600 requests. ONE REQUEST AT A TIME on a model (a lone request's seconds), streamed; recorded for each:
  the seconds to the first word and to the end, the `usage` record whole (fresh, cache-written and cache-read input, output), the stop reason, the answer as it came, whether it can be read. Effort `low`
  (the setting for a fast answer; thinking cannot be turned off on two of the three, so none is asked to turn it off); the setting is written in the record and is his to change. NO FALLBACK MODEL: an
  answer by another model would spoil the measure; a refusal or a schema failure is recorded as what it is. No retry by the SDK (`max_retries=0`); a request that fails is recorded and not sent again.
- ITS LIMITS, written before it starts: 600 requests; it stops when the cost counted from the `usage` records at list price passes 25 dollars; every figure reported against. THE ESTIMATE: about 10 dollars
  (about 15,000 tokens of fixed part read from cache, about 4,700 of that tick's values with two lines, about 600 of answer: an estimate from character counts, which the sample replaces).
- WHERE IT RUNS: where the key is. The program reads the key from the environment by the SDK's own way, never prints it, writes it nowhere. See `paper-trading-20261123/KEYS_WHERE_THEY_ARE.md`.
- WITHOUT A KEY NOTHING IS SENT AND NO ANSWER IS STOOD IN FOR: `--dry` writes the 200 questions and their sizes and sends nothing.

## 6. What is built, in which order

1. `tools/decider/agent_question.py` (Markets; code only): the question at a tick from the feed's handed facts and the trader's state (it holds a `stack_trader.Trader` and reads its state and its `read`;
   `stack_trader.py` is not changed). ITS CHECKS, on real rows of both build days, the failing check first: the count of questions over the whole trade day equals the count above; every line of
   `stack-lines` is in exactly one question, at its origin; the prefix check; no column of `stack-closes` and no later row in any question; each base stack's reading in a question equals what the stack
   trader's own run of that trade day recorded for the lines it took (the kept records of the 86 stacks on 2023-10-03).
2. `tools/decider/agent_sample.py`: the sender of section 5, by the official `anthropic` SDK as the bundled `claude-api` reference gives it (the builder reads its python pages; no call is guessed);
   `--dry` checked here; the sending itself cannot be checked without a key and is said so.
3. AFTER THE SAMPLE AND HIS CHOICE OF MODEL: the trader of section 4 and the whole-day run under its own go file. Not in this build.
ONE builder run for 1 and 2 after reviewer run 1120's read of this plan; one reviewer's read of its diff; one audit.
""")
# ---- the page put to him: the correction, appended (nothing deleted)
p = U / "scratch-kept-s51-20261229/main-session/work-1-figures/THE_THREE_QUESTIONS_PUT_TO_HIM_20261229.md"
p.write_text(p.read_text().rstrip("\n") + "\n\n## CORRECTED 2026-12-29 UTC (after his answer; the main session's own fault)\n"
 "\"Asked at every tick with a call\" does not offer every piece: a line is handed at its origin, no start of table 0 begins at a tick with a call, and 72 of the 86 base stacks read a start of table 0. "
 "THE AGENT IS ASKED WHEREVER A LINE BEGINS: 14,565 questions on 2023-10-03 and 13,345 on 2023-10-17 (`the_ticks_at_which_a_line_begins.json` beside this file), not 5,777 and 5,213 "
 "(and those two were counted by received nanosecond: by place they are 5,788 and 5,224). The cost table above, at 14,565 questions and about 4,700 fresh tokens a question (two lines), by the same list prices and the same kind of guess: "
 "Haiku 5.5 about $13, Sonnet 5.6 about $250, Opus 5.6 about $500, Fable 5.2 about $950 a trade day; half as one batch. The plan: `the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`, section 1. Put to him.\n")
# ---- the keys page
k = PAPER / "KEYS_WHERE_THEY_ARE.md"
k.write_text(k.read_text().rstrip("\n") + "\n\n## The model API key for a decider (added 2026-12-29 UTC, fifty-first session)\n\n"
 "| Key | Name it is read by | Where it is kept | Who reads it |\n| --- | --- | --- | --- |\n"
 "| Anthropic API key | `ANTHROPIC_API_KEY` | NOWHERE YET (checked by name in the session: not set; no GitHub secret of that name is recorded) | the timed sample of the decider's question (`tools/decider/agent_sample.py`, planned); later a live decider |\n\n"
 "What the session found on 2026-12-29: the session's secure form for a credential REFUSES Anthropic's own hosts (called once for `api.anthropic.com`; he was not asked), so the key cannot be a network secret of the environment. "
 "The host itself is reachable from the \"Markets\" environment (one request with no key: HTTP 401 from the site, \"x-api-key header is required\"). "
 "The environment's own documentation: a Claude API key can go only in an ENVIRONMENT VARIABLE of the environment, typed by him in its settings, readable by every command of its sessions, picked up by a NEW session; "
 "and in a session with limited network access the Claude API can refuse the key, so a program that needs it is better run outside cloud sessions. "
 "THE THREE PLACES IT CAN GO, his to choose: (1) the \"Markets\" environment, as the variable `ANTHROPIC_API_KEY` (as the two Pushover names are kept), used from the next session; "
 "(2) a GitHub Actions secret of that name on paper-trading-platform, beside his other keys, with the sample run by a workflow he starts; (3) his own computer, where he runs the sample's one command himself. "
 "A session never asks him to paste it into the chat and never writes its value.\n")
# ---- reviewer run 1120's brief: Part 3, before it starts
b = B / "run-1120.md"; t = b.read_text()
mark = "## Your report\n"; assert t.count(mark) == 1
part3 = f"""## Part 3 (ADDED 2026-12-29 UTC, before this run started): the plan of the question put to an agent where a line begins

`{R}/the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`, whole (the launch message gives its line count), read against `tools/decider/stack_trader.py` (524 lines, whole, from
the copy among the stored-program copies the launch message names) and against the package's door as the mends leave it. It is a plan: nothing of it is built.
11. KNOWING AHEAD: of everything section 2 hands the agent under (a) to (e), is each thing known at the tick of the question, as the stack trader and the package make it (the trader's `_call`, `read`,
    `_offer`; the door's hand-over)? Name anything that is known only later, or that the trader reads at another tick than the plan says. Is leaving out every row of `stack-closes` right, and are the ten
    `at_the_origin__<way>` words known at the origin?
12. THE PLAN'S STATEMENTS ABOUT THE STACK TRADER, each against the numbered line: a line is handed at its origin (249); what `_call` keeps (113 to 139); what `read` gives (147 to 191); that an answer in
    the form of a stack's `out` can be closed by the statements at 210 to 245 and 303 to 324 with no new rule of closing; that each stack trades one trade at a time. Name each that does not hold.
13. Section 4 says the questions of a trade day do not depend on one another. Does anything the plan hands at a tick depend on an earlier ANSWER or on an earlier trade of the agent's? Does anything in the
    trader's state that (c) reads depend on trades taken (the rule `prove`, `self.ref`, `self.last`, `self.open`)?
14. HIS RULES IN THE PLAN: every piece on offer and each apart too; the stacks as options, never answers; no fixed count of ticks, trades or seconds as a start, a hold or an exit (is the 72nd-tick sampling
    of section 5 anything but a way of taking a sample?); gross; nothing ranked; no verdict; the settlement window left his; what the plan takes as settled by his word against the decisions file's entry.
15. THE CHECKS OF SECTION 6: would they catch a question that holds something later than its tick? What they do not hold.

"""
b.write_text(t.replace(mark, part3 + mark).replace("(C) THE TEN ANSWERS, numbered as above.", "(C) THE FIFTEEN ANSWERS, numbered as above (1 to 10; 11 to 15 of Part 3).")
             .replace("whether it answered each of its ten numbered questions", "whether it answered each of its ten numbered questions"))
a = B / "run-1121.md"; ta = a.read_text(); old = "(g) whether it answered each of its ten numbered questions;"; assert ta.count(old) == 1
a.write_text(ta.replace(old, "(g) whether it answered each of its fifteen numbered questions (Part 3, the plan of the question, was added to its brief before it started: say from git whether that commit came before its first message; whether it read the plan and `stack_trader.py` whole);"))
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: THE PLAN OF THE QUESTION AT A LINE AND OF THE TIMED SAMPLE IS WRITTEN; WHAT WAS PUT TO HIM IS CORRECTED (2026-12-29 UTC). NOT BUILT, NOT RUN.** "
 "`the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`. THE CORRECTION (the main session's own fault): \"asked at every tick with a call\" would have left out every start of table 0 and 72 of the 86 base stacks; a line is handed at its origin; "
 "THE AGENT IS ASKED WHEREVER A LINE BEGINS: 14,565 | 13,345 ticks on 2023-10-03 | 2023-10-17 (30,659 | 28,593 lines), not 5,777 | 5,213 (which were by received nanosecond: 5,788 | 5,224 by place). "
 "ONE COUNT MADE FOR IT, on the stored layers of the two build days, place columns only, under `peak` (0.5 s, 158 MB): `scratch-kept-s51-20261229/main-session/work-1-figures/the_ticks_at_which_a_line_begins.py` and `.json`; not made again. "
 "READ BY THE MAIN SESSION ITSELF FOR THE PLAN, named here: `tools/decider/stack_trader.py` whole (524 lines) from a byte copy of Markets `a186b1e` (`/home/user/out/s51/plan-copies/`, sha256 `59adbf49...`); scout run 1117's kept report whole; the file of the 86 stacks (its keys and counts of `starts`, `out`, layer kinds); the column names of the three stored stack layers of 2023-10-03; `KEYS_WHERE_THEY_ARE.md`. "
 "ONE REQUEST WITH NO KEY to `api.anthropic.com` (HTTP 401 from the site: the host is reachable from the environment). THE KEY'S THREE POSSIBLE PLACES are in `KEYS_WHERE_THEY_ARE.md`, put to him. "
 "REVIEWER RUN 1120'S BRIEF HAS A PART 3 (the plan, questions 11 to 15), added in this commit before the run starts; auditor run 1121's brief says so.\n")
print("written", PLAN.stat().st_size)
