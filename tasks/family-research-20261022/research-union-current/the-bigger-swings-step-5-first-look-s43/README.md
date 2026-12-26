# The bigger swings, step 5: the main session's first look and its scripts (forty-third session, 2026-12-26)

Scratch scripts of the main session, kept so the look is not made again. THEY ARE NOT CHECKED PROGRAMS: their counts were not made a second way and no reviewer read them
(entry N-21 (g) of `ALL_RESEARCH_IN_ONE_PLACE.md` holds). The results are in that file, entry BS-05 and section E of the full count tables; nothing here is read for a result.

- `stood_and_came.py`, `three_options.py`, `the_dip.py`: read the tables `afterwards/swing-bails/research-swing-bails-<trade day>.parquet` of the three research trade days
  (on the machine that made them: `/home/user/out/main-s43/bails/<trade day>/`; change the path to read them from the daily files). Each trade day, kind and way its own; plain counts.
  Their outputs are beside them (`.txt`, `.json`). Each ran in about 1 s and under 300 MB.
- `entry_figures.py`: lays the receipts' counts and the looks' counts in the entry's order (`entry_figures.txt`).
- `enter_bs05.py`: wrote entry BS-05, N-22 and section E from those outputs (run once; it refuses a second run).
- `place.sh`: placed the tables on the three `root-rows-<trade day>` branches (run once).
