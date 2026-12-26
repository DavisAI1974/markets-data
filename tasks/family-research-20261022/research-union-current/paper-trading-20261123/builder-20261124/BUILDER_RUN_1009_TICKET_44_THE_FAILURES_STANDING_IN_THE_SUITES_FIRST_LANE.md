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

## Hand-back 3 (after the third message: H-5 committed `7620efa`, and `b7117b7` for a check its H-3 had left red)

H-5 is done and the check on the platform's rule files is green on the real record. Tip `b7117b7` on `b1009suite` in `/home/user/wt/b1009`, tree clean, nothing pushed.

**One fault of mine first:** my H-3 commit (`38a4431`), which you have already taken, left a check red that I had not run in the second pass. It was `test_no_figure_cuts_a_message_in_the_graph_tools.py`: the `break` in `ingest_agent_runs._not_standing` was not in its named list. `b7117b7` adds that one line with its reason (the search for an id's first line not yet standing; that line and every later one are given, so no data is cut). It adds an entry to the check's list and removes no assertion. Bring it in with H-5.

**Commits**
- `7620efa` (H-5): `_claimed_tokens` credits a commit only where `Markets`, `markets-data`, `paper-trading-platform` or `platform` stands directly before it or before its list. A list goes on over ",", "and", "then" and "to", each commit with or without a note in brackets. `CLAIM_WORDS` ("committed", "pushed") is gone. It also adds two checks to `test_ingest_artifacts.py`, one of which names every token that falls away, run by run (`FALLS_AWAY`, the old program at `b157f32` against the new one on record `fa6d6962`).
- `b7117b7`: the named `break` above.

**Effect on who made what:** of 909 listed artifacts and heads, 5 change, and I judge all 5 right.

| Artifact | Before | After |
|---|---|---|
| `paper_platform/rules/CL16.json` | run 1009 | outside the agent runs |
| platform working-branch head `43bd591` | not settled (runs 1009 and 1013) | outside |
| `run-plans/run-0190.json`, `0191.json`, `0192.json` (commit `a3b0687`) | run 192 | main session (the commit is older than the run) |

**What falls away** (old rule 188 run-and-token credits, new rule 112, so 76 gone)
- 7 of the 76 are still credited by the line's own fields.
- 24 are not commits (dates such as `20261124`, branch ids, a paper run id).
- 45 are commits that no field holds. None of them other than the 5 cases above is a listed artifact or head today.

**Please look at this.** 25 of the 45 read to me as the run's own work. The rule you gave drops them because the repository word is not directly before them. If any of them is later listed as an artifact, it will read "made outside the agent runs". I kept your rule because I could judge each one.

| Run (record line) | Commits | Why it falls away |
|---|---|---|
| 77 (L80) | `9637393` | "Committed before the stop: …", no repository word |
| 80 (L92) | `53d46c9` | "Markets a5b0242, the manual commit, …", other words break the list |
| 114 (L256) | `ef55c31` | "(…; ef55c31 on the way)", inside the note |
| 194 (L243) | `f9b1920` | listed behind "for points a to e together" |
| 212 (L273) | `3336512`, `6d8a1d9` | each given as "point N … (hash)" |
| 213 (L276) | `d2715be` | same form |
| 242 (L319) | `9313f7f`, `db94e6f`, `7a0230c`, `7abbc2e`, `dcbf7dd`, `dca205b` | "the platform's branch X (…)" |
| 287 (L457) | `23444fd` | "the fix … (23444fd)" |
| 294 (L433) | `fbe40a3` | "Markets tip fbe40a3" |
| 327 (L508) | `a20374e`, `c19f5b3`, `9e56eca`, `3947029`, `7484932`, `2e522b3`, `e2910a0` | "(a20374e)" and "points [1] to [7] (…)" |
| 491 (L1020) | `bdb2c55` | "; bdb2c55: context.py …" |
| 916 (L1082) | `1a96302` | "committed in its working copy on 1a96302" (the time is during the run) |
| 918 (L1034) | `11cb895` | "N12 (11cb895)" |

13 are merge commits, named as "merge X", "merged head X", "tip X" or "under merge X":

| Run (record line) | Commit |
|---|---|
| 128 (L165) | `cd9c7fd` |
| 130 (L177) | `74006f2` |
| 137 (L180) | `931b2b3` |
| 147 (L172) | `b12d8ef` |
| 194 (L243) | `8715471` |
| 195 (L242) | `0abcb7d` |
| 221 (L381) | `a6a4213` |
| 321 (L473) | `9ac0ea5` |
| 468 (L773) | `c5cab97` |
| 470 (L807) | `ce6deb7` |
| 491 (L1020) | `8920669` |
| 560 (L1019) | `6549e44` |
| 919 (L1541) | `d7fe0a7` |

7 are only mentioned, so they are rightly gone:

| Run (record line) | Commits | What they are |
|---|---|---|
| 192 (L228) | `557a3b0`, `a3b0687` | a range it checked |
| 213 (L276) | `4f0757c` | the base of a kept patch |
| 995 (L1632) | `2a84c8f` | the base of its branch |
| 1009 (L1645) | `43bd591`, `ff20103` | platform commits it reported on |
| 1013 (L1646) | `43bd591` | platform commit it reported on |

**Checks** (outputs in `/home/user/out/b1009/`)

| Check file | Ran on | Last line | EXIT | Peak MB |
|---|---|---|---|---|
| `test_ingest_artifacts.py`, whole | `7620efa` | 35 passed in 937.67s | 0 | 1,294 |
| `test_ingest_decisions.py`, whole, heavy lock | `7620efa` | 24 passed in 132.47s | 0 | 2,778 |
| `test_no_figure_cuts_a_message_in_the_graph_tools.py` | `7620efa` | 1 failed, 2 passed | 1 | 47 |
| same, after the named line | what became `b7117b7` | 3 passed in 0.68s | 0 | 47 |
| `test_no_ranking.py` | `b7117b7` | 4 passed in 6.05s | 0 | 500 |
| `test_no_sandbox_results.py` | `b7117b7` | 3 passed in 3.44s | 0 | 253 |

The one red run was its first failure, and it passed after one fix. `b7117b7` changes only that check file, so the two long results still stand for the tip. `7620efa` was committed after a selection of 8 checks in `test_ingest_artifacts.py` ended green in an earlier call; the whole file ran after the commit.

**Read only in part:** I read each dropped credit's sentence, cut to a short stretch around the commit, not the whole run lines.

**Count against plan:** about 142 tool calls of 250 and about 125 model calls of 250. Tokens, cache reads included, were about 29.4 million at 01:42 UTC, past the 4,000,000 plan. Wall clock is past 14,400 s (run started 17:20 on 2026-12-25; last read 01:43 on 2026-12-26). The commit trailer is the one the common head gives (`Claude Fable 5.2`).

## Hand-back 4 (after the fourth message: H-6 committed `5f5561e`: the 25 own-work credits and 7 merges kept by a named table)

H-6 is done: commit `5f5561e` on `b1009suite` in `/home/user/wt/b1009`, tree clean, nothing pushed. The whole `test_ingest_artifacts.py` on that tip gave `36 passed in 890.51s (0:14:50)`, EXIT 0, peak 1,296 MB.

**What is in it**
- `NAMED_CREDITS` in `tools/kgraph/ingest_artifacts.py` holds 32 credits: your 25 and 7 merges. Each entry has the run, commit, record line number, the words around the commit and why it is the run's own.
- `check_named_credits` runs at load. It refuses, naming the run, line and commit, when the numbered line no longer holds those words. The new check changes run 916's commit on a scratch copy and the load refuses.
- `FALLS_AWAY` now holds only the tokens that are not commits, the 7 mentions and the 6 merges below.

**Two limits of the refusal**
- A record that has not yet reached the line (an older data commit, a short copy) is not refused, and gives no credit from that entry.
- A later correcting line for the same run does not withdraw a credit, because the check reads the numbered line.

**The 13 merges** (committer time from `git log -1 --format=%cI`, 2026)

| Run | Merge | Merge time | Run start to end | Judgment |
|---|---|---|---|---|
| 128 | `cd9c7fd` | 11-24 14:23:24 | none in any line | out |
| 130 | `74006f2` | 11-24 14:49:46 | none in any line | out |
| 137 | `931b2b3` | 11-24 14:19:53 | none in any line | out |
| 147 | `b12d8ef` | 11-24 14:30:30 | none in any line | out |
| 194 | `8715471` | 11-24 18:15:48 | 18:10:49 to 18:19:33 | run's own |
| 195 | `0abcb7d` | 11-24 18:15:24 | 18:10:49 to 18:15:43 | run's own |
| 221 | `a6a4213` | 11-29 03:58:32 | 02:36:17 to 03:58:45 | run's own |
| 321 | `9ac0ea5` | 11-29 12:11:56 | 12:11:09 to 12:12:06 | run's own |
| 468 | `c5cab97` | 11-30 05:08:56 | 04:23:09 to 05:09:12 | run's own |
| 470 | `ce6deb7` | 11-30 08:27:24 | 07:39:17 to 08:27:49 | out |
| 491 | `8920669` | 11-30 11:33:35 | 08:44:05 to 11:43:32 | run's own |
| 560 | `6549e44` | 11-30 11:32:25 | 10:16:14 to 11:33:20 | run's own |
| 919 | `d7fe0a7` | 12-25 10:57:09 | 09:38:57 to 10:55:13 | out (made after the run ended) |

All 13 are held by a checkout here.

**Two judgments you may want to change**
- **Runs 128, 130, 137 and 147:** they are out only because their lines carry no start or end. Git suggests they did make those merges: each merge's first parent is a commit the run is credited with.
- **Run 470:** the time is inside the run and the first parent is its own commit `9867ec9`. Its line says "tip `ce6deb7`" and never says it merged, so your second condition fails. Adding it would be one table line and one removal from `FALLS_AWAY`.

**Order of work**
- The two new or changed checks failed first (no `NAMED_CREDITS`), EXIT 1.
- A selection of 9 checks then ended green, as did `test_no_figure_cuts_...` (3 passed), `test_no_ranking` (4) and `test_no_sandbox_results` (3).
- I committed after those, and ran the whole file on the commit afterwards.
- Outputs are `/home/user/out/b1009/h6-*`.

**Count against plan:** about 158 tool calls of 250 and about 140 model calls. Tokens, cache reads included, were already past the 4,000,000 plan, and so was the wall clock.