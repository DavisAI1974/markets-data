# Scout run 250 (Haiku): ticket 43, the live graph follower and where a run starts

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 250 (Haiku): ticket 43, the live graph follower and where a run starts

**Q1. The follower (`/home/user/Markets/tools/kgraph/live.py`, `BUILD_NOTES_LIVE.md`)**
- Usage, `live.py:3-6`: `python3 -m tools.kgraph.live follow --data <markets-data checkout> --run <run id>` / `[--at <commit>] [--ref <ref>] [--platform <paper-trading-platform checkout>]` / `[--graph-dir <scratch>] [--exp-dir <scratch>]` / `[--watch [--poll-s N] [--max-wall-clock-s N] [--fetch]]`
- Parser, `live.py:224-235`: subcommand `follow`; `--data` (no default); `--run` (required); `--at` ("a commit of the run's branch (default: the tip of the ref)"); `--ref`; `--platform`; `--graph-dir`; `--exp-dir`; `--watch` (store_true); `--poll-s` (float, default 10.0); `--max-wall-clock-s` (float); `--fetch` ("with --watch: git fetch the one ref each poll (the only network use)"). Guards `live.py:237-241`: `--fetch` without `--watch` is an error; `--watch` with `--at` is an error.
- One pass, `live.py:8-10`: "`follow` reads that branch at one commit (default: the tip of the ref) and adds only what the graph does not hold yet".
- Needs: a run id (`live.py:226`), a markets-data checkout (`--data`), and a ref. Ref lookup, `live.py:58-61`: `return [f"refs/remotes/origin/paper-runs/{run}", ipf.run_ref(run)]`. Missing ref, `live.py:73-74`: `"fetch it (--fetch with --watch) or pass --ref")`.
- Run ended: `live.py:212-215`: `if rep["receipt"]:` then `return 0`. Wall-clock stop, `live.py:216-217`: `return 2`. No receipt, `live.py:19-21`: "Without a `receipt.json` on the branch the run has NO trial in the experiment record".
- Writes: `/home/user/Markets/tools/kgraph/store.py:88`: `self.dir = Path(graph_dir) if graph_dir else self.data_root / GRAPH_DIR`. Live graph writes use `_LiveStore(data, graph_dir=graph_dir)` at `live.py:193`. Experiment record: `ExpDag(data, exp_dir=exp_dir)` at `live.py:194`; default exp_dir NOT FOUND in lines read.
- Build notes: `BUILD_NOTES_LIVE.md:3-4`: "2026-11-24 piece 1 done: tools/kgraph/live.py follow. Check on 0f33fec4 (90 commits): 23 s". `BUILD_NOTES_LIVE.md:6-7`: "Follower on ea4c1d2e (143 commits) push by push: 39.8 s".

**Q2. What already starts the follower**
- `tools/kgraph/live.py:1`, `:3`, `:8-17`: docstring only.
- `tools/kgraph/BUILD_NOTES_LIVE.md:1-13`: doc only.
- `tests/agent_program/test_live_platform.py:1`, `:3-4`: doc only.
- `tests/agent_program/test_live_platform.py:15`: `from tools.kgraph import live, signal_packet as sp`. Import.
- `tests/agent_program/test_live_platform.py:38`, `:41`, `:93`: check code calling `live.resolve_commit`, `live.commits_of`, `live.follow` directly. Not `--watch`.
- `tests/agent_program/test_live_platform.py:50` and `:90`: check tests (`test_follow_push_by_push_equals_one_load_of_the_finished_run`, `test_a_branch_with_no_receipt_has_no_trial`).
- `tests/agent_program/test_live_platform.py:74`: skip text (see Q5).
- `.github`: no hit outside `.github/workflows/frankie_pod_prepare.yml:64` (`--watch-pod`, unrelated). No workflow starts the follower.
- `research/kalshi/frankie_boss`: `operations/pod_prepare.py:7`, `:30`, `:221` (`--watch-pod`), unrelated.
- `tools/ratchet/programs/paper_rules.md:20` (`quotes_live.py`), unrelated.
- `/home/user/wt/p238/docs/platform/RUNNER_PLAN_20261123.md:25` (`quotes_live.py`), unrelated.
- Code that starts the follower: NOT FOUND. Patterns searched: `kgraph.live`, `tools/kgraph/live`, `live.py`, `--watch`, `kgraph import live`.

**Q3. Where a run starts (platform, `/home/user/wt/p238/paper_platform`)**
- Run id created: `session.py:250`: `self.run = uuid4().hex`, inside `Session.__init__` (`session.py:206-211`).
- First written: `session.py:358`: `(self.folder / "start.json").write_text(json.dumps(self.initial, indent=2), encoding="utf8")`. Id in it via `session.py:363` (`run=self.run`). Folder path NOT FOUND in lines read.
- Publication ref: `journal_publication.py:34`: `self.ref = "refs/heads/paper-runs/" + session.run`. First push: `journal_publication.py:113`: `self.git("push", self.push_url, self.commit + ":" + self.ref)`. Staged names, `journal_publication.py:54`: `("events.jsonl", "receive-ns.u64le", "start.json")`.
- `run.py:219` `def main()`: `run.py:220`: `started = run_start_ns() / 1_000_000_000` (a clock, not the id). Session construction in run.py NOT read.
- `trial.py:255` `def main()`: `trial.py:369`: `figures=figures(rows, lines), run=session.run, ...`. Session construction NOT read.
- `run_live.py:44` `def main()`; `run_live.py:29`: `return subprocess.Popen([sys.executable, "-m", "paper_platform." + module, *map(str, arguments)], env=env)`. This starts other processes.
- `run.py:77`: `proc = subprocess.run(` (git helper, `run.py:59-81`). Git only.
- `trial.py:72`: `subprocess.run(["git", "-C", str(root), *args], check=True, ...)`. Git only.
- `session.py:27`: `subprocess.check_output(["git", "-C", str(root), *args], ...)`. Git only.

**Q4. Where a run starts (Markets, `/home/user/Markets/tools/decider/trial_with_decider.py`)**
- Trial command, `:46-50`: `trial = [sys.executable, "-m", "paper_platform.trial", "--data", str(a.data), "--trade-day", a.trade_day, "--plan", str(a.plan), "--from-minute", ..., "--minutes", ..., "--decider-mailbox", mailbox, "--decider-timeout-s", ...]`; `--keep` appended `:49-50`.
- Door started: `:144`: `door = subprocess.Popen(door_cmd, cwd=HERE, ...)`.
- Trial started: `:146`: `r = subprocess.run(trial_cmd, cwd=a.platform, capture_output=True, text=True)`.
- Run id known: NOT before the trial starts. The command has no run id (`:46-50`); the mailbox is made at `:142`. The id appears only in the trial's output (`trial.py:369`), which the wrapper prints at `:183`: `print(json.dumps({"trial": doc, "figures": figs}, ...))`.

**Q5. The ref of a run**
- Pattern: `paper-runs/<run id>`.
- Platform makes it: `journal_publication.py:34` and `:113` (above).
- Markets: `tools/kgraph/ingest_platform.py:57-58`: `def run_ref(run: str) -> str:` / `return f"refs/remotes/paper-runs/{run}"`. Fetch `ingest_platform.py:91`: `"+refs/heads/paper-runs/{run}:{ref}"`.
- Live fetch: `live.py:201`: `"+refs/heads/paper-runs/{run}:{target}"`.
- Skip message, `tests/agent_program/test_live_platform.py:73-74`:
  - `:73`: `raise RuntimeError(f"no ref for run {run} in {data}: tried {candidate_refs(run, ref)}; "`
  - `:74`: `"fetch it (--fetch with --watch) or pass --ref")`
- Test skip, `:40`: `pytest.skip(f"no ref for {run}: {e}")`.

**Tool calls (23 total):** Grep 11, Read 12, Glob 0, other 0.

