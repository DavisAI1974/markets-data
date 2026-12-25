# Reviewer run 996 (Opus): ticket 45, reader one (the house rules), the seven tickets marked since the last readers and the eight set aside or held: the findings as handed back, word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 996 (Opus): ticket 45, reader one, tickets 05, 20, 23, 24, 36, 40, 41 and 10, 17, 22, 29, 33, 34, 35, 47

The answer first. Each item is taken up in its ticket's block; they are not in an order of weight.
- **Ticket 20:** it is marked on the second content test (run 365: eight of ten answered). Two later tests of the same questions are on record and are not on its page. Run 487: one answered. Run 917: 2 of the 8 asked are held in the text. The program that builds the text was rewritten between them.
- **Ticket 40:** the row-fed run gives its question no whole book. The platform's book guard was therefore not exercised in the run the mark cites for it.
- **Ticket 36:** by reading, the trigger refuses every task on today's graph, because it still shrinks a budget that `context.build` now ignores.
- **Ticket 05:** 21 falsifiers of the first decider have no check line. 12 of the 23 lines written say "nothing", not 15 as the page says.
- **Ticket 10:** its done-line was taken out of its page on 2026-11-30, and the page does not say so.
- **Trade day 2023-10-18:** three entry points built for tickets 36, 40 and 34 have no refusal of it in their own code.

How I read. Paths are short after first use:
- M = /home/user/Markets at `2a84c8f`
- D = /home/user/markets-data at `ec55f973`
- PAPER = D/tasks/family-research-20261022/research-union-current/paper-trading-20261123
- DEC = D/tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md
- P = /home/user/paper-trading-platform

Commit ids:
- Every Markets, markets-data and platform id that the pages of 05, 20, 23, 24, 36, 40 and 41 rely on as evidence resolves here, except the seven that page 05 itself says do not exist (not tested by me).
- Not in this shallow checkout: `e65441a`, `93e3a80`, `ccc53eb`, `93ac56f` (ticket 47), and `75b15fa`.
- I ran no check file. "By reading" means I read the code and did not run it.

---

## (A) MARKED DONE

### 05: no check is written after a trial

**(1) Asked.** "Nothing compares a trial's record with what its claim said would show it wrong." Done-line: "for each registered falsifier a check line: what was looked at, what was observed, what stays open, with the inputs' hashes and the reviewer; built and checked without the engine, shown on a real trial at the first pass on tape".

**(2) In git.**
- M/tools/kgraph/verify.py, 474 lines: `3f77478`, `fab6f02`, `2204af7`, `cf8afaa`, `2a9d590`, `a20374e`, `e3786b6`.
- M/tools/decider/falsifier_checks.py, 365 lines: `0642f84`, `1f725b6`.
- Checks: test_verify.py, test_falsifier_checks.py.
- D `6777add8`: 23 Evaluation nodes with the falsifier rubric. I read them. All are on `decider_v2`, all name reviewer `run:0382`, and none has a seen observation.

**(3) Where they differ.**

a. **"Each registered falsifier".**
- At `6777add8` and at `f72c0bf4` (the marking) the graph holds 26 registered claims: 21 falsifiers of `decider_v1` and 23 of `decider_v2`. Only the 23 have a line.
- The mark says "of the second decider". The done-line does not say that.
- At HEAD, 76 claims of ticket 50 (152 falsifiers) have been added. They have no trial yet.

b. **The page's count is wrong.**
- 05.md says "15 of the 23 lines say what the kept files cannot speak to". Reviewer 454 said 15 too.
- The nodes at `6777add8` hold 12 lines beginning "nothing: the kept files do not speak to this falsifier". `SPEC` in falsifier_checks.py:154-178 also holds 12 "missing" entries.
- The 23 are 12 missing, 7 read by instant, and 4 by cells.
- Of the 4 by cells, the line itself says "no difference is read here" (:257). So 7 of the 23 falsifiers were actually read.

c. **Falsifiers left unread though their sources are in git.**
- Ten or so of the 12 name M/CLAUDE.md, decider_v2.py, platform rule files or release_book_signal.py. The program reads only three kept files (:34).
- Rule: M/CLAUDE.md, THERE IS NO RANKING, AND NOTHING IS LEFT OUT: what cannot be read "is gone back to". No one has gone back.

d. **A seen falsifier would be stored as not seen.**
- falsifier_checks.py:198-208: when the strict write is refused, the instant is written with `"seen": False` and the words "OBSERVATION PRESENT HERE".
- verify.py:256-274 writes the counter claim and the CONTRADICTS link only when `seen` is true.
- Case: a trial where the 20-second line is 0 at a [divergence-at-tick] skip. The falsifier is present, the flag says false, no CONTRADICTS link is written, and OPEN CONFLICTS shows nothing.
- test_falsifier_checks.py's last check holds this behaviour in place.
- Rule: CLAUDE.md, Operating discipline: "Catalog MISSES with the same care as hits". It did not happen in this trial.

e. **Unread is written as PRESENT.**
- `_leader` returns None for "could not be read" (:129-130). Line 234 counts None as a hit, and :240 writes "PRESENT at sequence ...".
- Case: the first skip tagged [leader-weakening] gets a line saying the falsifier was present. No signal carried that tag in this trial.

f. **The reviewer field.**
- Every line has a PRODUCED link from `run:0382`, which neither made nor read the lines. Reviewer 454 read them.
- This stands on his word "Write", and the page says so. The method text names the true maker.

g. **Still open, as the page says:** an after-the-fact file with no header is caught only by its name or by a release.

**(4)** MARKED DONE, NOT SHOWN: "for each registered falsifier" (the 21 falsifiers of `decider_v1` have no check line). The pass itself rests on his "Yes daily files".

**A judgement call, not a rule:**
- A dead line, the same thing written twice: `hit = [i for i, r in res if r]`, then `hit = [i for i, r in res if r or r is None]` (falsifier_checks.py:233-234).
- State passed through a module global: `RUN_NAME = [None]` (:211), set in `build` (:274), read in `_obs` (:206).
- The same if-cascade on a reading's kind in `entry`, `_cell_lines` and `scope_n` (:235, :242-247).
- Parameters no caller needs: `_short(t, n=None)`, "`n` is accepted and ignored" (verify.py:334), and `budget_tokens`, "accepted and ignored" (:358).

### 20: the saving is not measured

**(1) Asked.** The context's saving measured "side by side with the current session start AND the current Frankie packet". Done-line: "the two sizes side by side with the content test passing for the session start; the Frankie packet half listed as held".

**(2) In git.**
- The two sizes: the pair 44,154 characters, the pile 117,066.
- The ten texts in PAPER/item20-20261129/.
- Reports of scouts 315, 331, 365, 487 and 917.
- M/tools/kgraph/context.py, rewritten by `d4a0724`, then `bdb2c55`, `ecae42f`, `1d3ab79`, `81dbda8`.
- Marked at D `00059151`.

**(3) Where they differ.**

a. **Two later content tests are not on the page.** 20.md stops at scout run 365 (2026-11-29).
- **Run 487** (2026-11-30, PAPER/scout-20261124/SCOUT_RUN_487_...): its own summary says question 2 answered, 12 with two differing answers, and "Q4, Q6 (trial only), Q9, Q10, Q11, Q13, Q14 and Q16 are partial". Its line in agent-runs.jsonl:812 says 11 NOT answered and 14 not answered.
- **Run 917** (session 38, SCOUT_RUN_917_...): "the text holds the answer for 2 of the 8 (questions 4 and 13) and does not hold it for 6 (questions 2, 6, 10, 11, 12, 14)". Questions 9 and 16 were not opened, because their texts were the whole graph, 3.5 MB each.
- The mark (20.md, last section) says questions 2, 4, 6, 9, 10, 11, 12 and 13 are answered. The newest test says 2, 6, 10, 11 and 12 are not in the text.
- The question put to him was "eight of the ten questions answered and two answered in part" (20.md, last section; DEC:11572). The close of session 38 records "2 of 8 held their answer: how a text reaches claims is his to say" (DEC:11509).
- The record does not show that he was told of runs 487 and 917 when he answered "Go with your recommendations on all four".
- Rule: CLAUDE.md, Operating discipline: "Catalog MISSES with the same care as hits", and NOTHING IS LEFT OUT.

b. **What was measured is no longer what runs.**
- The 44,154 characters and run 365's texts came from a builder with a token budget (`--budget 6000`). Since `d4a0724` the budget is ignored (context.py:28, :135).
- Session 38's own text was six parts of 30,677 to 49,468 bytes (DEC:11402). A task's text now is about 50,000 bytes, or the whole graph at 3.5 MB (DEC:11451).
- The page has no size for today's session start. Reviewer 911 said no code holds the two sizes side by side (DEC:11413).

c. **The run register was short when the box was marked.**
- `auditor_called --ticket 20` reads TICKET_RUNS.json (auditor_called.py:26). Its entry for 20 ends at run 492.
- agent-runs.jsonl ties runs 910, 911, 914, 915 and 917 to ticket 20 as well. The command exits 0 without looking at them.
- DEC:11545 says auditor 965 audited 910, 911 and 917, and AUDIT_RUN_914.md holds a block for 915. So I found no unaudited run (914 is an auditor's own). The command cannot show that.
- Rule: CLAUDE.md, Agent roles: "A ticket's box is not marked while a run that worked on that ticket is unaudited (`--ticket NN`)".
- The page's evidence names 483, 487, 491 and 492 as audited, but not what 487 found.

d. **The manual still describes the old text.**
- M/tools/README_AGENT_PROGRAM.md:13-14 gives `--budget`. Lines 17-18 say the last section tells "what fell under the budget". Neither is true of the code.
- Rule: "NO TOKEN BUDGET APPLIES TO THE BUILD".

**(4)** MARKED DONE, NOT SHOWN: "the content test passing for the session start". It is marked on his word, given on run 365's figures. The sizes for the program as it now stands are not shown either.

**A judgement call, not a rule:** `build` returns `folded`, `cut` and `by_words`, always empty (context.py:359), so callers read a field that can never say anything (see 36).

### 23: the plan's candidate loops have no control file

**(1) Asked.** A control file for the extraction-prompt loop and one for the Granite structured-output plan, "each loading and passing the ready check; neither run". The Granite half was taken out on his word of 2026-12-25.

**(2) In git.** M/tools/ratchet/programs/extraction_prompt_v1.md, 73 lines (`579f9a9`, `b3ff2aa`), and three checks in test_stage3_workflow.py. No run.

**(3) Where they differ.**

a. **Passing the ready check shows little.**
- ready.py:208-211 passes `True` for the metric whatever it is, and there is no entry for a gold set. The control file says this itself.
- The one entry not ready is the shallow checkout. So the ready check has not been seen fully ready on any machine named on the page.

b. **The guard is by file, not by the thing the loop may change.**
- The mutable file is all of tools/kgraph/extract.py. The figure `brief_bytes` is computed by `build_brief` in that same file.
- The escalate line for a change outside BRIEF_HEAD does not stop a trial. Both are said in the control file.
- Case: a trial that edits `build_brief` to return less text is recorded with a smaller figure and is not stopped.

c. **`keep: strictly_better` and `after_trials_without_a_keep: 3` do nothing** while `direction` is null (ready.py:216-218). The control file does not say so of the second.

**(4)** For the done-line as amended on his word, I found no part not shown, given a.

### 24: a workflow file that starts a loop on a runner

**(1) Asked.** "his word; then a workflow file that starts a loop on a runner, built and not dispatched".

**(2) In git.** M/.github/workflows/ratchet_loop_dispatch.yml, 86 lines, and tools/ratchet/by_name.py (`14b4723`, `2d5776c`). It has a hand trigger only, two required inputs, `contents: read`, no secret, and no AWS.

**(3) Where they differ.**

a. **The hold is only words.**
- The manual holds the swarm and the token test by code: `go` "refuses without `--greg-go`" (README_AGENT_PROGRAM.md:25-26).
- This workflow has no go input. Its comment (:2-3) is the only hold. A person who can dispatch and gives a loop name and a commit id is not asked for his go.
- Rule: AGENTS.md, "Launch is HOLD ... without Greg's explicit go".

b. **It cannot reach the loop today.** markets-data is cloned with no token and the step stops if refused (:47-50). The file says so, and the token is his.

c. **What a dispatched loop would write is kept only as a GitHub artifact** (:79-86), which includes the experiment record.
- Rule: AGENTS.md: results go to markets-data. CLAUDE.md, NOTHING IS DONE TWICE: an output a later session needs is placed in git or the daily files in the session that makes it.
- Case: after the artifact expires, the trials are on no branch.

d. **The manual contradicts it.** README_AGENT_PROGRAM.md:28 says "there is no workflow file".

e. The marking reads "Tickets 2t and 36 are done" as 24 and 36. The page says it is his to correct.

**(4)** No part of the done-line not shown.

Speculation, labelled: GitHub offers "Run workflow" only for a file on the default branch, and this file is on the session's branch. If the trunk is the default branch, no one could start it from the Actions tab as comment :2 says. The trunk is not in this checkout, so I could not check.

### 36: a trigger from Frankie's own events

**(1) Asked.** "his word; then a trigger from Frankie's own events that posts a task with its subgraph and budget, built switched off".

**(2) In git.** M/tools/token_test/trigger.py, 190 lines, and test_stage8_trigger.py (`0e30928`, `2d5776c`). The page's 11 passed is at `c5cab97`. The file has not changed since.

**(3) Where they differ.**

a. **By reading, it refuses every task on today's graph.**
- trigger.py:144-154 rebuilds the context "smaller" until it fits, by passing `ctx_tokens` to `context.build` (:133). Since `d4a0724`, six hours after the trigger's last commit, `build` ignores that argument (context.py:135).
- Case: `context_tokens=3000` as in its own check. A task's text is about 50,000 bytes today (DEC:11451), about 12,500 estimated tokens. `over` is about 9,500, `ctx_tokens` falls below 1 on the first pass, and it raises "the event's own record and links do not fit the subgraph's token budget". That reason is not true: the context does not fit.
- I found no run of test_stage8_trigger.py recorded after `c5cab97`. The check reads an older graph (`a0609d36`), so whether it fails there is not known.
- The comment at :21-22 and the assertion `<= CONTEXT_TOKENS` (test :90) describe the old behaviour.
- Rule: NO TOKEN BUDGET, "CUT INTO PARTS AND EVERY PART IS READ, never trimmed".

b. **Columns fall away with no name.**
- For an exhaustion, the docstring says the row is "given whole" (:13-14). The code keeps the 9 columns of EXHAUSTION_HEAD (:100), and `held_back` names only `story_ended_by` (:101). Every other column of the row is in neither place.
- For an event, a pinned column in none of SHOWN, AFTERWARDS and HELD_BACK is also not named (:84-87).
- `context_cut` (:162) is now always empty, and the claims not reached or kept in the one file are not recorded in the task.
- Rule: "No silent drops".

c. **No refusal of trade day 2023-10-18.** `build_task` takes any DipoleEvent or Peak, and trigger.py does not name that trade day. Rule: "stays unseen until he says".

d. **Nothing triggers it.** A caller must name the event by id, and no code calls `trigger`. "Built switched off" allows this; the word "trigger" says more than the code does.

e. The page names two points left for him: the moment a peak task stands at, and claims drawn from the same trade day's results. A peak's record holds figures known only once the high is confirmed (:93). Only a `held_back` note says the moment is missing.

**(4)** MARKED DONE, NOT SHOWN: "posts a task with its subgraph and budget", at today's tip. It was shown at `c5cab97`.

**A judgement call, not a rule:**
- The module sits in tools/token_test/ but has nothing to do with the token test.
- It imports a private name of another module, `packet._BIRTH` and `packet._OWN` (:83).

### 40: the first pass on tape

**(1) Asked.** "the gate, the question's whole state, the MBO window, the book and the market series have never met the tape". Done-line, four things: "nothing plugged in row for row; one question's state beside the journal; the book's guard; the size of a real question".

**(2) In git.**
- Markets `07fa21c` to `3e21540`, and `2647bd1` to `fce2643`: feed_rows.py, row_feed.py, row_deciders.py, paper_from_rows.py, after_stretch.py.
- Platform `4ba7426`, `594853d`, `5eef294`.
- Two kept trials in PAPER/trials-20261129/: `89be2dcc...` (from the tape) and `9c738b13...` (from the daily files).

**(3) Where they differ.**

a. **Row for row:** 0 differences over 9,699 rows and 18,460 line values, on that trial's README. Shown.

b. **The book's guard was not exercised in the run the mark cites.**
- The guard is platform session.py `_book_is_not_at`, called at :721 only when the feed has a `.book` (:708-710). BUILD_NOTES_ANSWERS.md pieces 11 and 14 name it the book guard.
- The row-fed run hands the session `paper_from_rows.Source` (:84-103), which has `.sources` and `.messages()` and no `.book`. The platform then leaves the book out: "the feed exposes no book".
- falsifier_checks.py:160 says it: "the question lines' book_levels are null in the kept file".
- The "guard named no problem at any question" of the mark is another guard: `check_packet` and the row comparison in row_deciders.py:146-159 and :196. It tests line times and that the tick's row is the row fed.
- In the first trial, question 1 carried 187 and 177 levels. By the code, that means the guard let the book in there. 40.md says of that run "not read yet", and no later line reads it.

c. **One question's state beside the journal.**
- First trial: does not hold for any of 217 questions, and the fault was never found or mended ("that path is set aside").
- Second trial: the second decider's packet is made from the stored row and earlier journal rows (row_deciders.py:100-117). It takes no `state` from the question, and no state is compared with `state_sha256`. The mark gives "answered all 217 opening signals" for this, which is a different thing.

d. **The size of a real question** (333 MB, about 668 KB for the first) is from the first trial, whose path was set aside. The second trial's own largest was 1.03 MB (its README, point 7). The mark gives only the first.

e. **The decider got level 1 of the book only** (row_deciders.py:94-96), with no MBO window and no market series.

f. **No refusal of trade day 2023-10-18, and 50 rows run with no go.**
- `paper_from_rows` takes any `--trade-day`. Without a go file, `--first N` up to 50 runs the platform with orders and fills (:40, :217-221).
- Case: `--trade-day 2023-10-18 --first 50` is refused by nothing in this file, in feed_rows.py or in row_feed.py.
- Rules: "stays unseen until he says"; "no run of any kind without his go" (both later than the code).

g. **The two names.**
- The rule says never write "the sheet" for the daily files. The code still does: paper_from_rows.py:1, row_deciders.py:417 and :422. Line 422 writes "calc-research_columns of the trade day's sheet" into every flow line of a journal, so the next run will write it again.

h. **A pooled count.**
- after_stretch.py:80-84 counts WITH and AGAINST over all rules together, and the README's point 9 leads with "the 139 takes: WITH 64, AGAINST 70".
- Rule: "Per-cell always, never pool". Each signal's own line is kept, and falsifier_checks gives the same by rule.

**(4)** MARKED DONE, NOT SHOWN: "one question's state beside the journal" (the only comparison made did not hold), and "the book's guard" on the run the mark names. The mark itself rests on "Yes daily files".

**A judgement call, not a rule:**
- `Driver` (row_deciders.py:233-476) times, aligns, asks, journals, writes files and draws page lines: one class changed for several reasons.
- It replaces another object's methods: `setattr(session.execution, name, ...)` and `session.engine.tick = ...` (:283-285), and reaches into `execution.venues[...].inventory`, `.cash` and `.peak` (:352-354, :426-435).
- The eleven or so arguments of `build_session` and `run` repeat trade day, from_ns and to_ns together across five files.

### 41: the platform change on Codex's branch

**(1) Asked.** "the platform change on Codex's branch after the row-for-row pass".

**(2) In git.** `47fa1c5` is an ancestor of `467f2b3`: 0 commits one way, 44 the other. I checked both. Nothing of ours is on Codex's branch.

**(3) Where they differ.** The done-line's words are not met. The box is marked on his "Leave it", and the page says plainly that nothing was pushed. Codex's branch is not a remote of this checkout, so whether its tip is still `47fa1c5` was not checked.

**(4)** MARKED DONE, NOT SHOWN: "on Codex's branch" (on his word that our branch holding all of his work is enough).

I found no house rule broken. Not pushing to a branch that is not ours keeps the rule on merge authority.

---

## (B) NOT MARKED

### 10: no refute wave has run
- **Asked:** "NO REFUTE WAVE HAS RUN ON ANYTHING (the plan: Opus, on high-stakes findings)."
- **Done-line: there is none on the page.**
  - Commit D `8565bc1a` (2026-11-30) removed it: "a refuter with a different brief has a finding on record for each ground of the decider and each of the 32 consolidation links; what does not stand is marked, not removed".
  - The same commit cut the second half of the "word for word" line, here and in MISSING_PIECES_20261124.md. One of the things cut is not about ranking: the refute wave on the decider's grounds.
  - The page still says "word for word" and "The box is NOT marked", though it has no box. The other set-aside tickets keep theirs.
- **In git:** tools/swarm/refute.py, for the swarm's own findings; not named on the page. Independent challenges of the second decider's claims (run 382) also exist, and the page does not say whether they bear on this.
- **Reason it stands open:** on the page, in his words, dated 2026-12-25.

### 17: Granite's call list for one trade day
- **Asked:** the list. Done-line: "his word on whether and how the Granite call list is to be had".
- **In git, not on the page:** tools/token_test/baseline.py and GRANITE_RECEIPT_FIELDS.md. Also one real per-call record on a Markets branch (README_AGENT_PROGRAM.md:79-81).
- **Reason:** on the page, his words, 2026-12-25; the AWS cause stands above it. It keeps the no-AWS rule.

### 22: the loop has never run
- **Asked:** "the loop's first start, every trial in the record".
- **In git:** tools/ratchet/ whole (harness, ready check, proposers), four control files, and the workflow of ticket 24. D/experiments/trials.jsonl has 17 trials, none with a loop name. That agrees with "never run".
- **Where they differ:**
  - The page says "ticket 23's control files (not yet built)". One was built the next session (`579f9a9`).
  - His rule of THE LOOP, on the page and in CLAUDE.md, is one trade first, then whether the fix carries, judged on the type of trade it was made for. The manual describes a loop judged by figures read from the run's last output line (README_AGENT_PROGRAM.md:146-150). I read nothing in the manual or the control files I opened that judges by type of trade. The page does not name this as still to build.
  - His rule "NOTHING IS OBSERVATION" and the skip criteria are his and later. Nothing in the code conflicts, since nothing runs.
  - proposer.py:121 and file_proposer.py:213 still write "about N tokens of <budget>" into a brief, though no budget applies.
- **Reason:** on the page in his words, 2026-11-30. The page has no line of 2026-12-25; it was not among those set aside.

### 29: no gold set
- **Asked:** "a gold set for some documents; the readers' precision and recall on it; the graph's own trends kept over time".
- **In git:** no gold set, and no code naming one in tools/*.py. Its absence is stated in extraction_prompt_v1.md.
- **Reason:** on the page, his words, 2026-12-25. An earlier pause of 2026-11-30 is cited by ticket 23 and the control file, but not here.

### 33: Frankie's packet from the graph
- **Asked:** "his go; then the side-by-side run".
- **In git, not on the page:** tools/kgraph/packet.py (`92a0cf4`, `537749a`) and packet_graph_v1.md.
- **Rule point:** packet.py still cuts to a token budget (:143-192, :248). Builder 910 named this and left it as his (DEC:11448). The page does not carry it.
- Nothing of Frankie was changed for it that I found.
- **Reason:** on the page twice, in his words, 2026-11-30 and 2026-12-25.

### 34: the swarm
- **Asked:** "his go and a key; then the run".
- **In git, not on the page:** tools/swarm/ (`7f071b1`, `3fcac27`, `78ade83`); `go` needs `--greg-go`.
- **Rule point:** tools/swarm names no refusal of trade day 2023-10-18, and the manual's plan counts include it (README_AGENT_PROGRAM.md:74-76). The hold is on `go`, not on that trade day.
- **Reason:** on the page, his words, 2026-12-25.

### 35: the token test
- **Asked:** "his go; what can be run without the AWS receipts named".
- **In git, not on the page:** tools/token_test/ (arms, baseline, prices, replay, report). The second half of the done-line needs no go, and I found no line on the page naming what can be run without the receipts.
- **Reason:** on the page, his words, 2026-12-25.

### 47: an operator for the natural gas market
- **Asked:** four boxes: pieces located; a plan read by the reviewer; his word on state and target with his go; the search run on the four trade days. A fifth was added: the discovery pipeline on GitHub, read and located.
- **In git:** scout report 155. No code for it found, and nothing calculated. The April and May sources and `od-refrag` do not resolve in this shallow checkout.
- **Where they differ:**
  - The page asks for "the search run on the four trade days", 18 October among them. The later standing rule keeps that trade day unseen until he says. The page does not say which holds. Its plan needs held-out trade days, so this meets the rule directly.
  - Its condition, "after we do a 30 min test without it", was met on 2026-11-29 (run `9c738b13`). The page does not say so.
  - The Status line still says "a scout is locating the pieces (run 155)", though that scout is back.
  - It was opened before the FOUR JOBS rule and does not say which job it serves. The rule asks that before any research is planned.
  - The page itself notes that Codex's check used a made-up window, and that the pipeline starts from log returns of closes. Both would break standing rules if carried over. They are flagged there, not concluded.
- **Reason:** on the page, his words, dated 2026-11-24 ("save the od part for the very last").

---

## Open after this read

**For a builder**
1. M/tools/token_test/trigger.py:133-154: the shrinking loop acts on an ignored argument; the refusal gives an untrue reason.
2. trigger.py:84-87, :100-101, :162: dropped columns and unreached claims are not named.
3. trigger.py:105, M/tools/decider/paper_from_rows.py:214-222 and tools/swarm: no refusal of trade day 2023-10-18.
4. paper_from_rows.py:40, :219: up to 50 rows run without a go.
5. paper_from_rows.py:84-103: the row feed exposes no book, so session.py:708-725 cannot use its guard.
6. M/tools/decider/falsifier_checks.py:198-208 with verify.py:256-274: a seen falsifier is stored as `seen: false` with no CONTRADICTS link.
7. falsifier_checks.py:129-130, :234: unread counted as PRESENT.
8. row_deciders.py:417, :422 and paper_from_rows.py:1: "sheet" for the daily files; :422 goes into the journal.
9. after_stretch.py:80-84: WITH and AGAINST pooled over the rules.
10. M/tools/README_AGENT_PROGRAM.md:13-19 (the budget) and :28 ("there is no workflow file"). It also does not name trigger.py, by_name.py, paper_from_rows.py or falsifier_checks.py.
11. .github/workflows/ratchet_loop_dispatch.yml:19-28 (no go input) and :79-86 (trials kept only as an artifact).
12. proposer.py:121, file_proposer.py:213: a budget named that does not apply.

**For the main session**
1. 20.md: add runs 487, 491, 492, 910, 911 and 917 and what each found.
2. TICKET_RUNS.json: runs 910, 911, 914, 915, 917 for ticket 20. Run 206 is tied to ticket 36 in agent-runs.jsonl and missing there too.
3. 05.md: 12, not 15; and the 21 falsifiers of `decider_v1`.
4. 40.md: which guard was seen in which run. The first trial's kept journal can say for how many of the 217 questions the book was let in, with no new run.
5. 10.md: the removed done-line. 22.md: "not yet built". 47.md: the Status line and the 30 minute test.
6. test_stage8_trigger.py has no recorded run since context.py changed.

**For Greg**
1. Ticket 20: whether the mark stands, now that the newest test holds 2 of the 8 questions asked, not eight of ten.
2. Ticket 40: whether the mark stands with the state comparison never having held and the book's guard not used in the row-fed run.
3. Ticket 36: whether a task's subgraph is to have a token budget at all, given his rule.
4. Ticket 47: whether 18 October may be used in the search.
5. Ticket 05: whether the first decider's falsifiers are to be checked.

What I did not read: the transcripts; reports of builders 416, 423, 450, 468 and 475 and reviewers 417 and 422; feed_rows.py after line 330; tools/swarm and the rest of tools/token_test beyond their names and a search. I took the row-for-row figures from the trial's README.

## Tool calls and limits
- Tool calls: Bash 46, SubagentHandback 1. No Read, Grep or Glob.
- Tool calls 46 of 90. Sub-agents 0. Graph writes 0. Retries 0. Model calls about 13 of 90, by my own count of replies. Tokens and wall clock are not visible to me.
- No figure I can see was passed.
- I ran one repo program, `python3 -m tools.kgraph.auditor_called --ticket NN` for the seven marked tickets. It reads only, and each exited 0. I also read graph node files from git with a short script and counted check lines and registered falsifiers.
- No check file was run. Nothing was edited, committed, pushed or fetched. Neither /home/user/wt/b993 nor b995 was opened. No stored row file was opened, and nothing of trade day 2023-10-18.
- The manual's line 76 carries a count for that trade day. It was printed when I read the manual and is not repeated here.
- I did not open the other reader's findings or the earlier readers' files.
