# Reviewer run 1026 (Opus), ticket 28: the short read of builder 1008's further pass (`b812754..397e899`) before `mark`

Its plan and brief: `run-plans/run-1026.json`, `run-plans/briefs-s41-20261225/run-1026.md`. Claims are named by id only; no figure of the test day is in it. The hand-back, word for word:

# Reviewer run 1026 (Opus): ticket 28, the short read of builder 1008's further pass (`b812754..397e899`) before `mark`

**MAY `mark` BE RUN ON THE REAL GRAPH FROM A TIP THAT HOLDS `397e899` AND `576e4d1`: YES**, once the one file is read into the graph at its current commit. All 928 marks it would write follow the decided rule and the decided list. I found no false one, and a mark only adds.

**After that `mark`, the test day's figures are still not all out of a session's text.**
- I found 48 more claims of the same shape as the 153, neither marked nor listed; 47 show the figure in the printed text (heading 2). They need one more commit to `LISTED` and a second `mark`. Doing that commit first saves the second `mark`.
- Two agent briefs still print marked claims' words: `platform_scope brief` and `resolve candidates` (heading 3). Do not run either until they are mended.

I worked on a scratch copy of the graph (removed) with digits masked. Claims are named by id only.

## 1. Reviewer 1016's points against the six commits

| Point | What I measured |
|---|---|
| The 15 false namings (`a07d5af`) | 0 of 15 are due; all 10 true namings are. Without `(?!:\d)`, exactly those 15 come back. On the whole pattern, exactly `claim:4bcdf0387698` and `claim:756a60198d02` are lost, as 1016 said. |
| Can that check fail | Yes, through its ids. Its own pattern `CHECK_FORMS` is a near copy of `TEST_DAY`, so a written form missing from both would pass unseen. |
| Rows under a head (`5161e62`) | The new assertions hold no less. The old ones required figureless rows to stay; the new ones require every row under such a head to be marked. The head line itself is now no row (`claim:d0b94fec1063` stays, rightly). |
| The list (`502de2b`) | 157 ids = 4 + 153, all in the graph, all marked `test_day_listed`, each with its reason and its own foot line. |
| "30 minutes", "the 30", "all 4 days" (`6616a23`) | Frees exactly the four ids named, nothing else. |
| "Oct 18th", "October 18th" | Both name the day. No claim changes today. |

**One shape to know:** a later claim such as "on Oct 18 the move lasted 30 minutes" now holds no figure and would stay in text. None does today. The `test-day` verb would list it, so the reading step in heading 5 catches it.

## 2. The 153, and what else of that shape is in the text

**The two the builder was unsure of are both four-trade-day figures by their source lines.** `claim:8382ebc8c8ff`: its sentence names the four trade days. `claim:777bd5ada689`: the pasted look-up table, one value a trade day.

**48 more, not marked and not listed.** 1016's scan missed the "x of y; x of y; ..." form and the "a; b; c and d" form.

- **Four in trade-day order, shown in the text (41):** c770d1485cbb fd231b4b4874 f0e75c0f302e 3d72c66cb6d2 67b2c258c3e6 b37ea43dd96c e2af1e94dad4 7abb2e9f335d 4c7251d08d33 1f1243fb50ab eed6e2d04a4a f7e92c04df5c d1e681e03218 e6b7541cb427 ef3e7c89aa5e 097f360cd632 1f5fe97c5fdd 6c7ebbaf2085 0ba3af7d24a6 8574b7bcf948 b8b79fd2673d 101b173d7fbd fe2badb9b871 4a64b411b50b 88c1216b1aaf c179332984e6 25cbbfc0b216 ecee4d6c6ac8 1efba45e9bcc f077453dd8ed 8929540ab409 f56559d26b9b 6a082ec8f3af 49f91c7a8e4d 88782c97028f a114345a495d f7dec0221d95 026a335bddc7 d2577527e531 877656d85f44 e52493cbe535
- **The test day's figure alone or in a shorter run (6):** b75641277182 and b61926bd7c20 ("last two trade days"), b33707223fdb and b4982b5078e8 (the fourth value, cut off onto the next line), 3533f3ceb9a3 (two trade days, the second the test), cdbd72708050 (a count of the family work, which covers the test day only).
- **In the quote only (1):** ebcfc18b5e34.

**Three more carry it in the quote but not in the text:** ddc28ea31f77, fdcbf1e7cc42, 71a26b7c1dfc. A session text prints only the text; `grounding text` prints the quote.

**How far this goes:**
- My pattern found all 153 of 1016's list. I judged the rest by wording, and only some against their source lines.
- 85 claims of `ALL_RESEARCH_IN_ONE_PLACE.md` with four figures in a row were sampled, not all read. Those I saw are rows of three named trade days.
- Totals over the four trade days are still in the text and still not listed (for example 524daf83bed9, 6ca06e33202e, c2bc2e399831). 1016 said the same.

## 3. Who prints a claim's words

**The four named places do what the hand-back says.** With 928 marks on the copy, a whole session text held 0 marked claims, and its 27 foot lines add to 928.

**Can the `grounding text` decision tell a figure of the test day: YES.** I took 19 marked claims' own sentences and changed the last digit of one figure. 17 went from "read", naming the claim, to "revise". For 10 of those the answer also said no claim of the graph carries that figure at all. Two causes in `check_text`:
- `grounding.py:281-300` and `:306-320` count marked claims toward the decision.
- `:324-329` searches all claims, marked ones included, for the figure.

The mend: leave marked claims out of both, and say in one plain line, the same for every sentence, that marked claims are not searched.

**Places that do not ask the mark** (at `397e899`):

| Where | What it prints, to whom | Marked claims shown today |
|---|---|---|
| `kgraph/platform_scope.py:164-165` (`brief`) | every claim's text, to an evaluator agent | 924 of 928 |
| `kgraph/platform_scope.py:236` (`list`) | text, on screen | 1 |
| `kgraph/resolve.py:301-302` (`candidates`) | one claim's text for each name, to an agent | 60 |
| `kgraph/read_driver.py:199` and `:208` (`--all-unread`, `left-out`) | the quote, printed and written to a log kept in git | 15 |
| `swarm/refute.py:96` | text, to the refuter | 0 (no marked claim is about an event) |
| `swarm/refute.py:183` | text, written into an Evaluation | 0 |
| `kgraph/defend.py:637`, `:662-664`, `:890`; `show` (`:824`) | registered claims and the claims they rest on | 0 (none marked, none rests on one) |
| `kgraph/verify.py:305` (`unchecked`) | falsifiers | 0 |
| `kgraph/grounding.py:76-77` (`claim`, `node`) | text by id | reachable by id, as decided |

- `plan-read --doc`, the command of the order, does not print those quotes.
- `ratchet/` and `token_test/` take claim words only through `context.build`. I found no place in `decider/` that prints one.
- The new docstring of `research_home.py` ("Every other place that prints a claim's words asks the mark too") is therefore not true yet. The check at `test_research_home_marks.py:601-613` lists who asks the mark, not who prints without asking.

## 4. The counts

**My run agrees with the builder on every figure**, out of 35,179 claims:
- 928 marks: 690 by own words, 81 by table head, 157 by list. The rules alone give 771.
- 206 stay, 68 unread, 0 listed ids missing.
- On the copy `mark` refused at first, as it should. With the refusal lifted it wrote 928; a second `mark` wrote 0, and `withdraw` took none.

**The 206 that stay (all read, masked): 0 give a reading of the day's trading, in words or figures.**
- Two mention it without a reading, as already decided: `claim:19f40b9664f7`, `claim:9988ea2c1cb3`.
- Nine say something of the build, the coverage or which report was current: 7157ea139ed1, ab2970289d89, 06d45d9041a3, 195509231223, b1b8aa5af227, 028b72c34f9a, ac1714007286, f6deac9d15ee, 9abb1482880d.

**The 68 unread are IN the text until then.**
- All come from one file, the platform's `tasty/RUNNING_LIST.md` at commit `e077b2e462`, which is in none of the four checkouts I tried.
- Fetching that commit into the platform checkout makes them readable.
- I see no sign of a leak: none names the day or holds "2023", none has a "|" in its quote, and none is a measurement. Without the file I cannot rule out a table row.

## 5. The order for the main session

**The 30 commits of `b1008marks`:**
- `20fe860` to `c69fa69` (18) are builder 995's. They match the kept mbox by patch id, 18 of 18.
- Reviewer 1000 read the first 17 and named the line that `c69fa69` adds.
- `3a64bf9` to `b812754` (6) are builder 1008's first pass, and reviewer 1016 read the whole tip.
- The last 6 are read here. Nothing in the 30 is unread.

**`576e4d1` is already in Markets HEAD (`816c88d`).** Only `b1008marks` is left to bring in. It shares no changed file with HEAD, and a trial merge gave 0 conflicts.

1. If you want one `mark` instead of two: the commit of heading 2 first, on `b1008marks`.
2. `git merge b1008marks` in `/home/user/Markets`. Then run `test_research_home_marks.py` once there with `--tb=short --assert=plain`, under the heavy lock (2,960 MB). HEAD changed `kgraph/sources.py`, which it stands on.
3. **Missing from the order:** commit every pending edit of `ALL_RESEARCH_IN_ONE_PLACE.md` first, then do not touch that file until `mark` is done. Any later commit of it makes `mark` refuse again.
4. `read_driver plan-read --doc ... --only-unread`, the readers, `take-all`, `load-all`.
5. Take `claim:7a012df4d5c8` out by hand: 1 Claim line and 6 edge lines, as said. On the copy, `check` complained until `manifest` was run, then said "no breach". Two things follow:
   - `eval:388208c651e6` is left with no claim.
   - The CL16 rule version `rulever:platform:CL16@95400eba11` loses this DERIVED_FROM link.
6. `python3 -m tools.kgraph manifest`, then `check`.
7. `research_home --data /home/user/markets-data --platform /home/user/paper-trading-platform list`, then the same with `test-day`.
8. **Read the new `test-day` lines.** That verb prints ids and places only. For the words, print each new id's text and quote through `re.sub(r"\d", "#", ...)`. Compare the ids with today's 206, and read the ones marked "number words: yes" with most care. A new claim giving a reading goes on the list before `mark`.
9. The same command ending `mark --list <folder in markets-data>`.
10. **Missing from the order:** `python3 -m tools.kgraph check` again, the `MANIFEST.json` entry for the list, then the commit.

## 6. Anything fixed, ranked, cut, or asserted less

- **Nothing is ranked or cut at a length,** and I found no check made to pass by asserting less.
- **The one fixed figure** is the check's `(157, 153)`. It goes red whenever an id is added or freed, so the next commit must change it.
- **One loose line:** `len(by_list) >= 157 - ...` in the list check. The count is exactly 157, so it could be an equality.
- **`_unread` in the check file** now uses the program's own `holds_figure`, so a fault there would not show in that count.
- **Trailer:** the commits say `Claude Sonnet 5.6`; the common head asks for the `Fable 5.2` line.

## Open after this read

**A builder (none makes a mark written now wrong):**
1. `research_home.py` `LISTED`: the 48 ids of heading 2, with their reason. The three quote-only ids are for the main session to decide. `(157, 153)` in the check changes with it.
2. `grounding.py:281-329`: marked claims count neither toward the decision nor toward "no claim carries it at all".
3. `platform_scope.py:164`, `:236` and `resolve.py:301`: ask the mark. This comes before either brief is next made.
4. `read_driver.py:199`, `:208`; `refute.py:96`, `:183`; `defend.py:637`, `:662-664`, `:890`; `verify.py:305`: the same.
5. The docstring sentence made true, and a check that finds a printer that does not ask.

**The main session:**
6. The order of heading 5; whether item 1 comes before the first `mark`.
7. Until item 1 and its `mark` are in, do not say the test day's figures are out of the text. Until item 2, no agent uses `grounding text` on a sentence with a figure of the four trade days.
8. The totals over the four trade days: listed or not.
9. Fetch the platform commit of the 68; decide on the leftover evaluation of `7a012df4d5c8`.

**Greg:** nothing new, unless the main session wants the four-day totals to stay. His word is "every claim that carries a figure".

## What I read, conduct, limits

- **Read whole:** the brief, the head, the named sections of the standing brief, 1016's hand-back, the message, both of 1008's hand-backs, every line of the six commits, `research_home.py` from line 52, and the 206 claims (masked).
- **In part:** `context.py`, `grounding.py`, `verify.py`, `defend.py`, `resolve.py`, `platform_scope.py`, `read_driver.py`, `refute.py`, `reduce.py`, `trigger.py`, `outcome.py`, `extract.py` and the proposers at the places named; reviewers 1000 and 1021 by search. Of about 570 claims standing near a mention of the day, I read the first part whole and only measurements after that. The last few lines of that list went unread.
- **Not run:** any check file, `mark` or `withdraw` on the real graph, any agent. No daily file was opened. `graph/` in markets-data is unchanged.
- **Test-day figures:** I printed claim words and source lines only with digits masked.
- **Tool calls:** 46 Bash, 47 with this hand-back, against 120. No sub-agents, no real graph writes. Highest peak read 847 MB, no lock needed. Two small scripts ran without `peak`.
- **Tokens and wall clock:** I cannot read my tokens. My last clock reading was 00:06:28 UTC on 2026-12-26; I took none at the start.
- **Scratch:** scripts and masked outputs are in `/home/user/out/r1026/`.