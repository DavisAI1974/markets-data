# Addendum 1 to the architect's options

2026-12-26. Goes with `ARCHITECT_OPTIONS_BIGGER_SWINGS_AND_WHOLE_DAY_RUN.md`. Nothing in that page is withdrawn. New options carry on its letters, so no label is used twice.

**Where this comes from.** Two August pieces made with ChatGPT, before the October tick rebuild: a list of data gaps for "V4", and a chart called "NG Dipole Runway Calculation" (four trade days of 2025). I laid their ideas on 2023-10-02, 10-03, 10-17 and the kept half-hour run `13dd4a06`. Everything here is an OPTION with its reason, nothing is ranked, and all of it is provisional and gross. Cells are always in this order: 10-02 up, 10-02 down, 10-03 up, 10-03 down, 10-17 up, 10-17 down.

**The same caution as before.** I have looked at all three trade days for every reading here. A claim registered from it should say so.

- **Part 1** is for step 6.
- **Part 2** is not step 6, but useful to build in.
- **Part 3** is what the August list asks for that already exists. Do not build it again.
- **Part 4** is what was left out, and why.

---

# Part 1: for step 6

**A8. Lay the earlier lows still unbroken underneath, and how far price stands above the trade day's low so far.** Both are known at the break's own tick, with no count of ticks or seconds in them.

The August list asks for a live "unresolved predecessor" state. Said on the tape, that is every earlier low price has not yet traded under. One line a distinct first break (12,041 in all), against how far price then went on, with the clock taken out:

| Rank lean with how far price went on | 10-02 up | 10-02 down | 10-03 up | 10-03 down | 10-17 up | 10-17 down |
|---|---|---|---|---|---|---|
| Earlier lows still unbroken beneath | +0.014 | -0.132 | -0.156 | -0.069 | -0.075 | -0.156 |
| the most that slid outcomes gave | 0.096 | 0.090 | 0.082 | 0.086 | 0.097 | 0.097 |
| Steps above the day's low so far | +0.013 | -0.130 | -0.192 | -0.068 | -0.116 | -0.159 |
| the most that slid outcomes gave | 0.101 | 0.101 | 0.085 | 0.102 | 0.105 | 0.086 |

*What the data is telling us:* the more unbroken lows beneath, or the higher above the day's low, the less far price went on after the break. That holds in five of six cells. The first reading stands past the slid outcomes in three cells, the second in four.
*Reason to lay it:* apart from the clock, it is the first thing to lean on the breaks. A3's 45 columns did not hold either one.
*What it leaves open:* the two are mostly one reading. With price's place in the day's range taken out as well, the unbroken lows stand past the slid outcomes in two cells. A trade day also has only one low, so this rests on few separate stretches. It is a lead, with no mechanism offered yet.

**B8. Give every waiting start two times: first seen, and known.** A higher low is seen at the dip and known only when price prints above its first rise. A level "still standing" is known only when the event ends. The start's time is the second one, always.
*Reason:* the August list names this as its deepest risk, a confirmation dated back to the first crossing. B2 to B4 and A1 can each make that slip.

**C6. Read "how much is left" in price steps and in trades, beside seconds, before any hold or exit leans on it.**
The August chart says legs with the dipole most against them have the longest runway. On October:
- *In seconds, it repeats.* The dipole 30 seconds into a 3-step leg leans with the seconds left by -0.116, -0.258, -0.149, -0.165, -0.261, -0.228. Two of the six stand past the slid outcomes.
- *With the count of trades in the last 60 seconds taken out, it fades:* +0.045, -0.084, -0.039, +0.002, -0.064, -0.129.
- *In price steps left, there is almost none:* -0.014, -0.063, -0.026, -0.066, -0.100, -0.038.
- *Read when the leg is first known* (its third step), there is no one-way lean in seconds, steps or trades.

*Reason:* a strongly opposing dipole tends to come on a slow tape, and slow legs last longer by the clock. See `FIG3_AUGUST_RUNWAY_ON_OCTOBER.png`: 1,344 legs, none averaged.
*Limits:* "3-tick leg" and "runway" are my reading of the chart's labels, and no program for it turned up by name on the current branch. The 3 steps and 30 seconds are the chart's own and are not offered for use. At 30 seconds only 500 of the 1,344 legs had moved the 3 steps that make them a leg.
*Where it touches the record:* H-03 on the ups leans more by seconds than by ticks on all three trade days. S-08, H-03 and H-07 may be worth reading beside tape speed. The `combine` tables with `tape_speed` are there to start from.

**D7. Every paper trade names the candidate line it came from.** Its `trade_day`, `way` and `candidate_line` go on the start, and on the trade.
*Reason:* the paper record and the research record then join by name. Nothing downstream has to find the moment again and land one print away. It is also what D1's family needs at the paper end.

---

# Part 2: not step 6, but useful to build in

**U1. Split "no reading" into its real kinds, and say the fixed kind once.** This belongs beside R3 and R5 of Question 2.

I sorted all 26,736,898 sayings of the half hour by the words of their own reasons:

| What was said | Sayings | In 100 |
|---|---|---|
| Stay | 5,871,937 | 22.0 |
| Close | 1,291,490 | 4.8 |
| No reading: the piece cannot apply to this trade | 17,429,651 | 65.2 |
| No reading: its condition is not there at this tick | 1,223,460 | 4.6 |
| No reading: a measure, says nothing by design | 460,981 | 1.7 |
| No reading: the data is empty at this tick | 307,837 | 1.2 |
| No reading: not yet | 151,350 | 0.6 |
| No reading: the start's own event has not ended | 192 | under 0.1 |

"Cannot apply" is, for instance, CL01's close asked about a trade of CX05, or a dipole that was not against the trade at its start.
*Reason:* six different things share one word today. "The data was empty" and "this can never apply" should not look alike to a decider or in a count.
*What it saves:* about 65 in 100 of the sayings are settled when the trade opens. Write that saying once, with its reason, and do not ask again. No piece is dropped and no saying is lost. I have not measured how much TIME it saves, because a piece that cannot apply may already answer quickly.
*Shown on this run:* of 32,401 trade-and-piece pairs that say it, all but 3 say it at every tick. The 3 say "the start's own exchange event has not ended" at their first tick, then the fixed answer. So the rule is: settle it once the start's own event has ended.
*Form:* a `kind` field set by the piece, never guessed from its words as I did here.

**U2. One coverage table for each trade day.** One line a family of columns: filled, empty, and why.
*Reason:* a piece that is silent because its column is empty should not be read as a piece with nothing to say. On the candidates, six carried columns are empty on every line of all three trade days: `best_bid_moved_from`, `best_bid_moved_to`, `irregular`, `x10_cities_missing`, `x12_street_estimate_bcf` and `x12_surprise_bcf`. The two `best_ask_moved` columns are empty on 10-02 only. Some of these may be empty by design; the table would say which.
*When it matters most:* before the test day is read, and before any new trade day joins.

**U3. Show the age of every slow figure.** The outside columns already carry `known_from`. Add how long ago that was, at the tick.
*Reason:* a storage figure an hour old and one six days old look the same in a row today. Age is known at the tick and costs one subtraction.

**U4. Carry values forward only, never back.** Where a new table fills a gap, it takes the last known value with its age, or stays empty.
*Reason:* the August list found older tools that fill a gap at the start from later data. The daily files store empties as empty; this keeps the next tables to the same rule.

**U5. An open trade keeps the version it started under.** The decider, its pieces and its plan stay as they were when the trade opened. A change reaches only trades that start after it.
*Reason:* once the loops begin changing plans, a trade held by one version and closed by another belongs to neither record. It also matters for R7, where a trade crosses from one stretch to the next. I looked in `tools/decider`, `tools/ratchet/programs` and the agent program's page and did not find this written. It may stand elsewhere.

**U6. Four words for how a trade's record ends:** closed; open; cut by the end of the stretch; cut by the end of the trade day.
*Reason:* a trade cut short is not a short trade. Every count of length needs to know which it is reading.
*One figure to tie off:* the run's own header says 366 open at the end. My page said 349, which is how many were asked at the last tick. I do not know what the other 17 are.

**U7. Rare kinds stay as cases.** Where a kind has few examples, keep each one whole, with its picture, and state no general rule from the group.
*Reason:* it is the August list's rule for its deepest chains, and it is how Greg reads this research. The furthest-going breaks are the first place it applies.

**U8. When research from other trade days comes in, name its series first.** Contract, how the contract was chosen, and the dates.
*Reason:* the August list warns that NG.v.0 and NG.n.0 can be different series that look alike. The three trade days here are safe: every row says NG.v.0, contract number 150611, with NGX3 in front. The chart's four 2025 days say nothing about theirs, so its figures should not be set beside October's.

---

# Part 3: already there, do not build again

| The August list asks for | Where it already is |
|---|---|
| A known-at time on what a decider is handed | `known_at_ns` on every packet line; the guard against knowing ahead |
| When each column is known | the `known` words in each table's receipt; the `afterwards/` folder |
| Contract and publisher identity | on every row; `databento_instrument_id` in the run's header |
| Fingerprints of the source files | `RECEIPT.json` of each trade day |
| A signal tied to the exact row it read | `row_named` and `row_fingerprint` in `signals.jsonl` |
| Order-by-order book coverage | the October daily files are built from the full order messages |
| Empty kept apart from zero | stored as empty, never 0. I checked the 2,615 bail 2 closes on new-price lows where the dipole stood "at zero or empty": all are true zeros |

# Part 4: left out, and why

- **A state once a second.** The tape here is read at every tick, which is finer.
- **Model heads, channel encoders, gating and fusion, probability movies.** They belong to the August model build. Nothing here waits on them.
- **The D3 to D5 chain counts and "get more weeks".** They speak of the older 55-week set, not these trade days.
- **A detector's own exhaustion intensity.** The standing rule already keeps the two stored lines under their own names.
- **Gap ratios between lows** (this gap over the last one, and the same for steps). I tried them, and on how far price went on after the break they leaned different ways in different cells, inside what slid outcomes gave. They are in the tables, not dropped.

---

**With this page:** `FIG3_AUGUST_RUNWAY_ON_OCTOBER.png` and `addendum_1_measurements.zip`, which holds the tables behind every count here and the programs that made them.
