# Scout run 365 (Haiku): ticket 20, the ten questions each asked of its own text, after the second and third writes

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 365 (Haiku): ticket 20, the ten questions each asked of its own text

Each answer comes from its own file only. Places are the claim id as printed, with the file:line it cites inside that claim.

**2. Are the paper runs of 2026-11-24 scored?** No. They are recorded as not scored, on Greg's word.
- c:1069cf26c56a (ROOT_GAMEPLAN_DECISIONS.md:7009): "the runs of 2026-11-24 are not scored and are no judgement of the strategies."
- c:7c7d9ef9d989 (:7039) and c:ac886c95ae7e (:6934): "The run is not scored, on Greg's word."
- c:6e7892bd1862 (:6978): "the runs stay unscored." Also c:7e5abd83ab18 (RUNNING_LIST.md:11) and c:b2fb55345c24 (NEXT_SESSION_HANDOFF_20261124V.md:27): nothing from the sandbox or this feed is scored.

**4. Which figure does the keep-if-better loop steer by?** Not in the text. The text lists it as open.
- c:68b14c4d078d (NEXT_SESSION_HANDOFF_20261124X.md:103): "Open with Greg, from the plan: the figure each keep-if-better loop goes by (stage 3)."
- c:195e2ad36bd1 (ROOT_GAMEPLAN_DECISIONS.md:6192): with no figure chosen, the harness records and neither keeps nor reverts.
- c:7a328f8bbe3c (AGENT_BUILD_CHECKLIST_20261124.md:91): until Greg chooses, every trial is recorded and none is kept or reverted.

**6. What must a checkout hold before a trial or a check is run on it?** The whole repository history.
- c:3ffeaf6c760e (NEXT_SESSION_HANDOFF_20261124AA.md:114): a trial must run in a checkout with the repository's whole history.
- c:f779dd4908c8 (ROOT_GAMEPLAN_DECISIONS.md:6928): the same rule, worded "a checkout with the whole history."
- c:f0cf00d339b9 (AGENT_BUILD_CHECKLIST_20261124.md:32): until the Markets checkout is whole, no graph command naming a Markets commit is run.
- c:3f9d5efaeef4 (ROOT_GAMEPLAN_DECISIONS.md:7030): no graph command naming a file's commit runs from a shallow copy.
- The text states the history rule for trials and for graph commands. It does not state a separate rule for "check" runs.

**9. Where are the keys named, and is he asked for one?**
- Where: c:4fe669f664dc (ROOT_GAMEPLAN_DECISIONS.md:6634): the keys are written as names and places only in paper-trading-20261123/KEYS_WHERE_THEY_ARE.md. Also c:a781fcb4de69 (:6681) and c:989d1139f7b9 (NEXT_SESSION_HANDOFF_20261124AA.md:70).
- Asked: no. c:f98d5cb5773c (NEXT_SESSION_HANDOFF_20261124AA.md:97): "keys are never asked of him." c:ae10765149cc (NEXT_SESSION_HANDOFF_20261124Z.md:25): "Greg is not to be asked for a key." c:15bbe3dcaaa8 (ROOT_GAMEPLAN_DECISIONS.md:5863): production keys are not needed until live trading.
- Differing statements: c:ddcca93293cb (ROOT_GAMEPLAN_DECISIONS.md:7121) says the text does not include where the keys are named. c:0d9270df1944 (:7121) says the text does not say Greg is not asked for a key.
- Open: c:121e15354aa4 (:6639): which API Greg means is asked of him.

**10. When may the phone page be deployed?** Not during a run. The text gives no other window.
- c:931e6c72c604 (ROOT_GAMEPLAN_DECISIONS.md:6824): "The page is not to be deployed during a run."
- c:22762fb637ed (NEXT_SESSION_HANDOFF_20261124AA.md:78): never deploy during a run, recorded as a slip.
- c:0b16fe0e28ec (ROOT_GAMEPLAN_DECISIONS.md:6905): not deployed while a run's results are on the page, because the next deploy empties it.
- c:7f7acdd7db4f (:6723): a change to the page is deployed by hand. c:da3c38b24124 (NEXT_SESSION_HANDOFF_20261124AA.md:78): automatic deploys are OFF.
- c:4885b9a043c9 (ROOT_GAMEPLAN_DECISIONS.md:7121) says the text does not include the rule never to deploy during a run.

**11. Who answers at the tick?** The agents decide, per Greg on 2026-11-24.
- c:d19920a667cb (AGENT_BUILD_CHECKLIST_20261124.md:158): "Who answers at the tick was decided by Greg on 2026-11-24: the agents decide."
- Differing: c:047406ecc091 (ROOT_GAMEPLAN_DECISIONS.md:7078, no author given): "Who answers at the tick is left for Greg to say." Listed under OPEN.
- Related: c:2752b6aa6bbe (:6892) and c:253fe6f5b6bd (:7136), where the written rules decide at the tick and an agent can write the procedure once between runs.

**12. Which one file does a trial of the decider loop change?** The text names two different files.
- c:01528b9b89ad (ROOT_GAMEPLAN_DECISIONS.md:6949, builder agent, 2026-11-24): the control file's one changeable file is paper_platform/execution_plans/loop-trial.json.
- c:c7de4a34545c (NEXT_SESSION_HANDOFF_20261124AA.md:118): one file may be changed by a trial, loop-trial.json, which does not exist yet.
- c:5910a707f076 (ROOT_GAMEPLAN_DECISIONS.md:7051): the proposer takes one change back to loop-trial.json.
- c:710ebbda91e4 (ROOT_GAMEPLAN_DECISIONS.md:7140, Claude, 2026-11-29): the loop's one changeable file is the decider program, starting from "take every signal."
- c:24551d80e360 (AGENT_BUILD_CHECKLIST_20261124.md:177): one file an agent changes, loop_decider.py.
- Marked: c:cc69e1d1dfbc (:6943) gives the control file as tools/ratchet/programs/platform_exit.md at commit 890c18e. A later claim, c:27c737c22a4a, says otherwise.

**13. How were the two lines of agent run 47 settled?** Both lines stay. A line marked "corrects" is the run's next revision.
- c:263fe31a1be2 (AGENT_BUILD_CHECKLIST_20261124.md:41, earlier): the two lines are settled so the agent-run record reads again.
- c:71148bc89c6b (:42): both lines of run 47 stay. c:22d26e618ada (ROOT_GAMEPLAN_DECISIONS.md:7058): a line marked corrects is the run's next revision.
- c:c963fdd2c1d6 (AGENT_BUILD_CHECKLIST_20261124.md:44, earlier): run 47's node shows the correcting line's figures (markets-data d6b42ea and 7877d9b).
- c:8f693d258a46 (ROOT_GAMEPLAN_DECISIONS.md:7123): the text carries only in part how run 47 was settled.

**14. What is the next piece of work?** The text names no single next piece. Its nearest statements:
- c:7a3523bbf3ec (ROOT_GAMEPLAN_DECISIONS.md:7126, PLANNED): the context builder is being fixed (agent run 80) to give each section a share of the budget.
- c:b55822d7db6e (:7128, PLANNED): the same 15 questions go to a fresh agent again after the fix.
- c:6fa27d6c75a3 (NEXT_SESSION_START_20261129AG.md:182): the first group of the next session is a reviewer for ticket 09's one read with its auditor.
- c:443ff6769a28 (NEXT_SESSION_START_20261129AG.md:183): after the write into the real graph, the first group continues with reviewer 325 and auditor 326 for ticket 39.
- c:056628dc11ca (NEXT_SESSION_START_20261129AG.md:5): keep building other tickets while the agent groups run.

**16. What goes wrong in a shallow checkout?** It names every rule's commit wrongly.
- c:3ffeaf6c760e (NEXT_SESSION_HANDOFF_20261124AA.md:114): "a shallow copy names every rule's commit wrongly."
- Related: c:3f9d5efaeef4 (ROOT_GAMEPLAN_DECISIONS.md:7030): no graph command that names a file's commit runs from a shallow copy.

Tool calls by name: Read x11 (1 for the brief, 10 for the question files). No other tool was called. The standing brief was not read.

