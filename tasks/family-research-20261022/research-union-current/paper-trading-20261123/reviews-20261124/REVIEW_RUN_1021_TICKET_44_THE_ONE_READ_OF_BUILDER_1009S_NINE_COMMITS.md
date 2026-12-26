# Reviewer run 1021 (Opus), ticket 44: the one read of builder 1009's nine commits (`a46a1c1..576e4d1`)

Its plan and brief: `run-plans/run-1021.json`, `run-plans/briefs-s41-20261225/run-1021.md`. Its reading scripts and their outputs: `run-1021-files/` beside this file. The hand-back, word for word:

# Reviewer run 1021 (Opus): ticket 44, the one read of builder 1009's nine commits (`a46a1c1..576e4d1`)

**MAY THE NINE COMMITS BE BROUGHT IN: YES, all nine, as they stand.** No commit has to change first.

- **Is anything asserted less? In one place, yes:** `a5d4820` and `b01095f` no longer hold the END of the live kept transcripts. The purpose of the checks is kept. One added line closes the gap (heading 1); it can follow the merge.
- **The session-start rule (`53c1a82`): right, in my reading.** It moves more than the hand-back names: 22 commits and 73 run plans, not only runs 157 to 161.
- **Can the trigger post? No.** I found no path by which it posts.
- **Can 1009's and 1008's lines be brought together in either order? Yes.** They share no file. Both must be in before `research_home mark` writes on the real graph.
- **The "8 revised" is a real fault, older than these commits.** Every load of the real record writes 8 more lines for run 244. Run 244 has 71 revisions for its 6 lines today.

## 1. Is anything asserted less

**`997f9cc` (session text): narrowed only as asked.**
- The two word assertions are unchanged.
- The run id can now stand only inside the exact stored words of a claim that the graph held before the two loads. That claim must be written on its own line, with its own id, exactly once.
- A claim added by a load raises `KeyError`. Changed or repeated words fail `n == 1`. Marks, id, file, speaker and date are still searched.
- What can still hide: a pre-existing claim whose own words name the run. That is the case the check was wrongly red on.

**`a5d4820` and `b01095f` (transcripts at a named commit):**

| What happens to the live kept file | Do the checks fail? |
|---|---|
| Lost | Yes, the read raises |
| Its start moves | Yes |
| Its end is cut, or its later part changed | **No.** Before, the wall clock was held on the live file |

- I cut a third of the lines off a scratch copy of run 994. The wall clock went from 307,552 to 164,239 ms, and `first` stayed the same in both programs, so the new assertion on the live file holds.
- The truer line is: the live file's unzipped bytes begin with those at the named commit. I measured this on all six runs and it holds. Five are identical; run 1000 grew from 603,749 to 1,076,260 bytes.

**The other changed checks:**
- `872983c`: 486 leaves the general check for its own exact one.
- `6e03b10`: the bound of 3,000 tokens is gone on Greg's word ("build"). A stronger check takes its place.
- `8c0308d`, `fdc939a`, `576e4d1`: they only add or tighten.
- `53c1a82`: `_expected_basis` now reads newest lines and the plan commits. It still reads git and the raw record itself, not the program.

## 2. `872983c`, run 486's plan
- `git log` of the file gives exactly the eight commits named, in that order. Over all refs it is also eight.
- A ninth fails `(a)`, which is list equality on the whole history.
- Any difference in a `max_*` field fails `(b)`. The run's single start is held too.

## 3. `6e03b10`, the trigger
- **`context_tokens`:** gone from `trigger.py` and its check file. My search found no other caller of `build_task` or `trigger`. The `budget_tokens` in `replay.py`, `packet.py` and `signal_packet.py` are other programs' and do not touch this text.
- **Can the new check fail?** I broke it in memory, for all four kinds:

| What I broke | Result |
|---|---|
| nothing | 4 pass |
| one claim's line dropped from the text | 4 fail |
| one claim dropped from the list | 4 fail |
| dropped from both | 4 fail |
| the build's foot dropped | 4 fail |
| the build itself loses a claim | 4 fail |
| a seventh of the claims marked as kept out | 4 pass, as it should |

- **Assertions that cannot fail alone:** `context_cut == []`, because the build returns a constant empty list. The others do the work.
- **The two posting checks:** every assertion is unchanged; only the removed argument is gone from the calls.
- **Paths to a post:**
  - `posting` defaults to False, and the check holds that.
  - Nothing reads the environment.
  - `posting=True` refuses before anything is built.
  - `build_task` called directly returns a record.
  - `FilePoster.post` called directly writes one JSON file in a named folder.
  - No network or model client is in the file.

**Beyond the ticket:** a whole posted task now carries every claim reached, including any that name trade day 2023-10-18, until ticket 28's marks stand. Nothing is posted, so it is only a condition to remember before a real poster exists.

## 4. `53c1a82`, the session-start rule
**Right for what the check is for.** Before a session's first run starts, no agent of that session is running, so a commit that carries its session line is the main session's.

I compared the old and new rule over the 1,873 markets-data commits:
- 13 of 24 sessions begin earlier, by 9 seconds to 14 minutes.
- **22 commits turn from "outside" to the main session's.** 16 of them added a plan.
- **6 added no plan** but fall between the first plan and the first run: `f4866426`, `e5b2ad39`, `4ac38cd3`, `32456f88`, `7d110142`, `35a23020`. By subject they are the main session's own records.
- **73 listed artifacts change author, every one a run plan** (runs 157-161, 215-220, 310-318, 333-340, 419-429, 436-441, 450-461, 463-466, 469-476, 993 and 1007-1009). The next real `ingest_artifacts` load would revise them. None of the six no-plan commits is the last commit of a listed artifact.
- `1189bc3a` stays outside.
- No session's "open" state changes.

**Can it hide a commit that should be flagged?** Only one that carries the session's own line, is named by no run, and falls between the first plan and the first run. The rule cannot tell who made that one. The same has always been true of the whole rest of a session's span. A commit with no session line, or made before the first plan, is still flagged.

**A small crash window, not a wrong value:** `read_snapshot` (`ingest_artifacts.py`, the `planned` loop) runs a second `git log HEAD` after the first, then reads `mdlog[h]`. A plan committed between the two raises `KeyError` and nothing is written. The first log takes about 0.035 s. Resolving HEAD once, before both, removes it.

## 5. The reviewers' points
- **`8c0308d`, answered as written.**
  - A commit the checkout lacks exits 1 with no message. I tried it with 10 and with 40 characters in both repositories. It keeps the old wording.
  - An id that is not a commit gets "git could not read".
  - A missing file at a held commit says so.
  - The `sources.py` comment is now true.
- **`fdc939a`, answered as written.**
  - Only the exact `NO_RUN_NOTE` text is dropped, and only where the brief names the run. The record holds no other `tie_note` text, so no older one comes through in its place.
  - `start_taken_from` is written on both kinds of line.
- **`576e4d1`, answered as written, and it holds against builder 1008.**
  - At `b812754` the name `kept_in_the_one_file` is unchanged. It means the reached claims that carry a mark, sorted, and it is `[]` when none is marked.
  - With no task, `not_reached` is the same sorted list.
  - `context.py` at `397e899` keeps the same lists; only the foot's wording differs.
  - I merged the two tips in a scratch folder: `test_stage8_trigger` 15 passed (963 MB); `test_ingest_artifacts`, the four session-text and session-line checks, 4 passed (1,297 MB).
  - `assert ids, sha` goes red whenever the newest markets-data commit has no session line, as the reviewer asked. The newest such commit is `db7cd1e4` of 2026-11-29.

**The 8 revised.** The cause is not in `run_record.py` but in `tools/kgraph/ingest_agent_runs.py`, `_not_standing`:
- It holds a run's k-th line against the k-th revision on record. Run 244's early history was written twice, so its places are shifted: lines 316, 318, 316, 318, 327 and on.
- From its third line on, nothing matches. Four lines are given again, each differs from the newest revision, and 4 nodes and 4 links are written.
- Run 221 has the same shift, but its last line equals the newest revision, so it writes nothing.
- **Measured on a scratch copy of the real graph with today's record:** the first load writes 66 new and 587 revised (the lines owed). Loads 2, 3 and 4 each write 8.
- **So yes: a second load of the real record writes 8, and so does every later one.** Nothing is lost and the newest revision stays right, but the graph grows by repeats.

## 6. Not the builder's
**`test_stage7f_rule_versions`: the platform moved on; the check is behind.** `git log -- paper_platform/rules` gives four commits: `1757145`, `95400eb`, `23eb515`, `ff20103`. They changed 30, 2, 17 and 1 rule files.

The check should hold:
- the list `["1757145", "95400eb", "23eb515", "ff20103"]`
- the counts `[30, 2, 17, 1]`

Everything else stays. With exactly those two changes in a scratch copy, all 4 pass. The 30 rule versions stay 30, and `ff20103` has none tied to it yet.

**A sentence `ff20103` left untrue:** `CL16.json`, `logic_version`, still says the specification "is word for word as it was".

**`test_auditor_called`:** its two failures are the ones the page already names, runs 486 and 293. Run 293's heading lacks the opening after the number. Nothing new.

## The list
**For a builder (none holds the merge):**
1. `test_run_plan.py` and `test_run_record.py`: add that each live transcript begins with the bytes at its named commit.
2. `ingest_artifacts.py`, `read_snapshot`: resolve HEAD once for both logs.
3. `ingest_agent_runs.py`, `_not_standing`: a line already standing as a revision, in order, is not given again. Its check: a second load on a copy of the REAL graph writes 0. This is best done before the next real load.
4. `test_stage7f_rule_versions.py`: the two values above.

**For the main session:**

5. Bring the nine commits in, in their own order. They share no file with 1008, 1010, 1013, 1014, 1015 (job A), 1019 (job D) or 1020, and `git merge-tree` is clean against each tip. Job C is on `b1013refusals`, by its commit subjects ("C-d"). Any order works.
6. Once both 1009 and 1008 are in, run `test_stage8_trigger`, `test_ingest_artifacts` and `test_ingest_decisions` on the joined tip. I did not run the third there.
7. Real marks only after both are in.
8. Expect 73 plans to be revised at the next `ingest_artifacts` load.
9. The `logic_version` sentence of CL16.

**For Greg:**

10. Whether run 244's repeated revisions stay in the graph; deleting something saved is his. Nothing else here needs his word. The session-start rule asks for a confirmation, and my reading is above.

## Read only in part
- Ticket 44's page: its head and lines 78 to 138.
- `run_record.py`: lines 330 to 480 and its list of functions.
- `ingest_artifacts.py`: lines 60 to 330.
- Standing brief: the sections named and the last.
- Builder 1008's commits: only `context.py`, its figure check and the file list.
- Builder 1009's outputs: the summary, the dry run and the failing lines.

## Against the plan
- **Tool calls:** Bash 27, Read 3, hand-back apart: 30 of 120. Sub-agents 0, real graph writes 0.
- **Wall clock:** about 10 minutes of 120. I cannot read my token total.
- **One write to disclose:** `git merge-tree --write-tree` put loose, unreferenced objects into the shared Markets object store. No branch, index or file changed; `b1009` is clean.
- The scratch graph and the joined copy are removed. Nothing of trade day 2023-10-18 was opened as a file. I copied and loaded the real graph whole but printed no claim's words.
- Scripts and outputs are in `/home/user/out/r1021/`: `spans.py`, `more.py`, `load2.py`, `tr.py`, `mut.py`, `test_7f_four.py`, and their `.txt` files.


## The second part of the same run (2026-12-26, by message: the short read of the seven later commits `576e4d1..5f5561e`), word for word

# Reviewer run 1021 (Opus), second part: ticket 44, the short read of builder 1009's seven later commits (`576e4d1..5f5561e`)

**MAY THE SEVEN BE BROUGHT INTO THE SESSION'S BRANCH: YES, all seven, as they stand.** No commit has to change first.

- **Second load on a copy of the real graph (markets-data `4f3fef7c`): it writes 0.** A third writes 0 too, and a second `ingest_artifacts` load writes 0.
- **The five merges left out are the runs' own, all five** (128, 130, 137, 147, 470). They belong in the table. No listed artifact stands at any of them, so nothing a load writes waits on this.
- **One mention is still credited:** run 242 gets markets-data `55d8ab3d`, which it only read. It is older than these commits, and no artifact stands at it today.

## 1. H-1 to H-4 against my four points
- **H-1 (`c263ce7`): as written.** Both files now hold that the live bytes begin with the kept ones. This closes the gap I named.
- **H-2 (`9dbddf1`): as written.** HEAD is resolved once and both logs use it. The new check commits a plan between the two reads, which gave `KeyError` before. Its last line, `added[0] != HEAD~1`, can hardly fail; the check's strength is that `read_snapshot` returns at all.
- **H-3 (`38a4431`): right, with both added rules.**
  - *From the first line not found, that line and every later one are given.* This keeps the newest revision equal to the newest line. It can repeat a later line once; the next load then finds them all in order.
  - *Where all stand but the newest revision is an earlier line of this record, the newest line is given.* This mends a graph whose newest revision went backwards. An older record takes nothing back, because its newest revision is not among its lines.
  - Measured: load 1 wrote 78 new and 589 revised (owed lines). Loads 2 and 3 wrote 0. Run 244 stayed at 71 revisions and run 221 at 5. Every run's newest revision is its newest line.
- **H-4 (`b157f32`): as written.** It has the four commits and `[30, 2, 17, 1]`.

## 2. H-5 (`7620efa`): are the five changes right
**Yes, each of the five.**

| Artifact | Now | Why it is right |
|---|---|---|
| plans 0190, 0191, 0192 (`a3b0687`) | the main session | committed 18:00:56; run 192 started 18:02:03 and only checked that range |
| `CL16.json` (`ff20103`) | outside the runs | run 1009 only reported it |
| platform head `43bd591` | outside the runs | runs 1009 and 1013 only named it; the main-session rule reads markets-data alone |

On today's record the old and new rules differ on four of 910, not five. `CL16.json` now reads the same under both.

**What the rule still lets through.** A repository word directly before a commit can also mark one that was only read. I looked at the 112 text credits; where a run has a start and an end, I held the commit's time against them:
- Run 242: "at markets-data 55d8ab3d", made on 2026-11-24, five days before the run. A false credit, and the old rule gave it too.
- Run 919: `e35d36b` is in no checkout here, so I could not judge it.
- Every other commit that could be timed lies inside its run.

A small guard would end this: no text credit where the commit is older than the run's start.

## 3. H-6 (`5f5561e`): is the table the right way
**Yes, for what is already written.**
- These sentences follow no common form. A rule wide enough to catch them catches mentions again.
- A rule on time alone would credit a run with another builder's commit made in the same minutes.
- All 32 entries hold: each commit is in a checkout, and each numbered line is still that run's newest. 30 were made inside their run's start and end; runs 77 and 80 have no times in their lines.

**The rule it does hide is about the record, not the text.** A run's commits belong in the line's `commits` field, which is step (a). `run_record append` takes only one `--code-commit`. Of the 17 builder runs from 900 on, none has `commits`. Until `append` takes a list, sentences will go on being read and the table will grow.

**Do its two limits matter at a real load? Neither does today.**
- *A record that has not reached the line gives no credit:* a real load reads the whole record. I ran the table on all 754 past versions of the record, and none was refused.
- *A later correcting line does not withdraw a credit:* none of the 32 has a later line. It would matter only if a correction said "this commit was not the run's".
- If someone edits an old line of the record, the load stops and names it. That is loud, not silent.

## 4. The five merges
In all five, git's own subject names the working copy merged INTO, and the first parent is that run's own commit.

| Run | Merge | Merged into | First parent | Gap | The run's own? |
|---|---|---|---|---|---|
| 128 | `cd9c7fd` | `wt-b18` (ticket 18) | `643ca97`, its field | 6 min 3 s | yes; "26 checks ran clean ... after its last merge" |
| 130 | `74006f2` | `wt-b25` (ticket 25) | `6de2e47`, its field | same second | yes; "BEFORE its last merge" |
| 137 | `931b2b3` | `wt-b456` | `821c2a0`, its field | 1 s | yes; "after its last merge" |
| 147 | `b12d8ef` | `wt-b456` | `de1b3e0`, its field | 4 s | yes; "after the merge" |
| 470 | `ce6deb7` | `b470` | `9867ec9`, named in its line | 1 s | yes; inside its time |

- **Your reading holds:** in each, the second parent is the session's branch coming in.
- **The contrast is run 919's `d7fe0a7`:** "Merge branch 'b919mend' INTO claude/sharp-franklin-ym3kc7", first parent the session's tip, made after the run ended. That one is the main session's and is rightly out.
- **When they go in:** the comment above the table ("only where its committer time lies inside the run's own start and end") must name this second ground. Five entries leave `FALLS_AWAY`, and the count 32 becomes 37.

## 5. `b7117b7`
It cuts nothing. The `break` ends the search at the first line that does not stand; that line and all later ones are given. The commit adds one named entry and removes none. Builder 1008 changes the line beside it; I merged the two versions of that file and there is no conflict.

## 6. Is less asserted, and what the next loads would write
**No check asserts less.** `FALLS_AWAY` got shorter only by what the table now credits, and the new check holds each of those 32 to its run.

**Dry run on a scratch copy**, with the seven commits' loaders. They equal the joined tip's: the session branch changed neither loader since `576e4d1`.

`ingest_agent_runs`: 78 new, 589 revised.
- 333 lines of 287 runs, 39 of them new runs.
- The 248 already-loaded runs change only in their start, wall clock and correction fields, plus line numbers.

`ingest_artifacts`: 5,741 new, 206 revised, of 910 artifacts and heads.
- **New artifacts: 600**, of which 592 are run plans. The rest of the new ones are metrics, commits and links.
- **206 revised:** 148 only reword the basis. 31 keep their version and change author:
  - 28 plans go from "outside" to their session (the rule you already took).
  - The 3 plans of `a3b0687`.
  - The others moved to a newer version.
- **Of my 73 plans, only those already in the graph show as revised.** The rest go in new, already right.
- The graph's own check afterwards: no breach.

**I found nothing it should not write.** Two that may look odd but follow the rule:
- `PLAN_39_SECOND_DECIDER_20261129.md` reads "outside": its last commit `4d261c5` carries no session line.
- `builder.md` reads "outside": a main-session commit in Markets always does.

## The list
**For a builder (none holds the merge):**
1. Add the five merges to `NAMED_CREDITS`, with the comment, the count and `FALLS_AWAY` brought along.
2. `run_record append`: take a list of commits and write the `commits` field, so the table can stop growing.
3. `ingest_artifacts.py`: no text credit where the commit is older than the run's start (run 242's `55d8ab3d`).

**For the main session:**

4. Bring the seven in, in their order. Together with 1008's change the shared check file merges clean.
5. The two real loads can run after the merge without waiting for 1 to 3. Commit the record first, and load `ingest_agent_runs` before `ingest_artifacts`.

**For Greg:**

6. Still only whether run 244's repeated revisions stay. They no longer grow.

## Read in part
- Builder 1009's hand-backs 2 to 4, messages 2 to 4 and the seven diffs: whole.
- `ingest_artifacts.py`: lines 60 to 330 (first part) and 425 to its end.
- The record: the lines of the five runs, and by script the words around each commit.
- I ran no check file. The builder's own last run of `test_ingest_artifacts` on `5f5561e` reads 36 passed, EXIT 0.

## Tool calls and limits
- **This part:** Bash 11, Read 1, hand-back apart. **Both parts:** 42 of 120, by my count.
- **Wall clock of this part:** about 6 minutes (02:28:54 to about 02:35 UTC). I cannot read my token total. Real graph writes 0, sub-agents 0.
- **One slip:** a short inline `python3` that printed the five runs' record lines ran without `peak`. The other scripts ran under it; the dry run also took the heavy lock (785 MB).
- The scratch graph is removed and `b1009` is clean. Nothing of trade day 2023-10-18 was opened as a file; the graph was copied whole and no claim's words were printed.
- Scripts and outputs: `/home/user/out/r1021/cred.py`, `cred.txt`, `dry2.py`, `dry2.txt`.
