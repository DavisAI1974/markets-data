# Hand-back of reviewer run 1063, word for word (forty-seventh session, 2026-12-26; plan `run-plans/run-1063.json`, brief `run-plans/briefs-s47-20261226/run-1063.md`; it read Markets `4e9eb27` and markets-data `5db18532`, after the walk was run once on each research trade day and before its files were placed or any sum of them was read)

# Reviewer run 1063: one read of the walk program of the fitting and its check (Markets `4e9eb27`, markets-data `5db18532`)

I read the brief, the common head and the plan whole, folded and not cut.

In what follows:
- **P** is `/home/user/Markets/root/fitting_walk.py` (sha256 `4a823fd3...ca912`, the one the receipts name).
- **T** is `/home/user/Markets/tests/root/test_fitting_walk.py`.
- **Page** is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md`.
- **FC, SF, SL** are `root/fitting_counts.py`, `root/swing_fitting.py`, `root/swing_lows.py`.
- "His" is the architect's.

**WHAT I MEASURED MYSELF: lines and places only, no result.** I wrote a third walk from the page's words, with its own layers, members, ways out, order and `prove`. I had already read P, so it is not blind. It walked EVERY stack in the files, not a sample. It took the stored rows through `SL.stored_rows`.

| trade day | stacks | trades | differences |
|---|---|---|---|
| 2023-10-02 | 5,774 | 202,667 | 0 |
| 2023-10-03 | 5,567 | 187,015 | 0 |
| 2023-10-17 | 5,559 | 156,164 | 0 |

Held equal on every stack:
- lines offered, passing, quote missing, closed at the origin, while a trade was open, passed over by `prove`;
- trades, buying, selling, open, `alone_lines`;
- each trade's table, key, side, origin and place of its close.

Not looked at: `own_steps`, `across_steps`, `closed_by`, any sum, any slid figure.

## 1. The fourteen musts of run 1062

**M1 (his first three changes of side; a call gone by its event's end).** This is wording only (Page, eighth note, A).
- (a) P follows it: a call is a start where it is seen at its tick (P:134).
- (b) T:274 makes the same rule its own way.
- (c) Nothing is left.

**M2 (his `hole`; `prove`).**
- (a) C14 is P:284-294, C15 is P:297-307, "the first of" is P:323-346. The two halves are laid together at P:767-769. `prove` is P:351-368, with `bailed` at P:395.
- (b) T:217-221, T:127-131, T:361 and T:397-401 are second methods.
- (c) "Where the bail and the turning fall in one event no proof is asked" is in the program: `bailed` is false there. It is NEVER REACHED: on all three trade days no trade of a stack with `prove` closed in such an event (my count: 0, 0, 0). So no figure turns on it, and no run has shown it.

**M3 (what he laid; the dial).**
- (a) E1 (e) is P:760-763; the dial moved together is P:810-813.
- (b) No test holds that a lay named in the page was made. I listed them from the page's words and looked for each: see point 2, first lays.
- (c) Nothing is left.

**M4 (B13).** Wording only.

**M5 (the dipole at zero; the call's level).**
- (a) P:652 passes only "with the trade". The receipt counts the lines at zero or empty (P:875).
- (b) T:305 and T:767.
- (c) Nothing is left.

**M6 (on a call, the count at the origin).**
- (a) P:216-242: layer and turning read one count, from the last call at or before the origin.
- (b) T:638-647 holds it to the count on the line `origin_last_call_line` names.

**M7 (seen or not; the other line's count on a call).**
- (a) P:196 keeps every call with a tick, seen or not. P:223 makes both lines for both tables.
- (b) T:654-659, a plain search over both lines, 51 forms, both readings and every start.

**M8 (the coming-over).**
- (a) P:134 and P:345; "undone by the origin" is kept out by the count's own layer.
- (b) T:274, T:285. Deliberate fault 5 was caught.
- (c) Two small things:
  - The note asks for the coming-overs with NO TICK counted. `came_over` never sees a call with no tick (P:196, P:280), and the receipt does not say so. The receipts show no call of that word on any trade day, so nothing is missing from these files.
  - The receipt's coming-overs (P:878-887) are held by no test.

**M9 (a missing quote).**
- (a) P:154, P:386, P:409.
- (b) T:387 and T:608.
- (c) The receipts show 0 starts with a quote missing at the origin on every trade day. No trade of any stack closed with no own-side quote. Both branches are in the program and never reached.

**M10 (two readings, neither the result).**
- (a) P:392, and the receipt P:948-954.
- (b) T:609 from the two stored quotes, and T:585.

**M11 (no layer, and the net way).**
- (a) P:817-825. Both stand beside every stack whose way out holds a part besides the turning; my list found none missing.
- (b) T:324 with T:242.
- (c) LEFT UNDONE: the eighth note, D7 (3) and (4), says that under the turning alone neither is made "and the line says so". No column and no receipt sentence says it. That touches 2,089, 2,087 and 2,090 stacks (10-02, 10-03, 10-17). The receipt's `not_a_verdict` (P:984-985) even says the net way "stands beside for that", which is not true of them.

**M12 (every sum twice).**
- (a) P:414-416 and P:459-460.
- (b) T:589-598; the slid ones at T:553 in the sample.

**M13 (the lays W-1 and W-3 are read on).**
- (a) P:757-763.
- (b) E1 (d) is walked again whole. E1 (e) IS NOT among the named stacks (T:478): see point 4.

**M14 (the nine checks).** All nine are in T:
- `prove`: 397.
- Alone and the yardsticks: 483, 528-536.
- Reconciling: 600.
- No start inside a trade: 582.
- Reading (ii): 609.
- The stored turning: 631-647.
- His side against the stored sign: 649-651.
- The open mark: 589.
- The refusals: 702-727.

"The second walk is handed nothing of the program's" holds except for `made_reading` (T:467-471), which T:290 says itself.

## 2. The walk's own rules

- **Order** (P:156): origin, then starts before calls, then the line's number. As D2.
- **A start** (P:130-138, P:345): as C13 mended. The five kinds keep their own `no_start` under every way out.
- **Can be taken** (P:386): both quotes, and not closed at the origin nor without life.
- **`walk`** (P:351-368): the next origin at or after the close's event end AND after the trade's own origin. As D2 and his B9.
- **`prove` against his `seqp`** (`hole.py:14-22`), line by line:
  - `side` is his `hs`: the trade's side only where the bail closed it strictly before the turning (`e[i]<c`), else 0.
  - `ref` is his `ref`: the other-side quote at the taken trade's origin, set on every trade.
  - Passed over at `<= 0`, as his.
  - Any trade taken replaces both. So the other side lifts it, and so does a same-side trade not closed by a bail.
  - The order of his tests (busy, direction, proof) is ours.
- **`first_of`** (P:323-346): the earliest event end; in one event the part that is not one of the ten; a line one of the ten closes at the origin stays there. This names a tie the other way round from the placed counts (`FC.first_of`, FC:385-404, gives it to the ten). It is the same quote, but a reader laying the two side by side will meet it.
- **`count_reading`**: OURS is SF:734-745, the same rule. HIS (P:210-213, P:235) is the last side kept through zero, turned only on the other side, as his B5.
- **C10, C13, C14, C15** (P:244-307): each as the page. Where a stack has C15 without the layer "price against the first print" (E2 (c)), a start already across is closed at its next print across. That is what the page says.
- **The mark, the fall, alone, slid** (P:158, 371-376, 425-436, 439-461): as D4, D6 and D7. The fall begins at zero.
- **`beside`** keeps `prove` where the stack has it. So the no-layer yardstick of those stacks is not "with nothing read", as its words say (P:824).
- **The first lays.** Every lay of E1 (a) to (f) and E2 (a) to (e), (g), (h) is in the files or named in the receipt. Nothing is laid that the note does not name.
  - ONE IS MISSING AND NOT SAID. E2 (f) says "each named reading of C13". C13 has two; "the count came over at this call" is not added to F15, the one other base whose starts are calls of the count's line (P:804-808). As said in C13, each form and reading would be a stack more.
  - "The count taken out" is not laid on the two bases closed only by the turning (P:794), since no way out would be left. It is not said either.
- **One change at a time.** True by the page's words, with these moving two things:
  - (b) also moves the turning (the page says so), and on the last base the coming-over.
  - (e) "the count taken out" also takes the turning.
  - (h) moves two by design.

## 3. Knowing ahead

I found no layer and no part of a way out that holds the tape later than its word says.

- **Standings**: among the flips BEFORE the call (SF:403-415). They need no later flip.
- **A call whose tick lies in the origin's own event**: the origin is that event's last row, so the tick is not later.
- **`came_over`**: this call and the one before it.
- **Members** (P:592): laid only where the known-at word is in `EARLY`, no later tick is named, and the laying is by word or sign. 317 on each trade day, carrying five known-at words, each "nothing later".
  - The groups of a third or tenth are refused.
  - I looked hardest at `back_of_..._quote_steps_from_bail_2`: it is written only where bail 2 closed BEFORE the back start's origin (SF:1014-1020).
  - `back_of_is_at_the_origin` joins the two words nobody could tell apart then (FC:231).
- **Which member groups are laid as stacks** is taken from the whole trade day's lines (P:802). That decides which stacks exist, not what a layer says at a tick.
- **The first print**: it stands before anything read against it.
- **The net way**: refused in a stacks file (P:855), laid only in `beside`, marked `known_only_afterwards`.
- **The walk**: a close decides only what comes after it. "Closed at the origin" and "no life" are known at the origin.
- **The slid walks** do read later lines' layers. They are a yardstick, never a trade a decider could take.

## 4. The check

**The eight tests:**

| test | second method? | leans on the program for |
|---|---|---|
| the test day refused | yes | nothing |
| the second walk | yes | which stacks (`FW.beside`, `FW.spec`, `FW.key_of`, T:483-484); the made members |
| every stack's line from the file | yes for sums and counts | the file's own `own_steps` and `closed_by` |
| the readings of the count | yes | nothing (`FW.Day` is the thing held) |
| the ten ways' closes | yes, but of the TABLES, not of P | nothing |
| the refusals | partly | `FC.members_of`, `FC.EARLY`; the known-at words are its own list |
| the cut | no: the layers are already made, so it shows the walk only, never a layer | `D.walked` |
| the receipt | yes for what it reads | nothing |

**Leanings and whether they hide a shared fault:**
- 110 of the 317 members are made by the counts program, not stored. T takes them from the program (T:470). I made all 110 again from stored columns: 0 differences.
- T:718 reads only the first 200 of the names not laid and does not say so.
- With `FITTING_WALK_MADE` the check compares this program's sha256 and the tables', not the counts program's (T:445-447), though the receipt holds it.

**What the sample does not reach** (from the files' keys):
- 184, 181 and 182 stacks were walked again.
- NO stack under `b1`, `x1`, `x3p` or `j1` is among them on any trade day.
- `bq` is not reached on 2023-10-17. The flips of line20 as a start are not reached on 2023-10-02 or 2023-10-03.
- T:561 counts the ten as one part, so it does not notice.
- W-3 is read on `x1`, `x2`, `x3p`, `x3q`.

**What it does not assert was reached:** a tie in one event, a missing quote, a close with no quote, an open trade, a shift of 0.

**What no assertion holds:**
- On every stack:
  - `seconds_in_the_open_trade`, `alone_unchanged_across`;
  - the word columns against the key (`said`, `layers`, `way_out`, `starts`, `prove`, `count_...`, `layers_beside_the_count`, `what_is_slid`);
  - the receipt's coming-overs.
- On a stack outside the sample:
  - each trade's `own_steps`, `closed_by` and `kind`;
  - `smallest_own`, `largest_own`, `seconds_in_closed_trades`;
  - all `alone_...` and all `slid_...`.

I held the word columns to the key on all three trade days: 0 differ.

**Why I do not call the unheld `own_steps` a must.** Each part's quote is held on its own:
- the ten: T:693;
- our turnings: T:636-647;
- his form's turnings: T:670;
- C14 and C15 are laid at one setting, which is in the named stacks.

One code path joins them for every way out, and my third walk held the place of the close on every trade of every stack. No fault of THIS text is left that I can name. A later text could have one. The mend is in note N1.

**The deliberate faults:**
- All nine were caught by the second walk; the run stops at the first failure. So the record shows nothing about what the other tests would catch alone.
- **The one not caught.** Over ALL stacks there are such ties on 2023-10-02 too: 17 trades in 17 stacks, none in the sample. On 2023-10-03 there are 33 in 22 stacks, and on 2023-10-17 33 in 21. The turned-round sort would fail at T:525 on 10-03 and 10-17, where the sample holds 10 and 19 of them. That is from the text; I did not run it. The rule moves only `closed_by` and its counts here, no sum, since no stack with `prove` has such a tie.
- Kinds not among the ten that WOULD PASS:
  - a lay left out or laid under wrong words;
  - a wrong word column;
  - a wrong `seconds_in_the_open_trade` or `alone_unchanged_across`;
  - a wrong coming-over count in the receipt;
  - a wrong `own_steps`, `closed_by` or `kind`, or a wrong alone or slid figure, that shows only outside the sample.
- Kinds not tried, which by the text would be caught:
  - the last flip either way in place of the trade's side;
  - his side dropped at zero;
  - `prove` never lifted;
  - the wrong net way;
  - a later-known member let through.

## 5. What would mislead when the walk is read

I found no pooling, average, ranking, cost, mid price, cut-off, verdict word or made-up number in the program or the receipt. 0.9 is his setting among the other tenths.

What a reader must be told:
1. **How many were looked at.** 5,774, 5,567 and 5,559 stacks were walked, so one standing far from the others has been picked out of that many. They are not that many different things:

   | trade day | taking no trade | taking 1 to 5 | different lists of trades among those that trade |
   |---|---|---|---|
   | 2023-10-02 | 1,266 | 1,575 | 2,965 |
   | 2023-10-03 | 911 | 1,096 | 2,959 |
   | 2023-10-17 | 1,054 | 1,988 | 2,534 |

   A stack that takes no trade has a sum of 0, which is not a result.
2. **"The count alone, held" is 3, 8 and 3 trades.** A base's one-change neighbours that add a layer to it divide those few. About 1,030 stacks a trade day carry its layer.
3. **The slid sums** say what the lines and closes would give if the layers were laid on other lines. They cannot show a cause. Where the count is slid they may say only "one side at a time". `slides_made` 0 beside "every layer" means the layers passed every line or none.
4. **Under the turning alone nothing stands beside**: no no-layer walk and no net way.
5. **Reading (i) is not what a trade makes. Reading (ii) assumes both orders cross at once**, which his rule keeps out, and is his to choose. (ii) takes one gap for every trade, so many-trade and few-trade stacks can change places.
6. **More than half the stacks end the trade day with a trade open** (3,248, 3,816 and 3,419). The counts of above and below, the smallest, the largest and the falls leave it out.
7. `a_yardstick` is false on a no-layer stack that E1 (a) also laid. It is the same yardstick all the same.
8. In the receipt, `said` of a stack not walked is its key as text inside text, not words.

## NOTHING MUST BE MENDED BEFORE THE WALK'S FILES ARE PLACED AND READ

Notes, none needing the walk made again:
- **N1.** In T, in the loop at T:606, for every closed trade: `own_steps` equal to the tape's own-side quote at the close's row less the one at the origin. Name E1 (e) at T:478. For the next time the check is run.
- **N2.** Say in the record placed beside the files: under the turning alone neither yardstick is made (M11's half left undone).
- **N3.** Say that F15 with "the count came over at this call" was not laid, and lay it with the second lay if wanted. Say too that "the count taken out" has no way out on two bases.
- **N4.** Before the next lay: a line on the stack saying which yardsticks stand beside it, and the receipt's `not_walked` in words.

## What I could not show

- That `own_steps`, `closed_by`, the sums, the alone and the slid figures are right outside the sample. I was not to read or compare them. I give the reasoning in point 4, not a measurement.
- That the tie rule lifts `prove`, or what a missing quote does. Neither happens on these three trade days.
- That the tie fault would be caught on 10-03 and 10-17. From the text only.

## Seen only in part

- **Whole:** P (1-1030), T (1-781), the seventh and eighth notes (Page 740-1121), run 1062's hand-back (1-215), `hole.py`, `joinlay.py`, `stack16b.py`, `red_walk.py`, `red-walk-20231002.txt` (80 lines), the count, run and check logs. All folded, none cut.
- **In part:**
  - FC: 48-405, 530-536, 905-921.
  - SF: 94-96, 115-136, 154-210, 303-356, 403-417, 670-757, 862-880, 960-1034, 1082-1090.
  - SL: 265-340.
  - `swing_trades.py`: 96-216.
  - The rest of these only as a search's lines, cut at 200 or 220 characters.
  - The Page before line 740: only its headings, cut at 120.
- **The receipts:** `counted_apart`, `not_walked` (reasons, the count of each, the first two of each), member names and known-at words. Its sentences I read in P.
- `red-walk-20231002-did-not-run.txt` was not opened.
- The outputs of my third walk went through `tail -20`; each is four or five lines and nothing was lost.

## My own slips

- My third walk used, as input, each way out's word column and closing-tick column from the tables. I read these as places, not results. No `_result` column and no quote change was opened, and none of it was printed. If the brief meant those too, this went past it.
- It ran once under the heavy lock (2023-10-02: 9.9 s, 1,101 MB). It then ran on the other two trade days without the lock, by that figure.
- The red record's `E` lines showed me the broken figures and the two (-34, -65) the brief names. Nothing rests on them.
- No command was refused. I called no function of P. `/home/user/out/r1063/` is deleted; nothing of mine is left. No edit, commit, push, fetch or pull; nothing of 2023-10-18; no outside tool.

## Count

33 tool calls of 120, this hand-back included; 11 model replies of 120; no sub-agent, no retry, no graph write. Tokens and wall clock are not visible to me.
