# Reviewer run 377 (Opus): ticket 45, reader two, tickets 03b, 13, 14, 15, 16, 18, 19, 21, 27, 30, 31, 46

Read-only. No check file and no pytest were run. The one command run was `python3 -m tools.kgraph.auditor_called --data /home/user/rec/markets-data --ticket NN` (it only reads), from /home/user/Markets, once for each ticket.
Repos as read: Markets branch tip `origin/ccr-57e9d43c-rwvpjl` = `eec56b1`. The Markets working tree HEAD is `080e5d3`, 4 commits behind that tip and 0 ahead (`git rev-list --left-right --count HEAD...origin/ccr-57e9d43c-rwvpjl` gave `0 4`), so auditor_called ran from the code at `080e5d3`. markets-data (/home/user/rec/markets-data) HEAD = `fb92152e`. Platform HEAD = `de2d342`.
Every commit id below was checked with `git cat-file -e <id>^{commit}` and `git show --stat --format='%h %cI %s'`. For Markets ids, "on tip" means `git merge-base --is-ancestor <id> origin/ccr-57e9d43c-rwvpjl` returned 0. For markets-data ids, "in HEAD" means the same test against HEAD. No id given in these twelve ticket files was missing.
All file:line references for Markets are at the tip, from `git grep -n ... origin/ccr-57e9d43c-rwvpjl`.
I did not open the earlier reviewers' reports or any other file under /home/user/out/review45/. I listed their file names only, with `ls`.

## Ticket 03b
(1) WHAT IT ASKED FOR
- What is missing: "Greg, 2026-11-24: "The per aud should have been called every run that we've done with the other 3 agents and hasn't been until now. Make that ticket 3b to make a file that makes sure that he's callled too". There are four agents. Through run 110 the performance auditor was given nothing: 110 runs of the scout, the builder and the reviewer (and the general agents of earlier sessions) went by with no audit of what they spent against what was told to him. Its first run is 111. Nothing makes the main session call it; it was left out by not being thought of, which is the same fault as the scout never being used (ticket 12)."
- Shown done by: "the rule in the three places named; the check command run on the real `agent-runs.jsonl`, printing no unaudited run of the scout, the builder or the reviewer from run 107 on, and naming truthfully the runs before 107 that only run 111's audit of the whole record covers; a check on the real record that a run line added with no auditor run naming it is listed and fails the command; the auditor's reports in git"

(2) WHAT IS IN GIT
- Markets commits `923a016`, `3a98333`, `df7e88c`, `120579e`, `781f0ac` and `d8ecd10` (2026-11-24, each subject "PROPOSED ... auditor_called ...") exist and are on the tip. So is the merge `74006f2`.
- markets-data commits `2a2d229f` (scout run 117 word for word) and `9a8f4047` (run 154's line) exist and are in HEAD.
- `tools/kgraph/auditor_called.py:244` `def main`. Lines 248-250 hold `--data`, `--ticket` and `--at`.
- The ticket's figures (39 checks; the COUNTS line `runs=154 not_audited=0 record_only=106 ...`) come from the main session's run at markets-data `9a8f404`, from Markets `74006f2`. I did not run them again.
- auditor_called `--ticket 03b` today: exit 0. Last line: `run 309 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0309.json ...`.

(3) WHERE THE TWO DIFFER
- The rule in three places:
  - `CLAUDE.md:19-20`, under `## Agent roles` at `CLAUDE.md:3`: "Every run of the scout, the builder and the reviewer is audited by the performance auditor, each run its own row".
  - `.claude/agents/frankie-performance-auditor.md:100`: "## Every run of the other three agents (Greg, 2026-11-24)".
  - markets-data `tasks/family-research-20261022/research-union-current/READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md:46`: "Every run of the scout, the builder and the reviewer is audited ...".
  - Evidence found for all three.
- The command printing no unaudited run from 107 on: the ticket's own record of the main session's run at markets-data `9a8f404` (`not_audited=0`). Today's `--ticket 03b` exit 0 is consistent. I did not run the whole-record command.
- Runs before 107 named truthfully: `record_only=106` in the same recorded line. The ticket file says they are audited "from the record alone, their transcripts were never kept".
- A check that a run line with no auditor naming it is listed and fails: `tests/agent_program/test_auditor_called.py:140` `def test_at_2a2d229_run_117_is_not_audited()`. Line 145 asserts `ac.main(["--data", str(root), "--at", "2a2d229"]) == 1`.
- The auditor's reports in git: `paper-trading-20261123/audits-20261124/` holds AUDIT_RUN_111, 116, 120, 124, 133, 139, 153 and 154, plus later ones.
- The file's own words, "WHAT THIS MARK DOES NOT SAY": "that the tool is on the trunk (it is PROPOSED code on the session's branch); that anyone audits the auditor's own runs; that runs 1 to 106 were audited from their transcripts".

(4) STANDING RULES
- This is tooling over the run record. No market data, no averaging and no trade day are involved.
- Nothing replaced, only added: the ticket file says "a correcting line cannot take an audit away". I found no breach in what I read.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 13
(1) WHAT IT ASKED FOR
- What is missing: "THE BUILDER DID NOT SHOW ITS DIFF FIRST. Its file says: show the diff and wait for the main session's go. Every builder brief today told it to write without waiting."
- Shown done by: "from here every builder returns its diff and writes only on the main session's go; the first such run is on record"

(2) WHAT IS IN GIT
- The ticket file gives no commit id.
- His word is in markets-data `root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md:8754` ("1. As is 2. Remove it 3. Do what is best ..."). Line 8756 reads "TICKET 13: "As is". DECIDED BY HIM: the brief stays the go; a builder does not show its diff and wait". Both lines are under the heading `## Thirtieth session` at line 8669.
- `.claude/agents/builder.md:14` still reads "2. Show the full change as a diff and wait for the main session's go before writing it."
- `git log --grep='^PROPOSED'` on the tip counts 158 commits.
- 25 files in markets-data `research-union-current` hold "THE BRIEF IS THE GO" (git grep -l). So do 5 of the 21 briefs in /home/user/out/briefs.
- auditor_called `--ticket 13`: exit 0. Last line: `run 208 | scout | claude-haiku-5-5 | ... reached: tokens_reported=281670 tool_calls=35 ...`.

(3) WHERE THE TWO DIFFER
- "every builder returns its diff and writes only on the main session's go": the file's own words are "the done-line as written ... is NOT what is done; no builder returns its diff first, on his word".
- "the first such run is on record": none exists. The ticket was closed on his word "As is" (DECISIONS:8754-8756).
- `builder.md:14` contradicts the practice that is in force. The ticket file says that line "is left as it is" and that the change is "his to say".

(4) STANDING RULES
- No research calculation is involved. Nothing replaced: builder.md is unchanged.

(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "every builder returns its diff and writes only on the main session's go; the first such run is on record" (closed on his word "As is" instead)

## Ticket 14
(1) WHAT IT ASKED FOR
- What is missing: "THE REVIEWER HAS NOT READ THE FINAL DIFF. Its file says: the final diff before it goes to Greg or Codex. The platform's third read was stopped before it returned; everything built in Markets today has been read by no reviewer."
- Shown done by: "the reviewer has read the platform change as it stands and everything built in Markets today; each finding is fixed with its commit or listed as open"

(2) WHAT IS IN GIT
- Markets `547e59b` (2026-11-24, "The packet carries the data depth ..."), `30e11e5` and `b266cd9` (2026-11-29, both "PROPOSED ... ticket 14") exist and are on the tip.
- Platform `28d4dbb` ("Third review fixes 1 to 10 ...") exists and is in platform HEAD `de2d342`.
- The reviewer reports are in `reviews-20261124/`: REVIEW_RUN_182_TICKET_38.md, REVIEW_RUN_183_TICKET_14.md, REVIEW_RUN_231_TICKET_14_PLATFORM_CHANGE.md and REVIEW_RUN_233_TICKET_14_REST_OF_PIECE_6.md. Run 182's report carries ticket 38 in its name.
- The builder reports are in `builder-20261124/`: BUILDER_RUN_238/242_TICKET_14_PLATFORM.md, BUILDER_RUN_246_TICKET_14_MARKETS_SIDE.md and BUILDER_RUN_298_TICKET_38_THE_ONE_PASS.md.
- The counts (test_decider.py 50, test_known_at.py 9, test_live_platform.py 9) are the main session's run at Markets `b266cd9`. test_decider_loop.py 30 is builder run 298's count. I did not run any of them again.
- auditor_called `--ticket 14`: exit 0. Last line: `run 344 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "the reviewer has read the platform change as it stands": REVIEW_RUN_231 exists, named for the platform change.
- "and everything built in Markets today": REVIEW_RUN_182 and 183 exist. REVIEW_RUN_233 covers the rest of piece 6.
  - Which files "today" covers rests on the ticket's own list of pieces 1 to 6. I did not read the reports to check their coverage against Markets' commits of 2026-11-24.
- "each finding is fixed with its commit": `30e11e5` and `b266cd9` are on the tip. The platform fixes are described as builder runs 238 and 242 on the platform's branch, and the ticket file gives no platform commit id for them.
- "or listed as open": the five are listed in the ticket file.
- The file's own words: "the five listed as open are open; the final diff "before it goes to Greg or Codex" is read again whole at the end (ticket 45)".

(4) STANDING RULES
- No made-up data: the ticket file lists as open "Invented market inputs in the platform's `test_answers.py` (from run 231; needs real records of a kept paper run)". That is a made-up-data case the ticket file itself names, and it is not fixed.
- No crypto-era rules: "`decider_v1` uses the crypto-era figure [figure deleted]" is named and on the sheet, not fixed.
- After-the-fact kept out of what a decider reads: open item 5, "Whether `settlement` in the state's tick is after-the-fact for an earlier signal of the same trade day", is undecided.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 15
(1) WHAT IT ASKED FOR
- What is missing: ""Four agents in total; no more." This session also used general agents as readers, a consolidator, a test reader and a writer."
- Shown done by: "his word on record; the roster used from then on matches it"

(2) WHAT IS IN GIT
- markets-data `e8f083cf` (auditor runs 215 to 220) exists and is in HEAD.
- Markets `793c5af` exists and is on the tip. Its subject is about ticket 38 point 5: it is the checkout the command was run from, not work for this ticket.
- Greg's words are on record in three places:
  - `ROOT_GAMEPLAN_DECISIONS.md:7414` opens the entry ("THERE ARE FOUR AGENTS (Greg, 2026-11-24 ..."). The words "There's 4 agents!" are on line 7415, not 7414 as the ticket gives.
  - `READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md:30`.
  - "No general agents" is not in the decisions file (count 0). It is in `NEXT_SESSION_START_20261124AD.md:35`, `..._20261129AE.md:59` and `..._20261129AF.md:14`.
- auditor_called `--ticket 15`: exit 0. Last line: `run 220 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "his word on record": DECISIONS:7414-7415 and the start pages above.
- "the roster used from then on matches it":
  - The ticket gives the whole-record command's section (3) (26 runs outside the roster, the last run 108) for runs 109 to 220, on markets-data `e8f083c`.
  - I did not run the whole-record command. Runs 221 to 376 are not in the ticket's evidence.
  - Run plans exist for every run 116 to 376 (see ticket 18). I did not read their agent fields.

(4) STANDING RULES
- No research calculation is involved.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 16
(1) WHAT IT ASKED FOR
- What is missing: "Retiring the three `aws-*` agent files and the `aws-mcp` entry (stage 1): not done; his to say."
- Shown done by: "his word on record; done or left as he says"

(2) WHAT IS IN GIT
- Markets `9add5dd` (4 files, 3+/138-), merge `9ac0ea5` and `21b358f` (`.mcp.json`, 10 deletions) exist and are on the tip.
- At the tip, `.claude/agents/` lists builder.md, frankie-performance-auditor.md, reviewer.md and scout.md only. `.mcp.json` has 0 lines that match "aws".
- `CLAUDE.md:337` reads "The three AWS agents (...) were retired on ...".
- `builder.md:35` and `reviewer.md:18` still name aws-mcp, as tools that are forbidden. The ticket says this is left as it is.
- His words: DECISIONS:8578 ("16 retire the 3", under `## Twenty-ninth session` at line 8499) and DECISIONS:8754/8758 ("2. Remove it").
- auditor_called `--ticket 16`: exit 0. Last line: `run 342 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "his word on record": the two decisions lines above.
- "done ... as he says": the three files are gone at the tip (9add5dd) and the aws-mcp entry is gone (21b358f).
- The file's own words: "the commit is marked PROPOSED and no reviewer has read it: it is in the final read (ticket 45). Nothing is on the trunk."

(4) STANDING RULES
- Nothing replaced, only added: three files and one config entry were removed, on his recorded word.
- The ticket file adds that the old last sentence of the CLAUDE.md bullet ("The Frankie role agents live on `ccr-d2f8f826-iefeah-frankie`") "went with the rewrite, which the brief did not ask for by name". That is a removal beyond his words, named by the file itself.
- AWS: the change removes an AWS dependency and adds none.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 18
(1) WHAT IT ASKED FOR
- What is missing: "NO RUN HAD ITS BUDGET WRITTEN IN A PLAN BEFORE IT STARTED. The plan: max model calls, sub-agents, concurrent workers, tool calls, tokens, wall clock, retries and graph writes, in the run's plan JSON, and on running out the run returns what is done, what is open and why it stopped. Today a token figure was told to Greg in chat; nothing held a run to it (one test run passed its figure unnoticed until it ended)."
- Shown done by: "before each run a plan holds the eight limits; a run that reaches one stops and returns what is done, what is open and why"

(2) WHAT IS IN GIT
- Markets commits exist and are on the tip: `dfb5879`, `313c7da`, `d7962d0`, `643ca97`, `344e3e6`, `8be5038`, `f9b1920` and `ac505d6` (all PROPOSED, run_plan / run_record), plus `4b745fe`.
  - `4b745fe`'s subject is about the reads check: it is the checkout the command was run from.
- markets-data `3a0c50ad` exists and is in HEAD.
- `tools/kgraph/run_plan.py:441-442` reads `for v in ("write", "brief", "check"): s = sub.add_parser(v)`.
- `run-plans/` holds run-0114.json to run-0387.json. No run from 116 to 376 lacks a plan file (a loop over the folder).
- My own plan, run-0377.json, holds the eight limits.
- The counts (26 at the third read, 32 by run 187, 38 by run 194's report) are reviewer and builder runs' counts. I did not run them again.
- auditor_called `--ticket 18`: exit 0. Last line: `run 284 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "before each run a plan holds the eight limits": run_plan.py:441 and the run-plans folder.
- Whether each plan was in git before its run's first timestamp rests on the auditor's rows. I did not read them.
- "a run that reaches one stops and returns what is done, what is open and why": the file's own words are "THE SECOND HALF OF THE LINE ... IS REPLACED BY HIS WORD OF 2026-11-29 ... Code never could stop a run at a limit".
- My plan `run-0377.json` still carries `"on_reaching_a_limit": "the run stops and returns what is done, what is open and why it stopped"`. Its `note` field says "the limits are figures it reports against, not a stop". The two fields of one plan say opposite things.
- Open for the main session (the file): `check --run 128` exits 1 on 2,314.5 s against 1,800.

(4) STANDING RULES
- No research calculation is involved.

(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "a run that reaches one stops" (replaced by his word of 2026-11-29)

## Ticket 19
(1) WHAT IT ASKED FOR
- What is missing: "AGENT RUNS ARE NOT RECORDED AS THE PLAN ASKS. It asks for the model, input tokens, output tokens, wall clock and outcome. Recorded: the harness's one total, the model by its short name; ten stopped runs have no figure; runs 99, 100 and 101 are not recorded yet."
- Shown done by: "each run's record has the exact model, input tokens, output tokens, wall clock and outcome; today's runs filled in from their own transcripts, the stopped ones too"

(2) WHAT IS IN GIT
- Markets `5c5ceb8`, `35bad34`, `29a5123`, `bdf4c01`, `8ba9c2e`, `a210df1` and `2c7c453` exist and are on the tip.
- markets-data `090116cc`, `65baee9c` and `b07d4109` exist and are in HEAD.
- `tools/kgraph/run_record.py` registers the subcommands `figures` (line 533), `append` (534), `report` (541), `keep` (544) and `missing` (547).
- Lines 248-249 refuse a second line without `--corrects`. Line 264 takes the earlier line when correcting.
- `run_record missing` (lacking nothing for runs 107 to 244) was the main session's run at markets-data `3a0c50ad`. I did not run it again.
- auditor_called `--ticket 19`: exit 0. Last line: `run 284 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "exact model, input tokens, output tokens, wall clock and outcome": the run_record verbs above. The figures rest on the recorded `missing` output at `3a0c50ad`.
- "today's runs filled in from their own transcripts": the correcting lines are in `090116cc`. The ticket file puts the faults right in `8ba9c2e`, `a210df1`, `2c7c453` and `b07d4109`.
- "the stopped ones too": the ticket says "a run stopped before its first reply takes its plan's model, with a note" (ac505d6, ticket 18's list).
- The file's own words: "runs 1 to 106 have no kept transcript (84 lack the exact model, 106 lack input and output tokens, 30 lack wall clock). They stay as they are".
- Runs 245 onward are not in the stated evidence.

(4) STANDING RULES
- Nothing replaced, only added: `65baee9c` ("the session value on the seven correcting lines for runs 107 to 113 put right in place, on Greg's ...", 24+/7-) changed record lines in place, on his word, once.
- `b07d4109` (2+/1-) restored run 179's first line, which had been changed in place earlier.
- Both in-place changes are named by the ticket file.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 21
(1) WHAT IT ASKED FOR
- What is missing: "The record's first users (the build plan workbook's Experiment Arms sheet, the experiment orchestrator's steps, the dipole teacher arms D0 to D5): not seen in the record this session; not verified."
- Shown done by: "the experiment record read for the workbook's arms, the orchestrator's steps and the teacher arms D0 to D5; what is there and what is not, each named"

(2) WHAT IS IN GIT
- markets-data `4233bd28` (auditor runs 176 to 178) exists and is in HEAD.
- `reviews-20261124/REVIEW_RUN_164_TICKET_21.md` and `scout-20261124/SCOUT_RUN_150_TICKET_21.md` exist. I listed them and did not read them.
- auditor_called `--ticket 21`: exit 0. Last line: `run 176 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "the experiment record read": reviewer run 164's report is in git.
- "what is there": the ticket file has 15 nodes, `platform-run` 6, `rule-version` 5, `paper-run` 3 and `measure` 1.
- "what is not, each named": the ticket file has no node for the workbook arms, none for the orchestrator's series and survivors steps, and none for D0 to D5.
- I did not run `exp_dag log` again.

(4) STANDING RULES
- A read only. The ticket says the record's three files had the same sha256 before and after.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 27
(1) WHAT IT ASKED FOR
- What is missing: "Merging names (Sonnet resolution) was not run on today's 1,547 new claims."
- Shown done by: "names merged on today's new claims, each merge its own line that can be taken back"

(2) WHAT IS IN GIT
- markets-data `a7ea3e9a`, `04aead1e` and `3b63c78a` exist and are in HEAD.
- Markets `4f91af3` exists and is on the tip. Its subject is about manifest_check: it is the checkout the command was run from.
- `graph/edges/RESOLVED_TO.jsonl` has 82 lines at `a7ea3e9a~1` and 109 at `a7ea3e9a` (+27).
- `a7ea3e9a` stat: RESOLVED_TO +27, Task.jsonl +33, PRODUCED +60, MANIFEST.json 9+/9-. Every file other than MANIFEST has additions only.
- `claims-20261124/` holds MERGES_BRIEF_RUN_248_TICKET_27.txt and MERGES_RUN_248_TICKET_27.json.
- `tools/kgraph/resolve.py:375` registers `undo` ("take back one merge (RESOLVED_TO) ...; nothing is deleted").
- auditor_called `--ticket 27`: exit 0. Last line: `run 249 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "names merged on today's new claims": 27 merges applied over a brief that covers all 2,694 claims, so it includes the 1,547.
- "each merge its own line": +27 RESOLVED_TO lines.
- "that can be taken back": resolve.py:375.
- The 33 below the 0.9 cutoff are +33 Task lines. That is a reducer confidence cutoff, which is allowed, and each held item is recorded.

(4) STANDING RULES
- Nothing dropped: 60 returned = 27 applied + 33 held as Tasks, by the stat counts.
- The ticket says "about 40 more it left out as unsure". Those were never returned by the resolver, so they are not in the graph as held items. I did not check whether they appear anywhere.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 30
(1) WHAT IT ASKED FOR
- What is missing: "The graph's own count of documents read is stale (its refresh waits on the Markets checkout's history), and the handoff's commands for the real graph (`extract recheck`, `platform_scope mark`) were not run today."
- Shown done by: "the count of documents read refreshed; `extract recheck` and `platform_scope mark` run on the real graph; what each printed"

(2) WHAT IS IN GIT
- Markets `9ac0ea5` and `d6b9fbd` exist and are on the tip.
- markets-data `b21156e3`, `f2530c86`, `9ca710bc` and `72506b2c` exist and are in HEAD.
- `9ca710bc` stat: 15 files under graph/, 1,065+/42-. Every file other than MANIFEST.json has additions only (the per-file insertions outside MANIFEST sum to 1,023; MANIFEST has 84 changed lines = 42+/42-).
  - Evaluation.jsonl +60 and EVALUATES +60 match `"marks_written": 60`.
- The suite counts on scratch `72506b2c` are the main session's runs. I did not run them again.
- auditor_called `--ticket 30`: exit 0. Last line: `run 176 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "count refreshed": the printed coverage line is in the ticket.
- "run on the real graph": commit `9ca710bc`.
- "what each printed": in the ticket file.
- The file's own words: "the whole suite was run on the scratch copy, not again on the real graph after the write; `test_ingest_artifacts.py` has four failing checks on the data as it stands".

(4) STANDING RULES
- Nothing replaced: the graph files are additions only, apart from MANIFEST.
- The 60 marks are Evaluation nodes beside their claims, and no claim was changed (Claim.jsonl +16 are the second decider's claims, by the ticket).

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 31
(1) WHAT IT ASKED FOR
- What is missing: "Whether the files added to markets-data today have their MANIFEST.json entries: not checked."
- Shown done by: "every file added to markets-data today has its MANIFEST entry, or the ones that do not are named"

(2) WHAT IS IN GIT
- Markets `703e77c`, `60f8086`, `5a9579d`, `20c13a1`, `cd19085` and `6b99c04` exist and are on the tip.
- markets-data `557a3b05`, `84439dbd` and `ef6f54ba` exist and are in HEAD.
- `tools/kgraph/manifest_check.py:3` gives the usage `--data ... --range <A>..<B>`. Line 151 registers `--range`.
- REVIEW_RUN_174/186/193_TICKET_31.md exist.
- The 142 and the 25 checks are from reviewer run 193. I did not run them again.
- auditor_called `--ticket 31`: exit 0. Last line: `run 205 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- "the ones that do not are named": the 142 are named by the command over `557a3b0..84439dbd`, by run 193's record.
- The file's own words, "LEFT OPEN": "whether the paper-trading folder gets its own manifest" (his) and the 398 entries that use other keys.
- The range ends at 2026-11-24 18:11 (`84439dbd`). Files added after it are not in the evidence.

(4) STANDING RULES
- MANIFEST.json for data: 142 added files have no manifest entry. The ticket names this as the answer, and it is not a fix.
- The command itself "gives no verdict".

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 46
(1) WHAT IT ASKED FOR
- What is missing: "Greg, 2026-11-24: "we just have toncome up with a solution to stop that vonsolidation drift. Make it a tciket to fix it". Today the pass that finds a later claim standing over an earlier one was run once, by hand (32 links). Every new read adds claims, and nothing runs the pass again, so the graph drifts back to old and new claims side by side with nothing to say which stands. That is what misled a fresh agent in both of today's tests."
- Shown done by (box 1): "one command that, given a read just loaded, writes the brief of candidate pairs for that read's claims only (not the whole graph again); the pairs applied through the existing later-over-earlier command, each with its reason and its run; a count, from the graph itself, of claims not yet through the step, which is zero after the step runs; the reader's manual says a read is not finished until the step has run; a check on the real graph that a claim added after the last pass is listed as not yet consolidated"
- Shown done by (box 2): "The date fault that refused a true pair today (a folder's date read as the document's) cannot return: a check holds it"

(2) WHAT IS IN GIT
- Markets `886dbf7`, `56f1ecb`, `88b049b`, `d2715be`, `adc2f7b`, `4f0757c` (merge), `7b667d7`, `ee1c5f1` and `141af10` exist and are on the tip.
- markets-data `05f329a9`, `5cecf2d3` and `469919a3` exist and are in HEAD.
- `tools/kgraph/consolidate.py` registers `brief` (line 342), `apply` (346) and `status` (350).
- `graph/edges/SUPERSEDES.jsonl` has 32 lines at `05f329a9~1` and 81 at `05f329a9` (+49).
- `05f329a9` stat: SUPERSEDES +49, PRODUCED +29, Task +15, MANIFEST 9+/9-.
- `consolidation-readers-20261129/` holds 15 APPLY_read files and HELD_PAIRS_NOT_APPLIED.json. REVIEW_RUN_277_TICKET_46_THE_78_PAIRS.md exists.
- `tools/README_AGENT_PROGRAM.md:95-104` holds step 6 and "A read is NOT finished until `python3 -m tools.kgraph.consolidate status` shows it "through the step"".
- `tests/agent_program/test_consolidate.py` holds:
  - line 35: `GRAPH_COMMIT = "469919a3"`
  - line 40: the graph taken by `git archive`
  - line 229: `test_the_date_fault_cannot_return_supersede_reads_the_files_date_not_the_folders`
  - line 266: `test_a_claim_added_after_the_last_pass_is_listed_as_not_yet`
  - line 488: `test_the_real_graph_counts_add_up_...`
- The figures "16 passed" (builder run 244, Markets `141af10`) and `status` `not_yet=0` are recorded runs. I did not run them again.
- auditor_called `--ticket 46`: exit 0. Last line: `run 285 | frankie-performance-auditor | ...`.

(3) WHERE THE TWO DIFFER
- The one command for a read's brief: consolidate.py:342.
- Applied through the later-over-earlier command with reason and run: +49 SUPERSEDES at `05f329a9`. The 15 APPLY files name each pair's reader run and the reviewer's mark (by the ticket; I did not read the files).
- The count from the graph, zero after the step: recorded `status` line. Not run again.
- The manual: README_AGENT_PROGRAM.md:95-104.
- The check on the real graph: test_consolidate.py:266, on the real graph at `469919a3` copied by `git archive` (lines 35 and 40).
- Box 2: test_consolidate.py:229.
- A difference inside the ticket file itself:
  - The DONE section says "The one reviewer read of the code was run 209 (twenty-sixth session) ... the builder passes are runs 213, 224, 244".
  - The state section of the twenty-sixth session says "read once (reviewer run 202), and the ONE builder pass on that read begun (runs 209 and 213 ...)".
  - `reviews-20261124/` holds REVIEW_RUN_202_TICKET_46.md and no REVIEW_RUN_209 file.

(4) STANDING RULES
- Nothing dropped: 56 marked A = 49 applied + 7 refused by the order rule (kept on their read's Task). The 22 held are in HELD_PAIRS_NOT_APPLIED.json. The 1 marked C is not accounted for in either list in the ticket file's own words (56 + 21 + 1 = 78, and "22 held" is given against 21 B).
- Nothing replaced: the graph edits are additions only, apart from MANIFEST.
- The candidate rule narrowed from 16,679 to 10,177 pairs. The ticket says the pairs the older rule would also have proposed "are counted at the brief's foot by reason, and `brief --wide` lists them all" (README:95-104). So they are counted, not silently dropped.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Speculation (labelled)
- Ticket 46: SPECULATION: the "22 held" against "B (hold) 21, C (not shown) 1" suggests the C pair was held with the 21. I did not open HELD_PAIRS_NOT_APPLIED.json to confirm.
- Ticket 46: SPECULATION: "reviewer read of the code was run 209" in the DONE section may be a slip for 202.
- Ticket 15: SPECULATION: line 7414 versus 7415 is the entry's first line versus the quoted words' line, not a wrong pointer.

## Open after this read
- For a builder:
  - `.claude/agents/builder.md:14` still says to show the diff and wait. This is ticket 13, his to say.
  - My plan's two fields (`run-plans/run-0377.json`, `on_reaching_a_limit` against `note`) say opposite things. The plan writer is `tools/kgraph/run_plan.py` (the `write` verb, line 441). I did not locate the line that writes `on_reaching_a_limit`.
- For the main session:
  - Ticket 46's DONE section names run 209 as the reviewer read, while its own state section and `reviews-20261124/` name run 202.
  - Ticket 46 gives 22 held against 21 B plus 1 C.
  - Ticket 15's evidence covers runs 109 to 220 only.
  - Ticket 31's range ends at `84439dbd`.
  - Ticket 19's evidence covers runs 107 to 244.
  - The Markets working tree is 4 commits behind its branch tip.
  - Ticket 14's platform fixes (runs 238, 242) carry no platform commit id in the ticket file.
- What code cannot hold, as the ticket files say:
  - stopping a run at a limit (18)
  - runs 1 to 106 have no transcripts (03b, 19)
  - the order of two same-day lines in two files (46)
  - the workbook and D0 to D5 do not exist in either repository (21)

Tool calls of this run, by name: Bash 11 (this write included), Read 1. SubagentHandback 1 follows.
