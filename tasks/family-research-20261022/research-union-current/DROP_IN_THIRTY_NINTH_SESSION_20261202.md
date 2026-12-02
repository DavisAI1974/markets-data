#run mattpocock-skills to stay focused and finish quickly

Thirty-ninth session. THERE IS NO START PAGE: the session starts from the graph and the decisions file. Everything is on branch
ccr-b719bb19-vz3udq of the three repositories (Markets tip 1a96302 or later; markets-data its tip; paper-trading-platform d7a4ea1).

READ FIRST, IN THIS ORDER: (1) `research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md`: THE ONLY FILE USED FOR RESEARCH RESULTS (my rules of
2026-12-01: everything in one place; nothing relitigated; a finding is a piece on its own AND a member of a stack; research may know what
comes after the tick, a test may not). (2) Markets `CLAUDE.md`, the standing rules of the research (THE FOUR JOBS first: START, DIRECTION,
HOLD, EXIT). (3) `root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Thirty-eighth session" to its end.

WHAT THE BUILD IS FOR: many options the agents pick from at the tick, nothing dropped, every decision recorded; the 32 rules are things to
build from; the rest is built by research on everything in THE DAILY FILES; many pieces stacked into fuller strategies, each kept with the
conditions it works in.

SET UP: put this session's branches on top of ccr-b719bb19-vz3udq. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the one
named branch>` and `git push origin HEAD:<this session's branch>`. NEVER a fetch or a pull without the branch's name (a bare fetch of
Markets filled the disk and took the machine down on 2026-12-02); NEVER `--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF
TRADE DAY 2023-10-18: it is the test, kept unseen. THE MACHINE: 15 GB of memory and about 250 GB of disk of which the checkouts take most:
a command that may peak over 4 GB runs alone (both locks: `flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock`);
read the free disk before anything that writes more than 1 GB. Three restarts of the container on 2026-12-02 (one not explained, one memory,
one the disk): commit records at once, and have agents commit their work as they go.

WHERE THE RESEARCH STANDS (the one file has it whole): the START run is made on the three research trade days (103,922 moves, each with its
line: every layer at the tick before a move's first step, both reads of the 20-second line, what is known later in afterwards files; S-12),
its laying (14.4 million lines for START, 3.6 million for DIRECTION), and the stacking at its second piece (ST-06, ST-07, AS CORRECTED): AT
THE TICK THE READINGS SAY WHICH WAY A MOVE GOES BEYOND WHAT SLID RESULTS GIVE (by how much is not settled until the stacking is made again:
see below); THEY DO NOT YET SAY WHETHER A MOVE GOES ON.
THE START RUN'S FILES ARE ON THE DAILY FILES (my word of 2026-12-02): each trade day's branch `root-rows-<trade day>`, folder
`afterwards/start-run/` (tips b0d4373, 83914d9, 50357fa). THE LAYING AND THE STACKING are on the machine only and are to be made again:
THE FIRST STACKING'S COUNT FOR DIRECTION WAS INFLATED (the move's own direction had been laid as a reading through the book lines' key field;
the one file's ST-07 is corrected in place: direction is still readable beyond the slid results, by about four to ten times, not thirty to
forty). Builder 916 WROTE THE MEND AND DID NOT PUSH IT: one check failed twice and it stopped, as its rule says (it expects four key-reason lines
in a listing and finds one: a gap in the mend or a wrong expectation, for a reviewer to say; no check is loosened). ITS CHANGE IS KEPT AS A
PATCH: `paper-trading-20261123/run-plans/briefs-s38-20261201/builder-916-unpushed-mend-of-the-key-fields-on-1a96302.patch` (apply on Markets
`1a96302` if the machine is new; its working copy was /home/user/wt/b916z). IT ALSO FOUND three more laid readings that are the move's own
direction by another name, one a kind (the trade leg under way's direction; the best bid's run direction; the best ask's run direction): set
aside for the DIRECTION job. FIRST THING: a builder finishes that mend with reviewer 912's read, pushes with every check run; then make the laying and
the stacking again (about 15 and 60 minutes, each heavy step alone on the machine), write ST-06 and ST-07 again from them, place both on the daily files, and ONLY THEN THE THIRD PIECE (my go
of 2026-12-02 stands: joint bases named, DIRECTION on the trade legs first; about a hundred joint bases is an hour of the machine).
THE CLOSE IS IN THE GRAPH: the one research file, the decisions of the thirty-eighth session, the standing rules and this drop-in were read by
eleven readers (runs 719 to 729: 2,683 claims written, 28 thrown out and kept with their reasons, the check: no breach). The one file's lines
changed after they read it (ST-07's correction, S-12's data line) are offered again by the next plan.

MY WORD FOR THIS SESSION (2026-12-02, at the close of the thirty-eighth): "So next session we need to dig into the 4 of 10 cases". THE RESEARCH
OF THIS SESSION IS THE TRADES THE STACKS DO NOT EXPLAIN, TRADE BY TRADE (the one file, N-17): Claude's reading of "the 4 of 10", mine to
correct at the start: where the pieces together put about six in ten right (the base of three at 200 ticks, ST-02: 285 of 466, 288 of 502,
262 of 446) and about seven in ten at best (ST-01), the other three to four in ten are the cases: each on its own line, with everything that
stood at its tick, to find what differs (the full book, the MBO messages, the other layers), nothing called random.

THE ORDER OF THE WORK:
1. THE READERS OF THE GRAPH'S OTHER HALF, on my go of 2026-12-02 ("Go for the readers in the next chat"): plan-read on a clean checkout
   from the branch tip (`--all-unread --max-bytes 15500 --pieces-per-reader 3`; 216 readers by builder 910's plan, the plan's own count is the
   one that stands), each reader's plan and limits in git before it starts, every reader audited, the take and the load through the driver.
   THEN THE MARK OF THE ONE FILE (G-ONE: `python3 -m tools.kgraph.research_home mark`), only after reviewer 911 has read Markets `4642599`
   (my words and decisions never marked; only measurements marked: 530 claims on the scratch copy).
2. THE AUDITS OWED for the thirty-eighth session's runs (`python3 -m tools.kgraph.auditor_called --data <markets-data>` names them): builders
   910, 916 and 918, reviewers 911 and 912, scout 917, and the readers of the session's close.
3. AFTER THE STACKING (the one file, N-16): each START lead (S-13 to S-17) against its slid counts; THE THIRD PIECE on joint bases named
   (Claude's lean, mine to say: the five named bases with the full-book readings that carry under no slide, DIRECTION on the trade legs
   first); the high slide on "the other quote running the same way"; starts against non-starts; then ONE STACK ACROSS THE FOUR JOBS for the
   same trade (N-14 c), which needs the START readings joined to the historic trades' starts.
4. WHAT IS OWED ON THE ONE FILE (its OWED list): the whole tables of 2026-11-30 an entry still names by lines only; the decisions file before
   its thirty-fifth session; a check that fails when a recorded finding names no entry; N-15 (the pre-birth readings of 2026-11-30 counted
   again with both reads of the line).
5. STILL MINE TO ANSWER, asked and not acted on: the rest of the afterwards questions (the START run is placed under `afterwards/start-run/`
   on my word; the older research files and the nine research branches are not settled); which of the
   not-held list is pulled (Claude's lean: options trades, statistics and definitions, under 20 cents; the status messages; the street
   estimate); how a text reaches claims for a task (Claude's lean: the claims of the things it names AND the claims that hold any of its own
   words, nothing ordered or cut); the decider packet's own cuts (Claude's lean: lifted, under my rule that limits are lifted); whether
   short lines under six words are read into the graph; whether following the earliest of two merges of a name is a ranking; the step for
   the 592 differing pairs as builder 484 wrote it; the 71 older commits no reviewer read.
6. NOT MENDED, NAMED: 2 checks of `test_ingest_artifacts` that test a token budget the text no longer has (to be written again); 2 of
   `test_auditor_called` (two older auditor reports' headings: runs 293 and 486); 1 of `test_stage3_proposer` (a trial listed and not
   recorded). The manifest entries of the thirty-eighth session's files (`python3 -m tools.kgraph.manifest_check --data <markets-data>
   --range 6f6200d2..HEAD`).

HOLDS: no run of any kind without my go. No Frankie, Granite, pod, swarm or token test. AWS is off limits. Nothing goes to the trunk without
my word. Paused by me: tickets 10, 29, the loop's run, Granite and Frankie. Ticket 47 last. You say when it is time for a new chat.
STILL MINE: the skip criteria and the loop's measure, after the research; where a CL rule's words and code differ; how the decider picks;
when the test on 2023-10-18 is made; ticket 42's real paced run, its token and the Pushover keys; whether more trade days are brought in.

Agent groups stay on their tickets until complete and are updated by message. Nothing of a builder's is pushed with a check unrun. A reviewer
of a research program checks that the labels are right, the figures are right, nothing falls away and 2023-10-18 is refused. Only test what
has changed or been added.
