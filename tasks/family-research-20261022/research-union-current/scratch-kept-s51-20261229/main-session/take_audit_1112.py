"""Fifty-first session: auditor run 1112's line, and its eight lines of what changes how we work taken into the records. Run once."""
import json, pathlib, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
figs = json.loads(pathlib.Path("/home/user/out/s51/figures-1112.json").read_text())
assert figs["hand_back_in_the_main_sessions_record_equals_the_transcripts"] in (True, False)
tokens = figs["input_tokens"] + figs["output_tokens"]
plan = json.loads((PAPER / "run-plans/run-1112.json").read_text())
fields = {"agent_id": "a38f956b03c60f2ce", "agent_type": "frankie-performance-auditor", "stage": "the fifty-first session's audit of the join of the widening", "role": "frankie-performance-auditor",
 "task": plan["task"], "tokens_reported": 247985, "tool_calls": 44,
 "tool_calls_note": "44 without the hand-back (Read 2, Bash 42, by its own report; the transcript's count is 45, the hand-back among them; the harness reported 44 tool uses)",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1112.json (markets-data 2f018462); the run's first message " + figs["started_at"],
 "outcome": f"INSIDE ALL ITS LIMITS ({figs['model_replies']} model replies and 44 tool calls of {plan['max_tool_calls']}; {tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}). ITS REPORT, kept word for word as audits-20261124/AUDIT_RUN_1112.md (the hand-back in the main session's record equals the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}): builder run 1111 inside every limit; plan and brief in git 7 s before its first message; the commit 4384208 touches only root_real_time/, tests/root_real_time/, the two real_time programs and test_real_time_feed.py; root/, crypto_ng/, tests/root/ and stack_trader.py unchanged; THE JOIN HELD AGAINST THE THREE PARTS LINE BY LINE: no behaviour found outside the three parts and the brief's J2 and J3; every figure of the hand-back's tables matches the outputs; NOT MADE checked name by name: the 250, none missing, none extra; all 23 steps green before the commit, nothing changed between; the checks assert more than at aef7d72 except test_text.py's allow-list (12 more names, the union the brief ordered). WRONG IN THE HAND-BACK: its tool count (45 against 47); 'six files' is five files and six conflicts. THE MAIN SESSION: no write into Markets while the builder ran; every fetch named its branch; one message of his not entered in the decisions file; reads not named in the ledger. Eight lines of what changes how we work.",
 "tickets": plan.get("tickets", ["03b"])}
f = pathlib.Path("/home/user/out/s51/fields-1112.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(U / "scratch-kept-s51-20261229/main-session/line_run.py"), "1112", "/home/user/out/s51/figures-1112.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
# 1 and 2: run 1111's line
p = PAPER / "agent-runs.jsonl"
lines = p.read_text().split("\n"); n = 0
for i, l in enumerate(lines):
    if l.startswith('{"run": 1111,'):
        d = json.loads(l)
        a = "six files in conflict settled (calls.py, real_time_compare.py, real_time_feed.py; door.py, test_text.py, real_time_feed.py)"
        assert a in d["outcome"]
        d["outcome"] = d["outcome"].replace(a, "five files in six conflicts settled (calls.py, real_time_compare.py, real_time_feed.py; door.py, test_text.py, real_time_feed.py a second time; corrected from 'six files' by auditor run 1112)")
        b = "Its context was compacted once while it waited on its checks (its own words)."
        assert b in d["outcome"]
        d["outcome"] = d["outcome"].replace(b, "Its hand-back says a reminder told it its context had been compacted while it waited on its checks and that it saw no summary in place of its earlier turns; auditor run 1112: the transcript shows a re-read notice at 09:27:49 (the current Markets CLAUDE.md attached again, 69,445 characters), no summary, no compact boundary and no shorter context.")
        d["tool_calls_note"] = "46 without the hand-back by the harness's count and the transcript's (47 with it: Bash 39, Read 7, the hand-back); the hand-back's own count, 45 with 37 Bash, is wrong (auditor run 1112)"
        lines[i] = json.dumps(d, ensure_ascii=False); n += 1
assert n == 1; p.write_text("\n".join(lines))
# 1: the N-28 entry
a = U / "ALL_RESEARCH_IN_ONE_PLACE.md"; t = a.read_text()
old = "the six files where they met were settled hunk by hunk with each builder's part kept"
assert t.count(old) == 1
t = t.replace(old, "the five files where they met, in six conflicts (`real_time_feed.py` met twice; written here first as \"six files\", CORRECTED 2026-12-29 by auditor run 1112), were settled hunk by hunk with each builder's part kept")
old2 = "nothing was written at the join that none of the three wrote, by the builder's account (the reviewer is asked)."
assert t.count(old2) == 1
t = t.replace(old2, "nothing was written at the join that none of the three wrote, by the builder's account (the reviewer is asked); AUDITOR RUN 1112 held the joined files against the three parts line by line and found no behaviour outside the three parts and the two small things the brief ordered (`paper-trading-20261123/audits-20261124/AUDIT_RUN_1112.md`, (d)).")
a.write_text(t)
# 4 and 7: the head
h = PAPER / "run-plans/briefs-s51-20261229/head.md"; t = h.read_text()
old = "Two chains at their heaviest are about 9,600 MB of 16,087 MB"
assert old in t
t = t.replace(old, "Two chains at their heaviest are about 9,800 MB of 16,087 MB (measured on the joined tip `4384208`: the feed check 4,994 MB and 4,798 MB; before the 250 members were added)")
t = t.rstrip("\n") + "\n\n- ADDED 2026-12-29 UTC FROM AUDITOR RUN 1112: THE LOCK FOR A SCRIPT THAT ONLY EDITS, SAID ONE WAY (it holds over every line above that says otherwise): an inline script or a command that only edits or reads text files of the working copy or of markets-data (no row file, no parquet, no check, no program of ours) takes NO lock, on its first run too; it still runs under `/home/user/out/bin/peak`. The lock is for what opens the daily files or runs a check or a program of ours. A HAND-BACK'S TOOL COUNT is counted from the calls one by one before it is written (three hand-backs in a row gave a wrong count).\n"
h.write_text(t)
# 5 and 6: the decisions file
d = U / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
D = ("- HE ASKED WHETHER THE WIDENING WAS ALREADY DONE LAST SESSION (Greg, 2026-12-29 UTC, 08:39 UTC, fifty-first session; his whole message): \"For some reason I thought we already did the widening last session and we were up to an audit run and then paper trade. I could be wrong though. Will you look back on session before this one and check? Again I might be wrong\". WHAT WAS ANSWERED, from the ledger's last four lines of the fiftieth session, that session's section of this file and the last line then joined to N-28, and from git: what he remembers was made, for the FIRST version of the real-time ROOT (built for what the 86 stacks read; the reviewer's read; each builder audited; then the test on trade day 2023-10-02 and the runs on 2023-10-03 and 2023-10-17); the WIDENING was started after that on his word, three builders made and were audited, one part was pushed and two were kept as patch files; not joined (\"Any fixes will go on new session\"), the 250 members of the count not built, the reviewer's read not made, the widened version not held to trade day 2023-10-02, no paper run on it. Nothing was decided by this message and nothing in the order of the work changed. (Entered late: auditor run 1112 found it was not here.)\n"
     "- A MARK ON THE ENTRY \"AND GO FOR THE REST TOO\" ABOVE (2026-12-29 UTC; auditor run 1112's sixth line): the three things the main session had named to him \"After the join\" were the 250 members, the reviewer's one read with its audit, and one run of the calculations alone on trade day 2023-10-02 with its compare. THE MENDS the reviewer says must be made were NOT among those three bullets: they are taken from HIS PAGE of this session, work 0 (c): \"ONE reviewer's read of the whole diff of the widening ..., its audit, and what it says must be mended\". His to correct.\n")
d.write_text(d.read_text().rstrip("\n") + "\n" + D)
# 8: the ledger
l = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
L = ("- **FIFTY-FIRST SESSION: AUDITOR RUN 1112 IS BACK ON THE JOIN; ITS EIGHT LINES ARE TAKEN (2026-12-29 UTC).** Kept word for word: `paper-trading-20261123/audits-20261124/AUDIT_RUN_1112.md` (inside all its limits: 31 replies, 44 tool calls of its limit, 4,798,824 tokens by the transcript, 368 s). WHAT IT HELD: builder run 1111 inside every limit; the commit `4384208` touches only the package, its checks and the two programs; THE JOINED FILES HELD AGAINST THE THREE PARTS LINE BY LINE, no behaviour found outside them and the two small things the brief ordered; every figure of the hand-back's tables equal to the outputs; the 250 not-made names checked one by one; the checks assert more than at `aef7d72`, except `test_text.py`'s allow-list, which permits 12 more names (the union the brief ordered). TAKEN, each in this commit (by `scratch-kept-s51-20261229/main-session/take_audit_1112.py`): (1) \"six files\" corrected to five files in six conflicts, in run 1111's line and in the N-28 entry (the first wording kept beside its correction); (2) the line's words on the builder's compaction now say what the transcript shows (a re-read notice with the CURRENT `CLAUDE.md` attached again at 09:27:49, no summary, no shorter context: SO A BUILDER THAT WAITS LONG ON ITS CHECKS GETS THE CURRENT RULES ON WAKING); (3) the transcript's tool count set beside the hand-back's wrong one; (4) the head says one thing on the lock for a script that only edits (none); (5) his message of 08:39 UTC is entered in the decisions file word for word, with what was answered; (6) the entry \"And go for the rest too\" is marked: the mends come from his page's work 0 (c), not from the three things named to him; (7) the head's figure for two chains is brought to the joined tip's measured peaks (about 9,800 MB); (8) READS OF THE MAIN SESSION NOT NAMED BEFORE, named now: at 08:24 UTC the check scripts of builder runs 1105 and 1109 (their `.sh` files, as the form for the join's brief); at 08:31 the go file of the fiftieth session's test on trade day 2023-10-02, its runs record and `run_steps_1_and_2.sh` (the form for this session's go file and run script: records of a run already made, no daily file); at 08:42 the names of the files in that test's folder `the-calculations-blind`; at 08:20 and 09:30 `git branch` on `/home/user/planes.git` (the names of the branches it holds: `root-rows-20231002`, `20231003`, `20231017`); 15 of the main session's first commands, before 08:22:40, did not begin with the `export` line. NOT READ BY THE MAIN SESSION: the diff of `4384208` (the reviewer reads it; the auditor held it against the parts). STILL RUNNING: builder run 1113.\n")
l.write_text(l.read_text().rstrip("\n") + "\n" + L)
print("taken")
