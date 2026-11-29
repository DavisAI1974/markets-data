# SHORT PAGE: where things are, the standing rules, what needs his go

Made by `python3 -m tools.kgraph.short_page`: no model, git and files only; the same state of git gives the same bytes. Nothing on it is reworded.

## 1. WHERE THINGS ARE

The three repositories, branch and head as each checkout stands:
- paper-trading-platform: branch ccr-c5bddb47-56g29o, head de2d342 (2026-11-29)
- Markets: branch ccr-c5bddb47-56g29o, head af8a8de (2026-11-29)
- markets-data: branch ccr-c5bddb47-56g29o, head 7a472d3 (2026-11-29)

Paths in markets-data (each checked to exist):
- newest start page: tasks/family-research-20261022/research-union-current/NEXT_SESSION_START_20261129AE.md
- decisions file: tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md
- standing brief: tasks/family-research-20261022/research-union-current/paper-trading-20261123/BRIEF_STANDING_20261124.md
- tickets folder: tasks/family-research-20261022/research-union-current/paper-trading-20261123/tickets-44-20261124
- keys page: tasks/family-research-20261022/research-union-current/paper-trading-20261123/KEYS_WHERE_THEY_ARE.md
- sheet: tasks/family-research-20261022/research-union-current/paper-trading-20261123/to-questionnaire-what-only-greg-can-say.md

- next agent run number: 298 (the highest run in agent-runs.jsonl is 297)

The tickets, each number once (marked = its "Shown done by" box is [x]; otherwise its own "Blocked by" and "Status" lines word for word):
- ticket 01: not marked; **Blocked by:** 2, 3; **Status:** blocked
- ticket 02: not marked; **Blocked by:** None; **Status:** ready
- ticket 03: not marked; **Blocked by:** 2; **Status:** blocked
- ticket 03b: marked
- ticket 04: not marked; **Blocked by:** 3; **Status:** blocked
- ticket 05: not marked; **Blocked by:** 3; shown on tape only with Greg's go; **Status:** blocked
- ticket 06: not marked; **Blocked by:** 5; **Status:** blocked
- ticket 07: not marked; **Blocked by:** The reads need Greg's go (3 documents, about 1.2 million tokens on Haiku); **Status:** needs Greg's go
- ticket 08: not marked; **Blocked by:** The read needs Greg's go (1 document, about 200,000 tokens on Haiku); **Status:** needs Greg's go
- ticket 09: not marked; **Blocked by:** 5; **Status:** blocked
- ticket 10: not marked; **Blocked by:** 1; Greg's go, with its budget told then; **Status:** needs Greg's go
- ticket 11: not marked; **Blocked by:** 5; **Status:** blocked
- ticket 12: not marked; **Blocked by:** None; **Status:** ready
- ticket 13: not marked; **Blocked by:** None; **Status:** ready
- ticket 14: not marked; **Blocked by:** None; **Status:** ready
- ticket 15: marked
- ticket 16: not marked; **Blocked by:** Greg's decision (removing files goes to him first); **Status:** needs Greg's decision
- ticket 17: not marked; **Blocked by:** Cannot be done: the receipts are on the Linux box, which is AWS and off limits; **Status:** needs Greg's decision
- ticket 18: marked
- ticket 19: marked
- ticket 20: not marked; **Blocked by:** 32 for the session start; the Frankie packet half is on HOLD; **Status:** blocked
- ticket 21: marked
- ticket 22: not marked; **Blocked by:** Greg's go and Greg's figure; **Status:** needs Greg's go
- ticket 23: not marked; **Blocked by:** 29 for the extraction loop; Granite is on HOLD for the other; **Status:** blocked
- ticket 24: not marked; **Blocked by:** HOLD: dispatch is his; **Status:** needs Greg's go
- ticket 25: marked
- ticket 26: not marked; **Blocked by:** 6; **Status:** blocked
- ticket 27: marked
- ticket 28: not marked; **Blocked by:** Greg's go (about 97 reads, about 16 million tokens on Haiku); **Status:** needs Greg's go
- ticket 29: not marked; **Blocked by:** Greg's decision on who makes the gold set; **Status:** needs Greg's decision
- ticket 30: not marked; **Blocked by:** 44 (the Markets checkout's history); **Status:** blocked
- ticket 31: marked
- ticket 32: not marked; **Blocked by:** 25; **Status:** blocked
- ticket 33: not marked; **Blocked by:** HOLD; **Status:** needs Greg's go
- ticket 34: not marked; **Blocked by:** Greg's go and a model key; none exists; **Status:** needs Greg's go
- ticket 35: not marked; **Blocked by:** Greg's go, a model key, and receipts that are on AWS; **Status:** needs Greg's go
- ticket 36: not marked; **Blocked by:** Greg's decision; **Status:** needs Greg's decision
- ticket 37: marked
- ticket 38: not marked; **Blocked by:** None: half done, being finished first; **Status:** ready
- ticket 39: not marked; **Blocked by:** 38, and 2 and 3 (it goes through the defended-claim door); **Status:** blocked
- ticket 40: not marked; **Blocked by:** Greg's go, told with its budget; **Status:** needs Greg's go
- ticket 41: not marked; **Blocked by:** 40; **Status:** blocked
- ticket 42: not marked; **Blocked by:** Greg's decision to build it; **Status:** needs Greg's decision
- ticket 43: marked
- ticket 44: not marked; **Blocked by:** None; **Status:** ready
- ticket 45: not marked; **Blocked by:** every ticket that is worked (those waiting on his go or his decision are reviewed as they stand: open, with the reason); **Status:** blocked
- ticket 46: marked
- ticket 47: not marked; **Blocked by:** nothing for locating and planning. BEFORE ANYTHING IS CALCULATED: his word on what the state is; **Status:** OPENED; a scout is locating the pieces (run 155).

## 2. THE STANDING RULES

The bold lead of every rule bullet of Markets CLAUDE.md under five sections, word for word, each with its line number in that file. The rest of each bullet is in the file.

### Agent roles (Greg, 2026-11-23)
- line 7: scout (Haiku)
  after the lead: - every locate/search/read-the-docs job: where code lives, what calls what, which handoff or runbook covers a topic, what a MANIFEST.json entry says.
- line 10: builder (Sonnet)
  after the lead: - implements a settled plan and runs tests.
- line 12: reviewer (Opus)
  after the lead: - called on: a plan touching root/calcs, the tape, causal prefixes, leakage, the teacher, Granite or BOSS contracts; any step that failed twice; the final diff before it goes to Greg or Codex.
- line 15: frankie-performance-auditor (Sonnet)
  after the lead: (Codex, b0e5546; Sonnet and no-AWS edit 2026-11-23) - read-only runtime/cost audit of a named Frankie workflow: RunPod Pod, GitHub runner and model API token spend.

### FRANKIE / BOSS standing rules (Greg, 2026-09-16) -- MEMORY, read before touching Granite or the native context
- line 44: The Granite 4,096-token context is RETIRED. Remove `4096` from ALL Granite-related code
  after the lead: : the `service_context` / `CONTEXT` / `max_model_len` defaults, every `(4096, 131072)` allowlist, the 1,200-output ceiling tied to it, and the retained-lifecycle resume gate.
- line 53: The first run's reducer stack and prefixes are the GOLD STANDARD for ingestion (Greg, 2026-09-17)
  after the lead: : 57,027 records = 114,054 INPUT/APPLIED entries -> 7,129 gzip blocks of 16 entries (20.9x), verified in 715 s wall on GitHub run 34962256086 (parent + 3 affinity-bound workers); 19 prefixes (`sunday_20260915_package/FB/actual-prefixes/`), each seed = the top T_CTX rows by receive time and cursor, `derivable: true`.
- line 59: The native row context `T_CTX = 4096` is a provisional value
  after the lead: (its own comment says so).
- line 62: Token figures
  after the lead: : the proven packet is 92,427 input tokens at 3,262 rows (stacked_v1), leaving 38,645 output tokens.
- line 65: Native step thread count is a declared numeric identity
  after the lead: : 8, fixed for the whole run, recorded in the numeric policy.
- line 66: Launch is HOLD. No Frankie, Granite, Pod, EC2 or result-bearing action without Greg's explicit go.

### The trading rules (load-bearing — Greg, S80-S82)
- line 118: TRADE DAY ONLY, NEVER A CLOCK DAY (Greg, 2026-11-16).
  after the lead: A TRADE DAY runs from 18:00 ET the evening before to 17:00 ET on the named date, so trade day Wednesday is 18:00 ET Tuesday to 17:00 ET Wednesday.
- line 133: ONLY THE FOUR TRADE DAYS ENTER A CALCULATION (Greg, 2026-11-16, said several times).
  after the lead: Scope: the ROOT rebuild, trade days Oct 2, 3, 17 and 18, 2023.
- line 150: EVERY CALCULATION IS MADE AT THE TICK, TIMED TO THE NANOSECOND (Greg, 2026-11-18: "Definitely run it on nano ticks"; "We've gone over numerous times").
  after the lead: Rows are ticks; nothing is put on a time grid of any size before it is calculated on.
- line 159: BAD OR INCOMPLETE DATA THAT WILL NOT BE USED IS NOT SAVED (Greg, 2026-11-16).
  after the lead: Data that is wrong, or incomplete, and will not be used is not kept: not in git, not on a branch, not beside the good data "just in case".
- line 166: TRADE COST IS NOT A MARKET CONDITION (Greg, 2026-11-08).
  after the lead: No fee, slippage, maker or taker offset, fill model or any other execution assumption enters ANY research calculation, forecast or output.
- line 170: NO BITCOIN-ERA RULES. KALSHI RULES START FRESH, FOR KALSHI ONLY (Greg, 2026-11-16).
  after the lead: Every trade rule that came over from the crypto work is removed, together with the code that factored it in: fee floors, net-of-cost gates, maker and taker fill assumptions, slippage, bps cost thresholds and crypto-venue strategy rules.
- line 195: DIPOLE AND EXHAUSTION MEAN THE CRYPTO FORMULAS. DO NOT REINVENT THEM (Greg, 2026-11-23: "We should not be reinventing the wheel! The instructions should have been explicit to follow the crypto formulas. That's why we brought that part back").
  after the lead: Scope: the ROOT rebuild's renders and outputs.
- line 219: THE NATURAL GAS DIPOLE AND EXHAUSTION ARE USED FOR STRATEGY. CRYPTO DATA IS NOT IN OUR ANALYSIS OR ON THE EXCEL SHEETS (Greg, 2026-11-23: "The crypto data is not to be in our analysis or on excel sheets. The ng version of these absolutely should be used for strategy").
  after the lead: Scope: the ROOT rebuild.
- line 234: EACH TRADE INDIVIDUALLY, never average.
  after the lead: No pooled hit-rate, no mean signed-bps, no averaged coefficient — every aggregate blurs away the per-trade fingerprint that IS the predictive content.
- line 237: Per-cell always, never pool.
  after the lead: Cells = moneyness × side × velocity/lag-class × release (for level-hits); regime × city × season × bucket × swing-dir (for weather).
- line 241: The merged signal architecture:
  after the lead: catalyst (release/news) = trigger + coarse size; book imbalance + flow + exhaustion = direction + magnitude; herd breadth = continuation, whale = scalp-only.
- line 243: NYMEX is the CANARY; Kalshi is the delayed follower (Greg, S84).
  after the lead: The move happens on NYMEX/ICE first and reprices onto Kalshi seconds-to-a-minute later (futures lead, Kalshi never leads).
- line 249: Exclude the settle window
  after the lead: (the daily-settle exclusion / `SETTLE_UTC` guard) from every backtest.
- line 250: Leakage gate before ANY backtest
  after the lead: (`odcore/leakage.py`) — pre-entry context must be invariant to future trades.
- line 252: Zero synthetic trading data.
  after the lead: Ever.
- line 253: Provisional until live.
  after the lead: A backtest edge is a hypothesis; nothing is "real" until it clears live.
- line 254: Weather = Greg's spec, HANDS OFF.
  after the lead: The forecaster itself is Greg's own work; we only build the scoreboard/bridge (`kalshi_score.py`, the `(value,sigma)` bridge) and score PER REGIME vs the baseline.
- line 256: `--events` on `news_coupling_research.py` is a BASENAME
  after the lead: joined onto `--data-dir`, not a path.
- line 257: Keep `KALSHI_TRADING.md` current
  after the lead: — add new files to the top section, move superseded ones down.

### Operating discipline (cross-cutting)
- line 263: Falsification-first / Result Discipline.
  after the lead: Every claim needs a falsifiable test.
- line 267: No tent-widening on outliers.
  after the lead: When something lands outside the pattern, find the specific reason — don't loosen the test or wave it off as transient.
- line 269: Incremental validation.
  after the lead: Canary run (short) before any long/compute-heavy run; break long runs into chunks with stop gates.
- line 271: git is the source of truth.
  after the lead: Commit + push working code/docs regularly.
- line 273: No emojis / special symbols
  after the lead: in docs, commits, or anything pushed.

### Branch & data discipline (READ — recurring trap)
- line 302: MARKETS IS CODE ONLY. DATA AND RESULTS GO TO `DavisAI1974/markets-data` (Greg, repeated 2026-11-16).
  after the lead: Every data file, table, workbook, CSV/parquet/gz/tar part, render, export, receipt bundle, research result, handoff evidence and task output is committed to `markets-data` (index: its `MARKET_DATA_INDEX.md`), never to this repo.
- line 310: The stale-tip trap:
  after the lead: the harness often cuts a fresh session branch from a stale old tip (the known bad one is **S70 `3c70ff5`**).
- line 313: Canonical trunk = `claude/kalshi-s79-kickoff-ij8t9o`.
  after the lead: The GitHub Actions collectors auto-push data commits here, so it is the live rolling branch — develop and push here (pull/rebase first, the collectors commit too).
- line 316: Durable data accrues on branches, code does not:
  after the lead: `data/kalshi-bins` (live bins + consensus), `data/pyth-ticks` (Pyth futures ticks), `data/*-book` / `data/*-bins` (crypto history).
- line 319: Local/gitignored data stores:
  after the lead: `data/kalshi_hist_trades/`, `data/pyth_ticks/`, `data/kalshi/`, `data/level_hits_*.json`.
- line 321: Workflows (kept, on the trunk):
  after the lead: `.github/workflows/kalshi_collectors_durable.yml` (6h), `pyth_collector_durable.yml` (6h).

## 3. WHAT NEEDS HIS GO

The sentence of CLAUDE.md that names what is still on Greg's go (line wraps joined by one space):
- CLAUDE.md line 39: Still on Greg's go, each with its budget: a run of the swarm, a run of the token test, switching Frankie's input, dispatching a loop, reading the documents not read yet, any paper run.

Every heading of the sheet (to-questionnaire-what-only-greg-can-say.md) under its STILL HIS and ADDED parts, word for word, each with its line number in the sheet:
- sheet line 42: Tickets 07 and 08: three rule documents and the first decider's ground read into the graph (about 1.2 million and 200,000 tokens on Haiku)?
- sheet line 46: Ticket 28: the 97 unread documents read into claims (about 16 million tokens on Haiku), or leave them?
- sheet line 50: Ticket 10: the refute wave on the first claims (Opus), once they are registered and challenged?
- sheet line 54: Ticket 16: take out the three `aws-*` agent files and the `aws-mcp` entry?
- sheet line 58: Ticket 22: the loop's first start, and the figure it is steered by?
- sheet line 62: Ticket 29: who makes the gold set the readers are measured against?
- sheet line 66: Ticket 36: Frankie's own events as the trigger: now, or after the test?
- sheet line 70: Ticket 42: the gate for a paced or live run on a GitHub runner: build it?
- sheet line 74: The auditor's row for each run made by a command with no model, and the auditor agent called once at a close on the rows that differ (the retro, `RETRO_20261124_SESSION26.md`, item 2)?
- sheet line 82: The 20 columns of the crypto and ng program's own trades: kept out of BOTH the packet and the afterwards layer (your "observation and verification only"), or kept in the afterwards layer for learning?
- sheet line 86: Three `trade-legs-6pm-to-8pm` tables are on the 10-02 and 10-17 daily branches only, and one test index on 10-02 only ("They should have same columns on each day"): make them for the other trade days, or leave them as one-off tables that no decider is given?
- sheet line 90: `root/dipole_peaks.py` may put a polarity Native wrote only on its later closing line onto the earlier recognized line and into the per-tick counts (read in the code; NOT checked on the data): may a reviewer check it against Native's stored record for the four trade days?
- sheet line 96: The platform's `inputs.py` imports `LEAN_NS` and `LINE_NS` (the 60 and the 20 seconds) from `crypto_ng.tick`, beside `reads` and `line`. Your rule names only the two functions. Allow those two constants as well (they are the formulas' own spans, so the platform cannot drift from them), or not?
- sheet line 100: Seven of the platform's unit checks still use stand-in book and message values (three book checks, two window checks, two series checks): no kept record holds a whole book or raw messages. May those checks READ a few real messages and one whole book from the stored tape of one of the four trade days (read only, nothing through the engine), or do they stay as marked stand-ins?
- sheet line 104: The first decider (`decider_v1`) uses the figure [figure deleted] for a strong divergence, which comes from the crypto research. Keep it as the starting figure, or is the figure yours to give?
- sheet line 110: Ticket 46's last step, the consolidation run on the real graph: all 2,694 claims of 15 reads are "not yet"; the candidate pairs to be read come to 16,057 (7.9 MB, about two million tokens of reading on Sonnet); the hand pass of 2026-11-24 found 32 links. Run that read as it is, or first have a builder narrow the candidate rule (the reviewer found it reaches 22 of the 32 and floods the rest), then run it?
- sheet line 114: Ticket 13 asks that every builder show its diff and wait for the main session's go. Every builder brief since the twenty-fifth session has said "the brief is the go", each change pushed as a commit marked PROPOSED and read by the reviewer afterwards, and today you said builders are not to stop. Keep it that way and close ticket 13 as answered by that, or go back to diff first?
- sheet line 120: The platform's workflow runs its job only when YOU press the button (its line asks that the person who started it is DavisAI1974, on a first attempt). You asked whether you can set things up so Claude does the workflow. Claude has a tool that can try to start a workflow and has not used it, because that line is your rule. May Claude try to start a run itself when you have given a go for that run (a go file in git, as now)? If GitHub does not count Claude's start as yours the job is skipped and nothing runs; making it count would mean changing that line, which is also yours to say.
- sheet line 124: The graph's file of agent runs (`graph/nodes/AgentRun.jsonl`) holds repeated lines: until today's fix, every load wrote every earlier revision of a run again. Nothing it says is wrong; it is longer than it should be. Take the repeated lines out (a deletion, so it is yours to say), or leave them?
- sheet line 128: Seven pairs the reviewer judged true (a later line standing over an earlier one) were refused by the graph's own order rule: both lines are of 2026-11-24, in two different files, and the rule reads their order the other way. Leave them refused, or may a link be made by hand for each with the reviewer's reason written on it?
- sheet line 132: Ticket 32's test asks a fresh agent "the 15 questions". They were never written down: only their topics are on record, and the two earlier tests' transcripts were not kept. The next session writes them into git from the topics on record. If fewer than 15 can be recovered, do you want to name the missing ones, or is the recovered list the test?
- sheet line 144: The graph the follower wrote at the one run for ticket 43 is kept on its own branch (`graph-follow/7be0085aaafd44478039048fdbc87512`: 923 orders, 902 fills, their links, one trial line). Bring it into the real graph, or leave it on its branch as the run's evidence?
- sheet line 147: Two columns of the crypto and ng sheet, `onset_read_20s` and `exhaustion_20s_at_start`, are values of the 20-second line (a strategy input by your rule), but they sit among the program's own 20 trade columns, which go to neither the packet nor the afterwards layer. Give those two to the decider, or leave them with the program's own?

## SIZE

The page above this line: 20057 characters, 5015 estimated tokens (the graph's own estimate: characters divided by 4, rounded up).
