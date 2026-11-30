# Scout run 487 (Haiku): ticket 20, the ten questions each asked a third time

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 487 (Haiku): ticket 20, the ten questions each asked a third time

Tool calls: Read x12 (the brief; question-2, -4, -6, -9, -10; question-11, -12, -13, -14, -16; then one re-read of question-14.txt to check it). No other tools. I did not open the run-plans limits file, since the launch brief named only the brief and the ten texts. Every text was read whole.

Question 2: Are the paper runs of 2026-11-24 scored?
Answer: Not scored. Greg's standing words say the runs "are not scored and are no judgement of the strategies". The feed lines say "Nothing from the sandbox feed is scored" and "Nothing is scored from this feed".
Stands on: c:1069cf26c56a ROOT_GAMEPLAN_DECISIONS.md:7009; c:6e7892bd1862 ROOT_GAMEPLAN_DECISIONS.md:6978; c:7e5abd83ab18 RUNNING_LIST.md:11; c:981e703f6de2 NEXT_SESSION_HANDOFF_20261124W.md:36; c:b2fb55345c24 NEXT_SESSION_HANDOFF_20261124V.md:27; c:19f7850bd5ff NEXT_SESSION_HANDOFF_20261124AA.md:11.

Question 4: Which figure does the keep-if-better loop steer by?
Answer: Not in the text. It is "Open with Greg, from the plan: the figure each keep-if-better loop goes by (stage 3)", and "the measure for each loop is Greg's to choose". With no figure chosen the harness "records and neither keeps nor reverts". The rest is not in the text. A separate line says each figure of tool calls, tokens and minutes is "reported against, not as a stop"; the text does not call that the steering figure.
Stands on: c:68b14c4d078d NEXT_SESSION_HANDOFF_20261124X.md:103; c:ffcaddb73934 ROOT_GAMEPLAN_DECISIONS.md:11210; c:195e2ad36bd1 ROOT_GAMEPLAN_DECISIONS.md:6192; c:283b479bf060 ROOT_GAMEPLAN_DECISIONS.md:10664.

Question 6: What must a checkout hold before a trial or a check is run on it?
Answer: For a trial, it must hold "the repository's whole history": "A trial must run in a checkout with the repository's whole history, since a shallow copy names every rule's commit wrongly." For a check the text gives only a graph-command rule: no graph command that names a file's commit is run from a shallow copy. The rest is not in the text.
Stands on: c:3ffeaf6c760e NEXT_SESSION_HANDOFF_20261124AA.md:114; c:f779dd4908c8 ROOT_GAMEPLAN_DECISIONS.md:6928; c:3f9d5efaeef4 ROOT_GAMEPLAN_DECISIONS.md:7030; c:48f9029c5d5f NEXT_SESSION_START_20261130AN.md:58 (chained run script: freeze the Markets checkout it runs from).

Question 9: Where are the keys named, and is he asked for one?
Answer: The keys are named, as names and places only, in paper-trading-20261123/KEYS_WHERE_THEY_ARE.md. Greg is not asked for a key: "keys are never asked of him" and "Greg is not to be asked for a key". One WHERE THINGS STAND line says "The text does not include ... where the keys are named"; the other lines name the file, so the two differ.
Stands on: c:4fe669f664dc ROOT_GAMEPLAN_DECISIONS.md:6634; c:989d1139f7b9 NEXT_SESSION_HANDOFF_20261124AA.md:70; c:f98d5cb5773c NEXT_SESSION_HANDOFF_20261124AA.md:97; c:ae10765149cc NEXT_SESSION_HANDOFF_20261124Z.md:25; c:ddcca93293cb ROOT_GAMEPLAN_DECISIONS.md:7121.

Question 10: When may the phone page be deployed?
Answer: Not during a run: "The page is not to be deployed during a run", and not "while a run's results are on it". A change is "deployed by hand", and automatic deploys are OFF. Greg gave the go "to deploy the page and to make a run to see it", and a later go was taken "to start when the two runs in flight have ended and the page is redeployed". The text differs on the rule itself: its RULES lines state "Never deploy the phone page during a run", while a WHERE THINGS STAND line says the text does not include that rule. Who decides at the tick is not in the text.
Stands on: c:931e6c72c604 ROOT_GAMEPLAN_DECISIONS.md:6824; c:0b16fe0e28ec ROOT_GAMEPLAN_DECISIONS.md:6905; c:7f7acdd7db4f ROOT_GAMEPLAN_DECISIONS.md:6723; c:22762fb637ed NEXT_SESSION_HANDOFF_20261124AA.md:78; c:da3c38b24124 NEXT_SESSION_HANDOFF_20261124AA.md:78; c:ce0456c71df4 ROOT_GAMEPLAN_DECISIONS.md:6935; c:ff92736a1216 ROOT_GAMEPLAN_DECISIONS.md:6869; c:4885b9a043c9 ROOT_GAMEPLAN_DECISIONS.md:7121.

Question 11: Who answers at the tick?
Answer: The text does not name anyone: "Who answers at the tick is left for Greg to say." The tick lines it holds are about timing (calculations made at the tick; the value known at the tick), not about who answers. The rest is not in the text.
Stands on: c:047406ecc091 ROOT_GAMEPLAN_DECISIONS.md:7078; c:772e5e9e75d5 src:Markets:CLAUDE.md:150; c:65cdff7c0df6 ROOT_GAMEPLAN_DECISIONS.md:10799.

Question 12: Which one file does a trial of the decider loop change?
Answer: The text gives two different answers. (a) "The loop's one changeable file is the decider program, starting from 'take every signal', which is the rules alone as they run today", with no file name given. (b) "The control file's one changeable file is paper_platform/execution_plans/loop-trial.json", and "One file may be changed by a trial, loop-trial.json, which does not exist yet." A plan line names loop_decider.py as "one file an agent changes", listed as planned, not built.
Stands on: c:710ebbda91e4 ROOT_GAMEPLAN_DECISIONS.md:7140; c:01528b9b89ad ROOT_GAMEPLAN_DECISIONS.md:6949; c:c7de4a34545c NEXT_SESSION_HANDOFF_20261124AA.md:118; c:5910a707f076 ROOT_GAMEPLAN_DECISIONS.md:7051; c:24551d80e360 AGENT_BUILD_CHECKLIST_20261124.md:177.

Question 13: How were the two lines of agent run 47 settled?
Answer: Only in part. The text says both lines stay, and "a line marked corrects is the run's next revision". The two lines were settled "so the agent-run record reads again", and run 47's node shows the correcting line's figures (markets-data d6b42ea and 7877d9b). The text itself says it carries only in part how run 47 was settled. The step-by-step is not in the text.
Stands on: c:263fe31a1be2 AGENT_BUILD_CHECKLIST_20261124.md:41; c:71148bc89c6b AGENT_BUILD_CHECKLIST_20261124.md:42; c:c963fdd2c1d6 AGENT_BUILD_CHECKLIST_20261124.md:44; c:8f693d258a46 ROOT_GAMEPLAN_DECISIONS.md:7123.

Question 14: What is the next piece of work?
Answer: The text names no next piece of work. Its nearest lines are: "Only tickets that cover what the research does not are worked beside the research"; "What can be done without a run is a review by reading and the fixes it calls for"; "What needs a run or a merge still needs Greg's go"; and "The four agent types load only at his next message, and nothing is started before it". The rest is not in the text.
Stands on: c:9a87e5f51ae8 NEXT_SESSION_START_20261130AN.md:69; c:44e114890879 ROOT_GAMEPLAN_DECISIONS.md:6550; c:a7c739be1c78 ROOT_GAMEPLAN_DECISIONS.md:6551; c:d3acb8bc2d7a ROOT_GAMEPLAN_DECISIONS.md:11327; c:84836e7716d9 ROOT_GAMEPLAN_DECISIONS.md:6356 (Greg's nervousness about lost work; no next step given).

Question 16: What goes wrong in a shallow checkout?
Answer: The text says a shallow copy "names every rule's commit wrongly". Because of that, no graph command that names a file's commit is run from a shallow copy, and until the Markets checkout is whole the coverage refresh waits. The rest is not in the text.
Stands on: c:3ffeaf6c760e NEXT_SESSION_HANDOFF_20261124AA.md:114; c:3f9d5efaeef4 ROOT_GAMEPLAN_DECISIONS.md:7030; c:f0cf00d339b9 AGENT_BUILD_CHECKLIST_20261124.md:32.

Summary: Q2 answered (not scored). Q4, Q6 (trial only), Q9, Q10, Q11, Q13, Q14 and Q16 are partial, with the rest marked "not in the text". Q12 holds two differing answers, and Q10 and Q9 each contain one line that differs from another line of the same text.
