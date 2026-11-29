# Reviewer run 417 (Opus): tickets 40, 41, 05, the one read of the feeder

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 417 (Opus): tickets 40, 41, 05, the one read of the feeder

All code was read with git show 83e134c. The platform was read at /home/user/paper-trading-platform (de2d342). I did not run the check file and made no working copy.

**1. F1, the walk**
- feed_rows.py:137: the rows file itself never goes through `ka.split`. All 408 columns are handed whole, and nothing checks them against the known-at table.
- feed_rows.py:160-163: a layer of kind `tick` hands only `by_kind["tick"]`. Columns of any other in-packet kind are dropped without a name, because `kept_back` (line 156) lists only afterwards and out. Speculation: I did not read whether `split` can return mixed kinds for one layer.
- feed_rows.py:193: a fact row with an empty time is skipped silently. It is not counted and not named.
- feed_rows.py:233-236: `carried_in` goes on tick n==0. With the command's default `--warm-ns` of 60 s (line 545), that tick is a warm-up tick at about 18:29, not the first tick of the stretch. It is a count only, with no span. The plan's foot asks that the first question of the stretch say what it carries of 18:00 to 18:30.
- The `strict` and `end` placing (lines 201-209) follows the entry.
- Gate: `_stretch_rows` (72-95) opens the stored part and selects by received time. The gate's tape-order and exchange-time trade-day tests (tape.py:229-247) then run unchanged on the scratch copy.

**2. F2, the message**
- `entered_levels` is read in one place only, claude_rules.py:138 (`visible = m["entered_levels"].get(tag)`), not in 209-226. With {} every level has `known=False` and an empty cohort. So CL01 and CL02 (lines 209-226 need `cohort["known"]`) never arm. `cohort_hit` and `departures` are never set either.
- `filled_in_event` (feed_rows.py:326-330) re-derives root/book.py:142 and 154-155 in the feeder's own code: it reads the value before the add, adds on F, and resets on F_LAST. That is the same order as feed.py:64.
- book.py:145-147 says a fill leaves the order unchanged, so on the platform `new == old` for an F row. Line 313 builds `new` from `order_size_after`. They are equal only if the stored row keeps the size unchanged on an F row; that is not checked.
- `in_session=True` means engine.py:221-233 (the trade-day end) can never fire.
- `record_index=None` means every `reference` is (sha, None). It cannot be matched to the first trial's journal by reference.
- Warm-up of 60 s: `first_run` in unsided_print_rules.py:41 means the first run seen at about 18:29 differs from a replay from the file's start, so which CL16 run is held back as "first" differs. `fill_prices`, `trades`, `reload_seen` and `gone` (claude_rules.py:24-28) build up from the start in the first trial.

**3. F3 and F4**
- `wall_ns` (lines 427-430) times only `make` plus `Engine.tick`. Reading, joining, `question_bytes` and building the record are outside it, so "kept up" leaves them out.
- A tick record holds no afterwards field. `gap_ns` is written after the tick and is not handed on.
- Refusal (556-557): `--warm-ns` has no bound without a go file. For example, `--first 1 --warm-ns 1800000000000` puts 18:00 to 18:30 through the Engine.
- Any existing file is taken as a go file (552-555).
- `--pace tape` (474-480) waits on stretch ticks only, measured from the first stretch tick.

**4. The count**
- The trial's "messages" is `session.cursor + 1` (trial.py:376). The cursor goes up on every message the feed delivers, vendor snapshot and out-of-session included (feed.py:96, 108). So 9,699 counts from the file's start, including the book's seating.
- 2,271 is the gate's count of eligible rows with received time in the stretch (line 122). That is the stretch's own count. I did not measure it.

**5. The checks**
- Rows come from planes.git at 360fdaa. A missing commit skips (test:31-32).
- The pacing check's "clock" is an integer counter moved only by `sleep`, not market data.
- test:251 reads /home/user/out/trial30-kept/events.jsonl, which is not at a commit.
- PLATFORM (183) is at no named commit.
- test:304 checks only calc-research_columns.
- `filled_in_event` and `entered_levels` are never compared with the platform's values.

**Open after this read**
- Builder: feed_rows.py:137, 160-163, 193, 233-236, 313, 427-430, 545/556; test_feed_rows.py:183, 251, 304.
- Main session: the 60 s warm-up against a replay from the file's start; whether the gap from CL01 and CL02 not arming is written down before a go.
- Greg: whether a stretch with CL01 and CL02 unable to arm is the test he wants.
- Code cannot hold: the stored rows have no column for `entered_levels`.

Tool calls: Read 7, Bash 4.
