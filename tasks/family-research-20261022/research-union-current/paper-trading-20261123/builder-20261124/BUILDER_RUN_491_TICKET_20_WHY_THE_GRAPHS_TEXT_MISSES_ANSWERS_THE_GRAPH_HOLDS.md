# Builder run 491 (Sonnet): ticket 20, the text built from the graph holds everything reached, whole, in parts

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Builder run 491 (Sonnet): ticket 20, why the graph's text misses answers the graph holds

Graph for every figure: markets-data 0e4f0009 (6,346 claim lines, 6,328 claims). The main session wrote a larger graph (9,650 claims, fa540c53) while I worked, so I read the 0e4f0009 graph out of git into /home/user/tmp491/g0e4 for the ten rebuilt texts.

## Diagnosis, one line per question (claim id, what became of it, why)
- 11: c:d19920a667cb (checklist:158, Greg, "the agents decide") was reached and CUT under the budget. The task matched no named thing, so about 490 claims that hold at least half its words were all reached. Within a section they were ordered by date only, so newer decisions that hold one of the words stood before it. c:047406ecc091 ("left for Greg to say") fits in OPEN, so only it appeared.
- 14: c:119d275b9a6c (AN:105, "Owed first by the next session...") was NOT REACHED. The task names one thing ("work"), which reaches 1 claim. The by-words fill ordered rules first, then newest, and stopped at 76 lines, so the claim was at rank 150.
- 4: c:3d6ed9d5da9a, c:e5c146e5029d, c:6b3986178a7d, c:108852a277fa and c:06326e4d35e9 ("not chosen", "never run") were NOT REACHED. They sat at by-words ranks 200 to 380 for the same reason. c:68b14c4d078d was in the text.
- 6: c:3ffeaf6c760e and c:f779dd4908c8 (whole history) were NOT REACHED, at ranks 78 and 105 against 75 lines shown. They were not in the Q6 text, so scout 487's Q6 answer drew on the Q16 text. 
- 16: c:364ae217ee2a (721 read as 702), c:dd038c7d82da and c:2721c739f4a6 were NOT REACHED, and rank 283 to 332 in the by-words fill. c:3ffeaf6c760e was in the text.
- 12, 13, 10, 9, 2: every answer claim was in the text (12: c:24551d80e360 and c:710ebbda91e4; 13: c:71148bc89c6b; 10: c:931e6c72c604; 9: c:989d1139f7b9; 2: c:cab8f4addb11). What reads "in part" is a record of the first test, c:8f693d258a46, c:4885b9a043c9 and c:ddcca93293cb (ROOT 7121-7123), that says "the text does not include...". It was shown as a state line and it contradicts the text. Code cannot mend this without special-casing words, so I left it.

## Mend, by rule
With a task, a claim that holds more of the task's words (whole words, the commonest left out) stands before one that holds fewer, in the sections and in the by-words fill. Date and kind order only claims that hold as many. No question word or id is in the code.
- tools/kgraph/context.py: +8 lines.
- tests/agent_program/test_stage5a_context.py: two new checks on the graph at 0e4f0009, read by `git archive` into the check's own scratch folder.
- Failing first on the old code: 2 failed, 4:00 min.
- Clean on the new code: 2 passed, 2:56 min. `-k "a_task_brings"` also passed.
- I ran no other check and no whole file.
- Commit 1938856, merged with the branch tip as b75b43c, pushed to ccr-e06e2ba0-esr681.

## Texts again, tip b75b43c, /home/user/out/item20b/question-N.txt (the cut lists sit beside them as cut-N.json)
- 11: the answer stands, first line of WHAT GREG DECIDED. The old open question is still shown unmarked.
- 14: c:119d275b9a6c now stands. The page's group table claims do not: c:71cc965aa37f, c:b20ed979eb12 and c:40ed35265731 are still out.
- 4: all five missing claims now stand.
- 6: c:3ffeaf6c760e and c:f779dd4908c8 now stand.
- 2: three decisions of Greg's (c:0e3c9952b278, c:a845336bb46f, c:cab8f4addb11) now stand. c:981e703f6de2 fell out.
- 12, 13, 10, 9: answers still stand, unchanged.
- 16: REGRESSION. c:3f9d5efaeef4 and c:f0cf00d339b9 (the two rules on no graph command from a shallow copy) fell out. c:3ffeaf6c760e stays, but the 721/702 claims are still out. Open: it needs a weighting where a rare word such as "shallow" outweighs several common ones. I did not test one, and it must not break Q14.

## Not mendable in code
- Pairs with no SUPERSEDES link (grep of SUPERSEDES.jsonl found none for these). New claim c:d19920a667cb stands over old claims c:047406ecc091, c:da53cd2389d9, c:d303956044c6 and c:ed7b8025b6e8, which say "left for Greg to say". It probably also stands over c:5d325d03d1ad, c:2752b6aa6bbe and c:9a015ebf25ed ("the 32 written rules decide").
- Answers held by no claim: the page's group table for Q14 (c:b20ed979eb12, c:e8e8126182bd and c:2284082a0f1d share no word with the question, and "pieces" does not match "piece"); the 721/702 line of 44.md for Q16 needs the wording reached.
- The Frankie half stays held.

## Counts
Frankie half untouched, no model called, nothing written into markets-data or the real graph. Tool calls, counted by me from memory so approximate: Read 4, Bash about 83, Edit/Write/Grep/Glob 0, total about 87 of 110. The worktree /home/user/wt/b491 is kept; scratch is /home/user/tmp491.

## Hand-back 2 of 2

Builder run 491, held on Greg's "no ranking". Nothing more is pushed.

PUSHED: 1938856 (the word-count order in sections and by-words fill, with two checks), on ccr-e06e2ba0-esr681 via merge b75b43c. That commit is itself an order, so it is yours to withdraw or keep.

UNCOMMITTED in /home/user/wt/b491 (not pushed, not run to a pass): tools/kgraph/context.py (bucket weights, id order, no dates in sorts, called-last in the fill) and tests/agent_program/test_stage5a_context.py (new checks on cb9e8e22). My failing-first run was killed unfinished. Scratch /home/user/tmp491 is kept; /home/user/out/item20b holds the older texts.

ORDERS, PICKS AND CUTS in context.py as of 1938856:
- :201 called_last = sorted(over | parked).
- :240-242 by-words fill: date desc, rules first, word count.
- :264-272 fold head: date desc, then standing. The newest becomes the head of a fold.
- :383-393 section order: date, restated count for rules, Greg's rules, word count, hop, Greg's decisions first, standing last.
- :464-481 section shares: each section's quota of the budget, taken in order.
- :516-519 trim: the longest section loses its last line.
- :558 fill from the cut: the first 60 of each section, in order.
- :540-551 fill by words: skips a claim that does not fit.
- :496-502 the "earlier" mark on the older of two lines naming the same thing (a time-based mark, not a sort).
- :215 not_reached; :300 title "newest first" in SECTIONS and SECTION_SHARES.
