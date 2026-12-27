### W0517 | MK:.claude/agents/builder.md | line 8 | characters 0 to 99 of 99
You are the builder for DavisAI Markets (Frankie / BOSS / ROOT rebuild). You implement the plan you

### W0518 | MK:.claude/agents/builder.md | line 25 | characters 0 to 79 of 79
  Calculations live in `root/calcs/`, receive ticks only through `root/tape.py`

### W0519 | MK:.claude/agents/frankie-performance-auditor.md | line 3 | characters 0 to 333 of 333
description: Read-only, evidence-first audit of Frankie compute, I/O, checkpointing, reuse, and compute cost (RunPod Pod, GitHub runners, model API tokens; AWS is not available). Use when asked to find measurable runtime or cost improvements without changing scientific calculations or live jobs. Not an execution or code-edit agent.

### W0520 | MK:.claude/agents/frankie-performance-auditor.md | line 23 | characters 0 to 379 of 379
4. For the current ROOT rebuild, only trade days 2023-10-02, 2023-10-03, 2023-10-17, and 2023-10-18 enter research/strategy calculations. Each trade day runs 18:00 ET on the preceding evening to 17:00 ET on the named date. Outside data may seat the continuous order book only. The 17:00-18:00 ET halt does not become a trade day. Any different use requires Greg's prior decision.

### W0521 | MK:.claude/agents/reviewer.md | line 8 | characters 0 to 99 of 99
You are the reviewer for DavisAI Markets (Frankie / BOSS / ROOT rebuild). You are called rarely and

### W0522 | MK:.claude/agents/scout.md | line 8 | characters 0 to 100 of 100
You are the scout for DavisAI Markets (Frankie / BOSS / ROOT rebuild). You locate; you do not judge.

### W0523 | MK:.claude/agents/scout.md | line 42 | characters 0 to 82 of 82
- Calculations live in `root/calcs/` and receive ticks only through `root/tape.py`

### W0524 | MK:.claude/skills/experiment-orchestrator/SKILL.md | line 48 | characters 0 to 93 of 93
- **Monday calc export** (read-only on the root, no model call, hard links so no extra disk):

### W0525 | MK:.claude/skills/experiment-orchestrator/SKILL.md | line 49 | characters 0 to 131 of 131
  `frankie_box_export_calcs.sh CODE_ROOT=<staged> WORK=/opt/frankie-box/work/monday-calculations/<root>/work DAY=20211004 CYCLE=00`

### W0526 | MK:.claude/skills/full-run-orchestrator/SKILL.md | line 56 | characters 0 to 87 of 87
Already done for day 20211004 - do NOT redo: ingest (gold standard), ROOT calculations,

### W0527 | MK:.claude/skills/full-run-orchestrator/SKILL.md | line 83 | characters 0 to 93 of 93
- `frankie_box_progress.sh CODE_ROOT=... DIRECTORY=<run root>` (add `RESOURCE_METRICS=1`), or

### W0528 | MK:AGENTS.md | line 25 | characters 0 to 110 of 110
- In code: calculations receive ticks only through `root/tape.py` `for_calculations()`, live in `root/calcs/`,

### W0529 | MK:BUILD_STATUS_NG_LIVE.md | line 3 | characters 0 to 39 of 39
Branch: `chatgpt/rt-ng-mbp10-collector`

### W0530 | MK:BUILD_STATUS_NG_LIVE.md | line 16 | characters 0 to 65 of 65
- HTMX desk at `127.0.0.1:8091`, wired to live feed/depth health.

### W0531 | MK:BUILD_STATUS_NG_LIVE.md | line 33 | characters 0 to 51 of 51
MARKETS_CODE_BRANCH=chatgpt/rt-ng-mbp10-collector \

### W0532 | MK:CLAUDE.md | line 209 | characters 0 to 75 of 75
rerouted git->S3, NWS-hourly RT collector built (need Greg's 3 GH secrets).

### W0533 | MK:CLAUDE.md | line 255 | characters 0 to 115 of 115
- **ONLY THE FOUR TRADE DAYS ENTER A CALCULATION (Greg, 2026-11-16, said several times).** Scope: the ROOT rebuild,

### W0534 | MK:CLAUDE.md | line 265 | characters 0 to 111 of 111
  did to the book is on the row). Calculation modules live in `root/calcs/` and may not read the tape or open a

### W0535 | MK:CLAUDE.md | line 573 | characters 0 to 110 of 110
  Mondays re-downloaded clean; box at ~Oct. (6) NYMEX-forward workflow git->S3 + NWS-hourly RT collector (need

### W0536 | MK:KALSHI_TRADING.md | line 9 | characters 0 to 89 of 89
> 3. **Through the day** — if RT NYMEX ISN'T TRACKING the loaded forecast, FIND A NEW ONE

### W0537 | MK:KALSHI_TRADING.md | line 102 | characters 0 to 123 of 123
- `.github/workflows/nws_hourly_collector_durable.yml` — NEW RT NWS-hourly collector (trailing-2-months --overwrite -> S3).

### W0538 | MK:KALSHI_TRADING.md | line 117 | characters 0 to 111 of 111
- `event_move_baseline.py` — `load_cont_day(root, day, source="s3"|"local")` + `normalize_mbp10_row` (the JOB 2

### W0539 | MK:KICKOFF_2026-07-15_S94.md | line 38 | characters 0 to 117 of 117
no trade cost in any calculation; exclude settle window; zero synthetic; provisional-until-live; git = CODE, S3 = ALL

### W0540 | MK:NEW_SESSION_HANDOFF_BLIND_FORECASTER_2026-07-21.md | line 217 | characters 0 to 44 of 44
- Real-time behind-the-meter solar estimate.

### W0541 | MK:NEW_SESSION_HANDOFF_BLIND_FORECASTER_2026-07-21.md | line 391 | characters 0 to 77 of 77
**Important:** use the real-time crossing event, not the final realized peak.

### W0542 | MK:SESSION_HANDOFF_2026-07-12_S81.md | line 45 | characters 0 to 85 of 85
  One event so far — the live feed gives the per-contract distribution of the window.

### W0543 | MK:SESSION_HANDOFF_2026-07-13_S87.md | line 40 | characters 0 to 102 of 102
Forecast the intraday NYMEX (canary) TRADE-CURVE shape; use RT-vs-forecast tracking as the HOLD-LENGTH

### W0544 | MK:SESSION_HANDOFF_2026-07-13_S87.md | line 56 | characters 0 to 105 of 105
  (~$154 real). Year gz ~400MB on the branch (~13x). MBO stays off. Live feed ($179/mo) = a go-live cost.

### W0545 | MK:SESSION_HANDOFF_2026-07-13_S87.md | line 69 | characters 0 to 80 of 80
   day before, recalc in the morning, re-match mid-session if RT stops tracking.

### W0546 | MK:SESSION_HANDOFF_2026-07-14_S91.md | line 13 | characters 0 to 390 of 390
- **`pull_year_mbp10.py --weekly` (NEW, committed 2a484c5):** week-at-a-time — 53 fresh per-week Databento batch jobs, per-week S3 publish, **marker-based resume** (`nymex_cont/_done/{root}_{ws}.done` written ONLY on a clean upload). Smaller jobs clear Databento's queue faster; finer resume. **The pace-setter is Databento's batch queue**, not our compute (jobs sit `queued` then process).

### W0547 | MK:SESSION_HANDOFF_2026-07-14_S91.md | line 29 | characters 0 to 36 of 36
## EXECUTION / GOING LIVE (Greg S91)

### W0548 | MK:SESSION_HANDOFF_2026-07-14_S92.md | line 28 | characters 0 to 101 of 101
    The real-time $350 CROSSING is a 92% "ride it" event. (The pooled 94% survived averaging = real.)

### W0549 | MK:SESSION_HANDOFF_2026-07-14_S92.md | line 92 | characters 0 to 109 of 109
- **`nws_hourly_collector_durable.yml` NEW** — RT hourly NWS collector (historical is already complete on S3:

### W0550 | MK:SESSION_HANDOFF_2026-07-14_S93.md | line 72 | characters 0 to 115 of 115
gate + blind wall; no trade cost in any calculation; exclude settle window; zero synthetic; provisional-until-live;

### W0551 | MK:SESSION_HANDOFF_2026-07-15_S84.md | line 62 | characters 0 to 100 of 100
and hogging runners, holding up the live Kalshi/Pyth collectors. Root cause: they scheduled from ONE

### W0552 | MK:SESSION_HANDOFF_2026-07-15_S84.md | line 78 | characters 0 to 98 of 98
3. **Pyth live tape** — a send_later check is armed for **2026-07-13 01:45 UTC** (bound to the S84

### W0553 | MK:deploy/aws/README_FREE_DATA.md | line 9 | characters 0 to 84 of 84
MARKETS_CODE_BRANCH=chatgpt/rt-ng-mbp10-collector bash deploy/aws/install-free-ng.sh

### W0554 | MK:research/kalshi/EVENT_STATE_DESIGN_S86.md | line 42 | characters 0 to 107 of 107
   - **Concurrent (real-time / ongoing)** — a shock unfolding NOW (a storm at landfall) plus the PERSISTENT

### W0555 | MK:research/kalshi/EVENT_WEIGHT_STUDY.md | line 188 | characters 0 to 298 of 298
**RELEASE/LEADING** — ERCOT `ercot.com/api/1/services/read/dashboards/fuel-mix.json` (200), PJM DataMiner2 `dataminer2.pjm.com` (200), MISO RT broker (200) — all **free, reachable**; RT load/price + weather drive spike probability. **CONSENSUS** — ISO day-ahead forecast load & DA LMP (same hosts).

### W0556 | MK:research/kalshi/FORECASTER_RUNBOOK_S93.md | line 14 | characters 0 to 68 of 68
watches the live tape and suggests adjustments. We follow the coach.

### W0557 | MK:research/kalshi/FORECASTER_RUNBOOK_S93.md | line 25 | characters 0 to 103 of 103
- **ride.magnitude_staircase** — the $350 crossing = a 92% "keep riding" event; $500 = 100%. Real-time.

### W0558 | MK:research/kalshi/FORECAST_AGENT_DESIGN_S87.md | line 9 | characters 0 to 106 of 106
Turn our pieces into a forecast of the intraday TRADE CURVE (the NYMEX path shape), and use RT-vs-forecast

### W0559 | MK:research/kalshi/FORECAST_AGENT_DESIGN_S87.md | line 90 | characters 0 to 109 of 109
- **The application** = the RT-vs-forecast tracking error becomes the hold-length modulator in `lag_join.py`.

### W0560 | MK:research/kalshi/FORECAST_AGENT_DESIGN_S87.md | line 92 | characters 0 to 79 of 79
  day before, recalc in the morning, re-match mid-session if RT stops tracking.

### W0561 | MK:research/kalshi/FORECAST_AGENT_DIRECTIVE_S88.md | line 14 | characters 0 to 104 of 104
real-time-vs-forecast tracking as the HOLD-LENGTH signal (ride the long legs, cut the chop; the forecast

### W0562 | MK:research/kalshi/FORECAST_AGENT_DIRECTIVE_S88.md | line 187 | characters 0 to 102 of 102
- The RT-vs-forecast tracking error becomes the HOLD-LENGTH modulator in `research/kalshi/lag_join.py`

### W0563 | MK:research/kalshi/FRANKIE_INDEPENDENT_SCIENTIFIC_VERIFIER_PLAN.md | line 16 | characters 0 to 421 of 421
- For the current ROOT rebuild, **research/strategy calculations use only trade days 2023-10-02, 2023-10-03, 2023-10-17, 2023-10-18**: 18:00 ET preceding evening through 17:00 ET named date. Outside data is permitted only to seat the continuous weekly order book. The 17:00-18:00 ET halt is retained as context, never used as an extra research day. Any other outside-data use requires Greg's decision before construction.

### W0564 | MK:research/kalshi/NG_BEHAVIOR_KNOWLEDGE.md | line 34 | characters 0 to 100 of 100
  usable as a real-time continuation event ("it's big now -> ride it"). Pinpoint the WHEN per-event.

### W0565 | MK:research/kalshi/NG_BEHAVIOR_KNOWLEDGE.md | line 61 | characters 0 to 105 of 105
  Reproduces + sharpens "big legs hold" with exact real-time thresholds. Exemplars: 07-03 idx=17768 $1060

### W0566 | MK:research/kalshi/NG_BEHAVIOR_KNOWLEDGE.md | line 104 | characters 0 to 108 of 108
  those to a REAL-TIME RUNNING TRACK (does turn_far_thinning cross from negative/replenish to positive/eaten

### W0567 | MK:research/kalshi/NG_BEHAVIOR_KNOWLEDGE.md | line 119 | characters 0 to 105 of 105
  NOWCASTS — the highest-value next build is the from-flat FORECAST + a real-time running turn track; and

### W0568 | MK:research/kalshi/NYMEX_CANARY_NOTES_S84.md | line 21 | characters 0 to 104 of 104
  CME. So track **Pyth RT alongside CME/Databento** and measure the **CME−Pyth divergence in the 5PM-EDT

### W0569 | MK:research/kalshi/NYMEX_CANARY_NOTES_S84.md | line 82 | characters 0 to 55 of 55
  limitation of HISTORICAL backfill, not the live feed.

### W0570 | MK:research/kalshi/NYMEX_CANARY_NOTES_S84.md | line 121 | characters 0 to 101 of 101
**New source hierarchy:** Databento = PRIMARY historical (true tick, incl. NG). Pyth = free LIVE feed

### W0571 | MK:research/kalshi/adaptive_wavepacket_20261108/CCODE_MIGRATION_IN_PROGRESS_HANDOFF_20261108.md | line 66 | characters 0 to 492 of 492
Markets root contains `_info_dipole_*` studies, `news_coupling_research.py`, `news_dipole_replay.py`, `markets_adapter.py` and extensive `research/kalshi/frankie_boss/` and associated market pipeline modules. Review those and their current identities, but do not assume the isolated BuildMap source is intended to replace them. We are transferring the work into a **separate subtree** precisely to preserve both code histories without name collisions. Later reconciliation is a separate task.

### W0572 | MK:research/kalshi/adaptive_wavepacket_20261108/CODEX_HANDOFF_NG_20261108.md | line 188 | characters 0 to 108 of 108
fingerprints, never means. No trade cost in any calculation. Provisional until live. Launch is HOLD. Nothing

### W0573 | MK:research/kalshi/adaptive_wavepacket_20261108/MIGRATION_COMPLETE_VERIFICATION_20261108.md | line 42 | characters 0 to 111 of 111
imported package and any Markets or Frankie calculation; integration readiness; production or live-data safety.

### W0574 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/NEXT_CHAT_HANDOFF.md | line 129 | characters 0 to 249 of 249
- Computed JS import paths no longer create literal-prefix connections; HTML/CSS root asset URLs resolve query/fragment suffixes. Filtered cards leave keyboard navigation, gap selection reveals its piece, and the inspector marks ownership conflicts.

### W0575 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/adaptive_locality/README.md | line 208 | characters 0 to 96 of 96
- No merge, deploy, live ingestion, production job scheduling or automatic calculation skipping.

### W0576 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/docs/ADAPTIVE_LOCALITY_CLAUDE_CODE_REVIEW_HANDOFF_20261108.md | line 10 | characters 0 to 266 of 266
- **Forbidden without separate explicit authorization:** merging PR, deploying, connecting Frankie/AWS/Search/30-day ingestion or live BuildMap, starting cloud resources, running native scientific calculations, discarding observations or suppressing scientific work.

### W0577 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/docs/ADAPTIVE_LOCALITY_CLAUDE_CODE_REVIEW_HANDOFF_20261108.md | line 36 | characters 0 to 423 of 423
- BuildMap trial: `buildmap_trial.py` plus `tests/adaptive-locality-buildmap-trial.test.js` and `.github/workflows/adaptive-locality-buildmap-trial.yml`: **separate disposable-source inspection only**, seven observed static source edges, eight unverified review gates, zero incorrect verified/live claims, zero modifications or calculation elimination. Kept for navigation value only; NO native BuildMap runtime connection.

### W0578 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/docs/ADAPTIVE_LOCALITY_COUPLING_GEOMETRY_HANDOFF_20261108.md | line 13 | characters 0 to 395 of 395
Continue the standalone Adaptive Locality mathematical engine until independently ready. Keep ALL work on the separate branch. Do not connect to Frankie, AWS, Search, 30-day ingestion, or live BuildMap; do not merge, deploy, start machines, alter production, or eliminate scientific calculations. Continue without asking permission for every step, but respect explicit integration authorization.

### W0579 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/docs/ADAPTIVE_LOCALITY_NEXT_CHAT_DROPIN_20261108.md | line 54 | characters 0 to 521 of 521
Recheck actual HEAD, CI and branch before edits. Continue geometric dipole diagnostics and independent mathematical controls. Preserve every original observation, outlier, rank-deficient result and causal/directional identity; unresolved findings enter durable research holds, never get discarded or averaged. No scientific calculation suppression. Do not connect, merge, deploy, touch Frankie/AWS/Search or live BuildMap. Proceed with isolated code/tests, record honest scientific limits, commit/push to the same branch.

### W0580 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/docs/ADAPTIVE_LOCALITY_STANDALONE_ACCEPTANCE_20261108.md | line 3 | characters 110 to 840 of 840
APTIVE_LOCALITY_INDEPENDENT_DIAGNOSTICS_20261108.md). This supersedes historical test counts and the older coupling handoff for the new work. At code checkpoint `398e62f0a8b594757fd2e743e3381a98c24a4fa8`, isolated GitHub Actions [42459918493](https://github.com/DavisAI1974/BuildMap/actions/runs/42459918493) passed **87 tests across Python 3.11/3.12/3.13**. The optional BuildMap scratch scanner [42459917897](https://github.com/DavisAI1974/BuildMap/actions/runs/42459917897) passed **1 test** (7 observed static source connections, 8 retained/unverified gates, zero altered source files or suppressed calculations). Documentation updates have advanced HEAD; recheck newer CI. **No merge/deployment/live integration authorized.**

### W0581 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/docs/ROADMAP_REVIEW_20261021.md | line 54 | characters 0 to 601 of 601
Validation: **143/143 Node tests pass on Node 24.19.0**, with Python 3.12.14. **14/14 scoped Chromium 154.0.8037.57 browser checks pass**, with no page errors. These cover navigation, escaped input, 390px layout, free inventory return, offline export without API/assets/polling, live source/receipt refresh, parse failures, rolling coverage, declared stages, reported job/pair counters/comparisons, explicit scan coverage and runtime-to-calculation navigation. The browser driver is `.buildmap/workflow-browser-check.mjs`; Playwright is separately provisioned, not a product dependency. Example rerun:

### W0582 | MK:research/kalshi/adaptive_wavepacket_20261108/buildmap_source_snapshot/docs/ROADMAP_REVIEW_20261021.md | line 73 | characters 0 to 422 of 422
The two requested follow-ups are included: a project-wide scan-coverage panel names unreviewed/excluded Python and files outside the risk adapter, and optional runtime calculation references navigate to captured declarations. Ambiguous/stale explicit references never guess or fall back; stale hashes disable comparisons and navigation. These remain general-purpose features with synthetic/live/export regression coverage.

### W0583 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/NEXT_CHAT_HANDOFF.md | line 129 | characters 0 to 249 of 249
- Computed JS import paths no longer create literal-prefix connections; HTML/CSS root asset URLs resolve query/fragment suffixes. Filtered cards leave keyboard navigation, gap selection reveals its piece, and the inspector marks ownership conflicts.

### W0584 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/adaptive_locality/README.md | line 208 | characters 0 to 96 of 96
- No merge, deploy, live ingestion, production job scheduling or automatic calculation skipping.

### W0585 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/docs/ADAPTIVE_LOCALITY_CLAUDE_CODE_REVIEW_HANDOFF_20261108.md | line 10 | characters 0 to 266 of 266
- **Forbidden without separate explicit authorization:** merging PR, deploying, connecting Frankie/AWS/Search/30-day ingestion or live BuildMap, starting cloud resources, running native scientific calculations, discarding observations or suppressing scientific work.

### W0586 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/docs/ADAPTIVE_LOCALITY_CLAUDE_CODE_REVIEW_HANDOFF_20261108.md | line 36 | characters 0 to 423 of 423
- BuildMap trial: `buildmap_trial.py` plus `tests/adaptive-locality-buildmap-trial.test.js` and `.github/workflows/adaptive-locality-buildmap-trial.yml`: **separate disposable-source inspection only**, seven observed static source edges, eight unverified review gates, zero incorrect verified/live claims, zero modifications or calculation elimination. Kept for navigation value only; NO native BuildMap runtime connection.

### W0587 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/docs/ADAPTIVE_LOCALITY_COUPLING_GEOMETRY_HANDOFF_20261108.md | line 13 | characters 0 to 395 of 395
Continue the standalone Adaptive Locality mathematical engine until independently ready. Keep ALL work on the separate branch. Do not connect to Frankie, AWS, Search, 30-day ingestion, or live BuildMap; do not merge, deploy, start machines, alter production, or eliminate scientific calculations. Continue without asking permission for every step, but respect explicit integration authorization.

### W0588 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/docs/ADAPTIVE_LOCALITY_NEXT_CHAT_DROPIN_20261108.md | line 54 | characters 0 to 521 of 521
Recheck actual HEAD, CI and branch before edits. Continue geometric dipole diagnostics and independent mathematical controls. Preserve every original observation, outlier, rank-deficient result and causal/directional identity; unresolved findings enter durable research holds, never get discarded or averaged. No scientific calculation suppression. Do not connect, merge, deploy, touch Frankie/AWS/Search or live BuildMap. Proceed with isolated code/tests, record honest scientific limits, commit/push to the same branch.

### W0589 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/docs/ADAPTIVE_LOCALITY_STANDALONE_ACCEPTANCE_20261108.md | line 3 | characters 110 to 840 of 840
APTIVE_LOCALITY_INDEPENDENT_DIAGNOSTICS_20261108.md). This supersedes historical test counts and the older coupling handoff for the new work. At code checkpoint `398e62f0a8b594757fd2e743e3381a98c24a4fa8`, isolated GitHub Actions [42459918493](https://github.com/DavisAI1974/BuildMap/actions/runs/42459918493) passed **87 tests across Python 3.11/3.12/3.13**. The optional BuildMap scratch scanner [42459917897](https://github.com/DavisAI1974/BuildMap/actions/runs/42459917897) passed **1 test** (7 observed static source connections, 8 retained/unverified gates, zero altered source files or suppressed calculations). Documentation updates have advanced HEAD; recheck newer CI. **No merge/deployment/live integration authorized.**

### W0590 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/docs/ROADMAP_REVIEW_20261021.md | line 54 | characters 0 to 601 of 601
Validation: **143/143 Node tests pass on Node 24.19.0**, with Python 3.12.14. **14/14 scoped Chromium 154.0.8037.57 browser checks pass**, with no page errors. These cover navigation, escaped input, 390px layout, free inventory return, offline export without API/assets/polling, live source/receipt refresh, parse failures, rolling coverage, declared stages, reported job/pair counters/comparisons, explicit scan coverage and runtime-to-calculation navigation. The browser driver is `.buildmap/workflow-browser-check.mjs`; Playwright is separately provisioned, not a product dependency. Example rerun:

### W0591 | MK:research/kalshi/adaptive_wavepacket_20261108/working_tree/docs/ROADMAP_REVIEW_20261021.md | line 73 | characters 0 to 422 of 422
The two requested follow-ups are included: a project-wide scan-coverage panel names unreviewed/excluded Python and files outside the risk adapter, and optional runtime calculation references navigate to captured declarations. Ambiguous/stale explicit references never guess or fall back; stale hashes disable comparisons and navigation. These remain general-purpose features with synthetic/live/export regression coverage.

### W0592 | MK:root/DECLARED_CONSTANTS.md | line 256 | characters 0 to 116 of 116
Every number of the CALCULATION is the July crypto calculation's own and lives outside ROOT, in `crypto_ng/tick.py`,

### W0593 | MK:tools/README_AGENT_PROGRAM.md | line 39 | characters 0 to 254 of 254
| 4b. Filling it, no model | `ingest_agent_runs.py`, `ingest_det.py`, `ingest_platform.py`, `rule_versions.py` | `python3 -m tools.kgraph.ingest_det` (trade days, manifests, ROOT calc receipts, dipole events, peaks, renders) and the others the same way |

### W0594 | PTP:AGENTS.md | line 5 | characters 0 to 349 of 349
Use real purchased data in every strategy check. Preserve the independent versioned rules, source-message references and the named trade-day calendar. Keep the ROOT calculation sources aligned with their upstream versions in DavisAI1974/Markets. A paper run requires Greg's explicit go. The verification workflow never dispatches the paper workflow.

### W0595 | PTP:README.md | line 5 | characters 0 to 349 of 349
This repository holds the platform code and the ROOT and crypto calculation modules it imports. Purchased tape and run receipts live in [markets-data](https://github.com/DavisAI1974/markets-data). The strategy definitions retain links to their original findings there. GitHub Actions handles verification and Greg's manually approved paper sessions.

### W0596 | PTP:docs/platform/HANDOFF.md | line 41 | characters 0 to 291 of 291
**24 · Real-time phone view.** The default page follows the latest run, including after a stop. A run selected from history stays pinned. The draft adds earlier-event paging, visible run-wide status under strategy filters and concurrent Render and Git delivery. Hosted delivery remains open.

### W0597 | PTP:docs/platform/NAUTILUSTRADER_COVERAGE.md | line 5 | characters 0 to 996 of 996
The Databento adapter loads DBN and subscribes to live MBO. The native L3 book maintains orders by ID. The strategy API supports shared backtest and live code. The sandbox execution client supplies a simulated exchange with configurable fill assumptions. These capabilities let us reuse the market engine while keeping the original feed, ROOT decision evidence and Greg's pricing policy under project control. [Databento adapter](https://github.com/nautechsystems/nautilus_trader/blob/v1.231.0/docs/integrations/databento.md) · [Order book](https://github.com/nautechsystems/nautilus_trader/blob/v1.231.0/docs/concepts/order_book.md) · [Strategies](https://github.com/nautechsystems/nautilus_trader/blob/v1.231.0/docs/concepts/strategies.md) · [Sandbox execution](https://github.com/nautechsystems/nautilus_trader/blob/v1.231.0/nautilus_trader/adapters/sandbox/execution.py) · [Fill models](https://github.com/nautechsystems/nautilus_trader/blob/v1.231.0/docs/concepts/backtesting/fill-models.md)

### W0598 | PTP:docs/platform/NAUTILUSTRADER_COVERAGE.md | line 17 | characters 0 to 177 of 177
| 9 | Second ROOT alongside original | Custom strategy and data components | The strategy adapter uses the project's ROOT calculations. Upstream has no Greg-specific formulas. |

### W0599 | PTP:docs/platform/NAUTILUSTRADER_COVERAGE.md | line 32 | characters 0 to 147 of 147
| 24 | Real-time phone page | Event/message bus | The relay and phone HTML stream journal events. End-to-end delivery requires a configured host. |

### W0600 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 11 | characters 0 to 118 of 118
- [ ] **1.** Paper trades natural gas futures (and their options later) on a live feed. No real money, no real orders.

### W0601 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 43 | characters 679 to 1511 of 1511
through the quote can be cancelled unfilled. (d) An order decided at a trade record is priced from the book before that print's own fills are taken out, and an unsided print is never passed to the matcher, so a resting post gets no trade from it. (e) A close that does not fill is not tried again before the stop. (f) At the event budget a close can be skipped and left to the flatten. (g) One matching engine serves all of a manager's parent trades and all of one CL rule's own trades, so two opens of one rule at the same record take from the same displayed size. (h) CL01 to CL15 get no "not scored" mark when one side of the book is empty; that does not occur on the four trade days and can on a live feed. (i) How often CL16 and CL17 fire on the purchased tape (trade records with no side) is counted nowhere in the repository.

### W0602 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 65 | characters 525 to 1337 of 1337
d, the Sunday start-up clear; the vendor's restatement at each later UTC file compared and never applied, a difference stopping the run; nothing reset at midnight UTC; a resting order keeps its place across the boundary; every record of the 5 pm to 6 pm hour and of the settlement window processed by all three. Two adjustments made in draft: (1) when an order's size is raised at the same price, the matcher now sends it to the back of its line as ROOT does. Before, the matcher kept its place, because NautilusTrader's update replaces an order where it stands (read in its `orderbook/level.rs`). This changes the matcher's book and so can change a paper fill. (2) The mirror is now checked against ROOT's book at every UTC date change on a captured or live stream too; before, only the archive path checked it.

### W0603 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 67 | characters 10 to 860 of 860
not changed.** (a) FOR GREG: a book clear that arrives after the Sunday start-up empties all three books and the run carries on with no mark. Whether that should stop the run is asked of him. (b) A resting paper order's place in the queue is NautilusTrader's estimate, not its place in the line: the size ahead of it falls only on trades at its price, and any full cancel at that price sets it to nothing. That is upstream's queue model. (c) A live run started mid-week asks Databento for the week from Sunday at midnight UTC on every connection and has no other way to seat the book. Whether Databento replays that far back could not be read. (d) Nothing compares a rule's matching-engine book with ROOT's. (e) The week's first record must fall on the UTC Sunday; there is no holiday calendar, and a week that reopens on a Monday evening is refused.

### W0604 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 71 | characters 119 to 864 of 864
ld that a book clear arriving mid-week empties the books. Counted on the seven stored tape files, each read record by record (no platform code ran): every file holds exactly one clear record, and it is the file's first record. On the two Sunday files (October 1 and 15) it carries no snapshot flag: the exchange's own start-up. On the five other files it carries the vendor's snapshot flag: the opening of the vendor's UTC file, which the code compares with the carried book and never applies. No clear follows a file's first record on any of the seven. So on the stored tape the book is already retained through every boundary it meets, and the silent emptying cannot happen there. It can on a true live feed, where nothing marks a restatement.

### W0605 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 73 | characters 0 to 748 of 748
  **The way to retain the book through a reset on a live feed. Not built.** In `feed.py`, beside the comparison that exists, and not in ROOT: when a clear arrives after the week's first record, hold all three books as they are; read the snapshot-flagged records that follow as a restatement, not as new orders; keep every order the restatement names again, with its place in line and its times (ROOT already refuses an add for an order it holds, and says so in a note); add the orders the book did not know; take out the orders the restatement no longer names; write one marked row saying how many of each, and tell the phone. It is not built because no stored record of such a reset exists to build it on, and nothing made up may stand in for one.

### W0606 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 75 | characters 0 to 140 of 140
- [ ] **7.** Everything the feed sends is recorded whole, as it arrives, with our receive time in nanoseconds. Raw, nothing dropped. DECIDED

### W0607 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 85 | characters 0 to 362 of 362
  **On the stored tape there is no gap (Claude, November 24).** The gap between checkpoints belongs to recording a live feed. A run of the stored tape has no recorder and no checkpoint: the tape is already stored whole. What such a run writes itself, its journal and the time it released each record, is pushed with each order and fill and each minute (item 25).

### W0608 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 93 | characters 0 to 206 of 206
- [ ] **9.** A SECOND VERSION OF ROOT does the live calculations. It sits beside ROOT, never replaces it, and uses ROOT's own calculation code so live and historical numbers come from the same math. DECIDED

### W0609 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 95 | characters 0 to 332 of 332
  **Built in draft.** Archive replay and the live capture both feed the same strategy input adapter from the weekly book. Start and final receipts now fingerprint the shared calculation adapter, crypto formula, ROOT quote runs, legs, book and calendar. ROOT itself stays intact. Live evidence depends on the authorized run under #1.

### W0610 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 97 | characters 0 to 151 of 151
  **In progress.** The strategy adapter uses ROOT calculations on replay. PR 5 feeds captured MBO through the same session. Live operation is unproven.

### W0611 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 99 | characters 0 to 753 of 753
  **Claude's review, November 24, on Greg's word to finish what was open. Read from the code; nothing run, nothing changed.** [The report](https://github.com/DavisAI1974/markets-data/blob/ccr-39e0401c-g5omlm/tasks/family-research-20261022/research-union-current/paper-trading-20261123/review-20261124/run60-item1-9-live-run-path.md) What it found in place: quote runs, legs, the calendar and the book are ROOT's own functions and classes, called as they are; `root/` and `crypto_ng/` are not changed by this branch, and their files are byte for byte those of the Markets checkout the session holds; the two windows are the declared 60 and 20 seconds, read at each tick's own receive nanosecond with no time grid; no mid price is formed on the live path.

### W0612 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 103 | characters 0 to 527 of 527
  **Open, not changed.** (a) When one side of the book is empty the live path starts the quote runs afresh and records nothing; ROOT stops with an error on such a tick. None occurs on the four trade days. (b) The best bid and ask that feed every calculation are read from the NautilusTrader mirror, not from ROOT's own book; the two are now checked against each other at every UTC date change (item 6). (c) The trade-day gate is written out again in `feed.py` and not called from `root/tape.py`; by reading it is the same test.

### W0613 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 115 | characters 0 to 464 of 464
  **Built in draft.** The comparison now follows each order across native statuses and fills, comparing the execution sequence, prices, quantities, sides, quote references and remaining exposure. It maps session-specific order and trade IDs to their corresponding openings and reports the first execution difference. New receipts also compare carried book boundaries and calculation fingerprints. A completed live run and its receipt-based replay are still needed.

### W0614 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 117 | characters 0 to 1129 of 1313
  **Built in draft, awaiting parity evidence.** The manual replay workflow defaults to the pinned purchased NG archive. It can also restore a weekly purchased or live MBO checkpoint from markets-data and feed its records through the same book, calculations and native venues. For receipt replay the workflow loads the original platform commit and installs its requirements. The selected Git ref must contain that commit. The live receipt supplies the agent plan, first eligible cursor, last processed frame and stop reason. Replay seats from Sunday, warms through the original start, and caps delivery at the original endpoint. It records the checkpoint commit and original run ID. Receipts predating the eligibility field support whole-tape replay only. New capture receipts fingerprint the ordered MBO frames consumed and retain strategy timer expiries admitted after the final processed frame. Receipt replay applies those timers before the recorded stop. A [manual journal comparison](../../.github/workflows/compare_recorded_replay.yml) reads a completed pair from markets-data, compares the recorded input window and ordere

### W0615 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 171 | characters 0 to 719 of 1177
  **Codex took over #17 and both family decision agents.** The [versioned NGX3 plan](../../paper_platform/execution_plans/ngx3-12be6ea6e40347def5f574b1c2f36093bba99200.json) contains decisions for all 32 strategies, including parent entry IDs and parent-close behavior for CX05, CX06, CX11, CX12, CX13 and CX14. The [CL decisions](https://github.com/DavisAI1974/markets-data/blob/12be6ea6e40347def5f574b1c2f36093bba99200/tasks/family-research-20261022/research-union-current/paper-trading-20261123/item17-20261124/CL-answer.json) and [CX decisions](https://github.com/DavisAI1974/markets-data/blob/12be6ea6e40347def5f574b1c2f36093bba99200/tasks/family-research-20261022/research-union-current/paper-trading-20261123/ite

### W0616 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 204 | characters 0 to 868 of 1107
  **Greg decided, November 24: "If 5.75 is going to land inside of the hour, flatten before 5 and end at 5". Built in draft, not run.** A run that follows the live feed works out at its start where its 5.75 hours will land on the Eastern clock. If that is inside the 5 pm to 6 pm hour, its clock stop is brought forward to 60 seconds before 5 pm Eastern: resting orders are cancelled and every position is flattened then, while the market is open, and the run is over at 5. The closing orders and fills of that stop are marked "flattened before 5 pm Eastern: the 5.75-hour stop would have landed in the 5 pm to 6 pm hour", with `trade_data` false as at the 5.75-hour stop, and an incomplete flatten is reported as a failure the same way. The receipt records the seconds the run was given and which stop applied. [Run clock](../../paper_platform/run_clock.py) The 60 se

### W0617 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 212 | characters 0 to 469 of 469
  **Where the stop before 5 pm is in force (Claude, November 24).** The rule reads the wall clock, so it acts only on a run that follows the live feed. A run of the stored tape fed at live pace starts at the tape's 6 pm Eastern and reaches its 5.75 hours at about 11:45 pm on the tape, so it never meets the 5 pm hour. If stored-tape runs are later carried on through the rest of a trade day, the rule has to be judged on the tape's time, not the wall clock. Not built.

### W0618 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 240 | characters 0 to 132 of 132
- [ ] **24.** REAL TIME: every signal, order, fill and status the moment it happens, on one page that reads well on a phone. DECIDED

### W0619 | PTP:docs/platform/OWN_PLATFORM_WISHLIST_20261123.md | line 322 | characters 535 to 1252 of 1252
ommit, its source references and its links. What it found in place: the journal file is created once and only appended, never truncated or rewritten; sequence numbers are given under the session lock after the write; every row with a rule carries the commit that last changed that rule's file and the rule's finding; a session refuses to start when a rule file differs from its commit; a resting order filled on a later message carries the filling message's reference and receive time, not the decision's. One adjustment made in draft: the receipt's list of calculation files now includes the five code files that decide for the rules, because a CL rule's own file holds its words and its conditions live in the code.

### W0620 | PTP:docs/platform/README.md | line 10 | characters 0 to 623 of 623
| 5–8 | Order-level data, week-long book, lossless capture, real inputs | [Replay tests](../../paper_platform/test_replay.py) check purchased DBN fields and source order, compare Sunday’s native quotes to ROOT and verify the carried native order queues against ROOT after the UTC boundary. Each delivered archive record has a replay-host receive timestamp. The [capture journal](../../paper_platform/capture.py) stores delivered DBN frames and host receive times. On restart it compares the MBO replay against the committed prefix before extending the tape. Live interruption and recovery still need operational evidence. |

### W0621 | PTP:docs/platform/README.md | line 11 | characters 0 to 410 of 410
| 9–12 | ROOT calculations, causal decisions, shared live and replay behavior | The [strategy adapter](../../paper_platform/inputs.py) supplies the two flow windows. [Cutoff checks](../../paper_platform/causal_gate.py) compare decisions on full and physically truncated purchased inputs. Captured MBO and archive replay use the same weekly book and tape projection. Live decision parity still needs evidence. |

### W0622 | PTP:docs/platform/RUNNER_PLAN_20261123.md | line 42 | characters 0 to 98 of 98
   sends NO orders), `--orders` (without it nothing is sent to the sandbox even on the live feed).

### W0623 | PTP:docs/platform/RUNNER_PLAN_20261123.md | line 63 | characters 0 to 111 of 111
GitHub Actions, the live page and the phone notice (outside services are named to Greg first); the second ROOT;

### W0624 | PTP:paper_platform/README.md | line 15 | characters 0 to 463 of 463
Only a named trade day's records reach the strategy adapter. The existing research ROOT gate remains intact. Each trade record retains both quotes when available. The ledger records unpriced paper orders. An authorized workflow takes Frankie’s or the agents’ execution instructions. With an execution plan, journal fills come from the Nautilus L3 matching engine. Each forced closing order carries its stop reason and `trade_data=false`. There is no research P&L.

### W0625 | PTP:paper_platform/README.md | line 106 | characters 531 to 1283 of 1283
counters). The book goes in only when its best bid and ask equal the engine's AND the feed's book is the session's own reader's book at the signal's message: the session's last message is the signal's own (same tape position and receive time AND the same tape reference, file sha256 and record index, which is unique: sequence numbers repeat within one exchange event, so the sequence alone cannot tell the signal's message from a later one of the same event), the book's last exchange sequence is that message's, and the book's entry for that message's order id equals the message's own order change; otherwise `book` is null and `left_out` says why with both sides of the comparison. A captured or live feed has no `feed.book`, so its `book` is null.

### W0626 | PTP:root/DECLARED_CONSTANTS.md | line 251 | characters 0 to 116 of 116
Every number of the CALCULATION is the July crypto calculation's own and lives outside ROOT, in `crypto_ng/tick.py`,

