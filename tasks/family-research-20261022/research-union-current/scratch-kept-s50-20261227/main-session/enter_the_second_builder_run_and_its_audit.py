"""Fiftieth session, 2026-12-27 UTC, after builder run 1099 and auditor run 1100 were kept: auditor run 1100's line; the second
builder run entered under N-28; the correction auditor run 1100 asked for on what his words are taken as (the decisions file,
N-28, the plan's foot); the ledger; the head. Run once from research-union-current."""
import json, subprocess, sys
from pathlib import Path
RU = Path(".")
B = "`paper-trading-20261123/builder-20261124/BUILDER_RUN_1099_THE_REAL_TIME_ROOT_SLICES_3_AND_4_THE_CALLS_STANDINGS_COUNTS_THE_BOOK_AND_THE_TEN_MEMBERS.md`"
A = "`paper-trading-20261123/audits-20261124/AUDIT_RUN_1100.md`"

fields = {
 "agent_id": "ad4869dd5b61fa2d0", "agent_type": "frankie-performance-auditor",
 "stage": "the fiftieth session's audit of the second builder run of the real-time ROOT",
 "role": "frankie-performance-auditor",
 "task": "builder run 1099 (the real-time ROOT, slices 3 and 4), in its own block against its own plan; then the main session since auditor run 1098's report",
 "tokens_reported": 220717,
 "tool_calls_note": "the transcript's count, the hand-back among them; the report counts 48, all Bash, the hand-back apart; the harness reported 48 tool uses",
 "budget_tokens": 9000000,
 "budget_note": "limits written before it started in run-plans/run-1100.json (markets-data 9f3ff68f, committed 2026-12-27T06:16:13Z; the run's first message 2026-12-27T06:38:32Z)",
 "outcome": "INSIDE ALL ITS LIMITS (33 model replies and 49 tool calls of 80; 4,761,172 tokens by the transcript of 9,000,000; 328.4 s of 3,600; inspection only; its scratch folder deleted). WHAT IT FOUND OF BUILDER RUN 1099: inside every limit; its plan in git and its brief corrected before its first message, neither changed after; every one of its 46 commands begins with the head's first line; it wrote only under the two allowed folders and its outputs; root/, crypto_ng/, tests/root/, tools/ and the platform unchanged; both commits signed, subjects as required; NO TOOL INPUT NAMES trade day 2023-10-02, 2023-10-18 or 2023-10-16 or planes.git; no trader, no program of tools/decider/, no paper run; it read lines 100 to 151 of tests/root/test_tape.py, which run 1097 had lost; no result was cut; both commits came after the checks they cite had ended green in earlier calls; the two red runs had one cause (a renamed name read by the older check) and the mend asserts no less; the one line changed after a green run asserts no less and the check that reads it was run again green on both days before its commit; the three removed assertions of test_slices_1_2.py each have something in their place and what they no longer hold is held by checks 9, 10 and 12 of the new check file; no file of the package imports pyarrow, pathlib, os, root.tape or a function or class of root/; reads is called at lines.py 66 and line at 72; every figure of its hand-back equals its outputs. WHAT IT FOUND TO KNOW: THE PACKAGE HAS A SUM OF BOUGHT LESS SOLD OF ITS OWN (prints.py 40 and 51, door.py 99: the old stretch's figure of contracts; it is not used for either line), named for the reviewer; one departure the builder did not state (a command that edited check files and ran a check). OF THE MAIN SESSION: the builder started only after auditor run 1098 was kept; nothing was written into Markets while it ran; no check, test, paper run, fetch or pull, no outside service; all six lines of auditor run 1098 were taken; WRONG OR SHORT: two of its searches of programs are not named in the ledger (swing_fitting.py for ways_out, hold_state and life; fitting_walk.py for closer_at, print_across, first_of, walk and b1); one command without the head's first line; its inline python not under peak; AND THE DECISIONS FILE TAKES HIS TWO MESSAGES AS HIS GO FOR ALL THREE STEPS OF THE TEST, THE STACK TRADER AMONG THEM, WHERE NEITHER MESSAGE NAMES A GO, A TRADER OR A PAPER RUN: he is to be asked in one plain sentence before the third step. Five lines of what changes how we work. The report is kept word for word.",
 "code_commit": "9493e46", "tickets": ["03b"], "audits": [1099],
 "audit_report": {"repo": "markets-data", "path": "tasks/family-research-20261022/research-union-current/paper-trading-20261123/audits-20261124/AUDIT_RUN_1100.md", "commit": "PENDING"}}
json.dump(fields, open("/home/user/out/s50/fields-1100.json", "w"))
for args in (["1100", "/home/user/out/s50/figures-1100.json", "/home/user/out/s50/fields-1100.json"], ["1100", "--commit", "5f5897c1"]):
    r = subprocess.run([sys.executable, "scratch-kept-s50-20261227/main-session/line_run.py", *args], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-300:])
    assert r.returncode == 0

research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
text = research.read_text()
assert "THE SECOND BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED" not in text
lines = text.split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: HE HAS ANSWERED WHICH TRADE DAY IS THE TEST")]
assert len(at) == 1 and lines[at[0] + 1] == "" and lines[at[0] + 2].startswith("## 9. OLDER BODIES OF RESEARCH"), at
lines.insert(at[0] + 1,
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE SECOND BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED: SLICES 3 AND 4 (ANSWERED IN PART: four of six slices; no test, no "
    "paper run; trade day 2023-10-02 not opened). Builder run 1099, word for word with its diff: " + B + " (Markets `e9cde6f` and `9493e46`, PROPOSED, NOT YET READ BY THE REVIEWER; "
    "audited by run 1100: " + A + "). BUILT: the calls, one for each hump, in their two parts (at the call's tick; at its origin); the old stretch's four figures from running sums; "
    "the standings, their mean and the count of flips in its five forms IN EXACT FRACTIONS; the book kept from what each row says it did to a price line, seated from the book "
    "picture, HELD AT EVERY ROW to the row's own totals, level counts, best prices and best sizes; its two readings at the settled quote; the ten members as words; the rows of "
    "`stack-calls` and of `stack-lines` (the starts with their members; the flips of line60). The trade day's close is now handed to the door by its caller: the package writes "
    "nothing of the calendar. HELD ON THE REAL TAPE OF THE TWO BUILD DAYS, each trade day its own, NO DIFFERENCE FROM THE STORED TABLES IN ANY CHECK. TRADE DAY 2023-10-03: 879,497 "
    "stored rows handed one at a time (878,671 of the trade day and 826 for the book alone; 28.4 s; 1,743 MB at most for the whole check); 7,158 calls with a tick (4,579 of the "
    "20-second line, 2,579 of the 60-second line), 133,423 values against the fitting's calls table; 7,158 rows of `stack-calls`, each given back at its own tick, the stored order "
    "kept; 1,307,702 readings of the book against the stored program's; 23,501 starts and 1,966 flips of line60 against the placed `stack-lines` in 26 columns, each at its origin's "
    "tick; members: 211,509 values on the starts and 7,864 on the calls; six prefix rows. TRADE DAY 2023-10-17: 846,158 rows (845,246 and 912; 23.6 s; 1,756 MB); 6,413 calls (4,103 "
    "and 2,310), 119,537 values; 6,413 rows of `stack-calls`; 1,276,538 readings; 22,180 starts and 1,778 flips of line60; members 199,620 and 7,112 values; six prefix rows. THE TABLE "
    "OF EACH OF THE TEN MEMBERS IS AS THE LIST'S ITEM 11 SAYS (the builder's own count of each member's words on each trade day is in its hand-back). ZERO ON BOTH BUILD DAYS: the "
    "list's second thing (both counts), a clear of the book inside the trade day, a tick with a side of the book empty. NEVER EXERCISED ON THE BUILD DAYS, beside the list of the first "
    "run: the seat at the cleared book and a picture that stands before the first row's own change; every refusal of the book and of the door (no real row makes one; no row is made "
    "up to make one); the room of a call's key; a call with no low; a start with no last call of line60. NOT MADE, by the list's table (counted by the builder): on 2023-10-03 the 1,101 "
    "and 613 calls of the two lines that are not flips and the 3,478 flips of line20 among the placed `stack-lines`; on 2023-10-17 1,030, 532 and 3,073; 307 other member columns; 49 "
    "other forms of the count. WHAT THE AUDIT NAMES FOR THE REVIEWER: the package keeps a running sum of bought less sold of its own for the old stretch's figure of contracts "
    "(`prints.py`; not used for either line; it equals the stored figure on both days). NOT MADE YET: the five ways out, the run program, the compare, the cut tape (builder run 1101). "
    "SAID SO IT IS NOT READ FOR MORE: equal on two trade days is equal on those two; nothing here says a live feed is kept up with; nothing here is a result in price.")
i = [k for k, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE SECOND BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED")][0]
lines.insert(i + 1,
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: CORRECTED FROM AUDITOR RUN 1100, WHAT HIS WORDS ON THE TEST ARE TAKEN AS (the line \"HE HAS ANSWERED WHICH TRADE DAY IS THE TEST\" "
    "stays as written; this says what stands). His two messages name no go, no trader and no paper run. WHAT STANDS: the test's trade day is 2023-10-02; the test's first two steps "
    "(the book alone; the calculations made blind and their compare with the calculations already made) are the test his words ask for and are made on those words, after the build "
    "and the reviewer's read; THE THIRD STEP, THE STACK TRADER ON WHAT THE REAL-TIME ROOT MADE, IS A PAPER RUN AND IS NOT MADE UNTIL HE ANSWERS YES to one plain question, put to him "
    "2026-12-27 UTC.")
research.write_text("\n".join(lines))

decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "CORRECTED FROM AUDITOR RUN 1100" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- CORRECTED FROM AUDITOR RUN 1100 (2026-12-27 UTC, fiftieth session; no new word of his): THE LINE ABOVE, \"HIS WORD ON THE TEST'S TRADE DAY\", "
    "TOOK HIS TWO MESSAGES AS HIS GO FOR ALL THREE STEPS OF THE TEST. Neither message names a go, a trader or a paper run (the auditor read both in the session's record, word for "
    "word). The line stays as written; WHAT STANDS IS THIS: (a) the trade day is 2023-10-02, the main session's choice on his word; (b) the first two steps, in which no trade is "
    "made (the book alone; the calculations made blind and their compare with the calculations already made), are the test his words ask for (\"let's test root on 1 of the 4 days "
    "that we already have calc so we can test against it. Just make the old calcs blind to him.\"; \"use whichever of our test days you want as long as we have the calcs we need "
    "already done to grade against what we do iin real time\") and are made on those words under a go file that holds them and allows those two modes only, after the six slices are "
    "built, each builder run audited and the reviewer's read of the whole diff; he is told before they are run; (c) THE THIRD STEP (the stack trader on what the real-time ROOT made: "
    "a paper run, 7,343 lines if the second step shows no difference in anything the trader reads) IS NOT COVERED BY HIS WORDS AND IS NOT MADE UNTIL HE SAYS YES to one plain "
    "question, put to him this day; its go is then a file of its own that holds his answer. What the second builder run built and how it held is entered under entry N-28 and not "
    "here.\n")

plan = RU / "the-real-time-calculations-s50/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md"
p = plan.read_text()
assert "CORRECTED 2026-12-27 UTC FROM AUDITOR RUN 1100" not in p
plan.write_text(p.rstrip("\n") + "\n\nCORRECTED 2026-12-27 UTC FROM AUDITOR RUN 1100: the line above takes his words as his go for all three steps of section F; his words name no "
    "trader and no paper run. What stands: steps 0 and 1 (no trade is made) are made on his words, under a go file that allows those two modes only; STEP 2, THE STACK TRADER, IS NOT "
    "MADE UNTIL HE ANSWERS YES to one plain question, and then under a go file of its own that holds his answer. \"One go\" in sections C2, F and H is read as two.\n")

ledger = RU / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
l = ledger.read_text()
assert "THE SECOND BUILDER RUN IS AUDITED" not in l
ledger.write_text(l.rstrip("\n") + "\n- **FIFTIETH SESSION: THE SECOND BUILDER RUN IS AUDITED (2026-12-27 UTC).** NOT DONE AGAIN: auditor run 1100 "
    "(`paper-trading-20261123/audits-20261124/AUDIT_RUN_1100.md`, markets-data `5f5897c1`). CORRECTED FROM IT, each a fault of the main session's own record: (1) TWO SEARCHES OF "
    "PROGRAMS WERE NOT NAMED in the ledger's line on the reads for the third builder's brief: `root/swing_fitting.py` for where `ways_out`, `hold_state` and `life` begin, and "
    "`root/fitting_walk.py` for where `closer_at`, `print_across`, `first_of` and `walk` begin and for the lines naming `b1` (byte copies, numbered); (2) THE DECISIONS FILE TOOK HIS "
    "TWO MESSAGES AS HIS GO FOR THE STACK TRADER'S STEP OF THE TEST, which neither message names: corrected in the decisions file, under N-28 and at the plan's foot: the third step "
    "waits for his yes to one plain question; (3) one command of the main session lacked the head's first line; its small record-writing scripts were not under `peak` (the head now "
    "says what the main session holds itself to). WHAT IT NAMES FOR THE REVIEWER, to go into the reviewer's brief: the package's own running sum of bought less sold for the old "
    "stretch's figure of contracts (`root_real_time/prints.py` 40 and 51, `door.py` 99); the three assertions of `test_slices_1_2.py` that changed; that importing the package's "
    "constants loads `root.fitting_walk`, `root.look_ahead`, `root.swing_fitting` and so `root.tape` into the process (the builder's own note).\n")

head = RU / "paper-trading-20261123/run-plans/briefs-s50-20261227/head.md"
h = head.read_text()
assert "ADDED FROM AUDITOR RUN 1100" not in h
head.write_text(h.rstrip("\n") + "\n\n- ADDED FROM AUDITOR RUN 1100 (2026-12-27 UTC): (1) A COMMAND THAT EDITS A CHECK FILE OR A PROGRAM DOES NOT ALSO RUN A CHECK: the edit is one "
    "command, the check the next (builder run 1099 chained the two once and did not say so). (2) WHAT THE MAIN SESSION HOLDS ITSELF TO, so an auditor reads it against this: `export "
    "GIT_OPTIONAL_LOCKS=0` is the first line of every command of the main session; its own small scripts that only write or read the record's text files (the keeping, lining, "
    "entering and brief-writing scripts, inline or kept; each far under 100 MB) are not run under `peak` and take no lock; every search or read it makes of a program is named in the "
    "ledger in the next commit, each search by the names searched for.\n")
print("entered")
