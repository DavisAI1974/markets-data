# Plan: the question put to an agent where a line begins, and the timed sample (work 1 of the fifty-first session; entry N-28's next step)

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
the message grow by about two and a half. PUT TO HIM WITH THE NEW FIGURES before the whole-day run; the timed sample is the same 200 questions either way. (CORRECTED BY REVIEWER RUN 1120, B-1: NOT SO: the 200 are every 72nd tick at which a line begins, so the sample already stands on the corrected place of asking; 12,434 of the 14,565 ticks at which a line begins on 2023-10-03 hold no call.)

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
SETTLED BY HIS WORD, 2026-12-29 UTC ("Do your recommendation for 1"; the decisions file, the entry of that name): THE AGENT IS ASKED WHEREVER A LINE BEGINS. The line "NOT SETTLED BY HIS WORD" above is answered by it; the build of sections 2, 3, 5 and 6 as this section corrects them may be planned. Still his: the key's place; earlier lines' closes (B-5); the settlement window; the model.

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

HIS WORD ON THE CHARGE, the same day: "I'm just thinking, we have to use the cheapest option as possible. If our api charge is over $100 day then that is the profit for the day". TAKEN INTO THE BUILD; it names no model and cuts no piece (both stay his):
- THE FIXED PART COMES FIRST AND IS THE SAME BYTES IN EVERY QUESTION of a run, sent so that it is read from cache; everything that is the same in every question stands there and nowhere else.
- TWO WAYS OF WRITING THE SAME QUESTION, both built, checked equal in content: `named` (every value under its own name, as section 2 says) and `tables` (a family of values that share a fixed list of names, the 51 forms of
  a count, the members of a line's row, the standings, is written as a row of values in that list's order, and the list of names stands once in the fixed part). Neither drops a value; which one is sent is said when the
  sample is sent.
- THE DRY RUN WRITES THE SIZE OF EVERY QUESTION OF THE WHOLE TRADE DAY, BY PART (the fixed part; the lines' rows; the calls; the state; the base stacks' readings; the closes), in both ways, in bytes and characters. Tokens
  are not known without the key and are not guessed into a record.
- THE SAMPLE'S REPORT GIVES, PER MODEL, THE CHARGE OF A WHOLE TRADE DAY at list price from the measured `usage` (fresh, cache-written and cache-read input, output), beside the seconds. THE MODELS ARE AN ARGUMENT, cheapest
  first: the sample can be sent to one model, and to the next only on his word.
- THE API CHARGE IS SAID BESIDE A RUN'S GROSS FIGURES, NEVER INSIDE THEM (the main session's reading of his standing rule that no cost enters a research figure; his to correct).
THE CHARGE OF A WHOLE TRADE DAY BY THIS PLAN'S OWN GUESSES (section 5: about 15,000 tokens of fixed part read from cache, about 4,700 fresh and about 600 of answer for each of 14,565 questions, before the closes are added;
list prices of the bundled reference, one request a question): about 13 dollars on `claude-haiku-5-5`, about 246 on `claude-sonnet-5-6`, about 492 on `claude-opus-5-6`. GUESSES
FROM CHARACTER COUNTS, said to him as such: the dry run's sizes and the sample's `usage` replace them.
BUILT BY: builder run 1122 (its plan `paper-trading-20261123/run-plans/run-1122.json`, its brief `run-plans/briefs-s52-20261229/run-1122.md`): sections 2, 3, 5 and 6 as sections 7 and 8 correct them; `--dry` only.
