# Reviewer run 476 (Opus): tickets 23 and 42, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 476 (Opus): tickets 23 and 42, the one read

Tool calls: Read 4, Grep 1, Bash 9. That is 14 against the limit of 50. Wall clock and memory were well inside the limits. No graph writes, no sub-agents. I did not run, dispatch or push anything.

**Checks.** I ran the three check files at db837ed, with PLATFORM_DIR pointing at a shared clone of 467f2b3: 31 passed, 13 deselected by my `-k` (the 7 paced, 21 mailbox and 3 new stage-3 checks ran). I put back four lines, then ran `git checkout -- .` after each.
- PB1: the mailbox_used refusal in run.py disabled. 1 failed, so it was noticed.
- PB2: run.py always hands Session a MailboxDecider. 1 failed, noticed.
- PB3: mailbox_git.py:154 pushes answer files under the `question.json` name. 21 passed, **not noticed**.
- PB4: check_branch accepts any name. 7 failed, noticed.

**Ticket 23, the ready check**
- What I checked: ready.py lines 207-211, and a ready check run directly on extraction_prompt_v1.md.
- What I observed: the only entry not ready is "repository is complete (not shallow)". `rev-parse --is-shallow-repository` returns true. The metric entry is always ready (ready.py:211 passes `True` whatever the direction), and ready.py has no entry for a gold set. So the check stands without a chosen figure or a gold set for that reason, not because the checkout is shallow.
- What remains open:
  - The figure `brief_bytes` is computed by `build_brief` inside the mutable file tools/kgraph/extract.py, so a trial could change the code that measures it.
  - The escalate line "changes anything of extract.py outside BRIEF_HEAD" (extraction_prompt_v1.md:121) is only recorded (loop.py:481). Only protected files trigger an escalation (loop.py:453).
  - Nothing is kept while `direction` is null.
  - The Granite control file does not exist. The done-line needs two control files.

**Ticket 42, first half: the gate in a paced run**
- What I checked: the run.py diff and test_paced_gate.py.
- What I observed: the tests show only what main() hands to read_go and Session.
- What "proved at the call to Session" leaves unproved, in a paced run:
  - That a tape-replayed opening signal reaches `_ask_decider` (session.py:430) and writes q-N/question.json.
  - That the journal path the question names exists in paced mode.
  - The tape pace after a wait of up to 600 s.
  - The guard thread (run.py:400-419) calling `s.due()` during a wait.
  - Nothing has been shown on 50 rows.
- test_paced_gate.py:37 defaults PLATFORM to /home/user/wt/b475-platform, and :48-49 skip all 7 tests when that path is absent. Once the builder's working copy is removed, the main session's run of this check file skips.

**Ticket 42, second half: the path (mailbox_git.py)**
- What it can push: it adds only `q-N/question.json` (runner side) and `q-N/answer.json` (session side), at :121.
- Where it can push: the push is `HEAD:refs/heads/<branch>` (:123). check_branch (:46-50) runs before every pass, and PB4 shows that the checks notice when it is removed.
- PB3 shows that no test checks what the runner pushes as a question is the question's own bytes.
- A remote carrying `user:TOKEN@` was not printed: git redacted it from stderr.
- A late answer: on timeout, MailboxDecider returns "none" and writes nothing (answers.py:137-138). A later runner pass still places answer.json into q-N (mailbox_git.py:159) and lists it under `answers_placed`, with no mark that it came after the timeout. The folder then shows an answer the run never used. After `--stop-after-s` the answer stays only on the branch. No test covers this case.
- Not carried: the run's journal. question.json names the journal's path on the runner, and `serve` needs that journal to build the packet.

**Beyond the ticket**
- The late answer in the folder (mailbox_git.py:159) breaks neither the done-line nor a rule; the run's journal still holds the "none".

## Open after this read
- **For the builder:**
  - test_paced_gate.py:37,48-49: the check skips without the builder's working copy.
  - mailbox_git.py:154-156: no check notices the runner pushing answer bytes as a question (PB3).
- **For the main session:**
  - The Granite control file waits on Greg's HOLD.
  - The 50-row paced proof is heavy, so it is yours to run.
  - Speculation, labelled: on a GitHub runner, the 5.75 h limit plus decider waits (up to 600 s each) leaves 900 s to the 6 h job limit, which two timed-out questions use up. This could not be checked here.
- **What code cannot hold:** the reading figure for ticket 23 needs Greg's choice of metric and the gold set (ticket 29), and carrying the journal and wiring a runner wait on Greg's token decision.

Files: /home/user/out/briefs/run-0476.md; /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/builder-20261124/BUILDER_RUN_475_TICKETS_23_42_THE_LOOPS_CONTROL_FILES_THE_GATE_IN_A_PACED_RUN_AND_THE_PATH_OF_AN_ANSWER.md. My worktree /home/user/wt/r476 and the scratch clone are removed.
