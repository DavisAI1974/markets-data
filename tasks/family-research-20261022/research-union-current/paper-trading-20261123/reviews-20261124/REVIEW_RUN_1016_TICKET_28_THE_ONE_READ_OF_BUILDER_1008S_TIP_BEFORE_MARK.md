# Reviewer run 1016 (Opus), ticket 28: the one read of builder 1008's tip `b812754` before `mark` is run on the real graph

Its plan and brief: `run-plans/run-1016.json`, `run-plans/briefs-s41-20261225/run-1016.md`. The hand-back, word for word:

# Reviewer run 1016 (Opus): ticket 28, the one read of builder 1008's tip `b812754` before `mark`

**MAY `mark` BE RUN ON THE REAL GRAPH FROM THIS TIP: NO.** Two things must change first, both small. A third is a hole in the rule itself, for the main session to decide.

1. **15 claims are kept out that do not name the test day at all.** `TEST_DAY` (`research_home.py:55`) reads "2023-10-02, 18:30" as a list of trade days ending in the 18th. All 15 are the standing decisions about the 30-minute stretch that builder 1008 flagged. This is a fault in the pattern, not a consequence of Greg's word.
2. **Eight claims that stay in text state a reading or a count of the test day in words.** A rule catches four; the other four need a list by id.
3. **About 153 more claims appear to carry the test day's count without naming the day.** They hold four figures in the fixed trade-day order. The brief's rule asks only about claims that name the day, so the code misses none of what it was told. But his word, "every claim that carries a figure", is not met while they stand.

I ran `due` at the tip on the real graph, read only. It gives 786 marked, 210 staying, 68 unread out of 35,179 claims, the same ids as the builder's lists. No standing mark exists today.

## 1. The rule against the rule decided

**The false naming (`:55`).** The list form ends in `18\b` with nothing said about a colon after it. The 15 claims:
- **Decision:** `claim:b7523b787b99`, `claim:ebc36a5d11bf`, `claim:ec9ebe33f91f`, `claim:0c084f01aebd`, `claim:eacb5ba8020f`, `claim:ec173b36a79e`, `claim:7de5715308e6`, `claim:ef77d52f951c`, `claim:17d1f410088f`
- **Rule:** `claim:ac4053ed2f2e`, `claim:70c3c69a7009`
- **Definition:** `claim:9af8779b126a`, `claim:74272bd8bb07`
- **State:** `claim:fb80e9a595da`
- **Plan:** `claim:6e28ac8dd250`

**The fix, tried in memory:** end the list alternative with `18\b(?!:\d)`.
- It gives 771 marked and 210 staying; exactly these 15 drop out and nothing else moves.
- Put it on the list alternative only. On the whole pattern it also frees `claim:4bcdf0387698` and `claim:756a60198d02`, which hold "20231018:982" and do name the day.

**Why no check saw it:** `_named_claims` in the check file asks the program's own `TEST_DAY`. The new check should name these 15 ids as not due.

**What is taken out before digits are looked for (`:80-93`).** I read all 210 claims that stay. None hides a figure of the test day behind an exclusion, the builder's own additions included.
- **Shapes that could hide one later, none in the graph today:** "lines 312" as a count and "run 14" as a length are both swallowed.
- **Kept out only by an all-digit commit id:** `claim:cedf9291016b`, `claim:ea070b07b66c`, `claim:63173202c667`, `claim:dd192ffc1129`. All are old branch tips; nothing is lost.

**Written forms missed:** "Oct 18th" and "October 18th". No claim holds them today. `\bOct(?:ober)?\.?[ -]*18(?:th)?\b` would hold them.

**The claims that carry the figure without naming the day.**
- I found them with every digit masked. I judged them by wording and by four figures in a row; I did not check each against its source. A few may not be the four trade days.
- 62 of the 153 stand within 12 lines of a line naming the day; the others do not. A rule on nearby lines is therefore not enough.
- Claims giving one total over the four trade days also include the test day. I did not count those.

Semicolons or slashes:
44aad13a97d2 3513b86afc5c c6efe0586860 4be0da9c49ae 915c43a68de4 f0612a6ef676 f6930bd396cd 4b35fb19535b 41ca49ab14bb 55dfe5588f79 d17bbff66e15 d0159e92b777 1edd3a40c123 c18899910879 0f28add11703 8893a9c85eb6 9fff566025de e6e23177a221 49b3464b6f7d b2498dfefdbe 330f058c1f7d 150a57a4bb90 27f202ee41be a0774784ca81 a7c3d9253f7f f3ac79b94e3b 39c9bc3cf2fa e25a95410697 1efd04a7610a 6947038b1790 4d38ba46ca4a 99b2f08c3865 e3822b75f085 5636465f9b6c 81cd77b1eebf fe859cd08f27 2807ea64d758 cabe8d19f11a acb740bce926 4dd63d774431 6eff1494fdf8 075d477e295f ce7b9ea25767 27a290642587 01e04320ee73 dbbbf90dbfce f03dcd5d503e f434979ed96c 8d3cf2ff9f4d 90979c8aef56 2a276a3f4779 16e69c68959e 77f186e23a97 f9e7e0cfe00c e372609fb555 ae0a5b325723 78ba3b937733 d1a82aec592a 2e7eac7a7be8 8bd5c3e34bc0 1298b0f5de09 efb900c26845 d4be44eeca2b 9642a5210be7 27988dcb316b f41c00c2e39d 7ef3e4cd641f 40fd1a8ba1fb 40bfe8fa07c6 59c2dc1d2cf2 22f45a87fd66 082266239bc1 eea159ca69ae 8e51455696a1 1b0e035dfc56 edee0b8590c2 b3eddd7a6754 360169d488c9 bbe45f3faa3c 2839822d6a4e d33ef521e4e2 6d00bd68146d 2e6c231a0445 c6ced09941bd b2f8ee23f1bc 5026c9305c85 9894ab5e9726 e3f663cef828 dfb977242cfa 7d65e11e2018 5b268fb635f7 dac294f7b094 a3ccdc9fb18f 0a37f840248e ed3de4093606 671d8dacba69 11d0fe864984 777bd5ada689 12d931567076 6ca5d269defd 38ec94de5d1f

Commas:
535d1d33a9b6 3003f245cbd9 fd53627c5ed0 911a56444536 f0750e1b110d 0c8804c760be 33cd38488e78 eba6b9236b5a 01e24071fd2b 49763ed48a38 11b62e40575f 7fd7f70640f5 9a78993493ad 07930e45b77f 8382ebc8c8ff 4a85e7f5f305 09b98f7bf4ed 661d0598ff12 203cd22c4336 dba3cbd8f16d a5b0777137be a691286249f5 28d03cdc2069 040754068615 f72a31822f4a 22a8e65e3785 3a735d5ab71e 69fa24b0f007 76ef34e9752a d39f27cddc55 e38788825202 509faf8efb6e a8abb05e9094 ec168f257f70 e165a4a58bf6 c88d5f11ce5b 0e7cb8848dfc 57dceb38cffd 5acc52c3f297 336de5b3763c 7c3ed837ef6e 56da2c141282 2766936dbc20 7732c4c118a6 466c776755ac e597948b4df5 e74f2941f5f3 e362bb3f2335 11afec360e87 5fed1dce2df0 ae4c5b300f3e 9695c1f9625e

- **No digit rule separates these.** Ticket and run lists have the same comma shape. The honest way is this list, confirmed once by an agent and held in the program by id with its reason.
- **It can come after a first `mark`.** Marks only add. Until then no one should say the test day's figures are out of the text.

## 2. The 210 left in text (every one read)

**Eight state a reading or a count of the test day in words:**
- `claim:e1f9d339ff83`, `claim:f5d0936a1792`, `claim:279bf1bed1f4`, `claim:e739ef470ad3`: named in their own words.
- `claim:a91dd5b3fd34`, `claim:d71682319225`, `claim:23b597249011`, `claim:3260524aaa0f`: rows under a head that names the day.

**Borderline, for the main session:**
- `claim:19f40b9664f7`: says a case of that day was looked at.
- `claim:9988ea2c1cb3`: says a passage of that day motivates a choice.
- Neither gives a reading.

**Not readings of the day's trading, in my reading:**
- **Coverage or build checks:** `claim:7157ea139ed1`, `claim:ab2970289d89`, `claim:06d45d9041a3`, `claim:195509231223`, `claim:b1b8aa5af227`, `claim:028b72c34f9a`, `claim:ac1714007286`.
- **Which published report was current:** `claim:f6deac9d15ee`, `claim:9abb1482880d`.

**How the program can tell them:**
- **The four rows: a rule.** A row under a head that names the day is always kept out, digits or not. Those four are the only such claims staying today.
- **The four in their own words: a list by id with its reason.** A word rule on "none", "nothing" or "two" would also take out the rules saying nothing of the day was opened.
- **Claims read later:** the `test-day` verb already prints what stays. Its new lines need reading after each new read of a document.

## 3. The kept-out claims that are not measurements

I read all 48; the 15 that name Greg are among them.

- **15 are the false namings above.** Ten of those name Greg. A session needs them: they say where the paper test runs, that it is his go, that it does not bound the research, and what a research read may open. What put them out was the "18" of a clock time; the figures found were "30" and "19:00". The `:55` fix returns them all with no test-day figure let through.
- **33 truly name the day.** Four are standing words:

| Claim | Why a session needs it | Figure that kept it out | Same word that stays in text |
|---|---|---|---|
| `claim:c74b8f95cf13` | his go for the 30 minutes and for the test | "30" | `claim:b5265bf94633` (the test half) |
| `claim:a1a6fa5cf352` | the day is unseen, the test | "30", from the quote's tail | `claim:582d7b96bee7`, `claim:fee9400a99fb` |
| `claim:7ce566baebd8` | nothing of it is opened | "30", from the quote's tail | `claim:67cb98bcb31c` |
| `claim:c325f8e0dff2` | versions formed on all four trade days | "4", in his own words | `claim:4b64bf04dcaa` |

- **The rule can be narrowed safely for these four.** Taking out "30 minutes" and "the 30" frees exactly the first three of the 771. Taking out "all 4 days" frees exactly the fourth.
- **The other 29** are old branch tips, pods, file counts, pictures and trade numbers of that day. I found no standing rule among them.
- With both changes nothing here needs Greg.

## 4. The verbs and who reads the mark

**The verbs (from reading; I ran none that write):**
- **`mark` twice:** the link's attributes hold no commit or time, so a second run has nothing new to write. The check asserts it.
- **`withdraw` (`:227-232`):** takes only `MEMBER_OF` links that carry `kept_in` and whose claim is no longer due. The old line is kept.
- **The refusal (`:171-174`):** correct. The one file now stands at `a85ec8c7`, not the `6276845c` the builder saw, and 0 claims stand on it.
- **Two things follow from that refusal:**
  - Every later edit of the one file closes `mark` again until it is read. Standing marks hold meanwhile.
  - New claims are unmarked until `mark` is run again.

**The text with the 786 marks laid in memory:**
- 34,393 claim lines, 0 of them marked claims.
- 21 foot lines, adding to 786, each naming the document and the reason. Nothing is dropped silently.
- No line of the text's head names the day. None of the 786 is a registered claim, and there are 0 `CONTRADICTS` links.

**Each place that builds a text:**

| Where | Marked claims |
|---|---|
| `context.build` (`context.py:149-153`) | kept out |
| `ratchet/proposer.py:96`, `ratchet/file_proposer.py:180`, `token_test/trigger.py:133` | kept out; each passes the whole text, foot included |
| `grounding.check_text` (`grounding.py:271`; the verb `grounding text "<sentence>"`) | **not kept out:** prints the text and quote of every match |
| `swarm/reduce.py` `synthesis` | reads claims by event and does not ask the mark |
| `verify.registered_lines`, `verify.conflicts_lines` (in the head of every text) | do not ask the mark; none affected today |

"Reachable by its id" was decided. Reachable by a sentence was not. The main session should decide `grounding text`; a plain line such as "N marked claims also match, by id" would hold both.

## 5. The checks

**What holds.** The old checks were of machinery that is gone, and the new ones ask about every claim of the graph. The checks of the refusal, second run, withdrawal, table heads, foot and list file can each fail.

**Asserted less, or circular:**
- `_named_claims` uses the program's own `TEST_DAY`, which is why the 15 passed.
- `COUNTED` uses `claim:7de5715308e6`, one of the 15, as its example of a time of day. It tests `holds_figure` only, so it stays green.
- The "gone" names and the "owed" lines only guard against a return.

**Must change with the fixes** (lines as they stand at `b812754`):
- Lines 103 and 566-573 assert that figureless table rows stay.
- The `claim:e1f9d339ff83` assertion in the `test-day` check needs another claim.

**Where a failing check prints a claim's words:**
- Lines 103, 150, 548 and 587 show the claim's record or words.
- Lines 283, 290 and 309 show the whole text.
- Any failure using the `marked` or `text_of_all` fixture prints it in the traceback header; `before` holds quotes.

**What stops it:** run the file with `--tb=short --assert=plain`. On a two-check stand-in of my own, a secret word showed 4 lines by default, 2 with `--tb=short` alone, and 0 with both. The assertion messages still give ids.

## 6. `test_ingest_artifacts.py`

- **The two fit.** Builder 1009's `576e4d1` asserts `r["not_reached"] == r["kept_in_the_one_file"]`. `context.py:360` keeps that name, and with no task both lists are sorted. With the 786 marks in memory they came out equal, in order.
- **No other line of that file needs changing.** The two `included + kept_in_the_one_file` lines already allow for marks, and the rest loops over `included`.
- **`test_stage5a_context.py:259` and `:399`** also assert that nothing is left out. They read a pinned commit, so they stay green now. They go red if that pin is moved past the marks.

## What must be done

**Before `mark` (builder, one pass):**
1. `research_home.py:55`: `(?!:\d)` on the list alternative, with a check naming the 15 ids as not due.
2. `research_home.py:151`: a row under a head that names the day is kept out with or without a figure. Its reason, the docstring (`:13`, `:21`) and line 103 and 566-573 of the check change with it.
3. A list by id, with its reason, for `claim:e1f9d339ff83`, `claim:f5d0936a1792`, `claim:279bf1bed1f4`, `claim:e739ef470ad3`. The check fails if an id is no longer in the graph or no longer names the day.
4. In the same pass, not blocking: "30 minutes", "the 30" and "all 4 days" are no figure; "18th" after the month.

**The main session, by hand:**
5. Decide the 153: in the same pass, or as a second pass after the first `mark`. Until then, record that they remain in text.
6. Decide the two borderline claims, and `grounding text`.
7. Read the one file into the graph at its then current commit, run `list`, and read the new `test-day` lines. Then run `mark`, from `/home/user/Markets` with `--platform` given. Bring in `576e4d1` first.
8. Run this check file with `--tb=short --assert=plain`.

**Greg's:** nothing new if his word is held as written. Only if the main session wants the 153 to stay is that his to say.

## What I read, conduct, limits

- **Read whole:** the brief, the head, builder 1008's brief and hand-back, reviewer 1000's report, ticket 28's page, `research_home.py`, the four-file diff, the 210, and the 48 with the 15.
- **In part:** `context.py` (the build), `verify.py`, `grounding.py`, `trigger.py`, `reduce.py` and the other check files at the places named; reviewer 1006's report (the "not_reached" lines); the standing brief (the named sections). The 738 kept-out measurements were read by code only.
- **Test-day figures:** reading the 48 put trade numbers and record counts of that day on my screen. None is repeated here except "982", inside a quoted command form. No daily file was opened.
- **Not run:** any repository check file, any writing verb.
- **Tool calls:** 28 (Read 5, Bash 23), 29 with this hand-back, against 150. No sub-agents, no graph writes. Highest peak 785 MB, no lock needed.
- **Clock:** 20:52:08 UTC at my first reading, 20:54:47 at my last. I cannot read my tokens.
- **Builder 1008's token total:** its record line says 279,549 and the harness 292,587. I could not settle that from here.
