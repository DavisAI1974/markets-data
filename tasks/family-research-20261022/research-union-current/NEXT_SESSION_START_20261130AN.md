# Start page AN, 2026-11-30 (written in the thirty-sixth session). The page before this one: `NEXT_SESSION_START_20261130AM.md`.

Greg, 2026-11-30, his words of the thirty-sixth session, each recorded in the decisions file under "## Thirty-sixth session" as he said it: "I will be saying
daily files and daily excel sheets as 2 different things"; "I just want to make sure that everything we've done is captured and that nothing is lost"; "when
we are doing research there's no knowing later issues ... We should be reverse engineering trades, running things back"; "we'll want to compare if things found
on one day's research works on another"; "That's the refine not tune comes in"; "I would start with exhaustion"; "We need to start combining strategies
together ... Instead of 2 separate strategies, we combine the 2 related pieces into one full one. That's what we've been missing"; "We can't just stick to one
measurement"; "let's not be satisfied with 7/10. Let's get 10/10 if we can"; "I'll let you decide when to start new".

## READ FIRST, EVERY SESSION (his word)

As page AM's section of the same name (the eight files of `frankie_handoff_20261123_2/` whole, the verifier plan, the read-first page); then the decisions file from
"## Thirty-sixth session" to its end (it is long: it holds every finding of the session with its counts), `paper-trading-20261123/BRIEF_STANDING_20261124.md` whole
(add the next session's section), and the sheet from "## ANSWERED BY HIM, 2026-11-30 (thirty-sixth session)". WHAT THE BUILD IS FOR is unchanged: many options the deciders
pick from at the tick, none dropped, every decision recorded; the research on the daily files builds the rest beyond the 32 starting strategies.

## What he settled in the thirty-sixth session (do not ask again)

Everything on pages AF to AM stands except where these change it:
- TWO NAMES, NEVER ONE FOR THE OTHER. THE DAILY FILES: the stored files of a trade day on its `root-rows-<trade day>` branch (one row a tick, every MBO message, the full book,
  every calculation's columns beside the rows). THE DAILY EXCEL SHEETS: real Excel files. Never write "the sheet" for the daily files. THE DAILY FILES ARE THE ONE RECORD; research is
  added to them. Excel only at a slow time and only if there is a reason. The workbook `ROOT_dipoles_pinned.xlsx` holds nothing the daily files do not (checked cell by
  cell for the three research trade days; its 2023-10-18 sheets not opened).
- WHERE A COLUMN LIVES IS DECIDED BY WHEN ITS VALUE IS KNOWN: beside the rows what is known at its tick; in the subfolder `afterwards/` of a trade day's daily files only what needs
  something later. The test's feed never reads `afterwards/` and still stops on such a file anywhere else (Markets `afbe310`). A file whose COLUMNS WERE CHOSEN from a trade
  day's own results goes to that trade day's `afterwards/`; the file beside trade day A's rows holds another trade day's choice laid on A.
- IN RESEARCH NOTHING IS OFF LIMITS FOR BEING KNOWN LATER: read how events ended, work back from results, look at and describe everything made. THE GUARD AGAINST KNOWING AHEAD HOLDS ONLY where a
  real trading environment is simulated or run (a real-time run, a test, a paper run, what a decider is handed). Trade day 2023-10-18 stays unseen until he says.
- HOW FINDINGS ARE READ: what is found on one trade day is counted on the others, each pair its own ("refine, do not tune"). FINDINGS ARE COMBINED: a finding's exceptions are taken out,
  what explains them is joined to it as one fuller strategy, then again on what is left. THE AIM IS NONE LEFT UNEXPLAINED ("10/10 if we can"); a piece is kept only where it leans
  the same way on the other trade days. NO ONE MEASUREMENT FOR EVERYTHING: seconds, tape trades and ticks side by side; a side, an amount, a change; two measures may be used
  together. The middle group by length stays in every table beside the two ends.
- THE EXHAUSTION RESEARCH: the trade is THE RUN OF A HISTORIC TRADE (a trade of the stored crypto and ng program, start to end). No winner or loser (a mislabel of the July
  picture). Up or down by short or long, by the extremes, no line drawn between; also by KIND OF ENDING (the lead-in trade; ended by the other side; ended by the wait). Each
  trade its own picture, ONE UNBROKEN CURVED LINE through its reads, the frame set by the line's humps. THE JULY PICTURE IS NOT BROUGHT IN (no mean line, no 45 and 60 seconds).
  His guess, on record with no weight: the first half of the line goes with direction, the second with length.
- RESEARCH FIRST, NOTHING CODED FROM A FINDING YET: no rule, option or strategy is written from the findings until he says; the places where a CL rule's words and code differ are listed and not mended; the 32 starting rules are THINGS TO BUILD FROM (some may stand alone); A HALF ANSWER IS NOT CODED BESIDE THE FULL ANSWER THAT USES IT (a piece is kept on record with all it serves, and does not act as its own rule beside a fuller one). NO MORE RUNS (of the rules over a trade day or the stretch, with deciders, on paper) UNTIL THE STRATEGIES AND THE ENGINE HAVE BEEN UPDATED from the research ("No point in running old stuff. We know the paper trader fires"); the old strategies are not run again to confirm them; his "Go both" is spent: its second run was cancelled before it started and is asked again.
- RUNS: one run stays on its ticket and is sent on by message (a stopped run is resumed by message with what it holds); groups work side by side with the research; the
  auditor is sent on by message. He leaves it to the main session to say when a new session starts.

## THE ORDER OF THE WORK FROM HERE (his words at the end of the thirty-sixth session)

"We'll start with the data and rules and strategies we already have and take it as far as we can and then see what is left after we do to dictate the paused ticket
builds." FIRST the research on what we already have (the daily files, the 32 starting rules and the named facts pulled out of their code, the findings on record): the combining with
the reviewer's five points taken in, the map of what the initial list covers against the group already studied, the pre-birth of a trade, the deeper depths of the
whole-trade-day tables. THEN what the research leaves uncovered is laid beside the paused tickets (10, 22, 23, 24, 29 and those on his other holds) and put to him. A paused ticket is
not picked up, asked about or planned before then. No run of the old strategies; nothing coded from a finding until he says.

## Set up before anything else

As page AM's section of the same name, with the branch named at the foot. Fetch by name into `/home/user/planes.git` the three daily branches `root-rows-20231002`, `-20231003`,
`-20231017` (each now holds `afterwards/`); NEVER `root-rows-20231018` or anything of 2023-10-18. Unpack each outside git (`git --git-dir=/home/user/planes.git archive
root-rows-<day> | tar -x -C /home/user/out/rows/<day>`). The helper of this session was `/home/user/h/rec.sh RUN ROLE REPORT_PATH TITLE TASK OUTCOME TOKENS TICKETS [CORRECTS]`
(`run_record report`, `append`, `keep`, then the run added to `TICKET_RUNS.json`); an auditor's line gets a second line with `audits` and `audit_report{repo,path,commit}`
after its report is committed. `matplotlib` is not on a fresh machine (`pip install matplotlib` before `root.exhaustion_shapes`). TRAPS OF THIS SESSION, each cost time:
(1) IN THE BARE COPY `git read-tree --prefix` and `git update-index --force-remove` fail ("must be run in a work tree") and a loop went on to push an incomplete folder: build the index with
`git update-index --index-info` and `--add --cacheinfo`, and STOP on a count check before any push. (2) A whole-trade-day run of `tools.decider.research_sheet` takes about 58 minutes
and 5.5 GB and prints no progress line: chain the trade days in one script, freeze the Markets checkout it runs from, and run check files from a second working copy.
(3) Pictures framed with the old lead-in (up to 5,300 seconds) could not be read: open one picture before telling him they are ready. (4) A reading taken from 25 extremes was
said as a finding and did not hold over every trade: count on every trade before saying it. (5) Length in seconds mixes in the tape's speed: count in ticks too.

## Where the work stopped, group by group

| Group | Where it stands | Next |
|---|---|---|
| THE RESEARCH (ticket 48) | SEE THE FOOT for what is in git. Found this session, each trade day its own, PROVISIONAL AND GROSS, counts in the decisions file: (a) many columns together on the daily files (2023-10-02): the larger size at the best bid or the best ask goes with which way the quote changes next (bid larger: up 261,164, down 131,849; ask larger: up 146,996, down 235,354), the slid results part by none of it; (b) the exhaustion line over the run of each historic trade: at a trade's start the 60-second DIPOLE against the trade goes with a trade that runs longer, counted in ticks; the 20-second line's own side adds little once the tape's speed is out (long trades in seconds run on a slower tape); (c) while a trade is open: no tick count is safe; the 20-second line WITH the trade while the dipole is still against goes with going on, the line back AGAINST once the dipole is with it goes with ending; ticks and the seconds they took together add (fast tape goes on, slow tape ends); three pieces together move it to about seven in ten; (d) CAUTION ON ALL OF (b) AND (c): the stored program ends its trades by its own rule on turns of the same line and a 30-second wait, so the test that is not circular is against what the QUOTE did next. | Builder 463's P13 (combining: a finding's exceptions and what explains them) and P14 (the readings while a trade is open, laid against the quote's own result, the combining carried on toward none left): see the foot for which are in. Then the options of ticket 50 from what holds on the other trade days; the claims registered and challenged. |
| THE RESEARCH THAT FOLLOWS (his order: after the combining part, not before) | THE PRE-BIRTH OF A TRADE (item 13 of `root-redesign-20261116/FURTHER_RESEARCH_LIST.md`, his words there): what the dipole, the flow, the exhaustion line and momentum show BEFORE a trade starts, alone and together; the stretch before the start (his "let's say 60 seconds", laid in more than one measure); the trade before and its tail. Not started. Stored for it: every trade's arc with its lead-in in `afterwards/exhaustion-shapes/`, the line and dipole at every tick, the humps. | Start it when builder 463's combining points are in and read; one builder on ticket 48, sent on by message. |
| TICKET 50, THE OPTIONS | THE HAND-OVER CARRIES THE SET (builder 464, Markets `afbe310`, `b491d48`, `674133b`; reviewer 465's read taken in; auditor 466): each closing option one entry of a register (`tools/decider/closing_options.py`), the whole set handed through the seam at every tick of an open trade, every entry's saying, reading and disposition journaled; the picking one named function, unchanged. | The platform's question carries only `rule_close` and `give_back` (a change on the platform's side); the research's pieces become entries with their mechanism named and their claim registered; HOW THE DECIDER PICKS IS HIS; a run on the half hour only on his go; the test on 2023-10-18 only on his word. |
| THE BUILD BESIDE THE RESEARCH (his question of the thirty-sixth session: "Are we still building while research is going other than research related stuff?"; the answer was no) | Nothing outside the research and ticket 50 was built in the thirty-sixth session. From scout 443's kept report: buildable with no word of his and no run: ticket 20's builder point (`tools/kgraph/context.py`), ticket 40's hash-fault point, ticket 44's stage 6 point and the manifest check, ticket 45's reading of the later tickets. One decision of his each, no run: 29, 36, 42. | HELD BY HIM LATER THE SAME SESSION: NO RULES DISCOVERY IN THE TICKETS FOR NOW ("unless the open ticket covers something our research isn't"): tickets 10, 22, 23, 24 and 29 are held and not asked again until he raises them; he expects some of what the tickets built will not be used. Worked beside the research: only tickets that cover what the research does not (36 was built switched off this session; 44 and 45 are the close of the build; 20's "passing", the done-lines of 40, 41 and 05, and 42 still wait on his word). |
| TICKETS 05, 11, 45 AND THE REST | As page AM. Five words were put to him again as one list ("Yes to all five" starts them): ticket 10's go; the done-lines of 40, 41 and 05; tickets 28, 17 and 20. NOT ANSWERED. | The sheet. Ticket 47 LAST. |

Nothing is on the trunk. The repositories go private when the build is done: that step is his; remind him.
