# Reviewer run 1006 (Opus): ticket 44, the read of builder 1004's five commits and of the known-at entries it proposes

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 1006 (Opus): ticket 44, the read of builder 1004's five commits (`cb414ee..34b3363`)

**MAY THE FIVE COMMITS BE BROUGHT ONTO THE SESSION BRANCH AS THEY STAND: YES.** None of them makes a check assert less on this machine, and the program changes swallow no refusal. The known-at proposal is separate: it must NOT be placed as proposed (heading 5).

**TWO FAILURES AT `34b3363` THAT THE HAND-BACK DOES NOT NAME.** Both come from markets-data records changed after the builder's runs, not from the five commits. They will be red on the session branch too.

1. **`test_ingest_artifacts.py::test_the_main_sessions_commits_and_those_outside_the_runs_hold_against_git`**, line 263, on `run-plans/run-0993.json`: `'main' == 'outside'`.
   - This is the check the hand-back calls mended, but the cause is a different one: markets-data `f5c89c62` (16:07:37, the 265 correcting lines).
   - `ingest_artifacts.run_lines` (line 95) takes each run's newest line, so this session's start moved from 12:13:37 to 12:25:59.9.
   - Plan 0993 was committed at 12:25:50 (`b6c6b380`), so it now falls before the session.
   - The check's `_expected_basis` (line 209) reads every line, the superseded starts included, and still says `main`.
   - I computed it at `d7212362`, `f5c89c62` and HEAD. Exactly one artifact moved, this one.
   - A real `ingest_artifacts` run now would record that plan as "made outside the agent runs", though its commit carries this session's line.
2. **`test_run_plan.py::test_checks_reading_of_a_transcript_starts_at_the_runs_own_first_message[1000-338808]`**, line 740: 12,130,847 against 338,808 ms.
   - `b38b5717` (16:28:47, while the file was running) replaced `transcripts/run-1000.jsonl.gz` with the longer one. At `9cc00ac2` it reads 338.808 s.
   - The check came with `131c2fb` (builder 1003). It reads a live file that grows whenever a run is sent on, so any of its six runs can break the same way.

## 1. No check asserts less
Every changed check, read from the diff:

| Check | Holds at least what it held? |
|---|---|
| ingest_artifacts, "within its budget" to `..._holds_every_claim_and_the_whole_block_at_any_budget` | Yes: the whole block, every claim's own words, one place, one part, same text at four budgets |
| ingest_artifacts, "block counted in the room" to `test_the_block_takes_no_room_from_the_claims` | Yes: byte equality of text and parts, where it was one list |
| ingest_artifacts, Codex branch | Yes, same equality; the added assertion only names the missing ref |
| ingest_artifacts, new session-line check | New. If HEAD's message has no session line it cannot tell old code from new |
| ingest_decisions, ANOTHER run | Yes, assertions unchanged; the patch now fixes `code_stamp` |
| known_at set-up | Yes, no assertion changed; an unknown file kind raises. For `.json.gz` it sees top-level keys only |
| run_plan, every plan | Yes for all but 477, which has its own check; it now names all that fail |
| run_plan, 477 | Exact, see 4. **One `pytest.skip` added**, for a missing commit. On such a checkout 477 is held by nothing, as 403 already is |
| run_plan, check 96 | Yes, see 4 |
| short_page | Assertions unchanged, set-up only |
| stage3_proposer | Yes, only the claim id changed; "revise" with a reason is still required |
| stage4b_extract | More: left-out reads must equal those git says are lacking. The bound of one stays |
| stage4b_resolve | **One `except` added** where the load was bare. It passes over only an absent commit, proven by git. It has no upper bound of its own, but the later counts do that work: with 4 of 5 reads withheld the check fails |
| thrown_out | More: the bare `except Exception` is gone and `checked + passed` must equal all |

- **Assertions that cannot fail:** `not r["cut"]` and `not r["folded"]`. `context.build` returns both as constant empty lists. The assertions beside them do the work.
- **The two replaced budget checks.** I broke `context.py` in memory, on the graph at `a0609d36` (2,694 claims):

| What I broke | Holds-every-claim | Block-takes-no-room |
|---|---|---|
| One claim's line dropped, lists untouched | fails | passes |
| One claim dropped from text and lists | fails | fails |
| Claim words cut at 60 characters | fails | passes |
| Block cut to 5 lines | fails | fails |
| A budget put back | fails | fails |
| One claim marked as kept in the one research file | **fails, wrongly** | passes |

- **The last row matters later.** `build` puts marked claims in `not_reached` as well as `kept_in_the_one_file`, so `assert not r["not_reached"]` goes red once `research_home mark` runs on the real graph. No such mark is there today.

Script: `/home/user/out/r1006/mutate.py`.

## 2. The program changes
- **`sources.py`, `extract.py`:** the messages are word for word as before. A missing file at a held commit, an unusable id and an unknown repository all still raise and are not called "commit not held".
- **One wording is false, and it is older than these commits.**
  - `extract._prepare_piece` (lines 726-731) gives "which this checkout does not have" for ANY git failure there, including a file that did not exist yet at a commit git does hold.
  - Shown with `ALL_RESEARCH_IN_ONE_PLACE.md@f9c4212ab7`: `says_commit_not_held` is True and git holds the commit.
  - The new comment and docstring in `sources.py` (96-104) say this cannot happen. The three checks are safe because each also asks git.
- **`ingest_artifacts.info()`:** right. Old and new code read at the same `data_rev` (HEAD~1) over 181 commits differ in one session field only, the head the listed log lacks: `None` before, its session now. Nothing else differs.
- **Was the suite's failure the race the builder mended?**
  - I did not reproduce it. The code leaves no other way that I found.
  - The suite's failing item was the working-branch head, tagged "outside". The session already had run lines from 12:33 and no later session followed it, so `authorship` gives "outside" only if the session field is empty. In the old code that means the commit was not in the listed log.
  - By summing the lane's seconds, the file ran from about 13:07:30 to 13:12:05. Three commits landed in that time (`f03f34a5`, `d7eee51d`, `9cc00ac2`).

## 3. The checks run at the tip
All at `34b3363`; outputs are `/home/user/out/r1006/<file>.txt`.

| File | Last line | EXIT | Peak MB | Failures |
|---|---|---|---|---|
| test_ingest_artifacts | 2 failed, 29 passed in 884.89s | 1 | 1,295 | Codex ref (named); **run-0993 (NOT named)** |
| test_ingest_decisions (lock) | 1 failed, 23 passed in 184.70s | 1 | 2,787 | session-text guard (named) |
| test_known_at | 4 failed, 5 passed in 22.03s | 1 | 224 | the four missing-entry checks (named) |
| test_run_plan | 2 failed, 44 passed in 1226.77s | 1 | 270 | 486 (named); **transcript 1000 (NOT named)** |
| test_stage3_proposer | 23 passed in 199.58s | 0 | 886 | none |
| test_stage4b_extract | 13 passed in 36.79s | 0 | 80 | none |
| test_stage4b_resolve | 4 passed, 1 skipped in 31.82s | 0 | 588 | none (the older skip) |
| test_thrown_out | 3 passed in 251.44s | 0 | 1,003 | none |
| test_short_page | 20 passed in 0.74s | 0 | 37 | none |
| test_no_figure_cuts... (lock) | 1 failed, 2 passed in 0.75s | 1 | 46 | `('run_record.py', 'users[1:]')`, as expected |

Pieces passed over, seen with `-s`: 1 of 42 reads (extract) and 1 of 5 (resolve). Both are run 23's `RUNNING_LIST` at platform `e077b2e462`.

## 4. Plans 477 and 486, check 96
- **477 is held exactly:** two commits, the change at 07:44:10, the run's one start at 07:55:08. Only the `task` wording and one `amended_before_the_run_started` key changed.
- **486: the telling is right but not whole.** The plan has eight commits, not four:
  - The add (`e987663f`).
  - Four changes BEFORE the start at 08:55:32: `0e4f0009`, `c2e37ba9`, `e6db4c83`, `ee692055`.
  - Three after: `88a30f2a`, `8b509b9e`, `b23ae8f6`. Each of these only adds one `amended_before_these_runs_started...` key; `task` and `tickets` changed only before the start.
  - No limit changed at any commit.
  - `ee692055` wrote over the earlier amendment text, so git alone holds that.
- **Check 96 is a real read:** the graph folder is taken from git at `9a224bdb^`. My own `git grep` gives 32 lines written by `run:0096` there and 0 at HEAD.

## 5. The known-at entries: not to be placed as proposed
**Coverage, by script** (`cover.py`, my own read of every layer file):
- 142, 141 and 251 layers without an entry; 19,899, 19,852 and 23,609 columns.
- Each column is named exactly once. No layer that has an entry is touched, and no proposed column is unreal. The builder's counts agree.

**Why the place matters:** `signal_packet.plane_catalog` does not leave out `afterwards/`; only the feed (`feed_rows.py`) does. A `tick` entry on a parquet layer there would put its rows into a decider's packet.

**Groups that would hand a decider something known only later:**
- **A. All six `research-layers*` layers** (3,472 columns placed at `tick_position_on_tape`, the tick BEFORE a start).
  - The row itself says a trade or move starts next.
  - 15 of the columns are labelled "not known at the tick before" (trade, side, onset).
  - 61 are labelled "later than the tick before it on the moves marked". In the data the read is later than that tick on 754, 945 and 754 moves (dipole) and 765, 952 and 756 (exhaustion).
  - Cause: `propose.py` line 147 looks for the word "before" in labels that say "not ... before" and "later than ... before".
  - Keyed at `onset_position_on_tape`, this does not arise.
- **B. `research-combine-pieces` (417 columns) and `research-combine-marks` (460)** read from `calc-research_columns.leg__`, `bid_run__`, `ask_run__`, `hump__` and `hump_between_ticks__`.
  - The existing table already calls these afterwards: how a move ENDED is written on the tick where it BEGAN.
  - 149 and 168 of them name an end or a next step outright.
  - They carry real values: `leg__given_back` is filled on 503 of 1,794 starts of trade day 2023-10-02.
- **C. Three more columns of `research-combine-marks`** hold words placed among the whole trade day's trades: "seconds the ticks to the mark took & tape trades from the start to the mark", and the two "amount & direction" columns. The proposal puts their parts afterwards and the joined columns beside.

**Would also break:**
- The three `research-layers-moves*` layers get two in-packet entries each, and `placing_entry` raises on that.
- A layer with any column left "not placed" still raises in `resolve`.

**Follows from its source:**
- `research-steps`: all 1,306 "beside" columns. 1,183 join layers whose existing entries place those same columns in the packet; the other 123 are `step_line` and `standing`. The writer proves its leakage rule.
- `research-cases*` keyed at the start tick. These are CSV files, which the packet does not read.
- The groups placed wholly afterwards.
- No column is proposed as known at its tick on a word of its own beyond the groups above.

**Waits on Greg's word:** `calc-rules_say` (114 columns) and `calc-research_together-found-on` (29).

**By script:** coverage, labels, data times, prefixes. **By eye:** the "beside" groups' labels and names, and the READ-FIRST files I name below.

## 6. The still-failing ones
- **Session-text guard.** It was written so that nothing of the run's after-the-fact lines or decisions reaches the session text. Asserting only that no Afterwards or Decision node id is named guards less: a line such as "run R0 holds N decisions" would pass. A form that keeps the strength: keep the two word assertions, take the claims' own lines out of the text, and require R0 in none of the rest.
- **Stage-8 trigger.** The 3,000 held two things: the posted task fits its stated size, and what was cut is named. The loop now rebuilds the same text six times, because `context.build` ignores the budget. Dropping the loop follows the build rule, but then nothing bounds what is handed to a paid model (73,554 tokens by the builder's measure). Whether a posted task is "the build" is Greg's. The checks on what is known afterwards, the switch and the eight figures do not depend on the budget and should stay.
- **Codex ref.** It guards that the node's head is the ref's tip. The new message still guards that and does not skip. It needs the ref fetched.

## 7. Anything else
- The passed-over lists are only printed, so `-q` hides them unless a check fails.
- I found no AWS dependency, no change to Frankie, no made-up market data and no execution assumption in the five commits.

## Points for the builder, by commit (none holds the merge)
1. **`a6fd4ef`**, `test_ingest_artifacts.py`: replace `not r["not_reached"]` by equality with `kept_in_the_one_file`, before `research_home mark` is run.
2. **`aa9b969`**: when 486 is brought right, hold all eight commits: four changes before the start, three after.
3. **`6edd637`**, `extract.py:726-731`: tell a missing file from a missing commit, or correct the `sources.py` comment and docstring.
4. **`34b3363`**: the new session-line check should first assert that the commit it reads carries a session line.
5. **Not of these commits:** `_expected_basis` and `run_lines` must read the same lines; the transcript check should read at a named commit.
6. **The proposal:** A, B and C, and the double entries.

**For the main session:** whether a session's plan committed seconds before its first run is the main session's own commit. The fix for point 5 turns on it.

## Read only in part
- `propose.py`'s output tables: by script, not every row by eye.
- `start-run/README.md`: its lines cut at 900 characters. `stack-start/README.md`: its first 30 of 68 lines. `uncovered-fires` READ-FIRST: 4 lines.
- `exhaustion-shapes/README.md`, `cases-20261225/README.md` and the L1 columns table: not opened, used through the builder's labels.
- `known_at.py`: one long line cut. `research_combine.py`, `research_cases.py`, `signal_packet.py`: the ranges needed.
- The standing brief: "Every agent", "A reviewer" and the last section.

## Against the plan
- Tool calls: Bash 40, Read 4, SubagentHandback 1 = 45 of 80. Model calls about 25 of 80. Sub-agents 0, graph writes 0.
- Wall clock about 25 minutes of 90. My token total I cannot read from here.
- `/home/user/wt/b1004` is clean; my test folders are removed. Nothing was written to markets-data, the platform or `planes.git`. Nothing of trade day 2023-10-18 was opened.
- Scripts in `/home/user/out/r1006/`: `one.sh`, `all.sh`, `cover.py`, `leak.py`, `leak2.py`, `l2.py`, `moves.py`, `mutate.py`, `spans.py`, `applied.py`.

