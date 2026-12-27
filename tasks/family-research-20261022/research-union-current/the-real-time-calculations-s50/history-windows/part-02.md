### W0158 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_155_TICKET_47.md | line 157 | characters 0 to 356 of 356
- :120 test_calculation_code_cannot_read_the_tape_itself (the forbidden-name test; docstring :121). Forbidden tokens :124-125 include 'parquet', 'pyarrow', 'read_table', 'stored_row_files', 'glob', 'Path', 'read_text', 'read_bytes'. :126 opens_a_file regex for open(. :127 scans (REPO / 'root' / 'calcs').glob('**/*.py'). :133 asserts both gate defs exist.

### W0159 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_155_TICKET_47.md | line 162 | characters 0 to 247 of 247
- :133-134 "- **ONLY THE FOUR TRADE DAYS ENTER A CALCULATION (Greg, 2026-11-16, said several times).** Scope: the ROOT rebuild," / "  trade days Oct 2, 3, 17 and 18, 2023. Only ticks inside those four trade days (18:00 ET to 17:00 ET) are used in"

### W0160 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_162_TICKET_38.md | line 59 | characters 0 to 515 of 515
- Where a row's tape position is carried: tools/kgraph/signal_packet.py:518 (`position_on_tape` in PLANE_PROJECT, column name); signal_packet.py:668 (`"keyed by its position on the tape"` text when position_on_tape is in the layer's columns). root/tape.py:229-248 rows_for_calculations yields (position, values); root/tape.py:251 position_base(week) = offset from record index to tape position. Root calc docs: root/DECLARED_CONSTANTS.md:139 `ROW_POSITION`, `ROW_EXCHANGE_TIME` = position_on_tape, exchange_time_ns.

### W0161 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_206_HIS_EARLIER_ANSWERS.md | line 49 | characters 0 to 391 of 391
- DEC:7086-7089 "THE AGENTS ARE THE DECIDERS (Greg, 2026-11-24, to the list's step 'who answers at the tick'): 'Do you mean who makes trade decion when you ask by the tick? We are supposed to be testing our new agents setup to see if they could be the decders. Again, that's the intent behind all of the work we've done on them and it's stated in the zip files'." DECIDED BY HIM (line 7089).

### W0162 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_206_HIS_EARLIER_ANSWERS.md | line 66 | characters 0 to 228 of 228
- DEC:7202-7204 (A STANDING RULE OF THE BUILD, HIS) "a decider is given every data layer: the MBO data, all of the planes and ROOT's calculations, the dipole above all, and the market conditions ... nobody chooses what to thin."

### W0163 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_206_HIS_EARLIER_ANSWERS.md | line 77 | characters 0 to 399 of 399
- DEC:7236-7240 "AFTER-THE-FACT DATA IS A LAYER AND IT GOES IN (Greg, 2026-11-24, to Claude's 'what happened after an event never goes to a decider'): 'We will want to learn from after the fact data for future and it will help us figure out near future forecasts better even if we can't use it in real time ... Like we will absolutely want to know actual traxe data after the fact'." DECIDED BY HIM.

### W0164 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_206_HIS_EARLIER_ANSWERS.md | line 78 | characters 0 to 194 of 194
- DEC:7240-7242 (Claude's gloss on his words) "It is kept out of one place only, by his own words ('even if we can't use it in real time'): the packet a decider reads at the instant it decides."

### W0165 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_206_HIS_EARLIER_ANSWERS.md | line 204 | characters 0 to 127 of 127
- TK/29.md:5 "Blocked by: Greg's decision on who makes the gold set." TK/29.md:7 "Status: needs Greg's decision." NOT ANSWERED.

### W0166 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_206_HIS_EARLIER_ANSWERS.md | line 205 | characters 0 to 123 of 123
- TK/README.md:46 "29 | No gold set ... | Greg's decision on who makes the gold set | needs Greg's decision." NOT ANSWERED.

### W0167 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_323_TICKET_39_CHECKS_ON_THE_REAL_GRAPH.md | line 15 | characters 0 to 190 of 190
- `realrecords.py:37` `graph_at_commit(root, dest, commit=GRAPH_COMMIT)` runs `git -C root archive <commit> graph`, extracts into dest, returns `dest/'graph'`; skips if the commit is absent.

### W0168 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_323_TICKET_39_CHECKS_ON_THE_REAL_GRAPH.md | line 25 | characters 0 to 89 of 89
- test_decider_afterwards.py:34 copytree(root/"graph") (copy of the real graph); root :25

### W0169 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_323_TICKET_39_CHECKS_ON_THE_REAL_GRAPH.md | line 29 | characters 0 to 86 of 86
- test_stage4a_graph_store.py:252, :257, :273 GraphStore(store.data_root) on real root

### W0170 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_323_TICKET_39_CHECKS_ON_THE_REAL_GRAPH.md | line 38 | characters 0 to 87 of 87
- test_defend.py:46 graph_at_commit(root, ..) a0609d36 (only class; no real-graph read)

### W0171 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_337_TICKET_20_READ_OF_THE_BUILD_CHECKLIST.md | line 114 | characters 0 to 394 of 394
{"line_start": 131, "line_end": 131, "quote": "it's not just building the old stuff, there's supposed to have been code that should have been reading and", "text": "Greg says there is supposed to be code that reads and builds the graphs in real time and applies them to the strategies.", "statement_kind": "plan", "inference": false, "said_by": "Greg", "said_on": "2026-11-24", "mentions": []},

### W0172 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_337_TICKET_20_READ_OF_THE_BUILD_CHECKLIST.md | line 115 | characters 0 to 340 of 340
{"line_start": 132, "line_end": 132, "quote": "building the graphs pretty much in real time and applying to the strategies.", "text": "Greg's words: the graphs are to be built pretty much in real time and applied to the strategies.", "statement_kind": "plan", "inference": false, "said_by": "Greg", "said_on": "2026-11-24", "mentions": []},

### W0173 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_337_TICKET_20_READ_OF_THE_BUILD_CHECKLIST.md | line 174 | characters 0 to 304 of 304
{"line_start": 188, "line_end": 188, "quote": "ROOT in a run (his question the same hour): YES for the calculations the rules read.", "text": "ROOT in a run: YES for the calculations the rules read.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": null, "mentions": ["ROOT"]},

### W0174 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_337_TICKET_20_READ_OF_THE_BUILD_CHECKLIST.md | line 175 | characters 0 to 375 of 375
{"line_start": 189, "line_end": 189, "quote": "every tape message and on the tape's own nanosecond times,", "text": "Every run works out, at every tape message and on the tape's own nanosecond times, the ROOT calculations.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": null, "mentions": ["root/calcs/quote_runs.py", "root/calcs/leg_peaks.py"]},

### W0175 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_348_TICKET_07_READ_OF_VERSIONS_1_149.md | line 55 | characters 0 to 362 of 362
{"line_start": 53, "line_end": 53, "quote": "the book built from it the way ROOT builds it, and the two lines made at the tick.", "text": "The rules need the book built from the order-by-order tape the way ROOT builds it, and the two lines made at the tick.", "statement_kind": "rule", "inference": false, "said_by": null, "said_on": null, "mentions": ["ROOT"]},

### W0176 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_351_TICKET_07_READ_OF_VERSIONS_450_598.md | line 10 | characters 0 to 341 of 341
{"line_start": 452, "line_end": 452, "quote": "at the second step CL01 and CL02 read the level in full and take over.", "text": "Management and invalidation: at the second step CL01 and CL02 read the level in full and take over.", "statement_kind": "rule", "inference": false, "said_by": null, "said_on": null, "mentions": ["CL01", "CL02"]},

### W0177 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_354_TICKET_08_READ_OF_CLAUDE_MD_116_260.md | line 25 | characters 0 to 350 of 350
{"line_start": 133, "line_end": 133, "quote": "ONLY THE FOUR TRADE DAYS ENTER A CALCULATION (Greg, 2026-11-16, said several times).", "text": "Only the four trade days enter a calculation (Greg, 2026-11-16, said several times).", "statement_kind": "rule", "inference": false, "said_by": "Greg", "said_on": "2026-11-16", "mentions": ["ROOT rebuild"]},

### W0178 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_354_TICKET_08_READ_OF_CLAUDE_MD_116_260.md | line 36 | characters 0 to 393 of 393
{"line_start": 143, "line_end": 143, "quote": "Calculation modules live in `root/calcs/` and may not read the tape or open a", "text": "Calculation modules live in root/calcs/ and may not read the tape or open a stored file (see tests/root/test_tape.py).", "statement_kind": "rule", "inference": false, "said_by": null, "said_on": null, "mentions": ["root/calcs/", "tests/root/test_tape.py"]},

### W0179 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_370_TICKETS_40_41_WHAT_THE_30_MINUTE_TEST_NEEDS.md | line 23 | characters 0 to 370 of 370
- Open (43.md:33-34): follower log not read (artifact, 1,524 bytes); follower graph not in the real graph (his word); platform commits 0b0d7c7, c0d4172, 6c9792b, 0fe6057, 4a20b3d, de2d342 still PROPOSED. Run 9 failed at the follower checkout (ROOT :8262-8271); re-run skipped (:8284-8288); the deploy-key write to graph-follow was "not proven" (:8275-8277) until run 10.

### W0180 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_372_TICKETS_22_23_WHAT_THE_LOOPS_FIRST_START_NEEDS.md | line 33 | characters 0 to 258 of 258
- 23.md:3,9 and 29.md:3,5,9: needs a gold set for some documents, the readers' precision and recall, and the graph's trends over time. 29.md:5: "Blocked by: Greg's decision on who makes the gold set." Questionnaire lines 62-64: the same question, unanswered.

### W0181 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_388_TICKET_48_WHAT_A_NATURAL_GAS_FIGURE_WOULD_BE_MEASURED_FROM.md | line 16 | characters 0 to 94 of 94
- __init__.py:1 "ROOT part 2: the calculations added on top of the foundation, one file each."

### W0182 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_419_TICKETS_40_41_05_THE_INVENTORY_FOR_THE_30_MINUTE_TEST.md | line 106 | characters 0 to 254 of 254
- N1 ROOT's two lines and book computed at every tape message in each platform run, on the tape's nanosecond times; receipt lists hashes; NOT shown equal to ROOT's stored lines since 2026-11-23 (7078-7082). Trade/line: yes. Ready (receipt). Not compared.

### W0183 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_425_TICKETS_49_07_WHICH_CHECK_FILES_READ_WHAT_THE_TWO_WRITES_CHANGE.md | line 20 | characters 0 to 215 of 215
- `test_outcome.py:31` CLAIMS; read at `:68, :201, :208, :230` via `w["root"] / CLAIMS` (as it stands; w["root"] setup not opened). Also `realrecords.py` GRAPH_COMMIT a0609d36 at `:34` (named commit for graph only).

### W0184 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_443_THE_UNMARKED_TICKETS_WHAT_EACH_WAITS_ON_AND_WHAT_CAN_MOVE.md | line 13 | characters 0 to 235 of 235
- OPEN: "shown on a real trial at the first pass on tape" (05.md:48-49); after-the-fact root under another name not caught (05.md:44-45); the main session's own whole-file run is "added below" but no entry is in the file (05.md:46-47).

### W0185 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_443_THE_UNMARKED_TICKETS_WHAT_EACH_WAITS_ON_AND_WHAT_CAN_MOVE.md | line 65 | characters 0 to 101 of 101
- DONE: none. OPEN: all. WAITS: "Greg's decision on who makes the gold set" (29.md:5). NO WORD: none.

### W0186 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_443_THE_UNMARKED_TICKETS_WHAT_EACH_WAITS_ON_AND_WHAT_CAN_MOVE.md | line 128 | characters 0 to 78 of 78
1. "ticket 29 (who makes the gold set)" (S:100). On sheet at Q:62 (STILL HIS).

### W0187 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_480_TICKET_28_READING_SCOUT.md | line 60 | characters 0 to 413 of 413
{"line_start": 28, "line_end": 28, "quote": "real trading environment is simulated or run (a real-time run, a test, a paper run, what a decider is handed)", "text": "The guard applies where a real trading environment is simulated or run: a real-time run, a test, a paper run, or what a decider is handed.", "statement_kind": "rule", "inference": false, "said_by": "Greg", "said_on": "2026-11-30", "mentions": []},

### W0188 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_500_TICKET_28_READING_SCOUT.md | line 136 | characters 0 to 536 of 536
{"line_start": 10298, "line_end": 10299, "quote": "what can move without a word of his: ticket 05's check on the", "text": "What can move without a word of Greg's: ticket 05's check on the real trial and its after-the-fact root point, ticket 11 behind it, ticket 44's builder points, ticket 45's later tickets, and ticket 47's locating and planning (last).", "statement_kind": "state", "inference": false, "said_by": "scout agent", "said_on": "2026-11-29", "mentions": ["ticket 05", "ticket 11", "ticket 44", "ticket 45", "ticket 47"]},

### W0189 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_548_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 119 | characters 0 to 141 of 141
- Cautions: "Where it does not [record the real time], the value is pinned at a stated assumed time" (GPD:177-179). Later: none in GPD 1-943.

### W0190 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_548_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 163 | characters 0 to 587 of 587
- Cautions and both lines: Greg: "for the forecast weather numbers, for this purpose just stick with one forecast for right now. It's not going into the actual root calc..." (GPD:167-170); "Following each new model run through the day is left for the price-curve forecasting stage." (GPD:170). Later: "Keep the storage and weather forecasts simple... his earlier ruling stands: one forecast per trade day, the last run known before the trade day opens" (GPD:879-882). Open question on whether a row shows every run or one before open, GPD:873-875, answered as stated call at GPD:881-887.

### W0191 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_548_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 347 | characters 0 to 114 of 114
- GPD:405 "That's just one part of root right? We still have root calcs to figure out." — answered at GPD:408-416.

### W0192 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_548_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 357 | characters 0 to 190 of 190
4. GPD:413-415: "Working out the calculations is the calculation inventory (old ROOT sections, the SQL step, the other workflow step, dipoles, S fields)." — open; not in GPD 1-943 as a list.

### W0193 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_549_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 495 | characters 0 to 440 of 440
- Compute: four boxes, one per trade day: 971-979 (the Oct 3 box reruns Oct 2; Oct 17 and 18 boxes walk Oct 16 through the book only). GitHub workflow with the saved `RUNPOD_API_KEY`: 980-982. Prices read 2026-11-16: 982-985 (CPU $0.03/CPU-hour; about $1/h per 32-CPU pod; four Nov 8-9 pods cost $39 in about 13.5 hours (lines 983-984); US-CA-2 pods never started, lines 984-985). Endpoint `frankie-reading-granite42` is not for ROOT (986).

### W0194 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_550_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 322 | characters 0 to 314 of 314
- Reading: "a `desktop/` folder on each `root-rows` branch: the table and the render, byte for byte Desktop's ... with a `FILES.md` section marking it Desktop-made, not a ROOT calculation (no receipt, recount or playback), its 'what a life is' calls Greg's to correct" (L2735-2738). Greg: "Peaks are fine" (L2757).

### W0195 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_550_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 359 | characters 0 to 416 of 416
- Reading: "The hourly temperature plan is approved: observed and forecast temperatures hour by hour, each as it arrives, cities weighted; no time-averaged temperature anywhere" (L2175-2176). Greg: "Absolutely not for the temps. The temp changes are what drive market price in rt markets!! We have hourly temps available for each day. Use them" (L2152-2153). "Weighting the cities is acceptable to him" (L2154-2155).

### W0196 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_551_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 304 | characters 0 to 412 of 412
- Reading: "the trade leg's price curve above (every trade a dot, drawn smooth through them, the leg's own life shaded), the dipole at the tick below (the run of trades under way against the run before it), one axis of real timestamps. The picture runs from the first trade of the leg before to the last trade of the leg after" (RGD:2996-3000). "2 graphs stacked on top and bottom of each other" (RGD:3183-3184).

### W0197 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_551_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 312 | characters 0 to 290 of 290
- Reading: "THE THREE RENDERS ARE: (1) the trade price curve; (2) the dipole, timed at the tick; (3) the exhaustion, timed at the tick. Three separate graphs on one axis of real timestamps. No window." (RGD:2950-2951). Whole trade day, "600 trades to a picture, end to end" (RGD:3153-3154).

### W0198 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_554_TICKET_50_ITS_INVENTORY_WORD_FOR_WORD_FROM_ITS_KEPT_TRANSCRIPT.md | line 291 | characters 0 to 74 of 74
- **Days:** not said; the calculation is in the ROOT code (`root/calcs/`).

### W0199 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_554_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 41 | characters 0 to 409 of 409
P11. Reading: "The settlement window is bounded as ROOT already marks it (root/rows.py: from 2:28:00.000 pm Eastern, up to but not including 2:30:00.000 pm), read on the feed's own time. Rule 3 "not yet provable on real data" (DEC:5950-5951). Cautions: "CLAUDE'S CALL ON POINT a OF HANDOFF V, his to strike" (DEC:5887). Correction: none in my part. Rule 4 text not in my part. Where: DEC:5887-5890, 5949-5951.

### W0200 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_555_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 47 | characters 0 to 1137 of 1171
P13. Every data layer at the signal's moment. Not said (stored-data layers). Greg: "a decider is given every data layer: the MBO data, all of the planes and ROOT's calculations, the dipole above all, and the market conditions" (7202-7204). Layers named (7209-7213): MBO messages in a declared window (the dipole's 60 s unless widened); the book with every order in queue at every level; state of engine and rules; market conditions; ROOT's stored planes for the trade day as known by the signal's moment. Limit: "what could only be known after the moment is not a layer a decider may have" (7213-7215). Counts, trade day 2023-10-02 (7369-7377): daily sheets have the same columns (dipoles 25, peaks 5, crypto and ng 20). Of 458 columns: 27 in the packet at the signal's moment, 13 in the after-the-fact file, 418 not given to a decider (398 ROOT per-tick columns, sections A to G, left out for size; 20 the program's own trades). 35 of the 63 stored layers named and not placed (7373-7374). 28 stored planes placed by row time (7377-7378). Whole copy per question would be about 3.4 GB (7374-7376). Cautions: ticket 38 stays open (7378-7

### W0201 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_555_TICKET_50_THE_RESEARCH_PIECES_OF_ITS_PART_OF_THE_WHOLE_RECORD.md | line 49 | characters 0 to 657 of 657
P14. Afterwards layer: each decision joined to what came after. Not a decider input; for learning. Reading: afterwards record includes fills, how closed, open profit and highest open profit as journaled, the rule's own close, what the market did after; the trial keeps the market's own series (7240-7245). Greg: "We will want to learn from after the fact data ... even if we can't use it in real time" (7236-7239). Counts, run 0f33fec4: 217 opening signals; up to four trades per signal; open profit carried on only the 325 give-back closing orders (7265-7269); "about 217 opening signals in a half hour" (7135-7136). Where: 7135-7136; 7236-7248; 7265-7269.

### W0202 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_559_THE_TASTYTRADE_SANDBOXS_RESULTS_AND_THE_STRATEGIES_OUTSIDE_THE_THREE_SOURCES_LOCATED.md | line 333 | characters 0 to 103 of 103
- `root/calcs/in_play.py`: a calculation named `in_play` (the ROOT calc; a rule-like calc; not opened).

### W0203 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_577_TICKET_28_READING_SCOUT.md | line 51 | characters 0 to 363 of 363
{"line_start": 207, "line_end": 207, "quote": "Three separate graphs on one axis of real timestamps. No lines laid over each other at first.", "text": "Three separate graphs on one axis of real timestamps; no lines are laid over each other at first.", "statement_kind": "rule", "inference": false, "said_by": null, "said_on": null, "mentions": ["three renders"]},

### W0204 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_582_TICKET_28_READING_SCOUT.md | line 67 | characters 0 to 319 of 319
{"line_start": 54, "line_end": 54, "quote": "the Frankie ROOT run saved planes for L062, L063, L067-L071;", "text": "For trade day Oct 18 the Frankie ROOT run saved planes for L062, L063 and L067-L071.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": null, "mentions": ["Frankie ROOT run"]},

### W0205 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_582_TICKET_28_READING_SCOUT.md | line 68 | characters 0 to 300 of 300
{"line_start": 54, "line_end": 54, "quote": "L060 and L061 are not among its 18 planes.", "text": "L060 and L061 are not among the 18 planes of the Frankie ROOT run for trade day Oct 18.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": null, "mentions": ["L060", "L061"]},

### W0206 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_582_TICKET_28_READING_SCOUT.md | line 96 | characters 0 to 317 of 317
{"line_start": 83, "line_end": 83, "quote": "Greg asked whether ROOT calculates with all the data depth possible.", "text": "Greg asked whether ROOT calculates with all the data depth possible.", "statement_kind": "open_question", "inference": false, "said_by": "Greg", "said_on": "2026-11-16", "mentions": ["ROOT"]},

### W0207 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_582_TICKET_28_READING_SCOUT.md | line 106 | characters 0 to 376 of 376
{"line_start": 92, "line_end": 92, "quote": "The audit reports that ROOT copies the full book beside it", "text": "The audit reports that ROOT copies the full book beside the top-10 frame view, at frankie_box_boss_session.py lines 866-869.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": "2026-11-16", "mentions": ["frankie_box_boss_session.py"]},

### W0208 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_582_TICKET_28_READING_SCOUT.md | line 107 | characters 0 to 391 of 391
{"line_start": 92, "line_end": 93, "quote": "The audit reports that ROOT copies the full book beside it (`frankie_box_boss_session.py` 866-869); not spot-checked.", "text": "The audit's report that ROOT copies the full book beside it is not spot-checked.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": "2026-11-16", "mentions": ["frankie_box_boss_session.py"]},

### W0209 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_582_TICKET_28_READING_SCOUT.md | line 112 | characters 0 to 396 of 396
{"line_start": 98, "line_end": 99, "quote": "The bedrock and layer-projection step is off by default in the experiment ROOT", "text": "The bedrock and layer-projection step is off by default in the experiment ROOT (frankie_box_experiment_root.py line 280).", "statement_kind": "state", "inference": false, "said_by": null, "said_on": "2026-11-16", "mentions": ["frankie_box_experiment_root.py"]},

### W0210 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_582_TICKET_28_READING_SCOUT.md | line 151 | characters 0 to 394 of 394
{"line_start": 148, "line_end": 148, "quote": "ROOT is corrected to run at nanosecond resolution, whatever the MBO tape uses and the live feed will use; whole", "text": "ROOT is corrected to run at nanosecond resolution, whatever the MBO tape uses and the live feed will use.", "statement_kind": "decision", "inference": false, "said_by": "Greg", "said_on": "2026-11-16", "mentions": ["ROOT"]},

### W0211 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_587_TICKET_28_READING_SCOUT.md | line 138 | characters 0 to 466 of 466
{"line_start": 2344, "line_end": 2345, "quote": "four (live price confirmed), Markets `fbf5a36` on branch `ccr-3096f7d6-fst7al`, job", "text": "The launch was Markets fbf5a36 on branch ccr-3096f7d6-fst7al, job calc:leg_peaks,resting,turn_peaks,dipole, with the live price confirmed.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": "2026-11-17", "mentions": ["fbf5a36", "ccr-3096f7d6-fst7al", "calc:leg_peaks,resting,turn_peaks,dipole"]},

### W0212 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_589_TICKET_28_READING_SCOUT.md | line 24 | characters 0 to 300 of 300
{"line_start": 3178, "line_end": 3178, "quote": "His three renders stay as he asked for", "text": "His three renders stay as he asked for them: three separate graphs on one axis of real timestamps.", "statement_kind": "state", "inference": true, "said_by": "Claude", "said_on": null, "mentions": []},

### W0213 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_595_TICKET_28_READING_SCOUT.md | line 23 | characters 0 to 303 of 303
{"line_start":5764,"line_end":5764,"quote":"THE FEED for paper trading and the second ROOT is tastytrade's.","text":"The feed for paper trading and for the second ROOT is tastytrade's.","statement_kind":"decision","inference":false,"said_by":null,"said_on":null,"mentions":["second ROOT","tastytrade"]},

### W0214 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_595_TICKET_28_READING_SCOUT.md | line 24 | characters 0 to 275 of 275
{"line_start":5765,"line_end":5765,"quote":"Correct, 2nd ver and not replacement of root","text":"Greg said the second ROOT is a second version and not a replacement of ROOT.","statement_kind":"decision","inference":false,"said_by":"Greg","said_on":null,"mentions":["ROOT"]},

### W0215 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_595_TICKET_28_READING_SCOUT.md | line 85 | characters 0 to 436 of 436
{"line_start":5812,"line_end":5812,"quote":"workflows) and copies of ROOT's calculations and `crypto_ng/tick.py` that are byte-identical to Markets for the","text":"The new repository holds copies of ROOT's calculations and crypto_ng/tick.py that are byte-identical to Markets for the three files the runner calls.","statement_kind":"state","inference":false,"said_by":null,"said_on":null,"mentions":["crypto_ng/tick.py","root/calcs"]},

### W0216 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_605_TICKET_28_READING_SCOUT.md | line 30 | characters 0 to 364 of 364
{"line_start": 6569, "line_end": 6570, "quote": "NOT built: no stored record of such a reset exists to build it on.", "text": "For a true live feed the reset written under item 6 is NOT built, because no stored record of such a reset exists to build it on.", "statement_kind": "state", "inference": false, "said_by": null, "said_on": null, "mentions": ["item 6"]},

### W0217 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_609_TICKET_28_READING_SCOUT.md | line 21 | characters 6850 to 8259 of 25429
":7183,"line_end":7183,"quote":"the ready check on `platform_exit.md` reports ready on each of its 18 entries","text":"The ready check on platform_exit.md reports ready on each of its 18 entries; it starts nothing.","statement_kind":"measurement","inference":false,"said_by":null,"said_on":null,"mentions":["platform_exit.md"]},{"line_start":7190,"line_end":7190,"quote":"one line a decision, nothing added up or ranked.","text":"Each decision is recorded as one line, with nothing added up or ranked.","statement_kind":"rule","inference":false,"said_by":null,"said_on":null,"mentions":[]},{"line_start":7196,"line_end":7196,"quote":"of one place only, by his own words (\"even if we can't use it in real time\"): the packet a decider reads at","text":"What happened after a signal is kept out of one place only: the packet a decider reads at the instant it decides.","statement_kind":"rule","inference":false,"said_by":null,"said_on":null,"mentions":[]},{"line_start":7198,"line_end":7198,"quote":"own fills and how it closed, its open profit and highest open profit as journaled","text":"Every decision's afterwards record holds the trade's own fills and how it closed, its open profit and highest open profit as journaled.","statement_kind":"plan","inference":false,"said_by":null,"said_on":null,"mentions":[]},{"line_start":7202,"line_end":7203,"quote":"Platform, agent run 95; Markets, agent run
s 93 and 

### W0218 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_619_TICKET_28_READING_SCOUT.md | line 17 | characters 5520 to 6924 of 24887
 the tape), the two lines being two layers among the rest; or left as the search for one figure.","statement_kind":"open_question","inference":false,"said_by":"Claude","said_on":null,"mentions":["ticket 48"]},{"line_start":9164,"line_end":9165,"quote":"and is now holding some significance it shouldn't\". DECIDED BY HIM: THE NUMBER HAS NO STANDING.","text":"Greg said the number was arbitrarily put in there and is now holding some significance it shouldn't; decided by him, the number has no standing.","statement_kind":"decision","inference":false,"said_by":"Greg","said_on":"2026-11-29","mentions":[]},{"line_start":9170,"line_end":9171,"quote":"aside. (3) Where the [figure deleted] stands in a live document as if it were a rule","text":"Builder 392's calculation is NOT made; its plan stands in git as written, marked as set aside.","statement_kind":"state","inference":true,"said_by":"Claude","said_on":null,"mentions":["builder 392"]},{"line_start":9171,"line_end":9173,"quote":"(3) Where the [figure deleted] stands in a live document as if it were a rule (Markets `CLAUDE.md`, the dipole","text":"A line is to be added beside the [figure deleted] wherever it stands in a live document as if it were a rule (Markets CLAUDE.md, the dipole research section; the first decider's page), saying what it is; nothing is taken out.","statement_kind":"plan","inference":true,"said_by":"Claude","said
_on"

### W0219 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_628_TICKET_28_READING_SCOUT.md | line 17 | characters 3422 to 4927 of 5508
e, no build, no run),","text":"The go put to Greg is to lay the trades from the kept journal and the sheet only, with no engine, no tape, no build and no run.","statement_kind":"open_question","inference":false,"said_by":null,"said_on":null,"mentions":["kept journal","sheet"]},{"line_start":10241,"line_end":10242,"quote":"each of the 534 trades on its own line: where its own rule's","text":"The laying put to Greg records, for each of the 534 trades on its own line, where its own rule's written close fell.","statement_kind":"open_question","inference":false,"said_by":null,"said_on":null,"mentions":["534 trades"]},{"line_start":10245,"line_end":10245,"quote":"real trial and its after-the-fact root point, ticket 11 behind it,","text":"Ticket 05's check on the real trial and its after-the-fact root point can move without a word of his, with ticket 11 behind it.","statement_kind":"plan","inference":false,"said_by":"scout agent","said_on":null,"mentions":["ticket 05","ticket 11"]},{"line_start":10245,"line_end":10245,"quote":"ticket 44's builder points, ticket 45's later","text":"Ticket 44's builder points can move without a word of his; ticket 45's later tickets are listed with them.","statement_kind":"plan","inference":false,"said_by":"scout agent","said_on":null,"mentions":["ticket 44","ticket 45"]},{"line_start":10251,"line_end":10251,"quote":"to the main session's answer on the 
sheet's data and its one thing put","text":"Greg's words of 2026-11-29 answer the main session's answer o

### W0220 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 16 | characters 0 to 57 of 57
  - RT = PAP/reviews-20261124/ticket-45-readers-20261129/

### W0221 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 21 | characters 0 to 638 of 638
- Reviewer reports: each of the reports in R and RT was searched (not read whole) for every one of the 326 seven-character ids (one alternation grep per folder, output every hit), and for the point labels of the commits (V, W, U, T, S, Y, C, D, E, B, A, X, P1 to P15, R0 to R7, F1 to F4). Read whole: R/REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md, R/REVIEW_RUN_492_TICKET_20_THE_ONE_READ.md, R/REVIEW_RUN_490_TICKET_50_THE_ONE_READ.md, R/REVIEW_RUN_485_TICKET_28_THE_ONE_READ.md. Not read whole: the other reports in R and RT; their hits are the grep lines only. The review-20261124 folder (PAP/review-20261124/, 26 files) had no id hit.

### W0222 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 72 | characters 0 to 702 of 758
RT/READER_one_RUN_374_FINDINGS.md: 4 eec56b1, de2d342; 5 eec56b1; 44 071777f, dc44b3a, 5a5b4df, 55abdea, 7fe4a97; 47 23444fd; 94 eb66c37, 82e32cd, 821c2a0, 17869d4, e9e052f, ea885fb, 4f37c17, b465e17, 11dfcbe, c602730, 23444fd; 98 23444fd; 103 23444fd; 119 3f77478, fab6f02, 2204af7, cf8afaa, 699aeec, e3c5429, ab93da8, 8186495, 2a9d590, dfaf5f0, d51857c, a20374e, b7c86be, 23444fd; 124 b7c86be; 145 8186495, b7c86be; 148 b7c86be; 167 5ec9370, 9ace2ee, db57fa7, d4dd3b4, af8a8de; 195 73ccaa7, 522c1e3, 3336512, 6d8a1d9, 793c5af, 49c52d2, 7d39dd5, 19bbb9e, 9c5f88e, 2bd0594, b266cd9; 199 b266cd9; 206 b266cd9; 225 de2d342, 0b0d7c7, c0d4172, 6c9792b, 0fe6057, 4a20b3d, de2d342; 252 b245ee3, 3f03d0e, 11cc

### W0223 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 73 | characters 0 to 492 of 492
RT/READER_one_RUN_375_FINDINGS.md: 3 eec56b1, 080e5d3, de2d342, 080e5d3; 10 923a016, 3a98333; 27 30e11e5, b266cd9, b266cd9; 28 30e11e5, b266cd9, dcbf7dd, dca205b, 30e11e5, b266cd9, 20ffb81, 20ffb81; 30 30e11e5; 36 793c5af; 44 9add5dd, 21b358f; 45 9add5dd, 21b358f; 53 dfb5879, 344e3e6, 8be5038, f9b1920, ac505d6, 4b745fe; 61 5c5ceb8, 8ba9c2e, a210df1, 2c7c453; 62 ac505d6; 77 4f91af3; 93 703e77c, 5a9579d, 20c13a1, cd19085, 6b99c04; 101 141af10; 102 ee1c5f1; 103 7b667d7; 108 dcbf7dd, dca205b

### W0224 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 74 | characters 0 to 374 of 374
RT/READER_one_RUN_447_FINDINGS.md: 13 e07e2a1, 68342ce, 7466f9b, 618ca52; 22 9173ca4; 27 c19f5b3, 9e56eca, 3947029, 7484932, 2e522b3, e2910a0, b7c86be, 96ded7b, 080e5d3; 40 2527a9a, b719c6e, 904506f, 1459049, d66c259, 2b33a31, f73e78c, e026adc, 9a2e1b2, 4522869 (twice), 5d0d444; 49 ea0fcde, 72b3208, eb3352e, dbf16e7, e76eae5; 52 c5f8db8; 53 370a609; 54 8b2f66b; 63 8b2f66b

### W0225 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 75 | characters 0 to 702 of 747
RT/READER_two_RUN_376_FINDINGS.md: 6 eec56b1, 080e5d3, de2d342; 39 071777f; 41 dc44b3a; 43 5a5b4df, 55abdea, 7fe4a97; 78 eb66c37, 82e32cd, 821c2a0, 17869d4, e9e052f; 79 ea885fb, 4f37c17, b465e17, 11dfcbe, c602730, 23444fd; 88 23444fd; 91 23444fd; 101 3f77478, fab6f02, 2204af7, cf8afaa; 102 699aeec, e3c5429, ab93da8, 8186495; 103 2a9d590, dfaf5f0, d51857c, a20374e, b7c86be; 113 b7c86be; 127 8186495, b7c86be; 145 5ec9370, 9ace2ee, db57fa7, d4dd3b4, af8a8de; 166 73ccaa7, 522c1e3, 3336512, 6d8a1d9, 793c5af, 49c52d2, 7d39dd5, 19bbb9e, 9c5f88e, 2bd0594, b266cd9, b266cd9; 174 b266cd9; 194 de2d342, 0b0d7c7, c0d4172, 6c9792b, 0fe6057, 4a20b3d, de2d342; 216 b245ee3, 3f03d0e, 11cc642, 5a7c3dd; 228 5a7c3d

### W0226 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 76 | characters 0 to 511 of 511
RT/READER_two_RUN_377_FINDINGS.md: 4 eec56b1, 080e5d3, 080e5d3, de2d342; 15 923a016, 3a98333; 68 30e11e5, b266cd9; 69 de2d342; 72 b266cd9; 79 30e11e5, b266cd9; 97 793c5af; 122 9add5dd, 21b358f; 131 9add5dd, 21b358f; 147 dfb5879, 344e3e6, 8be5038, f9b1920, ac505d6, 4b745fe; 148 4b745fe; 174 5c5ceb8, 8ba9c2e, a210df1, 2c7c453; 183 8ba9c2e, a210df1, 2c7c453; 184 ac505d6; 223 4f91af3; 273 703e77c, 5a9579d, 20c13a1, cd19085, 6b99c04; 298 56f1ecb, 88b049b, d2715be, adc2f7b, 7b667d7, ee1c5f1, 141af10; 307 141af10

### W0227 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 77 | characters 0 to 377 of 377
RT/READER_two_RUN_448_FINDINGS.md: 9 289c6ce; 13 e07e2a1, 68342ce, 7466f9b, 618ca52; 26 c19f5b3, 9e56eca, 3947029, 7484932, 2e522b3, e2910a0, b7c86be, 96ded7b, e683693, 6cccef8, 01b1c18, 55812f7, 080e5d3; 41 2527a9a, b719c6e, 904506f, 1459049, d66c259, 2b33a31, f73e78c, e026adc, 9a2e1b2, 4522869; 57 ea0fcde, 72b3208, eb3352e, dbf16e7, e76eae5, eb3352e; 59 289c6ce; 63 eb3352e

### W0228 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 89 | characters 0 to 252 of 252
RT/READER_one_RUN_375: "point 5" at 36. RT/READER_two_RUN_376: "point 1" at 85; F1 at 169. RT/READER_two_RUN_377: "point 5" at 97. RT/READER_one_RUN_447: D1 at 15; R1, R6 at 27; P1, P5 at 40. RT/READER_two_RUN_448: P1, P4 at 13; D1 at 16; R1, R6 at 26.

### W0229 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 91 | characters 0 to 701 of 701
Run-number hits in R: 470 at REVIEW_RUN_118.md:43, REVIEW_RUN_140_TICKET_03b_THIRD.md:38, REVIEW_RUN_148_TICKET_19_FOURTH.md:115, REVIEW_RUN_231_TICKET_14_PLATFORM_CHANGE.md:29, REVIEW_RUN_426_...:22, REVIEW_RUN_471_...:1, :56, :106, :165; 475 at REVIEW_RUN_310_...:13, REVIEW_RUN_476_...:108; 484 at REVIEW_RUN_471_...:124, RT/READER_one_RUN_447_FINDINGS.md:63; 489 at REVIEW_RUN_490_...:1, :7; 491 at REVIEW_RUN_138_TICKET_25.md:124, REVIEW_RUN_492_...:1, :7; 560 at REVIEW_RUN_146_TICKET_04.md:9, :14 (these two are seconds and a wrapper, not builder 560), REVIEW_RUN_485_...:61 (a line number, `:560`), REVIEW_RUN_492_...:15 (a line number of context.py). No report of this list names builder 560.

### W0230 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 133 | characters 0 to 129 of 129
289c6ce 2026-11-29 ticket 48 R6 / ticket 50 (the plan) — R/REVIEW_RUN_439_...:9 (twice); RT/READER_two_RUN_448_FINDINGS.md:9, :59

### W0231 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 144 | characters 0 to 140 of 140
618ca52 2026-11-29 ticket 07 [R…] / ticket 40 family (id) — RT/READER_one_RUN_447_FINDINGS.md:13 (also RT/READER_two_RUN_448_FINDINGS.md:13)

### W0232 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 145 | characters 0 to 92 of 92
e76eae5 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:49 (also READER_two_448:57)

### W0233 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 146 | characters 0 to 70 of 70
7466f9b 2026-11-29 ticket 07 P3 — RT/READER_one_RUN_447_FINDINGS.md:13

### W0234 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 147 | characters 0 to 70 of 70
68342ce 2026-11-29 ticket 07 P2 — RT/READER_one_RUN_447_FINDINGS.md:13

### W0235 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 148 | characters 0 to 67 of 67
dbf16e7 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:49

### W0236 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 149 | characters 0 to 70 of 70
e07e2a1 2026-11-29 ticket 07 P1 — RT/READER_one_RUN_447_FINDINGS.md:13

### W0237 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 150 | characters 0 to 97 of 97
eb3352e 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:49 (also READER_two_448:57, :63)

### W0238 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 155 | characters 0 to 95 of 95
72b3208 2026-11-29 ticket 49 R5 — RT/READER_one_RUN_447_FINDINGS.md:49 (also READER_two_448:57)

### W0239 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 156 | characters 0 to 78 of 78
8b2f66b 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:54 (also :63)

### W0240 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 157 | characters 0 to 70 of 70
370a609 2026-11-29 ticket 49 R1 — RT/READER_one_RUN_447_FINDINGS.md:53

### W0241 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 158 | characters 0 to 89 of 89
5d0d444 2026-11-29 ticket 49 [5] — R/REVIEW_RUN_408_...:9 (also 25; RT/READER_one_447:40)

### W0242 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 159 | characters 0 to 86 of 86
9173ca4 2026-11-29 ticket 49 [4] — R/REVIEW_RUN_408_...:33 (also RT/READER_one_447:22)

### W0243 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 160 | characters 0 to 86 of 86
c5f8db8 2026-11-29 ticket 49 [3] — R/REVIEW_RUN_408_...:17 (also RT/READER_one_447:52)

### W0244 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 161 | characters 0 to 109 of 109
ea0fcde 2026-11-29 ticket 49 [1] — R/REVIEW_RUN_408_...:25 (also 27; RT/READER_one_447:49; READER_two_448:57)

### W0245 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 163 | characters 0 to 111 of 111
4522869 2026-11-29 ticket 39 P5 — R/REVIEW_RUN_382_...:31 (also 41–46; RT/READER_one_447:40, READER_two_448:41)

### W0246 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 164 | characters 0 to 96 of 96
9a2e1b2 2026-11-29 decider_v2 P4 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)

### W0247 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 165 | characters 0 to 80 of 80
e026adc 2026-11-29 decider_v2 P3 — RT/READER_one_447:40 (also READER_two_448:41)

### W0248 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 166 | characters 0 to 80 of 80
f73e78c 2026-11-29 decider_v2 P2 — RT/READER_one_447:40 (also READER_two_448:41)

### W0249 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 167 | characters 0 to 80 of 80
2b33a31 2026-11-29 decider_v2 P1 — RT/READER_one_447:40 (also READER_two_448:41)

### W0250 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 168 | characters 0 to 159 of 159
eec56b1 2026-11-29 ticket 07 [4] — RT/READER_one_RUN_374_FINDINGS.md:4 (also :5; R/REVIEW_RUN_376_...:32; READER_one_375:3; READER_two_376:6; READER_two_377:4)

### W0251 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 169 | characters 0 to 122 of 122
080e5d3 2026-11-29 ticket 09 R6 — R/REVIEW_RUN_376_...:32 (also RT/READER_one_375:3; READER_one_447:27; READER_two_448:26)

### W0252 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 170 | characters 0 to 70 of 70
55812f7 2026-11-29 ticket 09 R5 — RT/READER_two_RUN_448_FINDINGS.md:26

### W0253 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 171 | characters 0 to 70 of 70
01b1c18 2026-11-29 ticket 09 R4 — RT/READER_two_RUN_448_FINDINGS.md:26

### W0254 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 172 | characters 0 to 70 of 70
6cccef8 2026-11-29 ticket 09 R3 — RT/READER_two_RUN_448_FINDINGS.md:26

### W0255 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 173 | characters 0 to 70 of 70
e683693 2026-11-29 ticket 09 R2 — RT/READER_two_RUN_448_FINDINGS.md:26

### W0256 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 174 | characters 0 to 95 of 95
96ded7b 2026-11-29 ticket 09 R1 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)

### W0257 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 175 | characters 0 to 85 of 85
20ffb81 2026-11-29 ticket 14 D — R/REVIEW_RUN_375_...:28 (also RT/READER_one_375:112)

### W0258 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 177 | characters 0 to 104 of 104
21b358f 2026-11-29 ticket 16 — RT/READER_one_RUN_375_FINDINGS.md:44 (also :45; READER_two_377:122, :131)

### W0259 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 179 | characters 0 to 95 of 95
e2910a0 2026-11-29 ticket 09 R6 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)

### W0260 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 180 | characters 0 to 95 of 95
2e522b3 2026-11-29 ticket 09 R5 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)

### W0261 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 181 | characters 0 to 96 of 96
d66c259 2026-11-29 decider_v2.md — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)

### W0262 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 182 | characters 0 to 105 of 105
1459049 2026-11-29 decider_v2 condition 7 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)

### W0263 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 183 | characters 0 to 95 of 95
7484932 2026-11-29 ticket 09 R4 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)

### W0264 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 184 | characters 0 to 95 of 95
3947029 2026-11-29 ticket 09 R3 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)

### W0265 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 185 | characters 0 to 95 of 95
9e56eca 2026-11-29 ticket 09 R2 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)

### W0266 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 186 | characters 0 to 95 of 95
c19f5b3 2026-11-29 ticket 09 R1 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)

### W0267 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 187 | characters 0 to 110 of 110
a20374e 2026-11-29 ticket 05 [9]/[10] family — RT/READER_one_RUN_374_FINDINGS.md:119 (also READER_two_376:103)

### W0268 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 188 | characters 0 to 83 of 83
d51857c 2026-11-29 ticket 05 [10] — RT/READER_one_374:119 (also READER_two_376:103)

### W0269 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 189 | characters 0 to 114 of 114
9add5dd 2026-11-29 ticket 16 aws files — RT/READER_one_RUN_375_FINDINGS.md:44 (also :45; READER_two_377:122, :131)

### W0270 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 190 | characters 0 to 100 of 100
904506f 2026-11-29 ticket 39 point 9 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)

### W0271 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 191 | characters 0 to 100 of 100
b719c6e 2026-11-29 ticket 39 point 6 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)

### W0272 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 192 | characters 0 to 109 of 109
2527a9a 2026-11-29 ticket 39 points 1 2 4 5 8 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)

### W0273 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 193 | characters 0 to 228 of 228
23444fd 2026-11-29 ticket 37 / 05 06 family — R/REVIEW_RUN_310_TICKETS_05_06_THE_ONE_READ.md:9 (also R/REVIEW_RUN_325_...:32; R/REVIEW_RUN_382_...:32, :52; RT/READER_one_374:47, :94, :98, :103, :119; READER_two_376:79, :88, :91)

### W0274 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 194 | characters 0 to 103 of 103
dfaf5f0 2026-11-29 ticket 05 06 verbs — RT/READER_one_RUN_374_FINDINGS.md:119 (also READER_two_376:103)

### W0275 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 195 | characters 0 to 102 of 102
2a9d590 2026-11-29 ticket 05/06 confidence [19]–[21] — RT/READER_one_374:119 (also READER_two_376:103)

### W0276 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 196 | characters 0 to 95 of 95
8186495 2026-11-29 ticket 06 [15] — RT/READER_one_374:119 (also :145; READER_two_376:102, :127)

### W0277 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 197 | characters 0 to 83 of 83
ab93da8 2026-11-29 ticket 06 [14] — RT/READER_one_374:119 (also READER_two_376:102)

### W0278 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 198 | characters 0 to 83 of 83
e3c5429 2026-11-29 ticket 06 [18] — RT/READER_one_374:119 (also READER_two_376:102)

### W0279 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 199 | characters 0 to 83 of 83
699aeec 2026-11-29 ticket 06 [13] — RT/READER_one_374:119 (also READER_two_376:102)

### W0280 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 200 | characters 0 to 83 of 83
cf8afaa 2026-11-29 ticket 05 [12] — RT/READER_one_374:119 (also READER_two_376:101)

### W0281 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 201 | characters 0 to 83 of 83
2204af7 2026-11-29 ticket 05 [11] — RT/READER_one_374:119 (also READER_two_376:101)

### W0282 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 202 | characters 0 to 82 of 82
fab6f02 2026-11-29 ticket 05 [9] — RT/READER_one_374:119 (also READER_two_376:101)

### W0283 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 203 | characters 0 to 149 of 149
b266cd9 2026-11-29 ticket 14 — RT/READER_one_374:195 (also :199, :206; READER_one_375:27, :28; READER_two_376:166, :174; READER_two_377:68, :72, :79)

### W0284 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 204 | characters 0 to 103 of 103
30e11e5 2026-11-29 ticket 14 — RT/READER_one_375_FINDINGS.md:27 (also :28, :30; READER_two_377:68, :79)

### W0285 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 205 | characters 0 to 92 of 92
2bd0594 2026-11-29 ticket 38 SOURCE_COMMIT — RT/READER_one_374:195 (also READER_two_376:166)

### W0286 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 206 | characters 0 to 131 of 131
3f77478 2026-11-29 ticket 05 [10] — RT/READER_one_374:119 (also READER_two_376:101? see A1; READER_two_376:103 for 3f77478 at :101)

### W0287 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 207 | characters 0 to 84 of 84
c602730 2026-11-29 ticket 04 point 3 — RT/READER_one_374:94 (also READER_two_376:79)

### W0288 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 208 | characters 0 to 84 of 84
11dfcbe 2026-11-29 ticket 04 point 2 — RT/READER_one_374:94 (also READER_two_376:79)

### W0289 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 209 | characters 0 to 134 of 134
af8a8de 2026-11-29 ticket 32 — R/REVIEW_RUN_303_TICKET_32_THE_ONE_READ.md:9 (also :10, :12; RT/READER_one_374:167; READER_two_376:145)

### W0290 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 210 | characters 0 to 78 of 78
d4dd3b4 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)

### W0291 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 211 | characters 0 to 78 of 78
db57fa7 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)

### W0292 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 212 | characters 0 to 78 of 78
9ace2ee 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)

### W0293 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 213 | characters 0 to 78 of 78
5ec9370 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)

### W0294 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 214 | characters 0 to 84 of 84
b465e17 2026-11-29 ticket 04 point 1 — RT/READER_one_374:94 (also READER_two_376:79)

### W0295 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 215 | characters 0 to 139 of 139
9c5f88e 2026-11-29 ticket 38 A B3 B4 E2 E3 — R/REVIEW_RUN_286_TICKET_38_THE_ONE_READ.md:13 (also RT/READER_one_374:195; READER_two_376:166)

### W0296 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 216 | characters 0 to 100 of 100
141af10 2026-11-29 ticket 46 — RT/READER_one_RUN_375_FINDINGS.md:101 (also READER_two_377:298, :307)

### W0297 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 217 | characters 0 to 76 of 76
7fe4a97 2026-11-29 ticket 02 — RT/READER_one_374:44 (also READER_two_376:43)

### W0298 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 218 | characters 0 to 76 of 76
55abdea 2026-11-29 ticket 03 — RT/READER_one_374:44 (also READER_two_376:43)

### W0299 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 219 | characters 0 to 76 of 76
5a5b4df 2026-11-29 ticket 02 — RT/READER_one_374:44 (also READER_two_376:43)

### W0300 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 220 | characters 0 to 99 of 99
5a7c3dd 2026-11-29 ticket 25 step (b) — RT/READER_one_374:252 (also :265; READER_two_376:216, :228)

### W0301 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 221 | characters 0 to 90 of 90
ee1c5f1 2026-11-29 ticket 46 — RT/READER_one_375_FINDINGS.md:102 (also READER_two_377:298)

### W0302 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 222 | characters 0 to 150 of 150
4f37c17 2026-11-29 ticket 04 family — R/REVIEW_RUN_279_TICKET_04_THE_ONE_READ.md:11 (also 33, 43, 50, 56, 63; RT/READER_one_374:94; READER_two_376:79)

### W0303 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 223 | characters 0 to 90 of 90
7b667d7 2026-11-29 ticket 46 — RT/READER_one_375_FINDINGS.md:103 (also READER_two_377:298)

### W0304 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 224 | characters 0 to 81 of 81
19bbb9e 2026-11-29 ticket 38 B2 — RT/READER_one_374:195 (also READER_two_376:166)

### W0305 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 225 | characters 0 to 99 of 99
4f91af3 2026-11-29 manifest_check verb — RT/READER_one_375_FINDINGS.md:77 (also READER_two_377:223)

### W0306 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 226 | characters 0 to 106 of 106
4b745fe 2026-11-29 platform-scope reads — RT/READER_one_375_FINDINGS.md:53 (also READER_two_377:147, :148)

### W0307 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 227 | characters 0 to 86 of 86
7d39dd5 2026-11-29 ticket 38 point 7 — RT/READER_one_374:195 (also READER_two_376:166)

### W0308 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 228 | characters 0 to 86 of 86
49c52d2 2026-11-29 ticket 38 point 6 — RT/READER_one_374:195 (also READER_two_376:166)

### W0309 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 229 | characters 0 to 108 of 108
2c7c453 2026-11-29 ticket 19 — R/REVIEW_RUN_279_...:38 (also RT/READER_one_375:61; READER_two_377:174, :183)

### W0310 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 230 | characters 0 to 86 of 86
e12d2d1 2026-11-29 ticket 37 point 2 — RT/READER_one_374:276 (also READER_two_376:236)

### W0311 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 231 | characters 0 to 86 of 86
80d784c 2026-11-29 ticket 37 point 1 — RT/READER_one_374:276 (also READER_two_376:236)

### W0312 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 232 | characters 0 to 86 of 86
60489fd 2026-11-29 ticket 37 point 0 — RT/READER_one_374:276 (also READER_two_376:236)

### W0313 | MD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_915_THE_COMMITS_NO_REVIEWER_NAMES_AND_THE_RUN_PARTS_NO_AUDITOR_NAMES.md | line 233 | characters 0 to 121 of 121
ea885fb 2026-11-29 ticket 04 — R/REVIEW_RUN_279_...:44 (also RT/READER_one_374:94; READER_one_375? no; READER_two_376:79)

