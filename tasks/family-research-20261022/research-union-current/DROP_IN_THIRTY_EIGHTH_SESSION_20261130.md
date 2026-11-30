#run mattpocock-skills to stay focused and finish quickly

Thirty-eighth session. THERE IS NO START PAGE: the session starts from the graph and the decisions file (my word of
2026-11-30: "build graph instead of handoff"). Everything is on branch ccr-e06e2ba0-esr681 of the three repositories.

WHAT THE BUILD IS FOR (read the agent build plan for its intent and advantages, not its build steps): many options the
agents pick from at the tick, nothing dropped, every decision recorded; the 32 rules are things to build from and the
rest are built by research on everything in the daily files. The dipole is one piece; what we look for is many pieces
acting together, combined into fuller strategies, each kept with the conditions it works in.

SET UP: put this session's Markets, markets-data and paper-trading-platform branches on top of ccr-e06e2ba0-esr681
(Markets bdb2c55, markets-data its tip, platform d7a4ea1). Fetch that one branch of each; never every branch of
Markets. NEVER fetch into markets-data with --filter=blob:none. In the platform checkout also fetch by name
codex/strategy-trades-and-mbo-capture and claude/tasty-runner. Fetch by name into a bare copy THE DAILY FILES of the
three research trade days: root-rows-20231002 (8c63526e), root-rows-20231003 (596e4e66) and root-rows-20231017
(5770e6d0); each holds afterwards/ with the research of the thirty-sixth and thirty-seventh sessions. NEVER FETCH OR
OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen.
READ, in this order: the eight files of frankie_handoff_20261123_2/ (the overall description is what matters); Markets
CLAUDE.md, "Standing rules of the research", whole; markets-data
tasks/family-research-20261022/research-union-current/THE_RESEARCH_PROCESS_COMBINING_20261130.md whole (sixteen
steps); the decisions file (root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md) from "## Thirty-seventh session" to its
end; paper-trading-20261123/BRIEF_STANDING_20261124.md whole. Then build the session's text from the graph and read
every part: python3 -m tools.kgraph.context --data <markets-data> --platform <platform> --task "<the task>"
--part-bytes 60000 --out <file> (no budget, nothing cut; this program was changed at the end of the last session and
its check file was not seen passing: run tests/agent_program/test_stage5a_context.py first and say what it shows).
Say in the first message which Pocock skills are in the list and whether paper-trading-platform has push access. The
four agent types load only at my next message.

TWO NAMES, NEVER ONE FOR THE OTHER: THE DAILY FILES are the stored files of a trade day on its root-rows branch; THE DAILY
EXCEL SHEETS are real Excel files (none is written now). The daily files are the one record; ALL RESEARCH DATA LIVES
WITH THE DAILY FILES, in one place.

THE ORDER OF THE WORK:
1. THE REASONS, NOT ONLY THE PATTERNS. We start finding why these things happen: the markers that make the
   difference, so we can read what a trade is going to do. Open with an INVENTORY in two lists: every kind of thing
   that could be a marker and is held in the daily files now (by column name: the tape, the full book, the MBO
   messages, every calculation's columns, the 13 outside data points, everything in afterwards/, the 32 rules'
   readings, the time of the trade day, the calendar, the other contract months), and what is NOT held (options data
   among it: what it is, where it would come from, what it would take), the second list put to me before anything is
   pulled. Weather, storage and options were examples; nothing is left off because nobody named it. TWO JOBS: the
   outside figures say WHY conditions changed and prove nothing; THE DIFFERENCE ITSELF IS LOOKED FOR IN THE FULL BOOK,
   THE MBO MESSAGES AND THE OTHER LAYERS, compared between where a piece holds and where it does not. That is the data
   that tells how trades will behave on a trade day, so we know which strategies will work better on it. Start from
   afterwards/prebirth-combine/research-prebirth-combine-cells-by-trade-day.csv (1,091 cells of 501 readings that move
   differently on at least one trade day) and the exceptions still unexplained (208, 230 and 115 by ticks).
2. THE AFTERWARDS QUESTIONS, settled with me before anything is moved: which of the last session's readings are known at
   their tick and belong as columns beside the rows; where what the 32 rules say at every tick lives; how a file that
   holds both kinds is split and who builds it; whether the branches research-after-, research-steps- and
   research-read-<day> go.
3. THE OTHER HALF OF THE GRAPH BUILD. The first half is in (75 readers, 10,598 claims, check clean). Plan what is still
   unread: python3 -m tools.kgraph.read_driver --data <markets-data> --platform <platform> plan-read --all-unread
   --max-bytes 15500 --out <dir> --pieces-per-reader 3 --first-run 717. Before the readers go out: their brief says a
   tool call stands between two answers; the take reads a message that holds several whole JSON blocks; lines with
   fewer than six words of their own get a disposition so they are not offered forever (builder's points).
4. WHAT THE LAST SESSION LEFT UNCHECKED AND UNAUDITED (each named in the decisions file's last entry): the check
   files not run on the last builders' pushed code; the audits of builders 491 and 560 and of the later parts of 470
   and 484; the reviewer's read of every commit still marked PROPOSED, NOT YET READ BY THE REVIEWER.
5. The 592 pairs of claims that differ get the combining process, not a ranking: the step as builder 484 wrote it up is
   put to me before it is built.
THE MANY-COLUMNS RUNS OF THE THREE TRADE DAYS WAIT FOR THE END OF THE RESEARCH. Ticket 47 LAST.

WHAT I HAVE SETTLED (do not ask again; the decisions file has each with my words):
THERE IS NO RANKING AND NOTHING IS LEFT OUT: no claim, finding, piece or option is set over another by its date, its
line or how well it matches; where two differ both stand and the agent reading picks. NO TOKEN BUDGET APPLIES TO THE
BUILD; a limit is a figure reported against and gone through, never a reason to stop, shorten or leave out.
ALL RESEARCH PIECES ARE VALID AND ALL GET TESTED on paper. STRATEGIES AND RULES COME ONLY FROM THREE SOURCES: the agent
building, the list of 32, and what was found on 2026-11-30. NOTHING OF THE TASTYTRADE SANDBOX IS DATA.
A FINDING IS COUNTED ON THE OTHER TRADE DAYS TO SEE WHETHER IT CARRIES, NEVER TO DISQUALIFY IT: it is kept for where it
makes the trades better, and why it does not carry is looked for. REFINE, DO NOT TUNE. FINDINGS ARE COMBINED; the aim is
none left unexplained. No one measurement for everything.
IN RESEARCH NOTHING IS OFF LIMITS FOR BEING KNOWN LATER; the guard against knowing ahead holds only where a real trading
environment is simulated or run. A column lives by when its value is known.
RESEARCH FIRST; NO RUN of the rules, the stretch, with deciders or on paper until the strategies and the engine are
updated and I give my go. THE LOOP is how a strategy is improved in use, one trade first.
ONE RUN STAYS ON ITS TICKET UNTIL IT IS COMPLETE AND IS UPDATED BY MESSAGE; groups work side by side; nothing unchanged is run
again. The auditor on every run; one heavy thing at a time on the machine; plain words, the answer first; read the
machine's clock before writing an hour.

HOLDS: no run of any kind without my go. No Frankie, Granite, pod, swarm or token test. AWS is off limits (an AWS tool
may show in the session: it is not used). Nothing goes to the trunk without my word. Paused by me: tickets 10, 29, the
loop's run, Granite and Frankie. You say when it is time for a new chat.
Still mine: the skip criteria and the loop's measure, after the research; where a CL rule's words and code differ; how
the decider picks; when the test on 2023-10-18 is made; ticket 42's real paced run, its token and the Pushover keys;
whether more trade days are brought in; what stays of the sandbox's marks and its key file.

Only test what has changed or added and keep agents on the ticket until it's completed.
