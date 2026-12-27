"""Enters Greg's words of 2026-12-27 on entry N-28 (the fiftieth session) into the decisions file, joins them to entry N-28 of the one research
file, and writes the ledger's line. Run once from research-union-current."""
from pathlib import Path
D = Path("root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"); A = Path("ALL_RESEARCH_IN_ONE_PLACE.md"); L = Path("WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md")
dec = ('- HIS WORDS ON ENTRY N-28, THE TALK (2026-12-27 UTC, fiftieth session), three messages in their order. (1) After the audit of the two scouts was put to him: '
 '"Get the complete history though. Get him back out to complete what he missed". (2) "We have to pare down what is actually needed first and not just dump a lot of unnecessary calcs on him. '
 'Do we know exactly what we need for all of our stack pieces?" (3) "Correct a real time version of root that only does necessary calcs and not the full list that he did before. This would be a new '
 'list that starts from scratch. And let\'s test root on 1 of the 4 days that we already have calc so we can test against it. Just make the old calcs blind to him." '
 'TAKEN AS, his to correct: (a) WHO MAKES THE CALCULATIONS IN REAL TIME: A REAL-TIME VERSION OF ROOT (the record\'s second version of ROOT, beside ROOT, never in its place). '
 '(b) WHAT IT MAKES: ONLY THE CALCULATIONS THE STACK PIECES NEED, NOT THE FULL LIST ROOT MADE BEFORE. THE LIST STARTS FROM SCRATCH: it is built upward from what the pieces read, a calculation '
 'is on it only because a piece reads it or something a piece reads stands on it; nothing is carried over because ROOT or the research made it before. '
 '(c) THE TEST: the real-time ROOT is run on ONE trade day whose calculations are already made, and what it makes is held against them. THE OLD CALCULATIONS ARE BLIND TO IT: while it runs it '
 'reads the tape as it comes (the feed\'s rows) and nothing made afterwards (nothing under `afterwards/`, not the three placed layers, not the swing tables, not the fitting\'s two tables); '
 'they are opened only after it has ended, to compare. THE TRADE DAY: his words are "1 of the 4 days"; trade day 2023-10-18 stays unseen until he says and the placed layers exist for the '
 'three research trade days only, so it is one of the three; PROPOSED 2023-10-02 (the first paper run\'s trade day, whose 7,343 trades of the 86 stacks the stack trader can be asked to give '
 'again from what the real-time ROOT makes), his to change. (d) THE COMPLETE HISTORY: the scout goes out again for what run 1074 left unread, from uncut text. '
 'WHAT WAS ANSWERED TO HIS QUESTION OF (2), then and there: at the level of what the stacks read, yes, exactly: 42 pieces read 37 columns (20 of `stack-lines`, 11 of `stack-calls`, 4 of '
 '`stack-closes`, the rows\' two best quotes): the table `research-union-current/the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md`; below that level (which statements of the '
 'fitting, the join table and the swing programs those columns stand on, and which of them read later than their own row) NOT YET: that trace is the first part of the new list. '
 'THE ORDER OF THE WORK TAKEN FROM HIS WORDS: (i) the new list from scratch: the trace down to the tape (scout runs 1077 to 1080 on `fitting_counts.py`, `swing_fitting.py` in two halves and '
 '`swing_trades.py`; then the programs under them that the trace shows are needed, and no others); (ii) the complete history (scouts on the uncut text); (iii) the plan of the real-time ROOT, '
 'read by the reviewer before any builder starts (it touches ROOT, the tape and what is known at a tick); (iv) the build; (v) the test, old calculations blind, under a go file that holds his '
 'words, the number of trades it makes a line for said before it. NOT TAKEN AS: a go for a paper run that asks a decider or lays orders; a word on trade day 2023-10-18, on 2023-10-16, on '
 'bringing in more trade days, or on the points put to him earlier and not answered (the decider, the crossing assumption, D9, D10, F17, F18).\n')
t = D.read_text(); assert t.endswith("\n") and "HIS WORDS ON ENTRY N-28, THE TALK" not in t; D.write_text(t + dec)
a = A.read_text()
mark = "JOINED 2026-12-27 UTC, FIFTIETH SESSION, BEFORE THE TALK"
i = a.index(mark); j = a.index("\n", i)
join = ('\n  JOINED 2026-12-27 UTC, FIFTIETH SESSION, HIS WORDS IN THE TALK (ANSWERED IN PART; nothing built yet): "Correct a real time version of root that only does necessary calcs and not the full '
 'list that he did before. This would be a new list that starts from scratch. And let\'s test root on 1 of the 4 days that we already have calc so we can test against it. Just make the old calcs '
 'blind to him." and before it "We have to pare down what is actually needed first and not just dump a lot of unnecessary calcs on him." WHO: a real-time version of ROOT. WHAT: only what the stack '
 'pieces need, a list made from scratch from what the pieces read. THE TEST: on one already-calculated trade day (2023-10-02 proposed; never 2023-10-18), the old calculations closed to it while it '
 'runs and opened only after, to compare. WHAT THE PIECES READ, exactly, at the level of the layers (42 pieces, 37 columns): `the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md`. '
 'STILL OPEN UNDER THIS ENTRY: the trace of those columns down to the tape; the plan; the build; the test. The record of his words and how they were taken: the decisions file, '
 '"## Fiftieth session", "HIS WORDS ON ENTRY N-28, THE TALK".')
assert "HIS WORDS IN THE TALK (ANSWERED IN PART" not in a; A.write_text(a[:j] + join + a[j:])
led = ('- **FIFTIETH SESSION: HE HAS SPOKEN ON N-28; WHAT THE 42 PIECES READ IS WRITTEN ONCE; THE TRACE BELOW IT IS STARTED (2026-12-27 UTC).** His words and how they were taken: the decisions file, '
 '"HIS WORDS ON ENTRY N-28, THE TALK" (a real-time version of ROOT; only the necessary calculations; a new list from scratch; a test on one already-calculated trade day with the old calculations '
 'blind to it; the complete history). MADE ONCE, not made again unless `stack-pieces.json` or the three programs change: `the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md` '
 '(by `scratch-kept-s50-20261227/main-session/write_new_list_and_wave1.py` from the first paper run\'s `run-1/stack-pieces.json`; its section "One level down" is the main session\'s reading of '
 '`root/stack_layers.py` whole and `root/fitting_walk.py` lines 60 to 344 and 566 to 700 at Markets `697d49e`): 42 pieces, 37 columns; ten of the 317 members; five of the ten ways out; four of '
 'the five standings; two of the count\'s 51 forms; the five `at_the_origin__<x>` columns the pieces read are always empty by the program\'s own refusal. STARTED: scout runs 1077 '
 '(`fitting_counts.py` whole), 1078 and 1079 (`swing_fitting.py`, lines 1 to 620 and 580 to 1173) and 1080 (`swing_trades.py` whole), each on a byte copy under `/home/user/out/s50/programs/root/` '
 '(no Read under `/home/user/Markets`), plans and briefs in `paper-trading-20261123/run-plans/` and `briefs-s50-20261227/`, written before the runs. NOT YET DONE: the trace\'s lower programs; '
 'the complete history; the plan of the real-time ROOT; nothing built; no run made. THE NEXT FREE RUN NUMBER IS 1081.\n')
l = L.read_text(); assert l.endswith("\n"); L.write_text(l + led)
print("entered")
