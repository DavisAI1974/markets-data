# Builder run 475 (Sonnet): tickets 23 and 42, the loops' control files, the gate in a paced run and the path of an answer

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 475 (Sonnet): tickets 23 and 42, the loops' control files, the gate in a paced run and the path of an answer

Tool calls (about 40 of 110): Read 6, Bash 33, Write 0, Edit 0. Nothing run, dispatched or switched on, and no model called. The only run was the 8.3 s check pass below. 44 passed on the committed tip: test_stage3_workflow.py 16, test_paced_gate.py 7, test_mailbox_git.py 21.

**P1 (extraction-prompt loop).**
- Check: the 2 new tests (tests 1 and 2 of 3) in tests/agent_program/test_stage3_workflow.py (new lines 142-180, beside :122-130).
- File: tools/ratchet/programs/extraction_prompt_v1.md (69 lines).
- Commit: 579f9a9. The merge commit to the branch is aa9d2a4.
- It loads through `by_name --loop extraction-prompt-v1`. The ready check stands: the only not-ready entry is "repository is complete (not shallow)", and that comes from the shallow checkout, which the existing test already allows.
- It stands without a gold set or a chosen metric. ready.py:31 and :210 accept `direction: null` as "no figure is chosen for keeping or reverting: every trial is recorded, none is kept or reverted". ready.py has no entry that asks for a gold set.
- The run command builds the reader's brief for `Markets:CLAUDE.md#L1-L60` and prints `brief_bytes` and `pieces`. It writes nothing and calls no model.
- Those figures say nothing about how well a reader reads. A reading figure needs the gold set (ticket 29, paused by Greg), Greg's metric, and a scorer plus a reader call. The control file's notes say so.
- The guard works by file, so `mutable` is all of tools/kgraph/extract.py, not just BRIEF_HEAD. I protected the extract, det and grounding tests, store.py, schema.py and grounding.py. Moving BRIEF_HEAD into its own file would narrow it. I did not do that, because it changes existing code.

**P2 (Granite plan).** `git grep -l STRUCTURED_OUTPUT` finds only research/kalshi/frankie_boss/CLAUDE_ARCH_PLAN_GRAPH_ENGINEERING_ADOPTION_20261123.md. There is no plan file, so no control file. The 3rd test (same file) checks this.

**P3 (gate in a paced run).**
- Platform commit 467f2b3 (pushed): paper_platform/run.py, +25/-3. It adds `--decider-mailbox`, `--decider-timeout-s` (default 600) and `--decider-mbo-window-s`, wired as trial.py does. Without them nothing changes.
- The flags give the Session a `MailboxDecider`, and a go that allows answers is needed. It refuses a timeout of 0 or less, a window without a mailbox, a mailbox that already holds a `q-*` folder, and a mailbox given with `--replay-receipt`.
- Markets commit f640a2f (pushed): tests/agent_program/test_paced_gate.py (new, 7 tests, 117 lines). It drives `main()` of run.py as it stood at 8cfba00 and as it stands now, with the same command line. A recorder stands in for Session. With no flag, the go file arguments and every Session argument are byte for byte the same, apart from `decider` and `decider_mbo_window_s`, which are None. Run.py's own start time was held still for the comparison.
- **Not shown: the 50-row session.** Run.py reads the stored tape archive, whose week scratch checkout is heavy. The 50-row tests are the row feed's own run, which does not pass through run.py. So there is no 50-row proof of the 2023-10-02 stretch, only the proof at the call to Session.
- Open: run.py's 5.75 h limit and its guard thread were not examined against a 600 s wait per question. A decider's waiting time is already taken out of the run's clock in session.py:468.

**P4 (path of an answer).**
- Commit db837ed (pushed): tools/decider/mailbox_git.py (new, 237 lines) and tests/agent_program/test_mailbox_git.py (new, 21 tests).
- Run it as `python3 -m tools.decider.mailbox_git {runner|session} --mailbox D --work W --remote R --branch decider-mailbox/<name> [--watch --poll-s --stop-after-s]`.
- It carries only `q-N/question.json` (runner to branch) and `q-N/answer.json` (session to branch). Each pass prints one JSON report naming every question and answer pushed or placed, every question still waiting, and every refusal.
- Branch names are refused unless they begin `decider-mailbox/`. The push is `HEAD:refs/heads/<branch>` only, never forced and never rebased. No secret is named, and the remote is never printed.
- A file that differs on the two sides is refused and named, and neither side is rewritten.
- The checks use a bare remote in scratch and the first 5 real questions with their answers, taken from the kept mailbox.
- **The brief's path is wrong.** `30-minute-test-from-the-sheet-9c738b13.../` holds no decider-mailbox.tar.gz. The tarball (217 questions) is in `30-minute-test-decider-v2-89be2dcca36f406aa4490669cadbcdaf/`, markets-data commit 83ba287f62352bbc5e71565c760773f65ead0006. I used that.
- ratchet_loop_dispatch.yml is untouched.
- **Wiring a runner to this path, after Greg's token decision:**
  1. Give the runner job a push credential for one remote, outside this code.
  2. Start `mailbox_git runner --watch --stop-after-s <run length>` beside the paced run, with the run given `--decider-mailbox <same folder>`.
  3. Run the session side, `mailbox_git session --watch`, where `serve` watches its own folder.
  4. Add a `decider-mailbox/<run>` branch input to the workflow.
- **What this path does not carry.** question.json names the journal path on the runner, and `serve` reads that journal to build the packet. The session side has no journal until it is also carried, for example by the markets-data branch the runner already pushes.

Not run: tests/agent_program/test_ingest_artifacts.py (slow). Its control-file count at line 410 is computed from the folder, so it should absorb the new file.

**Done-lines.**
- Ticket 23: one of two control files stands, loading and passing the ready check, not run. The Granite one has no plan file to build from, so nothing was written for it.
- Ticket 42: the gate in a paced run is built and off by default, but the byte-for-byte proof is at the call to Session, not on 50 rows. The answer path is built and checked on real questions; wiring a runner to it waits on the token decision.

The working copies /home/user/wt/b475 and /home/user/wt/b475-platform are still in place.
