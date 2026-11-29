# Builder run 242 (Sonnet): ticket 14, the platform change: answers kept on record and the lock

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 242 (Sonnet): ticket 14, the platform change: answers kept on record and the lock

Working copy /home/user/wt/p238, branch wt-p238, started at 28d4dbb. All five points are pushed to ccr-90468471-cjaqem (the push needed no merge). The only check run was `pytest paper_platform/test_answers.py`. It read no tape and I ran no trial or session.

**Count of test_answers.py:** 45 passed before my first change, 64 passed after my last (1 PendingDeprecationWarning from starlette).

Each point has a new check that failed before the code change and passed after.

1. **Commit 9313f7f, answers kept on record** (answers.py; session.py receipt)
   - Checks: `test_a_blank_line_is_returned_marked_not_skipped`, `test_a_last_line_without_a_newline_is_counted_waiting_and_named_when_the_run_stops`, `test_every_answer_left_unread_after_a_read_error_is_counted_with_the_reason`, `test_the_receipt_says_what_the_source_left_behind`.
   - A blank line is handed over as `_malformed` ("line N is blank"), so the session journals it as an answer row with `applied` false.
   - `FileAnswers.waiting()` counts complete untaken lines plus a last line with no newline. `TimedAnswers.waiting()` adds its held answers.
   - New `left_behind()` on both sources goes into the receipt as `answers.left_behind`: bytes after the offset, complete lines not taken (null if unreadable), the unfinished last line with its reason, the read error, and held answers.
   - After a read error no row can be written per answer, so the receipt carries a count, or the byte count when the file cannot be read.
2. **db94e6f, applied count** (session.py `_take_answers`). Check: `test_the_applied_count_is_added_only_once_the_row_is_written`. The count is added after `self.write`. The decrement now fires only for an answer that was counted.
3. **7a0230c, key clash** (session.py `_plain`). Check: `test_two_keys_that_become_the_same_string_are_both_named_and_neither_is_kept`. Both keys are named in `left_out` as `stand[1]` and `stand['1']`, and neither value is kept.
4. **7abbc2e, crypto_ng.tick.NS** (session.py). Check: `test_session_takes_nothing_of_crypto_ng_but_reads_and_line`, which parses session.py and allows only `reads` and `line`. No platform file already defined a seconds constant, so session.py now has `NS_PER_SECOND = 1_000_000_000` and all 7 uses were replaced.
5. **dcbf7dd, the lock** (answers.py `read_go` and `GoRefused`; trial.py; run.py; session.py; README; BUILD_NOTES_ANSWERS.md)
   - `--go <file>` sits in trial.py and run.py, checked before the plan, answers, mailbox, data, phone page, tape or feed are touched. Every mode of run.py reads a tape or feed, so none is exempt.
   - A missing or unreadable go gives a sentence saying a go from Greg is needed. Each difference in `allows` is named.
   - `Session(go=...)` writes `go_id`, sha256 and the file path into `start.json` and the receipt.
   - Checks: missing, unreadable or incomplete go; a matching go is read with its id and hash; one parametrized check per field of `allows` (program, trade_day, each stretch key, an extra stretch key, a missing stretch); answers not allowed; every difference named; and both `trial.main` and `run.main` refusing, with the data folder deliberately absent.
   - README has the three lines on what a go file is.

**Choices you may want to overrule**
- `allows.answers` is a permission, not an equality.
- run.py's stretch holds market, start_after_minutes, stop_after_minutes and a source (stored tape, capture, or replay of a stored capture). The trial's holds market, from_minute and minutes.

**What code cannot hold for the lock**
- That Greg gave the go. Any file with the right fields passes, and only the main session's honesty ties it to his word.
- That a go written for a stretch is used only for that stretch's tape. Code checks the arguments and not the bytes read.
- Anything that bypasses these two entries: calling `Session` directly (Session itself still takes no go), `run_live.py`, `record_mbo.py`, or the unit checks of the rest of the platform.

**Open**
- `Session` and the other entries (`run_live.py`, `record_mbo.py`) take no go. They were not named.
- `paper_platform/inputs.py` still imports `LEAN_NS` and `LINE_NS` from `crypto_ng.tick`, against Greg's "reads and line only". It is not in my file list.
- Not checked, because it needs a Session on tape: that the `go` entry shows up in a real `start.json` and receipt.
- Findings 2, 6 and 7 are untouched, as listed.

**Tool calls:** 27 (Bash 25, Read 0, Grep 0, Glob 0, Edit 0, Write 0, plus this hand-back).
