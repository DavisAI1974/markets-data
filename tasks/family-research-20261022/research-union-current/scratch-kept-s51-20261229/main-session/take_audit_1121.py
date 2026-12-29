"""Fifty-first session: auditor run 1121's line (it audits builder run 1119 and reviewer run 1120) and its seven lines of what changes how we work, taken. Run once, after keep_run.py kept the report."""
import gzip, json, pathlib, subprocess, sys
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
figs = json.loads(pathlib.Path("/home/user/out/s51/figures-1121.json").read_text())
tokens = figs["input_tokens"] + figs["output_tokens"]
plan = json.loads((PAPER / "run-plans/run-1121.json").read_text())
last = None
for l in gzip.open(PAPER / "transcripts/run-1121.jsonl.gz", "rt"):
    try: d = json.loads(l)
    except Exception: continue
    u = (d.get("message") or {}).get("usage") if isinstance(d, dict) else None
    if u and d.get("type") == "assistant": last = u
reported = sum(last.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
inside = figs["model_replies"] <= plan["max_model_calls"] and figs["tool_calls"] <= plan["max_tool_calls"] and tokens <= plan["max_tokens"] and figs["wall_clock_ms"]/1000 <= plan["max_wall_clock_s"]
path = "tasks/family-research-20261022/research-union-current/paper-trading-20261123/audits-20261124/AUDIT_RUN_1121.md"
fields = {"agent_id": "a197a7322581e25e5", "agent_type": "frankie-performance-auditor", "stage": "the fifty-first session's audit of the mend run (builder run 1119, reviewer run 1120) and of the main session since auditor run 1116", "role": "frankie-performance-auditor",
 "task": plan["task"], "tokens_reported": reported, "tool_calls": figs["tool_calls"],
 "tool_calls_note": "the transcript's count, the hand-back among them; its report counts 60 before the hand-back (Bash 56, Read 4); tokens_reported is the last reply's usage sum from the kept transcript (the harness's notice gave no figure this time)",
 "budget_tokens": plan["max_tokens"], "budget_note": "limits written before it started in run-plans/run-1121.json; the run's first message " + figs["started_at"],
 "outcome": ("INSIDE ALL ITS LIMITS" if inside else "OVER A LIMIT") + f" ({figs['model_replies']} model replies of {plan['max_model_calls']} and {figs['tool_calls']} tool calls of {plan['max_tool_calls']}; {tokens:,} tokens by the transcript of {plan['max_tokens']:,}; {figs['wall_clock_ms']/1000:.1f} s of {plan['max_wall_clock_s']:,}). "
   f"ITS REPORT, kept word for word as audits-20261124/AUDIT_RUN_1121.md (equal to the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}): BUILDER RUN 1119 inside every limit, plan and brief in git before it, 10 files all inside the plan's note, no push or fetch, nothing of the closed trade days, the feed only `facts-only` with no go, no trader; "
   "every step's exit, seconds and MB in the kept outputs equals its hand-back; each mend has a hunk and its account lands on the text; THE FACTS HELD BY THE AUDITOR ITSELF BY sha256: 12 of 12 parquet files byte-equal to builder run 1113's on each trade day, one new file; no assertion removed; its run scripts export `MARKETS_PLANES_GIT` (copied from run 1113's script; nothing in these checks reads it); its two waits each wrote its whole context to cache again (228,326 and 243,972 tokens). "
   "REVIEWER RUN 1120 inside every limit, read only; the three stored programs, the diff, the plan and the stack trader each read WHOLE (its ranges add to `wc -l`); its section (E) names what it did not open; every cited line held has the text it describes (one slip: PLAN 41 for a text on line 40); all fifteen questions answered; no verdict; the 120 byte copies equal git. "
   "THE MAIN SESSION: the order holds (his message 10:50:53; his words, plans and briefs pushed 10:54:31; builder 10:54:55; reviewer 11:52:31 after the copies and the push); his message is quoted exactly; THE DECISIONS ENTRY STILL SAYS (b) IS SETTLED where the main session has since told him it is not; TWO STATEMENTS PUT TO HIM AT 10:39 WERE WRONG (where the agent is asked; where the stacks were fitted), both corrected to him; "
   "no check, test, paper run or feed run and no go file by the main session; three calls of the session's environment tools (the environment read; the credential form for api.anthropic.com refused before he was asked; the documentation page) and one request with no key (HTTP 401); nothing saved, no key-like string in any result; its reads of stored layers under `peak` and no lock, one while the builder's check held both heavy locks; nothing uncommitted. Its seven lines are taken.",
 "tickets": plan.get("tickets", ["03b"]), "audits": [1119, 1120], "audit_report": {"repo": "markets-data", "path": path}}
f = pathlib.Path("/home/user/out/s51/fields-1121.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(U / "scratch-kept-s51-20261229/main-session/line_run.py"), "1121", "/home/user/out/s51/figures-1121.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip()[:200], r.stderr.strip()[-300:]); assert r.returncode == 0
p = PAPER / "agent-runs.jsonl"; lines = p.read_text().split("\n"); n = 0
for i, l in enumerate(lines):
    if l.startswith('{"run": 1121,'):
        d = json.loads(l); d["audits"] = [1119, 1120]; d.setdefault("audit_report", {"repo": "markets-data", "path": path}); lines[i] = json.dumps(d, ensure_ascii=False); n += 1
assert n == 1; p.write_text("\n".join(lines))
# 1. the decisions file: (b) is open again
dec = U / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
dec.write_text(dec.read_text().rstrip("\n") + "\n- A MARK ON THE ENTRY \"MAKE MEND RUN. GO WITH YOUR RECOMMENDATIONS\" ABOVE (2026-12-29 UTC; auditor run 1121's first line): WHAT THAT ENTRY TAKES AS SETTLED UNDER (b) AND (d) IS OPEN AGAIN, BY THE MAIN SESSION'S OWN FAULT, AND HE HAS BEEN TOLD. "
 "(b) \"asked at every tick with a call\" (5,777 | 5,213 questions) does not offer every piece: a line is handed where it begins and 72 of the 86 base stacks read a start that never begins at a tick with a call; the main session told him so at 11:02 UTC and put to him asking WHEREVER A LINE BEGINS (14,565 | 13,345 questions a trade day); "
 "at 12:02 UTC it told him \"Nothing of the question gets built until you answer these\": where the agent is asked; where the key goes; whether the agent is also handed how earlier lines closed. HIS ANSWER TO IT ALSO SETS WHICH 200 QUESTIONS THE TIMED SAMPLE TAKES (every 72nd tick at which a line begins): not yet said to him in those words; said in the next message. "
 "(d) the reason given for 2023-10-03 (\"the stacks were fitted on 2023-10-02\") WAS WRONG: the 86 stacks are fitted to the three trade days, 2023-10-03 and 2023-10-17 among them (reviewer run 1120); told him at 12:02 UTC. The sample's cost was told him as about 8 dollars and stands in the plan as about 10 with a stop at 25; told him. HIS ANSWERS, WHEN GIVEN, ARE ENTERED BELOW WORD FOR WORD.\n")
h = PAPER / "run-plans/briefs-s51-20261229/head.md"
h.write_text(h.read_text().rstrip("\n") + "\n\n- ADDED 2026-12-29 UTC FROM AUDITOR RUN 1121: (1) A STATEMENT OF FACT IN A PAGE OR MESSAGE PUT TO HIM IS HELD AGAINST THE FILE IT RESTS ON BEFORE IT IS SENT (two of the 10:39 message were wrong: where the agent is asked; where the stacks were fitted). "
 "(2) A BUILDER THAT ENDS ITS REPLY AND WAITS FOR ITS CHAINS WRITES ITS WHOLE CONTEXT TO CACHE AGAIN AT EACH WAIT (run 1119: 228,326 and 243,972 tokens): what it loads before it starts its chains counts once more for each wait; it reads what it needs and no more before the script starts, and makes as few waits as the steps allow. "
 "(3) THE MAIN SESSION'S OWN SCRIPTS THAT OPEN STORED LAYERS run under `peak`; by the lock rule a script measured under 2,000 MB takes no lock (its reads of the place columns of the stack layers: 76 to 168 MB), and its measured figure is written in the ledger beside it; nothing over 2,000 MB or never measured is started by it while a builder's chains hold the heavy locks. "
 "(4) THE FILE OF THE 86 STACKS (`scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json`) IS NOT A RESULT OF THE FIRST PAPER RUN and its definitions (starts, count, layers, out, prove) may be read by an agent whose brief names it; ITS `why` TEXTS say which stacks came from the positive and the negative numbers of the research and are never handed to a decider nor quoted in a question; the RESULTS of the first paper run on 2023-10-02 stay closed to builders, reviewers and scouts. "
 "(5) A RUN SCRIPT OF A BUILDER DOES NOT EXPORT `MARKETS_PLANES_GIT` (run 1113's and run 1119's did, copied from an older script; nothing in the real-time checks reads it): the next one drops the line. "
 "(6) THE WARNING \"Repository is approaching its size quota\" IS PRINTED BY THE PUSH TO Markets (at 11:51 it stood between the markets-data push's result and the Markets fetch; `CLAUDE.md` says Markets is near its quota from the data once pushed into it): run outputs go to markets-data only, as they do, and nothing but code is committed to Markets.\n")
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: AUDITOR RUN 1121 IS BACK ON THE MEND RUN; ITS SEVEN LINES ARE TAKEN (2026-12-29 UTC). THE MEND RUN IS AT ITS END.** Kept word for word: `paper-trading-20261123/audits-20261124/AUDIT_RUN_1121.md`. " + fields["outcome"]
   + " TAKEN IN THIS COMMIT (by `scratch-kept-s51-20261229/main-session/take_audit_1121.py`): (1) the decisions file marks that (b) and the reason of (d) are open again and what he was told; (2) to (7) as the head's new line. "
   "THE MAIN SESSION'S READS OF THE FILE OF THE 86 STACKS (10:56 to 10:57: its keys and the counts of `starts`, `out`, layer kinds, `prove`; 12:01: five `why` texts printed to verify the reviewer's A-1) are named in the two ledger lines above; the reviewer did not open that folder and read the `why` texts from the header of the stack trader's kept run on 2023-10-03. "
   "WHERE THE WORK STANDS: Markets `87dca37` (the widened real-time ROOT with the mends; pushed; read by reviewer run 1120; nothing must be mended); OPEN ON IT, none changing a value: reviewer run 1120's B-8 to B-14. "
   "WORK 1: the plan with its section 7; NOTHING BUILT; WAITS ON HIM for where the agent is asked, where the key goes, whether earlier lines' closes are handed, and the settlement window.\n")
print(fields["outcome"][:120], "| tokens_reported", reported)
