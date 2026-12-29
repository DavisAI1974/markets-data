Kept word for word by the main session from reviewer run 1128's hand-back (fifty-second session, 2026-12-29 UTC); the report begins on the next line.

# Reviewer run 1128

Fifty-second session, read only. I changed no file, ran no program, check or test of ours, and sent nothing to a model or service. I give no verdict on a piece, way out, member, stack or model, and set none over another. I approve no merge: that is Greg's.

The `CLAUDE.md` in my context holds his rule of 2026-12-27 ("EVERY PIECE IS ON OFFER, THE AGENTS CHOOSE, AND THE LINE IS USE"). My context was not summarized.

**Short names**
- C = `/home/user/out/s52/review-1128`
- Q = C`/tip/tools/decider/agent_question.py`; S = C`/tip/tools/decider/agent_sample.py`
- TQ, TS = C`/tip/tests/agent_program/test_agent_question.py`, `test_agent_sample.py`
- TRADER = C`/stored/tools/decider/stack_trader.py`; DOOR, CALLS = C`/stored/root_real_time/door.py`, `calls.py`
- WALK, TRADES, FITTING, COUNTS, LOOK = C`/stored/root/` `fitting_walk.py`, `swing_trades.py`, `swing_fitting.py`, `fitting_counts.py`, `look_ahead.py`
- OUT = `/home/user/out/r1127/outputs`; FIXED = OUT`/q/dry-20231003/fixed-part-named.txt`

## (A) MUST BE MENDED BEFORE THE TIMED SAMPLE IS SENT

None. That rests on:
- the whole diff and both fixed parts whole (`tables` read as its difference from `named`);
- the new A-1 sentences held to WALK, TRADER, DOOR and CALLS;
- S 100-391 (the request's arguments, S 61-99, are untouched by the diff and I did not read them again).

B-1 below is the nearest to this section. I say there why I did not put it here; the main session may weigh it otherwise.

## (B) SHOULD BE MENDED

**B-1. One stored sentence still says "no way out is read" on a call's line that can be taken.** (Can wait. It is a one-clause edit.)
- **Where:** `ONE_LINE`, Q 353-355, FIXED line 39: "ONE LINE is one kind of start ... Where a print of that event, after the start print, is below the bail level, the line is kept and says so: no way out is read on it."
- **What is stored:** TRADES 22-26 writes this of the starts' table only. There both `apart` and `apart_free` are true for such a line (DOOR 214-215). For a call whose level broke in its own event, CALLS 74 and 80 give `apart` true and `apart_free` false. A take with none of the ten is then laid (WALK 122-124, 345; TRADER 268-269).
- **Failing case, in the 2023-10-17 sample:** question number 151 (from 0), place 1633663, line [1, 3212], "the flips of line20", `apart` true, `apart_free` false.
  - Its `m__start_steps_from_the_bail_level` is 'below zero', not 'empty', so it has a level and that level broke.
  - The first paragraph says `turning`, a flip against or `print across` can be laid there. FIXED line 39 says no way out is read on it.
- **How many:** 1 of that sample's 392 lines; 0 of the 420 of 2023-10-03. I did not count the whole trade days.
- **Why not in (A):** the sentence is so of the table it was written for, and the exact rule stands in two other places (FIXED lines 1 and 13).
- **Mend:** say that `ONE_LINE` is of table 0. For a call whose level broke in its own event, none of the ten is read and a way out with none of the ten is still laid. Hold it in the check.
- **A correction to review 1126:** it called this same line "no low". The row shows a low (`m__low_is`: 'the print standing before the stretch') and a level that broke. The "no low" clause now handed is right, but it is not this line's cause.

**B-2. A name the text lists and the reader refuses.** (Can wait: answers are kept, so a corrected reader can read them again.)
- **Where:** Q 546-548 lists, for a way out, "the words a stack's own way out stands in". `names_of` (Q 633) adds only the flip-against part of a stack's way out.
- **Failing case:** `rests_on: ["the first of b3 and the count turning"]`, copied from stack 0's words, is refused. The whole line then counts as not answered.
- **Mend:** accept the whole phrase (`way_out_words`, WALK 512-514), or write "the words a flip against stands in, in a stack's own way out".
- **Beside it:** "by its words as this text gives them" can also be read to cover the ten. "THE PRINT BAIL" is refused; only `b1` is a name. One clause would say the ten are named by their short names.

**B-3. A member's spelling without `m__` can be the same word as a column of a call's row.** (Can wait: the reader only checks membership and hands no value on.)
- Q 619. Of the 317 members, 53 lose their difference from a call's column: `began_by`, `seen_at_its_tick` and the 51 `flips_buying_less_selling_<form>`. None collides with another column of a line's row.
- On a table 1 line, the member and its own call's column are the same thing.
- On a table 0 line, the member is 'not on this table', while the call's column can be the last call's. `began_by` also stands inside `last_flip_to`.
- **Consequence:** a later reader of `rests_on` cannot tell which was meant.
- **Mend:** say in the text that such a word without `m__` means the call's column, or keep the prefix needed for these 53.

**B-4. Words that still point at something not handed, with nothing said.** (Can wait.)
- "the decider's column of that line" stands in three places: `m__line20_last_call_still_stands` / `m__line60_...`, `m__seen_at_its_tick`, and THE COLUMNS OF A CALL. The question hands no such column. The builder names this one as left.
- "step 2's `low_price`" in the bail level paragraph. Also named by the builder.
- `exhaustion_20s`, `dipole_60s` and "the daily files' `calc-research_columns`" (FIXED line 41).
- `old_stretch_prints` and `old_stretch_fall_into_the_low_steps` in THE FIVE STANDINGS and the forms. They are not handed as columns, but their meaning stands beside them.
- **Mend:** one sentence would cover all: a column named in the stored words that is not in a row of the question is not handed.

**B-5. The new check's list of sentences with no stored source is not complete.** (Can wait.) The sentences are in answer 5. The builder names the protocol paragraphs as left out, but not the others.

**B-6. The `finished-<N>` headers do not say a stand-in answered.** (Can wait. It matters if they are copied into git.)
- `header.json` there says `sent: "the sample"` and carries charges and a projected trade day charge, from a stand-in that reports one token in and one out. `records.jsonl` shows it only by `answering_model: "a-model-the-message-names"`.
- **Mend:** a note beside the folder when it is kept. The program needs no change.

## (C) THE SEVEN ANSWERS

**1. A-1.** The new sentences are so of the stored programs and the rows.

| Sentence of the fixed part | Rests on |
|---|---|
| holds one of the ten: `apart`; holds none: `apart_free` | WALK 122-124, 345; TRADER 268-269 |
| a quote missing at the origin | TRADER 277-279 |
| closed at the origin for the way out named | TRADER 280-282 (the ten only); WALK 341-342 |
| on an `apart` line none of the ten is read and none closes | DOOR 212, 221: such a line never goes to the ways |
| its row keeps its quotes, dipole's word and members | DOOR 214-224 |

- The old sentence is gone from both parts.
- **One other sentence still contradicts them** for a call's line: B-1.
- The call's empty bail level is said in FITTING's own words (lines 86, 246-247): "empty: no low: step 2 holds no low for this hump (no print stood before its first read)".
- `apart` and `apart_free` are both true for a call not seen at its tick (CALLS 72-73, 80). That cause is not said in words. In the samples, 6 | 12 call lines have both true (2023-10-03 | 2023-10-17).

**2. B-1 to B-3 of review 1126.**
- **B-1:** made as asked (Q 561-562).
- **B-2:** made as asked.
  - The phrase "table 0: ...; table 1: ..." stands on exactly four members, the four review 1126 lists. The code writes it for every member of the calls' table that another table words differently, so no fifth exists there.
  - I compared all eight wordings with TRADES 158, 176-177, 193-197 and FITTING 259, 269, 278-279: word for word.
- **B-3:** each point asked is made.
  - `m__origin_line60` follows `m__origin_line20`.
  - The brackets stand; 'not on this table' replaces the constant's name; the "very columns" clause is out.
  - The tie rule is back in the words of FITTING 309; the doubled heading and ".);" are gone.
  - What still points at something not handed is in B-4 above.

**3. B-4 of review 1126.**
- **Listed and refused:** a stack's whole way out phrase (B-2 above).
- **Accepted and not listed:** I found none. `table`, `key` and `way` are accepted as column names, which the text covers with "any other column of a line's row" and "a column of a call's row".
- **Number-like keys and container words are still refused.** The check holds `5`, `1`, `-1`, `stacks`, `lines`, `calls`, `state`, `closes`, `push`, `brought`, `member`, "sign after the last call", `turned`, "the count", "the print".
- **Two pieces read as one:** yes for 53 names, as B-3 above.
- A layer filled with values no stack uses is refused, and the text now says to name its pieces.
- The check does not exercise a stack's own filled flip-against words. By the code (Q 633) they are accepted.

**4. B-5 and B-6 of review 1126.**
- **The header's sentence** agrees with the SDK (2.25.0): `lib/streaming/_messages.py` 562 brings `output_tokens` up to date from the later event. A broken stream's snapshot can therefore hold the starting count, and the sentence says so.
- **The new check** (TS 297-337):
  - It makes no real client: `make_client` is replaced and `anthropic.Anthropic` raises.
  - It reaches no network: `socket.socket` and `create_connection` raise.
  - It reads no key's value: the variable is set to a dummy word, and the program looks only at whether it is there (S 239).
  - The dummy word is in none of the 87 files under `/home/user/out/r1127`, except the kept diff that holds the check's own text.
- **What it holds of the end header:** `state`, `stopped`, `note_on_the_charges`, `sent`, `go`, `layout`, `questions`, `seconds`, memory, the SDK's version, the three models in order, and for each model the requests, failures, readable count, charge, failed-with-usage count and the projected trade day's questions and charge. It also holds the number of records and the order sent.
- **Not held or not reached:** `readable` above 0, the cached branch of the projection, a stop at dollars, and the `named` way. The builder says the last three.

**5. B-8 of review 1126.** Read against the stored lines myself:

| Sentence | Stored lines | Reading |
|---|---|---|
| `apart`, `apart_free` | WALK 122-124 | same words; the page's clause cut and named |
| THE GUARD | TRADES 45-47 | same words |
| THE TWO LINES | TRADES 18-20 | same words; one listed cut |
| THE COUNT'S SIDE HAS TWO READINGS | WALK 27-29 | same words; one listed cut |
| H1, H2 | FITTING 118-121 | same words |
| the readings of the look-ahead | LOOK 13-27 | same words; listed cut and punctuation |

The check takes the listed cuts out of the stored lines and asserts the typed words stand there in order. It holds 21 sentences and 11 words, and lists 13 with no source.

**The list is not complete.** Typed and in neither list, beyond the protocol paragraphs the builder names:
- "only bq and x3q can hold a word at the origin, and an empty cell of the other eight says nothing about a later close" (it states code);
- "table 0: the starts' lines; table 1: the calls' lines. kind: the kind of line";
- "m__<name>: the member <name> of the line, and a layer on it reads ...";
- the A VALUE paragraph ("null is an empty cell ...", "none yet", "not handed");
- "THE COUNT: flips buying less selling, in 51 forms", "A count is read as" and the count layer's form;
- "THE MEMBERS THAT RUN OVER EVERY FORM are five families";
- "no words stand for it in the stored programs", and the brackets "is not handed";
- the A-1 sentences on `apart_free` and on closed or missing quotes. `test_a1` holds their text, but the list does not name their source.

Three imported texts are changed in place, and the new list does not name them: THE LAST CALL (split and joined, Q 500-501), the level's word with "(`print_stood`)" cut (Q 437), and the entry ids taken out by `_no_entry`.

**6. On the diff only.**
- **Knowing ahead:** no changed line touches what goes into a question. The `tables` and `named` byte sums are those the hand-back gives as unchanged, and the walk's code is not in the diff.
- **A credential's value:** no changed line of the program reads or writes one.
- **The request:** no line of `request_args`, `one_request` or `send` changed. What is sent differs only by the fixed part's text.
- **How a piece did, a ranking, or advice on what to choose:** none in the changed lines.
- **Old assertions:** one case was removed from the refused names, `life_at_the_quote`. It is a member, and B-4 makes it a name. No other assertion was weakened. The other removed lines are the `Held` wrapping, an import, a sort line and a print's count.
- **Files:** four changed, all inside the five.

**7. The builder's outputs.** Every step ends `EXIT=0`, and the figures match the hand-back.

| Step (2023-10-03, then 2023-10-17) | Passed | Seconds | MB |
|---|---|---|---|
| short first | 2, 2 | 2.4, 2.1 by `peak` (hand-back: pytest's 1.6) | 155, 155 |
| `test_agent_question` | 16, 16 | 272.0, 242.4 | 2,990, 2,854 |
| `test_agent_question_cut_tape` | 5, 5 | 618.7, 605.1 | 3,088, 3,061 |
| `test_agent_sample` | 8, 8 | 562.5, 515.3 | 1,852, 1,823 |

- **Failing first** (`EXIT=1`, 831.5 s, 3,059 MB): 9 failed, 15 passed.
  - Eight are red for their own cause: `a1`, `b1`, `b2`, `b3`, `b4`, `b8`, `q9` and `b5`, each at the assertion the hand-back names.
  - The ninth, `q8_without_dry`, is not from a mend. The archived tree is not inside git, so the refusal came from the row count instead.
  - `red-each-old.txt`: 32 red of 32. `red-each-new.txt`: 0 red of 32.
- **The two earlier red starts** are as told: the walk's final period, then the wrong `NO_LOW` in the check.
- **Counts:** 14,565 and 13,345 questions; 30,659 and 28,593 lines. Q-3: 0 unmatched, 0 differences. Q-4: 671,637 and 637,484 readings held, green. Q-7 green at all five cuts.
- **Fixed parts:** 60,805 and 65,319 bytes, the same sha256 on both trade days and in `finished-<N>`.
- **`tables` sizes in both `header.json`:** 188,328,404 and 177,958,700, and every part's sum, least, middle and most as in the hand-back. The `finished` headers hold the same sizes, and their sample files the same bytes.
- **`why` texts:** I searched all 87 files under `/home/user/out/r1127`, the `.gz` files opened too, for the first 30 and the first 20 characters of each of the 86. 0 hits.
- **One correction to the hand-back:** its own search also passed over the outputs renamed `.before-<time>`, because it takes files by their ending. Mine covers them.

## (D) WHAT YOU COULD NOT DETERMINE AND WHY

- How many lines of the two whole trade days are B-1's case: the kept files hold whole rows only for the samples.
- That the 32 assertions were red on `10e3690` beyond what the output says: the old tree is deleted, and I run no check.
- Whether an agent will write a name in one of the refused forms: no real answer exists.
- The behaviour of a real request, its cache or its charge: nothing was sent.

## (E) WHAT YOU READ

**Whole:**
- this brief (41 lines), the common head (83), `run-1128.json` (25), `run-1127.md` (54), the hand-back (176);
- the diff (532 lines); `README.txt`; `files-changed.txt`;
- `fixed-part-named.txt` (152 lines), and `fixed-part-tables.txt` (170) as its difference;
- `run-checks.sh` (61), `whys.py`, `red-each-old.txt`, `red-each-new.txt`, the three `run-checks*.log`, the chain files, the short-first outputs.

**In part (lines read, of `wc -l`):**

| File | Lines read | Of |
|---|---|---|
| Review 1126 | 1-94, sections (A) and (B) | 246 |
| Q | 20-175, 325-720 | 720 |
| S | 36-60, 100-391 | 391 |
| TQ | 335-411, 572-650, and the diff's hunks | 650 |
| TS | 1-75, 160-348 | 348 |
| WALK | 24-32, 118-128, 320-350, 484-535, 583-590 | 1,030 |
| TRADER | 255-300 | 524 |
| DOOR | 190-240 | 240 |
| CALLS | 40-90 | 90 |
| TRADES | 12-48, 150-200 | 812 |
| FITTING | 17-23, 80-345 | 1,173 |
| COUNTS | 176-184, 208-234, 254-270 | 1,004 |
| LOOK | 12-28 | 859 |
| `real_time_feed.py` | 69-87 | 548 |

- The SDK's `_messages.py`: a search for two names only.
- `his-standing-rules-at-the-tip.md`: one search, which found his rule of 2026-12-27 at line 151.

**Read by script, never printed whole:** the `named` samples of both trade days, their `header.json`, the `finished` headers, and the file of stacks (its `why` texts held and searched for, none printed).

**Cut reads:**
- Check outputs were cut at 260 characters a line, and `failing-first-20231003.txt` at 420 (all 105 lines seen).
- Of the two `test_agent_question` outputs `.before-191611` I saw only the error, count and `EXIT` lines.
- COUNTS 208-234 and 254-270 were cut at 330 characters.
- One print of Q was cut near line 689; I read 684-720 again. Two results saved as too large were read back to their ends.

**Named and not opened:**
- `stored/root/swing_lows.py`;
- the bundled `claude-api` reference (no answer needed it);
- the files under `/home/user/out/s52/review-1126/tip/` (listed only);
- `sizes.jsonl`, except by the plain word search;
- `red_each.py`, except by the same search.

**A departure:** to find the file of stacks I listed file names under `research-union-current` by a recursive pattern. Only that one file was opened from it. Nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16 was opened, nor `/home/user/planes.git`, `/home/user/Markets` or `/home/user/paper-trading-platform`.

**Tool count, counted from the calls:** 22 before this hand-back (6 Read, 16 Bash), 23 with it.
