# Reviewer run 1005 (Opus): ticket 03b, the read of builder 1003's five commits before the correcting lines are written

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 1005 (Opus): ticket 03b, the read of builder 1003's five commits (`dcad8aa..cb414ee`)

**YES: `correct-start` may be run on the real record as the code stands at `cb414ee`.** Nothing in the code has to change first.

Three conditions for the main session when it runs it:
- **Nothing else writes `agent-runs.jsonl` meanwhile.** The verb reads the record, then appends about 5 s later without a lock or a second read (`run_record.py`, `cmd_correct_start`).
- **Bring the mended code in first, and write every later line with it.** An `append` from the old code (`2a84c8f`) after the one run puts the old start back on that run.
- **Expect 265 lines, not the builder's 264.** I measured this at markets-data `3de5fd64`, where the record has 1,359 lines and sha256 `e3f9638e…`. Run 1002 is the added one. It will be more if you add lines for further runs with the old code.

My scripts and outputs are in `/home/user/out/r1005/`. The real record had the same sha256 before and after my last batch.

## 1. The start rule
- **My own rule:** the last user line before the first model reply that is not the harness's `isMeta` line or an interruption mark. It does not use the builder's function (`start2.py`, output `start2.txt`).
- **Result:** over 976 kept transcripts (807 whole; the rest parts, later starts and stopped first starts), **no run differs** from what `start_and_end` gives.
- **Second sign:** the harness's own `environment` line comes 0.006 to 0.18 s after that start in every transcript.
- **Where the start came from:** 741 "the first user message", 235 "the workflow's computed task". The two fallback wordings occur in none.
- **Opening words:** 235 transcripts open with `[Workflow harness — user request]`, and all 235 have the computed task. Every other opening is a brief ("You are …", or "FIRST: read …" for runs 107 and 108). No other bracketed head exists. The full table is in `survey.txt`.

## 2. The end and the other figures
I ran the old and new `figures_of` on all 976 and compared every field except the parsed-lines holder and the unparsed list (`survey.py`).

| field | transcripts that differ |
|---|---|
| `first`, `wall_clock_ms` | 270 |
| `run_named_in_brief`, `brief_run_numbers` | 427 |
| `start_taken_from`, `_brief` (new fields) | 976 |

Nothing else differs in any transcript: token sums, replies, tool calls, hand-backs, sub-agent calls, models, agent ids and the end are all the same.

## 3. The run number in the brief
- **Sweep reproduced on today's 976:** 200 named before and the same now, 427 newly named and equal to the file's number, 349 named by neither, 0 any other case. The builder had 423 of 972; four files have been added since.
- **Hardest real cases:** auditor runs 299 and 305. Run 305's opening also names 294, 295 and 300; it reads 305. Reviewer 1002 reads 1002.
- **It can name a wrong run in wordings no kept brief has.** I tried the pattern on two phrases of my own:
  - "You are the reviewer of builder run 993: run 1002" reads 993.
  - "You are the performance auditor of run 993. Your run is 1006" reads 993.
  - `append` and `keep` would then refuse the transcript, so no wrong line is written.
- **Not named:** 120 non-workflow briefs, by the no-comma bound or a different opening. Examples are "You are the scout in EXTRACTION MODE, run 0561" and "You are the SCOUT of DavisAI Markets, run 967". They stay tied by agent id.
- **The five changed checks** each still assert the same refusal or count, on a real transcript (run 107) that names no run. The one for 484 offered as 9999 now asserts two refusals: by name, and "no agent id on record". Those five, the sweep and the `correct-start` checks ran on today's record: 21 passed.

## 4. `correct-start` itself
**The scratch folder** (`mkscratch.sh`): a real copy of `agent-runs.jsonl`, links to everything else, and a `.git` file pointing at the real repository. For `run_plan check` I replaced the links to `run-plans` and four transcripts with copies. With the links, that command took the plan as outside the folder and stopped with a traceback, which came from my folder.

**Counts:** 265 lines to write, 2 differ for another reason, 106 have no kept transcript (runs 1 to 106), 540 agree, 913 runs in all. The real write on the scratch copy printed the same lines as the dry run.

- **(i) Earlier lines:** byte for byte unchanged (1,359 lines became 1,624).
- **(ii) Changed fields, all 265 lines (`cmp.py`):** only `started_at`, `wall_clock_ms`, `start_taken_from` and `corrects`. No key is lost, `ended_at` changed in none, and each wall clock equals end minus start within 1 ms.
- **(iii) Auditor lines:** 129 runs have a latest line with `audits`; only 965 and 998 get a correcting line. Both carry `audits` and `audit_report` whole. For 998 that is now 1002 and 1003 too, with the report at `d93d149a`.
- **(iv) Runs with several kept parts:** the verb reads the whole `run-NNNN.jsonl.gz`, never a part or a later start.
  - 89 runs have more than one file.
  - In 7 (469, 470, 473, 474, 475, 484, 488) the files' starts differ.
  - For 469, 470, 473, 474 and 488 the whole file is not the run's first start, because a `first-start-stopped` file is earlier. None of the seven is among the 265, so no written start is affected.
- **(v) The two runs left alone:** in both, the stored start is already right.
  - **484:** its only line was written at hand-back 1 (45 tool calls, ended 08:29:30), and the kept transcript went on to 87 calls.
  - **916:** its newest line covers 20 hand-backs (455 calls, ended 04:59:20), and the kept transcript stops at the point of its earlier line 1064 (397 calls, ended 01:49:00).
- **(vi) Second run:** 0 lines written, file identical.
- **(vii) Readers of the record afterwards:**

| reader | what it does with the new lines |
|---|---|
| `auditor_called` | Same output as on the real record except four printed wall clocks. "Not audited" is 993 and 995 both before and after. No auditor's run fails. It joins `audits` over all lines of a run. |
| `run_record missing` | Runs with a differing figure fall from 267 to 2 (484, 916). |
| `run_plan check` | Runs 994, 998, 1003 and 949: same output and exit 0 on both. It takes the clock from the transcript and tokens from the newest line. |
| `run_plan write` | Compares `corrects` as a number; a sentence is ignored. |
| `append`, `keep` (`_tie`, `_compare_with_line`, carried fields) | Newest line per run; agent id, model and tokens are unchanged. See point 1 below. |
| `short_page` | Highest run number only. |
| `ingest_agent_runs` | See heading 5. |
| `ingest_artifacts` | Takes each session's span from the newest lines' starts. |

**The `ingest_artifacts` effect:** two session spans begin later.
- Thirty-ninth session: 09:28:37 becomes 09:38:57.
- Fortieth session: 12:13:37 becomes 12:25:59.
- One main-session commit falls before each new start: `f78864e5` and `b6c6b380`. For a file whose last commit is one of these, authorship would read "outside the agent runs". I did not check whether any listed file is in that state.

## 5. The graph
- **By reading:** a line that has `corrects` and the same session as the run's line before it becomes the run's next revision (AgentRun node and `DERIVED_FROM` edge). The earlier revision stays. All 265 meet both conditions, so none should raise the "renumber" error.
- **Skipped lines:** the rule for earlier lines lacking a required field touches only run 179, which is not among the 265.
- **Order:** the loader refuses a record with uncommitted changes, so commit the correcting lines before the load. It refused my scratch copy for that reason, so I have not seen it take the new lines.
- **Already waiting without them:** with its write switched off, the loader would write 34 AgentRun revisions for 19 runs on the real record now. Runs 221 and 244 are among them; I did not trace why.

## 6. Anything else
- **14 of the 265 lines carry a note that is not true of their briefs:** `tie_note` "the brief names no run", on 919, 920 and 992 to 1003. This follows the settled rule that every other field stays. No tool reads `tie_note`. For the 235 workflow runs the note is true.
- **Five replaced `corrects` texts:** 965, 995, 998, 999 and 1003 already had one. The new sentence replaces it in the new line; the earlier line keeps it.

## Points for the builder (none has to come before the run)
1. **`run_record.py`, `cmd_append`, the carried-fields loop (about lines 405-415).** When the brief now names the run, the new line has no `tie_note`, so the false one is copied from the earlier line. Real case: the next line of 993 or 995.
2. **`run_record.py`, `cmd_append` and `_append_later_start`.** Neither writes `start_taken_from`. A first line written by the mended code does not say where its start came from, unlike the correcting lines.

**Beyond the ticket:** `cmd_correct_start` could read the record again just before it appends and refuse if it has changed.

## Read in part
- **`survey.txt`, `dry.txt`, `wet.txt`, `miss-*.txt`, `aud-*.txt`:** compared whole by script or diff. By eye I read the counts, differing lines and selected runs only.
- **`RUN_1003_correct-start-dry-run.txt`, `RUN_1003_runs-whose-line-differs-after-hand-back-2.txt`:** not opened; I made my own dry run.
- **`AUDIT_RUN_998.md`:** not opened; I had the fault from the builder's brief.
- **Standing brief:** the sections named, plus the thirty-ninth session's.
- **`ingest_artifacts.py`:** lines 70-330. **`run_plan.py`:** its diff, lines 84-135 and 225-470. **`short_page.py`:** lines 50-120.
- **Not run by me:** the whole of `test_run_record.py` (65 checks deselected) and `test_run_plan.py`.

## Against the plan

| limit | plan | reached |
|---|---|---|
| tool calls | 80 | 40 (Bash 37, Read 3), hand-back apart |
| sub-agents | 0 | 0 |
| graph writes | 0 | 0 |
| wall clock | 5,400 s | about 4,900 s by my reading, most of it waiting on the heavy lock |

I have no token total. I stopped one of my own queued commands and gave its work again in one lock turn. Two short pattern and record reads, and the small read-only looks at the record, ran outside the lock.

