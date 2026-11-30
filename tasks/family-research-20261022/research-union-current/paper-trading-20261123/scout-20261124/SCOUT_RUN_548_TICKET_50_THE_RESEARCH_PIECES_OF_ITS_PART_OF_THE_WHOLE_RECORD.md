# Scout run 548 (Haiku): ticket 50, the research pieces of its part of the whole record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 548 (Haiku): ticket 50, the research pieces of ROOT_GAMEPLAN_DECISIONS.md lines 1 to 943

Last line read: GPD:943 (the file's final line, "...the 12 contract months" block ending "...the exchange's settlement prices and open interest as published are now held for these clock days.").

GPD is shorthand, stated once: /home/user/markets-data/tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md. Every "GPD:n" is a line of that file, 1 to 943 of my part. I ran no git command, so no commit id is quoted by me; where the record itself names a commit id, I copy it as the record's words.

## Tool calls by name (14 in all; the hand-back not counted)
- Read x12: brief `/home/user/out/briefs/inventory-scouts-0548-0558.md`; `/home/user/out/briefs/head.md`; GPD lines 1-120; `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/run-0548.json`; `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/BRIEF_STANDING_20261124.md` (whole file, so its "Every agent" section and its last section, "ADDED 2026-11-30, later in the thirty-seventh session: THERE IS NO RANKING..." at its lines 259-266, were both read); GPD 121-240; GPD 241-360; GPD 361-480; GPD 481-600; GPD 601-720; GPD 721-840; GPD 841-943.
- Grep x2 on GPD: (a) pattern for every line containing a question mark; (b) pattern for "Oct 18", "10-18", "Tue Oct 17", "18th". Both were then filtered to lines 1-943. See the disclosure at the end.

## Limits (`run-0548.json`), reported against, none stopped on
- max_tool_calls 60: 14 used. Not passed.
- max_model_calls 60: six model replies including this hand-back. Not passed.
- max_tokens 900000: the harness total is not visible to me. My session's token counter moved from about 15,000,000 to about 14,897,000 over this run. Not known to be passed; the harness figure is for the auditor.
- max_wall_clock_s 3600: I have no timestamp to measure it. Not measured.
- max_sub_agents 0, max_graph_writes 0, max_retries 0: none used, none written.
- The run's whole part (GPD 1-943) was read; nothing was stopped or sampled because of a figure.

## How the pieces are laid out
- Kind: the record says the kind in its own words where it does; otherwise "not said". No piece in GPD 1-943 is laid as an ENTRY, HOLD or EXIT decision. Book and tick pieces are "about the quote and not a trade" where the record gives them that role; the rest are "not said".
- Trade days: the record's own words for which day each piece is read on. Where a piece is design only, "none read in GPD 1-943; the record places it on the four trade days at GPD:..." is written.
- Counts are as written in the record, each with the day its sentence names (none summed).

---

## A. THE TICK RECORD: one row per tick, the native tape, every message
- Kind: not said.
- Reading (record's words): "one row per tick, nothing ever collapsed"; "every message exactly as the exchange sent it (adds, cancels, modifies, trades, fills, clears), each with its two clocks, side, price, size, order number, flags and sequence number"; "Each row carries its trade day, or the mark of the 5 pm to 6 pm stretch, and its position on the tape" (GPD:127-134). Piece 2: "One record for every tick, in tape order, none skipped. The message exactly as the tape has it, every field, with both clocks" (GPD:203-209). Stored columns: none named beyond the fields above.
- Laid against: Greg, "That is correct. We want the tape as it comes." (GPD:205).
- Counts as written: "A trade day has about 770,000 to 880,000 ticks; an Excel sheet holds 1,048,576 rows" (GPD:133-134). The per-trade-day message counts "820,642 / 879,830 / 846,406 / 771,787" (GPD:352-354), which the record says "include the 5 pm to 6 pm hour at the front"; the sentence does not name the day of each figure.
- Cautions and later lines (both, not chosen): GPD:352-355 says the counts "are restated" once the trade day is 6 pm to 5 pm, and that "SPEC-tape-stream.md criteria 1 and 7 are to be rewritten accordingly." No restated count is in GPD 1-943.
- Trade days: the four (GPD:133, 317-318). Not read in this part.

## B. THE PER-TICK BOOK EFFECT: what one tick did to the book
- Kind: about the quote and not a trade.
- Reading: "which order it touched; that order's size before and after; whether the order took a place in line, kept it, lost it or left the book; where the order stood in line just before (how many orders and how much size were ahead of it); the best bid and best ask just before and just after" (GPD:210-212).
- Laid against: "That is correct. We want the tape as it comes." (GPD:205). No count.
- Cautions: "A trade arrives as several ticks: the trade itself, the fill of each resting order, then the cancel or modify that takes the filled size out of the book... Between those ticks the book still shows size that has just traded." (GPD:218-220); "Nothing is decided ahead of time." (GPD:222).
- Later correction or withdrawal: none in GPD 1-943.
- Trade days: four by scope (GPD:318); none read here.

## C. THE EXCHANGE EVENT LABEL and the event-end marker
- Kind: not said.
- Reading: "The exchange's own end-of-event marker, recorded on the tick that carries it" (GPD:213). Addition 2: "The exchange's event label on every tick, saying which ticks belong to the same exchange event (a trade, its fills, the cancels that follow). A label only; nothing is totalled." (GPD:308-309). "marks which tick ends the event" (GPD:221-222).
- Laid against: added on Greg's "Yes add all five as long as 3 doesn't drop the rest of the bid ask depth" (GPD:303-304). No count.
- Cautions: "A label only; nothing is totalled." (GPD:309). Later: none in GPD 1-943.

## D. THE MARKET-STATE CHANGE MARK on the row
- Kind: about the quote and not a trade.
- Reading (addition 1): "A mark on the row whenever the state of the market changes: the best bid or best ask moves, a price level appears or empties, or the order at the front of a line changes." (GPD:306-307).
- Laid against: none. Counts: none. Cautions: none. Later: none in GPD 1-943.

## E. THE FRONT ORDER AT THE BEST BID AND THE BEST ASK (size and times, every row)
- Kind: about the quote and not a trade.
- Reading (addition 3): "The front order at the best bid and at the best ask on every row: its size and its times. This is added to what the row already holds." (GPD:310-311).
- Cautions: "Nothing else about the depth is removed: the whole book, every level and every order, stays in memory at every tick and every calculation reads all of it" (GPD:311-313). Earlier, "Option 2 if it's going to have the book in memory" and "A full picture on every row (about 62 KB times about 3.3 million ticks, roughly 200 GB) is not written." (GPD:226-233).
- Laid against: no value. Later correction: none in GPD 1-943.

## F. THE BOOK COLUMNS, GROUP 3 (L039-L046), incl. the full line at the touched price
- Kind: about the quote and not a trade.
- Reading: "best bid, best ask and the gap; total size, orders and levels on each side; size and orders at the best bid and ask; the full line at the touched price, with its totals before and after; for the touched order its size before and after, orders and size ahead just before, first-entry and last-place times on both clocks (marked 'at least' when carried over the weekend), and what happened to it (joined, stayed, shrank, lost its place, left by cancel or by fill); the Sunday clear and re-listing as marked rows; the weekday snapshot check recorded, the snapshot not applied" (GPD:236-242). Also "the full line at the price that was touched" (GPD:230).
- Laid against: "group 3 is closed as long as it holds all raw data that wasn't calculated" (GPD:236-237, Greg).
- Counts: none in this block.
- Cautions: none stated other than the L043 item (F1). Later: none in GPD 1-943.
- Trade days: four by scope; none read in this part.

### F1. A single figure for how concentrated a line is (L043): NOT CHOSEN
- Kind: about the quote and not a trade.
- Record: "A single figure for how concentrated a line is (L043) is deliberately not chosen yet." (GPD:242-243). It is named, not built.
- Later: none in GPD 1-943.

### F2. THE LONGEST LINE OF ORDERS AT ONE PRICE (measurement of the full-line size)
- Kind: about the quote and not a trade.
- Reading: the full line of orders at the touched price (GPD:238-240); "Before any full line of orders is promised inside an Excel cell, measure the longest line at one price on the real tape: a cell holds at most 32,767 characters." (GPD:350-351).
- Laid against / counts (as written): "measured on the seven raw files: the longest line of orders at one price at any tick is 49, the usual line 7 to 8, and 99 of every 100 ticks have 24 or fewer. The count was checked against the exchange's snapshot at all five file boundaries. A full line always fits in one cell." (GPD:515-518).
- Cautions and later: GPD:350-351 "This does not block the gameplan; it does block writing the workbook." GPD:513-515 "The 32,767-character cell limit and a trial sheet were never put to him; they came only from the spec. The limit is now settled by measurement on the seven raw files" (both lines; not chosen between).
- Trade days: "the seven raw files" (GPD:516); the record does not name them in this part.

## G. ORDER LIFE HISTORY (L037, L038)
- Kind: about an order's life; ENTRY/HOLD/EXIT not said.
- Reading: "Each order's life is followed row by row: it enters, shrinks, grows or changes price and goes to the back of the line, is filled, leaves. Each of those rows carries, for the order touched: which step of its life this is so far, the tick where it first entered, the tick of its previous step, and, on the row where it leaves, how it ended (cancelled or filled completely). An order still resting when the record ends is shown in the last book picture, not on a row." (GPD:358-364).
- Also: "An order carried over the weekend starts its history at the Sunday re-listing, marked." (GPD:365). Contract and session on each row (GPD:369-371).
- Cautions: "The tape shows that an order was cancelled, not who cancelled it or why. Cancels just after 5 pm are recorded as cancels in the 5 pm to 6 pm stretch, with no cause attached." (GPD:367-368). "The order number ties the rows together. It is a label, never an input to a calculation." (GPD:366).
- Later: none in GPD 1-943.

## H. AN ORDER'S AGE: first entry and last place in line, both clocks
- Kind: about an order's age; ENTRY/HOLD/EXIT not said.
- Reading: "Each order keeps when it first entered and when it last took its place in line. Orders carried over the weekend are marked, because their true entry time is not on the tape." (GPD:198-199). "first-entry and last-place times on both clocks (marked 'at least' when carried over the weekend)" (GPD:240-241).
- Counts as written: each Sunday file "opens with a clear and one block of re-listed orders with a single stamp (342 on Oct 1, 350 on Oct 15), and no clear on weekday evenings" (GPD:335-337). These are Sunday start-up files, not trade days; the record uses them only to seat the book (GPD:491-496).
- Cautions: "Databento: those re-sent orders carry the time of the re-send, not their original entry." (GPD:335-336). Later: none.
- Trade days: the Sunday files of Oct 1 and Oct 15 (GPD:336).

## I. EACH ACTION'S SIDE AND HOW FAR FROM THE BEST PRICE (L047)
- Kind: about the quote and not a trade.
- Reading: "each action's side and how many levels from the best price it happened at" (GPD:292). Laid against: none. Counts: none. Cautions: none. Later: none.

## J. EACH TRADE'S SIDE AND SIZE, AS THE TAPE GIVES THEM (L048)
- Kind: not said (a record of a trade on the tape; no ENTRY/HOLD/EXIT given).
- Reading: "each trade's side and size as the tape gives them (adding trades up into 'flow' over a stretch waits)" (GPD:293).
- Caution: the flow aggregation "waits" (GPD:293). Later: none in GPD 1-943.

## K. THE PATH OF THE BEST PRICES AND OF TRADE PRICES, TICK BY TICK (L052)
- Kind: about the quote and not a trade. Reading: GPD:294 as written. Laid against, counts, cautions: none in GPD 1-943.

## L. ANYTHING IRREGULAR OR MISSING, FLAGGED ON ITS TICK (L053)
- Kind: not said.
- Reading: "a gap in the exchange's sequence numbers, a cancel for more than was resting, a message for an order the book does not know" (GPD:214-215); "anything irregular or missing, flagged on its tick" (GPD:295).
- Laid against: none. Counts: none. Cautions and later: none in GPD 1-943.

## M. WHEN EACH TICK COULD FIRST BE KNOWN (L074), and the known-by rule
- Kind: not said.
- Reading: L074 at GPD:296; "a value at a tick may use only data that had arrived by that tick" (GPD:51-57); the assumed times for points without a public time: "a forecast run 4.5 hours after it starts, a station reading 10 minutes after, a grid hour 2 hours after" (GPD:177-179).
- Cautions: "Where it does not [record the real time], the value is pinned at a stated assumed time" (GPD:177-179). Later: none in GPD 1-943.

## N. STRAIGHT-FROM-THE-TAPE FIELD GROUP (14 fields)
- Kind: not said. Fields: "trade id, event clock, receive clock; L027, L028, L030-L036; L072, L073" (GPD:141). Treatment: "laid down fresh from the raw MBO". Count as written: 14.

## O. CALCULATED-FROM-TAPE FIELD GROUP (57 fields: L037-L071; L074-L076; S01-S19), start empty (GPD:143)
- Kind: not said. Treatment as written: "start empty, calculated fresh".
- Sub-blocks named in my part:
  - O1. L049-L051: "depletion and refill, recovery, turnover" (GPD:298, "After ROOT (each needs a definition first)").
  - O2. L059-L066: "dipoles, family geometry, ancestry, chains" (GPD:298).
  - O3. L067-L071: "pre-births" (GPD:298; Greg on prebirths GPD:379-380; "Frankie will just have to learn why and how dipole works" GPD:417-419).
  - O4. L075, L076 and S01-S19: named by number only (GPD:298). S01-S19 is named as "S fields" (GPD:414-415) and listed among the 69 of 99 layers (GPD:713-716).
- The 69-layer statement (GPD:713-716): "69 are the front-month order tape itself or are worked out from it (L027 to L076, S01 to S19: messages, order lives, the full book and its lines, flow, depletion and refill, dipoles, families, pre-births, clocks)."
- Laid against: none; "each needs a definition first" (GPD:298).
- Later: none in GPD 1-943.

## P. LEGACY COLUMNS L054-L058 ("made to match the 2021 work")
- Kind: not said.
- Reading: "With Step 1, handled separately: L054-L058 (the 'legacy' columns made to match the 2021 work)." (GPD:301).
- Later: none in GPD 1-943.

## Q. 2021 STEP 1 ANSWERS (L080, L083-L089): not wiped
- Kind: not said. Record: "Step 1 is going to be different initially don't wipe it" (GPD:113, 592). "The Step 1 columns hold no values in any old workbook (they are empty on every trade), so nothing of Step 1 is lost" (GPD:606-607). "the Step 1 fields are empty in the old workbooks" (GPD:567-568).
- Cautions and correction (both lines): GPD:606-607 and the correction at GPD:691-698: "On a row of an October 2023 trade day there is no old Step 1 value to keep, because the old outputs are on other dates. What carries over is the definitions... and the questions they answer. They are calculated fresh on the four trade days as part 2 calculations."
- Trade days: no Oct 2023 value exists (GPD:691-694).

## R. THE 13 OUTSIDE DATA POINTS (X01-X13), pinned onto every tick
- Kind: not said (context pinned to ticks, not a trade decision). Pinning rule: "Each value holds, unchanged, on every tick from the moment it takes effect until the next value replaces it." (GPD:159-160). "the 13 stay, and are pinned onto every tick of the timeline" (GPD:154). Record's example: "the storage number for that day will be the same thing for every tick until the number changes on a Thursday. Forecast temp will be that temp for every tick in that hour and change for the next hour." (GPD:149-152).
- Four fixes (Greg: "A, keep the four fixes"): (1) storage as first printed; (2) X12 filled; (3) temperature from hourly readings, gas day ending 10 am Eastern; (4) the published figures underneath each point on the row (GPD:858-864).
- Source table (GPD:909-918), each point's source as written: X01, X03, X04, X08 CFTC weekly report files, free; X02, X09 Iowa State archive; X10 same archive; X05, X07 EIA files or api.eia.gov with a free key; X11 EIA revisions level and saved Internet Archive pages; X12 saved pages on the Internet Archive and EIA's report; X06 exchange calendar, nothing to fetch; X13 Databento, paid.
- Completeness (GPD:573-577): "All 142 files match the manifest. Positioning, forecasts and the curve are complete... A missing hour stays missing." Gaps: "a handful of single hours in the station records (one of them, Boston at 8 am Eastern on Oct 2, is inside a trade day) and three hours of one region's demand table."
- Trade days: "the four trade days" (GPD:840-841, 628, 637-639). The record names Oct 2 for the Boston gap (GPD:576-577).

### R1. POSITIONING: X01, X03, X04, X08
- Reading (GPD:852-857): "On every row, from the latest CFTC report known at that tick: the funds' net position (long minus short) in the NYMEX gas contract; its change from the week before (X03); where it stands among the last one year (X01) and three years (X04) of weekly reports; the same one-year standing for the ICE Henry Hub contract (X08). The published long, short and net figures and the number of reports in each window are on the row as their own columns. Window lengths are declared by name."
- Kind: not said. Status: "CLOSED by Greg" ("Yes that's right for positioning.") (GPD:852).
- Laid against: "positioning equals the CFTC file" (GPD:630).
- Counts as written: "the release rule moves a report a business day in a holiday week" (GPD:630-631). "On the usual weekly timetable no positioning report and no storage report comes out inside any of the four trade days." (GPD:844-845).
- Cautions and later: the time each October 2023 positioning report was published is "still missing" (GPD:847). Later: none in GPD 1-943.
- Trade days: four (GPD:844-845); not read in this part.

### R2. FORECAST TEMPERATURE AND MODEL DISAGREEMENT: X02, X09
- Reading: forecast temperature from Iowa State archive (GPD:912); "one forecast per trade day for now, the last one made before the trade day" (GPD:167-168); "the forecast, the disagreement and the expiry count are made once per built trade day and known from its open" (GPD:637-639). "Every forecast run stays in the point table with its time" (GPD:882-883).
- Laid against: none. Counts: none.
- Cautions and both lines: Greg: "for the forecast weather numbers, for this purpose just stick with one forecast for right now. It's not going into the actual root calc..." (GPD:167-170); "Following each new model run through the day is left for the price-curve forecasting stage." (GPD:170). Later: "Keep the storage and weather forecasts simple... his earlier ruling stands: one forecast per trade day, the last run known before the trade day opens" (GPD:879-882). Open question on whether a row shows every run or one before open, GPD:873-875, answered as stated call at GPD:881-887.
- Trade days: four (GPD:637-639).

### R3. OBSERVED WEATHER, HOURLY STATION READINGS: X10 (temperature rebuilt)
- Reading: "worked out from hourly readings, not from the day's high and low; gas-weighted with the weights stated; on the gas day ending 10 am Eastern; wind and carry-over from the previous days as their own columns. The hourly readings and hourly forecast temperatures are pinned city by city underneath it." (GPD:172-176). Also GPD:862-863.
- Counts as written: "an hourly temperature for each of 18 cities" (GPD:873-874) and "the 16 city weights are scaled to add up to 1, as the original did" (GPD:631-632). Both lines given; the record does not say how they relate.
- Source folder count: "The source folder now holds 127 files: readings for Austin and San Antonio and routine-only hourly files were added." (GPD:876-877).
- Cautions: Boston missing hour, Oct 2 8 am (GPD:576-577; 633). Later: none.
- Trade days: Oct 2 (Boston gap) as written; four by scope.

### R4. WIND AND GAS BURNED FOR POWER: X05, X07 (EIA hourly grid data)
- Reading: "'as it was' means the EIA's own US48 figure, as in the original files, not our sum of the regions" (GPD:865-866). Six regions (X05, X07) (GPD:840). Source (GPD:914): "EIA, www.eia.gov files or api.eia.gov with a free key".
- Counts as written: the file "holds 62 balancing authorities and no national row" (GPD:847-848). Three hours of one region's demand table missing (GPD:576).
- Cautions and both lines: "the hourly grid figures are the current revision; the source does not keep the first-published values" (GPD:183-184). Access: Greg "approved api.eia.gov on 2026-11-16" and the data "were fetched the same day" (GPD:866-867); but "web.archive.org and api.eia.gov are not [allowed]. Greg can add them by hand" (GPD:926-928). Both lines given; not chosen.
- Trade days: four (GPD:840-841).

### R5. WEEKLY STORAGE, AS FIRST PRINTED: X11
- Reading: "Storage: the figures as they come out on Thursday morning. Greg: 'that's what the market uses for trading.'" (GPD:171); "the storage number for that day ... until the number changes on a Thursday" (GPD:150-151); fix (1) "storage (X11) as first printed on Thursday morning, not the later revised figure" (GPD:859-860). The level from EIA's `revisions.xls`: "holds each week's storage LEVEL as estimated before any revision (checked on the week ending Jan 20, 2023: 2,729 there, 2,734 in the history)" (GPD:841-843).
- Counts as written: 2,729 and 2,734 (week ending Jan 20, 2023) (GPD:842-843).
- Cautions and both lines: "The weekly change and the five-year comparison exactly as printed are not in that file" (GPD:843-844); the saved Internet Archive page is named for them (GPD:915). Earlier status "Not made yet: storage (X11)..." (GPD:633-635) and later "the level as first printed does not need the Internet Archive" (GPD:841-842). Both lines given.
- Trade days: "no positioning report and no storage report comes out inside any of the four trade days" (GPD:844-845).

### R6. STORAGE ESTIMATE AGAINST ACTUAL: X12 (no values)
- Reading: "X12 (storage estimate against actual) has no values: the numbers were never taken out of the saved pages. Fix: take them out." (GPD:164-165). Source (GPD:916): saved pages on the Internet Archive and EIA's report.
- Later and cautions (both lines): "The storage estimate (X12) is not chased now: its column is there, empty, with the reason." (GPD:883-884); "the street estimate for X12 (needs `web.archive.org`)" (GPD:845-846, 868-869). Network: `web.archive.org` not allowed (GPD:926-928).
- Trade days: none read.

### R7. SESSIONS SINCE THE FRONT CONTRACT EXPIRED: X06
- Reading: "the expiry count is 3, 4, 14, 15 for the four trade days (NGV23 expired Sep 27, 2023)" (GPD:628-629; table GPD:917: "the exchange calendar; nothing to fetch"). The record's sentence does not name which number belongs to which day.
- Laid against: "the expiry count... made once per built trade day" (GPD:637-639). Cautions: none. Later: none.

### R8. THE FUTURES CURVE, EVERY CONTRACT MONTH: X13
- Reading: "the curve's front-month trades equal the order tape"; "the curve's front price at each open equals the last settlement record known before it" (GPD:631-633). "The curve trades of the front contract are identical to the trades on the order tape held, on all four clock-day files checked" (GPD:573-574).
- Counts as written: "146 outright contract months plus the calendar spreads in each definitions file; settlement-price and open-interest records in each statistics file" (GPD:937-939). "last prices on the curve start fresh where the held curve files have a gap (Oct 4 to 15), so no Oct 3 price is carried into Oct 16" (GPD:633-634).
- Cautions: "The full order tape of the other contract months is not bought." (GPD:938-939, 814-815). Pull "for $0.80" (GPD:936-937). Quoted prices of the other pulls (GPD:931-935).
- Later: none in GPD 1-943.
- Trade days: "UTC clock days Sep 29, Oct 1 to 3 and Oct 16 to 18, 2023" were the quoted range (GPD:932-933); the Oct 4-15 gap as written (GPD:633-634).

### R9. THE HOLD RULE FOR THE 13 (pinned values) and the rule for rows outside a trade day
- Kind: not said.
- Reading: GPD:159-160 (above); "A written row outside a trade day (the 5 pm to 6 pm stretch, the Sunday start-up before trade day Oct 2) would otherwise show the previous trade day's figure or none. The pinning step states what such rows show." (GPD:637-640).
- Later: none in GPD 1-943.

### R10. THE FOUR FIXES (cross-reference): GPD:858-864 (see R5, R6, R3, and the published figures under each point).

---

## S. 2021 STEP 1 FAMILY DEFINITIONS, AND THE BASE AND GROWTH COLUMNS
- Kind: about a group of trades (a family); ENTRY/HOLD/EXIT not said.
- Reading (Greg, second session of 2026-11-16, quoted): "That original step 1 data gives family definitions for how the families shaped up across those days. The structure is trade agnostic. The smaller families fit thousands of trades while the largest only fit one or two but they weren't individually structured by trade." (GPD:589-591).
- The two columns: "First column: Step 1 as it was originally defined (the frozen detector and the family rule), made on the four trade days from the data we hold. Second column: the growth." (GPD:733-738).
- Base and growth, Claude's call: "Each Step 1 column keeps the 2021 base exactly as it was, and a second column beside it holds only what the new data adds." (GPD:601-605).
- Caution and correction (both lines): GPD:601-605 "keeps the 2021 base exactly as it was" versus the correction at GPD:691-698 (no old value exists on an Oct 2023 row; "They are calculated fresh on the four trade days"). Also GPD:619-620 and 606-607 ("the Step 1 columns hold no values in any old workbook").
- Counts: none in this block.
- Trade days: the 2021 base is Sep to Nov 2021 (GPD:684-685); the frozen Step 1 detector and family classifier "were never run on October 2023" (GPD:711-712).

### S1. THE FAMILY RULE (families as centres over many events)
- Reading: the family rule, "whose families are centres worked out over many events" (GPD:803-804). Not confirmed as the averaging calc (see S7).
- Cautions: "A definition built on a fixed window (the family rule reads a 20-second roll over the 60 seconds before) cannot simply drop its window" (GPD:695-697). Later: "All caps and limits come out... no fixed windows" (GPD:817-818).
- Trade days: the family rule is in the Step 1 programs (GPD:803); no trade day in this part.

### S2. THE FROZEN FAMILY CLASSIFIER (families A, B, C; centroids over 78 features)
- Record: the frozen classifier `research/FRANKIE_NG_PRE_FAMILY_CLASSIFIER_FROZEN_OPERATIONAL_20260817.json`, "families A, B, C as centroids over 78 features" (GPD:648-650); "the classifier frozen on 2026-08-17" (GPD:668).
- Laid against: "The frozen Step 1 detector and family classifier were never run on October 2023." (GPD:711-712).
- Cautions and both lines: listed as a hard-coded boundary to come out (GPD:668, 817-820); "The old families, chains and definitions are the base, not a mould." (GPD:820-822).
- Trade days: never run on Oct 2023 (GPD:711-712).

### S3. THE FROZEN DETECTOR AND ITS 0.85 THRESHOLD (Step 1 canonical table)
- Record: `research/ng_exhaustion_chain_canonical_table_20260817.py` (GPD:645-646); "a 20-second roll and a 0.85 quantile threshold per UTC clock day" (GPD:668).
- Caution: "the original detector sets its threshold from the 0.85 level of a whole UTC clock day's readings. Taken over the whole day, that uses readings from later in the day than the tick it is applied to, which a row on the timeline may not do." (GPD:740-742). "To raise when the first column is laid out" (GPD:740-742).
- Later: none in GPD 1-943.

### S4. THE 20-SECOND ROLL OF THE PER-SECOND SIGNED FLOW (candidate for the averaging exception)
- Reading: "the 20-second roll of the per-second signed flow, which sits beside the per-second values themselves" (GPD:802-803). Also "a 20-second roll and a 0.85 quantile threshold per UTC clock day" (GPD:668).
- Status: "Which calculation it is has not been confirmed; Greg said 'I think'." (GPD:801). Candidate only.
- Counts: none. Later: none in GPD 1-943.

### S5. THE AVERAGING EXCEPTION INSIDE STEP 1 (a calc that works the same data both ways)
- Record: "There is an exception to my long standing rule. I think there's a calc in step 1 that does averaging because it adds something in addition to not averaging the same data. I think it does it both ways for different answers so note that." (GPD:794-796). Rule: "both are kept... it never replaces the individual values" (GPD:798-800).
- Status: not identified (GPD:801-804). Candidates: S4 and S1.
- Cautions: "The exception is for that calculation only. The rule stands everywhere else" (GPD:806). Later: none.

### S6. CHAINS: "chains 4 deep ... 5 deep", chain states P, O, S, X, repeating pairs and triplets
- Counts as written: "the gate counts chains 4 deep 9 times and 5 deep once in about 153,000" (GPD:756-757). Vocabulary: "the chain states P, O, S, X, the repeating pairs and triplets" (GPD:758-759). "'Not seen yet' is its own status for things too rare for four trade days" (GPD:765-766).
- Dates: the 55-week gate, 2025-06-29 to 2026-07-12 (GPD:647-648, 684-685). Not October 2023.
- Cautions: "Ratios, scores and rankings enter as questions to re-ask per event, not as findings." (GPD:766-767). Later: none.

### S7. THE 55-WEEK GATE AND ITS EVENT TABLES
- Counts as written: "235,170 events over 55 weeks, no mismatches" (GPD:648); "the 54-week base (231,532 events), the held week (3,638) and the reconciled 55-week set" (GPD:651-652); "the week of 2026-03-29 held aside and inserted later" (GPD:646-647).
- Caution and later (both lines): the event tables "were kept only as GitHub Actions artifacts (ids 9281733364, 9281272840, 9306082330). All three were checked on 2026-11-16 and return 'not found'" (GPD:652-654); "Codex: the full original 235,170-event table remains unlocated." (GPD:680). The V0 copy: "published to S3 under `nymex/ng_exhaustion/v0/`" (GPD:654-655).
- Dates: 2025-06-29 to 2026-07-12 (GPD:647).

### S8. THE NATURAL GAS EXHAUSTION CHAIN WORK (Step 1 outputs of Aug 2026)
- Record: "the natural gas exhaustion chain work" (GPD:643-645); the programs and branches (GPD:645-647). The Codex-found outputs: `chatgpt/ng-exhaustion-post-phase2-20260818` at `59c03e8` with `research/generated/ng_exhaustion_exact_d1_master_20260818/`, eight D1 analyses (`..._core8_v2_20260818/`, `..._v2_20260818/`), the focused P-O-X ledger of 3,429 events (`ng_exhaustion_pox_focused_20260819/`), and `research/NG_EXHAUSTION_CHAIN_STEP1_ORIGINAL_FILE_MAP_20260820.md` (GPD:673-677).
- Also `chatgpt/ng-exhaustion-entry-timing-revival-20260818` at `2852f57`: "the entry-timing outputs of 2026-08-18 and the D1 to D5 predictability follow-up" (GPD:678-679).
- Dates (GPD:683-685): "The D1 ledger and the entry rows run from the week of 2025-11-02 to the week of 2026-07-12; the 55 weeks run 2025-06-29 to 2026-07-12; the census is Sep to Nov 2021. The four trade days are October 2023. No old row can be laid against a tick row of the four trade days."
- Caution (trade cost, record's own): "The ledger's `with_descendant_net_0_5_ticks`, `_net_1_ticks`, `_net_2_ticks` (and the `against_` columns) are the move less an assumed cost of 0.5, 1 or 2 ticks (`ng_exhaustion_exact_d1_master_ledger_20260818.py`, lines 53 to 57), and the profit rankings rest on them. Under 'trade cost is not a market condition' those columns and rankings are not carried into new work." (GPD:686-689). Later: none in GPD 1-943; the record's line "The old outputs stay where they are, in git, as the record of what the definitions found on their own dates." (GPD:697-698).

### S8a. EXACT-D1 MASTER LEDGER: 18,837 rows
- Record: "the exact-D1 master ledger, 18,837 rows, its summary, predictor and rankings" (GPD:673-674). Dates as S8. Cautions and later: as S8 (GPD:686-689).

### S8b. FOCUSED P-O-X LEDGER: 3,429 events
- Record: GPD:676-677. Dates as S8. Cautions: none stated for this ledger beyond S8.

### S8c. EIGHT D1 ANALYSES; ENTRY-TIMING OUTPUTS; D1 TO D5 FOLLOW-UP
- Record: GPD:675-676 (eight D1 analyses, `core8_v2`, `v2`), GPD:678-679 (entry timing of 2026-08-18; D1 to D5). No counts. Cautions: the trade-cost columns (S8) are named for the ledger; the record does not say these outputs carry them.

### S9. A FAMILY ON OCTOBER 18 (Desktop's family work) : the record names it, I did not open it
- Record: "the only family work on any of them is Desktop's for trade day Oct 18 (Markets `artifacts/sqlite-triage/20261022/families/`): 749 open-world families read out of the old ROOT run's derived structures" (GPD:707-709). "It rests on old ROOT output, covers one trade day of the four, and its own audit says the export does not keep the links from a family to its birth, timestamps or terminal state." (GPD:709-711). Also GPD:777 "Desktop's family work for trade day Oct 18 (still in Markets)".
- Counts as written: 749.
- Caution: as above. Later: none in GPD 1-943.
- Trade day: 2023-10-18 is named by the record here. I did not open any file of it. Test-day status of 2023-10-18 is stated in the brief and the head, not in this block.

---

## T. THE LIFECYCLES (dipole, pre-births, ramps, exhaustion as lifecycle behaviours)
- Kind: not said. Record: "figure out lifecycles in advance and populate the sheet as they happen by tick" (GPD:375-377). "The bigger ones as well and prebirths and all that." (GPD:379-380).
- Laid against: none yet. "For the bigger lifecycles the stages have to be defined first; that work belongs to the stage after ROOT and its results go onto the same timeline." (GPD:398-399).
- Cautions: "Every row holds only what could be known at its tick... A row can say how far along something is so far; it cannot say how it will end." (GPD:390-391). Later: none in GPD 1-943.

### T1. THE DIPOLE (as a lifecycle behaviour, not a formula in this part)
- Record: "a dipole stage, a pre-birth" need definitions first (GPD:417-418); "Frankie will just have to learn why and how dipole works" (GPD:418-419); "Dipole lifecycle isn't specific to each trade. There are behaviors that apply to all of them but act specifically in that trade." (GPD:468-469). Also L059-L066 "dipoles" (GPD:298) and S-fields "dipoles" (GPD:714).
- No formula is given in GPD 1-943. The record says "its stages have to be defined first" (GPD:398-399).
- Later: none in GPD 1-943.

### T2. PRE-BIRTH SIGNALS
- Record: "what its pre-birth signals and its exhaustion look like" (GPD:471-472); "Lifecycles... prebirths" (GPD:379-380). L067-L071 "pre-births" (GPD:298).
- Later: none in GPD 1-943.

### T3. RAMP
- Record: "what a ramp that has this behavior means and what it will do in the future" (GPD:381-382). No definition in GPD 1-943.

### T4. EXHAUSTION (lifecycle behaviour, as named in the Frankie section)
- Record: GPD:471-472 (above). The Step 1 exhaustion chain work is S8. Both are named in GPD 1-943; the record does not join them in this part.

---

## U. SESSION PART: the 2:28 to 2:30 pm Eastern settlement window (label on each row)
- Kind: not said. Record: "the part of the exchange's session it falls in (the trade day, the 5 pm to 6 pm stretch, the 2:28 to 2:30 pm Eastern settlement window)" (GPD:369-371). Also GPD:370-371 "the expiry date is not on the order tape; it joins when the exchange's contract definitions are held." Later: none in GPD 1-943.

---

## Measurements in my part (facts, not pieces; counts as written)
- The 5 pm to 6 pm stretch: "evening of Mon Oct 2, 418 messages (359 cancels, all in the 17:00 minute; then 57 adds, 1 modify and 1 other from 17:45 on); evening of Tue Oct 17, 490 messages (404 cancels, 399 of them in the 17:00 minute; then 85 adds and 1 other from 17:45 on). No trade in that hour on either evening." (GPD:329-332).
- Sunday re-listed blocks: 342 on Oct 1; 350 on Oct 15 (GPD:336).
- Full-line measurement: 49, 7 to 8, 99 of every 100 ticks at 24 or fewer (GPD:516-517). (Also a piece, F2.)
- Trade-day message counts: 820,642 / 879,830 / 846,406 / 771,787 (GPD:353-354). (Also piece A.)
- Completeness check: 142 files match the manifest (GPD:573-574); Boston 8 am Eastern on Oct 2 missing (GPD:576-577).
- Expiry count: 3, 4, 14, 15 (GPD:628). (Piece R7.)
- Curve: 146 outright contract months (GPD:937-938). (Piece R8.)
- Vendor snapshot counts: none given as a number in GPD 1-943. The record's count identity is at GPD:320-322.
- Step 1 counts: 235,170; 231,532; 3,638; 18,837; 3,429; 749; "about 153,000"; 55 weeks; 1,565 daily objects and 26.6 GB for the five-year tape (GPD:772-773). These are listed at their pieces above (S7, S8a, S8b, S9, S6) and the five-year tape at the apart list below.
- Cost quotes (record's own): contract definitions $0.04, exchange statistics $0.01, every month's trades $0.75, the full order tape $4.83 (about 2.9 GB before compression) (GPD:931-935); the pull "for $0.80" (GPD:936-937). Not research pieces; listed so none is dropped.

## Lines in my part that are design, storage, process, withdrawn or not pieces (listed so none is dropped; no ranking)
- Trade-day cut and stretches: GPD:33-36 (6 pm to 5 pm; 5 pm to 6 pm stretch); GPD:61-63 (the book is the week); GPD:491-499 (extra ticks; complete the book only, no calculation); GPD:500-503 (the mark for an order that entered before the written record); GPD:504-506 (a calculation starts with nothing behind it at the first written row of each week).
- Withdrawn item: GPD:315-318, the fifth addition, "Writing out Monday Oct 16 as a fifth trade day" — withdrawn: "Keep Monday as warm up only, stick with the 4 days." Monday Oct 16 is warm-up only (GPD:315-318, 493-496).
- Piece 0 (put everything together, CLOSED 2016-11-16 in the file's own date, GPD:77-106): the timeline and the check for "pinned correctly" (GPD:95-102), including the playback check (GPD:101-102).
- The 141-field table (GPD:136-147): counts as written: Straight from tape 14; own labels and bookkeeping 8 (GPD:142); calculated from tape 57; 2021 Step 1 answers 8; Frankie's outputs 13 (GPD:145, "blank"); reference documents 28 (GPD:146); outside data points 13. Total 141 as the table's own sum.
- Our labels and bookkeeping (8): "day, trade ordinal, trade cursor, known-by clock, coverage, source revision, source path; L029" (GPD:142).
- Frankie's outputs, blank (13): L077-L079, L090-L099 (GPD:145).
- Reference documents and 2021 objects (28): L001-L023, L025, L081, L082 (reference, GPD:146); L024, L026 (2021 tape objects, GPD:146). Not on a per-tick timeline; untouched.
- Vendor snapshot records: GPD:320-325 (kept in their own table; "Records in a raw file = rows written + ticks run through the book but not written + snapshot records").
- Full book picture at each trade: GPD:230-234 (143,979 built on 2026-11-16 on four `trade-day-book-*` branches; cut at 5 pm; to be rebuilt). "A full picture on every row... is not written." "The complete book at any tick is the nearest saved picture plus the changes after it, exactly."
- Frankie's answer key and playback (not a piece; design): GPD:424-464, 466-478.
- Hard-coded boundaries of the Step 1 programs (the list that comes out): GPD:597-600 (owed to Greg; "the lineage followed back at most 5 generations; the 52-week and 26-week blocks; the family classifier frozen on 2026-08-17"), GPD:665-668 ("the lineage followed back at most 5 generations; 52-week and 26-week blocks; a 20-second roll and a 0.85 quantile threshold per UTC clock day; a 45-second refractory gap; horizons 5 to 300 seconds; a 2-tick material move; the top 10 book levels; weeks and days cut on the UTC clock day (against the trade-day rule); the classifier frozen on 2026-08-17"), GPD:817-819 ("No cap on how far a lineage is followed, no fixed block lengths, no fixed windows, no top-N levels, no threshold that keeps an event from being recorded").
- Five-year full order tape on S3: `nymex/ng_mbo_5y_v0/`, manifest `research/kalshi/NG_EXHAUSTION_MBO_5Y_CANONICAL_OBJECT_MANIFEST_20260822.json`: "1,565 daily objects, Aug 2021 to Aug 2026, 26.6 GB... It covers every one of the 55 weeks and every weekday of October 2023" (GPD:770-776). Needs AWS: "Both need AWS, which is off limits today" (GPD:775-776); "AWS (Greg...): 'Aws is unavailable so don't try it.'" (GPD:828-829).
- Trade-cost statements (record's own): GPD:686-690 (above, S8).
- Five-year tape and the "other contract months not bought": GPD:814-815.
- Workbook frame, README pages and the old sheet's deletion: GPD:245-277, 551-557, 613-617 (deleted 672 files, "The folder went from 2.1 GB to 294 MB"). Groups: old material deleted (GPD:613-617).
- xlrd (a library, not a piece): GPD:744-746.
- Old ROOT location: GPD:342-346 (branches and commit `7f34afa`; producer package pin `2ebb8ce8ef4834545ad99a4ecdff50c18c5b3134`).
- Two Step 1 pieces that were replaced (to the record's words): "Old work that gets replaced is not written up" (GPD:58-60).
- Book reads, Oct 2 and Oct 17 evenings: GPD:329-332 (above).
- Greg's decision of depth: GPD:725-731 ("The rerun reads the whole picture: the full order tape with the full book at every tick, and the 13 outside points beside it.").
- "The data makes the decisions" and "one stop" rule: GPD:808-826.
- Merge rule for the Step 1 knowledge base: GPD:748-780 (statements, not mixed rows; "Not seen yet" status; ratios, scores and rankings enter as questions to re-ask per event).

---

## QUESTIONS AND OPEN POINTS IN MY PART (every question-mark line and every open point)

Question-mark lines (grep, lines 1-943; all six are in my part):
- GPD:404 "Thoughts?" (Greg: "I think we should figure out all of the calcs we're wanting to do ... and have those all done in root. Thoughts?") — answered in part at GPD:406-416 (Claude's proposed shape, awaiting Greg's yes); confirmed GPD:531-535.
- GPD:405 "That's just one part of root right? We still have root calcs to figure out." — answered at GPD:408-416.
- GPD:726 "...once the foundation exists?" — answered "Yes to your question." (GPD:725-727).
- GPD:753 "...while also adding nothing? You tell me". — Claude's answer at GPD:755-780.
- GPD:832 "Why can't the 13 dp files be made or checked until aws is back?" — answered by Greg's three instructions (GPD:832-835).
- GPD:909 "Free?" (column header of the source table) — not a question of content.

Open points and questions, with the record's words and file:line:
1. GPD:186-187: "Whether the files exist for the four trade days is not yet confirmed." — later confirmed at GPD:838-839 ("Read and confirmed to cover the four trade days").
2. GPD:170: "Following each new model run through the day is left for the price-curve forecasting stage." — open; the record places it later.
3. GPD:370-371: the expiry date "joins when the exchange's contract definitions are held" — later: GPD:936-939 (definitions pulled; "146 outright contract months").
4. GPD:413-415: "Working out the calculations is the calculation inventory (old ROOT sections, the SQL step, the other workflow step, dipoles, S fields)." — open; not in GPD 1-943 as a list.
5. GPD:528-529: "Not answered in any session read: the shape of part 2 ... and whether the calculations are worked out first or the foundation is built first." — answered at GPD:531-549.
6. GPD:600: "That list is still owed to him; it belongs with the calculations of part 2, not the foundation." — the list of hard-coded boundaries; the list itself at GPD:665-668 and 817-819. Status open.
7. GPD:610-611 and 624-625 build status: "The build starts on Opus..."; first built piece: "`root/calendar.py`, `root/outside.py` ... (21 tests, all passing on the real files)" — status recorded; no open question.
8. GPD:633-635: "Not made yet: storage (X11) and the storage estimate (X12): reading the EIA's .xls files needs one small library (xlrd), which the spec says is asked for first." — "xlrd (Claude's call, stated to Greg)" at GPD:744-746: "added at the next build stretch unless Greg says no."
9. GPD:640: "A rule to settle when the 13 are pinned onto the rows." — the pinning step states what such rows show (GPD:637-640). Open as written.
10. GPD:695-698: how each definition carried over is "worked out then" — open.
11. GPD:700-704: Greg's question "is full mbo enough or do we need almost all the layers" — answered at GPD:725-731 ("Yes to your question").
12. GPD:740-742: "To raise when the first column is laid out: ... Taken over the whole day, that uses readings from later in the day than the tick it is applied to" — open ("To raise").
13. GPD:776-780: "'Last week's' has two readings ... Nothing is restored without his word." — open, his word.
14. GPD:791-793: "Where it cannot be one pass..., that is put to Greg when the calculation is laid out, not worked around." — open.
15. GPD:800-804: "Which calculation it is has not been confirmed; Greg said 'I think'." — open (S4, S5).
16. GPD:808-810: "We'll wait on the full tape to see if we need it and we'll run the steps on all 4." — the other contract months' tape not bought (GPD:814-815).
17. GPD:845-848: still missing: the street estimate for X12 (needs web.archive.org); "the time each October 2023 positioning report was published"; "a US48 total for the grid data (the file holds 62 balancing authorities and no national row; adding them up ourselves would be a choice and is not made)". — open as written.
18. GPD:873-877: four questions in SPEC-outside.md (whether a row shows every forecast run or the one before open; which day the forecast describes; details of fix 3; a workbook of the point tables). GPD:881-887 "settled as stated calls ... for Greg to correct". Open to Greg's correction.
19. GPD:926-929: `web.archive.org` and `api.eia.gov` not allowed; "Greg can add them by hand" — open (his to do). Conflicts with GPD:866-867 (fetched the same day with an EIA key). Both lines given.
20. GPD:828-829: AWS unavailable; "No further attempt is made until Greg says so." — open.
21. GPD:782-792 and 748-762: combined single pass; merge plan "a proposal until he says yes; no specification is written" (GPD:755) — open.
22. GPD:601-605 vs GPD:691-698: base column kept (claimed) versus correction — both lines given; not chosen.

---

## DISCLOSURE (what my searches returned beyond my part)
- My two Grep calls on GPD searched the whole file (about 11,000 lines), not only lines 1-943. Their output included lines beyond 943 (for example, from GPD lines 1046 to 11429), and some of those lines include snippets about trade day 2023-10-18. I did not read those lines in any sense for inventory, did not copy any piece or question from them, and do not report them. They belong to the other parts (runs 549 to 557) and to run 558. I did not open any stored file or table of trade day 2023-10-18; I read no row, table, count or receipt of it. The only Oct 18 content in my part is what GPD:54, 69, 318, 494, 500, 708, 777 say, which I have copied above.
- The ten-part reads of GPD cover lines 1 to 943 with every line read by the Read tool calls named above.

## Trade days, summary (the four days named in my part and the others)
- 2023-10-02: the record's own counts (GPD:329-331 for the Mon Oct 2 evening stretch 5-6 pm; GPD:576-577 Boston gap; GPD:353-354 counts). Not read by me as data.
- 2023-10-03: counts GPD:353-354 (as written, not labelled in that sentence).
- 2023-10-17: stretch evening counts GPD:331-332; counts GPD:353-354.
- 2023-10-18: named at GPD:54, 69, 318, 494, 500, 708, 777 (the record's own words). No file opened by me.
- Other dates named in my part, not the four trade days: 2021 census Sep to Nov 2021 (GPD:684-685); 55-week gate and D1 ledgers 2025-06-29 to 2026-07-12 and week of 2025-11-02 (GPD:683-685); Sunday start-ups Oct 1 and Oct 15 (GPD:336); Sep 29, Oct 1 to 3 and Oct 16 to 18, 2023 (GPD:932-933, the curve's pull range); NGV23 expired Sep 27, 2023 (GPD:628-629); the 2026-11-16 fetch date (many lines).

Last line read: GPD:943.
