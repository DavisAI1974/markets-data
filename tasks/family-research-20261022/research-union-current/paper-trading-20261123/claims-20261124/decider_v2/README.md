# decider_v2: the fifteen claim files (ticket 39), PROPOSED, NOT YET REGISTERED ON THE REAL GRAPH

Written by builder run 319 (proposer). Page: `tools/decider/programs/decider_v2.md` (Markets, commit d66c259...); program `tools/decider/programs/decider_v2.py` (code_commit 1459049c3f9e685f5c8d23e1c804572160dd47a0; this replaces the first set, whose code_commit was 2527a9ac...).
Each file is a claim file for `python3 -m tools.kgraph.defend register`. Every quote in `rests_on` was cut BY SCRIPT from the file it names (CLAUDE.md and decider_v1.md of Markets at
23444fd4d709850ba00942579e1e796f23f6d5a3; rule files of the platform at 28d4dbb080ff462e1318bd825f0fd858838b91ef) and checked with the tool's own quote check by registering. Each file was tried on a scratch copy of the graph
(run:0119, only because run:0319 is not an AgentRun of the graph) and registered without a refusal after fixes (inference-4c once, a quote spanning two raw lines; inference-7a once, a quote of under six words that was then left out: CL10's column name `dipole_60s` is named in the claim's reason without a quote).

| file | page lines | what it is |
| --- | --- | --- |
| condition-4.json | 28-33 | divergence at the tick, by sign (the 20-second line at the signal's tick) |
| condition-5.json | 34-38 | the leader weakening: the line on the trade's side moved toward zero, not crossed |
| condition-6.json | 39-43 | the first level of the book leans against the trade |
| condition-7.json | 44-51 | the 60-second dipole line stands against the trade (CL11, CX01, CX02) |
| inference-4a.json | 55-56 | the 20-second line is the flow the divergence formula means |
| inference-4b.json | 57-58 | any negative aligned flow stands for "strong" (no figure carried) |
| inference-4c.json | 59-60 | the six rules (v1's seven without CL10) are the with-the-move rules |
| inference-5a.json | 61-62 | toward 0.5 is toward 0 on our scale; the line before the tick's trade is the earlier read |
| inference-5b.json | 63-64 | a with-the-move entry on a weakening leader is a ground to skip |
| inference-6a.json | 65 | book imbalance is the first level's sizes, one side against the other |
| inference-6b.json | 66 | the imbalance's direction is a ground to set aside a trade the other way |
| inference-7a.json | 67-68 | state:dipole (60 s) is the dipole line the rule texts name |
| inference-7b.json | 69-70 | CL11's sentence on a run and CX01/CX02's entries carry to the six rules' entries |
| inference-7c.json | 71-72 | a sign is enough, no figure carried |
| inference-8.json | 73-74 | with no ground the answer is take (Greg's to answer); was inference-7 in the first set |

## Where the page and the files differ
- Conditions 1 to 3 of the page are decider_v1's three that use no crypto figure, carried as code; they have v1's own claims and are not written again.
- inference-4c: CL10's ground is cut from its TRIGGER line (the word OTHER is on the next raw line) with its SIDE line "(With the price.)".
- Every cited ground names its commit; said_by says the file names no speaker.

## Not in a file
- The page's "What I left out" list holds no claim: nothing was built for it.
- The test file states in its head that no real question carries a state yet: its states are named stand-ins added to real signal rows, not market data.
No MANIFEST.json entry was written: the writes are in this folder only.

reasoning_files listed in each claim: the page and this README.

## ADDED 2026-11-29 (thirtieth session): SIXTEEN files, for the program at Markets `344ca08`

Everything above is builder run 319's text for the fifteen files at `1459049`; those files are kept as written in
`second-set-not-registered-20261129/`. The files in this folder now are the set that is registered:
- Builder run 343 (proposer of the change) changed the program on Greg's words of 2026-11-29 on no ground
  (Markets `344ca08`): it skips when it cannot read (no signal line, no state at the signal's tick, a packet that
  raises) and takes when the state is there and no condition speaks against the signal.
- `inference-8.json` is written again: with the state at the tick and no condition against, the signal stands and
  the answer is take. The table's line for it above ("with no ground the answer is take (Greg's to answer)") is
  the old statement.
- `inference-9.json` is NEW: the cannot-read skip.
- The other fourteen differ from run 319's files in `code_commit` (now
  `344ca080e392d9f9a30482603a8f00f6119c32fe`) and `artifact_sha256` (now
  `d9f44fae822071b4c50cf3f2862a3bd005c931896ab2bb77fbe43cf3322a2dc4`) and in nothing else (compared key by key
  by the main session); their statements are run 319's.
- Each of the sixteen was registered on a scratch graph by run 343 with no refusal.
The page is `tools/decider/programs/decider_v2.md` at Markets `9af42cb`.
