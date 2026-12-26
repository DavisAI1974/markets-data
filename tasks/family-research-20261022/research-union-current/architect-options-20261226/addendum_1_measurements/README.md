# What stands behind addendum 1 (2026-12-26)

Read from markets-data `bdd3eac`, the daily files of 2023-10-02, 2023-10-03 and 2023-10-17, and the kept run `13dd4a06`. Provisional and gross. Known afterwards: nothing here is handed to a decider.

tables/
- runway_legs.csv: all 2,158 3-step print legs, one line each; `alive_30` marks the 1,344 still alive 30 seconds in. `dip30` and `dipC` are the stored 60-second dipole turned to the leg's way, at +30 s and at the leg's third step. A minus is against the leg.
- runway_leans.txt: the leans of C6, and the seconds and steps left by fifths of the dipole for each day and way, as the August chart cut them.
- breaks_unbroken_lows.csv: 12,041 distinct first breaks, read at the break's own print (A8). active2_leans.txt: its leans.
- lows_still_unbroken.csv: the same idea read at each of the 30,290 new-price lows, with the gap ratios. active_leans.txt: its leans. Lines, not distinct breaks.
- no_reading_kinds.csv, no_reading_kinds.txt: every saying of the half hour by kind and reason (U1), and the check that "cannot apply" does not change.

programs/ hold my working paths (/home/claude/...): change them before running. active.py needs every_low.csv from the first page's zip. no_reading_kinds.py needs what journal.py writes. "Slid" is 200 turns of the outcomes along the day (100 in active.py).
