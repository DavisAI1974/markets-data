Kept word for word by the main session from builder run 1113's hand-back (fifty-first session, 2026-12-29 UTC); the report begins on the next line.

# Builder run 1113

My context was not compacted.

**Result.** The 250 members are built and committed as `a186b1e9dc2ade487dc746f0444c3517cd7c345e` on `claude/vigilant-fermat-km9xtf`, not pushed, not read by a reviewer. Every step ended green on its first run on trade days 2023-10-03 and 2023-10-17. Both compares show 0 differences and nothing NOT MADE in any of the three layers.

## Built, file by file
- `root_real_time/members.py`: five family templates over `root.swing_fitting.FORMS`, made by one helper, `_of_the_forms`. The five members made before now come from that same loop. `OF_THE_FORMS` is the constant holding the 250 names (255 minus those in `TEN`). Values are kept inside only for the `TEN` members, as before. A word is the sign of the count's numerator.
- `root_real_time/door.py`: `MEMBERS = TEN + WIDE + OF_THE_FORMS` (317), and the line's row is made from it.
- `tools/decider/real_time_feed.py`: `LINE_COLUMNS` takes `MEMBERS`. The ten names that were typed there are gone, so those ten `m__` columns now come out in a different order; the compare reads by name.
- `tools/decider/real_time_compare.py`: unchanged. It takes its columns from the feed.
- `tests/root_real_time/test_widening_3b.py`: new, 4 tests.
- `test_slices_1_2.py`, `test_slices_3_4.py`: one assertion each widened (below).

## The five families
Each is a sign word of the count ("above zero", "zero", "below zero") or "empty". On the other table's rows it holds "not on this table".

| family `m__..._<form>` | stored statement | rows with its own word | columns |
|---|---|---|---|
| `flips_buying_less_selling` | `root/swing_fitting.py:897`, laid by sign (`root/fitting_counts.py`) | calls (flips and not flips, both lines); empty before the line's first flip | 51 |
| `count_with_less_against` | `root/fitting_counts.py:255` | calls; empty before the first flip | 51 |
| `count_at_the_origin_with_less_against` | `root/fitting_counts.py:263-264` | calls; empty where no way out is read, or before the first flip | 50 |
| `origin_line20_flips_with_less_against` | `root/swing_fitting.py:966` | starts; empty before the first flip | 48 |
| `origin_line60_flips_with_less_against` | `root/swing_fitting.py:966` | starts; empty before the first flip | 50 |

The columns add to 250, and the new test holds the set equal to `w3b_of_the_count`.

## Checks
- The script is `/home/user/out/r1113/run-checks.sh`; its step log is `/home/user/out/r1113/outputs/run_all.txt`.
- The two chains ran side by side, 09:33Z to 10:13:59Z. Each output is `/home/user/out/r1113/outputs/<step>-<N>.txt` with its own `EXIT=0` and end time.
- Figures are seconds / peak MB.

| step | result | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| `test_text` (once) | 4 passed | 0.6 / 64 | |
| `facts-run` | ran whole | 189.5 / **4,200** | 170.1 / 3,940 |
| `compare-run` | 0 differences | 15.8 / 2,217 | 14.1 / 2,079 |
| `not-made` | nothing not made | 0 / 14 | 0 / 13 |
| `test_widening_1` | 4 passed | 111.7 / 5,264 | 90.0 / 4,945 |
| `test_widening_2` | 2 passed | 89.6 / 1,897 | 76.7 / 1,872 |
| `test_widening_3a` | 4 passed | 101.3 / 4,445 | 80.1 / 4,175 |
| `test_widening_3b` | 4 passed | 119.3 / 4,246 | 94.5 / 3,977 |
| `test_slices_1_2` | 9 passed | 111.5 / 4,381 | 86.5 / 3,998 |
| `test_slices_3_4` | 6 passed | 123.8 / 4,518 | 96.4 / 4,246 |
| `test_slice_5` | 3 passed | 133.3 / 4,643 | 87.9 / 4,353 |
| `test_real_time_feed` | 10 passed | 794.1 / **5,642** | 714.1 / 5,137 |
| `test_real_time_cut_tape` | 5 passed | 642.9 / 3,797 | 677.2 / 3,571 |

**Memory has roughly doubled, which matters for your next runs.**
- A whole-day `facts-only` run now reaches 4,200 MB (2,050 before). That is over the 4,000 MB two-lock line, so this applies to the held-out day's run.
- Two chains at their heaviest now come to about 10,800 MB of 16,087 (the head says 9,600). The brief's "everything else under 2,500 MB" no longer holds.

**`test_widening_3b`**

| | 2023-10-03 | 2023-10-17 |
|---|---|---|
| rows of `stack-lines` (starts / calls) | 30,659 (23,501 / 7,158) | 28,593 (22,180 / 6,413) |
| values compared in the 250 | 7,664,750 | 7,148,250 |
| differences | 0 | 0 |
| `m__` columns stored and made, on every row | 317 | 317 |
| prefix check, six cut rows | 0 differences | 0 differences |

**Compare** (rows / values, 0 differences in every section)

| section | 2023-10-03 | 2023-10-17 |
|---|---|---|
| `stack-calls` | 7,158 / 458,112 | 6,413 / 410,432 |
| `stack-lines` | 30,659 / 10,362,742 | 28,593 / 9,664,434 |
| `stack-closes` | 273,065 / 1,365,325 | 253,846 / 1,269,230 |
| reads line20 | 78,454 / 627,632 | 61,425 / 491,400 |
| reads line60 | 78,446 / 627,568 | 61,421 / 491,368 |
| values at ticks, each line | 878,671 | 845,246 |
| humps | 7,158 / 35,790 | 6,413 / 32,065 |
| starts | 23,501 / 446,236 | 22,180 / 421,071 |
| fitting calls | 7,158 / 180,008 | 6,413 / 161,262 |

- **NOT MADE:** `stack-calls` 0 columns, `stack-lines` 0 columns, `stack-closes` 0 ways, on both days.
- **Feed check 20:** 0 differences and 0 columns not made in each layer, on both days.
- **Feed check's deliberate differences** (trades left out, so differences are expected):
  - 2023-10-03: 37 trades left out, 245,411 differences (155,126 on the joined tip).
  - 2023-10-17: 9 trades, 213,236 differences (126,174 before).
- **Cut tape:** five cuts a day, 0 differences in the rows held.
- **Values that cannot be known at their tick:** none.

## Changed assertions of old checks (removed lines)
- `test_slices_1_2.py`: `assert len(members) == 10 + len(WIDE) and {f"m__{m}" for m in WIDE} <= members and set(line) == set(columns) | later | members`. It is now the same with `WIDE + OF_THE_FORMS`.
- `test_slices_3_4.py`: `assert set(line) == set(LINE_COLUMNS) | {f"m__{m}" for m in WIDE}      # the wider members: test_widening_3a.py`. It now uses `WIDE + OF_THE_FORMS`.
- `test_slices_3_4.py` check 12 still prints a "not made" count taken from its own list. It is a print, not an assertion, and I left it.

## Never exercised
- **The new code:** the branches for a line with no call yet, a count not there, and a call with no way out read were not counted separately. The new check holds the resulting words to the stored ones on every row.
- **Not run:** `with-the-trader` mode, so the trader has not been run over the wider rows.
- **Older gaps:** I did not re-read the joined code branch by branch. Run 1111's never-exercised list is the last statement on it.

## Cut or partial reads
- **First command:** its result was "Output too large" (brief and head together). I then read each of the two files whole.
- **Feed check outputs:** lines 47 and 51 (about 4,170 characters) and 50 (about 670) were cut at 420. The rest of them is unread.
- **Other check outputs:**
  - For `test_widening_1`, `_2`, `_3a`, the slices, `facts-run` and `compare-run` I read only the passed, PEAK and EXIT lines.
  - For the feed checks I read only the lines matching "(20)", "differences" or "unmatched", plus those.
  - `test_widening_3b`, the cut tape and `not-made` outputs were read whole.
- **Stored programs:** read by search hits and line ranges only.
  - `swing_fitting.py`: 670-708, 890-900, 952-972.
  - `fitting_counts.py`: 150-162, 247-317.
  - `stack_layers.py`: 95-190.
  - `fitting_walk.py`: 200-224.
- **Other sources, in part:** `real_time_feed.py`, `real_time_compare.py`, `test_text.py`, `test_slices_1_2.py`, `test_slices_3_4.py`, `test_real_time_feed.py`.

## Departures
- The diff was not shown before writing; it is below.
- My first command lacked `export GIT_OPTIONAL_LOCKS=0`.
- I searched with `grep` and read some files whole, as the brief asked.
- `test_text` ran under `heavy-20231003.lock`.

Nothing else in the brief or plan was found wrong, apart from the memory figures above.

## Commit and diff
```
a186b1e PROPOSED, NOT YET READ BY THE REVIEWER: the real-time ROOT widening, its last part: the 250 members made from the forms of the count [skip ci]
 root_real_time/door.py                   |   5 +-
 root_real_time/members.py                |  51 +++++++---
 tests/root_real_time/test_slices_1_2.py  |   4 +-
 tests/root_real_time/test_slices_3_4.py  |   3 +-
 tests/root_real_time/test_widening_3b.py | 162 +++++++++++++++++++++++++++++++
 tools/decider/real_time_feed.py          |  11 +--
 6 files changed, 207 insertions(+), 29 deletions(-)
```
- The full diff of the package and the two programs against `4384208` (154 lines) is `/home/user/out/r1113/outputs/diff-package-and-programs.diff`. Its core is:
```python
# members.py
CALL_OWN = "flips_buying_less_selling_{}"; CALL_TURNED = "count_with_less_against_{}"
CALL_AT_ORIGIN = "count_at_the_origin_with_less_against_{}"
COUNTS_OF_STARTS = tuple(AGAINST.format(line, form) for line in TURN_LINES for form in FORMS)
COUNTS_OF_CALLS = tuple(family.format(form) for family in (CALL_OWN, CALL_TURNED, CALL_AT_ORIGIN) for form in FORMS)
OF_THE_FORMS = tuple(m for m in COUNTS_OF_STARTS + COUNTS_OF_CALLS if m not in TEN)

def _of_the_forms(words, values, family, counts, turn):
    for form in FORMS:
        name = family.format(form)
        words[name] = _sign(None if counts is None else turn * counts[form].numerator)
        if name in TEN:
            values[name] = None if counts is None else turn * counts[form]
# of_a_start
    for line in TURN_LINES:
        last = calls.last(line)
        _of_the_forms(words, values, AGAINST.format(line, "{}"), None if last is None else last["counts"], sd)
    words.update(dict.fromkeys(COUNTS_OF_CALLS, NOT_HERE))
# of_a_call
    _of_the_forms(words, values, CALL_OWN, call["counts"], 1)
    _of_the_forms(words, values, CALL_TURNED, call["counts"], sd)
    _of_the_forms(words, values, CALL_AT_ORIGIN, last["counts"] if read else None, sd)
    words.update(dict.fromkeys(STARTS_ONLY + COUNTS_OF_STARTS, NOT_HERE))
# door.py
MEMBERS = TEN + WIDE + OF_THE_FORMS
        row.update({f"m__{name}": words[name] for name in MEMBERS})
# real_time_feed.py
                *(f"m__{m}" for m in MEMBERS))
```
- `tools/decider/stack_trader.py` is still `59adbf49...0062`. `root/`, `crypto_ng/` and `tests/root/` are unchanged.
- The scratch folder is deleted. The outputs, `run-checks.sh`, `names_check.py` and `edit.py` are left under `/home/user/out/r1113/`.

**Tool count:** 39, counted from my calls: 6 Read, 32 Bash and this hand-back.
