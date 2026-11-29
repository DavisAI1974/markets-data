# decider_v2: the eleven claim files (ticket 39), PROPOSED, NOT YET REGISTERED ON THE REAL GRAPH

Written by builder run 319 (proposer). Page: `tools/decider/programs/decider_v2.md` (Markets, commit b719c6e...); program `tools/decider/programs/decider_v2.py` (code_commit 2527a9ac3bae17ef6ec61cbdf01a0ec336f73d4c).
Each file is a claim file for `python3 -m tools.kgraph.defend register`. Every quote in `rests_on` was cut BY SCRIPT from the file it names (CLAUDE.md and decider_v1.md of Markets at
23444fd4d709850ba00942579e1e796f23f6d5a3; rule files of the platform at 28d4dbb080ff462e1318bd825f0fd858838b91ef) and checked with the tool's own quote check by registering. Each file was tried on a scratch copy of the graph
(run:0119, the only reason being that run:0319 is not an AgentRun of the graph) and registered without a refusal (one refusal on inference-4c's first quote, fixed, then registered).

| file | page lines | what it is |
| --- | --- | --- |
| condition-4.json | 29-34 | divergence at the tick, by sign (the 20-second line at the signal's tick) |
| condition-5.json | 35-39 | the leader weakening: the line on the trade's side moved toward zero, not crossed |
| condition-6.json | 40-45 | the first level of the book leans against the trade |
| inference-4a.json | 48-49 | the 20-second line is the flow the divergence formula means |
| inference-4b.json | 50-51 | any negative aligned flow stands for "strong" (no figure carried) |
| inference-4c.json | 52-53 | the six rules (v1's seven without CL10) are the with-the-move rules |
| inference-5a.json | 54-55 | toward 0.5 is toward 0 on our scale; the line before the tick's trade is the earlier read |
| inference-5b.json | 56-57 | a with-the-move entry on a weakening leader is a ground to skip |
| inference-6a.json | 58 | book imbalance is the first level's sizes, one side against the other |
| inference-6b.json | 59 | the imbalance's direction is a ground to set aside a trade the other way |
| inference-7.json | 60-61 | with no ground the answer is take (Greg's to answer) |

## Where the page and the files differ
- Conditions 1 to 3 of the page are decider_v1's three that use no crypto figure, carried as code; they have v1's own claims (condition-1, -2, -3 and inference-1, -2, -3) and are not written again here.
- inference-4c: the CL10 ground is cut from its TRIGGER line "takes its second step while the dipole line stands on the" (the word OTHER is on the next raw line and the quote check is per whole line), with CL10's SIDE line "(With the price.)".
- Every cited ground names its commit; said_by says the file names no speaker.

## Not in a file
- The page's "What I left out" list (the 60-second dipole line, a number-bearing skip, exhaustion_prior_read, deeper levels, a mirror, lateness) holds no claim: nothing was built for them.
- The test file (tests/agent_program/test_decider_v2.py) states, in its head, that no real question carries a state yet: its states are named stand-ins added to real signal rows, not market data. That is not a claim file.
No MANIFEST.json entry was written: the writes are in this folder only.

reasoning_files listed in each claim: the page and this README.
