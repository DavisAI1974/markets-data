# WHAT IS DONE, AND IS NOT DONE AGAIN (the ledger; started 2026-12-25, thirty-ninth session)

HIS WORDS (Greg, 2026-12-25): "Make a note of what we have done and make sure next sessions don't repeat the tests or readings unless something changes. We have to be efficient going forward".

THE RULE. A check (a test), a reading (of a document, by a session or by a reader) and a run on stored files is done ONCE. Its line here says what it was done on (the commit of the program, the commit or the branch tip of what it read) and what it gave. A later session DOES NOT DO IT AGAIN unless something it stands on has CHANGED: the program, the check file, the document, the daily files. Whether it changed is read from git in one command (given in each part below), never by doing the thing again to see. What changed is done again for the changed part only. This page is read FIRST by a session, before the drop-in's reading list; it is brought up to date in the same commit as the thing it records. It holds no research result (those are in `ALL_RESEARCH_IN_ONE_PLACE.md` and nowhere else) and no words of his beyond the ones above (those are in the decisions file).

## 1. CHECKS (tests): passed at a commit; run again only when a file they stand on has changed since

To see whether one must be run again: `git -C <Markets> diff --stat <the commit below>..HEAD -- <the files below>`. No output: it is not run.

| check files (Markets `tests/agent_program/`) | passed at Markets | result | stands on |
|---|---|---|---|
| `test_research_layers.py`, `test_research_layers_laid.py`, `test_research_layers_guards.py`, `test_research_layers_moves.py`, `test_research_layers_stack.py` | `37656c1` (builder 919's mend of the key fields; local until reviewer 920's read) | 55, 16, 7, 41, 13 passed; 132 in all, none failed, none skipped | `tools/decider/research_layers*.py` and these five check files |
| the same five, before the mend | `1a96302` | 131 passed (thirty-eighth session) | the same |

- The stack check file peaks at 4.6 GB: it takes BOTH locks (`flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock`), about 7 minutes; the moves file about 4 minutes at 3.7 GB.
- KNOWN TO FAIL, NAMED, NOT MENDED (not run again "to see"; each is run when it is mended): 2 checks of `test_ingest_artifacts`, 2 of `test_auditor_called` (the headings of runs 293 and 486), 1 of `test_stage3_proposer`.
- THE CHECK THAT FAILED TWICE FOR BUILDER 916 IS DIAGNOSED AND MENDED (not diagnosed again): the expectation of at least four key lines was written for the START run's lines and set on the fixture of the historic trades, which carry one such field in the wide line; mended by making the check exact against the parquet schemas (`37656c1`).
- COMMANDS THAT ARE RECORDS OF STATE, each run once a session at its close and not before unless its input changed: `python3 -m tools.kgraph.auditor_called --data <markets-data>` (at this session's start: runs=648, not_audited=17: runs 910, 911, 912, 916, 917, 918 and readers 719 to 729); `python3 -m tools.kgraph.manifest_check --data <markets-data> --range 6f6200d2..HEAD` (at markets-data `bb5d5181`: added=453, with_entry=24, no_entry=429); `python3 -m tools.kgraph check` (after a load into the graph, and only then).

## 2. READINGS: a document is read once; read again only where its lines changed

- THE GRAPH'S READERS. The driver's plan (`tools.kgraph.read_driver plan-read --all-unread`) plans ONLY the lines no claim cites, so a document already read is not planned again and a changed document is planned for its changed lines only. NEVER start a reader on a piece outside the driver's plan. THE PLAN OF 2026-12-25 (Markets `1a96302`, markets-data `f78864e5`): 672 pieces, 224 readers (runs 730 to 909, 921 to 953 and 954 to 964; the last eleven were started under the labels 910 to 920). A piece the take refuses is read again by a new reader, that piece only.
- THE FIRST RUN NUMBER OF ANY PLAN is one more than the largest number in BOTH `agent-runs.jsonl` and `run-plans/` (this session's plan was given 730 and ran over runs 910 to 920: mended in the record, never to happen again). Next free number on 2026-12-25: 967.
- WHAT A SESSION READS AT ITS START. This page; the drop-in; then, of the three standing documents, ONLY WHAT CHANGED since the commits below (`git -C <repo> diff <commit>..HEAD -- <file>`) and the entries of the job at hand (the one file is arranged by the four jobs: its entries for the job, its stacks, its N- lines). They were read whole on 2026-12-25 at: `ALL_RESEARCH_IN_ONE_PLACE.md` markets-data `9fdc7eea`; Markets `CLAUDE.md` `a57cd3c` (the standing rules of the research); `ROOT_GAMEPLAN_DECISIONS.md`, "## Thirty-eighth session" whole at `9fdc7eea` (the thirty-ninth session's entries are this session's own).
- WHERE THE CASES OF N-17 ARE STORED IS FOUND (not looked for again): ST-03's in `afterwards/prebirth-combine/research-prebirth-combine-unexplained.csv`; ST-01's and N-03's in `afterwards/combine/research-combine-exceptions-<base>-<trade day>.csv.gz` with `-RECEIPT-` and `-base-` beside; ST-02's are made from `afterwards/combine/research-combine-marks-<trade day>.parquet` (not stored as a list). The decisions file's thirty-ninth session gives the counts.
- THE LAYING ON THE HISTORIC TRADES (the thirty-eighth session's L2 and L3, for which he gave his go) WAS NEVER MADE WHOLE: the work turned to the job START the same hour. N-03 says where the layers are laid instead (the exceptions of the line-with-the-dipole base). Not looked up again.

## 3. RUNS ON STORED FILES: made once; made again only when the program or the daily files changed

To see whether one must be made again: the program's commit below against `git log -1 --format=%h -- <the program>`, and the trade day's branch tip against the tip below.

| run | program at Markets | read from | gave (2023-10-02 / 2023-10-03 / 2023-10-17) | where it is kept |
|---|---|---|---|---|
| THE START RUN (T1; about 16 minutes a trade day) | thirty-eighth session (`ef11275` for its table of columns) | the daily files | one line a move 33,131 / 36,454 / 34,337 | IN THE DAILY FILES: `afterwards/start-run/` of `root-rows-<trade day>` (tips `b0d4373`, `83914d9`, `50357fa`). Never made again; a new machine unpacks it. |
| THE LAYERS OF THE HISTORIC TRADES (L1; 2.5 minutes, 7.6 GB) | `1a96302` (`research_layers.py`) | the daily files | one line a trade 1,794 / 1,895 / 1,672; the book by level 707,481 / 788,026 / 772,734; the MBO counts 264,125 / 275,392 / 247,497 | ON THE MACHINE ONLY (`/home/user/out/layers/L1/`, 94 MB): made twice already because a machine was lost. TO BE PLACED IN THE DAILY FILES so it is not made a third time. |
| THE LAYING OF THE START RUN (LAY; about 15 minutes) | thirty-eighth session (`1a96302`) | T1 | 14,403,160 lines for the job START, 3,600,790 for the job DIRECTION; its findings are in the one file (S-12) | LOST WITH THE OLD MACHINE, NEVER PLACED. NOT MADE AGAIN (his rule of 2026-12-25): the mend only takes the key fields' own lines out of it and nothing reads its files; made again only if a later step needs its tables or he wants them stored. |
| THE STACKING (STACK; about 60 minutes: 18 heavy steps and 6 merges) | made again from `37656c1` (the mend: the first carried the fault of ST-07) | T1 | (its lines are entered here when made) | TO BE PLACED IN THE DAILY FILES in the session that makes it. |

- A NEW MACHINE'S SET-UP (not worked out again): each trade day's daily files unpacked from `/home/user/planes.git` (branch `root-rows-<trade day>`, fetched by name) into `/home/user/out/rows/<trade day>/`; T1 is the three `afterwards/start-run/` folders laid flat into `/home/user/out/start/T1` (their three tables of columns are the same file); the locks' folder `/home/user/tmp-pytest/`. Trade day 2023-10-18 is never fetched or opened.

## 4. WHAT MADE A THING BE DONE TWICE, AND WHAT STOPS IT

- AN OUTPUT KEPT ONLY ON THE MACHINE is lost with the machine and made again (L1; the first laying and stacking). STOPPED BY: every output a later session will need is placed in the daily files (or, for a record, in git) IN THE SESSION THAT MAKES IT; its line in part 3 says where.
- A SESSION THAT READS EVERYTHING AGAIN AT ITS START. STOPPED BY: part 2's rule (this page, the drop-in, what changed, the entries of the job).
- A CHECK RUN AGAIN WITH NOTHING CHANGED. STOPPED BY: part 1's table and its one command.
- THE ROLE AGENTS NOT LOADED IN A CHAT (the harness lists the agent files of the branch the checkout stood on when the chat began), so each run is started as a general agent that reads its role file first: recorded once, in the decisions file's thirty-ninth session; not found out again.
