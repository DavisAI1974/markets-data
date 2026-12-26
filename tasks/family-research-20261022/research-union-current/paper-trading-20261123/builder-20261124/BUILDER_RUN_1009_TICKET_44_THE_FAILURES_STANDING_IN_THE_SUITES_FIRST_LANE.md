# Builder run 1009 (Sonnet), ticket 44: the failures standing in the suite's first lane, and the reviewers' points

Its plan and brief: `run-plans/run-1009.json`, `run-plans/briefs-s41-20261225/run-1009.md`. Working copy `/home/user/wt/b1009`, branch `b1009suite`, tip `576e4d1` (nine local commits, nothing pushed). Its summary of checks: `builder-20261124/run-1009-files/final-summary.txt`. The hand-back, word for word:

# Builder run 1009 (Sonnet): ticket 44, the failures standing in the suite's first lane

**Six of the page's seven failures now pass (1, 3, 4, 5, 6, 7). Failure 2 (known-at entries) still fails and is another run's.**

Nine local commits are on `b1009suite` in `/home/user/wt/b1009`, tip `576e4d1`, tree clean, nothing pushed.

**Whole files on the tip:** 38 run. 35 exit 0 and 3 exit 1:
- `test_live_platform`, 1 failed, 8 passed: `calc-research_together-found-on: no entry names this layer`. This is failure 2.
- `test_auditor_called`, 2 failed, 37 passed: the known report headings of runs 486 and 293.
- `test_stage7f_rule_versions`, 1 failed, 3 passed: **new, not on the page.** See "For you or Greg", item 1.

## Failure by failure
| # | State | Commit | Root |
|---|---|---|---|
| 1 session text | passes | `997f9cc` | The check was too wide: the run id stands in four claims' quoted words. |
| 2 known-at | **still fails** | none | Not mine. |
| 3 plan 486 | passes | `872983c` | Held on Greg's word. |
| 4 trigger | passes | `6e03b10` | The program was behind the no-token-budget rule. |
| 5 Codex ref | passes, nothing changed | none | The fetched ref was all it needed. |
| 6 run 993's plan | passes | `53c1a82` | Both sides were wrong. |
| 7 transcript 1000 | passes | `a5d4820` | The check read a file that grows. |

- **1:** only each claim's own words are taken out of the text. Its marks, id, file, speaker and date are still searched, which is stricter than removing the whole line. Both word assertions stay.
- **3:** all eight commits are named, with the keys each added and changed. No `max_*` differs at any of them, and a ninth commit fails the check.
- **4:** `context_tokens` is gone from `build_task` and `trigger`. A new check, run for each of the four kinds, holds every claim reached in the posted task. Two checks keep the trigger from posting: `test_switch_on_refuses_before_anything_is_built_and_writes_nothing` and `test_the_switch_is_off_by_default_and_never_read_from_the_environment`. Their assertions are unchanged. Nothing was posted.
- **6:** reading each run's newest line is right for a corrected start, so the check was wrong to read every line. The program was wrong to begin a session at its first run's start. It now begins at the earlier of that and the session's first commit that added a run plan. Run 993's plan is held before and after the correcting lines.
- **7:** each transcript is read at a named commit, and the live file must still start at the same stamp.

## Reviewer points
- **1006:**
  - `576e4d1`: `not_reached == kept_in_the_one_file`, and the session-line check first asserts that its commit has a line.
  - I assumed builder 1008 keeps the name `kept_in_the_one_file`; its `context.py` still had it at `b812754`. A throwaway probe with one claim marked passed. The probe was not committed.
  - `8c0308d`: a missing commit keeps its wording. A file that cannot be read at a held commit now says so, with a new check on the real `f9c4212ab7` case.
- **1005:** `fdc939a`. `append` no longer carries the "brief names no run" note where the brief names the run, and writes `start_taken_from`, on later-start lines too.
  - Dry run on a scratch copy of the record, for runs 993, 995 and 1000: `correct-start` adds nothing, `missing` says they lack nothing, and the graph loader takes them. The real record's sha256 was unchanged.
  - A second load on that scratch graph still reported 8 revised. I did not examine why.
- **Not on the list, `b01095f`:** `test_run_record.py` had 2 failures of the same kind as failure 7, because run 1000 was sent on. The six carried runs' wall clocks are now held at named commits.

## For you or Greg
1. **`test_stage7f_rule_versions`** names three platform rule-file commits (`1757145`, `95400eb`, `23eb515`). The platform at `43bd591` holds a fourth, `ff20103` (sandbox counts taken out on Greg's word). The platform checkout moved to `43bd591` at 17:22:01 UTC, by its reflog. The suite had passed this file. I did not change it.
2. **The session-start rule in point 6 is my choice; please confirm it.** It also turns the plans of runs 157 to 161 from "outside the agent runs" into the main session's own, and I changed the check's comment that said they stay outside. A commit made before a session's first plan stays outside (`1189bc3a` is held that way).
3. **Commit trailer:** I used the common head's `Claude Fable 5.2` line. The harness's own reminder names `Claude Sonnet 5.6`. Nothing is pushed, so it can be changed.
4. **Order:** the commits are not in the brief's order (1, 3, 7, reviewer 1005, 4, then 6 and 5), because point 6's check was still running.
5. **Diff before writing:** the builder's agent file asks for it; the standing brief says the brief is the go, and I followed that.

## Runs that did not complete
- **My authorship checks:** I stopped my own run once, because my new code in the check read git history for every session on every call. I fixed it by reading once; the six selected checks then passed, and later the whole file (32 passed).
- **The last group:** the two-hour background limit stopped it, after much waiting on the heavy lock. `test_verify` was partway through; rerun whole, 52 passed. The six files not yet started were then run.
- **Full disk, 18:23 to 18:25 UTC:** no output of mine shows a disk or write error, so nothing was rerun for it.

## Checks on the tip
Outputs are `/home/user/out/b1009/final-<file>.txt`, and `final-summary.txt` there has each file's last line, peak and EXIT.

| File | Last line | EXIT | Peak MB |
|---|---|---|---|
| `test_ingest_decisions` | 24 passed | 0 | 2,788 |
| `test_ingest_artifacts` | 32 passed | 0 | 1,291 |
| `test_run_plan` | 47 passed | 0 | 266 |
| `test_run_record` | 72 passed, 15 skipped (live transcripts absent) | 0 | 152 |
| `test_stage8_trigger` | 15 passed | 0 | 938 |
| `test_no_figure_cuts_a_message_in_the_graph_tools` | 3 passed | 0 | 46 |
| `test_live_platform` | 1 failed, 8 passed | 1 | 3,923 |
| `test_research_cases` | 23 passed, 7 skipped (L1 layers absent) | 0 | 1,233 |

## Read in part
- Standing brief: lines 1 to 48 and the last section. Ticket page: from line 80.
- Both review reports: whole.
- Suite and reviewer 1006 outputs, and my own check outputs: filtered lines only, often cut to a width.

## Against the plan
| Limit | Plan | Reached |
|---|---|---|
| Tool calls | 250 | 95 at my last count (Bash 83, Read 12), hand-back apart |
| Model calls | 250 | 83 at that count |
| Tokens | 4,000,000 | **16,994,927 by my transcript's sum, cache reads included: passed by about 13 million.** I cannot read the harness's total. |
| Wall clock | 14,400 s | about 12,200 s (17:20:06 to 20:42 UTC), much of it waiting on checks |
| Sub-agents, graph writes | 0 | 0 |

Nothing was written into `markets-data`, the platform or the real graph, and nothing of trade day 2023-10-18 was opened. The harness's working-directory notices named other folders during the run; my edits and commits were only in `/home/user/wt/b1009`.


## Hand-back 2 (after the second message: reviewer 1021's points H-1 to H-4 committed `c263ce7`, `9dbddf1`, `38a4431`, `b157f32`; one other check red on the tip)

# Builder run 1009, second message (ticket 44): reviewer 1021's points H-1 to H-4

**H-1 to H-4 are all built, and their own checks are green. One other check is red on the final tip: `test_ingest_artifacts`, 1 failed and 32 passed.** It comes from my own first hand-back now standing in the run record, not from these four commits.

Four commits are on `b1009suite` in `/home/user/wt/b1009`, tip `b157f32`, tree clean, nothing pushed, fetched or pulled.

| Point | Commit | Red before | Green after |
|---|---|---|---|
| H-1: live transcripts begin with the bytes at their named commit | `c263ce7` | none: it only adds an assertion | 12 selected, passed |
| H-2: `read_snapshot` resolves HEAD once | `9dbddf1` | `KeyError` on a plan committed between the two log reads | 1 passed |
| H-3: a standing line is not given again | `38a4431` | the second load revised 8 | 2 passed |
| H-4: the fourth rule-file commit | `b157f32` | this file's 1 failure in my earlier run | 4 passed |

- **H-3:** the check is the new file `tests/agent_program/test_ingest_agent_runs.py`, on the record and graph of markets-data `b84ee018`, copied to scratch. A second load writes 0, and run 244 keeps the revisions it had. Nothing was written to or deleted from the real graph, so whether run 244's repeats stay is still Greg's.
- **H-3, two rules I added so the newest revision stays the newest line:**
  - From the first line of a run that is not found, that line and every later one are given.
  - Where all stand but the newest revision is an earlier line of this record, the newest line is given. An older record takes nothing back; the second check holds this.
- **H-4:** read from the platform at `43bd591`: `1757145` 30, `95400eb` 2, `23eb515` 17, `ff20103` 1. `CL16.json` is untouched.

## The red check, not fixed
`test_platform_rule_files_were_made_outside_the_agent_runs`: `CL16.json` reads `run:1009` where it should read "made outside the agent runs".

- **Where it comes from:** record line 1645 (markets-data `e17817eb`, 20:43:04 UTC) is run 1009's outcome text. It says the platform "holds a fourth rule-file commit ff20103". The file had passed before that line was added.
- **Cause, in the program:** `_claimed_tokens` in `ingest_artifacts.py` counts a commit as the builder's own if "platform" or "markets" stands anywhere earlier in the same sentence, not only just before it. A real load now would credit run 1009 with `CL16.json`.
- **Possible fix, for a later point:** require the repository word directly before the commit, or before a comma-separated list such as "Markets 06ced22, 890c18e". I did not change it, as it is outside the four points.

## Whole files on `b157f32`, each once
16 files: 15 exit 0 and 1 exit 1. Outputs are `/home/user/out/b1009/final2-*` and `final3-*`; none shows a disk error.

| File | Last line | EXIT | Peak MB |
|---|---|---|---|
| `test_run_plan` | 47 passed | 0 | 271 |
| `test_run_record` | 72 passed, 15 skipped | 0 | 151 |
| `test_ingest_artifacts` | **1 failed, 32 passed** | 1 | 1,298 |
| `test_ingest_agent_runs` | 2 passed | 0 | 788 |
| `test_stage7f_rule_versions` | 4 passed | 0 | 146 |
| `test_stage8_trigger` | 15 passed | 0 | 964 |

The other ten also name the loader, and all exit 0:

| File | Last line | Peak MB |
|---|---|---|
| `test_ingest_agent_runs_ends_clean` | 1 passed | 608 |
| `test_manual_reading_steps` | 5 passed | 36 |
| `test_stage4a_graph_store` | 15 passed | 1,128 |
| `test_stage4b_extract` | 14 passed | 81 |
| `test_stage4b_resolve` | 4 passed, 1 skipped | 588 |
| `test_stage4c_grounding` | 11 passed | 527 |
| `test_read_driver` | 8 passed | 1,071 |
| `test_stage3_proposer` | 23 passed | 935 |
| `test_stage5a_context` | 19 passed | 1,002 |
| `test_stage6_swarm` | 19 passed, 3 skipped | 1,475 |

`test_closing_pieces_register_claims` also names it: 5 passed, peak 659, under both locks. That makes 17 files with it, 16 exit 0 and 1 exit 1.

## Against the plan, both passes together
| Limit | Plan | Reached |
|---|---|---|
| Tool calls | 250 | 125 before this hand-back (Bash 109, Read 14, Write 1, first hand-back 1) |
| Model calls | 250 | 111 |
| Tokens | 4,000,000 | **25,910,245 by my transcript's sum, cache reads included: passed by about 21.9 million.** I cannot read the harness's total. |
| Wall clock | 14,400 s | **passed:** about 28,200 s from 17:20:06 to 01:10 UTC, including the wait between the two messages |
| Sub-agents, graph writes | 0 | 0 |

The count of 17 above is the right one; the "16 files" line leaves out the closing-pieces file. Nothing of trade day 2023-10-18 was opened and no AWS tool was used.