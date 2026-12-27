# The plan of the widening of the real-time ROOT (fiftieth session, 2026-12-27 UTC)

Greg, 2026-12-27: "no possible layer or strategy gets dropped. Everything should be available and the agents decide which to chose"; "Yes that's right, widen the list
after the test"; "keep the pieces we're using in the stacks also as individual pieces too so a builder can create new different stacks if needed or just to use as
individual pieces if needed"; "we don't need all of our depth if nothing uses it ... Now we only want to calc or consume what we need"; "Yes lift the hold, go ahead with
the widening".

## What it is

The real-time ROOT (`root_real_time/`, Markets `4c37c5e`) makes at the tick what the 86 stacks of the first paper run read. Its test on trade day 2023-10-02 showed
no difference (the research file, entry N-28). THE WIDENING makes at the tick EVERYTHING THE THREE STACK LAYERS HOLD, because the three layers are what the pieces on
offer read (the walk of the lays read its members, counts, ways out and calls from the same tables): every row and every column of `stack-lines`, `stack-calls` and
`stack-closes`. Nothing beyond the three layers is added: the depth no piece reads stays in the daily files.

THE MEASURE IS THE SAME AS BEFORE: on each build day (2023-10-03, 2023-10-17) every row and column made equals the stored layer, 0 differences, and the cut tape shows
that nothing given at a tick depends on a later row. The method, the wall, the go and the standing rules are those of the plan read by reviewer run 1095
(`PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`) and are not written again here; the reviewer reads the whole diff of the widening before any run uses it.

## What is not made today (from the stored layers of trade day 2023-10-03; `scratch-kept-s50-20261227/main-session/widening/inventory-20231003.json`)

| layer | stored | made | not made |
|---|---|---|---|
| `stack-lines`, columns | 338 | 26 | 312: the 307 other `m__` members (107 families) and `at_the_origin__` of b1, bq, x3q, j1, j2 |
| `stack-lines`, rows | 28,659 | the five kinds of start and the flips of line60 (25,467) | the flips of line20 (3,478), the calls of line20 that are not flips (1,101), the calls of line60 that are not flips (613): the list's table said "ONLY the calls whose kind is the flips of line60" |
| `stack-calls`, columns | 65 | 11 | 54: `hump`, `began_by`, `seen_at_its_tick`, `standing__contracts`, `tick_received_ns`, and 49 forms of the count (every flip; each of the five standings at 0.1 to 0.9 and weighted, less the two made); on line20's rows the two made forms too |
| `stack-closes`, ways | 10 | b2, b3, x1, x2, x3p | b1, bq, j1, j2, x3q; and all ten for the kinds of line not made |

## Three builder runs, one after another (each its plan and brief in git first, each audited)

1. **W1 (run 1105): the ways, the kinds, and the mends.** All ten ways out for every line that is not apart, of EVERY kind (the five starts, the flips and the calls
   that are not flips of both lines); `at_the_origin__` of all ten (bq and x3q can close at the origin: the door settles them with the line, not before it); the rows of
   `stack-lines` for every kind of call; the five plain columns of `stack-calls`. THE MENDS reviewer run 1103 said should be made, B1 to B10 and B12, and the cut tape's
   end-of-day rows held (auditor run 1102).
2. **W2 (run 1107): every form of the count.** The 49 other forms on every row of `stack-calls`, both lines.
3. **W3 (run 1109): every member.** The 307 other `m__` columns on every row of `stack-lines`.

A VALUE THAT CANNOT BE KNOWN AT ITS TICK AS IT IS STORED (it reads a later row, or the whole trade day at once) IS NOT MADE AND NOT FAKED: the builder names it, with the
stored statement and its numbered line, and it is put to Greg (a form known at the tick is a new calculation: his to say). The compare lists it as NOT MADE with its
counts. The stored layers' own known-at words (`root/stack_layers.py` 45 to 47: a column is laid only if known at the origin, the call or its tick) say none should be
found; the cut tape is what shows it.

EACH PIECE STAYS ITS OWN COLUMN, as the stored layers hold it: a stack is a combination of columns, and a builder of stacks can take any one alone.

## After the three runs

The reviewer reads the whole diff of the widening once; its audit; what it says must be mended is mended. Then THE MAIN SESSION holds the widened version to the stored
layers of trade day 2023-10-02 (one run of `facts-only` and its compare; no trader, no trade), which no builder run opens. Then a run in which every piece is offered and
an agent chooses is HIS TO GIVE (a decider run; how the decider picks is his; which model the decider runs on is his open question of this session).

AMENDED 2026-12-27 UTC ON HIS QUESTION ("Can't we do the builders in parallel?"): W2 (run 1107, every form of the count) RUNS BESIDE W1, in a second working copy of the code (`/home/user/Markets-w2`, a git worktree on a local branch that is never pushed), and the main session joins its commits onto W1's when both are kept; W3 (every member) starts when the two are joined.
