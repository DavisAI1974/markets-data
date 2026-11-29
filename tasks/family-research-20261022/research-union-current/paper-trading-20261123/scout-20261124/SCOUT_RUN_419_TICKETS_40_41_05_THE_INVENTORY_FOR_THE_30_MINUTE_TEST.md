# Scout run 419 (Haiku): tickets 40, 41, 05, the inventory for the 30 minute test

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 3

SCOUT RUN 419, THE INVENTORY (partial: 30 of 40 tool calls used). Paths: WORK is `/home/user/markets-data/tasks/family-research-20261022/research-union-current` (no `WORK/` subfolder exists; the brief's `WORK/...` paths resolve there).

Fields: (a) what; (b) where; (c) date; (d) known-at-tick; (e) READY or NEEDS BUILDING; (f) in 2026-11-24 run. "not said" = source does not say.

GRAPHS AND LINES DRAWN
- G1 Phone-page price chart: market's traded price plus this run's paper fills, 5/30/All spans. (b) `/home/user/paper-trading-platform/paper_platform/monitor.html:24-28`; gameplan `root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md:6752-6761, 6776-6786, 6807-6811`; platform 96ba822, f30f6a8, 1c6933d, a773869. (c) 2026-11-24. (d) draws each trade print at its tape time; known-at not said. (e) READY (built and pushed; the final version was not run on the page). (f) partly: earlier graph version seen 11-24.
- G2 Frame, scales, every trade on market line, no fill marks, no triangles. (b) gameplan 6839-6845, 6873-6878, 6903-6905; platform dc7717c, a773869. (c) 2026-11-24. (d) not said. (e) READY, not deployed in a run. (f) no.
- G3 Per-trade P/L figure (gross, one trade, no total). (b) gameplan 6752-6761 (platform 96ba822, items 24, 27). (c) 2026-11-24. (d) from that trade's own fills, shown once flat; not said re tick. (e) READY. (f) no ("not yet seen drawn").
- G4 Phone-page event cards: each trade's rule, side, bid, ask, reason, times to the nanosecond. (b) gameplan 9615-9620; screenshots `paper-trading-20261123/screenshots-20261129/greg-sample-1...6`. (c) 2026-11-29. (d) not said. (e) READY (the 11-24 runs show it). (f) yes.
- G5 Three separate graphs on one clock: price, dipole at tick, exhaustion at tick (stacked pair also named). (b) gameplan 2702-2703, 3183, 3485-3526 (Markets `e8cd626`, `root/four_graphs.py`). (c) 2026-11-18, before the window; flagged. CLAUDE.md now says `four_graphs.py` was deleted; source conflict, not judged. (e) not in the 11-24 runs; NEEDS BUILDING or unclear. (f) no.

STRATEGIES AND HOLD RULES
- S1 Give-back exit: hold a paper trade until it gives back 20% of its highest open profit; Greg: "that is our hold strategy". (b) gameplan 6812-6835 (decided 2026-11-24); plan `paper-trading-platform/paper_platform/execution_plans/ngx3-...-giveback20.json`, commit 2f7cbde; loop-trial.json byte copy 47fa1c5. (c) 2026-11-24, session 23. (d) the open profit is read at each tick; "not said" as to at-tick wording. (e) READY. (f) YES, runs ea4c1d2e, 0f33fec4.
- S2 Same 20% for a trade never in profit (`"also_before_profit": true`). (b) gameplan 6839-6845, third plan file. (c) 2026-11-24. (e) READY, built and not run. (f) no.
- S3 Open question on the give-back exit: trades never in profit held to stop; re-open while holding; one-tick profit. (b) gameplan 6833-6835. Greg's call still open. (e) n/a.
- S4 The rules' own closes kept as research signals. (b) gameplan 6825-6828. (f) YES, run 058313bb.
- S5 Second decider, `decider_v2.py`, seven skips: suspended-additions, same-run, crossed-quote, divergence-at-tick, leader-weakening, book-against, dipole-against. (b) `/home/user/Markets/tools/decider/programs/decider_v2.py` (unchanged since 4522869), `decider_v2.md:1-60`; gameplan 9787-9793. (c) 2026-11-29. (d) reads state lines at the signal tick; "strictly the signal's tick" stated in md line 22-23. (e) READY (its 19 tests passed on 72b3208). (f) no; new.
- S6 Decider v1, `decider_v1.py:51`. (c) 2026-11-24 (plan_39). (e) READY. (f) no, the 11-24 runs had no decider.
- S7 The 32 rules: CL01–CL17 (`paper_platform/claude_rules.py`; CL16/CL17 not located by scout 414), CX01–CX15 (`paper_platform/rules/CX*.json` via `rulebook.py`). (c) pre-11-24. (e) READY. (f) YES.
- S8 Every-tick decider: asked at every tick; rules read on each row; second decider at a rule signal; open trade stayed in or closed by rule; "nothing" otherwise. (b) PLAN_40 foot, `paper-trading-20261123/tickets-44-20261124/PLAN_40_THE_30_MINUTE_TEST_FROM_THE_DAILY_SHEET_20261129.md` (sections added at its foot); gameplan 9549-9559, 9568-9578. (c) 2026-11-29. (e) NEEDS BUILDING: the rules fed from rows at every tick; scout 414 says the rule code takes plain values so it can be reused; builder 423 is the build point, not yet run. (f) no.
- S9 Feeder (`tools/decider/feed_rows.py`): walks stored rows, at each tick one question. (b) Markets `07fa21c`, `c4fadb8`, `83e134c`, `3e21540`; gameplan 9666-9684. (c) 2026-11-29. (d) known-at split via `known_at.split`. (e) READY (27 checks on first 50 rows; not run on stretch). (f) no.
- S10 Hold-length step analysis (how many steps left, afterwards only, never an input). (b) `PLAN_48_HOW_LONG_THE_RUN_LASTS_20261129.md`; gameplan 9383-9395, 9779-9786, 9481-9489. (c) 2026-11-29. (d) steps left: AFTERWARDS only (gameplan 9484-9486). (e) NEEDS BUILDING: `root/research_steps.py` planned; reviewer 405 not run. (f) no.
- S11 Trade-line hold study: "where market stood 1s/10s/1m/5m after open" (offered, not confirmed run). (b) gameplan 6802-6806. (c) 2026-11-24. (e) NEEDS BUILDING. (f) not run.

OBSERVATIONS AND COUNTS
- O1 437 rule-closed trades, P/L per trade: -0.009:6, -0.008:6, -0.007:19, -0.006:30, -0.005:62, -0.004:116, -0.003:80, -0.002:48, -0.001:55, 0.000:10, +0.001:5. 436 of 437 bought at ask and sold at bid; spread at open 0.001–0.007; 264 under 1 s, 4 over 1 min. (b) gameplan 6788-6799; run `064df1c2b58f46999f0276304c10d49e`. (c) 2026-11-24. (d) not said. (e) READY (stored in the run record). (f) YES (its own run).
- O2 Give-back run at 6 min: 505 opened, 107 closed by give-back, 398 open; of the 398, none above zero since open, 131 touched zero, 267 did not. (b) gameplan 6858-6866. (c) 2026-11-24. (f) YES, run ea4c1d2e.
- O3 First 70 s of give-back run: 161 openings, 38 closes, 123 holding (97 long, 26 short). (b) gameplan 6836-6838. (f) YES.
- O4 Stored run counts: orders/fills 036ed5 579/574; 06ce6b 1,905/1,874; 064df1 923/902; 058313 1,690/1,644; ea4c1d 1,710/1,684. (b) gameplan 6945-6948, 7040-7041. (c) 2026-11-24. (f) YES.
- O5 Trade-day feed counts: 9,699 tape messages in 18:30–19:00 (first trial receipt); the half hour holds 2,271 rows; 217 opening and 217 closing signals; 19 of 32 rules fired (CL03 and CL06 36 each, CL09 30, CL15 22, five CX 8 together); 123 buy, 94 sell. (b) gameplan 9521-9522, 9668-9670, 9426-9429. (c) 2026-11-29 / first trial. (e) READY.
- O6 Platform's own NG lines agree with stored lines at all 204 ticks compared; warm-up: 28 of 52 ticks took longer than the gap to the next. (b) gameplan 9671-9674. (c) 2026-11-29. (f) no.
- O7 Platform lines equal ROOT's at every sided print: passed 2026-11-23, not run since. (b) gameplan 6962-6966. (f) no.
- O8 Seven second-decider gaps counted at every signal (line 283 exhaustion no time; 310 book fallback; 292 width as text). (b) gameplan 9787-9791; reviewer 382 report NOT read by me. (e) NEEDS BUILDING (counter). (f) no.
- O9 Ticket 38 known-at table counts: 72 entries, 50 placed at tick, 18 afterwards, 4 out. (b) `KNOWN_AT_TABLE_38_20261129.json`, commit markets-data `f17a096a` (21 changes). (c) 2026-11-29. (d) the table itself. (e) READY.
- O10 Excel sheet: 458 columns, 425 to packet, 13 afterwards, 20 program's own. (b) gameplan 9-? "THE EXCEL COMPARISON" and 2026-11-29 section 28; `ROOT_short_stretch_20231002_0900.xlsx`. (e) READY.

NEW STORED LAYERS AND COLUMNS
- L1 `calc-research_columns` (327 cols: exhaustion_20s, dipole_60s, info measure, division flag; block columns afterwards). (b) `root-rows-20231002` at commit 360fdaa, `/home/user/planes.git`; `root/research_columns.py:104-174`. (c) 2026-11-18 onward. (e) READY. (f) not said.
- L2 Crypto-ng lines: `crypto-ng-tick-line-20s-<day>.parquet`, `crypto-ng-tick-lean-60s-<day>.parquet`, humps. (b) CLAUDE.md rules section; gameplan 9410-9412. (e) READY. (f) not said.
- L3 Per-tick rows: `root-rows-<day>`, 408 columns, one row per tick; counts 819,783 / 878,671 / 845,246 / 770,579. (b) gameplan 9406-9412. (e) READY.
- L4 `known_at.py` table (above, O9). (e) READY.
- L5 Per-question folder and afterwards file (planes_since.json, state.json, layers.json, afterwards_layers.json) and the separate afterwards root `<mailbox>-afterwards`. (b) `tools/kgraph/signal_packet.py:830-969`, ticket 38 notes. (c) 2026-11-29. (e) READY. Note: folder 263 MB (run 222); 217 questions 334 MB kept at `/home/user/out/trial30-kept/` (outside git).
- L6 Phone page stored record: branches `paper-runs/<run>` (seven). (f) YES.

NOT FINISHED (named)
- gameplan sessions 24 (after line 7099), 26 (7797), 27 (8083), 28 (8337), 29 (8499), 30 (8669), 31 (8899): not read in full, only keyword grep; sessions 32 and 33 (9317–9797) read.
- Strategy material NOT read: `strategy-20261123-claude/` (six files), `strategy-20261123-codex/` (EVIDENCE, VERSIONS), `STRATEGY_HANDOFF_FOR_CODEX_20261123.md`, `RESEARCH_PAPER_20261123.md`, `/home/user/out/ng-blind/strategy-20261123-codex/` (all, incl. observations/*.md). All dated 2026-11-23, before the 11-24 runs.
- Tickets: 39.md, 48.md, 38.md (only top read), PLAN_38, PLAN_48 (only described in gameplan), PLAN_09, PLAN_07_08 not read.
- Platform: views.py, static/, README.md, cx_observations.py and unsided_print_rules.py (docstrings read: CX prints follow each decision's print reference; CL16/CL17 use best bid and offer at each trade print).
- Markets: `root/calcs/*.py` docstrings not read (file list only, 18 modules); `root/research_threads.py` docstring read to line 12 only.
- `RULES_ON_TASTY_FEED_20261123.md` grep only (no graph/hold hits in its lines).
- Reviewer 382 report, scout 414 report, reviewer 417, builder 416 reports: referenced, not located by me.
Tool calls used: 30 (of 40). Tokens: about 150k. Stopped to hand back within the time limit.

## Hand-back 2 of 3

SCOUT RUN 419, SECOND PART (new items only; the first hand-back stands). Fields as before. Dates are the source's own.

1. CODEX BLIND NATURAL GAS WORK (`/home/user/out/ng-blind/strategy-20261123-codex/`, dated 2026-11-23; branch `codex/ng-blind-20261123` ad109214)
- B1 CX01–CX15 v2 paper rules, each arm/confirm/manage: CX01 VERSIONS.md:16-22; CX02 :24-30; CX03 :32-38; CX04 :40-46; CX05 :48-54; CX06 :56-62; CX07 :64-70; CX08 :72-78; CX09 :80-86; CX10 :88-94; CX11 :96-102; CX12 :104-110; CX13 :112-118; CX14 :120-126; CX15 :128-134. Reads: D = stored 60-second dipole, E = stored 20-second exhaustion (VERSIONS:8), print, best bid, best offer, reported aggressor side, exchange event, received ns. (d) Entry is knowable at q's received ns and tape position (VERSIONS:7); management and warnings read rows AFTER q, so they are NOT known at the decision tick (VERSIONS:10, :13, "after q"). (e) READY as stored columns (`rows-<day>` book and prints; `calc-research_columns-<day>` D and E). (f) not in the 11-24 runs (new).
- B2 "Earlier proposals preserved": the v1 fifteen hypotheses table, VERSIONS.md:143-169, superseded by B1 (VERSIONS:141). Same stored reads; not run.
- B3 Four passages that changed the specs (EVIDENCE.md:9-17): CX01 Oct 2 (positions 2,832→2,836), CX07 Oct 3, CX11 Oct 17, CX15 Oct 18. Each shows a price step with both quotes still; these are observations, not results.
- B4 Per-day case pages: `observations/20231002.md` read whole: 15 CX entries, each "Market conditions present" plus "Contrasting observation" with positions, print, bid, offer, D, E, aggressor, received ns (lines 5-93; CX01 at :5-9 … CX15 at :89-93). Known-at: each pair stops at q; the stored line values are the q-row values (EVIDENCE:23 "Each record stops at q"). Reads `rows-20231002-part000.parquet` and `calc-research_columns-20231002-part000.parquet`.
- B5 `observations/20231003.md`, `20231017.md`, `20231018.md`: headings only. Same layout (`## CX01`… each with the two bold passage lines). I did not open the case lines; 20231017 headings seen to CX13 only.
- B6 Pair ledgers `observations/pairs-20231002/03/17/18.parquet` (not opened): every matching p and q pair with both stored readings; EVIDENCE.md:32.
- B7 OPEN_QUESTIONS.md:5-11: per-rule questions to settle in paper (how much price moves after q; exit timing for CX05/06; quote follow for CX07-10; continued support CX11-12; warning lead CX13-14; expiry reads CX15). Not an item to run; a list.
- B8 BLIND_FORMATION.md:13: the v2 specs were written after all four trade days were inspected, so the "blind" label does not hold for v2; the file says so itself. Stated, not judged.
- Platform tie: not located. The CX rule numbers are the platform's (`paper_platform/rules/CX*.json`, per scout 414); I did not open the platform rule files, so I cannot say which VERSIONS text each JSON carries.

2. CLAUDE'S STRATEGY MATERIAL (`strategy-20261123-claude/`, dated 2026-11-23, eighteenth session; CL16/CL17 added 2026-11-24)
- C1 CL01–CL15 v2 (current rules), VERSIONS.md:61 (CL01), :75 (CL02), :89 (CL03), :102 (CL04), :118 (CL05, trade legs only), :132 (CL06), :147 (CL07), :160 (CL08), :173 (CL09, a cancel first step, faded), :188 (CL10), :202 (CL11), :215 (CL12), :229 (CL13), :241 (CL14), :255 (CL15).
- C2 CL16 (print with no side, the quote first shown by it), VERSIONS.md:270; CL17 (the print with no side, taken at the quote it traded at), :290. Added 2026-11-24 (VERSIONS:8).
- C3 The "what holds for all fifteen" rules 1-11, VERSIONS.md:28-60: decision at the tick carrying `ends_exchange_event` (:30-32); one lot per trigger (:33-36); settlement window 2:28-2:30 pm no entry (:37-38); end-of-trade-day close (:39-40); missing input = no trade (:41-42); change of side made by the span is no signal (:43-45); no seconds, mid, fill or cost (:46-49); the two lines read at the tick (:50-51); OUT list incl. Codex's strategies (:55-56). Known-at: rules 1, 6 and 8 are written as at-tick (:30-32, :43-45, :50-51).
- C4 v1 first proposals kept whole, VERSIONS.md:306-762 (CL01 :379 … CL15 :762).
- C5 EVIDENCE.md per-rule evidence: CL01/CL02 :24; CL03/CL04/CL09 :103; CL05 :131; CL06 :187; CL07/CL08 :206; CL10/CL11 :263; CL12 :299; CL13 :320; CL14 :336; CL15 :368. No heading for CL16 or CL17 in EVIDENCE.md.
- C6 EVIDENCE_COUNTS.md (counts copied from each day's `RESEARCH-THREADS-<day>.json`, lines 1-6; receipt sha256 at :8-13; each count a lead, not a result). Tables by heading (line): hump began buy (:15) and sell (:23), each with three rows (a trade received; trades left the span at a moment with no tick, none inside; same, one or more inside). Move left at first step (:31, :46, :62, :78, :94 trade leg down, :114 trade leg up) by run of best ask/bid down/up and trade leg. First level emptied by second step (:129-166, same six kinds). dipole_60s at first step (:177-242). exhaustion_20s at first step (:255-320). print against the quote, trade leg down/up (:333, :356). What a move gave back (:374-547, six kinds). What came first after a hump began, buy and sell, two starts each (:583-610). First row example: hump began buy, a trade received, one or more inside: Oct 2 1,197; Oct 3 1,211; Oct 17 1,152; Oct 18 1,156 (EVIDENCE_COUNTS:19).
- C7 OPEN_QUESTIONS.md headings: :7 strategy by strategy; :33 what paper trading needs (Greg's to say); :44 calls Claude made, his to correct; :61 later research list, not started.
- Platform tie: the source says the platform carries 17 CL versions (decisions file, 11-24) and CL16/CL17 were not located in `claude_rules.py` by scout 414 (gameplan 9592-9594). I did not check the mapping of C1 texts to platform code.

3. TICKET 39, TICKET 38, KNOWN-AT TABLE
- T1 `tickets-44-20261124/39.md` read whole: 15 claim files at `../claims-20261124/decider_v2/` (four conditions, eleven inferences); 16 claims registered in markets-data `9ca710bc` (first write), `94d4f788` (second), `b88b31c1` (third); reviewer 382 challenges (`../reviews-20261124/REVIEW_RUN_382_...`), seven more points NOT applied. Commits: Markets 2527a9a, b719c6e, 904506f, 1459049, d66c259, 2b33a31, f73e78c, e026adc, 9a2e1b2, 4522869. Known: "NO REAL QUESTION HOLDS THE DATA AT THE SIGNAL" (39.md:31-34); not tried. The 39.md "decider_v2" test: `test_decider_v2.py` 13 passed on `b9773f3` (scratch), 19 on `4522869`.
- T2 `38.md` whole: nothing new beyond the first hand-back except: the packet was not run on any real question; the first real folder is 263 MB; the one reviewer read is run 286; the test_decider.py whole run was killed for memory three times (38.md:45-47, :84).
- T3 KNOWN_AT_TABLE_38 layers placed at a tick (packet) other than the rows and calc-research_columns, one line: calc-book_totals, calc-chain_peaks, calc-flow_peak, calc-leg_peaks, calc-move_steps, calc-open_stories, calc-outside_changes, calc-peak_links, calc-peak_story, calc-quote_peaks, calc-quote_runs, calc-refills, calc-resting, calc-sweeps, calc-together, calc-turn_peaks, dipole-peaks, dipole-peaks-facts, calc-chain_peaks-facts, calc-chain_peaks-before, calc-leg_peaks-facts, calc-move_steps-facts, calc-outside_changes-facts, calc-peak_links-facts, calc-peak_story-facts, calc-quote_peaks-facts, calc-quote_runs-facts, calc-refills-facts, calc-resting-ahead, calc-resting-facts, calc-sweeps-facts, calc-together-facts, calc-turn_peaks-facts, crypto-ng-tick-lean-60s, crypto-ng-tick-line-20s, info-measure, crypto-ng-tick-humps, research-humps (except next_ columns), research-moves, crypto-ng-tick-turns (mark columns), crypto-ng-tick-tape-trades, leg-renders-index, vendor-restatements, book-pictures, research-trace-first-steps, peak-lives, native-episodes, trade-legs-6pm-to-8pm-trades (JSON `changes`, 2026-11-29). (Source: `KNOWN_AT_TABLE_38_20261129.json` entries and `changes`.)

4. GAMEPLAN SESSIONS 24-31 (lines 7000-9316): NOT DONE. My keyword grep returned hits only up to line 4236 before its output cap; I did not read 7000-9316 for trade, page, hold or count items. Only sessions 32-33 were read (earlier hand-back). Named for the coordinator to rerun or assign.

5. WHAT THE PHONE PAGE DRAWS BEYOND G1-G4 (`/home/user/paper-trading-platform/paper_platform/`)
- monitor.html:3 title; :19-20 header: venue, asset, run link, trade day, status line, connection line, latest link, stop details; :22 run history; :24-28 the price section (G1), span buttons 5/30/All; :31 "Trading events" cards section (`$cards`); :32 earlier-events link.
- views.py: `result_line` :44 (per-trade gross P/L, administrative-close tag) = G3; `trade_card` :62-184 (one trade's card: rule and side, time in and time out, entry and exit decisions, order legs, manager exits, administrative-close and instruction lines, observation and source record, interruption exposure with working orders, paper fills list); `card` :187 (one event card, G4); `stop_details` :243; `run_history` :277; `older_events_link` :285; `page` :293 (assembles the above; chart URL `/api/chart` at :338).
- Not drawn: no dipole, exhaustion, or decider answer in views.py or monitor.html (grep for dipole, exhaust, decider found no hit; the only decider-like field is `entry_rule`, "Opened by", views.py:231 and :139-141). Open trades appear only inside their trade card (:118-120, "contracts still open").

NOT READ (named): gameplan 7000-9316 (item 4); Codex observations 20231003, 20231017, 20231018 beyond headings; the pair ledgers; the platform's CX*.json and claude_rules.py (no mapping checked); views.py static/ and README.md; root/calcs docstrings (only the file list was read in part 1).

Tool calls this part: 16 (Glob, Read 39.md, Grep views.py, Read VERSIONS, Read obs 20231002, Read BLIND_FORMATION, Read EVIDENCE, Read OPEN_QUESTIONS, Grep observations headings, Grep strategy-claude headings, Read EVIDENCE_COUNTS, Read Claude VERSIONS, Read views.py 40-190, Grep gameplan (broad), Grep gameplan (keywords), Read persisted grep output). Running total for run 419: 46 calls; this is past the 40 figure, reported as a figure, not a stop.

## Hand-back 3 of 3

SCOUT RUN 419, LAST PART (item 4, lines 7000-9316). New items only.

STRETCH 7000-7100 (session 24 opening):
- N1 ROOT's two lines and book computed at every tape message in each platform run, on the tape's nanosecond times; receipt lists hashes; NOT shown equal to ROOT's stored lines since 2026-11-23 (7078-7082). Trade/line: yes. Ready (receipt). Not compared.
- N2 Plan steps 34-39 "part H": graph written while a run goes; packet from the graph per opening signal; place where an answer is applied to a strategy; "who answers at the tick" (7076-7078). NEEDS BUILDING, built with nothing plugged in.
- N3 Decision: at each opening signal the decider is asked with the graph's packet; order only on "take"; missing answer opens no trade; closing a held trade by answer is OFF while the give-back rule is in force (7086-7096). Decided by Greg, 2026-11-24.
- Stretches 7100-7150, 7200-7261, 7277-7375, 7377-8183, 8203-9316: no hit for the keywords; NOT READ by me.

STRETCH 7150-7199:
- N4 `decider_v1` (Markets 04f4378, 073f43d; agent run 87): takes each signal unless one of four grounds says skip: suspend-additions warning (CX13/CX14); same rule already open on the same run of the quote (CL16 text); offer at or below bid (CL06 text); for seven rules, dipole event flow against trade by [figure deleted] or more (7155-7161). Count only: 73 real opening signals in first seconds after 6 pm: 69 take, 4 skip (7162-7163). Trade/line: yes. Known at tick: NOT SAID (its divergence reads a dipole event minutes old, 7164 and first decider note). READY. Not in the 11-24 runs (built after).
- N5 Lines at the signal reach the decider: question carries dipole 60s and exhaustion 20s values the engine holds at the signal's own tick, plus the exchange's event time (7165-7168; platform 4bf9a66, d7bfdff, branch ccr-0ac78691-8zapbb). Known at tick: YES, "at the signal's own tick" (7167). READY (built, not run).
- N6 Closing a trade by answer: switched off, marked NOT BUILT (7170-7171). Platform change kept off Codex's branch until one tape pass shows a run with nothing plugged in is the same row for row (7172-7174).
- N7 "All of data depth" (Greg, 2026-11-24): question carries the whole order-book depth, both sides, level by level, plus every calculated line the engine holds at the signal (7185-7195). Known at tick: "nothing from after the signal" (7194). NEEDS BUILDING at that date; marked "being built" (platform agent run 90).
- N8 No data layer dropped, including MBO and all planes data (7196-7199). Greg's words.

STRETCH 7262-7276:
- N9 `tools/decider/afterwards.py` (Markets 7672c8d): joins each decision to what came after, on the 217 opening signals of run 0f33fec4; up to four trades per opening signal (rule's own plus up to three managers'), each with its own result (7265-7268). Known at tick: afterwards by design. READY (10 checks).
- N10 Journal carries open profit and highest open profit ONLY on the 325 give-back closing orders, not as a series while a trade is open (7268-7269). Count on the journal of 0f33fec4. Fact.
- N11 Hybrid design (7270-7274): a decider may be a live agent or a written program; the packet is text for an agent and whole structure for a program. Design, not a result.

HIT AT 7376 (not read): "the two lines first; every layer of the state; 28 stored planes" (the packet build, already in the first hand-back via 38.md).

STRETCH 8184-8203:
- N12 Ticket 43 (live graph follower) starts by itself at a run's first publication; built, not seen at a real run; Greg gave his go for a run on 2026-11-29 (8199-8202). This is the graph follower, not the page; listed for completeness.
- N13 Measured cost of staying on a ticket: 2,396 and 1,150 new tokens at start for a builder kept on its ticket; a new builder 17,416 then 24,046 (8195-8198). Bookkeeping; listed only because it is a count.

Tool calls this part: 5 (Read 7000-7100; Grep keyword set; Read 7150-7199; Read 7262-7277; Read 8184-8203). Grep covered the whole file, the keyword hits in 7000-9316 were 7158, 7171, 7193, 7269, 7376, 8186, 8199 (matches of 'late' inside 'later' were discarded by re-grep with word match). Not read: 7100-7150, 7200-7261, 7377-8183, 8203-9316 (except where hits were read).
