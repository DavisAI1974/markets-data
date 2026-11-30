# Reviewer run 465 (Opus): tickets 48 and 50, the one read of the research programs, then of what the two builders push

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 465 (Opus): tickets 48 and 50, read R1 (research_split / research_changes / research_together)

Working copy /home/user/wt/r465 at df89b8d. The table is markets-data c373dcb:research-steps-20231002.parquet, the half hour only (248 lines). I took the hold-lift message and will write "the daily files" from here on.

**What was checked**
- The three programs and their check files, against the rules and the kept page RESEARCH_SPLIT_20231002_1830_1900.md.
- The check files: 13 passed (6.7 s).
- Three put-backs, with `git checkout -- .` after each. The tree is clean.
- Whether research_read and research_changes put the 248 lines in the same order. They do.
- Per cell: the moves, and how many readings the half-of-lines cap drops.

**What was observed**
1. The guard (results slid in time) has no check at all.
   - Put-back 1: research_split.py:140-141 changed to count against the real labels instead of the slid ones. All 13 checks still pass.
   - Put-back 2: research_together.py:289 `np.roll(labels, s)` changed to `labels`. All 3 checks still pass.
   - The checks (test_research_split.py:83-87, test_research_together.py:213-217, test_research_changes.py:182) only count the slides and look at their keys.
2. What the guard can and cannot show.
   - It can show: how many columns part a labelling with the same count of each result and the same run order, on the same lines.
   - It cannot show that the real labels are like the slid ones. Every real move has exactly one ended line (its last step), and its earlier steps went on. A slide breaks that.
   - So a reading that stays fixed within every move can never part the real results in a cell where some move holds both results. Under a slide it can.
   - Measured moves holding both results: 13 of 48 moves (best ask down), 16/49 (ask up), 6/18 (bid down), 9/19 (bid up), 4/10 (trade leg down), 4/11 (trade leg up).
   - Readings fixed within every move but differing across moves: 22, 3, 1, 0, 4, 3 in the same order.
   - Page point 4 ("the real results are harder to part than the slid ones, and that is the lead") is at least partly built in by this.
   - The slides are n-1 shifts of one sequence, not independent draws. research_changes.py:130 and research_together.py:288 do not flag a slide equal to the real labels; research_split.py:139 does.
3. "Nothing ranked": research_together.py:256 takes, at each turn, the column that leaves the fewest lines on the wrong side. That is choosing by score. Only the columns taken are named, not the runners-up at each turn. The page says plainly that this is no rule.
4. A data layer is dropped. research_split.py:146 and research_together.py:282 leave out any reading with more distinct values than half the group's lines. Only a count is written, not the names.
   - Dropped readings per cell: 1, 0, 0, 1, 10 (trade leg down), 9 (trade leg up).
   - The page says "every pair of the columns that say something"; it does not mention the cap.
5. Things known afterwards: the only guard is the name prefix (research_split.py:80, research_changes.py:83).
   - Put-back 3 (the skip at research_split.py:80 removed) was caught by test_research_split.py:58.
   - research_changes and research_together have no such check.

**Beyond the ticket**
research_split.py:227-229 works out "columns laid on each group" as a whole-number average over groups. It comes out exact, because every group has the same column list.

**Open after this read**
For the builder:
- A check that breaks when the slides use the real labels: research_split.py:140-141, research_together.py:289, research_changes.py:131.
- Flag the slide equal to the real labels: research_changes.py:130, research_together.py:288.
- Name each column dropped by the half cap: research_split.py:146, research_together.py:282.
- A check that no `after.` column is read, for research_changes.py:83.

For the main session (what code cannot hold):
- Whether the guard in its present form, which breaks the one-ended-line-per-move structure, is the right comparison. Page point 4 and the together table both rest on it.
- Whether the in-play columns without the `after.` prefix are all known at the tick. Examples: `rows.x13_curve_settled_next`, `rows.x11_storage_week_ending`, `rows.x09_hour_N_gfs_minus_nam_f`. Their timing is not in the code.

**Limits** (run-0465.json): 11 tool calls of 60. 0 graph writes, 0 sub-agents.
**Tool calls by name:** Read 3, Bash 8.
**Files:** a scratch copy of the table is at /tmp/claude-0/-home-user/3ce861fd-1c18-51cb-8a2d-0185676d5840/scratchpad/r465/steps.parquet. The working copy is kept for R2 and R3.
