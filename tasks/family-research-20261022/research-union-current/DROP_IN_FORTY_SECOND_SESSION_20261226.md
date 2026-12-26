#run mattpocock-skills to stay focused and finish quickly

Forty-second session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/clever-davinci-j7wkqn`
(Markets `d2d5c6a` or later; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from the line "THE WIRING, WHAT WAS READ AND MEASURED ONCE AFTER THAT" to its
end (the forty-first session's lines: every check with its commit, the rules for briefs made from the audits, where every output is kept).
(2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research. (4) Of `research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE
ONLY FILE USED FOR RESEARCH RESULTS) only the entries of the job at hand: for job 0, S-01, S-18, D-01, D-05 to D-07, H-01 to H-09, H-16, H-17, X-04, PT-01. (5)
`research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Forty-first session", whole. (6) `THE_PLAN_PAGE_20261225.md` and
`paper-trading-20261123/tickets-44-20261124/WIRING_BUILD_PLAN_20261225.md`, only where a job below names them.

THE GAMEPLAN WE TALKED THROUGH AT THE END OF THE FORTY-FIRST SESSION: `research-union-current/GAMEPLAN_THE_BIGGER_SWINGS_20261226.md`. READ IT WHOLE, RIGHT
AFTER THIS PAGE. We want THE BIGGER SWINGS: buy the valley, ride to the peak, out before it flips; the opposite for a short. It holds my words and MY ANSWERS
(FOLLOW THEM); where every older dipole flip and look-ahead finding is, the natural gas look-ahead calculated in August 2026 among them (DO NOT SEARCH FOR THEM
AGAIN); what our own file says for and against; THE EXHAUSTION LINE BESIDE THE TRADE for the short, middle and long trades up and down, which is the way in; the
steps; and where we bail. It names four files of `agent-pass/reanalysis/claude/` that are NOT to be opened: they carry counts of the test day.

NOTHING TESTED IN THE FORTY-FIRST SESSION IS TESTED AGAIN UNLESS IT CHANGES. Whether something changed is read from git in one command (`git
diff <the ledger's commit>..HEAD -- <the file>`). THE SHORT RUN IS NOT MADE AGAIN: its go file allowed one run and its folder is kept.

SET UP: put this session's branches on top of the branches named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the
one named branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a
`root-rows-<trade day>` branch pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER
`--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS
NOTHING of `/home/user/out` or `/home/user/wt`: the daily files are unpacked again from the `root-rows-<trade day>` branches of the three
research trade days; give `pip install httpx matplotlib anthropic` at the start. A NEW MARKETS WORKING COPY IS MADE WITHOUT `artifacts/`.
AWS is not available: no AWS tool is called (one is offered by the session; it is not used).

THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. ONE LOCK RULE, written one way from now: a command read under 2,000 MB takes no lock
and runs beside others while 6,000 MB is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the
heavy lock (`flock /home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). THE FILES
MEASURED OVER 4,000 MB: `test_packet_by_place.py`, `test_live_platform.py`, `test_decider.py`, `test_research_layers_stack.py`,
`test_closing_options.py`, `test_decider_carried.py`, `test_wiring_job_d.py`, `test_row_feed_run.py`, `tests/root/test_research_steps.py`
(11,900 MB), `tests/root/test_store.py`. `test_decider.py` is never run whole: one `-k` at a time. `test_live_platform.py` is not run in an
agent's run without need. EVERY BRIEF SAYS (the audits of the forty-first session): an agent's own script runs under `/home/user/out/bin/peak`;
every command carries `GIT_OPTIONAL_LOCKS=0`; no `sleep` at all; a long command is started in the background and the reply ended; a check's
exit code is read from the check's own command, never through a pipe; a commit is made only after its check ended green in an EARLIER call,
and with `git commit` only (never `commit-tree`, `update-ref` or a private index: those do not sign); a second run of a check is never
chained to the first; a check is never made to pass by asserting less; a builder runs its whole heavy check files once on its tip before
hand-back. A LONG JOB IS SEVERAL SHORT RUNS, each a new agent with a brief that names the lines to read (the two long builders of the
forty-first session used 42 and 47 million tokens against limits of 5 and 4; the short one 4 against 12). A PLAN'S TOKEN LIMIT IS ON THE
TRANSCRIPT'S SUM. NEVER MORE THAN FOUR AGENTS AT ONCE. The next free run number is in the ledger (1034 at this page's writing). THE NEXT
AUDIT IS A NEW AUDITOR RUN (auditor 1011's own run is far past its limits): it owes reviewer 1027's third part and whatever runs next.

HOLDS: no run of any kind without my go. THE GO I GAVE ("You have my go for paper test") WAS READ AS: a short run first (made), then the
research trade days each its own, each run under a go file of its own that holds my words; before each run say how many trades it will make a
line for. No Frankie, Granite, pod, swarm or token test. AWS is off limits. Nothing goes to the trunk without my word. STILL MINE: the skip
criteria and the loop's measure; where a CL rule's words and code differ; how the decider picks; when the test on 2023-10-18 is made; ticket
42's real paced run, its token and the Pushover keys; whether more trade days are brought in. You say when it is time for a new chat.

WHERE IT STANDS AT THE CLOSE OF THE FORTY-FIRST SESSION (PROVISIONAL AND GROSS; each trade day its own):
- THE WIRING IS BUILT, READ AND PUSHED (Markets `d2d5c6a`): every rule's starts send an order; the program `decider_take_where_readable`
  skips nothing it can read and the second decider's seven conditions are read and journaled; the pickings `picking_exit_state_alone` and
  `picking_one_named_exit`; every kind of start laid beside every exit as its own paper result line; the other sides of CL06 and CL15; the
  run's records in gzip with an entry's fixed text once a run; `count_for_planning` (the count said before a run); the parse of the earlier
  journal lines kept (a hold call late in the half hour about 8 ms, was about 105); `paper_from_rows.py` refuses every row without a go file
  and refuses 2023-10-18 in its own code. The known-at table places the stored program's trades by when each column is known.
- THE SHORT RUN OF THE FIRST PAPER TEST IS MADE (entry PT-01; run `13dd4a06e157480988cb1aa6a07a76b2`, kept in markets-data
  `paper-trading/13dd4a06e157480988cb1aa6a07a76b2/`): the half hour 18:30 to 19:00 Eastern of trade day 2023-10-02; 217 starts all taken,
  868 opening orders, 845 filled; the exit state alone closed 496 and left 349 open to the end (every sell was closed; 82 of the rules' own
  buys were not); 524 starts laid with 22,532 result lines; 34 minutes, 3,361 MB, 908 MB of journal.
- TICKET 28: the marks are made on the real graph (1,086); the one research file is read into the graph at `a85ec8c7bb` (2,041 claims; 50
  thrown out, kept to be read again). TICKET 44: its sixteen commits are in. THE AUDIT: every run of the session has its block
  (`audits-20261124/AUDIT_RUN_1011.md`) and `auditor_called` passes; reviewer 1027's third part is the one piece still owed.

THE WORK, IN ORDER:
0. THE BIGGER SWINGS (first, on my word of 2026-12-26: "Go with your recommendations on all three"): steps 1 to 5 of the gameplan, on the stored files of the
   three research trade days, no orders placed. Start with step 1 (list price's own swings, no fixed size) and step 1b (one picture a swing, price above, the
   20-second and 60-second lines below; up and down; short, middle and long by HOW FAR price moved, the time beside it). Show me the pictures before counting.
1. THE EXITS, FROM THE KEPT JOURNAL FIRST (no run): from `holds.jsonl.gz` of the short run, for every order's trade and every tick it was
   open, which exit piece said close first and where; each trade its own, each exit its own; entered as PT-02. A program in `tools/decider/`
   with a check, read by a reviewer (the labels, the figures, nothing falls away, 2023-10-18 refused).
2. BEFORE THE NEXT RUN, A BUILDER'S (short runs): the stored program's own starts and their other side are laid (`row_deciders.PROGRAM_NOT_LAID`
   still says the table keeps them out); the four journal rows "not scored: the feed lacks t.exhaustion"; reviewer 1027's open points
   (`read_events` and the "paper order" rows; a manager's own `exit` on real rows and the released manager that fires again; a check that
   fails when a rule's closes are lost; `count_for_planning` refusing through `feed_rows.refuse_the_test_day`; the standing-suspension case in
   `test_parse_kept.py`).
3. THE NEXT RUNS, EACH ON A GO FILE OF ITS OWN WITH MY WORDS: the exits on the same half hour (`--picking picking_one_named_exit
   --picked-exit <name>`, a run an exit piece), then the research trade days. A WHOLE TRADE DAY DOES NOT FIT AS BUILT: the half hour's
   2,271 rows took 34 minutes and 908 MB; trade day 2023-10-02 holds 819,783 ticks. What has to change is put to me with those figures
   before anything is built (the two heavy journal kinds, "open trade" and "hold call", are a row for every tick of every open trade).
4. TICKET 28 TO ITS BOX: PT-01's new lines read into the graph (`read_driver plan-read --only-unread`, readers as scouts) and `mark` run
   again; the 50 thrown-out claims read again; the 68 claims whose source is the platform's `tasty/RUNNING_LIST.md` at `e077b2e462` (fetch
   that one named branch only); the new auditor's rows; `python3 -m tools.kgraph.auditor_called --ticket 28`; then the box.
5. TICKET 44'S LEFTOVERS: the real `ingest_agent_runs` then `ingest_artifacts` load (not yet made on the final tip); for a builder: the five
   merge credits, `run_record append` with a list of commits, the text-credit guard, `test_packet_by_place.py:337`, `test_no_hidden_numbers`,
   the second lane's failures, `test_ingest_decisions` line 412. THE PACKET MEND'S LEFTOVERS: the known-at entry for `calc-trade_counts` with
   job B's files placed on the daily files; the plan for `root/research_steps.py:326`. Tickets 50, 42, 45, 48 as the ledger has them.

PUT TO ME AND NOT YET ANSWERED: (1) which figure a paper result is read by: the order's two fills (the paper venue takes the far quote,
opening and closing, so the spread is in it: nearly every order's trade ends against between its fills) or the laid lines at the quote;
(2) may the trade-count calculation for trade day 2023-10-17 be made as the runner stands, with the ticks of 2023-10-18 loaded into memory
and kept out; (3) whether run 244's repeated revisions stay in the graph; (4) the program's ending by its own 30-second wait offered as an
exit piece; (5) the 8,448 columns known at a tick but stored under `afterwards/`: when they are taken up.

Stop after reading so we can discuss. I want to make sure we stay focused and efficient
