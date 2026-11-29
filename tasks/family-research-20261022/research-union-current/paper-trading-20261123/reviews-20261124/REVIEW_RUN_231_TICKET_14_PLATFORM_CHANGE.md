# Reviewer run 231 (Opus): ticket 14, the platform change as it stands

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 231 (Opus): ticket 14, the platform change as it stands

**What I read:** the whole diff `d2403b1^..28d4dbb` for session.py (847 diff lines), answers.py, trial.py, run.py and feed.py. I read test_answers.py for what each check asserts and where its inputs come from. I ran no program and no check. Tool calls: 13 (Grep 1, Read 5, Bash 7).

**What the change does:**
- An answer is one JSON line: `rule_off`, `rule_on`, `close`, `take` or `skip`, with `by`, and optionally `packet`, `asked_at_sequence` and `why` (answers.py:31-82).
- It enters a session at the start of each step that is past warm-up and is not a vendor snapshot, at that message's `ts_recv`. It comes from `--answers` in the trial (TimedAnswers, gated by `not_before_tape_ns`) or in the paced run (FileAnswers).
- Each answer is written as a row of kind `answer`, with `applied` and its `reason`.
- `close` is recorded but never applied.
- `--decider-mailbox` asks a decider at each opening signal. It writes `question` and `answer` rows, and the order goes only on a `take`.
- The receipt gets `answers` counts and sha256 hashes.

**Findings**

1. **Greg's go.** `trial.py:255`/`303` and `run.py --answers` put tape through the engine and now hand order flow to an outside decider. Nothing in code checks for Greg's go. This is the same gap run 183 found.
2. **After-the-fact book.** In session.py, timers fire at :501 before `self.last = message` at :509, after the next record has been read. Speculation: if the reader applies a record to `feed.book` when it yields it, the book is one record ahead. The guard compares `book.last_sequence` (:740), and that is the same within one exchange event. Case: a timer-fired open at message k, where message k+1 has the same `sequence` and a different order id. The guard passes and `state.book` shows k+1. Not located for me: whether MboTape applies on yield, and whether a timer decision carries the last tick's `position`.
3. **Silent drops in answers.py.**
   - A last line with no newline when the run stops is never taken, and `waiting()` returns 0 (:187, :216). It leaves no record.
   - After one OSError (:170), every later answer goes unread and unrecorded.
   - Blank lines are skipped with no row (:193).
4. **Count.** session.py:566 adds to `answers_applied` before the write at :570. If that write raises, nothing takes the count back, so the receipt says applied for an answer that was not.
5. **Key clash.** session.py:52 turns non-string keys into strings, so `{1: a, "1": b}` keeps only one value and names nothing in `left_out`.
6. **Made-up market data in checks.** Every market input in test_answers.py is invented. Examples: the book with prices 10/20/30 and 40/50 (:470-490), the step messages (:567-570, :631-668), instrument `STAND` (:669-706), and quotes and prints with bid 30 and ask 40 (:737-779). None reads a real record at a named commit, and none has a `# change:` comment. Line 1 says "no market data".
7. **Gross only.** Speculation: session.py:961 gives the decider `venue.cash`. Comments elsewhere in the diff say the venue's cash comes from `MakerTakerFeeModel()`. Whether that cash is net of a fee is not located (paper_execution.py).
8. **crypto_ng.** There is no new import, but new code at session.py:829 and in `_lines_at` uses `crypto_ng.tick.NS`, which is outside `reads` and `line`.

No AWS. Trade day: `trade_day_bounds` is used throughout and I found no clock day.

**Beyond the ticket**
- `_gated` checks `liquidation_available`, but `record` checks it earlier and returns; the two agree.
- `answer_close` is accepted and ignored.
- The decider's wait can stretch the run's deadline without limit.
- Vendor snapshot rows are left out of quotes.jsonl.

## Open after this read
- **For the builder:**
  - answers.py:187/:216, :170, :193 (finding 3)
  - session.py:566-570 (4)
  - session.py:52 (5)
  - session.py:740 with :501/:509 (2, once the reader is located)
  - test_answers.py stand-in sections (6)
- **For the main session:**
  - a code gate for Greg's go (1)
  - locate MboTape's apply order and how timer opens get their `position` (2)
  - locate paper_execution.py `venue.cash` (7)
  - a ruling on the `NS` import (8)
- **What code cannot hold:** who wrote a trial's answers file, and with what knowledge (`not_before_tape_ns` does not stop an author who read the whole tape). A mailbox decider can read markets-data or the tape directly. The receipt's `causal_check_covers` says the causal check does not cover answers.

Files: /home/user/paper-trading-platform/paper_platform/{session,answers,trial,run,feed,test_answers}.py
