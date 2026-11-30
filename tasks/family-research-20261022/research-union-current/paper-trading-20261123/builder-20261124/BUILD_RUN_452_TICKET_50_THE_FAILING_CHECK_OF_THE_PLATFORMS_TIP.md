# Builder run 452 (Sonnet): ticket 50, the failing check of the platform's tip

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 452 (Sonnet): ticket 50, the failing check of the platform's tip

**P1 is pushed. The check file is 18 of 18 clean.**

**Cause, in one sentence:** it is the check's set-up, not the code. The close order goes out the same way as the give-back's (`venue.submit(event, {"style": "cross", "offset_ticks": 0}, ...)`, `paper_execution.py` 333 and 366). The set-up book held a resting bid and no resting offer. The Nautilus matching engine returns no fills from a market order while either side of its book is empty (`engine.pyx` `determine_market_fills_with_simulation`: `if best_bid is None or best_ask is None: return []`). The engine rejected the order with `OrderRejected: no market with no fills for NGX3.GLBX`, so no fill row followed.

- I found no other check of a crossing fill in the platform. The give-back's checks in `test_answers.py` never reach a fill.
- Builder 442's fix is not in the tip I started from. I changed nothing else.

**Lines changed:** one file, `/home/user/wt/b452-platform/paper_platform/test_decider_call_exit.py`, 7 insertions and 4 deletions.
- `_message` takes `side` and `price`. Their defaults are the old `"B"` and `_BID`, so every other caller is unchanged.
- `_held` now first sends one resting offer of 5 on the real kept best offer `_ASK` (received `_R - 1`, index 0). Then it sends the existing resting bid.
- The comment above them says why.
- No assertion was touched or loosened. The fill is still at that message's own book (`_BID`), for one contract, with the trade flat afterwards.
- The offer is the same stand-in kind as the bid: a resting order on the real kept tick's own price. It is not market data.

**Commit:** `c871f46` on branch `b452`, pushed as `3714776..c871f46  b452 -> ccr-0fa81926-0jqgdu` (fast-forward, no refusal). The message is "PROPOSED, NOT YET READ BY THE REVIEWER: ticket 50 [P1, the failing check]: ... [skip ci]".

**Check file:** `python3 -m pytest paper_platform/test_decider_call_exit.py -q -p no:cacheprovider` gave 18 passed. It was run in its own call before the commit call. Before the fix it was 13 passed, then 1 failed (I stopped at the first failure with `-x`). I did not run `test_answers.py`, because `paper_execution.py` is unchanged.

**What is open:**
- P2: waiting for the main session's points from reviewer 455.
- The run program's hand-over (P3) waits on the plan of options.
- Not removed yet: the working copy `/home/user/wt/b452-platform`, which stays until my last point.
- Left over from the debugging: `/home/user/tmp-dbg452.py`, which I deleted.
- I ran no stretch and read no rows beyond the one kept tick the check already uses.

**Limits (`run-0452.json`):** at most 80 tool calls, 80 model calls and 800,000 tokens. I used about 28 tool calls (it may be off by one or two): about 12 Read, 4 Grep, 12 Bash, no Edit or Write. I can't see the token or wall-clock totals from inside the run.
