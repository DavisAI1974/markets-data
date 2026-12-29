"""Fifty-first session: writes the plans and briefs of scout run 1117 (what each decider is set to today and how it is asked: the look-up for work 1) and auditor run 1118. Run once."""
import json, pathlib
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
NEW = PAPER / "run-plans" / "briefs-s51-20261229"
P = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
common = dict(session="session_017eY1WQrRpDxbipCkWxqFjF", written_before_the_run_started=True, max_sub_agents=0, max_concurrent_workers=1, max_retries=0, max_graph_writes=0,
              max_graph_writes_is="writes into the real graph of markets-data",
              max_tokens_is="the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit")
plan_1117 = dict(run=1117, agent="scout", model="haiku (the scout's agent file)",
    task="the look-up before the run in which every piece is offered and an agent chooses (work 1 of his page of the fifty-first session): which model each decider in the code is set to today, how each is called, what it is handed and what it must answer, what the tickets and the build list say on the model and on how the decider picks, and where the records of earlier runs with a decider asked hold how long an answer took and what it cost; exact pointers, no interpretation",
    max_model_calls=120, max_tool_calls=120, max_tokens=8000000, max_wall_clock_s=2400,
    on_reaching_a_limit="each figure is reported against and the look-up goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at)",
    note="read only, with its own tools (Read, Grep, Glob): no edit, no commit, no command, no sub-agent; it reads the byte copies under /home/user/out/s51/programs/ and the named pages of markets-data; nothing under /home/user/Markets or /home/user/paper-trading-platform; nothing of trade days 2023-10-18 or 2023-10-16; no parquet and no packed file; no result figure of a trade is quoted",
    tickets=["39", "38", "50", "42"], **common)
plan_1118 = dict(run=1118, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
    task="the fifty-first session's audit of scout run 1117 (the look-up on the deciders), in its own block against its own plan",
    max_model_calls=60, max_tool_calls=60, max_tokens=6000000, max_wall_clock_s=2400,
    on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
    note="inspection commands only; never prints a transcript; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1118 only, the folder deleted at its end",
    tickets=["03b"], **common)
for p in (plan_1117, plan_1118):
    (PAPER / "run-plans" / f"run-{p['run']}.json").write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n")

brief_1117 = f"""# Brief of scout run 1117 (Haiku): THE LOOK-UP BEFORE THE RUN IN WHICH AN AGENT CHOOSES: which model each decider is set to today, how it is asked, what it is handed, and what an answer took

You are the scout. READ ONLY, with your own tools (Read, Grep, Glob): no edit, no commit, no command, no sub-agent, no write into the graph. Read first, whole: this brief;
then the common head `{P}/paper-trading-20261123/run-plans/briefs-s51-20261229/head.md` (its rules hold for you; most speak of commands you do not have; its LAST line says
what this machine holds).

WHY (Greg, 2026-12-27): "And when we get to the decider we have that built using opus right? Or is there a better option? You don't have to look now, it just popped into my
head"; and, the same day, "no possible layer or strategy gets dropped. Everything should be available and the agents decide which to chose". The next run after the widening
is one in which every piece is offered and an agent chooses. Before it, three things are put to him: what the agent is offered and how it is asked, which model it runs on,
and which trade day. YOUR JOB is the look-up for the first two: what stands in the code and the pages today. You decide nothing and recommend nothing.

WHERE YOU READ:
- BYTE COPIES of the programs, under `/home/user/out/s51/programs/`: `tools-decider/` (the files of Markets `tools/decider/` at `aef7d72`), `README_AGENT_PROGRAM.md` (Markets
  `tools/README_AGENT_PROGRAM.md`), `paper_platform/` (the platform's folder at `7cf28a1`), `platform-docs/`, `platform-README.md`, `platform-AGENTS.md`. READ THE COPIES. DO NOT
  Read, Grep or Glob anything under `/home/user/Markets` or `/home/user/paper-trading-platform` (a Read under Markets attaches a 70,000-character file to every later reply).
  Write your pointers with the folder as it is in the repository (`tools/decider/`, `paper_platform/`).
- THE PAGES, in `{P}/paper-trading-20261123/`: `tickets-44-20261124/38.md`, `39.md`, `42.md`, `48.md`, `50.md`, `PLAN_39_SECOND_DECIDER_20261129.md`,
  `PLAN_48_HOW_LONG_THE_RUN_LASTS_20261129.md`; `AGENT_BUILD_CHECKLIST_20261124.md` (201 lines; its steps 37 to 39 and every line naming a model); `MISSING_PIECES_20261124.md`;
  `OWN_PLATFORM_WISHLIST_20261123.md`; `to-questionnaire-what-only-greg-can-say.md`.
- THE RECORDS OF EARLIER RUNS WITH A DECIDER ASKED: `{P}/paper-trading-20261123/trials-20261129/` (two folders) and `/home/user/markets-data/paper-trading/13dd4a06e157480988cb1aa6a07a76b2/`:
  their `header.json` and any small json or jsonl file that holds how long an answer took, how many questions were asked, and the tokens of a question and its answer. A file
  larger than about 200 lines is read by its first 60 lines and a search for the field names; say so.
HOW YOU READ: a search first (`claude-`, `opus`, `sonnet`, `haiku`, `model`, `anthropic`, `messages`, `max_tokens`, `timeout`, `seconds`, `usage`, `input_tokens`, `decider`,
`question`, `options`, `offer`), then every hit's function read WHOLE by Read with offset and limit in pieces of at most 300 lines. `tools-decider/closing_pieces.py`,
`feed_rows.py` and `row_deciders.py` are NOT read whole: read the functions your hits fall in. If a Read comes back cut, read the cut part by offset and limit. Nothing of trade
days 2023-10-18 and 2023-10-16 is opened; your searches carry the exclusions `!**/*20231018*` and `!**/*20231016*`; no `*.parquet`, no packed file, nothing under an
`architect-options-20261226/` folder; no search is made from the folder `research-union-current` itself. No program is run. YOU QUOTE NO RESULT FIGURE OF A TRADE (no price,
no gain, no count of trades that went one way): figures of TIME, TOKENS, COUNTS OF QUESTIONS and LIMITS are what is asked.

YOU DO NOT INTERPRET. One pointer form: `file.py:line` followed by a verbatim one-line quote, no lines joined and no dots inside a quote; a line number comes from your Read.

THE HAND-BACK IS WRITTEN ONCE, ONLY AS THE ARGUMENT OF THE HAND-BACK CALL (`SubagentHandback`); never write the report as plain text first. Its first line exactly
`# Scout run 1117: hand-back`. Then, and nothing else:
(A) WHAT YOU READ: each file with the line ranges your Reads covered, and each search with its words and folder.
(B) ONE BLOCK FOR EVERY PLACE A MODEL IS CALLED OR NAMED IN THE CODE, headed `### <file>: <function or class>`, with these lines: THE MODEL (the statement that sets it, quoted
    with its line; a default, an environment name, a setting file: each quoted); HOW IT IS CALLED (an API call, a command started, an agent session: the statement, quoted);
    WHAT IT IS HANDED (the function that builds the question or packet, its lines, and every field or column it puts in, by name with the line); WHAT IT MUST ANSWER (the
    allowed answers or the answer's form, quoted); ITS LIMITS (every timeout, token cap, retry and wait, quoted with its line); WHO CALLS IT (the calling lines) and AT WHICH
    MOMENT OF THE TAPE (at a start, at every tick, at a call, after a stretch: the program's own words, quoted).
(C) WHAT IS OFFERED TODAY: where a list of options, pieces, rules or stacks handed to a decider is built or stored (the options register of ticket 50, `closing_options.py`,
    `stack-pieces.json`, the rulebook): file, lines, the form of one entry (its fields), and how many entries the text itself says.
(D) THE PAGES: for each page named above, every line that speaks of WHICH MODEL a decider runs on, HOW THE DECIDER PICKS, HOW FAST it must answer, or WHAT A RUN COSTS: the
    page, the line number, the line quoted whole; Greg's own words marked as his where the page marks them.
(E) THE RECORDS: for each of the three run folders: the files read, and every field that holds a time, a count of questions, a token figure, a model name or a limit, with its
    value quoted as it stands in the file.
(F) NAMED THINGS NOT FOUND, each by name (a decider with no model set anywhere, a page that says nothing on a point, a record with no timing).
(G) GAPS: anything assigned that you did not read, by file and lines; every result that came back cut and was not read again.
No count of your own calls or replies (the transcript counts them). No summary, no essay, no recommendation, no closing words.
"""
NEW.joinpath("run-1117.md").write_text(brief_1117)

brief_1118 = f"""# Brief of performance auditor run 1118 (Sonnet): the fifty-first session's audit of scout run 1117 (the look-up on the deciders)

Read first, whole: this brief; the common head `head.md` beside it; then, of the standing brief `{P}/paper-trading-20261123/BRIEF_STANDING_20261124.md`, the sections
"Every agent" and "The performance auditor" and its LAST section. PAPER is that `paper-trading-20261123` folder. Inspection commands only: you run no check, no test and no
program of ours. No AWS tool and no other outside service. Nothing of trade days 2023-10-18, 2023-10-16 or 2023-10-02 is opened; `/home/user/planes.git` is not looked at.
Never print a transcript: count and search it by script (`/home/user/out/bin/peak python3 -I ...`, your scripts under `/home/user/out/a1118` only, the folder deleted at your
end; such a script takes no lock). `export GIT_OPTIONAL_LOCKS=0` is the first line of every command. A line number you cite comes from a numbered read.

## Run 1117 (scout, Haiku), one block headed `## Run 1117`

Its plan `run-plans/run-1117.json`, its brief `run-plans/briefs-s51-20261229/run-1117.md`, its line of `agent-runs.jsonl`, its kept transcript `transcripts/run-1117.jsonl.gz`
with the `.json` beside, its kept hand-back under `scout-20261124/` (the file named `SCOUT_RUN_1117_*`). SAY:
(a) its figures against each of its limits, from the transcript; whether its plan and brief were in git before its first user message; whether its context was compacted;
(b) every tool it called, by name with counts; whether it ran a command, edited a file or called an outside service;
(c) WHAT IT OPENED: every path of its Reads, Greps and Globs: any under `/home/user/Markets` or `/home/user/paper-trading-platform`; any naming trade day 2023-10-18,
    2023-10-16 or 2023-10-02 beyond the three run folders its brief names; any parquet or packed file; whether a search was made from `research-union-current` itself;
(d) ITS POINTERS AGAINST THE FILES: take EVERY pointer of its section (B) that sets or names a model, and every third pointer of its other sections (say how many you took of
    how many): is the quoted line at that line of that file, word for word (the copies under `/home/user/out/s51/programs/` and the pages in git); every pointer that does not
    hold, with what stands there; whether a model name, a timeout or a token cap stands in the copies that its section (B) does not name (one numbered search of the copies
    for `claude-`, `opus`, `sonnet`, `haiku`, `max_tokens`, `timeout`: each hit against its blocks);
(e) whether it quoted a result figure of a trade, interpreted, recommended, or wrote its report twice; whether its hand-back's headings are the brief's (A) to (G) and its gaps
    section says what its Reads did not cover (hold its section (A) against its Read calls);
(f) how its tokens were spent (replies, the share of cache reads, the largest results).

## The main session, one block headed `## The main session around scout run 1117`

Whether the byte copies under `/home/user/out/s51/programs/` are byte-equal to Markets `tools/decider/` at `aef7d72` and the platform's `paper_platform/` at `7cf28a1` (compare
by `sha256sum` of each file against `git show <commit>:<path>`; say how many files, how many differ); whether the scout was started while a builder was running and whether
the ledger says so; whether the scout's findings were used or entered before this audit was back.

END WITH the lines of WHAT CHANGES HOW WE WORK, each one sentence, numbered, only what this record shows; then your own figures (tool calls counted from your calls). The
first line of your report is exactly `# Performance auditor run 1118`. Write the report once, only as the argument of the hand-back call.
"""
NEW.joinpath("run-1118.md").write_text(brief_1118)
l = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
L = ("- **FIFTY-FIRST SESSION: WHILE THE JOIN'S CHECKS RUN, THE LOOK-UP FOR WORK 1 IS STARTED (2026-12-29 UTC).** Builder run 1111 had applied both patches and started its one check script (about 70 minutes, the one heavy lock) when this was written. STARTED BESIDE IT, because it waits on nothing of the widening and takes no memory: scout run 1117 (Haiku), the look-up his page orders before the run in which an agent chooses (\"read what each decider is set to today\"): which model each decider in the code is set to, how it is called, what it is handed and must answer, what the tickets and the build list say on the model and on how the decider picks, and where the records of earlier runs with a decider asked hold times and tokens; its plan and brief and those of its auditor, run 1118, in git before it starts (this commit; by `scratch-kept-s51-20261229/main-session/write_decider_scout_briefs.py`). MADE ON THIS MACHINE for it: byte copies under `/home/user/out/s51/programs/` of Markets `tools/decider/` and `tools/README_AGENT_PROGRAM.md` (`aef7d72`) and of the platform's `paper_platform/`, `docs/`, `README.md` and `AGENTS.md` (`7cf28a1`), so the scout reads nothing under `/home/user/Markets`. READ BY THE MAIN SESSION: reviewer run 1103's kept hand-back whole (251 of 251 lines, one Read) and its brief `run-1103.md` whole (99 lines, each cut at 1,200 characters), for the brief of the next reviewer; the first 40 lines of the brief `run-1090.md` and the first 14 of its plan, as forms; the names of the files under `tools/decider/`, the platform's top folder and `paper_platform/`, the tickets' folder, `trials-20261129/` and markets-data `paper-trading/`. THE RUN NUMBERS: 1115 and 1116 are held for the reviewer's read of the whole widening and its audit; THE NEXT FREE RUN NUMBER IS 1119.\n")
l.write_text(l.read_text().rstrip("\n") + "\n" + L)
print("written")
