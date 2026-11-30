# Scout run 553 (Haiku): ticket 50, the research pieces of its part of the whole record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 553 (Haiku): ticket 50, the research pieces of lines 4707 to 5852 of ROOT_GAMEPLAN_DECISIONS.md (run 553's part)

## The answer first

- My part is read whole: lines 4707 to 5852 of `DF`. The last line I read is 5852 ("A NEW SESSION. Greg: "Let's start new session". Handoff V ... is the starting point.").
- DF = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`. Every `DF:n` below is a line of that file. The part covers the seventeenth session (4707 to about 5683), the close of the eighteenth (5683 to 5702), the held and parked lists (5703 to 5726), session notes (5728 to 5738) and the nineteenth session (5740 to 5852).
- Pieces found: 30 blocks (P01 to P30) and 1 block of named pieces-to-be-read (P31, the 2026-11-23 RESEARCH COLUMNS questions). Questions naming a reading nobody has made yet: 17 (listed apart at the end).
- Trade days: the research counts in my part are each written per trade day (2023-10-02, 2023-10-03, 2023-10-17, 2023-10-18) and are copied as written. I opened no stored data, no parquet file and no table, and calculated nothing. The 2023-10-18 figures are copied from the record only.
- Nothing ranked. Where the record contradicts itself, both lines are given (marked BOTH). Where the record says it withdrew something, both the original line and the withdrawal are given.
- No secrets or account identifiers are copied. The sandbox key file and an account number in the nineteenth session are not reproduced.

## Tool calls (by name) and limits

Tool calls, 16 in total (run 553 plan: max 60):
- Read x15: brief `/home/user/out/briefs/inventory-scouts-0548-0558.md`; `/home/user/out/briefs/head.md`; DF 4707-4826; SB 7-26 (SB = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/BRIEF_STANDING_20261124.md`, section "Every agent"); SB 259-267 (last section, "ADDED 2026-11-30, later in the thirty-seventh session"); DF 4827-4946; DF 4947-5066; DF 5067-5186; DF 5187-5306; DF 5307-5426; DF 5427-5546; DF 5547-5666; DF 5667-5786; DF 5787-5852; run plan `.../paper-trading-20261123/run-plans/run-0553.json`.
- Grep x1: SB headings (`^#`, lines 1 to 259 of SB).
- Model calls: 8 counting this one (plan: max 60).
- Harness token total and wall clock: not visible to me; not measured. The plan's max_tokens (900,000) and max_wall_clock_s (3600) are therefore not reported against.
- No figure of the plan (tool calls, model calls) was passed. max_sub_agents 0, max_graph_writes 0: none used.

## The pieces (in file order; not ranked)

Trade days for every block below: the four days, each written separately, unless a block says otherwise. Counts are as the record wrote them, Oct 2; Oct 3; Oct 17; Oct 18.

### P01. The move (runs of the quote and trade legs): totals and the unit
- Kind: runs of the best bid and of the best ask are about the quote and not a trade; trade legs are trades. The record does not say ENTRY, HOLD or EXIT for these.
- Reading (record's words): "MOVES THAT ENDED, each trade day on its own" (DF:4731-4732): "runs of the best bid" and "runs of the best ask" are the quote runs; "trade legs" are the print runs. The moves are the unit of the research.
- Counts: moves that ended 33,128; 36,451; 34,334; 32,262 (136,175 on the four). Trade legs 6,118; 6,906; 5,659; 5,119. Runs of the best bid 13,331; 14,779; 14,812; 13,876. Runs of the best ask 13,679; 14,766; 13,863; 13,267 (DF:4731-4732). Moves made by the research job 33,131; 36,454; 34,337; 32,265 (DF:4796-4797; each three more than the moves that ended: "three moves were still going at the last tick of every trade day"). Moves on the four: 136,187 (DF:5020-5021, 5184).
- Trades under them, for scale: 38,127; 41,410; 33,703; 30,739 (DF:4737).
- Cautions: "Beside them the few moves still going at the last tick of a trade day (one trade leg on each; at most one run of the bid and one of the ask): the job writes their number." (DF:4733-4735). Counts "lines, leads only, no test of chance" (DF:4808-4810). Where a line says "runs of the quote" or "trade legs" the up and the down are added (DF:4808-4810).
- Correction, BOTH: DF:4729-4731 "THIS CORRECTS HANDOFF S, which said 'about 36,000 moves a trade day'" (a line of the record at the time). The corrected totals are the lines above.
- Where: DF:4729-4737; 4796-4797; 4808-4810; 5020-5021; 5183-5184; 5246-5249.
- Trade days: all four.

### P02. The hump of the 20-second exhaustion line: totals and the unit
- Kind: about the stored 20-second exhaustion line (a shape of the line, not a trade). Not said as ENTRY, HOLD or EXIT.
- Reading: "HUMPS of the 20-second exhaustion line" (DF:4736). The record's definition: "a hump: the time a line stays on one side of zero" (the record's word, in the crypto and ng section of the Markets CLAUDE.md, not in my part; DF does not restate it in my part).
- Counts: humps 4,459; 4,579; 4,103; 4,163 (17,304 on the four) (DF:4736, 4797, 5062-5063, 5250-5251 (humps made), 5183-5184). Humps that began on a trade 2,326; 2,416; 2,192; 2,232; humps that began at a moment with no tick 2,133; 2,163; 1,911; 1,931 (DF:5246-5254). Of the no-tick humps, set on the last tick before: 1,752; 1,733; 1,590; 1,565; second or later humps before the next tick: 381; 430; 321; 366 (DF:5250-5254).
- Cautions (record): "the dipole columns of the humps table ... are read the same way as the 514 first steps that differ, and none of them has a cross-check" (DF:4872-4874) (superseded, see the look-up trace P12).
- Where: DF:4736-4737; 4797; 4830-4832; 4870-4875; 4976-4986; 5062-5063; 5149-5150; 5183-5184; 5246-5254.
- Trade days: all four.

### P03. Move length once it can first be known (runs of the quote; trade legs by number of steps)
- Kind: runs of the quote are about the quote; trade legs are about trades. The record calls the question "HOW FAR A MOVE WENT ONCE IT COULD FIRST BE KNOWN".
- Counts (record, DF:4811-4814):
  - Runs of the quote that ended: 27,010; 29,545; 28,675; 27,143. One step only: 21,420; 23,943; 22,099; 20,824. Two steps: 3,716; 3,950; 4,432; 4,171. Three or more: 1,874; 1,652; 2,144; 2,148.
  - Trade legs that ended: 6,118; 6,906; 5,659; 5,119. One step only: 3,878; 4,580; 3,281; 2,920. Two: 1,399; 1,518; 1,390; 1,250. Three or more: 841; 808; 988; 949.
- Cautions: "Counts of lines, leads only, no test of chance" (DF:4808-4810).
- Where: DF:4808-4814.
- Trade days: all four.

### P04. The print against the quote (trade legs at whose end the quote stood where it was at the first trade)
- Kind: about trades and the quote at the leg's end.
- Reading: "Trade legs at whose end the best bid and the best offer both stood where they were at the leg's first trade" (DF:4815-4816).
- Counts: one-step legs 2,323 of 3,878; 2,779 of 4,580; 1,690 of 3,281; 1,513 of 2,920. Two-step legs 114 of 1,399; 146 of 1,518; 161 of 1,390; 109 of 1,250. Three or more 4 of 841; 4 of 808; 1 of 988; 6 of 949 (DF:4815-4819).
- Record's reading (its own words): "A one-step trade leg is more often than not a print bouncing between bid and offer; from two steps the quote has moved." (DF:4818-4819). This is the record's interpretation.
- Cautions: none further in the block.
- Where: DF:4815-4819.
- Trade days: all four.

### P05. The exhaustion line and the dipole line at a move's first step, against whether a second step followed
- Kind: at the first step of a move (the moment it can first be known); about the quote (runs) and about trades (trade legs).
- Reading: the two lines are the crypto formulas (see P29): "Runs of the quote, exhaustion on the move's side ... Against the move ... Dipole on the move's side ... Against" (DF:4820-4823). Trade legs by the same four lines (DF:4824-4826).
- Counts, runs of the quote (DF:4820-4823):
  - Exhaustion on the move's side: 2,793 of 13,163; 2,778 of 14,504; 3,370 of 13,872; 3,204 of 13,040. Against the move: 2,473 of 12,712; 2,576 of 13,954; 2,852 of 13,500; 2,718 of 12,505.
  - Dipole on the move's side: 2,807 of 13,263; 2,773 of 14,574; 3,301 of 14,017; 3,155 of 13,187. Against: 2,588 of 13,090; 2,689 of 14,349; 3,076 of 13,933; 2,948 of 13,084.
- Counts, trade legs (DF:4824-4827):
  - Exhaustion on the move's side: 1,151 of 2,926; 1,194 of 3,370; 1,222 of 2,713; 1,112 of 2,461. Against: 1,011 of 2,984; 1,059 of 3,307; 1,073 of 2,739; 974 of 2,413.
  - Dipole on the move's side: 1,118 of 2,940; 1,196 of 3,352; 1,194 of 2,721; 1,086 of 2,484. Against: 1,060 of 3,038; 1,082 of 3,386; 1,126 of 2,815; 1,039 of 2,489.
- Record's reading and caution (its words): "About one in five runs of the quote goes on either way: the side a line stands on at the first step barely separates the moves that go on. Partly built in for a trade leg: its first step is a print, and that print is in both lines." (DF:4827-4829). The "on the move's side" for a trade leg is partly built in (DF:4868-4869).
- Correction, BOTH: DF:4850-4852 "'TRADE LEGS READ THE SAME WAY' WAS WRONG. About two trade legs in five take a second step, not one in five, and the gap by where a line stood is wider than for the runs of the quote. ... the table put to him added the four kinds of run together, which hid one that reads the other way." The rows by kind and direction that replace the table are P06.
- Where: DF:4820-4829; 4850-4869.
- Trade days: all four.

### P06. Trade legs and runs at a first step, by kind and direction (the corrected rows), and the rerun counts that moved
- Kind: at the first step; about the quote (runs) and about trades (trade legs).
- Reading: "Took a second step, exhaustion on the move's side against exhaustion against the move" (DF:4854-4855). The record says the dipole rows by kind and direction are in each receipt (DF:4868).
- Counts as first written (Oct 2; Oct 3; Oct 17; Oct 18), "with" = exhaustion on the move's side, "against" = against the move (DF:4856-4867):
  - Best ask up: with 716 of 3,267; 681 of 3,687; 893 of 3,782; 800 of 3,448. Against 598 of 3,329; 682 of 3,470; 571 of 2,909; 580 of 2,836.
  - Best ask down: with 712 of 3,386; 687 of 3,571; 751 of 2,946; 747 of 2,932. Against 651 of 3,115; 619 of 3,518; 814 of 3,597; 747 of 3,256.
  - Best bid up: with 657 of 3,171; 686 of 3,500; 932 of 3,840; 808 of 3,343. Against 629 of 3,188; 709 of 3,574; 659 of 3,194; 702 of 3,155.
  - Best bid down: with 708 of 3,339; 724 of 3,746; 794 of 3,304; 849 of 3,317. Against 595 of 3,080; 566 of 3,392; 808 of 3,800; 689 of 3,258.
  - Trade leg up: with 549 of 1,425; 611 of 1,795; 707 of 1,540; 575 of 1,245. Against 505 of 1,535; 539 of 1,542; 457 of 1,195; 464 of 1,202.
  - Trade leg down: with 602 of 1,501; 583 of 1,575; 515 of 1,173; 537 of 1,216. Against 506 of 1,449; 520 of 1,765; 616 of 1,544; 510 of 1,211.
- Counts after the rerun (the look-up by place, see P12), for trade legs only (DF:5068-5075): trade leg up: with 546 of 1,422; 607 of 1,791; 695 of 1,528; 569 of 1,239. Against 507 of 1,536; 542 of 1,545; 470 of 1,208; 470 of 1,208. Trade leg down: with 598 of 1,497; 580 of 1,573; 512 of 1,170; 530 of 1,209. Against 508 of 1,451; 523 of 1,767; 620 of 1,548; 516 of 1,217. "Of the 36 count tables of each trade day, 4 moved" (DF:5068-5069). Each moved by 2 to 13 lines (DF:5076).
- Record's reading (its words): "more trade legs go on when the line stood on their side at the first step, in seven of these eight rows; trade leg up on trade day Oct 3 reads slightly the other way (607 of 1,791 against 542 of 1,545). Partly built in: a trade leg's first step is a print, and that print is in the line. A lead; no test of chance." (DF:5076-5079).
- Correction, BOTH: P05 (DF:4850-4852) and the rows here. The first run's rows (DF:4856-4867) and the rerun's rows (DF:5072-5075) both stand as the record gives them.
- Where: DF:4850-4869; 5068-5079.
- Trade days: all four.

### P07. How a hump began
- Kind: at the hump's beginning (a stored read at the tick the hump began).
- Reading (DF:4830-4832): "On a trade"; "As old trades left the 20 seconds, with no trade inside it at all"; "As old trades left, with trades inside it later".
- Counts: on a trade 2,326; 2,416; 2,192; 2,232. As old trades left, no trade inside it 1,324; 1,290; 1,148; 1,193 (the stored count of humps holding no trade). As old trades left, with trades inside later 809; 873; 763; 738.
- Record's words on the counting basis: "(the stored count of humps holding no trade)" (DF:4831).
- Where: DF:4830-4832; 5246-5254.
- Trade days: all four.

### P08. What came first after a hump began
- Kind: after the hump's beginning (the first event that follows it); about the quote and about trades.
- Reading (DF:4833-4839): "The quote it was hitting stepped (the best offer for a buying hump, the best bid for a selling one)"; "Another trade on its side"; "The other quote stepped"; "A trade on the other side"; and after a hump that began as old trades left.
- Counts (DF:4834-4837): quote it was hitting stepped 1,055; 989; 1,060; 1,113. Another trade on its side 880; 986; 760; 751. The other quote stepped 215; 235; 236; 256. A trade on the other side 176; 206; 136; 112. After a hump that began as old trades left: a trade on its side 845; 810; 684; 666; a trade on the other side 786; 814; 646; 651; the quote on its side 261; 259; 281; 295; the other quote 241; 280; 299; 319.
- Record's reading: "About even: a hump made by the span carries no direction." (DF:4837-4838). The record's words, an interpretation.
- Not counted: "How many of the first quote steps are in the same exchange event as the hump's own trade is a column of the table (`next_..._same_event`) and has not been counted." (DF:4838-4839). This is a question (see Q list).
- Where: DF:4833-4839.
- Trade days: all four.

### P09. A level eaten or pulled, and the quote stepping the other way
- Kind: about the quote (the first level of a move); not a trade.
- Reading: the check 1 categories (the way a first level emptied): "every order filled; every order pulled; some filled, some pulled; other" (DF:4748-4750). "the best ask up and the best bid down are check 1" (DF:4840-4841). New in the record: "the quote stepping the other way (the best ask down, the best bid up, a better quote coming in)" (DF:4841-4842).
- Counts: none given numerically in my part for the four ways, except the check: "in all eight rows the moves whose first level was only pulled went on least often" (DF:4840-4841, the record's words, cited as in 2026-11-17). The quote-stepping-the-other-way rows "in the receipts" (DF:4842-4843). The check 1 pass: moves and moves with a third step equal HOT_A_LEVEL_EMPTIED.json (the file is named DF:4749-4751, with "HOW_A_LEVEL_EMPTIED.json"), no run with a second step lacks its resting line (0 on every trade day), the row "no order stood there" is empty (DF:4798-4801). Rerun check 1 passed in all eight rows (DF:5059-5060).
- Record's reading: "most are 'an order still rested or changed price', as they must be when a new quote steps in front and the old level stays" (DF:4842-4843).
- Caution (DF:4748-4750): "Known differences of form, not of substance: the 'other' row is worded differently in the two; the job leaves out a move still going at the last tick; the job has a row 'no order stood there' that the file has not."
- Where: DF:4748-4750; 4798-4801; 4840-4843; 5024-5025; 5059-5060.
- Trade days: all four.

### P10. Do large moves come back (not answered)
- Kind: about the quote (the move's end and the first step back).
- Reading (DF:4844-4847): "'given_back' is the price once the ending tick was done minus the price the move ended at, which is the first step back: one tick nearly every time (trade day Oct 2, runs of the best ask up: 6,732 of 6,839 at one tick)." "Whether a move comes back needs what the next moves did. A new read, to be laid out for him first."
- Status (the record's word): NOT ANSWERED BY THIS RUN (DF:4844).
- Where: DF:4844-4847; the sheet item DF:5094-5095 ("do large moves come back (marked as NOT answered: only the first step back is there)"); the set aside list DF:5131-5133 (item 3).
- Trade days: Oct 2 shown (6,732 of 6,839 at one tick); the record does not give the other three days for this item.

### P11. The stored exhaustion line at each first step (check 2) and its "not equal" lines
- Kind: at a move's first step (the stored 20-second exhaustion line read at the step's tick against the figure made from the step line's own 20-second flow).
- Reading: check 2 (DF:4755-4757): "THE STORED EXHAUSTION LINE AT EVERY FIRST STEP against the figure made from the step line's own 20-second flow".
- Counts, first run (DF:4802-4803): equal 32,656; 35,999; 33,678; 31,409. Not equal 104; 144; 136; 130. Both empty 371; 311; 523; 726. One empty and the other not: none.
- Counts, rerun (DF:5025-5026, 5059-5061): equal 32,760; 36,143; 33,814; 31,539; not equal 0; both empty 371; 311; 523; 726; the same numbers of lines (moves 33,131; 36,454; 34,337; 32,265).
- Record's reading, first run (DF:4804-4807): "WHY THEY DIFFER ON THE 'NOT EQUAL' LINES IS NOT ESTABLISHED (one cause to test, not asserted: a read of the stored line made at the same nanosecond as the step but after it on the tape)."
- Withdrawal, the record (DF:4870-4875): "THE HUMPS SHEETS CAN BE WRITTEN NOW IS WITHDRAWN." (the dipole columns of the humps table read by time).
- Cause found (see P12): DF:4971-4975.
- Where: DF:4755-4757; 4802-4807; 4870-4875; 5025-5026; 5059-5061; 4971-4975.
- Trade days: all four.

### P12. The look-up by time against the look-up by place (the trace) and the rerun of the two research tables
- Kind: a check on the look-up of the stored lines at the tick (the research tables' own readings), not a tape reading in itself.
- Reading: the research threads job "took the last read at or before the tick's nanosecond; where several trades share a nanosecond that read stands on trades that came after the tick on the tape." (DF:4971-4975). The rerun reads "by place on the tape" (DF:5015-5018).
- Result, record's words: "THE CAUSE IS FOUND, AND IT IS THE LOOK-UP BY TIME." (DF:4971). "EVERY ONE is equal once the line is read by place on the tape: 104 of 104; 144 of 144; 136 of 136; 130 of 130." (DF:4972-4973).
- Look-ups made both ways, "A different value by place than by time" (DF:4976-4977):
  - A move's first step: exhaustion 104; 144; 136; 130; dipole 113; 151; 144; 137 (of 33,131; 36,454; 34,337; 32,265 moves). A move's end: the same counts (DF:4978-4980).
  - A hump's beginning: dipole 50; 80; 61; 84; best bid 12; 16; 28; 22; best offer 20; 14; 26; 39 (of 4,459; 4,579; 4,103; 4,163 humps) (DF:4981).
  - A hump's furthest: dipole 10; 11; 9; 17; best bid 35; 37; 38; 41; best offer 41; 31; 43; 60 (DF:4983).
  - A hump's end: dipole 40; 65; 44; 60; best bid 15; 22; 18; 26; best offer 19; 21; 30; 31 (DF:4984).
  - "About half of the hump moments sit on a nanosecond holding more than one tick (2,307; 2,391; 2,145; 2,194 at the beginning), but the best bid or offer differs at only a few tens of them." (DF:4985-4986).
- Record's words on effect: "SO THE TWO RESEARCH TABLES HOLD WRONG VALUES ON THOSE LINES (a few in every thousand moves; about one hump in fifty on the dipole at its beginning)." (DF:4987-4989). "The counts read to him from the first run stand on the same tables: the counts by where a line stood at a first step can move by those few lines." (DF:4989-4990).
- The rerun, pass rules (DF:5024-5030) and result: all four passed (DF:5059-5064). The first run's tables and receipts were removed, then made again (DF:5052-5054).
- Cautions and withdrawals (BOTH): DF:4870-4875 ("ALL EIGHT SHEETS WAIT for the trace"); DF:5013-5014 (the program corrected). The record says the research_trace is kept: DF:5022-5023, 5268-5270.
- Where: DF:4908-4911; 4971-4990; 5013-5033; 5051-5067; 5268-5270.
- Trade days: all four.

### P13. The operator (the crypto information dipole operator, `odcore/info_dipole.py`): its measure functions and its identity
- Kind: a formula (the operator); not a tape reading in itself, but the record lays it under P14.
- Reading: Codex's program "loads the crypto information dipole operator, `odcore/info_dipole.py`, pinned as git blob `c04751cbe5f92952e33328f6c04fcae6392e05e5`, and calls `signed_flow_features` on twenty one-second pieces of bought and sold size" (DF:4880-4882). The functions: `shannon`, `mutual_info`, `signed_flow_features`, and its smallest number (DF:4882-4883, 4934-4935).
- Proved, the record's words (DF:4928-4936): the file "is the operator Codex's measure ran" (git fingerprint `c04751cbe5f92952e33328f6c04fcae6392e05e5`); against today's file `6a62f4d7491c02bee3af840ad7f736453fff892a` "ONE PHRASE OF ONE COMMENT differs ... No line of code differs"; first committed on 2026-06-22 (Markets `21ec02f`, "Add signed information-dipole FLOW operator").
- NOT proved, the record's words (DF:4939-4944): "THAT THE OPERATOR MATCHES THE ORIGINAL DIPOLE EQUATIONS." "That comparison has never been made." Claude tried to attach `Basic_equations` read-only and the session refused (DF:4942-4944).
- The crypto pictures used only bought minus sold over bought plus sold (20 and 60 seconds). "The entropy figures, the shared information and the ratio were never in those pictures." (DF:4945-4947).
- Greg's decision on the operator: "The crypto operator might be the same but we'll deep dive later on that." (DF:4917-4918). Set aside: "THE OPERATOR AGAINST THE ORIGINAL DIPOLE EQUATIONS" (DF:5128-5129).
- Where: DF:4879-4884; 4927-4952; 4917-4918; 5128-5129.
- Trade days: the operator's checks ran on all four (DF:4991-4994).

### P14. The information measure (Codex's measure, built by Claude as `root/info_measure.py`): five figures and eight columns
- Kind: at the tick (read at every stored read of the 20-second exhaustion line, by place on the tape, per the record).
- Reading (Codex's five figures, DF:4885-4890): `imb_level` (bought minus sold over bought plus sold over the twenty pieces: "the exhaustion line's figure"); `ent_dipole` (the entropy of the bought pieces minus that of the sold pieces, over their sum); `C_signed` ("the information ratio the thread asks about": the mean of the two entropies over the information the two lists share, signed by the leading side); `mi_flow` (the shared information of the later ten pieces minus the earlier ten, signed); `imb_flow` (the lean of the later ten minus the earlier ten: crypto's read of exhaustion). Codex also kept "the logarithm form of the ratio and the shared information itself" (DF:4889-4890).
- Claude's build (DF:4894-4907): "the operator is CALLED, not copied; the pieces are counted back from each read's own nanosecond ... it is read at every read of the stored exhaustion line ... a read made at a trade holding every trade up to that one on the tape and no later one; the tape's own side; lots." "It is 'the information measure': not dipole, not exhaustion, in no sheet." (DF:4905). Built at `0bc157c`, `root/info_measure.py` (DF:4894).
- Eight columns named in the sheets (DF:5120-5122): `info_ratio`, `info_ratio_log`, `info_shared`, `info_entropy_lean`, `info_flow`, `info_lean_change`, `info_pieces_with_a_trade`, `info_ratio_made_by_division`. "plain names, none of them 'dipole' or 'exhaustion'; the operator's own name of each is on the RESEARCH COLUMNS page" (DF:5121-5123). The record does not map each column to a Codex figure in my part.
- Checks, all passed (DF:4991-4994): at every read the twenty bought pieces add up to the stored bought and the twenty sold to the stored sold; the operator gives nothing exactly where the stored line says nothing traded; the first figure equals the stored exhaustion line at every read (71,220; 78,454; 61,425; 56,021 reads).
- Counts, each trade day (DF:4995-5005): figures made at 70,393; 77,645; 60,608; 55,168 reads. None (nothing with a side traded in the 20 seconds) at 827; 809; 817; 853.
- Cautions and limits (DF:4906-4907): "between two reads a trade can pass from one piece into the next with nothing new traded; the first figure cannot change then, the others can. It is read only where the stored line is read."
- Status, the record (DF:4911-4913; 5011; 5101-5102): built, not run; then run (DF:4960-4966); "The measure feeds no strategy." (DF:5011). "NO MID PRICE and no crypto data is in the file ... The information measure is NOT in the file (his deep dive first)." (DF:5101-5102). LATER, BOTH: "THIS REPLACES 'the measure is in no sheet until his deep dive'" and "the measure looked up AT THE SAME TICK as the exhaustion beside it ... Eight columns at each moment" (DF:5113-5123). "It still feeds no strategy until he says." (DF:5114-5115).
- Where: DF:4885-4913; 4960-5011; 5101-5126; 5137-5165 (on the every-tick trade-day sheets, DF:5161-5164 "NEW ON THE SHEET ... the information measure at EVERY trade on the tape" is at DF:5157-5158 approximately; see the trade-day block).
- Trade days: all four.

### P15. The information ratio made by the division (one-sided trading and exactly zero shared information)
- Kind: at the tick (a stored read of the exhaustion line).
- Reading: "where all the trading of the 20 seconds is on one side the two lists share nothing, and the ratio is a number over the operator's smallest number (a billionth). Made by the division." (DF:4891-4893).
- Counts (DF:4997-5005): figures made at 70,393; 77,645; 60,608; 55,168 reads. "THE SHARED INFORMATION IS EXACTLY ZERO, AND ALL THE TRADING IS ON ONE SIDE, at 4,594; 4,869; 4,360; 5,268 reads." Exactly zero with trading on both sides: 0; 1; 0; 0. Above zero (always with trading on both sides): 65,799; 72,775; 56,248; 49,900. "No read has it 'not zero and smaller than rounding'." Reads standing on ONE piece of twenty: 3,750; 3,611; 3,699; 4,278. On TWO: 5,068; 4,856; 4,627; 5,873. On three: 5,792; 5,907; 4,991; 6,451. On all twenty: 2,060; 3,045; 64; 7.
- Record's reading (DF:5006-5008): "the ratio is made by the division at every read with one-sided trading and at one other read on the four trade days; that is 6 to 10 reads in a hundred."
- Column: `info_ratio_made_by_division` (DF:5120-5122), marking those reads in the sheets (DF:5113-5115).
- Where: DF:4891-4893; 4997-5008; 5113-5115; 5120-5123.
- Trade days: all four.

### P16. Codex's question: are large information ratios real or made by thin trading
- Kind: about the quote and trades at the tick (the record's own question about the measure).
- Reading (DF:4949-4952): Claude's call: "for Codex's research question (are large information ratios real or made by thin trading) the correct operator is the one Codex's measure used, and that is proved."
- What the counts show, the record's words (DF:5006-5010): the ratio is made by the division at 6 to 10 reads in a hundred. "How large the ratio is at the other reads, and how that goes with the number of pieces holding a trade, is in the stored table and has not been counted: what counts as 'large' is a number of his, not of Claude's or Codex's." (DF:5008-5010).
- Where: DF:4949-4952; 5006-5010.
- Trade days: all four.

### P17. The research columns on every tick (327 columns in `calc-research_columns-<trade day>-partNNN.parquet`)
- Kind: on every tick (the exhaustion, dipole and measure at every tick); each move on the tick of its first step (blocks for a trade leg, a run of the best bid, a run of the best offer); each hump on the tick it began on.
- Reading (DF:5173-5182): the columns are "the same rows in the same order" beside each stored rows file; "NO STORED FILE IS REWRITTEN." "A hump that began at a moment with no tick is set on the last tick received before it, in its own block, with a count where more than one began before the next tick". Built at `1f79c44`, `root/research_columns.py` (DF:5173).
- Counts (DF:5243-5254): on 819,783; 878,671; 845,246; 770,579 ticks. Each move on the tick of its first step: trade legs 6,119; 6,907; 5,660; 5,120; runs of the best bid 13,332; 14,780; 14,813; 13,877; runs of the best offer 13,680; 14,767; 13,864; 13,268 (every move: 33,131; 36,454; 34,337; 32,265). Each hump that began on a trade, on that tick: 2,326; 2,416; 2,192; 2,232. The no-tick humps: 2,133; 2,163; 1,911; 1,931; set on the last tick before: 1,752; 1,733; 1,590; 1,565; second or later before the next tick: 381; 430; 321; 366.
- BOTH, on tick counts: DF:5160-5163 "every tick (820,670; 879,497; 846,158; 771,468: every message on the tape)"; DF:5183-5184 and 5243-5244 "every tick ... (819,783; 878,671; 845,246; 770,579)". Both stand as the record gives them.
- Status: built, not run (DF:5173-5185); then run and stored (DF:5232-5256). "No further check was made on this data after the job's own (his word: no more tests)." (DF:5255-5256).
- Where: DF:5160-5185; 5232-5256.
- Trade days: all four.

### P18. The trade-day sheet blocks named `program.`, `native_dipole.` and `peak.` (as laid out)
- Kind: `program.` is the crypto and ng program's own rows (its counts only in the record); `native_dipole.` and `peak.` are the record's blocks; the record gives no reading of them in my part beyond counts. Kind not said.
- Counts (DF:5149-5151): `program.` 1,794; 1,895; 1,672; 1,682. `native_dipole.` 741; 833; 741; 863. `peak.` 9,525; 10,577; 8,619; 7,967.
- Status, BOTH: the blocks were set on the trade-day sheet (DF:5141-5155), and the sheet's program was then deleted and the workbook put back (DF:5258-5263; 5212-5223). The layout is not a piece; the pieces named are P22 (native) and P29 (the 20-second peak family set aside, DF:5387-5389).
- Where: DF:5141-5155; 5149-5151.
- Trade days: all four (counts as written).

### P19. The run of trades under way at a first step (three stored columns)
- Kind: at a move's first step (the record's name: "the run of trades under way").
- Reading: "LEFT OUT, on his yes: the three stored columns of the run of trades under way at a first step." (DF:5096).
- Status: left out on Greg's yes. Earlier, the record: "Claude's versions of the twelfth session (the run of trades under way against the run before it; 'the dipole at the tick', 'the exhaustion at the tick') were never approved as a calculation ..." is in the Markets CLAUDE.md, not in my part.
- Where: DF:5096.
- Trade days: not stated for these columns in my part.

### P20. The crypto and ng program's turns table
- Kind: the program's own trades (the turn amount, the 30-second wait and the fees were set on crypto results, per the record).
- Reading: "Left out with the program's trades: the crypto and ng program's turns table (its turn amount was set on crypto results)." (DF:5387-5388).
- Status: left out of the strategy step (CL list) on Claude's call (DF:5387-5388).
- Where: DF:5387-5388.
- Trade days: not stated.

### P21. The mid price
- Kind: not said (a price figure).
- Reading and status: "NO MID PRICE and no crypto data is in the file." (DF:5101-5102). "The record of a stance is the best bid and the best offer at the two ticks, each on its own: no mid price, no fill, no cost, no size." (DF:5385-5386). "Left out as before: ... the mid price." (DF:5389).
- Where: DF:5101-5102; 5385-5389.
- Trade days: not stated.

### P22. Native (`native_dipole.` and "Native's record")
- Kind: not said.
- Reading: the `native_dipole.` block (741; 833; 741; 863) (DF:5149-5151). "Left out as before: the 20-second peak family ..., Native's record, the information measure, the mid price." (DF:5387-5389).
- Status: left out of the strategy step (Claude's call, DF:5387-5389). No further description in my part.
- Where: DF:5149-5151; 5387-5389.
- Trade days: counts as written (all four).

### P23. Set aside for further research (the record's list in my part)
- Kind: items to read later; not built and not run.
- Items (DF:5127-5135):
  1. THE OPERATOR AGAINST THE ORIGINAL DIPOLE EQUATIONS (`DavisAI1974/Basic_equations`, not attached to this session).
  2. HOW LARGE THE INFORMATION RATIO IS where trading is on both sides, and how that goes with the number of pieces holding a trade and with what the price did. "What counts as large is his number."
  3. DEEPER THAN THE FIRST STEP: what a move does between its first step and its end and after it (every step, not only the first and the last); whether large moves come back (needs the moves that follow); the orders at every level of a move and one order's life after a part fill; what the exhaustion, the dipole and the measure did BEFORE a first step, not only at it.
- Further list, pointer: `root-redesign-20261116/FURTHER_RESEARCH_LIST.md`, seventeen items (DF:5158-5159); items 18 to 20 added (DF:5401-5402); "Save the further research that we talked about until later" (DF:5227-5230). The list file is not in my part and was not opened.
- Where: DF:5127-5135; 5158-5159; 5227-5230; 5401-5402.
- Trade days: not stated.

### P24. Held for the later stage: figuring out what moves the market (forecast, storage, exchange status messages)
- Kind: not tape readings (the record: "Raw exchange data, not in the MBO files held"). These are things the record says could be read and has not been.
- Items (DF:5708-5717):
  - Forecast: follow each new model run through the day; obtain the European model runs and the many-run averages.
  - Storage: the expected figure against the actual one (the surprise, X12), the comparison with the five-year average, and a daily supply and demand balance (production, LNG plant intake, pipeline flows, gas burned for power).
  - The exchange's own status and statistics messages (pre-open or open; the settlement price as published; open interest). "Check whether the curve inputs on S3 already hold them once AWS is reachable."
- Record's words: "In the ROOT stage the forecast and storage are kept simple" (DF:5708-5709). Greg: "keep that in mind for later" (DF:5705-5706).
- Where: DF:5703-5717.
- Trade days: none (not read on the four trade days; the record gives no count).

### P25. Parked column ideas
- Kind: not said.
- Reading: "Workbook columns for an order's first entry time and for the second clock. For the sheet-refill step, later." (DF:5726).
- Also parked (not pieces): downloading the five weekday files (DF:5721-5723); clock-change days (DF:5724-5725).
- Where: DF:5719-5726.
- Trade days: not stated.

### P26. CL01 and CL02 (a move's level emptied; the fifth-step table)
- Kind: not said in the versions' text in my part; the versions are laid along the stages of a move (DF:5366-5367).
- Record's words: CL01 and CL02 are cited for "the fifth-step table", from `HOW_A_LEVEL_EMPTIED.json` (DF:5394-5395). "'A second step', 'every order filled', 'more than one level' are lines the tape draws. The largest way a level empties ('some filled, some pulled') is left in no version; its split is a number of his." (DF:5382-5385).
- Where: DF:5366-5370; 5382-5385; 5394-5395.
- Trade days: the counts for the peak research of 2026-11-17 on the rebuilt rows (DF:5393-5395); the record gives no trade day split for CL01 and CL02 in my part.

### P27. CL03 and CL09 (the first step made by a cancel, faded)
- Kind: CL09 as v2: the record says "the trade beside CL03 that its evidence points to: the first step made by a cancel, faded" (DF:5437-5440). Kind otherwise not said.
- BOTH, CL09: first written, "never opened a trade (it says what is not a signal)" (DF:5413-5414; 5437-5438). "It is now rule 6 of all fifteen" (DF:5438). "If he wants the list exactly as first shown, CL09 trades nothing and fourteen trade." (DF:5439-5440).
- Where: DF:5413-5416; 5436-5440.
- Trade days: not stated.

### P28. CL04 (a stored running total of book totals between two ticks)
- Kind: not said. Reading: "a stored running total of `book_totals` subtracted between two ticks the data sets (CL04)" (DF:5390-5391). Treated as a read of a stored value, not a new line (DF:5390-5392).
- Where: DF:5390-5391.
- Trade days: not stated.

### P29. CL05 (trade legs, narrowed) and the crypto exhaustion/dipole formulas used in CL07 and CL08
- Kind: CL05 about trade legs; CL07 and CL08 the stored dipole line just before a trade. Not said otherwise.
- Reading (DF:5390-5392): "the stored dipole line as it stood just before a trade (CL07, CL08)". CL05: "narrowed to trade legs, where its counts read. The warning uses of CL02, CL08, CL12 and CL14 are out of the rules (kept in v1)." (DF:5441-5443).
- Where: DF:5390-5392; 5441-5443.
- Trade days: not stated.

Note: the two lines at P29 (the crypto formulas, the 20-second and 60-second lines) are P05 and P13's subjects; the crypto formulas themselves are set in Markets CLAUDE.md, not in my part.

### P30. CL10, CL11, CL12, CL14 and the fifteen versions as a set (including the peak evidence files)
- Kind: not said (the record's stance kinds are not written in my part).
- Reading:
  - CL10 and CL11: "opposite sides of the same events; both go forward" (DF:5413-5415; 5441-5442). CL11 "traded the same events as another the opposite way (CL11 against CL10)" (DF:5413-5414).
  - CL12: a warning use, out of the rules (DF:5442-5443).
  - CL14: "bounded by the data: the FIRST print on the other side since the run's latest step, at the level that step made. No length of time is chosen." (DF:5398-5399). Evidence: `ATTRIBUTES_BY_PILE.json` (the peak with no window only) is the evidence of CL14 (DF:5394-5395).
  - "four that were a warning as well as a stance" (DF:5414-5415): named in v2 as CL02, CL08, CL12 and CL14 (DF:5442-5443).
  - "one marked 'cannot be evaluated'" (DF:5415-5416): not named in my part.
  - The fifteen: each laid along a move's stages; the content (the situation, what is observed, the state, the direction, stance, management, built-in, observation, what would show it wrong, cells, storable today) (DF:5366-5370). "six of Claude's fifteen need single orders with their numbers" (DF:5593-5594).
  - v2: "one paper trade for each trigger, one lot ..." (DF:5444-5446) and "No rule looks at another" (DF:5443).
- Evidence and records: `EVIDENCE.md`, `EVIDENCE_COUNTS.md`, `ACCESS_RECORD.md`, `OPEN_QUESTIONS.md` (DF:5371-5373). The VERSIONS.md and OPEN_QUESTIONS.md of `strategy-20261123-claude/` are the content; in my part they are named only.
- Where: DF:5366-5373; 5378-5399; 5406-5447; 5593-5594.
- Trade days: not stated in my part.

### P31. Codex's rules CX01 to CX15 (named in my part; their content is in Codex's folder, not in my part)
- Kind: "Codex's rules read one trade print against the next (the print, the best bid, the best offer, the sign of the two lines, the aggressor, whether the two prints are in different exchange events); six of them (CX05, CX06, CX11 to CX14) manage a paper position that is already open." (DF:5454-5456). Claude's read: "Claude's read the runs of the quote, how a level emptied (filled or pulled), reloads, events through more than one level, and the humps." (DF:5456-5457).
- Status: "Codex's six management rules need an open paper position: Claude's call, they attach to Codex's own entries only, never to Claude's." (DF:5472-5473).
- Record: "NOTHING IN CLAUDE'S RULES WAS CHANGED AFTER READING THEM (his word)." (DF:5452-5453).
- Where: DF:5417-5423; 5449-5457; 5472-5473.
- Trade days: not stated.

### P32. The thirty paper-trading rules (Claude's fifteen plus Codex's fifteen) (as the record put them)
- Kind: "each rule decides at the first tick everything it needs is known" (the protocol, DF:5528-5530); the record's "the trigger, the tick it is decided at, the side ..." (DF:5432-5434).
- Status: "ALL THIRTY ... GO INTO PAPER TRADING, each on its own" (DF:5430-5431). "PAPER TRADING IS THE TEST" (DF:5411-5412). Codex's "Don't change your strategys based on codex" (DF:5427-5428).
- Where: DF:5406-5447; 5427-5431; 5520-5532.
- Trade days: not stated.

### P33. The records of earlier research (set aside, named for discard; not opened by me)
- Kind: "Old research ... NOT TO BE USED" (DF:5300-5304, 5313-5315, 5330-5331, 5344-5346): the old research and strategy documents of earlier sessions.
- Named folders (DF:5538-5548; the list to be put to him, not removed): `paper-rules/20261109/` (128 files: the old rule files, their builders, reviews, tests and bundle); `carry-forward/20261109/` (27); `tasks/family-research-20261022/claude-independent-research-20261113/` (246); `claude-code-cases/` (70); `replay-artifacts/` (22); `claude-code-pins/` (11); `claude-code-derived/` (4). Also the lines of `MARKET_DATA_INDEX.md` that point at them (DF:5545-5546).
- Record's words, BOTH: "NOT USED from that folder: its rules, models and findings (made on the old data)." (DF:5536). "NOTHING IS REMOVED until he types 'delete'." (DF:5551). "The first of those holds the earlier trade-leg record he chose to keep on 2026-11-17, which the stored trade legs were checked against by commit; taking it off the branch leaves that commit in the history." (DF:5549-5550).
- Status: "NOT DONE in this session" (DF:5313-5315 for the earlier discard).
- Also named: Codex's `codex/ng-blind-20261123` branch and `strategy-20261123-codex/` (DF:5417-5423; not opened by Claude before Greg's word; read in part later at DF:5449-5453).
- Where: DF:5300-5317; 5313-5315; 5330-5331; 5344-5346; 5417-5423; 5501; 5536; 5538-5551; 5549-5550.
- Trade days: not stated.

### P34. The peak research count files of 2026-11-17 (Claude's own, last week)
- Kind: "the peak with no window only" (`ATTRIBUTES_BY_PILE.json`) and the fifth-step table (`HOW_A_LEVEL_EMPTIED.json`).
- Reading: "Two count files of the peak research of 2026-11-17 (Claude's own, of last week, on the rebuilt rows) are cited, marked as what they are ..." (DF:5393-5396). "OWNED: they were read in the session without being named to him first. If he rules last week's research out whole, they come out" (DF:5395-5397).
- Where: DF:5393-5397.
- Trade days: "on the rebuilt rows" (not split by day in my part).

### P35. The 20-second peak family (set aside, with its columns in `move_steps`, `leg_peaks`, `turn_peaks` and `resting`)
- Kind: not said.
- Reading and status: "Left out as before: the 20-second peak family (also where its columns ride inside `move_steps`, `leg_peaks`, `turn_peaks` and `resting`)" (DF:5387-5389).
- Where: DF:5387-5389.
- Trade days: not stated.

### P36. The runner rules about the feed (G1 to G4, the thin-feed rule, the ungraded run)
- Kind: rules about how the paper runner reads the feed (not tape readings; listed because the brief names "a rule's saying").
- Items:
  - G1: "the rules read the quote from the trade prints' own bid and offer only; the separate Quote messages are recorded and followed apart, read by no rule." (DF:5810-5812).
  - G2: "the paper runner may call `crypto_ng.tick.reads` and `crypto_ng.tick.line` exactly as they are, nothing else of that package, nothing copied from it." (DF:5812-5814).
  - G3: "a run that starts after the feed's open counts the first 60 seconds of the dipole, the first 20 of the exhaustion, the first run of each quote and the first trade leg as missing inputs; no rule that reads them opens until they are whole." (DF:5814-5816).
  - G4: "the new runner copies the 7e check's stream and order code into a new file with the source lines named; the 7e file is not edited." (DF:5816-5817).
  - Thin feed not scored: "every paper record carries what the feed sent and what it did not ... a strategy whose rule needs something the feed does not carry ... has its paper trades marked 'not scored: the feed lacks <what>'" (DF:5773-5779).
  - Run ungraded: "So the 30 go into paper trading on the tastytrade sandbox with its own stream; every trade of it is marked not scored and none enters the scoring of the new system." (DF:5792-5794). Greg: "We won't give it a bad mark if it doesn't but maybe it will" (DF:5801-5802).
  - Before any code: "a 30-row table of what each rule reads and whether the feed has it." (DF:5808-5809). Not yet made.
- Where: DF:5773-5779; 5792-5794; 5801-5802; 5808-5817.
- Trade days: not stated.

### P37. Named pieces to be read: the RESEARCH COLUMNS questions as written on the page
- Kind: each named question is about the quote or trades at the tick; kind as the record gives it: not said.
- Reading (DF:5094-5095), "the questions, as written there": "how much of a move is left at the first moment it can be known; do large moves come back (marked as NOT answered: only the first step back is there); the thin quote and the whole side of the book at the start of a move; the natural gas exhaustion and dipole at a move's first step and end; the print against the quote; a level eaten or pulled; fresh trading or old trades leaving; the dive, the flip and the tail against the price; which comes first after an event begins; anything observable before it."
- Status: "the dive, the flip and the tail against the price" and "which comes first after an event begins" are named but not described in my part.
- Where: DF:5093-5095.
- Trade days: not stated.

## Records in my part that are not pieces (listed so none is dropped)

- Excel layout and sheet decisions (DF:5081-5102; 5137-5165; 5187-5223; 5258-5274): the separate "moves" and "humps" sheets (35 and 60 columns, DF:5085-5087; 51 and 84 columns, DF:5124-5125); the trade-day sheet (70,582; 76,729; 67,384; 62,823 rows, 201 columns, DF:5144-5147), deleted (DF:5258-5263); the pinned workbook put back to `4262074` (DF:5212-5223); "ROOT_dipoles_pinned.xlsx" 39.7 and 59.3 megabytes at the times the record gives (DF:5126, 5155). Each layout is superseded by the next; BOTH lines kept in the record.
- The every-tick workbook in parts (plan; DF:5194-5211): `root/sheet.py` and `WORKBOOK_README_PAGE.md`, "waits for his word" (DF:5200-5211).
- The 2023-10 research job runs and pod costs (DF:4738-4741, 4780-4787, 4960-4970, 5055-5057, 5183-5185, 5233-5237): infrastructure, not pieces. Not reproduced.
- The fetch program fault (DF:4787-4790): a fault of `root/pod_fetch.py` on the receipt layout, fixed. Not a piece.
- Codex's and Claude's chat reads of 2026-11-08 to 11-18 (DF:5483-5501) and platform notes (DF:5493-5499): not pieces. The platforms (Tradovate, CME practice simulator, tastytrade sandbox, NinjaTrader) are named as options.
- tastytrade sandbox facts (DF:5552-5568; 5788-5800): the order types and the sandbox stream. Not pieces; the stream record counts (5 quote changes; 107 trade messages in ten minutes: 55 buy, 43 sell, 9 side not given, DF:5796-5798) are data-feed facts, not readings of the natural gas tape.
- Graph and agent program (DF:5570-5618; 5636-5687): the plan, the agents, the budgets, the 5.75-hour stop and the flatten rule (DF:5636-5642). Not pieces. Open with Greg (DF:5588-5590): the metric of each keep-if-better loop; Granite as grounding checker; the S3 bucket.
- Keys and secrets: the sandbox client ID, secret and refresh token are in `paper-trading-20261123/tasty-sandbox.env` (DF:5692-5701; 5847-5849). Production keys are in the cloud environment settings only (DF:5695-5696). Not copied.
- Account and pod identifiers (for example DF:5748, 5235, 5055): not copied.

## Questions in my part naming a reading nobody has made yet (apart)

1. DF:4844-4847: "'DO LARGE MOVES COME BACK'. ... Whether a move comes back needs what the next moves did. A new read, to be laid out for him first."
2. DF:4838-4839: "How many of the first quote steps are in the same exchange event as the hump's own trade is a column of the table (`next_..._same_event`) and has not been counted."
3. DF:4939-4944: "THAT THE OPERATOR MATCHES THE ORIGINAL DIPOLE EQUATIONS ... That comparison has never been made." (set aside, DF:5128-5129).
4. DF:4949-4950 (Codex's research question): "are large information ratios real or made by thin trading" (the counts are in P15-P16; the question names the reading of "large").
5. DF:5006-5010: "How large the ratio is at the other reads, and how that goes with the number of pieces holding a trade, is in the stored table and has not been counted: what counts as 'large' is a number of his."
6. DF:5104-5105 (Greg): "If it needs further investigation why it's yes sometimes and no others, srt aside for further research" (answered at DF:5111-5113: "needs no further investigation"; BOTH given).
7. DF:5106-5107 (Greg): "Should we do deeper research after first steps? If this is good put in excel sheets and we'll do further research later" (the deeper research is set aside at DF:5131-5135).
8. DF:5127-5135: set-aside items 1 to 3 (P23), each a reading not made.
9. DF:5094-5095: the RESEARCH COLUMNS questions as written (P37), including "the dive, the flip and the tail against the price", "which comes first after an event begins", "anything observable before it".
10. DF:5385-5386 and 5384: "The largest way a level empties ('some filled, some pulled') is left in no version; its split is a number of his." (a split not made).
11. DF:5582-5583 (the 7e step, the production stream check): "record which event types and fields the production stream delivers for natural gas (quotes, trades, any book depth) and at what timestamp resolution." (The sandbox stream reading is at DF:5795-5800; the production stream reading waits for prod keys, DF:5742-5745.)
12. DF:5593-5594: "what the production stream carries decides which rules can run (the two lines need every trade with its side; six of Claude's fifteen need single orders with their numbers)".
13. DF:5808-5809: "Before any code: a 30-row table of what each rule reads and whether the feed has it." (not made).
14. DF:5704-5717: the held items (forecast model runs, storage surprise X12, supply and demand balance, exchange status messages) (P24) — "Check whether the curve inputs on S3 already hold them once AWS is reachable."
15. DF:5726: "Workbook columns for an order's first entry time and for the second clock." (parked, P25)
16. DF:5792-5793 (Greg): "Let's see how our strategies do even with thin data. We just won't grade them." (a run planned, not made; DF:5801-5802 "Let's see if our strategies sell even with thin data.")
17. DF:5366-5370 and 5406-5416 (the CL rules as paper rules, "one that traded the same events as another the opposite way", "one marked 'cannot be evaluated'"): the marked-unevaluated rule is not named in my part.

## Last line read

DF:5852 (the last line of my part: "- A NEW SESSION. Greg: "Let's start new session". Handoff V (`NEXT_SESSION_HANDOFF_20261124V.md`) is the starting point.").

## Not done in my part, said plainly

- The run 558 items (RESEARCH_PAPER_20261123.md, STRATEGY_HANDOFF_FOR_CODEX_20261123.md, strategy-20261123-claude/) are not in my part and were not read by me.
- `FURTHER_RESEARCH_LIST.md`, `FURTHER_RESEARCH_LIST` items 18 to 20, `NEXT_SESSION_HANDOFF_20261124V.md`, `WORKBOOK_README_PAGE.md`, `root/research_threads.py`, `root/info_measure.py`, `root/research_columns.py`: named in DF; not opened.
- Codex's folder and branch (`strategy-20261123-codex/`, `codex/ng-blind-20261123`): named in DF (DF:5417-5423, 5449-5453); not opened by me.
- Old research folders named for discard (P33): named only; not opened by me.
- No stored table, receipt or parquet file was opened by me. Every figure above is copied from DF.
