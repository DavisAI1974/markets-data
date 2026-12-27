"""Makes the READ-FIRST.txt to place with the second lay: the placed text with the second lay's files named and how they are read (argv: the placed text, the new text)."""
import sys
s = open(sys.argv[1], encoding="utf-8").read()
a = "      and why (`not_walked`), the lines counted apart, the members a layer may read with when each is known.\n"
assert s.count(a) == 1 and "second-lay" not in s
add = a + """
  research-fitting-walk-stacks-second-lay-<trade day>.parquet, research-fitting-walk-trades-second-lay-<trade day>-partNN.parquet,
  FITTING-WALK-second-lay-<trade day>.json                           THE SECOND LAY (walked 2026-12-27 UTC, forty-eighth session):
      the same three kinds of file for 5,814 stacks SAID IN WORDS BEFORE THEY WERE WALKED (the page's ninth note) and the 50 that
      stand beside them. What they are: the count alone, held, on the 20-second line, in each of its 51 forms and both readings of
      its side (102); and, on three shapes of the architect's (his flip stack; his higher-low stack; the five kinds together), the
      count in each of its 204 forms under each of: held to its turning; the first of his bail and the turning; the same with his
      next big flip against the trade; the first of one of six of our ways out that wait for the lines (x1, x2, x3p, x3q, j1, j2)
      and the turning. Walked by the same program from its file of stacks (markets-data
      tasks/family-research-20261022/research-union-current/scratch-kept-s48-20261226/main-session/second-lay/second-lay-stacks.json);
      a later lay on the program as it stands owes no check of its own. EVERYTHING BELOW HOLDS FOR IT AS FOR THE FIRST LAYS, and one
      thing more: ITS STACKS WERE CHOSEN AFTER THE FIRST LAYS' SUMS HAD BEEN SEEN (which holes of the architect's stacks to fill, and
      with which pieces of ours). A stack of it that stands far from zero HAS BEEN FITTED, among 5,814 walked on each trade day; the
      two claims registered before its sums were seen are W-4 and W-5 of the ninth note, read in ALL_RESEARCH_IN_ONE_PLACE.md (N-27).
"""
s = s.replace(a, add)
open(sys.argv[2], "w", encoding="utf-8").write(s)
print("lines", s.count("\n"))
