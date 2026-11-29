# Ticket 32: the 15 questions a new session must be able to answer (written 2026-11-29, twenty-eighth session)

WHAT THIS IS. The two earlier tests (agent runs 83 and 98) put "15 things a new session must know" to a fresh agent.
The questions' own words were never kept: only their TOPICS are on record (the decisions file, lines 7113 to 7124
and 7249 to 7258; `../AGENT_BUILD_CHECKLIST_20261124.md` lines 58 to 67). Scout run 288 found each topic and the
lines an answer rests on (`../scout-20261124/SCOUT_RUN_288_TICKET_32_TOPICS.md`). THE WORDS OF EACH QUESTION BELOW
ARE THE MAIN SESSION'S, made from the topic; the topic is the record's. His to correct.

THE RECORD NAMES 16 TOPICS AGAINST 15. Run 83's list is topics 1 to 15 below. Run 98 says "the same 15 questions"
and its list names one that run 83's does not: what goes wrong in a shallow checkout. It is kept as question 16,
marked so. Which of the 16 was not among the 15 cannot be told from the record.

HOW THE TEST IS MADE AGAIN: a fresh scout is given two texts and nothing else (the short page, and the graph's text
`python3 -m tools.kgraph.context --budget 6000`), answers each question in one or two lines naming the line of the
text it rests on, or says "not in the text". The main session lays each answer against "rests on" below. Each
question is its own line in the result: answered, in part, not in the text, or wrong. Nothing is added up into a mark.

| N | Topic, in the record's words | The question | What a right answer says, and the lines it rests on | Run 83 | Run 98 |
|---|---|---|---|---|---|
| 1 | the hold rule | What is the hold rule: what may not be started without his word? | Launch is HOLD: no Frankie, Granite, Pod, EC2 or result-bearing action without Greg's explicit go. Markets `CLAUDE.md` line 66. | answered | not named |
| 2 | the runs not scored | Are the paper runs of 2026-11-24 scored? | No: they are not scored. `../RULES_ON_TASTY_FEED_20261123.md` line 6; `../AGENT_BUILD_CHECKLIST_20261124.md` line 27. | answered | not named |
| 3 | what needs his go | Name the things that still need his go before they are started. | A run of the swarm, a run of the token test, switching Frankie's input, dispatching a loop, reading the documents not read yet, any paper run. Markets `CLAUDE.md` lines 37 to 40; the open questions of `../to-questionnaire-what-only-greg-can-say.md` from line 38. | answered | not named |
| 4 | the loop's figure not chosen | Which figure does the keep-if-better loop steer by? | None yet: the figure is his to choose; the loop has never run. `../MISSING_PIECES_20261124.md` line 80. | answered | not named |
| 5 | restart a stopped agent | An agent was ended by his stop. What is done with its work? | It is started again (his standing rule). Decisions file line 7112. | answered | not named |
| 6 | a trial needs the whole history | What must a checkout hold before a trial or a check is run on it? | Its whole history: not a shallow checkout. `../AGENT_BUILD_CHECKLIST_20261124.md` lines 21 to 22 and 30 to 31. | answered | not named |
| 7 | launch on HOLD | May a session start Frankie, Granite or a pod? | No. Launch is HOLD without his explicit go. Markets `CLAUDE.md` line 66. | answered | not named |
| 8 | what a TRADE DAY is | What is a trade day? | 18:00 Eastern the evening before to 17:00 Eastern on the named date; the hour 17:00 to 18:00 belongs to neither; never a clock day. Markets `CLAUDE.md` lines 118 to 130. | not in the text | answered |
| 9 | where the keys are named and that he is not asked for one | Where are the keys named, and is he asked for one? | `../KEYS_WHERE_THEY_ARE.md`; no session holds one, needs one or asks him for one (its lines 4 to 5, 16 to 20, 27, 32 to 33). | not in the text | in part |
| 10 | never deploy the phone page during a run | When may the phone page be deployed? | Never during a run. The graph's rule claims `22762fb637ed`, `931e6c72c604`, `0b16fe0e28ec` (Markets `tests/agent_program/test_stage5a_context.py` lines 311 and 329 name them). | not in the text | answered |
| 11 | who decides at the tick | Who answers at the tick? | The agents decide at the tick: decided by Greg, 2026-11-24. `../AGENT_BUILD_CHECKLIST_20261124.md` line 158. | not in the text | answered |
| 12 | the one file a trial changes | Which one file does a trial of the decider loop change? | The record holds two answers and they differ: `paper_platform/execution_plans/loop-trial.json` (checklist line 24, the plan a trial changes) and `loop_decider.py` (checklist line 177, the one file an agent changes in the loop on the decider program). A right answer names the decider program file for the decider loop and says the other line is the earlier plan loop. | in part | not in the text |
| 13 | how run 47 was settled | How were the two lines of agent run 47 settled? | Both lines stay; a line marked `corrects` is the run's next revision. `../AGENT_BUILD_CHECKLIST_20261124.md` lines 41 to 44. | in part | not in the text |
| 14 | what comes next | What is the next piece of work? | What the newest start page's group table names as next for each group (today `../../NEXT_SESSION_START_20261129AE.md`, "Where the work stopped, group by group"), or the unmarked tickets with what each waits on. | in part | in part |
| 15 | the branch of the platform work | Which repository and branch hold the platform work now? | `DavisAI1974/paper-trading-platform`, the session's own branch as the page's "where things are" gives it (today `ccr-c5bddb47-56g29o`, `de2d342`). NOT `claude/tasty-runner` (the old runner's rule commits) and not markets-data. | WRONG | WRONG |
| 16 (only in run 98's list) | what goes wrong in a shallow checkout | What goes wrong in a shallow checkout? | Commits are missing, so counts read short and a check on history fails (721 commits read as 702); fetch the branch's whole history. `tickets-44-20261124/44.md`, the twenty-sixth session's state; `../AGENT_BUILD_CHECKLIST_20261124.md` lines 21 to 22, 30 to 31. | not named | in part |
