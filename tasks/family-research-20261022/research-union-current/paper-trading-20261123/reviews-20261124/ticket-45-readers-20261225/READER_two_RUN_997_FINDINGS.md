# Reviewer run 997 (Opus): ticket 45, reader two (the spec), the seven tickets marked since the last readers and the eight set aside or held: the findings as handed back, word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 997 (Opus): ticket 45, reader two, tickets 05, 20, 23, 24, 36, 40, 41 and 10, 17, 22, 29, 33, 34, 35, 47

## THE ANSWER FIRST

**Marked tickets with a part of the done-line not shown**
- **05:** the reviewer named on the lines did not read them. The first decider's registered falsifiers have no check line.
- **20:** the content test. A later run in git (scout 917) holds the answer for 2 of the 8 questions it asked, and the mark does not mention it.
- **23:** the Granite control file, taken out on Greg's word. Also, the ready check does not come out ready in any run on record that I opened.
- **36:** as read at today's tip, the trigger cannot keep its subgraph inside its token budget. It has not been run since the code it calls changed.
- **40:** "one question's state beside the journal" was seen once and did not agree. It was not compared in the run the mark rests on. "The book's guard" is evidenced by a different guard.
- **41:** the change is not on Codex's branch. Greg said "Leave it".

**Ticket 24:** its done-line is there as written.

**The eight open tickets**
- Each page has its reason for standing open, in his words or with his date.
- The page of 10 has no done-line and no box.
- The pages of 10, 17, 29, 33, 34, 35 and 47 leave out things in git that belong to them.
- The page of 22 has a stale line.

**Two code points matter beyond the marks** (both read, not run):
1. `tools/kgraph/signal_packet.py:265-267` hashes a question's state differently from the platform. That accounts for all 217 refusals of the first trial, and it is still in the code.
2. `tools/token_test/trigger.py:129-150` relies on a token budget that `tools/kgraph/context.py:135` now ignores.

**How I refer to things**
- PAPER is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`. LIST is `PAPER/MISSING_PIECES_20261124.md`. CHECKLIST is `PAPER/AGENT_BUILD_CHECKLIST_20261124.md`. DEC is `PAPER/../root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`.
- Code paths are under `/home/user/Markets` at `2a84c8f` unless said otherwise.
- "In the tip" means an ancestor of that commit, checked with git.

---

# (A) THE SEVEN MARKED DONE

## 05: no check is written after a trial

**(1) What it asked**
- LIST:30-32: "NO CHECK IS WRITTEN AFTER A TRIAL. The check register asks, for each check: what was expected, what was observed, the inputs' hashes, the reviewer. Nothing compares a trial's record with what its claim said would show it wrong."
- Done-line: "for each registered falsifier a check line: what was looked at, what was observed, what stays open, with the inputs' hashes and the reviewer; built and checked without the engine, shown on a real trial at the first pass on tape".

**(2) What is in git**
- Markets, all resolving and in the tip: `3f77478`, `fab6f02`, `2204af7`, `cf8afaa`, `d51857c`, `a20374e`, `0642f84`, `e3786b6`, `1f725b6`. Files: `tools/kgraph/verify.py`, `defend.py`, `tools/decider/falsifier_checks.py`, `tests/agent_program/test_verify.py`, `test_falsifier_checks.py`.
- markets-data `6777add8`: 23 Evaluation nodes, 16 outcome releases.
- Of the seven ids the page itself corrects as "not commits" I tried one (`a2bc0ef`). It does not resolve.

**(3) Where the two differ**

(a) Missing or only partly there:
- **The first decider has no check line.** `decider_v1` has 10 registered claims in the real graph with 21 falsifiers. None has a check. The done-line says "each registered falsifier"; the page limits itself to "each registered falsifier of the second decider". `decider_v1` was not the program in the trial, and the page does not say that this is the reason. (The later `ticket50:entry:` claims have none either; I found no trial made for them.)
- **12 of the 23 lines observed nothing.** Each reads "nothing: the kept files do not speak to this falsifier" and "the falsifier is unread". What they need is mostly committed text:
  - the rule files' SIDE lines at platform `28d4dbb` (`falsifier_checks.py`, SPEC condition-4 index 1);
  - `decider_v2.py` at Markets `4522869` (condition-4 index 2: "A number in decider_v2.py other than 0 and 1");
  - `CLAUDE.md` lines.

  Both of those commits resolve in this checkout. The program opens only the trial's three kept files.
- **A count that does not agree.** The page says "15 of the 23 lines say what the kept files cannot speak to". The records hold 12 such lines, and SPEC has 12 entries of kind "missing". Reviewer 454 also wrote 15.

(b) In git and not asked for: the confidence section and `defend disposition` (`2a9d590`), done under 05 and 06.

(c) Looks done but does not do what the words say:
- **Four lines do not compare.** They are inference-4b, 5b, 6b and 7c. Their falsifiers ask for a difference between cells (4b: "the skipped trades no worse than the taken ones on the same cells"). The line lists cell counts and says "no difference is read here". `seen` is fixed false for them (`READ["cells"] = lambda i: False`). So 7 of the 23 lines set the trial's record against what the claim said would show it wrong.
- **A falsifier that IS present is still stored as `seen: false`.** `_obs` in `falsifier_checks.py` does this because a quote cannot be read back from a gzip. The instant is named in the text only. `verify.py` writes the counter-claim and CONTRADICTS link (ticket 06) only from a seen observation, so a present falsifier on a gzipped trial would write no link. It did not arise in this trial.
- **The reviewer field names a run that did not review.** All 23 say `run:0382`. The method text of the same lines says "it did not write or read them"; the reader was run 454. Greg said "Write" to this.

**(4)**
- MARKED DONE, NOT SHOWN: "the reviewer" (the run named did not read the lines).
- MARKED DONE, NOT SHOWN: "for each registered falsifier a check line" as to the first decider's 21.
- "At the first pass on tape" is settled by his "Yes daily files".

## 20: the saving is not measured

**(1) What it asked**
- LIST:70-72: "THE SAVING IS NOT MEASURED. The plan calls the graph-built context "the largest expected saving", unknown until it runs side by side with the current session start AND the current Frankie packet (92,427 tokens)..."
- Done-line: "the two sizes side by side with the content test passing for the session start; the Frankie packet half listed as held".

**(2) What is in git**
- The sizes, in the page and `tickets-44-20261124/32.md:75`: the pair 44,154 characters, the pile 117,066.
- The ten texts in `PAPER/item20-20261129/`.
- Content tests: scouts 331, 365, 487 and **917**.
- Builders 491 and 910; reviewers 492 and 911.
- Code: Markets `1938856` (taken back by `73daf79`), `d4a0724`, `bdb2c55`, `ecae42f`, `1d3ab79`, `81dbda8`. I read these ids from git's log.

**(3) Where the two differ**

(a) Missing or only partly there:
- **The mark quotes scout 365 (2026-11-29) and leaves out what came after it.**
  - Scout 487 (third time) wrote that Q2 is answered, Q12 holds two differing answers, and Q4, 6, 9, 10, 11, 13, 14 and 16 are partial.
  - Scout 917 (fourth time, 2026-12-01, markets-data `7716df94`) had 8 questions asked. DEC:11455 says: "THE TEXT HOLDS THE ANSWER FOR 2 OF THE 8 (question 4 ... question 13 ...) AND DOES NOT HOLD IT FOR 6 (questions 2, 6, 10, 11, 12, 14)".
  - Questions 9 and 16 were not asked, because their text is the whole graph, about 3.5 MB each.
  - The page has no state section for runs 483, 487, 491, 492, 910, 911 or 917. It names 483, 487, 491 and 492 only as audited, without what they found, and does not name 910, 911 or 917.
- **DEC:11572 records the point put to Greg as "eight of ten questions answered, two in part".** It does not record that the newest test on file reads otherwise, or that DEC:11451 and 11468 had put "how a text is reached for a task" to him as "ticket 20's open part". I found no later answer to that.
- **The cause is in the code today.** `context.py:101-130` (`_reach`) matches a task's words only against the names of things. If nothing matches, every claim is in the text.

(b) In git and not asked for: `81dbda8`, the one-file mark (ticket 28's).

(c) Looks done but does not do what the words say:
- **The size on the page can no longer be made with the command on the page.**
  - `context.py:135`: "`budget_tokens` is accepted and ignored".
  - Builder 910's texts are about 48,788 to 51,881 bytes each for eight questions, and 3,552,513 and 3,552,501 bytes for two.
  - So the "44,154 against 117,066" pair measures a builder that has since been replaced.
- **The page's own figure cuts against a saving.** Its ten texts together were 229,767 characters against the pile's 117,066, and it says "asking ten questions costs more characters than the pile it was to save". The DONE paragraph does not carry that line.
- **No code holds "two sizes side by side"** (reviewer 911, point 15). They stand as prose.

**(4)** MARKED DONE, NOT SHOWN: "with the content test passing for the session start". He took "eight answered, two in part" as passing; the newest test on file is 2 of 8. The Frankie half is listed as held.

## 23: no control file for the plan's candidate loops

**(1) What it asked**
- LIST:79-80: "The plan's own candidate loops have no control file: the extraction prompt itself (the paper's "graph autoresearch", with a gold set and precision and recall) and the Granite structured-output plan."
- Done-line: "a control file for the extraction-prompt loop and one for the Granite structured-output plan, each loading and passing the ready check; neither run".

**(2) What is in git:** Markets `579f9a9` and `b3ff2aa`, both in the tip. Files: `tools/ratchet/programs/extraction_prompt_v1.md` and three checks in `tests/agent_program/test_stage3_workflow.py`.

**(3) Where the two differ**

(a) Missing or only partly there:
- The Granite control file. Taken out of the line on his word of 2026-12-25; the page says so.
- "With a gold set and precision and recall". The file's figures are `brief_bytes` and `pieces`, and it says itself that they "say nothing of how well a reader reads".

(b) In git and not asked for: a check that asserts the Granite control file does not exist (`test_stage3_workflow.py:175-180`).

(c) Looks done but does not do what the words say:
- **"Passing the ready check".** Every run of it on record that I opened was in a shallow checkout, where the entry "repository is complete (not shallow)" is not ready. The check file accepts that (`not_ready == [SHALLOW_ENTRY]`). `ready.py:211` marks the metric ready whatever the direction. The page names the shallow entry. No run with `ready: true` is shown.
- **The run command calls no reader.** It measures the length of the prompt. A trial of this loop would record whether the prompt got shorter or longer.
- **The figure is computed inside the file a trial may change** (`build_brief` in `tools/kgraph/extract.py`). A change outside `BRIEF_HEAD` is recorded and not stopped. Both are said in the file.

**(4)**
- MARKED DONE, NOT SHOWN: "one for the Granite structured-output plan" (taken out on his word).
- MARKED DONE, NOT SHOWN: "passing the ready check" in a whole checkout.

## 24: nothing runs a loop on a runner or a pod

**(1) What it asked**
- LIST:81: "Nothing runs a loop on a GitHub runner or a pod; there is no workflow file (dispatch is on HOLD)."
- Done-line: "his word; then a workflow file that starts a loop on a runner, built and not dispatched".

**(2) What is in git:** Markets `14b4723`, `65a1013`, `2d5776c`, `c5cab97`. The first and third are in the tip; for the two merges I checked only that they resolve. Files: `.github/workflows/ratchet_loop_dispatch.yml`, `tools/ratchet/by_name.py`, `test_stage3_workflow.py`.

**(3) Where the two differ**

(a) Missing: a pod. It is in the list's line and not in the done-line.

(b) In git and not asked for: `by_name.py`, needed by the workflow.

(c) Limits on what the file can start as it stands. The first two are written in its own head:
- It clones markets-data without a token and stops if refused (workflow, "Fetch markets-data (fails closed)").
- Loops on the platform (`platform_exit.md`, `platform_decider.md`) stop at the ready check, because the platform is not beside Markets on a runner.
- Only `--replay` of commits is offered; no agent proposes a change.
- Every control file named by scout 372 or read by me has `direction: null`, so nothing would be kept or reverted.
- From GitHub's own behaviour, not from this repository: a hand-dispatched workflow is offered only once its file is on the default branch, and the build's rule is that nothing goes to the trunk. The page does not say this.

His word for marking is "Tickets 2t and 36 are done", read as 24 and 36, "his to correct". The page says so.

**(4)** No part of the done-line is without its file. I did not check GitHub for a dispatch.

## 36: the trigger from Frankie's own state

**(1) What it asked**
- LIST:102-104: "Stage 8d: the trigger is to be Frankie's own state (events, births, peaks, exhaustion) "posting a task with its subgraph and budget" ... Frankie's events trigger nothing."
- Done-line: "his word; then a trigger from Frankie's own events that posts a task with its subgraph and budget, built switched off".

**(2) What is in git:** Markets `0e30928` and `2d5776c`, in the tip. Files: `tools/token_test/trigger.py`, `tests/agent_program/test_stage8_trigger.py`.

**(3) Where the two differ**

(a) Only partly there: nothing watches for an event. `trigger()` is a function called by hand with one event's id. In Markets only its own check file imports it. The list's sentence "Frankie's events trigger nothing" is still true. Builder 468 built it so, and the page describes it as a builder of a task.

(b) In git and not asked for: nothing found.

(c) Looks done, but at today's tip does not do what the words say (read, not run):
- `trigger.py:129-150` builds the context with a token budget and shrinks that budget until the subgraph fits, at most six passes.
- Since Markets `d4a0724` (2026-11-30 11:33, after the last recorded run of the check file on `c5cab97`), `context.build` ignores its budget and returns every claim reached. Each pass therefore gives the same text.
- **Concrete case:** a subgraph text over `context_tokens` (the check file uses 3,000) stays over. The task is refused, normally with "the event's own record and links do not fit the subgraph's token budget", which would not be the reason.
- Builder 910's texts were about 49,000 bytes, most of it head and registered lines, about 12,000 tokens at the file's 4 characters a token. On the graph as it is now, I would expect any budget below about that to be refused.
- `context_cut` is now always empty (`"cut": []`, `context.py:359`).
- `test_stage8_trigger.py` is not in the list of files builder 910 gave for its chain. I found no later run of it on record.

The page's evidence ("11 passed" on `c5cab97`) is of the code before that change. The two points left for him (which moment a peak task stands at; claims from the same trade day's results) are on the page.

**(4)** MARKED DONE, NOT SHOWN: "posts a task with its subgraph and budget", on today's code. It was shown on `c5cab97`.

## 40: the first pass on tape

**(1) What it asked**
- LIST:114-115: "The gate, the question's whole state, the MBO window, the book and the market series have never met the tape. The book's guard and the size of a real question are unknown."
- Done-line: "the first pass on tape: nothing plugged in row for row; one question's state beside the journal; the book's guard; the size of a real question".

**(2) What is in git**
- Two kept trials in `PAPER/trials-20261129/`: `89be2dcc...` (mailbox decider, from the tape) and `9c738b13...` (from the daily files).
- Markets `07fa21c`, `3e21540`, `2647bd1`, `fce2643`, in the tip.
- Platform `4ba7426`, `594853d`, `5eef294`, in `65ad7b6`.

**(3) Where the two differ, part by part**

- **Row for row: shown in its substance.** 0 differences on the best bid and offer over 9,699 rows; 449 signals each, 445 the same to the nanosecond. The run had both deciders plugged in, so it is not "nothing plugged in". It is the platform fed from the daily files, which his word accepts. The page's phrase "NOTHING PLUGGED IN, ROW FOR ROW" reads otherwise.

- **One question's state beside the journal: looked at once, did not agree.**
  - In `89be2dcc` all 217 questions were refused: "the question's state is not the state its journal row's state_sha256 names".
  - In `9c738b13` the state was not compared. The guard there (`tools/decider/row_deciders.py:143-159` and `:196`) checks that each line's time is not after the signal and that the row is the row that was fed. It does not read `question["state"]` or `state_sha256`, though the journal has a `state_sha256` on all 217 question rows. "The guard named no problem at any question" is a true line about a different thing.
  - DEC:9473 set the hash fault aside: "with one state, the stored row, there is no second hash".
  - **The cause, from the code (not run):** the platform removes the wall-clock fields `received_by_replay_ns` and `received_by_capture_ns` before hashing (`paper_platform/session.py:125-134` and `:668` at `65ad7b6`), and the state names them in `hash_excludes`. `tools/kgraph/signal_packet.py:265-267` hashes the whole state, while its docstring says "The platform's own digest of a state". `serve.py:89` and `:339-340` then compare the two and refuse.
  - It is still so at today's tip. The mailbox path that ticket 42 gave the paced run goes through `serve.py`. Any question whose state holds one of those fields would be refused.

- **The book's guard: the page points at the wrong evidence.**
  - The book's guard is `_state_at` and `_book_is_not_at` in the platform's `session.py`: the book must be at the signal's own message, else it is left out and named.
  - In `9c738b13` all 217 question rows have `book_levels_bid: null` and `book_levels_ask: null`. The row feed has no `.book` of its own (`tools/decider/row_feed.py`: it is `stream.book`), so by the code the book was left out and this guard was never reached.
  - The evidence that does exist is in the first trial: all 217 question rows carry a book, 179 to 190 levels on the bid side, so the guard let the book through each time. The page does not say this.

- **The size of a real question: shown,** 217 folders, 333 MB, about 668 KB for the first. The second run's sizes are a different object: the packet handed to the program, 2,067 to 1,029,317 bytes.

- **From the list's line, not in the done-line:**
  - The MBO window is on the question rows of both runs (`mbo_window_messages`).
  - The market series (`MarketSeries` in `trial.py:162`, `--keep-market`) has no kept file anywhere in markets-data: no `market-series.json`, `quotes.jsonl` or `prints.jsonl`.
  - The question's whole state has not been read by a decider in either run. In the first it was refused; in the second the decider was handed lines made from the stored row.

(b) In git and not asked for: the page's dipole and exhaustion lines and decision cards (`594853d`, `5eef294`).

**(4)**
- MARKED DONE, NOT SHOWN: "one question's state beside the journal". It was seen, did not agree, and was not compared again.
- MARKED DONE, NOT SHOWN: "the book's guard" on the evidence the page gives. The first trial's kept journal holds evidence for it.

## 41: the platform change on its own branch

**(1) What it asked**
- LIST:116: "The platform change is on its own branch, not on Codex's."
- Done-line: "the platform change on Codex's branch after the row-for-row pass".

**(2) What is in git**
- `47fa1c5` is an ancestor of `467f2b3`, which is 44 commits ahead and 0 behind. I checked this myself; it agrees with the page. `467f2b3` is inside `65ad7b6`.
- Codex's branch is not among this checkout's branches. That `47fa1c5` is still its tip I could not check.

**(3) Where the two differ**
- (a) The change is not on Codex's branch.
- (b) Nothing beyond the ask.
- (c) The page calls the line "met by our branch holding all of his work". That is the reverse of the ticket's words, taken on "Leave it".
- Beside it: the platform's `main` holds 2 commits that `ccr-b719bb19-vz3udq` does not (`cf6aef3`, `c79b7ea`). DEC's fortieth section says so. The page does not.

**(4)** MARKED DONE, NOT SHOWN: "the platform change on Codex's branch". On his word it is left.

---

# (B) THE EIGHT OPEN

## 10: no refute wave

**(1) What it asked**
- LIST:42: "NO REFUTE WAVE HAS RUN ON ANYTHING (the plan: Opus, on high-stakes findings). Not on the readers' 1,547 new" and on. The ticket cuts the last sentence.
- **The page has no done-line and no box.** What would close it is written nowhere.

**(2) What is in git:** `tools/swarm/refute.py` (`7f071b1`, `3fcac27`, `78ade83`), with `test_stage6_swarm.py`.

**(3) Not on the page**
- Two refuter reads of one event: `graph/reads/swarm-refute-dip-19632-1696206142.json` (`0c902044`) and its v2 (`6c4ea8ee`), "kept for the checks". No Evaluation in the real graph carries the refute wave's rubric, so they were not loaded.
- 42 independent challenges by reviewer runs 307, 325 and 382 on the two deciders' claims. They are not a refute wave, and the nearest thing to one.
- `refute.py` reads only a dipole event's own cells against swarm claims. It cannot take the list's targets (the readers' claims, a decider's grounds) as written.
- DEC:11102 took his words as a go for this ticket; DEC:11144 withdrew that the same session. Neither is on the page.

**(4)** The reason is on the page, in his words of 2026-12-25.

## 17: the Granite call list for one trade day

**(1) What it asked**
- LIST:58-59: "...not made. The receipts are on the Linux box, which is AWS and off limits."
- Done-line: "his word on whether and how the Granite call list is to be had".

**(2) What is in git:** the page names nothing.

**(3) Not on the page**
- `tools/token_test/baseline.py`, which makes the list from a receipts folder, and `GRANITE_RECEIPT_FIELDS.md`, both from the token-test commits `7f071b1` and `7bf9fa5`.
- Those files say neither of Granite's writers records a start time or who started a call. So part of what the plan wanted could not be had even with the receipts.

**(4)** The reason and his date are on the page. DEC:11317 also ties it to Granite left alone (2026-11-30); not on the page.

## 22: the loop has never run

**(1) What it asked**
- LIST:78: "The loop has never run. Its figure is his to choose."
- Done-line: "the loop's first start, every trial in the record".

**(2) What is in git:** the loop (`tools/ratchet/`), four control files, ticket 24's workflow. `experiments/trials.jsonl` has 17 lines, all with `loop` empty. No loop trial is on record, as the page says.

**(3) Where the two differ**
- Stale line: "ticket 23's control files (not yet built)". One was built the next session (`579f9a9`).
- Two points of the spec's own words are still his: the figure, and the trade days a change is judged on.
- His words on the page say the material is negative trades, undecided trades and trades skipped for want of a strategy. No control file takes that material, and the page does not say that nothing is built for it. The four that exist work on a packet (`packet_graph_v1`), a plan file (`platform_exit`), a decider program (`platform_decider`) and a prompt.
- He said "a skip's journal line must say which kind it was". The page does not say whether anything does. I did not look in the platform for it.

**(4)** The reason is on the page, in his words of 2026-11-30.

## 29: no gold set

**(1) What it asked**
- LIST:89-90: "No gold set, so no measure of the readers (precision, recall), of the merges, or of the answers beyond the 15-question test. No monitoring of the graph over time (the paper's trends)."
- Done-line: a gold set; the readers' precision and recall; the graph's trends kept over time.

**(2) What is in git:** the page names nothing.

**(3) Not on the page**
- The graph holds 2,115 Evaluations "text against its lines v1" and 1,052 "said by v1". They are fixed-code checks of the readers' claims. They measure whether a claim's figures and speaker stand on its lines; they are not precision or recall.
- A search of `tools/kgraph/*.py` for "gold" and "trend" returned nothing.

**(4)** The reason and his date are on the page. The list's three measures (readers, merges, answers) became one in the done-line (the readers'). The merges and the answers were dropped when the ticket was cut.

## 33: Frankie's packet from the graph

**(1) What it asked**
- LIST:98: "built beside the old path, never run side by side (HOLD)".
- CHECKLIST:114: the `plan` command "runs and prints its count". CHECKLIST:124: switching the input is his go.
- Done-line: "his go; then the side-by-side run".

**(2) and (3)** The page says "built" and names no commit or file. In git: `tools/kgraph/packet.py` (`92a0cf4`, `537749a`), `tests/agent_program/test_stage5b_packet.py`, `tools/ratchet/programs/packet_graph_v1.md`. The packet's own head says "BUILT BESIDE the current path (`stacked_v1`), NOT SWITCHED ON".

**(4)** The reason is on the page twice, in his words of 2026-11-30 and 2026-12-25.

## 34: the swarm

**(1) What it asked**
- LIST:99: "built, never run (needs his go and a model key; none exists)". CHECKLIST:121 says the same.
- Done-line: "his go and a key; then the run".

**(2) and (3) Not on the page**
- `tools/swarm/` (`7f071b1`, `3fcac27`, `78ade83`).
- Two worker reads and two refuter reads of one event, `dip-19632-1696206142`, under `graph/reads/`. DEC's commit calls them "the two real swarm reads". "Never run" is true of the swarm as a program. The four files are its worker and refuter briefs answered for one event, and the page does not say so.

**(4)** The reason and his date are on the page.

## 35: the token test

**(1) What it asked**
- LIST:100-101: "built to plan, never run; its baseline cannot be made from git. Its arms with prompt caching and batch requests have never been tried. No table, no charts."
- Done-line: "his go; what can be run without the AWS receipts named".

**(2) and (3)**
- In git and not on the page: `tools/token_test/` (`arms.py` with the caching and batch arms D and E, `replay.py`, `report.py` with its table and two charts as code, `prices.py`), from `7f071b1` and `7bf9fa5`.
- Not run: `44.md:28` records `test_stage8_token_test.py` as 2 failed, 6 passed and 15 skipped, because `anthropic` and `matplotlib` are not on the machine.
- The second half of the done-line, "what can be run without the AWS receipts named", needs no go and no key. It is not on the page.
- `trigger.py` (ticket 36) sits in this folder and is not part of the test.

**(4)** The reason and his date are on the page.

## 47: an operator for the natural gas market

**(1) What it asked**
- It is not in LIST or CHECKLIST; it was added on his word.
- "The operator search ... is turned on the natural gas tape, to look for the operator that governs it, regime by regime, without the regimes being named beforehand."
- Five open boxes: the pieces located; a plan read by the reviewer; his word on the state and target, and his go; the search run; the discovery pipeline on GitHub and read.

**(2) What is in git**
- Scout 155's report and the page. I found no plan file and no calculation: no operator file in `root/calcs/`, and a search of Markets for `od_engine`, `od-refrag` and `operator_coefficients` found only `CLAUDE.md` and `odcore/dipole_trade.py`, both older.
- The ids `e65441a`, `93e3a80`, `ccc53eb` and `93ac56f` are not in this shallow checkout.

**(3) Where the two differ**
- **The status line is stale.** It says "OPENED; a scout is locating the pieces (run 155)". The page's later sections say located, decided, moved to last. The README row still says "opened; being located".
- **The page's rules now conflict with the standing ones.** It says "only the four trade days (Oct 2, 3, 17, 18, 2023) enter a calculation", and the done-line says "the search run on the four trade days". Research now runs on three trade days, and 2023-10-18 is the test day, unseen until he says. A builder who follows this page as written would open it.
- **Its precondition has moved and the page does not say so.** He put it after "a 30 min test without it". That test was run on 2026-11-29 (`9c738b13`). Whether that run is the "without" arm is his to say. The other half, "is everything else on the build list done", is not met.
- **Three of Codex's README points stand as "to be checked in the code"** (the decoder as a stub that averages; closes turned into log returns; a synthetic check window). Nothing on the page shows they were checked.
- (c) The first box asks for located pieces. The page itself lists "NOT LOCATED YET": the entry function to copy, and what the planes hold.

**(4)** The reason ("MOVED TO LAST", 2026-11-24) is on the page in his words. I found nothing built for it that the page leaves out.

---

# Open after this read

**For a builder**
- `tools/kgraph/signal_packet.py:265-267` (used at `:1456`, `:1596` and `tools/decider/serve.py:89`, `:339`): the digest leaves out what the platform's does. The state's own `hash_excludes` names the fields. The 217 kept questions of `89be2dcc` can be checked against their journal rows with no run.
- `tools/token_test/trigger.py:129-150` with `tools/kgraph/context.py:135`: the budget is ignored, so the fit loop cannot fit. `tests/agent_program/test_stage8_trigger.py` is to be run on today's tip.
- `tools/decider/falsifier_checks.py`, `_obs`: a present falsifier is stored `seen: false`, so no counter-claim follows.
- `tools/decider/falsifier_checks.py`, SPEC: 12 falsifiers are marked "missing" where what they need is mostly committed text (rule files, `decider_v2.py`, `CLAUDE.md`).
- `tools/kgraph/context.py:101-130`: a task reaches too little, or everything. Changing it was put to him and I found no answer.

**For the main session**
- **Ticket 20:** put scout 917's result (2 of 8) and scout 487's on the page, and tell Greg that the mark was given on an older test.
- **Ticket 40:** correct the evidence for "the book's guard" (the first trial's 217 rows hold it, the second run's do not), and correct "one question's state beside the journal".
- **Ticket 05:** 12 lines, not 15; the seven lines that compare; the first decider's 21 falsifiers.
- **Ticket 36:** its evidence is of code before `d4a0724`.
- **Ticket 10:** it has no done-line. The go taken and withdrawn is not on its page.
- **Tickets 10, 17, 29, 33, 34, 35:** name the code and reads already in git.
- **Ticket 35:** "what can be run without the AWS receipts" is not named.
- **Ticket 22:** the stale line on ticket 23.
- **Ticket 47:** the status line, and the four trade days against today's rule on 2023-10-18.

**For Greg**
- **Ticket 20:** does the mark stand, knowing the newest test found the answer for 2 of 8 questions? And how should a text reach claims for a task?
- **Ticket 40:** does the mark stand with the state-against-journal check never having agreed?
- **Ticket 05:** should the first decider's registered falsifiers get lines, or is that decider closed?
- **Ticket 47:** is run `9c738b13` the "without" arm?
- **Tickets 24 and 36:** "Tickets 2t and 36" was read as 24 and 36. That stays his to correct.

**What reading cannot settle:** whether the two code points behave as I read them. No check was run.

**Speculation, labelled:** `trigger.py` may still fit on the check file's old pinned graph if few claims are reached there. In that case its checks would pass while a call on today's graph is refused.

---

# What I did, and the limits

**Tool calls by name:** Read 3, Bash 40; 43 in all, the hand-back apart. By my own count.

| Figure (run-0997.json) | Limit | This run |
|---|---|---|
| tool calls | 90 | 43 |
| model calls | 90 | about 16 replies |
| sub-agents | 0 | 0 |
| graph writes | 0 | 0 |
| retries | 0 | 0 |
| tokens | 1,000,000 | not visible to me; the harness's figure stands |
| wall clock | 5,400 s | start not read from a clock; my last `date -u` read 12:54:45 UTC |

I know of no figure passed.

**Held**
- Nothing was edited, run as a check, committed, pushed or fetched.
- `/home/user/wt/b993` and `b995` were not opened. Neither ticket-45 readers folder was opened.
- No stored row file or table was opened. I did read the kept journals of the two trials and lines of the graph's node files, and counted lines in them; those counts are the only counting I did.

**Said as it is:** no file of trade day 2023-10-18 was opened. One range of the decisions file I printed (around DEC:9330) carries that trade day's step counts beside the others. I do not repeat them, and nothing here rests on them.

