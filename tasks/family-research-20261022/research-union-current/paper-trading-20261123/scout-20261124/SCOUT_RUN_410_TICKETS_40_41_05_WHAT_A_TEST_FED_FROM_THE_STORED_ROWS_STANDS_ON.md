# Scout run 410 (Haiku): tickets 40, 41, 05, what a 30 minute test fed from the stored rows would stand on

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 410 (Haiku): tickets 40, 41, 05, what a 30 minute test fed from the stored rows would stand on

Searched /home/user/Markets (50b42f1) unless stated. Nothing run, nothing written.

**1. Reading stored rows in tape order**
- `root/tape.py:201` `calculation_eligible(exchange_ns, built)`: true only for 2023-10-02, 03, 17, 18 trade-day ticks (`:198` `BUILT_TRADE_DAYS`).
- `root/tape.py:209` `for_calculations(week, built)`: raw-tape gate.
- `root/tape.py:217-218` `STORED_ROWS = 'rows-{day}-part*.parquet'`; `ROW_POSITION='position_on_tape'`; `ROW_EXCHANGE_TIME='exchange_time_ns'`.
- `root/tape.py:221` `stored_row_files(rows_folder, trade_day)`: sorted glob, FileNotFoundError when empty.
- `root/tape.py:229` `rows_for_calculations(rows_folder, trade_day, columns, built)`: yields `(position_on_tape, tuple of column values)` for eligible rows of that day, in file then row order. ValueError if positions are not increasing (`:244-245`). Eligibility at `:247`.
- `root/sheet.py:16` usage `python3 -m root.sheet 20231002 --rows <folder> --out <file.xlsx> [--from-eastern 09:00 --count 20000]`; `:55` `stored(rows_folder, trade_day, start_ns, count)` (no eligibility check); `:78` `write`; `:135` `main`.
- `root/store.py:51` class `Parts`; `:72` names `{stem}-part{NNN}.parquet`; `:103` `build(tape_folder, trade_day, out, ...)`.
- `root/rows.py:182` class `Walk`; `:197` `build(week, trade_day, ...)`; `:205` `_rows(walk)`.
- `root/research_threads.py:146` `parts(rows_folder, stem, columns)`: sorted `{stem}-part*.parquet`, concatenated; no per-row key, so the join is by part order (inference). `:172` `the_lines` reads `crypto-ng-tick/<file>-<day>.parquet` (`:175`). `:157` `standing`; `:183` `line_at`; `:190` `the_quote` calls `tape.rows_for_calculations(rows_folder, trade_day, READS)` at `:194`; `:210` `quote_at`.
- Column files: `root/part2.py:152` writes `calc-<name>-<day>-partNNN.parquet`; `:161` per-table `calc-<name>-<table>-<day>-partNNN.parquet`. `root/research_columns.py:7` (same row count as each rows file), `:43` NAME, `:189` name built.
- `MARKETS_PLANES_GIT` (= a git dir holding `root-rows-<yyyymmdd>`): no hit under tools/. Read only in tests: `tests/agent_program/test_decider.py:631, :657, :662`; `test_known_at.py:28, :36, :52`; `test_live_platform.py:277, :282`. Tools take the planes via `tools/decider/serve.py:492` `--planes-git` and `tools/kgraph/signal_packet.py:529` `class PlaneSource` (ref lookup `:545`).

**2. What is known at a tick**
- `tools/kgraph/known_at.py`: `:23` `KINDS` (six); `:24` `IN_PACKET`; `:26` `ENTRIES`; `:175` `ROW_SECTIONS`; `:215` `resolve(layer, columns)` (raises KnownAtError on no or two entries); `:232` `split(layer, columns)`; `:240` `placing_entry(layer)`; `:189` `layers()`; `:197` `entries_of`; `:201` `names`; `:248` `row_section_of`.
- `tools/kgraph/packet.py:143` `build_packet(store, dipole_id, budget_tokens)`: budget cut `:178-183`; `:112` `estimate_tokens`; `:203` `leakage_check`; `:272` `--budget`.
- `tools/kgraph/signal_packet.py:1120` `build(journal_rows, sequence, budget, *, store, platform_dir, trials, question, planes)`: needs a journal signal sequence, so it serves a signal's tick only. Budget: `:1121` budget_chars; `:1234` cut line; `:1376` fixed-part error; `:1377` `cut = {...}`; `:1386`, `:1402`, `:1413` cut counts; `:1422` `"cut"`; `:1423` `lines_in`; `:1741` `lines_in`/`lines_cut` printed (`:1716` `--budget`).
- Any-tick reads (inference, not built): `signal_packet.py:830` `plane_state(src, day, moment, position)`; `:901` `plane_lines`; `:956` `plane_since`; `:963` `plane_afterwards`.
- `signal_packet.py:455` `planes_named`; `:596` `RowsPlane`; `:628` `rows_plane(src, commit)`. `tools/kgraph/ingest_det.py:157, :165` read `root-rows-<ds>`.

**3. The door and a decider program**
- `tools/decider/serve.py:1-10` docstring: question.json -> brief.md + packet.json -> decision.json -> answer.json.
- `serve.py:325-352` `brief(box)` reads question.json: int `sequence`, str `journal`; optional `state` (`:87`), `lines` (`:93`). Packet at `:334`; leak check `:335`; state-hash check `:336-337`.
- `serve.py:83` `question_facts`; `:96` `state_matches_journal`.
- `serve.py:317-323` `refuse` writes refused.json; `:322` skip reason "the packet failed its own leak check: ..."; `:323` log with "this code".
- `serve.py:311-315` `answer` writes answer.json keys: `id`, `action`, `asked_at_sequence`, `by`, `why`, `packet`.
- `serve.py:288` `log`; `:308` appends mailbox `decisions.jsonl`. `:154` `question_folders`; `:465` `once`; args `:482-498`.
- `tools/decider/_run_program.py:1-11`: `module.decide(json.loads(stdin))` under `python -I`. Result validated by `serve.py:216` `validate_decision`.
- `tools/decider/programs/decider_v2.py:105` `def decide(packet)`. Packet keys read: `lines` (`:113`, needs text, source, section, row_kind, known_at_ns); `rule` (`:120`); `state` (`:155`, `:166`, `:293`: `inputs.strategy_inputs.exhaustion`, `known_at_tape_ns`); `flow_lines` (`:256`, `:268`, `:289`: `exhaustion`, `dipole` with width_s, value). Return shape not read in full.
- `tools/decider/replay_questions.py:1-15`: replays a finished run's opening signals; "No engine, no tape, no model". `:103` `--journal` file; `:105` `sp.journal_from_branch(a.data, a.run)`; `:111` `ReplayServer`. Journal signals only, not every tick.
- `tools/decider/trial_with_decider.py:151-162` args (`--program`, `--platform`, `--data`, `--trade-day`, `--plan`, `--from-minute`, `--minutes`, `--budget`, `--keep`, `--decider-timeout-s`, `--go`, `--dry`); `:51` trial command `python3 -m paper_platform.trial`; `:57` `--go`; `:165` refusal without `--go`; `:191` `subprocess.run(trial_cmd, cwd=a.platform)`. No stored-rows path; only the engine feeds it.

**4. /home/user/paper-trading-platform (de2d342)**
- `paper_platform/answers.py:116` `ask(self, question)` writes `q-<sequence>/question.json` via `question.json.part` then `os.replace` (`:120-123`).
- `paper_platform/session.py:638` `self.write("question", signal_sequence=..., rule=..., side=...)`: the journal "question" row.
- Grep `parquet|rows-` under paper_platform/: no code matches (only `README.md:100, :102`, omitted long lines, not read). No stored-rows feed.

**5. Check files (tests/agent_program/, Glob: 33 files)**
- `test_known_at.py`: `footers()` `:25` reads stored footers from git at 2023-10-02 (`:28-36`); `:174` checks `ka.SOURCE_COMMIT` f17a096a via `git show` (`:177`). Real record, named commit.
- `test_decider.py`: fixture `world` `:14-35`; tests `:90-250`; planes fixture `:628-662` on `root-rows-20231002`; `PLANES_BUDGET` `:635`; `EXPECTED_ROOT_LAYERS` `:636-651`. Question state is a named stand-in (`:632-633`).
- `test_decider_v2.py`: journal at named `COMMIT` (`:27`, skip `:41`); tests `:95-346`.
- `test_live_platform.py`: follows a run's commits `:38-59`; read-only `pk_env` `:105-107`.
- Not checked: `test_decider_loop.py`, `test_stage5b_packet.py`, and how `serve.Server` converts `planes_git` (`serve.py:499`).

**Tool calls (34 total):** Read 12, Grep 21, Glob 1. Harness total not reported by me.
