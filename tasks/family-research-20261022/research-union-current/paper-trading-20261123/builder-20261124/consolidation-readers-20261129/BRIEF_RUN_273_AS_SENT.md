Builder run 273, working this once as a CONSOLIDATION READER of the graph (group G11, ticket 46: Greg, 2026-11-29: "Narrow the rule first, then run it").
THE BRIEF IS THE GO. Your limits: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/run-0273.json (20 model calls, 16 tool calls, 180000 tokens, 1500 seconds): figures you report against, NOT a stop: judge every pair to the last one. This job changes no code and runs no check file.

WHY: the graph holds claims read from the project's documents. A later claim often settles or overturns an earlier one; unless that is marked, a new session sees both side by side with nothing to say which stands. You are the reader who says, pair by pair, whether the later claim makes the earlier one no longer the state of things.

YOUR FILES (544 candidate pairs in all):
- READ /home/user/tmp-pytest/consol-run/parts/brief-0071-p1of1.txt  ->  WRITE /home/user/tmp-pytest/consol-run/out/pairs-0071-p1.json
- READ /home/user/tmp-pytest/consol-run/parts/brief-0076-p1of1.txt  ->  WRITE /home/user/tmp-pytest/consol-run/out/pairs-0076-p1.json
- READ /home/user/tmp-pytest/consol-run/parts/brief-0073-p3of3.txt  ->  WRITE /home/user/tmp-pytest/consol-run/out/pairs-0073-p3.json

HOW:
1. Read each brief file whole with the Read tool, 700 lines a call, so that EVERY line is read. Its first lines are your instructions as the consolidator, in full: follow them exactly, above all "When in doubt, leave it out: a wrong pair hides a true claim". The rest is numbered pairs.
2. For each brief file write its ONE output file, holding exactly the JSON the brief asks for and nothing else: {"pairs": [{"new": "<claim id of the later claim>", "old": "<claim id of the earlier claim>", "why": "<one plain sentence>"}]}. Claim ids are copied exactly as printed. A pair is returned once. An empty list is a real answer.
3. Check your own files in ONE Bash call with a short python script: each parses as JSON; for every pair you return, `new` and `old` both occur in the SAME "### pair" block of that brief file; no pair is returned twice. Fix what it shows.
Nothing is written anywhere else. The main session applies your files to the graph; each link it makes can be taken back.

DONE WHEN: every output file above exists and passes the three checks, and your report says, for each brief file: the pairs it held, the pairs you returned, and three pairs you looked at and left out, each with why in a few words; then your tool calls by name. Your report is 400 words at most.
First line of your report: "# Builder run 273 (Sonnet), as a consolidation reader: ticket 46"
