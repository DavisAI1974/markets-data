# What stands behind the architect's options (2026-12-26)

Read from Markets `e35bca1`, markets-data `bdd3eac`, the daily files of 2023-10-02 (`403cea2`), 2023-10-03 (`13545e0`), 2023-10-17 (`ccea3b7`) and the kept run `13dd4a06`. Provisional and gross. Everything here is known afterwards: nothing in it is handed to a decider.

tables/
- every_low.csv: one line for each of the 30,290 "a new price" candidates: how far price went before the low broke, by the print and by the quote on the trade's side (0 where it never rose), the lines on its break, and whether its level still stood when the entry's own exchange event ended.
- standing.csv: the A1 table.
- starts.csv: the four starts, print to print. ref<k> is the sum over starts of room / (room + k).
- starts_at_the_quote_after_the_event.csv: the same starts from the first settled quote after the start's event; the bail is that quote under the level at the end of an event. Starts whose quote already stood under the level are not in its counts (columns `starts` and `quote_at_or_above_the_bail_level`).
- starts_at_the_quote_STALE_ROW_not_used.csv: the first quote reading, kept and not used (see programs).
- breaks_asis.csv, breaks_clockout.csv: rank lean of each column at the break's tick with how far price went on, each cell its own; the second with the time of day taken out.
- candidate_columns_leans.txt: the same for step 3's columns, the late ones and the clock out. "Slid" is 200 turns of the outcomes along the day.
- pieces_changes_and_sharing.csv: for each of the 58 pieces, changes of the word, changes of the full saying, and different sayings summed over ticks.
- round.log, twice.log: the rebuild of the hold journal, and the two journals compared.

programs/ hold my working paths (/home/claude/...): change them before running. round.py enc, then round.py dec, is the lossless check. starts_quote.py is the first quote reading, kept because it leaned the wrong way: it used the quote of the trade's own row, which stands before that trade took from the book.
