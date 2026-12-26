"""Add this session's records of reviewer run 1056's hand-back, the page's second writing, and Greg's word on the architect's addendum 5."""
import re, pathlib
root = pathlib.Path(".")
dec = root / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
t = dec.read_text()
assert t.endswith("\n")
t += ('- HIS WORD ON THE ARCHITECT\'S ADDENDUM 5 (the same session; he sent `ADDENDUM_5_FOR_CLAUDE_CODE.zip`, `THE_STACK_TRADES.xlsx`, `ARCHITECT_OPTIONS_ADDENDUM_5.md` and two '
      'of its pictures while the page of the fitting was being mended), word for word: "Desktop did some work for you. His stack did worse than cthe count so you may need to tweak '
      'his stuff a little". HOW IT IS TAKEN (the main session\'s reading, his to correct): the architect\'s own figures (his, crossing the quote a tenth of a second late, one trade '
      'at a time) show his count of big flips HELD WITH NO BAIL making more than his stack of a higher low with bail 2 on each of his four trade days; so the stack is not taken as he '
      'built it. In the fitting every start with the count is laid under ALL of our ways out, the count turning added as a way out of its own and "the first of a way out and the count '
      'turning" beside each, with the way back in after bail 2: so what a bail takes from the count and which way out gives up least is read from our own tables (the page\'s stack S10, '
      'its claim written before any table exists). TAKEN INTO THE PAGE FROM ADDENDUM 5, as options in our own readings, none of his figures entered: the count turning (his F15, F16); '
      'price against the trade day\'s first print (his A13); the next call after bail 2 (his A14). NOT TAKEN, HIS TO DECIDE, PUT TO HIM: D10 (bring trade day 2023-10-16 into the swing '
      'tables; his table of its starts is not opened), F17 (the size of a trade by its layers), F18 (orders rested in line: his F9 measured, which he kept out of the fitting). The '
      'addendum is kept in `research-union-current/architect-options-20261226/` and was read whole as text (the md; the heads of all 13 sheets of the workbook; its four pictures; four '
      'of its programs for his definitions); none of its programs was run; nothing of trade day 2023-10-18 is in it (searched before a sheet was opened).\n'
      '- REVIEWER RUN 1056 READ THE PAGE OF THE FITTING BEFORE ANYTHING WAS BUILT AND SIXTEEN THINGS WERE MENDED (the same session): its hand-back word for word, '
      '`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1056_THE_FITTINGS_EXACT_PAGE_BEFORE_ANYTHING_IS_BUILT.md`; the page\'s SECOND WRITING says at its head what changed and '
      'why, still before any table of the fitting exists. No decision of his is changed by it. One thing in it he may want to know: his choice 1 ("at every tenth of standing") is '
      'carried for EACH of the four figures of the push that ended and for their mean beside them (51 forms of the count), because the reviewer found the mean had not been put to him.\n')
dec.write_text(t)

led = root / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
t = led.read_text()
assert t.endswith("\n")
t += ('- FORTY-SIXTH SESSION, REVIEWER RUN 1056 AND THE PAGE\'S SECOND WRITING (2026-12-26): DONE ONCE: reviewer run 1056\'s read of the first writing of '
      '`the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md` at markets-data `54c90eff` against Markets `8cdb7ef` (27 tool calls against 70; no stored table\'s '
      'contents opened; hand-back kept word for word in `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1056_...md`, pulled from the main session\'s own record by '
      '`scratch-kept-s46-20261226/main-session/handback.py`). ITS SIXTEEN MUSTS ARE TAKEN in the page\'s second writing (not read again by a reviewer before the build: the next '
      'read is of the program and its check). READ ONCE, THE ARCHITECT\'S ADDENDUM 5 (kept in `architect-options-20261226/`: the zip and the md): the md whole; the workbook '
      '`THE_STACK_TRADES.xlsx` by the head of each of its 13 sheets (searched first for trade day 2023-10-18: only the bare digits 1018 inside numbers, no date); its four pictures; '
      'the text of `stack.py`, `hole.py`, `stack16.py` and its READ_FIRST for his definitions (the count is the SIGN of big flips to buying less to selling; "the count turning" is '
      'that sign changing; one trade at a time). NOT OPENED: its inner tables, `starts-and-bails-20231016.parquet` among them; none of its programs run. '
      'READ FOR THE SECOND WRITING, once: `root/research_threads.py` 150-186 (how the decider\'s column stands at a tick), `root/swing_candidates.py` 78-92 and 286-322, '
      '`root/swing_turns.py` 168-190 and 265-335, `root/swing_lows.py` 245-337, `root/look_ahead.py` 253-349 and 541-566 and 739-749, `root/swing_trades.py` 276-585 and 737-812, '
      '`root/price_swings.py` 1-127, `tests/root/test_swing_trades.py` 1-112 and 215-349. A FIRST DRAFT of `root/swing_fitting.py` exists on the machine, written by the main '
      'session while the reviewer read; it has never been run and is not committed. NOT DONE: no table, no count, nothing registered, nothing placed on the daily files.\n')
led.write_text(t)

rf = root / "architect-options-20261226/READ-FIRST.md"
t = rf.read_text()
assert t.endswith("\n")
t += ('\nADDENDUM 5 (sent by Greg later in the forty-sixth session, 2026-12-26, with the words "Desktop did some work for you. His stack did worse than cthe count so you may need to '
      'tweak his stuff a little"): `ADDENDUM_5_FOR_CLAUDE_CODE.zip` (kept whole: the page, four pictures FIG10 to FIG13, the workbook `THE_STACK_TRADES.xlsx`, and an inner zip of 26 '
      'programs and 18 tables) and the page beside it, `ARCHITECT_OPTIONS_ADDENDUM_5.md`. WHAT IT IS: the architect laid his flip\'s four layers (his count of big flips, the size of '
      'the push that ended, the dipole\'s side, a fresh trade) on our starts and four of our bails, one trade at a time, crossing the quote a tenth of a second late, on 2023-10-02, '
      '10-03, 10-16 and 10-17; his options F15 to F18, A13 to A15 and D10. HOW IT WAS READ: as addenda 2 to 4 (the paragraphs above): unpacked in its own folder outside git; searched '
      'for trade day 2023-10-18 before a sheet was opened (none: only the digits 1018 inside numbers); the page whole; the workbook by the head of each of its 13 sheets; the four '
      'pictures; four programs as text for his definitions. NONE OF ITS PROGRAMS WAS RUN AND ITS INNER TABLES WERE NOT OPENED (his table of trade day 2023-10-16\'s starts among '
      'them). HOW IT IS USED: options, never answers; nothing ranked; no figure of his is a finding or is entered. Taken into the fitting\'s page (second writing) in our own '
      'readings: the count turning as a way out (F15, F16), price against the trade day\'s first print (A13), the next call after bail 2 (A14), and the stack S10 (the count held, '
      'and what a bail takes from it). WAITING FOR GREG\'S WORD: D10 (trade day 2023-10-16 into the swing tables), F17 (size by layers), F18 (orders rested in line; his F9, which '
      'Greg kept out of the fitting).\n')
rf.write_text(t)

one = root / "ALL_RESEARCH_IN_ONE_PLACE.md"
lines = one.read_text().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("- N-27 "))
end = next(i for i in range(start + 1, len(lines)) if re.match(r"^(- [A-Z]+-\d+|## |# )", lines[i]))
while lines[end - 1].strip() == "":
    end -= 1
note = ('  [2026-12-26, later the same session: REVIEWER RUN 1056 read the page of the fitting before anything was built; its sixteen musts are taken in the page\'s SECOND WRITING '
        '(`the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md`), among them: a flip is a call before which the line stood on the other side, through zero too; the '
        'count of flips is carried in 51 forms (every flip; nine tenths and a weighted sum for each of the four standings and their mean); where a member is known only later than '
        'the origin what came is read from that later tick; the slid count turns the cell\'s own lines round. THE ARCHITECT\'S ADDENDUM 5 was read as options and Greg said of it '
        '"His stack did worse than cthe count so you may need to tweak his stuff a little": the count turning is added as a way out beside our ten, with price against the trade '
        'day\'s first print and the next call after bail 2, and one more stack, S10 (the count held, and what a bail takes from it). NO FINDING IS ENTERED HERE: no table of the '
        'fitting exists yet.]')
lines.insert(end, note)
one.write_text("\n".join(lines))
print("N-27 from line", start + 1, "note at line", end + 1)
