# Scout run 240 (Haiku): ticket 14, the reader's apply order and the venue's cash

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 240 (Haiku): ticket 14, the reader's apply order and the venue's cash

Root: /home/user/paper-trading-platform/paper_platform (commit 28d4dbb not checked; no git call run).

**1(a) Class that yields the records the loop reads**
- session.py:468 `                message = next(self.stream, None)` in `def step` (session.py:457). No `for ... in` reads the tape in session.py.
- session.py:302 `                self.stream = self.feed.messages()`, with `self.feed = HistoricalFeed(folder, trade_day, market_key)` at session.py:300.
- feed.py:114 `class HistoricalFeed:`; feed.py:143 `    def messages(self, *, paced=False):`.
- Captured path: session.py:284 `CapturedFeed(...)`; capture.py:211 `    def messages(self, *, follow=False, poll=False, through_trade_day=False):`.

**1(b) Is a record applied to the book when yielded?**
- feed.py:146 `        self.book = stream.book  # the newest reader's book, for a decider's question; nothing reads it otherwise`
- Applied in feed.py:66 `            notes = self.book.apply(` inside `MboTape.apply` (feed.py:44).
- Yielded at feed.py:168 `                yield stream.apply(fields, source_sha256=file.sha256, index=index,`.
- Captured path: capture.py:278 `                    message = stream.apply(fields, source_sha256=hashlib.sha256(body).hexdigest(),`; capture.py:283 `                    yield message`.
- Code order: `apply` (which calls `self.book.apply`) runs before the `yield` returns the message. Not run.

**1(c) Guard at session.py:740 and the setter of `last_sequence`**
- session.py:740 `        if book.last_sequence != raw["sequence"]:`
- session.py:742 `                        book_last_sequence=book.last_sequence, message_sequence=raw["sequence"])`
- Setter: NOT FOUND in non-test paper_platform code. Searched `last_sequence\s*=` across `*.py`. Hits: test_answers.py:474, 494, 503, 645-665 (SimpleNamespace fixtures only); reads at nautilus_book.py:46, 49, 54 (`sequence=self.last_sequence`). Library base class (`super().apply`, nautilus_book.py:30) not read.
- Sequence input supplied by the record: feed.py:75 `                fields["sequence"],`.

**1(d) Position on an opening decision's row**
- session.py:365 `    def record(self, e):`; session.py:366 `        signal = self.write("signal", **e)`.
- engine.py:52 `        tag = json.dumps([self.run_id, rule, t["position"], signal["identity"]], separators=(",", ":"))`
- engine.py:54 `        self.open[key] = dict(**signal, opened_at=t["position"], closed=False, p=p, q=t)`
- engine.py:16 `    return {k: t[k] for k in ("position", "received", "exchange", "reference", "bid", "ask")}`
- Line that sets `position` on decision dict `e`: NOT FOUND in lines read. engine.py:191 `                position=None,` is a hit whose context was not read. Searched `position` in engine.py and feed.py, and `position=` / `"position"` in session.py.
- Timer path: session.py:501 `                        self.advance_clock(expiry)`; session.py:452 `                self._apply(self.engine.advance_clock, received_ns, timer=True)`.
- Tape-side position: feed.py:60 `            tick_position, group = self.position, self.event_start`; feed.py:101 `            position_on_tape=tick_position,`.

**2(a) Hand-off of `venue.cash` (session.py:961)**
- session.py:960 `            take(v, "inventory", where + ".inventory", lambda: dict(venue.inventory))`
- session.py:961 `            take(v, "cash", where + ".cash", lambda: dict(venue.cash))`
- session.py:962 `            take(v, "peak", where + ".peak", lambda: dict(venue.peak))`
- Context: session.py:957 `        for rule, venue in list(ex.venues.items()):`. The `take` callee was not read, so the decider's receipt of this value is not confirmed by these lines.
- Other venue-cash hit: session.py:984 `            _walk_rest(venue, ("inventory", "cash", "peak", "exit_attempts", "holding", "active_orders", "orders",`

**2(b) `cash` set and changed; fee terms (paper_execution.py)**
- paper_execution.py:8 `from nautilus_trader.backtest.models import FillModel, MakerTakerFeeModel`
- paper_execution.py:53 `            instrument=instrument, raw_id=raw_id, fill_model=FillModel(), fee_model=MakerTakerFeeModel(),`
- paper_execution.py:64 `        self.cash = defaultdict(int)` (set)
- paper_execution.py:90 `            paid = (event.last_px.raw // DBN_TO_NATIVE) * qty` (fill price x quantity; no fee term)
- paper_execution.py:91 `            self.cash[key] += -paid if event.order_side == OrderSide.BUY else paid` (changed)
- paper_execution.py:302 `                profit = venue.cash[key] + held * quote` (read only)
- Fee/commission hits: only paper_execution.py:8 and :53 (`fee`); no `commission` hit in this file. No line that changes `cash` subtracts a fee or commission. Whether `MakerTakerFeeModel` adds a commission to the `OrderFilled` event was NOT FOUND (library not read).

**2(c) Cash or result figure with no fee taken off**
- session.py:961 (raw `venue.cash` dict) and paper_execution.py:302 (`profit = venue.cash[key] + held * quote`; no fee term).
- Grep-only hit, not read: trial.py:121 `            # What this trade's own fills sold for less what they bought for, in the tape's price units.`

**Review file** (/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/reviews-20261124/REVIEW_RUN_231_TICKET_14_PLATFORM_CHANGE.md)
- line 30 (finding 7): `7. **Gross only.** Speculation: session.py:961 gives the decider `venue.cash`. Comments elsewhere in the diff say the venue's cash comes from `MakerTakerFeeModel()`. Whether that cash is net of a fee is not located (paper_execution.py).`
- Finding 2 body not read. Path note: the folder is paper-trading-20261123/reviews-20261124, not PAPER/reviews-20261124.

**Open (not located)**
- Setter of `book.last_sequence` in the nautilus base class.
- Where decision dict `e` gets `position` (engine.py:191 context).
- The `take` callee near session.py:915.
- Any commission applied by `MakerTakerFeeModel` to fills.

**Tool calls by name (20 of 20 used)**
- Read: 10 (brief 6-65; feed.py 17-106; session.py 415-514; session.py 721-746; session.py 955-963; paper_execution.py 78-95; paper_execution.py 294-305; capture.py 210-285; feed.py 142-171; session.py 364-379).
- Grep: 10 (brief headings; platform pattern; paper_execution.py; session.py for-in; yield/apply; session.py record/position; review file at a wrong path, error; self.feed; review folder; engine.py/feed.py class and position).
