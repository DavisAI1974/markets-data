# Scout run 254 (Haiku): how a short run on the stored tape is started

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 254 (Haiku): how a short run on the stored tape is started

Paths are under /home/user/wt/p252/paper_platform/ unless shown in full. Nothing was run.

**Q1. Options (declaration, then use)**

- `--message-budget`: run.py:225 `p.add_argument("--message-budget", type=int, required=True)`, no help text. Used at run.py:333-337 (replay receipt only) and run.py:343 `message_budget=args.message_budget,`.
- `--event-budget`: run.py:226 `p.add_argument("--event-budget", type=int, required=True)`, no help text. Used at run.py:334, 337 and run.py:344 `output_budget=args.event_budget,`.
- `--greg-go`: run.py:236 `p.add_argument("--greg-go", action="store_true")`, no help. Used at run.py:277-278 `if not args.greg_go:` / `p.error("Greg must start this run")`.
- `--no-phone-page`: run.py:237-239, comment 237-238 "Greg's switch for a run without the phone page: the journal still goes to markets-data and the phone notices still go." Used at run.py:65, 298 `url = "" if args.no_phone_page else os.environ.get("PAPER_RELAY_URL", "").rstrip("/")`, 299, 303, 323.
- `--keep-tape-pace`: run.py:249 `p.add_argument("--keep-tape-pace", action="store_true")`, comment 246-248 "The run does not wait for each order's and each fill's own push to markets-data before the next tick." Used at run.py:355 (`newest_only=args.keep_tape_pace`), 457, 464-465, 549.
- `--start-after-minutes`: run.py:245, comment 243-244 "A start point for the stored tape: this many minutes after the trade day's 6 pm Eastern open." Used at run.py:267-269, 271-272 `paced_from = trade_day_bounds(args.trade_day)[0] + round(args.start_after_minutes * 60 * 1_000_000_000)`, 282, 348, 488-489.
- `--stop-after-minutes`: run.py:242, comment 240-241 "the run stops itself this many minutes after the first paced record of the trade day". Used at run.py:265-266, 282-283, 469, 493-496 (`threading.Timer(args.stop_after_minutes * 60, end_short_test)`).
- `--execution-plan`: run.py:233, in a mutually exclusive group with `--agent-plan` (234) and `--replay-receipt` (235). Used at run.py:213-215 `if args.execution_plan:` and 339 `execution_plan, plan_source = read_execution_plan(args)`. With no plan, run.py:200-201 `if selector is None:` / `return None, None`.
- Source: with neither flag, run.py:346 `captured=args.capture or args.replay_capture` is falsy. run.py:376 `indices = () if s.captured else ((f, i) for f in s.feed.week for i in range(len(f.records)))` reads the stored tape under `--data` (session.py:239 `self.data_root = Path(data_root).resolve()`).
- Pacing: run.py:497 `pace_to_record(s, received, base, stopped, deliver=deliver)`. run.py:187-188 `stopped.wait(min(0.25, remaining / 1e9))` waits against the tape's receive clock. So without `--keep-tape-pace` the run waits as the tape did. run.py:464-465 `if not args.keep_tape_pace: journal.wait_for_orders()`.

**Q2. Where it pushes**

- run.py:43-44 `def writer_remote(data_root):` / `urls = git(data_root, "remote", "get-url", "--push", "--all", "origin").splitlines()`. The push URL is the `origin` push URL of the `--data` checkout.
- run.py:47-52: must equal `https://github.com/davisai1974/markets-data` or `git@github.com:davisai1974/markets-data`, else `raise ValueError("paper receipts must be pushed to DavisAI1974/markets-data")`.
- run.py:48-50: `if not os.environ.get("MARKETS_DATA_TOKEN"): raise ValueError("HTTPS publication requires MARKETS_DATA_TOKEN")`.
- run.py:68-69: `basic = base64.b64encode(("x-access-token:" + os.environ["MARKETS_DATA_TOKEN"]).encode()).decode()`.
- session.py:240-245 checks the same origin.
- Ref: journal_publication.py:56 `self.ref = "refs/heads/paper-runs/" + session.run`.
- Push: journal_publication.py:135 `self.git("push", self.push_url, self.commit + ":" + self.ref)`.
- Failure: journal_publication.py:133-142 retries 3 times (`for attempt in range(3):`, `time.sleep(2 ** attempt)`), then re-raises. journal_publication.py:209-213 `except Exception as error:` … `self.session.stop("markets-data publication failed")`. The run stops.
- run.py:564 `errors.append("git")`; run.py:572-577 notify, then `raise RuntimeError("shutdown failed: " + ", ".join(errors))`.
- No option or environment variable redirects the push or turns it off. NOT FOUND.

**Q3. Other hosts and environment variables (stored-tape run with `--no-phone-page`)**

- run.py:30-31 `"https://api.pushover.net/1/messages.json"`, called at run.py:293, 403, 533, 574 regardless of `--no-phone-page`. Env: run.py:33 `os.environ["PUSHOVER_APP_TOKEN"]`, run.py:34 `os.environ["PUSHOVER_USER_KEY"]`, both required at run.py:303-305.
- run.py:298 sets `url` to empty under `--no-phone-page`, so run.py:320-323 skips `requests.get(url + "/health")` (run.py:321). Env `PAPER_RELAY_URL` is read only at run.py:298 and not used.
- GitHub: `MARKETS_DATA_TOKEN` (run.py:49, 69, HTTPS origin only); run.py:67 `GIT_TERMINAL_PROMPT="0"`; origin hosts at session.py:242-243.
- relay.py:39-44 reads `PAPER_VIEW_PASSWORD`, `PAPER_RELAY_TOKEN`, `PAPER_RELAY_DB` (default `/tmp/ng-paper-events.sqlite`). Not confirmed whether run.py imports relay.py; the grep found no import.
- Other `requests` matches in run.py: run.py:436 `pub.http.post(pub.url + "/prints", ...)` (page feeder only).
- `--graph-follower`, not set here: journal_publication.py:24-25 `"python3", "-m", "tools.kgraph.live", "follow", ... "--watch", "--fetch"`. Not checked what `--fetch` contacts.

**Q4. The go file**

- answers.py:319 `class GoRefused(Exception):`
- answers.py:323 `_NEEDED = "no tape goes through the engine without a go from Greg on record: "`
- answers.py:324 `_GO_FIELDS = ("go_id", "given_by", "his_words", "given_at", "allows")`
- answers.py:325 `_ALLOWS_FIELDS = ("program", "trade_day", "stretch", "answers")`
- answers.py:345-347 required-field check (`missing = [k for k in _GO_FIELDS if k not in go or ...]`).
- answers.py:352-353 `if "program" in allows and allows["program"] != program:`
- answers.py:354-355 `if "trade_day" in allows and allows["trade_day"] != arguments["trade_day"]:`
- answers.py:356-364 stretch: `for key in sorted(set(named) | set(given)):` / `if key not in named or key not in given or named[key] != given[key]:`
- answers.py:365-366 `if "answers" in allows and arguments["answers"] and allows["answers"] is not True:`
- run.py:280-285 call: `go = read_go(args.go, args.go_program, dict(trade_day=args.trade_day.isoformat(), answers=bool(args.answers), stretch=dict(market=args.market, start_after_minutes=args.start_after_minutes, stop_after_minutes=args.stop_after_minutes, source=...)))`.
- Stretch keys: `market`, `start_after_minutes`, `stop_after_minutes`, `source` (run.py:282-285). Because answers.py:361 compares the union of keys, the go's `stretch` must carry `source` with value `"stored tape"` for this run.
- `program` is compared with run.py:256 default `"paper_platform.run"`. `trade_day` with the ISO date. `answers` with `bool(args.answers)`.
- run.py:279 precedes the URL check (298) and the data folder touch.
- README:68 `## The go: no tape without one`
- README:70 "`paper_platform.trial` and `paper_platform.run` take `--go <file>` and refuse, before the tape, the feed, the data folder or the phone page is touched, when it is missing or does not name this run. A go file is JSON: `go_id`, `given_by`, `his_words`, `given_at`, and `allows` (`program`, `trade_day`, `stretch` as the entry's own arguments name it, and `answers`: whether answers or a decider mailbox may be taken)."
- README:71 "Only the main session writes a go file, on Greg's word; the entry writes its `go_id` and the file's sha256 into `start.json` and the receipt. Code checks that a go names this run, not that Greg gave it."

**Q5. How it ends**

- run.py:469-470 status string when the short test ends: `f"stopped {args.stop_after_minutes:g} minutes after the first paced record, as set at the start"`. run.py:368-370 `end_short_test` sets `test_over` and `stopped`.
- run.py:523 `s.stop(why)` in the `finally`. session.py:1118 `def stop(self, reason):`.
- session.py:1145-1146 `self.write("status", reason=reason, ...)`.
- session.py:1152 `receipt = dict(**self.initial, status=reason, delivered=self.cursor + 1, ...)`.
- session.py:1166 `(self.folder / "receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf8")`.
- run.py:533 final phone notice if not already sent. run.py:542-556 `deliver_last_rows` sends the stop's rows. run.py:562 `journal.finish()` is the final publication.
- Last print: none after the stop in `main`. run.py:556 prints only if the graph's last points fail. Otherwise `main` returns silently; a shutdown failure raises at run.py:577.

**Q6. README example of starting a run from the stored tape**

NOT FOUND. Grep for `python3? -m paper_platform`, `paper_platform\.run` and `--data ` in /home/user/wt/p252/docs gave no match. README:19 gives the `record_mbo` required arguments only ("Its required arguments are `--data`, `--trade-day`, `--source purchased|live`, `--message-budget` and `--greg-go`."). README:41 gives `python -B -m pytest -p no:cacheprovider paper_platform`. README:123 gives the follower command `python3 -m tools.kgraph.live follow ...`.

**Tool calls (25 of 25 used):** Grep 8, Glob 1, Read 16. No model calls.
