# What the record says, by date, on who makes the calculations in real time (fiftieth session, 2026-12-27 UTC)

For entry N-28 of `ALL_RESEARCH_IN_ONE_PLACE.md`. This page is the main session's reading. The words themselves, every one of
them uncut and with its file and line, are in
`THE_COMPLETE_HISTORY_OF_WHO_MAKES_THE_CALCULATIONS_IN_REAL_TIME_20261227.md` beside this page (785 windows that speak of it,
of 1,657 placed; made by scout runs 1084 to 1089 after Greg's "Get the complete history though. Get him back out to complete
what he missed"; audited by performance auditor run 1094, whose report is
`paper-trading-20261123/audits-20261124/AUDIT_RUN_1094.md`). Nothing here is ranked. A later line does not stand over an
earlier one; each is given with its date as a fact.

## By date

**2026-11-16** (`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md` lines 401 to 461; the handoff of that date; the ROOT
specification).
- Greg: "I think we should figure out all of the calcs we're wanting to do including sql step and the other new workflow step
  and any dipole and anything else, and have those all done in root. Thoughts? That way the other steps are just analysis,
  pattern matching and logic."
- Greg, raising it himself: "After I thought about it, he's going to have to do the calcs too because that's what his real time
  environment will be like unless we have some other piece of calcs instead of him rt."
- The answer given to him then: ROOT is that other piece. It is built to run the same way on a live feed, and a language model
  cannot keep an exact order book at the speed of the ticks.
- Greg: "... You had it right but I switched it up. He's going to have to learn in the classroom and then apply that in rt."
- Greg: "So root will do this part in the build and then play a similar but slightly different role in rt."
- The record of that date: "In real time it would do the same calculations as each tick arrives, with only what has arrived so
  far. The real-time role is designed for, not built now." The handoff: "What calculates when Frankie works in real time is not
  settled and is not needed for the historical build."; "calculated in ROOT; Frankie learns and recognizes, he does not
  calculate".

**2026-11-23** (the decisions file, lines 5747 to 5766; the wish list's item 9).
- Greg: "We talked about making root also do the live calcs along with the historical calcs".
- Greg: "We can make a second version of root that allows different data. We are in control of that".
- Greg: "Correct, 2nd ver and not replacement of root".
- The wish list: "9. A SECOND VERSION OF ROOT does the live calculations. It sits beside ROOT, never replaces it, and uses
  ROOT's own calculation code so live and historical numbers come from the same math. DECIDED". A draft of it was built in the
  platform (`paper_platform/inputs.py`: the two lines, the quote runs and the legs, made message by message). "Live operation
  is unproven."

**2026-11-24** (lines 7027 to 7038).
- Greg: "Bit it's not just building the old stuff, there's supposed to have been code that should have been reading and building
  the graphs pretty much in real time and applying to the strategies. Also is root running its part in real.time?"
- The answer given then: yes, for what the rules read (the quote runs, the legs, the book, the two lines at every message).

**2026-11-29** (lines 9379 to 9397).
- Greg: "the calcs should be exposed 1 tick at a time as the time moves for our 30 minute test. We will pretend that they are
  being calculated in real time."
- On record from that test (trade day 2023-10-02, 9,230 ticks; `paper-trading-20261123/trials-20261129/`): the platform's draft
  made the two lines message by message and they were held against the stored columns: 18,460 values compared, none differing.

**2026-11-30** (lines 10716 to 10724).
- Greg: "We can't see it before its timestamp but just because we foind it later, we can use it in real time. The calculations
  will be something that we have to do in real time when we get to that point".
- Decided that day: each finding becomes a calculation made at the tick when the work goes live.

**2026-12-26** (line 11715). His question whether the builders should construct stacks in real time. Not decided.

**2026-12-27, forty-ninth session** (entry N-28). Greg: "Keep this on a to do later list, we're going to have to figure out what
calcs need to be done in real time that we are going to need to know. We talked a month ago about having Root from our frankie
stuff take over that job but we'll need to get that figured out before we do a paper trade day that we haven't done the calcs
for yet. We'll talk about it after this feed runs".

**2026-12-27, fiftieth session.** Greg, three messages in order: "Get the complete history though. Get him back out to complete
what he missed"; "We have to pare down what is actually needed first and not just dump a lot of unnecessary calcs on him. Do we
know exactly what we need for all of our stack pieces?"; "Correct a real time version of root that only does necessary calcs
and not the full list that he did before. This would be a new list that starts from scratch. And let's test root on 1 of the 4
days that we already have calc so we can test against it. Just make the old calcs blind to him."

## What "about a month ago" fits

Two talks: 2026-11-16 (ROOT is "that other piece": it calculates, the agent learns and recognizes) and 2026-11-23 (the second
version of ROOT, beside ROOT, for the live calculations).

## What the files do not hold

- No ChatGPT conversation. Greg said of the talk "It might have been a chatgpt conversation, don't know": nothing of one is in
  the three repositories.
- No statement that Frankie or any agent makes the calculations in real time. The one time it was raised (2026-11-16) it was
  his own thought and he set it down the same day.
- No list, before this session, of which calculations are made in real time.
- The Kalshi-era lines that say "real time" (the session handoffs S84 to S93) are about tracking a market as it moves and
  collecting data, not about who calculates.

## The windows the auditor named for the main session, read again from their source lines

Auditor run 1094 read again every fifteenth window the scouts called "not about it" and named these. Each was read by the main
session; none says who or what makes a calculation in real time, so the history page is left as it is.
- W0004 (`ACTION_PLAN_20261116.md` line 29): what ROOT did in the build ("throws data away before anyone looks at it"). Not
  real time.
- W0187 (a reading of Greg's rule of 2026-11-30): the guard against knowing ahead applies to "a real-time run, a test, a paper
  run, what a decider is handed". Where the guard holds, not who calculates.
- W0195: his words on hourly temperatures ("The temp changes are what drive market price in rt markets!!"). About the market,
  not about who calculates.
- W1106, W1107, W1108: whether a row shows every forecast run as it arrives. An outside input's question.
- W1142: what ROOT's gate passes and what the tape reader reads. Not real time.

## What the audit of the six history scouts says of the page

Every one of the 1,657 windows was placed once (none in both lists, none in neither); a tenth of the quoted words were held
against the windows and all held; all six scouts were inside their limits and read only. Two things for later work: the
extract passed over files named for a closed trade day but not lines that name one inside other files (twenty-one windows are
receipt lines of the graph naming files of trade days 2023-10-18 or 2023-10-16: names, sizes, counts and hashes, no price and
no row), and one scout gave eight line numbers that are not the window head's (the file names agree; the history page takes
every file and line from the window's head, not from the scout).
