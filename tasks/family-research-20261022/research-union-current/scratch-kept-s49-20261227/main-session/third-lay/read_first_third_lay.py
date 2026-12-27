"""Makes the READ-FIRST.txt to place with the third lay: the placed text with the third lay's files named and how they are read (argv: the placed text, the new text)."""
import sys
s = open(sys.argv[1], encoding="utf-8").read()
a = "      two claims registered before its sums were seen are W-4 and W-5 of the ninth note, read in ALL_RESEARCH_IN_ONE_PLACE.md (N-27).\n"
assert s.count(a) == 1 and "third-lay" not in s
add = a + """
  research-fitting-walk-stacks-third-lay-<trade day>.parquet, research-fitting-walk-trades-third-lay-<trade day>-partNN.parquet,
  FITTING-WALK-third-lay-<trade day>.json                            THE THIRD LAY (walked 2026-12-27 UTC, forty-ninth session):
      the same three kinds of file for 17,817 stacks SAID IN WORDS BEFORE THEY WERE WALKED (the page's tenth note) and the 408 that
      stand beside them. Greg's words for it: "Getting the positive numbers better and getting the negative numbers to at least
      break even. We are just missing pieces". What they are: (G1) on the three shapes of the architect's, held and under his
      bails, with his form of the count, with the count on our low (`fall_into_the_low_at_0_8` of line60, kept) and with
      `the_mean_of_the_four_at_0_7` (kept): the next flip against the trade joined to the way out, big by each of the five
      standings at 0.7, 0.8 and 0.9 on each line; (G2) our starts added to his flips of line60, with and without his big push;
      (G3) on nineteen bases (five that stood above zero in both readings on all three trade days; fourteen under our ways out
      x1, x2, x3p and under his next big flip against, with his count and with the count on our low): ONE MORE LAYER, each alone:
      every member a layer can read at the origin, every named reading of the last flip, "it ended a big push" at every standing
      and tenth, his other layers, and the rule `prove`; (G4) the five kinds under x3p with eight layers, with and without
      `prove`. Walked by the same program from its file of stacks (markets-data
      tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/third-lay/third-lay-stacks.json).
      EVERYTHING BELOW HOLDS FOR IT AS FOR THE FIRST LAYS, and one thing more: ITS STACKS WERE CHOSEN AFTER THE FIRST AND THE
      SECOND LAYS' SUMS HAD BEEN SEEN, and G3 is a SEARCH: about 900 single layers on each base. A stack of it that stands far from
      its base or from zero HAS BEEN FITTED, among 17,817 walked on each trade day; the three claims registered before its sums
      were seen are W-6, W-7 and W-8 of the tenth note, read in ALL_RESEARCH_IN_ONE_PLACE.md (N-27).
"""
s = s.replace(a, add)
open(sys.argv[2], "w", encoding="utf-8").write(s)
print("lines", s.count("\n"))
