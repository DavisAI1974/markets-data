# Scout run 551 (Haiku): ticket 50, the research pieces of its part of the whole record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 551 (Haiku): ticket 50, the research pieces of ROOT_GAMEPLAN_DECISIONS.md lines 2764 to 3495

## Answer first

- Part read: ROOT_GAMEPLAN_DECISIONS.md lines 2764 to 3495, every line (the twelfth, thirteenth and fourteenth sessions, dated 2026-11-18). LAST LINE READ: 3495.
- File (abbreviated RGD below): /home/user/markets-data/tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md. Every "RGD:N" is a line of this file.
- Standing brief read: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/BRIEF_STANDING_20261124.md (abbreviated SB): lines 6 to 26 ("## Every agent") and lines 258 to 267 (the last section, "ADDED 2026-11-30, later in the thirty-seventh session", which runs to the end of the file). Its section headings were listed by a Grep first.
- Limits file read: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/run-0551.json.
- Pieces found in my part: 52 (blocks P1 to P52 below). Questions naming a reading nobody has made yet: 20 (listed apart, after the pieces).
- Trade day 2023-10-18: I opened nothing of it. Where the record gives a count for it, I copy the count as written.
- Commit ids below are copied from the record's text. I ran no git, so none is verified by git's output.
- Nothing was written anywhere. Zero writes.
- Limits: no figure of run-0551.json was passed (tool calls 13 of 60; model turns about 8 of 60; no sub-agents; no retries; no graph writes). Wall clock and the harness token sum are not visible to me; the context I used is far below max_tokens 900,000.
- Ordering: the pieces are listed in the order they first appear in my part. That order is not a rank. Where the record says two different things about a piece, both are given.

## Tool calls by name (hand-back apart; true count)

1. Read: /home/user/out/briefs/inventory-scouts-0548-0558.md
2. Read: /home/user/out/briefs/head.md
3. Grep: heading lines of SB (pattern "^#")
4. Read: RGD offset 2764 limit 120
5. Read: SB offset 6 limit 21
6. Read: RGD offset 2884 limit 120
7. Read: SB offset 258 limit 60
8. Read: RGD offset 3004 limit 120
9. Read: RGD offset 3124 limit 120
10. Read: RGD offset 3244 limit 120
11. Read: RGD offset 3364 limit 120
12. Read: RGD offset 3484 limit 12
13. Read: run-plans/run-0551.json

Total: 13 (12 Read, 1 Grep). Zero failures.

## Notes on the blocks

- "Kind" is as the record says it, or "not said". ENTRY means before or at a trade's start; HOLD while open; EXIT while open, to close; "about the quote" means the book, not a trade.
- Counts are each trade day's own, as written. None is summed or set beside another day's.
- Where the record's cautions and its later corrections or withdrawals both stand, both are given.

---

## THE PIECES

### P1. Flow over the last 20 seconds (the 20-second roll; the "flow" of piece 1)
- Kind: not said.
- Reading (record's words): "flow = bought minus sold over bought plus sold over the last 20 seconds, with the 85-in-100 level, the 5 seconds and the 45-second spacing" (RGD:2803-2806, citing `STEP1_STEP2_LAYOUTS.md` piece 1 "What it did"). It came in with the exhaustion chain programs of August 2026: `research/ng_exhaustion_chain_canonical_table_20260817.py` on Markets branch `chatgpt/ng-exhaustion-chain-phase2-20260817` (RGD:2803-2805). Piece 1 of the rebuild kept it as "the definition of the flow" (RGD:2808-2810).
- Stored columns named: `flow_20s` (RGD:2918-2919, "already stored at every tick of all four trade days"); `flow_bought_20s` and `flow_sold_20s` (RGD:3291-3292, 3358-3359); "its two 20-second flow columns" of the eleventh-session calculations (RGD:2793-2794).
- Laid against / showed: check that the 20 seconds of the new tick line equals the stored `flow_bought_20s` and `flow_sold_20s` on every tick (RGD:3291-3292). Record: "ALL FOUR PASSED every check ... the 20 seconds equal to the stored flow_bought_20s and flow_sold_20s on every tick of the trade day" (RGD:3357-3359).
- Cautions and corrections, BOTH lines:
  - Withdrawn from calculations: "nothing made on the 20-second window enters a calculation from here. It stays stored" (RGD:2787-2789); "Greg (2026-11-18): 'But if we're running 20 sec data on the renders it's worthless to get signals from. They are basically validations ...'" (RGD:2937-2939); "NO EXCEPTIONS. Nothing made on the 20-second window is a signal or enters a calculation. Its one use: a picture to confirm from." (RGD:2940-2941). Claude's recommendation to keep the 20 seconds as one exception is "REFUSED. It is not raised again." (RGD:2941-2942; the recommendation is at RGD:2917-2920).
  - Reinstated for the exhaustion render: "Where the crypto calculation used 20 seconds, 20 seconds is used, the same way." (RGD:3012-3014); "This is his latest word ... It stands beside, and after, 'No exceptions! That window gives us nothing but a visual to confirm from' of the same session. Claude does not argue the two against each other" (RGD:3015-3019); "The only difference between the two should be that was crypto and we're doing ng" (RGD:3010-3011).
  - The conflict as put to Greg: "this is how we should be calcing exhaustion" and "We can't use that data in any calculation" cannot both hold (RGD:2912-2916).
  - Origin of the 20 seconds: "So the 20 seconds was BORN in that crypto work, on July 7, and the August natural gas detector carried it on." (RGD:2906-2907). Claude's earlier statement that the crypto exhaustion had no 20-second window "was wrong" (RGD:2908-2911).
  - The 20-second line in use after the decision: whole trade day at every moment it changes (RGD:3282-3283); humps of it (RGD:3413-3420).
- Where written: RGD:2784-2801, 2803-2811, 2912-2920, 2937-2943, 3005-3019, 3282-3283, 3291-3292, 3357-3359, 3413-3420, 3444-3446 (the 20-second stored line is named in the re-store of trade day files, not as its own column).
- Trade days: stored for all four (RGD:2918-2919; RGD:3365-3367; RGD:3444-3446). No count of the flow column itself is given in my part.

### P2. The 20-second peak family (the eleventh-session calculations on the 20-second roll)
- Kind: not said.
- Reading (record's words): taken out of calculations: "wholly `flow_peak`, `peak_story`, `peak_links`, `open_stories`, `chain_peaks`, `dipole_peaks`; the peaks-in-play parts of `quote_peaks`, `leg_peaks`, `outside_changes`, `resting` and `move_steps`, and its two 20-second flow columns; the 20-second kind in `turn_peaks` and in Desktop's peak lives; the exhaustion pages and the orange line of the dipole pictures" (RGD:2792-2796).
- Laid against / showed: "every piece built after it that reads 'the peak' took the 20 seconds in with it: twelve of the seventeen calculations" (RGD:2808-2811).
- Cautions and corrections, BOTH lines: withdrawn from calculation (RGD:2784-2801, "DECIDED (Greg, 2026-11-18)"); but the exhaustion render is later "built crypto-exact" with its 20 seconds (RGD:3005-3019; see P1). The exhaustion sheets built on this family were removed (RGD:3389-3392; see P43).
- Where written: RGD:2784-2801, 2808-2811, 3005-3019, 3389-3392.
- Trade days: the record does not name trade days for the list at RGD:2792-2801.

### P3. Native's dipole record (the recorded dipole on the 20-second roll)
- Kind: not said.
- Reading: "Native's record uses the same roll" (RGD:2806-2807); "Native's dipole record stands on the same 20-second roll (and its own 85 in 100, 45 seconds and 50 seconds)" (RGD:2796-2798).
- Laid against / showed: "the dipoles born WITH a trade in their birth second (288, 335, 267, 315 on the four trade days) agree with our tape, and about nine in ten are the same event as an exhaustion peak" (RGD:2986-2989). This is the eleventh session's record, not re-counted in my part.
- Cautions and uses, BOTH lines: "it enters no calculation either; it can still be drawn as marks" (RGD:2796-2798); "used ONLY to say where to look and is drawn as a mark (the second it was born). It is made on the 20-second window and enters no calculation" (RGD:3001-3003).
- Where written: RGD:2796-2798, 2806-2807, 2986-2989, 3001-3003.
- Trade days: four (RGD:2987).

### P4. Dipoles born with a trade; the first trade of a trade leg inside the birth second
- Kind: not said.
- Reading: "Counted (a read of stored files of trade day Oct 17 ...): of the 267 dipoles born with a trade, 90 have the FIRST trade of a trade leg inside their birth second (87 have a 'leg started' line there, 87 a 'leg ended' line, 79 a 'new furthest price' line)" (RGD:2991-2993).
- Laid against / showed:
  - Oct 17 (RGD:2991-2993): 90 of 267.
  - Not compared with any second with a trade: "by itself it does not say the dipoles pick out leg starts" (RGD:2993-2994).
  - All four, counts as written (RGD:3250-3252): 99 of 288; 118 of 335; 90 of 267; 97 of 315 dipoles born with a trade have the first trade of a trade leg in the birth second. Of all seconds with a trade: 4,088 of 10,330; 4,595 of 11,482; 3,803 of 9,963; 3,532 of 9,405. The record: "About a third either way." The day order of the four is the order the record lists them in (RGD:3248), and 267 is Oct 17 (RGD:2991).
  - The two printed (Oct 17): born 20:28:01 and 20:46:56 Eastern, trade legs 79 and 85 (RGD:2995-2997).
- Cautions and later correction, BOTH lines: "The other three trade days are not counted yet" (RGD:2994) is superseded by the four-day counts (RGD:3250-3252). "Nothing in the records counts dipoles against TRADE LEGS" (RGD:2986-2987) was the state before the count.
- Where written: RGD:2983-2999, 3248-3252.
- Trade days: Oct 17 (RGD:2991-2997); all four (RGD:3250-3252).

### P5. Exhaustion with no window (layout "Exhaustion with no window", book form and flow form)
- Kind: not said.
- Reading: "exhaustion worked out again on the moves the market itself makes, start to each step to end, with no clock span anywhere: the book form (the July one) and the flow form (the crypto one)" (RGD:2822-2824; layout in `STEP1_STEP2_LAYOUTS.md`, "Exhaustion with no window", RGD:2822).
- Laid against / showed: nothing built.
- Cautions and correction, BOTH lines: "PUT TO HIM, NOT APPROVED ... Nothing is written or run until his yes." (RGD:2822-2824). "The layout ... stays unbuilt: overtaken by the crypto-exact calculation (handoff O, open item 7)." (RGD:3080-3081).
- Where written: RGD:2822-2824, 3080-3081.
- Trade days: none.

### P6. Book exhaustion of the July natural gas work (book support collapsed)
- Kind: about the quote and not a trade.
- Reading: "how much the resting orders leaned toward the move at its start, minus how much they leaned toward it at its high ('book support collapsed'); with it, how much the side being eaten had thinned, and the gap at the high against the gap at the start" (RGD:2813-2816). Files: `research/kalshi/month_characterize.py` and `event_move_baseline.depth_features` (RGD:2812-2813).
- Laid against / showed: none in my part.
- Cautions: "that work was not free of fixed spans" (RGD:2817-2818); see P7. Stands: "the July 14 natural gas exhaustion (`month_characterize.py`) is a read of the book with no 20 seconds" (RGD:2909-2911).
- Where written: RGD:2812-2816, 2909-2911, 2822-2824 (the book form put to Greg).
- Trade days: the record gives no trade day for the July work in my part.

### P7. July natural gas fixed spans (60 seconds; 30 minutes; 300 seconds in 10 bins)
- Kind: not said.
- Reading: "The first push was the best price inside 60 seconds; the turn was looked for inside 30 minutes; the order-flow dipole beside it was read over the 300 seconds before the move, in 10 bins" (RGD:2817-2819).
- Laid against / showed: none stated.
- Cautions: "Neither used 20 seconds; both used a span. The span is what has to go, not the idea." (RGD:2820-2821).
- Where written: RGD:2817-2821.
- Trade days: the record gives none in my part.

### P8. Crypto info-dipole exhaustion (`odcore/info_dipole.py`): late half against early half
- Kind: not said.
- Reading: "the crypto version (`odcore/info_dipole.py`) read exhaustion as the buy-against-sell balance in the late half of the 30 one-minute bars before entry against the early half" (RGD:2819-2821).
- Laid against / showed: none stated.
- Cautions: "Neither used 20 seconds; both used a span." (RGD:2820-2821).
- Where written: RGD:2818-2821.
- Trade days: crypto market (not natural gas); no trade day in my part.

### P9. Crypto book lean (the resting order lean over the ten price levels, once a second)
- Kind: about the quote and not a trade.
- Reading: "bid size minus ask size over bid size plus ask size, over the ten price levels nearest the price, read once a second from the Kraken and Coinbase books" (RGD:2851-2853). Files: `research/shape_s71/early_signal.py` (written July 8), `research/shape_s71/fit_shapes.py`, `research/shape_s71/lookahead_sweep.py`, `S77_REVIEW_FOR_CHATGPT.md` (July 11) (RGD:2848-2850).
- Laid against / showed: "A lean of the book is a state at one moment. It needs no window." (RGD:2853-2854). "direction came from the book's lean, and the shape told how much and how long" (RGD:2868-2869).
- Cautions and corrections, BOTH lines: Claude's statement that the crypto exhaustion had no 20-second window "was wrong; it was drawn from the later files kept on `archive/crypto`" (RGD:2908-2910). "What stands: ... the July 8 to 11 crypto signal is the book's lean." (RGD:2910-2911). Levels 2 to 10: "the July exhaustion calculation never read levels 2 to 10. They were used by a different crypto calculation (the resting book's lean, July 8 to 11)" (RGD:3209-3211).
- Where written: RGD:2848-2854, 2868-2869, 2906-2911, 3209-3211.
- Trade days: crypto (Kraken and Coinbase); no trade day in my part.

### P10. Crypto July 7 onset-to-exhaustion arcs (the "Kraken onset->exhaustion" picture; `regroup2.py`)
- Kind: not said.
- Reading (record's words): "Flow = bought minus sold over bought plus sold, over a ROLLING 20 SECONDS (SMOOTH_SEC = 20), on a time grid, turned to the trade's own side, from 45 seconds before the trade's entry (the onset) to 60 after. Each line of the picture is the mean of that over the trades of one kind (short or long by the median length; winner or loser by the result)." (RGD:2901-2904). The four panels: "long-winner, long-loser, short-loser, short-winner, the mean flow of five coins from 45 seconds before the onset to 60 after" (RGD:2831-2833). Script: `research/shape_s71/regroup2.py` on Markets `75b15fa` (branch `claude/davisai-s71-counterparty-capacity-sf1168`), with `shape_arc.py`, `arc_gate.py`, `two_shapes.py`, `SESSION_HANDOFF_2026-07-07_S71.md`, `SIGNAL_SHAPE_DIRECTION_S71.md` (RGD:2892-2896). Settled from the code: "the onset is a FILL (the first trade on the other side after a turn)"; "the fees touch only the result that is now disregarded, so no fee is in any drawn value" (RGD:3058-3061).
- Laid against / showed: Greg's words: "the crypto exhaustion graphs were basically good enough on their own to trade from" (RGD:2838-2839). Checked on the crypto session's saved values, told to Greg first: "on all 20 lines the two largest steps are at 0.0 and at 20.0" (RGD:3058-3060).
- Cautions and corrections, BOTH lines:
  - "every line of his July 7 graphs breaks straight up or down at exactly 0 and at exactly 20 seconds ... That is something in how the picture was put together ... not the market; which, cannot be told without the script." (RGD:2859-2861). Later "settled from the code" (RGD:3052-3060).
  - "Under the rules of this work that is averaging, a label and a rank." (RGD:2862-2864).
  - "WRONG ON THE MAIN POINT, CORRECTED TWO ENTRIES BELOW: the July 7 graphs were made on a 20-second roll of trades." (RGD:2845-2846).
  - Mean and median: "PUT TO HIM, NOT APPROVED" (RGD:3072-3076); then withdrawn (RGD:3106-3114; see P16).
  - Winner and loser: withdrawn (RGD:3029-3033; see P15).
- Where written: RGD:2831-2833, 2838-2839, 2845-2846, 2859-2864, 2892-2896, 2901-2905, 3052-3061, 3072-3076, 3106-3114.
- Trade days: crypto, five coins (RGD:2831-2832; 3069-3070 "five coins against one contract"). No natural gas trade day.

### P11. Crypto shape test (S77 2d): matching a trade's entry shape to the winner shapes
- Kind: ENTRY (the record's "a trade's entry shape").
- Reading: "matching a trade's entry shape to the winner shapes did not lift the result; a winner and its losing twin had the same entry shape; direction came from the book's lean, and the shape told how much and how long" (RGD:2865-2869). Source: `S77_REVIEW_FOR_CHATGPT.md` (2d) (RGD:2865-2866).
- Laid against / showed: "did not lift the result" (RGD:2866-2867). "In his pasted panels the winner and the loser of the same length do look alike." (RGD:2868-2869, Claude's read).
- Cautions and correction, BOTH lines: "Not established in this session: when and where the crypto sessions corrected the winner and loser reading. The review of 2026-07-11 ... says a winner and its losing twin shared the same entry shape and that turning a loser's side round made it a winner: that may be the correction he means." (RGD:3037-3039).
- Where written: RGD:2865-2869, 3037-3039.
- Trade days: crypto; none in my part.

### P12. Crypto refrag fingerprint of each trade (128 numbers from the 30 minutes before entry)
- Kind: ENTRY (the record: "from the 30 minutes before entry").
- Reading: "the fingerprint of each trade (128 numbers from the 30 minutes before entry; about 1,919 signatures over 12 cells, June 2026)" (RGD:2898-2899). "The refrag program itself is on his E: drive, not in the repository (only `markets_adapter.py` is)." (RGD:2899-2900).
- Laid against / showed: none in my part. "none of those four scripts uses refrag ... The graphs did not go through it." (RGD:2897-2898).
- Cautions: as quoted.
- Where written: RGD:2897-2900.
- Trade days: crypto, June 2026; none named.

### P13. Crypto dipole-dive picture (Greg's pasted reference: "Dipole (flow) over Price, 2000 winners, aligned to the turn")
- Kind: not said.
- Reading: pasted reference (RGD:2830-2831); "This is different data but this is how we should be calcing exhaustion" (RGD:2837-2838).
- Laid against / showed: none stated in my part.
- Cautions (Greg's words): "Some of this might be repeat posts but desktop started doen this road ... It was the bad data but the foundation has been laid to get to the crypto level putput renders" (RGD:2840-2841).
- Where written: RGD:2830-2841.
- Trade days: crypto; none in my part.

### P14. Desktop's earlier pictures and files (flow lean and midpoint around the birth; births above and below their level against matched controls; first-event curves)
- Kind: not said.
- Reading: "Desktop's earlier pictures on the four trade days (the flow lean and the midpoint around the birth; the share of births above and below their level against matched controls; the first-event curves)" (RGD:2832-2834). File: `desktop-old-family-chain-on-clock-20261117/flow-60s-before-and-after-<trade day>.parquet` (RGD:3078-3079), "a record only". Desktop's start "IS on the branch" (RGD:3078-3079).
- Laid against / showed: none stated.
- Cautions and correction, BOTH lines: "Desktop's start IS on the branch ... a record only" (RGD:3078-3079). "No exhaustion render made on the earlier, bad data was found on either repository's live branches: Desktop's earlier pictures were never on the branch." (RGD:3397-3399).
- Where written: RGD:2794-2795, 2800, 2832-2834, 2840-2841, 3023-3024, 3078-3079, 3397-3399.
- Trade days: "on the four trade days" (RGD:2833).

### P15. Winner and loser labels (the crypto result, `net_bps`)
- Kind: not said.
- Reading: "winner or loser (whether it made money)" (RGD:2857-2858); "winner or loser by the result" (RGD:2901-2904). The crypto result: "`net_bps`, with fees, fills and a stop inside it" (RGD:3031-3033).
- Laid against / showed: "the winner and the loser of the same length do look alike" (RGD:2868-2869).
- Cautions and withdrawal, BOTH lines: "We looked at winner and loser incorrectly. We corrected our thinking later so completely disregard those labels" (RGD:3029-3030). "No winner or loser label is made, drawn, carried over or used ... It is the one part of the crypto calculation that is not carried over." (RGD:3031-3033). The review may be the correction he means (RGD:3037-3039).
- Where written: RGD:2857-2858, 2868-2869, 2901-2904, 3029-3039.
- Trade days: crypto.

### P16. Crypto average line per kind (the mean; short or long by the median)
- Kind: not said.
- Reading: "each line of the picture is the mean of that over the trades of one kind (short or long by the median length ...)" (RGD:2901-2904). Put to Greg: "(2) the mean and the median (each line an AVERAGE of many trades' arcs, named in that word; short or long by the middle length)" (RGD:3074-3076). Claude's call: "the mean line and the split are made in the PICTURE only" (RGD:3097-3100).
- Laid against / showed: "the crypto average of each kind was a simplified version made to check the equations and outputs; it is not carried over" (RGD:3106-3109). Greg: "we took the average of the trade types to get a simplified version to run for each type to validate the equations and outputs. We will want to do our trades individually" (RGD:3102-3105).
- Cautions and withdrawal, BOTH lines: "Under the rules of this work that is averaging, a label and a rank." (RGD:2862-2864). "NO AVERAGE LINE AND NO SHORT OR LONG SPLIT in the natural gas exhaustion render." (RGD:3106-3108). "The at-least-8 rule goes with them (it only guarded a mean)." (RGD:3113-3114).
- Where written: RGD:2862-2864, 2901-2904, 3072-3076, 3097-3114.
- Trade days: crypto.

### P17. Short and long by trade length (measured, not labelled before the run)
- Kind: not said.
- Reading: "We will want to see how the long and short prints behave but not give them that label prior to run" (RGD:3123-3124). "Each trade's own length (onset to end) is written down as a measured number, like its side and its times." (RGD:3125-3126). "How the longer and the shorter trades behave is looked at AFTER the run, from the single trades." (RGD:3127).
- Laid against / showed: none in my part.
- Cautions: "No 'short' or 'long' label is put on a trade before the run, and none is stored." (RGD:3124-3125). The earlier crypto split is withdrawn (RGD:3106-3114; see P16).
- Where written: RGD:3106-3114, 3123-3127.
- Trade days: none named.

### P18. Dipole at the tick (buying against selling: the latest run of buying against the latest run of selling)
- Kind: not said.
- Reading: "the size of the latest run of buying minus the size of the latest run of selling, over the two together. It changes at every trade. No clock, no count of trades, no level: the stretch is set by the last change of hands. Empty until there has been one change of hands." (RGD:2958-2963). "it adds the trades of a run together (a run's size is a sum of its trades); the single trades stay on their rows. This is a new figure; it is read off the stored runs and is not yet a stored calculation." (RGD:2963-2965). Built: `root/tick_renders.py` (pod job `ticks`) writes `tick-dipole-<trade day>.parquet`, "checked on every tick against the stored runs of `turn_peaks`" (RGD:3152-3153).
- Laid against / showed: stored: "the dipole and the exhaustion at the tick on every tick ... his three renders for the whole trade day (64, 70, 57 and 52 pictures), and the stacked pairs (99, 118, 90 and 97)" (RGD:3245-3247). The record maps the counts to the four daily branches in the order it lists them (RGD:3248). "He has not looked at them yet." (RGD:3248-3249).
- Cautions and rules, BOTH lines: "This is a new figure ... not yet a stored calculation" (RGD:2964-2965) and later stored (RGD:3245-3249). "NOTHING of the thirteenth session's tick renders (the dipole at the tick ...) ... goes into the Excel sheets, and no type, label or kind is put on any of it, until it is decided with him." (RGD:3381-3383). "Don't apply that data to the excel sheets until we discuss those first" (RGD:3377-3379).
- Why this one and not the other: RGD:2966-2968 (see P19).
- Where written: RGD:2950-2968, 3152-3156, 3245-3249, 3377-3383, 3450-3452 (the stretches of the dipole, P21).
- Trade days: all four (RGD:3245-3248).

### P19. Dipole since the price move under way started (Claude's pick of the eleventh session; not drawn first)
- Kind: not said.
- Reading: "Why this dipole and not 'since the price move under way started' (Claude's pick of the eleventh session): that line restarts at every move and most moves are one step long, so it holds one trade or none most of the time. The run against the run before is defined at every trade. Both can be drawn; this one is drawn first." (RGD:2966-2968).
- Laid against / showed: none.
- Cautions: "holds one trade or none most of the time" (RGD:2967).
- Where written: RGD:2966-2968.
- Trade days: none named.

### P20. Exhaustion at the tick: the run of trades on one side (the peak with no window; the "hitting side" of the samples)
- Kind: not said.
- Reading: "its peak with no window, as stored in `turn_peaks` (made on his word of 2026-11-17, 'calc this without the window and find the peak number'): each run of trades on one side as it builds trade by trade; its high is its last trade; it ends when the other side hits." (RGD:2957-2959). Sample: "the hitting side: the run of trades on one side as it grows trade by trade, buying up and selling down" (RGD:2874-2875). `turn_peaks` (no window) kept usable (RGD:2799-2800). Run built and stored by `root/continuing.py` (RGD:3450-3451; stored under `continuing/` on each daily branch, RGD:3476-3478).
- Laid against / showed (counts, each day its own, RGD:3458-3465): 
  - Runs of trades on one side: Oct 2 11,568; Oct 3 12,685; Oct 17 10,402; Oct 18 9,550.
  - ... a single trade: 4,151; 4,692; 3,925; 3,700.
  - ... more than one trade: 7,417; 7,993; 6,477; 5,850.
  - ... more than one trade leg under way: 1,270; 1,421; 1,358; 1,249.
  - Earlier count, Oct 17, before the run: "10,401 runs of trades on one side, 4,053 of them a single trade" (RGD:3431-3432).
- Cautions and correction, BOTH lines: "CORRECTED: Claude told him earlier that on trade day Oct 17 '4,053 runs are a single trade, so 6,348 carry on'. That 4,053 was Desktop's count of runs with no LENGTH IN TIME ... Counted by trades: 3,925 are a single trade and 6,477 hold more than one (10,402 runs ...)." (RGD:3472-3475). "a run going on under more than one trade leg is rarer than a run of more than one trade ..." (RGD:3479-3481).
- Stored commit ids as written (RGD:3476-3478): `root-rows-20231002` `36be8d2`, `-20231003` `fe6a8a8`, `-20231017` `5cb940e`, `-20231018` `6abd6c0`.
- Where written: RGD:2874-2876, 2957-2959, 3431-3432, 3450-3481.
- Trade days: all four (table at RGD:3460-3465).

### P21. Dipole stretches on one side (the dipole at the tick held on one side, from its own beginning to its own end)
- Kind: not said.
- Reading: "every stretch the dipole at the tick stays on one side, each on its own line from its own beginning to its own end, with its trades, what the trade price did across it and the stored trade legs under way" (RGD:3450-3452).
- Laid against / showed (counts, each day its own, RGD:3466-3470):
  - Stretches of the dipole on one side: Oct 2 6,880; Oct 3 7,541; Oct 17 6,056; Oct 18 5,566.
  - ... a single trade: 1,786; 1,937; 1,543; 1,427.
  - ... more than one trade: 5,094; 5,604; 4,513; 4,139.
  - ... through more than one run of trades: 4,033; 4,473; 3,658; 3,351.
  - ... more than one trade leg under way: 2,300; 2,612; 2,203; 1,986.
- Cautions: "The dipole's stretches are longer by build: the dipole only changes side when the new run outgrows the one before." (RGD:3480-3481). Greg's question on the dipole and exhaustion as single-trade outputs (RGD:3402-3405), answered by these counts.
- Stored: `continuing/` (RGD:3476-3478).
- Where written: RGD:3402-3405, 3450-3452, 3458-3481.
- Trade days: all four.

### P22. Standing side: the lean of the resting orders at the best bid against the best ask (samples)
- Kind: about the quote and not a trade.
- Reading: the standing side is "the lean of the resting orders, every tick" (RGD:2875-2876). "Two zooms ... each drawn twice: the lean at the best bid against the best ask, and the lean of the whole book" (RGD:2877-2879). "the lean at the best prices alone swings from one end to the other tick by tick and is a solid block at 600 trades" (RGD:2883-2884).
- Laid against / showed: by eye, one stretch, nothing measured (RGD:2883-2884). "A lead, not a finding." (RGD:2885).
- Cautions, BOTH lines: "part of that agreement is built in. One trade that takes the best ask is, on the same tick, a dot on the price graph, a step of the run of trades, and size gone from the best ask (so the lean at the best prices jumps)." (RGD:2928-2931). The selections "may be ADDED beside them once the tick versions of the dipole and the exhaustion exist. Not before, not instead." (RGD:2952-2953).
- Where written: RGD:2875-2885, 2928-2931, 2952-2953.
- Trade days: Oct 17 sample (RGD:2877-2878, 2926-2927).

### P23. Whole-book lean (a steady line on the sample)
- Kind: about the quote and not a trade.
- Reading: "The lean of the whole book is a steady line (0.13 to 0.25 here) that rises and falls with the price over these eight minutes. A lead, not a finding." (RGD:2884-2885).
- Laid against / showed: "it is the one of the four lines that is not moved much by a single trade, and it still rose and fell with the price in the sample: that is the part worth following." (RGD:2930-2932).
- Cautions: "A lead, not a finding." (RGD:2885).
- Where written: RGD:2877-2879, 2884-2885, 2930-2932.
- Trade days: Oct 17 sample (11:58:32 to 12:07:03 Eastern, RGD:2926-2927).

### P24. Lean over the ten price levels nearest the price (not on the rows; not made)
- Kind: about the quote and not a trade.
- Reading: "NOT ON THE ROWS: the lean over the few price levels nearest the price (what crypto read: ten levels). The rows hold the best prices and the whole-book totals. Making it is a new calculation, to be laid out for his yes." (RGD:2886-2887).
- Laid against / showed: none; not made.
- Cautions: the crypto version is at P9 (RGD:2851-2853).
- Where written: RGD:2886-2887.
- Trade days: none.

### P25. Running total of lots bought minus sold (Claude's selection in the samples)
- Kind: not said.
- Reading: "a running total of trades" (RGD:2949); "the running total of lots bought minus sold" (RGD:2952).
- Laid against / showed: none.
- Cautions: "Claude's selections ... may be ADDED beside them ... Not before, not instead." (RGD:2952-2953). "the first two sets of samples drew Claude's own selections ... in place of what he asked for" (RGD:2948-2950).
- Where written: RGD:2948-2953.
- Trade days: Oct 17 sample.

### P26. A 20-second strip (Claude's selection in the first samples)
- Kind: not said.
- Reading: "a 20-second strip" (RGD:2949). Offered as "a fourth strip if he asks" (RGD:2827-2828).
- Laid against / showed: none.
- Cautions: "the 20-second line is not in the first pictures" (RGD:2827-2828); "they are basically validations" (RGD:2937-2939); see P1.
- Where written: RGD:2827-2828, 2948-2953.
- Trade days: Oct 17 sample.

### P27. Trade price curve (the price of every trade, joined in time order; drawn smooth)
- Kind: not said.
- Reading: "The trade price curve: the price of every trade, joined in time order." (RGD:2956). "The curve passes through every trade's own price at its own timestamp (a shape-keeping curve between the points, which does not swing past them); nothing is averaged and no price is changed. Every trade is still a dot on it. Where several trades share one instant (3 of the 150; 9 of the 600) the curve goes through the last of them and the others are the dots above or below it." (RGD:2973-2977).
- Laid against / showed: drawing, sample (150 trades, 29.1 s; 600 trades, 511.6 s, from 11:58:32.200 Eastern; RGD:2877-2878, 2954-2955).
- Cautions, BOTH lines: "What the curve shows between two trades is drawing only: no trade happened there. Read the dots for what traded." (RGD:2978-2979). "Read as the trade price curve ... If he meant the stored trade legs ... that is a different line and is drawn on his word." (RGD:2980-2981). "a smooth curve through its own points is drawing only" (RGD:3220-3221). "Steps or curve is still his to say." (RGD:3370-3371).
- Where written: RGD:2873-2874, 2946-2947, 2956, 2970-2981, 3216-3222, 3368-3371.
- Trade days: Oct 17 (samples; trade 1051 at RGD:3368-3371).

### P28. Trade legs (stored: each leg from its first print to its last; "leg started", "leg ended", "new furthest price" lines)
- Kind: not said.
- Reading: "the stored trade legs (each leg from its first print to its last)" (RGD:2980-2981). "the leg's own life shaded" (RGD:2997-2998). Lines named: "leg started", "leg ended", "new furthest price" (RGD:2992-2993). "the stored trade legs under way" (RGD:3419-3420). "a trade leg usually turns on a trade from the other side, which also ends the run" (RGD:3479-3480).
- Laid against / showed: Oct 17 (RGD:2991-2993, P4); all four (RGD:3250-3252, P4).
- Cautions: see P4 ("not compared with any second that holds a trade", RGD:2993-2994, superseded by RGD:3250-3252).
- Where written: RGD:2980-2999, 3250-3252, 3419-3420, 3479-3480.
- Trade days: Oct 17 and all four (as P4).

### P29. Stacked pair (the trade leg's price curve above; the dipole at the tick below; one time axis)
- Kind: not said.
- Reading: "the trade leg's price curve above (every trade a dot, drawn smooth through them, the leg's own life shaded), the dipole at the tick below (the run of trades under way against the run before it), one axis of real timestamps. The picture runs from the first trade of the leg before to the last trade of the leg after" (RGD:2996-3000). "2 graphs stacked on top and bottom of each other" (RGD:3183-3184).
- Laid against / showed: Greg: "I am seeing spikes and dips at the same timestamps so thats promising" and "the big movements happened in all 3 at the same time and they do" (RGD:2922-2924); Claude's reading: "answered by his eye on the samples: yes. It is one stretch of trade day Oct 17 ... looked at, not measured." (RGD:2925-2927). Stored pairs: 99, 118, 90 and 97 (RGD:3245-3247).
- Cautions, BOTH lines: "part of that agreement is built in" (RGD:2928-2931). "the line in the lower graph is the dipole at the tick, not Native's" (RGD:3002-3003). The count of pairs (P4) "About a third either way." (RGD:3252).
- Where written: RGD:2922-2931, 2996-3003, 3183-3184, 3245-3252.
- Trade days: Oct 17 sample (RGD:2926-2927; 2997-2999); all four (RGD:3245-3247).

### P30. The three renders (Greg's): (1) the trade price curve; (2) the dipole at the tick; (3) the exhaustion at the tick
- Kind: not said.
- Reading: "THE THREE RENDERS ARE: (1) the trade price curve; (2) the dipole, timed at the tick; (3) the exhaustion, timed at the tick. Three separate graphs on one axis of real timestamps. No window." (RGD:2950-2951). Whole trade day, "600 trades to a picture, end to end" (RGD:3153-3154).
- Laid against / showed: Greg: "And those aren't the 3 renders I asked for" (RGD:2945-2946). Stored (RGD:3245-3247): 64, 70, 57 and 52 pictures, in the record's day order. Oct 17 picture pulled: `three-renders-20231017-035.png` (RGD:3372-3373).
- Cautions, BOTH lines: "the full day doesn't really tell us much when done on one render" (RGD:3483-3484). Nothing of the three renders into the Excel sheets (RGD:3381-3383).
- Where written: RGD:2945-2956, 2779-2782, 3153-3154, 3182-3185, 3245-3247, 3372-3373, 3381-3383, 3483-3484.
- Trade days: Oct 17 sample (RGD:2954-2955); all four stored (RGD:3245-3247).

### P31. Exhaustion render, one picture per trade (the crypto-exact arc of each trade; `crypto_ng` tick program)
- Kind: not said.
- Reading: "Each trade's picture: the 20-second flow turned to the trade's side, 45 seconds before the onset to 60 after; the onset marked; where that trade ended marked when it is inside the 60 seconds; the title gives the trade's number, the side the program took, the onset in Eastern time and how long the trade lasted." (RGD:3186-3188). "THE EXHAUSTION RENDER IS ONE PICTURE FOR EACH TRADE, WITH ONE GRAPH IN IT: that trade's own arc and nothing else." (RGD:3176-3177). "Each trade should have its own exhaustion graph. No more than one graph per render" (RGD:3174-3175). "Every arc is stored in `crypto-ng-arcs-<trade day>.parquet`, so any such picture can be drawn later from the stored arcs on his word" (RGD:3179-3181).
- Laid against / showed: printed on the Oct 17 pod: the program's trade at 11:58:40 Eastern (RGD:3212-3213). Trades 1051 to 1080, "the own graph of each of the 30 trades of the program that touch it ... each drawn as steps and as a curve" (RGD:3368-3371); trade 1051 lead-in "2.9 seconds" (RGD:3417). "64 pictures" on Oct 17 (RGD:3442-3443).
- Cautions and correction, BOTH lines:
  - The "crypto-ng-arcs" file (RGD:3180) against "None was stored" for the time-grid outputs (RGD:3234-3236). The record does not say in my part which file replaced which.
  - "the line is made for the whole trade day; the picture was cut at the crypto marks (45 seconds before the start, 60 after)" (RGD:3218-3219); hard-coded times removed (RGD:3410-3412).
  - "this is the July rules on our clock, not the July code run byte for byte" (RGD:3308-3309).
  - "NOT PROVED by any check: that the program's trades equal what the July files would have made." (RGD:3375).
  - "Not established by any check on real data yet: that the clock version's trade maker follows every branch of the July one." (RGD:3320-3322).
  - Claude's earlier call of "pages holding 40 small panels" is REFUSED (RGD:3176-3178; see P46).
- Where written: RGD:3117-3118, 3174-3181, 3186-3188, 3212-3213, 3218-3219, 3308-3309, 3320-3322, 3368-3371, 3375, 3410-3412, 3417, 3442-3443.
- Trade days: Oct 17 (the pictures); the record's count of program trades for all four is P32.

### P32. The crypto-and-ng program (the turn finder, the fill rule, the in and out rules; "crypto and ng")
- Kind: ENTRY for the fill ("in at the first trade on the other side after a turn, only if before the next turn", RGD:3279). The record names "the in and out rules" (RGD:3086) but does not spell the exit in my part; kind EXIT: not said here.
- Reading: "the turn finder, the fill rule and the in and out rules, as they were on Markets `75b15fa`" (RGD:3086-3087). "the plain one (sol's: turn amount 0.10, no early entry, no stop, a wait of 30 seconds, first in line). Recorded in the code as the natural gas row, his to change." (RGD:3094-3096). Tick version: "WHAT STAYS: every rule and every number (the 20-second line; the turn finder's lean over 60 seconds; the turn amount 0.10; in at the first trade on the other side after a turn, only if before the next turn; the wait of 30 seconds; 45 seconds before and 60 after as the least a picture shows)" (RGD:3278-3280). "The turn finder is walked over every moment the 60-second lean changes." (RGD:3280). Files: `crypto_ng/` with `flip_detector.py`, `swing_maker.py`, `info_dipole.py` byte for byte the July files; `platform.py` differs in three import lines; `PROVENANCE.md`; `ng.py` holds the natural gas row (RGD:3136-3141). Tick version on its own: `crypto_ng/tick.py` (RGD:3277; RGD:3328-3330). Pod job `root/crypto_ng_tick.py` (RGD:3282).
- Laid against / showed (program trades, nano run, as written, RGD:3360-3361): Oct 2 1,794; Oct 3 1,895; Oct 17 1,672; Oct 18 1,682. The grid run before (deleted, "not to be used", RGD:3237-3240): 1,332; 1,441; 1,251; 1,270.
- Cautions, BOTH lines:
  - The exception to "no bitcoin-era rules": "it applies to this program only and to nothing else" (RGD:3088-3089, 3142-3143). "The crypto settings were set coin by coin" and "no natural gas setup exists" (RGD:3069-3071).
  - "The setup: he named none." (RGD:3094).
  - "Its trades are not the trades a grid run makes" (RGD:3308-3309).
  - "Not established by any check ..." (RGD:3320-3322); "NOT PROVED" (RGD:3375).
  - Outputs into Excel: "ITS OUTPUTS GO INTO THE EXCEL SHEET, for OBSERVATION AND VERIFICATION ONLY" (RGD:3090-3091); planned sheets "crypto and ng <trade day>" (RGD:3170-3172); and "Don't apply any data types to the 1 day or 4 day runs of new outputs until we decide first" (RGD:3377-3380).
  - The time-grid version: code made for a time grid removed (RGD:3326-3331); the grid run's trades deleted (RGD:3237-3240, 3234-3236).
- Where written: RGD:3069-3071, 3083-3096, 3136-3143, 3167-3172, 3237-3240, 3277-3282, 3303-3310, 3320-3332, 3360-3361, 3375, 3377-3380.
- Trade days: all four (RGD:3360-3361; 3365-3367).

### P33. The onset (the fill: the first trade on the other side after a turn)
- Kind: ENTRY.
- Reading (crypto): "the onset is a FILL (the first trade on the other side after a turn), which with the 20-second roll makes the break at 0 and at 20 seconds" (RGD:3058-3059). Natural gas: "in at the first trade on the other side after a turn, only if before the next turn" (RGD:3279). "the entry gate was not used" (RGD:3058).
- Laid against / showed: crypto saved values: "on all 20 lines the two largest steps are at 0.0 and at 20.0" (RGD:3059-3060).
- Cautions: "Settled from the code" (RGD:3058). Natural gas: "Not established by any check on real data yet" (RGD:3320-3322).
- Where written: RGD:2901-2902, 3058-3060, 3278-3280, 3320-3322.
- Trade days: crypto saved values (no day named); natural gas: see P32.

### P34. Turns (the turn finder's turns and what became of each)
- Kind: ENTRY (a turn is followed by a fill or not; RGD:3279).
- Reading: "every turn and what became of it" (RGD:3283); "every turn has a line" (RGD:3293).
- Laid against / showed (Oct 17, nothing filtered, RGD:3362-3364): 4,086 turns found; 2,009 of them marked at a moment with no tick (old trades leaving the 60 seconds, nothing new traded); 248 of those as the 60 seconds emptied; 1,672 filled; 1,712 not filled before the next turn; 702 not acted on. "trade day Oct 17; the others are in their receipts" (RGD:3362).
- Cautions: the grid version's receipt (turns marked in a grid step with no trade; turns never filled) is in RGD:3150-3151 and deleted (RGD:3233-3236).
- Where written: RGD:3150-3151, 3283, 3292-3293, 3362-3364.
- Trade days: Oct 17 counts; the other three in receipts (RGD:3362), not in my part.

### P35. The 60-second lean (the turn finder's lean over 60 seconds)
- Kind: not said.
- Reading: "the turn finder's lean is 600 cells, which is 60 seconds on that grid" (RGD:3061-3062; the grid version, retired). "the turn finder's lean over 60 seconds" (RGD:3279). "the 60-second lean the same way" (RGD:3282-3283).
- Laid against / showed: none stated.
- Cautions: "Inside the turn finder the July 0 (nothing traded in the 60 seconds) is kept, because it is a rule of the program. In every stored line that moment is EMPTY with a mark, never 0." (RGD:3301-3303). "The turn finder starts at the open of the trade day, where nothing has traded and the July rule reads 0." (RGD:3299-3300, Claude's call).
- Where written: RGD:3061-3062, 3279-3280, 3282-3283, 3299-3303.
- Trade days: all four (RGD:3282-3283; 3365-3367).

### P36. Every trade on the tape has its own line
- Kind: not said.
- Reading: "EVERY TRADE ON THE TAPE on its own line (where it sits on the 20-second line, just before it and at it, and the trade of the program under way at it)." (RGD:3283-3285). "The count of trades is written first (`CRYPTO-NG-TICK-COUNT-<trade day>.json`)." (RGD:3285-3286).
- Laid against / showed: "EVERY TRADE ON THE TAPE HAS ITS OWN LINE, all four trade days, no cap: 38,127 (Oct 2); 41,410 (Oct 3); 33,703 (Oct 17); 30,739 (Oct 18). The program's own trades beside them: 1,794; 1,895; 1,672; 1,682." (RGD:3360-3361).
- Counterpart not made: "a picture for every single print is 143,979 pictures, most of them repeats of each other (many prints sit inside one event)" (RGD:3490-3492). The record does not name the trade day for 143,979.
- Cautions: "600 was only how many trades fit in one picture of the three renders, not a cap" (RGD:3197-3198). "Rum the entire trade day amount of trades but individually. There should be a lot more than 600 trades per day." (RGD:3191-3193).
- Where written: RGD:3191-3198, 3283-3286, 3360-3361, 3490-3492.
- Trade days: all four (RGD:3360-3361).

### P37. Humps of the 20-second line (the time the line stays on one side of zero)
- Kind: not said.
- Reading: "A HUMP is the time the line stays on one side of zero. It begins the moment the line comes onto that side and ends the moment it next stands at zero, is empty, or has crossed. A picture holds, whole, every hump the event touches. Where the line stands at zero or is empty at the event's own edge, that edge is the event's own." (RGD:3413-3416). Stored on its own line: `crypto-ng-tick-humps-<trade day>.parquet`, holding when and how it began and ended, the furthest the line stood, the trades inside, what the trade price did across it, and the stored trade legs under way (RGD:3418-3420). The humps and the stretches between them hold every trade once (RGD:3440-3441).
- Laid against / showed (each day its own, RGD:3423-3429; columns in the record's order Oct 2 | Oct 3 | Oct 17 | Oct 18):
  - Humps of the 20-second line: 4,459 | 4,579 | 4,103 | 4,163.
  - ... holding no trade (the line changed side as old trades left): 1,324 | 1,290 | 1,148 | 1,193.
  - ... holding one trade: 881 | 928 | 827 | 840.
  - ... holding more than one trade: 2,254 | 2,361 | 2,128 | 2,130.
  - ... with more than one trade leg under way: 1,380 | 1,438 | 1,280 | 1,245.
  - Record: "Counts only. Nothing is typed, labelled or in the Excel sheets." (RGD:3431).
- Cautions: "a brief dip through zero ends a hump, so the lead-in can be short (trade 1051: 2.9 seconds)." (RGD:3416-3417). "Said to him: ..." and "Claude's call for the 20-second line, stated to him, his to correct from the picture" (RGD:3413-3414).
- Where written: RGD:3410-3431, 3440-3441, 3417.
- Trade days: all four (RGD:3423-3429).

### P38. Divergence read beside each program trade (crypto `divergence()`; not written)
- Kind: not said.
- Reading: "Its divergence read beside each trade is NOT written: it is worked out on halves of a list of cells, and it was never used on this path." (RGD:3304-3306).
- Laid against / showed: none; not written.
- Cautions: as quoted.
- Where written: RGD:3304-3306.
- Trade days: none.

### P39. The program's own price and fee columns (observation only)
- Kind: not said.
- Reading: "The program's own price and fee columns are written as the thirteenth session wrote them (observation only, nothing drawn or labelled by them)." (RGD:3303-3305). "The program's own result columns, the fee one included, are kept in the sheet as the program wrote them and nothing is drawn, coloured or labelled by them" (RGD:3167-3169).
- Laid against / showed: none stated.
- Cautions and withdrawal, BOTH lines: "The crypto result it was made from (`net_bps`, with fees, fills and a stop inside it) is not used for anything." (RGD:3031-3033). The price and fee columns are written (RGD:3303-3305).
- Where written: RGD:3031-3033, 3167-3169, 3303-3305.
- Trade days: all four (program trades, RGD:3360-3361).

### P40. The Oct 17 stretch of the twelfth session (from 11:58:32.200 Eastern) and the stretch samples
- Kind: not said.
- Reading: "two zooms from the same trade (150 trades, 29.1 seconds; 600 trades, 511.6 seconds, from 11:58:32.200 Eastern)" (RGD:2877-2878). Stretch "from 11:58:32.200 Eastern, to 11:59:01.300 and to 12:07:03.800" (RGD:3368-3370). Four-graph stretches "11:58:20.551 to 11:59:09.742 Eastern (178 trades) and to 12:07:04.664 (625 trades)" (RGD:3488-3489).
- Laid against / showed: "What the samples show, by eye, one stretch, nothing measured" (RGD:2883).
- Cautions: "the stretch of a sample is a count of trades from a place on the tape (a number of ours: 150 and 600, to be replaced by his choice); the start (the 2,000th trade of the part) was taken by position, not by what happened there." (RGD:2880-2882).
- Where written: RGD:2877-2885, 3368-3370, 3488-3489.
- Trade days: Oct 17.

### P41. Four graphs on one clock (trade price curve; dipole at the tick; exhaustion at the tick; the 20-second exhaustion line)
- Kind: not said.
- Reading: "the stretch of the twelfth session on trade day Oct 17 as four separate graphs on one clock (trade price curve, dipole at tick, exhaustion at tick, the 20-second exhaustion line), its edges set by the data." (RGD:3485-3488). Stored `root-rows-20231017` `b2af4e2`, folder `four-graphs/` (RGD:3489).
- Laid against / showed: two pictures sent: 11:58:20.551 to 11:59:09.742 Eastern (178 trades) and to 12:07:04.664 (625 trades) (RGD:3488-3489).
- Cautions and status, BOTH lines: "NOT DONE, waiting on his word: ... the picture with four graphs on one clock." (RGD:3433-3434). "Go on the four graph picture" (RGD:3483) and built (RGD:3485-3489).
- Where written: RGD:3368-3370, 3433-3434, 3483-3489.
- Trade days: Oct 17.

### P42. The eleventh-session dipole renders (3,178; kept in place)
- Kind: not said.
- Reading: "the 3,178 dipole renders in the same folders (they are dipole pictures; each carries the 20-second flow lean as one of its lines)" (RGD:3395-3396).
- Laid against / showed: none.
- Cautions: each carries the 20-second flow lean (RGD:3395-3396); "nothing made on the 20-second window enters a calculation" (RGD:2787-2789). The record keeps them ("LEFT, each said to him", RGD:3394-3395).
- Where written: RGD:3393-3396.
- Trade days: not named in the record's sentence.

### P43. The eleventh-session exhaustion sheets (`renders/exhaustion-sheet-<trade day>-NNN.png`)
- Kind: not said.
- Reading: "They drew every 20-second peak as a small panel, 40 to a page, with a black line that was the last print (a known fault); a form he later refused (one trade, one graph)." (RGD:3389-3392).
- Laid against / showed: "239, 265, 216 and 200 pages, 920 in all" (RGD:3389-3390). The record does not map each count to a day inside that sentence; the four branches are listed in the order Oct 2, Oct 3, Oct 17, Oct 18 (RGD:3391-3392).
- Cautions and withdrawal, BOTH lines: removed from the four daily branches: `root-rows-20231002` `bd9c360`, `-20231003` `7eb9ae2`, `-20231017` `a1659c3`, `-20231018` `df8d45b` (RGD:3391-3392). "The renders' receipts still list them, as the record of what was made." (RGD:3393-3394). "No exhaustion render made on the earlier, bad data was found on either repository's live branches" (RGD:3397-3399).
- Where written: RGD:3389-3399.
- Trade days: four branches (record).

### P44. All-trades picture in time order (one thin strip per trade, coloured by its flow, each trade's own end marked)
- Kind: not said.
- Reading: "one picture per trade day holding every trade at once, one thin strip per trade in time order, coloured by its flow, with each trade's own end marked" (RGD:3117-3119). "in the order the trades happened" (RGD:3128-3129).
- Laid against / showed: none.
- Cautions and status, BOTH lines: "No order by length or by any other measure (that would be a rank) unless he asks for it." (RGD:3120-3121). Taken out: "Taken out with it ... the two pictures holding every trade at once (in time order; in order of length). Not made. ... it is offered once and not built." (RGD:3179-3181).
- Where written: RGD:3117-3121, 3128-3129, 3179-3181.
- Trade days: generic ("one picture per trade day"); no day read.

### P45. All-trades picture ordered by each trade's own length
- Kind: not said.
- Reading: "the second is a way of looking made after the run from the stored number; it has no dividing line, no middle length and no label. It IS an ordering by a measure, said to him in those words; he can strike it." (RGD:3128-3132). "the second all-trades picture is ordered by length (an ordering by a measure)" (RGD:3166-3167).
- Laid against / showed: none.
- Cautions, THREE lines: RGD:3117-3121 (no order by length unless he asks); RGD:3128-3132 (Claude's call, drawn twice, he can strike it); RGD:3179-3181 (taken out; not made; offered once).
- Where written: RGD:3117-3121, 3128-3132, 3166-3167, 3179-3181.
- Trade days: generic.

### P46. Page of small arc panels (40 per page; one panel per trade)
- Kind: not said.
- Reading: "a page of small panels for every 40 trades in the order they happened" (RGD:3146-3147). "Each trade's own arc as its own small panel, in the order the trades happened" (RGD:3117-3118).
- Laid against / showed: none.
- Cautions and status: "Claude's call of pages holding 40 small panels is REFUSED and taken out of the code" (RGD:3176-3178).
- Where written: RGD:3117-3118, 3146-3147, 3176-3178.
- Trade days: generic.

### P47. Trade-leg picture (one picture per trade leg: the trade price curve cut into its own moves)
- Kind: not said.
- Reading: "one picture per TRADE LEG (the trade price curve cut into its own moves), trade day Oct 17 first (5,660), then the other three on his go. Nothing is drawn until his go." (RGD:3492-3494).
- Laid against / showed: count 5,660 for Oct 17 (RGD:3493).
- Cautions: "Nothing is drawn until his go." (RGD:3494).
- Where written: RGD:3490-3494.
- Trade days: Oct 17 first (5,660); the other three on Greg's go.

### P48. Quote and book columns kept usable (`book_totals`, `quote_runs`, `refills`, `sweeps`, `together`, `resting`, `move_steps` without its 20-second columns)
- Kind: about the quote and not a trade.
- Reading: "What stays usable: the rows, `book_totals`, `quote_runs`, `refills`, `sweeps`, `together`, the trade legs, the peaks with no window (`turn_peaks`, Desktop's lives of that kind), `resting` for the quote's runs and the legs, and `move_steps` without its 20-second columns and peaks in play." (RGD:2799-2801).
- Laid against / showed: none in my part.
- Cautions (BOTH lines): taken out of calculations: the peaks-in-play parts of `quote_peaks`, `leg_peaks`, `outside_changes`, `resting` and `move_steps` (RGD:2792-2794); kept usable (RGD:2799-2801).
- Where written: RGD:2792-2801.
- Trade days: none named.

### P49. Exhaustion before the trade start and after the trade ends (the "prebirth" read)
- Kind: ENTRY for the before-start read ("prior to trade start"); the after-end read: not said.
- Reading (Greg): "We also want to be measuring exhaustion prior to trade start and after trade ends"; "Part of exhaustion research is to see if there are prebirth signals" (RGD:3213-3215).
- Laid against / showed: none. The render: "It looks lie we are truncating the exhaustion data in the render at the start and end" (RGD:3215-3216). Answered: "the line is made for the whole trade day; the picture was cut at the crypto marks ... The print was changed to reach from the trade before to the trade after" (RGD:3218-3220).
- Cautions, BOTH lines: the print reaches "never less than 45 before the start and 60 after the END" (RGD:3220). The hard-coded times were removed (RGD:3410-3412).
- Where written: RGD:3212-3222, 3410-3412.
- Trade days: Oct 17 (the trade at 11:58:40 Eastern, RGD:3212-3213).

### P50. The ten-day-free "runs" and "stretches" search (one trade, one leg, a few trades in a row)
- Kind: not said.
- Reading: "THE UNIT IS THE EVENT (one trade, one trade leg, a few trades in a row), not the trade day." (RGD:3409). "how can we see with the data we have if there are any dipoles or exhaustions that continue on to cover more than one trade? We should probably expand our searches for those" (RGD:3403-3405). Greg: "I feel like dipole and exhaustion are single trade event outputs and do a great job explaining those events"; "Or maybe a few trades in a row but not entire days" (RGD:3402-3403).
- Laid against / showed: the humps counts (P37); runs (P20); stretches (P21).
- Cautions: "a run going on under more than one trade leg is rarer than a run of more than one trade" (RGD:3479-3480).
- Where written: RGD:3402-3409, 3413-3430, 3450-3481.
- Trade days: all four.

### P51. The grid-based exhaustion run of the first pass (time-grid outputs; deleted)
- Kind: not said.
- Reading: "Flow ... on a time grid ..." (RGD:3231-3233). "The first run put the trades on a time grid because the Kraken collector did" (RGD:3231-3233). Made "an arc for each trade of the PROGRAM ... that run: 1,332; 1,441; 1,251; 1,270 on the four trade days" (RGD:3237-3240). "the pod ran the exhaustion calcs for 30k+ trades each day" (RGD:3227-3228, Greg's words).
- Laid against / showed: none stored.
- Cautions and status, BOTH lines: "THE TIME-GRID OUTPUTS AND RENDERS ARE DELETED. None was stored" (RGD:3234-3235). "deleted data, not to be used" (RGD:3240). The record names "crypto-ng-arcs" as stored in the same pass (RGD:3179-3181; see P31).
- Where written: RGD:3224-3245, 3324-3341.
- Trade days: all four (RGD:3237-3240).

### P52. Named items the record names but my part did not read (not opened)
- Kind: not said.
- Items named, not opened by the record in my part:
  - "the 60 case pictures of last week's strategy material (not opened; deleting last week's folders is his own open call)" (RGD:3397-3398).
  - "his own 7 attached pictures in `historical-shape-attachments/`" (RGD:3398).
  - "the twelfth session's 13 sample pictures" (RGD:3396-3397; the sample pictures and programs are in `three-renders-samples-20261118/`, RGD:3025-3026, "samples only, no receipt").
  - "the twelfth session's two sample pictures" pulled for Greg (RGD:3372-3373).
- Cautions: none stated for these.
- Where written: RGD:3025-3026, 3372-3373, 3396-3398.
- Trade days: none opened by me.

---

## QUESTIONS IN MY PART THAT NAME A READING NOBODY HAS MADE YET (apart; each with its words and file:line; status as the record gives it)

1. RGD:2778-2782 (the three open points put to Greg: what the tick-level line adds up; what goes in the dipole graph and the exhaustion graph; which stretch one picture covers). Record: he "did not pick: 'I think the 3 renders stacked that i mentioned will give us a lot of insight.'" (RGD:2779-2780).
2. RGD:2822-2824 (exhaustion with no window, book form and flow form). "PUT TO HIM, NOT APPROVED. Nothing is written or run until his yes." No answer recorded in my part.
3. RGD:2827-2828 (the 20-second line "can be a fourth strip if he asks"). Not asked in my part.
4. RGD:2886-2887 (the lean over the few price levels nearest the price): "Making it is a new calculation, to be laid out for his yes." Not made.
5. RGD:2933-2935 ("the same thing counted with no window, every case on its own line (for each move of one line, how far in ticks and in time to the nearest move of each other line), and the pictures for the whole of the four trade days. Not started."). Not started in my part.
6. RGD:2972-2981 (if Greg meant the stored trade legs, "that is a different line and is drawn on his word"). No answer in my part.
7. RGD:2991-2994 ("The other three trade days are not counted yet."). Later counted at RGD:3250-3252.
8. RGD:3020-3022 ("TO DO FIRST in the next session ... list every way they differ"). Done at RGD:3052-3071.
9. RGD:3072-3077 (PUT TO HIM: (1) the trades the arcs follow; (2) the mean and the median). Answered at RGD:3083-3096 (1) and RGD:3102-3114 (2).
10. RGD:3128-3132 ("he can strike it": the ordering by the length of each trade). No answer recorded in my part.
11. RGD:3180-3181 (the all-trades picture "is offered once and not built"). No answer recorded in my part.
12. RGD:3182-3185 ("if he wants those as single pictures too it is a change of drawing only"). No answer recorded in my part.
13. RGD:3213-3217 (Greg: "We also want to be measuring exhaustion prior to trade start and after trade ends"; "prebirth signals"; "Should we just run for the entire 23 hours"; "It looks lie we are truncating ..."; "we want the line to look like a curve"). Answered at RGD:3218-3222.
14. RGD:3242-3244 ("which trades get a line (the program's own, or every trade on the tape), and how 'exactly like crypto' is kept at the tick"). Answered at RGD:3295-3297 ("BOTH, in one run").
15. RGD:3317-3322 ("Not established by any check on real data yet: that the clock version's trade maker follows every branch of the July one"). Open in my part.
16. RGD:3375 ("NOT PROVED by any check: that the program's trades equal what the July files would have made"). Open in my part.
17. RGD:3170-3172 and 3377-3383 (the planned "crypto and ng <trade day>" Excel sheets against "Don't apply that data to the excel sheets until we discuss those first"). Open in my part.
18. RGD:3402-3407 (Greg: "how can we see with the data we have if there are any dipoles or exhaustions that continue on to cover more than one trade?"). Counted at RGD:3413-3430 and 3450-3481.
19. RGD:3433-3434 ("NOT DONE, waiting on his word: the same search on the runs of trades and on the dipole at the tick; the picture with four graphs on one clock."). Done at RGD:3450-3470 and 3485-3489.
20. RGD:3490-3494 (individual trade renders: "Nothing is drawn until his go"; trade day Oct 17 first, 5,660 trade legs; the 143,979 prints). Open at the end of my part.

---

## Last line read: RGD line 3495 (ROOT_GAMEPLAN_DECISIONS.md, "...Claude's call, stated: one picture per TRADE LEG ... Nothing is drawn until his go.").
