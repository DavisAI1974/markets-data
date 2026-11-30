# Builder run 484, started again (Sonnet): ticket 28, the reading of a whole document as one kept driver

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 7

P6 is pushed with its checks clean. Tool calls: Bash 9, Read 4, plus this hand-back. No model called, nothing written into markets-data or the real graph; checks used scratch clones at named commits.

**P6 commit.** 73e1751, merged into the pushed branch tip 6fadfd7 on ccr-e06e2ba0-esr681. It adds tools/kgraph/read_driver.py (plan-read, take-all, load-all), tests/agent_program/test_read_driver.py, and the manual section "A whole document in three commands". The decisions file is read at dec328955c and the transcripts and graph at e987663f, the same commits runs 478 to 482 used.
- **Checks run (one at a time, pgrep before each):**
  - test_read_driver: 3 passed.
  - test_manual_reading_steps: 5 passed.
  - test_stage4b_extract: 14 passed.
  - test_extract_take: 9 passed.
  - test_consolidate.py was not run.
- **Deal covers the range once.** The deal covers L10627 to L11345 once, in order. It makes 9 pieces, the same cut as the hand cut, and no line is lost or doubled. A second plan-read into the same folder is refused and overwrites nothing.
- **`--only-unread`.** It leaves only the heading lines before the first claim at dec328955c unread.
- **take-all and load-all.**
  - take-all lists run 482's lost piece L11028-11110 as refused ("no message") and takes the other 8.
  - load-all on a scratch graph loads 8 pieces and lists the lost one as not loaded.
  - The 8 loaded pieces write 1201 claims under the same runs as the real graph. 3 or fewer claims differ in id only: a quote that also sits in the lost piece took its plain id from whichever load came first. The test asserts that bound and the reason.
  - A second load adds nothing, and check_all is clean.
- **The deal run 478 to 482 used differs from plan-read's.** The main session's hand deal differs from plan-read's round-robin one, so that case sits apart at the foot of the test with its `# change:` line. The check reassigns the real pieces to the hand deal.
- **`realrecords.scratch_markets_data`.** It now also checks out MANIFEST.json. The 14 tests in test_stage4b_extract and the 9 in test_extract_take still pass with it. I did not run the other check files that import it.

**R1 to R7 in pushed commits, from `git log`.** Both commits are contained in origin/ccr-e06e2ba0-esr681.
- R1 to R4 are in aaa6bfd. That commit also covers the R3 manual text.
- R5, R6, R7 and the foot in every part are in 6064681.
- P5 is in ddf1b60.

**Commands for the decisions file's unread lines 6153 to 10400.** I dry-ran plan-read into scratch with the pieces made at 15,500 bytes. It gives 31 pieces (567,179 bytes), dealt to 8 readers. Replace NNNN with the first free run number. The first line below uses a placeholder, and the third points at a real graph. The run numbers 500 to 507 in my dry run are not claimed.

```
export MARKETS_DATA=/home/user/markets-data
D=tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md
1. python3 -m tools.kgraph.read_driver plan-read --doc markets-data:$D#L6153-L10400 --max-bytes 15500 --out <dir> --readers 8 --first-run NNNN
   (the main session gives each reader its reader-run-NNNN.json list; each reader answers its pieces)
2. python3 -m tools.kgraph.read_driver take-all --dir <dir> --transcripts <folder holding run-NNNN.jsonl[.gz] | NNNN=<file> ...> --out <graph/reads folder>
3. python3 -m tools.kgraph.read_driver load-all --dir <dir> --reads <graph/reads folder>
```

Two things to check before dispatching:
- **Piece sizes.** Some pieces come out at 18,000 to 19,300 bytes. The `--max-bytes` bound appears to apply to the document text, not the whole brief. I did not check this against the existing `prompt --max-bytes` code. If readers need smaller briefs, lower `--max-bytes`.
- **Document commit.** The dry run's source commit is markets-data fef7884a, so the claims will carry that commit, not dec328955c.

**Commands for the consolidation in parts of one read.** These are from the manual lines 116 to 131.
```
python3 -m tools.kgraph.consolidate brief --read run:00NN --out brief.txt --max-bytes 40000
   (writes numbered parts and the stored cut brief.cut.json; each part carries the same foot)
python3 -m tools.kgraph.consolidate apply --read run:00NN --run run:00MM --cut brief.cut.json --part 1:<answer 1> [--part 2:<answer 2> ...]
python3 -m tools.kgraph.consolidate status    (the read is finished when it shows "through the step")
```

## Hand-back 2 of 7

T1 to T8 are pushed to ccr-e06e2ba0-esr681 and their checks are clean. Both working copies, b484b and the old b484, are removed. The branch tip is 69d3a5d. No model was called and nothing was written into markets-data or the real graph.

**Commits (from `git log --no-merges`)**
- e61d4cd: T1 and T2.
- bfe1d44: T3, T4, T5 and the first half of T7.
- 69d3a5d: T6, the second half of T7, and T8.

**Check files run**
- Run: test_extract_take (12 passed), test_read_driver (5), test_extract_pieces_by_bytes, test_manual_reading_steps (5), test_consolidate_parts (11, about 105 s) and test_run_record (38 passed, 15 skipped; none of the skips are the T8 checks).
- Not run: test_consolidate.py.
- Order: for T2, T3 and T6 I wrote the fix before running the check. I confirmed T2 fails on the old code. T3 and T6 I only reasoned about.

**Per point**
- **T1.** `take` refuses only when the cut-off message names a piece asked for. A cut-off answer for another piece is named on screen and in `Taken.cut_off`, and it blocks nothing.
  - Check: run 480 with its last answer (L11254) cut. L10844's whole answer is taken, and L11254 is refused.
  - A cut-off message that names no piece yet blocks nothing, and is named as "a piece it did not get to name".
- **T2.** `load-all` catches any error per piece, with the error's type and words, and goes on. The "still not loaded:" line is always printed.
  - Check: run 481's L10944 reads file cut in half. 7 loaded, 2 not loaded.
- **T3.** `--only-unread` now uses the lines each claim cites, not a run's first-to-last span. Any uncited stretch of 10 lines or fewer is left out, and every range left out is printed as `LEFT OUT L<a>-L<b>: <reason>`.
  - The 10-line limit (`GAP_LINES`) is my choice. The real record's largest uncited gap is 3 lines.
  - Check: load the 8 taken pieces to a scratch graph, then plan again. Only the lost L11028-L11110 is offered, and nothing else is.
- **T4.** The cut's `claims` list is inside `cut_sha`. An edited list is refused ("another read's, or altered").
  - Cuts written before this change no longer verify, so write the brief again.
- **T5.** Part numbers are compared as numbers, so `1` and `01` is a repeat. A non-number is refused.
- **T6.** `_stated_counts` takes each count against its own line range.
  - "L10741-L10843 and L11186-L11253: 157 and 146 claims" gives 157 and 146.
  - Two ranges with one count, or one range with several, gives not stated and never another piece's figure. A later unclear statement does not override an earlier clear one.
  - The screen now says "not stated" in place of "no count".
  - The check on the real hand-back is as it stands plus a separated section with a `# change:` line.
- **T7.**
  - The "current commit" check now plans with the flag at another commit (the AT checkout) and gets all 9 pieces. Its name now says "and says which".
  - Run 482's transcript does hold two answers for L11300-L11345. The check cuts the newer one and shows the older, whole one is not taken.
  - The test is renamed, since run 480's does not.
- **T8.** `keep` and `append` take `--later-start EARLIER_ID[,ID]`.
  - It must name every earlier agent id on record for the run, and only those.
  - `keep` writes `run-NNNN.later-start-<id>.jsonl.gz`. It never writes over, and a start that went on keeps its earlier bytes as `.part<n>`.
  - `append` writes one line to `later-starts.jsonl`. It is refused until the transcript is kept and for the same bytes twice, and `agent-runs.jsonl` stays byte for byte as it was.
  - Without the flag the refusal reads exactly as before.
  - Check: a scratch copy at markets-data 32962802 with run 484's two starts. The fields it writes match the main session's hand-written line (sha, bytes, lines).
  - `auditor_called.analyse(at=32962802)` still shows run 484 with only the first start's id.
  - Because the later-starts line is the main session's own format, the recorder does not write a `report` field.

**Command lines for decisions-file lines 6153 to 10400**

A dry run into scratch gives 31 pieces of 567,179 bytes, dealt to 8 readers.
```
export MARKETS_DATA=/home/user/markets-data
D=tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md
python3 -m tools.kgraph.read_driver plan-read --doc markets-data:$D#L6153-L10400 --max-bytes 15500 --out <dir> --readers 8 --first-run NNNN
python3 -m tools.kgraph.read_driver take-all --dir <dir> --transcripts <folder of run-NNNN.jsonl[.gz] | NNNN=<file> ...> --out <graph/reads>
python3 -m tools.kgraph.read_driver load-all --dir <dir> --reads <graph/reads>
```
Pieces come out at up to 19,261 bytes against 15,500: the brief's wording and layout are counted on top of the document text. If readers need smaller briefs, lower `--max-bytes`.

For a re-read after refusals, run plan-read with `--only-unread`, and read its LEFT OUT lines before dealing.

The consolidation in parts of one read is in the manual (lines 116 to 131):
```
python3 -m tools.kgraph.consolidate brief --read run:00NN --out brief.txt --max-bytes 40000
python3 -m tools.kgraph.consolidate apply --read run:00NN --run run:00MM --cut brief.cut.json --part 1:<answer 1> [--part 2:<answer 2> ...]
python3 -m tools.kgraph.consolidate status
```

**Tool calls in this stretch:** Bash 38, Read 8, Edit 0, Write 0, Grep 0, Glob 0, SubagentHandback 1.

## Hand-back 3 of 7

T9 is pushed to ccr-e06e2ba0-esr681 with its checks clean, and the working copy is removed. No model was called and nothing was written into markets-data or the real graph.

**T9 commit and ordering**
- The T9 commit is 31c0b72. The pushed tip is 5a029f8, a merge of the branch with newer pushes.
- T1 and T2 went first, in e61d4cd, before this message reached me. So the T1, T2 and T9 push is e61d4cd and 31c0b72.
- T3 to T8 are in bfe1d44 and 69d3a5d, as in my earlier hand-back.

**What T9 changes (tools/kgraph/extract.py, `take`)**
- A whole claims JSON that holds one entry for each piece asked for, beside entries for other pieces, is taken for the asked pieces only. The written file holds just those entries.
- The other pieces the same message held are named in `.also_held`. The command line prints "the same message also held entries for ..." and says to take them from their own pieces file.
- `read_driver take-all` prints the same note on the piece's line.
- It stays refused when the asked piece has no entry, or when the message is cut off.
- It also stays refused when any piece is written twice in the message. I made that stricter than you asked: a duplicate of the other piece also refuses.
- The manual's take step says all of this.

**Check (test_extract_take.py)**
- It reads run 503's real transcript at markets-data c4162ae1. Each of its two pieces is taken with its own claims and none of the other's, and `also_held` names the other.
- The pieces file in the check holds only the piece id, which is all `take` reads. I did this because the real pieces files sit in /home/user/out/reads2, not in git. It carries a `# change:` line.
- The refusals were also checked as changes to that real message: an asked piece with no entry, the first piece written twice, and the message cut in half and stopped at the output limit.
- It failed first with the real refusal ("no message of the transcript is the claims JSON for exactly the pieces of the pieces file").
- After the fix, test_extract_take, test_read_driver and test_extract_pieces_by_bytes pass (21 in all), as does test_manual_reading_steps (5).
- I did not re-run take-all on the scratch folder of the eleven scouts' transcripts. Your 2 refusals were both run 503's. Run it again and the two should now be taken.

**Tool calls for this message:** Bash 8, SubagentHandback 1. The earlier stretch's counts stand as in my last hand-back.

## Hand-back 4 of 7

C1 is pushed to ccr-e06e2ba0-esr681 and its checks are clean. The C1 commit is cb25c2c, and the pushed tip is the merge 9ce8713. The working copy is removed. No model was called, and nothing was written into markets-data or the real graph.

**What is built**
- **`tools/kgraph/consolidate_driver.py`** has `plan`, `take-all` and `apply-all`. It calls consolidate's own `brief_parts`, `make_cut` and `apply_parts`, with no copy of them.
- **`tools/kgraph/CONSOLIDATION_READER_BRIEF.md`** is the brief to hand a scout. It covers reading the list, reading each part's brief whole, and writing `{"part": K, "pairs": [...]}` as visible text with the key first. It also says to read the next part in the same reply, and to hand back parts and pair counts in 80 words.
- **The manual** has a new section after "A whole document in three commands": "The consolidation of many reads in three commands".

**How each command behaves**
- **plan.** It writes `<read>.part-KKK-of-NNN.txt` and `<read>.cut.json` per read. A reader's parts are all of one read, at most N each, one `reader-run-NNNN.json` per reader. It refuses before writing if any file exists, and it prints the deal and the count of readers.
- **take-all.** One line per part, taken or refused.
  - A message is tied to its part by the `part` key. Without the key it is tied by order, and only when the reader's pairs messages are as many as the parts dealt.
  - Pairs not in that part of the stored cut give "wrong part", naming the part they are in.
  - A cut-off message refuses its own part only. A part with no answer is refused. An existing file is never written over.
  - A message naming a part not dealt to that reader is listed refused.
  - If a part has several whole messages, the newest is taken and the count of older ones is printed.
- **apply-all.**
  - It applies each taken part against the stored cut under `run:NNNN`.
  - It goes on past any error and prints its words.
  - It prints `STILL UNANSWERED`, then each read's `status` line.
  - A second run adds nothing ("already applied").

**Checks** (test_consolidate_driver.py: 7 passed, 31 s; test_manual_reading_steps: 6 passed)
- **Real record.** They run on a scratch copy of the graph at markets-data fa540c53. run:0482 gives 4 parts at 40,000 bytes, and its stored cut is exactly the brief's own pairs, each in one part. Readers 0478 and 0479 get parts 1-3 and 4. A run with two reads never mixes them in one reader.
- **Failing first.** The check file was run before the module existed and failed on the missing module for all three commands. I did not split that into one failure per command.
- **What the real record does not hold.** No real transcript answers parts of a stored cut. The 2026-11-29 readers answered whole briefs. So the separated section builds reader transcripts from the real claim ids of the real parts of run:0482's cut. The `why` is a plain sentence of mine, and the pairs are applied to the scratch graph only. It covers:
  - keyed messages out of order, one in a code fence;
  - a cut-off message;
  - a keyless message tied by order, and keyless messages refused when the counts differ;
  - a part keyed 1 holding part 2's pairs;
  - an empty list taken as an answer;
  - a take-all rerun refusing to overwrite;
  - a taken file cut short;
  - the read going through the step once the last part is answered.
- **Reader runs.** The test uses runs 478 and 479 as reader runs, because they are AgentRuns in that graph.

**Command lines for reads 478 to 482, 5 parts a reader, first run 504**

A dry run into scratch gives 10 readers (0504 to 0513) and 44 parts. run:0478 has 10 parts, 0479 has 13, 0480 has 9, 0481 has 8 and 0482 has 4.
```
export MARKETS_DATA=/home/user/markets-data
python3 -m tools.kgraph.consolidate_driver plan --reads run:0478,run:0479,run:0480,run:0481,run:0482 --max-bytes 40000 --parts-per-reader 5 --out <dir> --first-run 504
python3 -m tools.kgraph.consolidate_driver take-all --dir <dir> --transcripts <folder of run-NNNN.jsonl[.gz] | NNNN=<file> ...> --out graph/reads
python3 -m tools.kgraph.consolidate_driver apply-all --dir <dir> --reads graph/reads
```
Before `apply-all`, runs 504 to 513 must be recorded as AgentRuns in the graph. `apply-all` applies under `run:NNNN` and reports "is not an AgentRun of the graph" per part otherwise. Do not run `consolidate apply --pairs` for any of these reads once parts are answered.

**Tool calls for this message:** Bash 15, Read 2, Write 2, SubagentHandback 1.

## Hand-back 5 of 7

C2 is pushed to ccr-e06e2ba0-esr681 and its checks are clean. The commit is 34bade5, and the tip is the same commit, since no merge was needed. The working copy is removed. No model was called and nothing was written into markets-data or the real graph.

**Failing check first.** I ran the five new C2 checks before the fix, and all 5 failed. Runs 506 and 509 were taken for their first object per message only. After the fix, test_consolidate_driver passes (12) and test_manual_reading_steps passes (7).

**What `take-all` does now (consolidate_driver.py)**
- **Reading a message.** It walks the text with a JSON decoder, object by object, never splitting on blank lines. Each object with a "part" key is taken for its part, with the same test as before (every pair in that part of the stored cut).
- **Output line.** The line of a part taken this way says "one of N objects in one message", and the result carries `objects_in_message`.
- **Cut-off message.** A message cut off at the limit loses only the object it was cut in. The whole objects before it are taken, and the cut one is refused for its part.
- **Still refused, with the words:**
  - An object with no key in a message of several is refused as an extra line with the part shown as "?". A keyless single-object message is still tied by order, when the counts match.
  - The same part twice with different pairs is refused, naming both places ("message M object J of N"). With identical pairs it is taken once, and the repeat is counted.
  - Text between objects that is not white space or a code fence refuses the objects around it. Text before the first or after the last object is still allowed.
  - A part keyed that is not dealt to the reader, and a wrong-part pair, stay refused.
- **Behaviour change.** A part answered twice in two separate messages used to take the newest. It now refuses when the pairs differ, as you asked.

**Check on the real transcripts (markets-data ae3f75e8)**
- The real reader files and cuts of cons3-deal are copied to scratch, with only the cut path rewritten to the scratch copy.
- The check's own decoder walk finds exactly the five whole objects for each of runs 506 and 509 (parts 1 to 5). All ten parts are taken, each file equal to `{"pairs": that object's pairs}`.
- In the separated `# change:` section, run 506's real last message (parts 4 and 5) is rewritten, with parts 1 to 3 still taken each time:
  - with no key on part 5's object;
  - with part 5 renamed 4, so part 4 is answered twice with different pairs, and with part 4 repeated exactly;
  - with words inserted between the objects, and with each object in its own code fence;
  - cut in the middle of part 5's object, so part 4 is taken and part 5 is refused as cut off.

**The reader brief and manual**
- CONSOLIDATION_READER_BRIEF.md now says one object a part, each with its "part" key, and never split a part over two messages. It also says several objects in one reply are taken, with only white space or a fence between them, and a cut-off message loses only the object it was cut in.
- The manual section says the same.
- The earlier brief check that looked for the words "SAME reply" now looks for "ONE reply". I changed the check to follow the new brief text.

**What to do with the 16 parts that were refused (runs 506 to 510)**

Run take-all again on the same transcripts into `graph/reads`. The 28 parts already taken report "not overwriting" and are left alone. The other 16 should now be taken. I did not run this against the kept transcripts of runs 504 to 513.

**Tool calls for this message:** Bash 12, Edit 0, Write 0, Read 0, SubagentHandback 1.

## Hand-back 6 of 7

Held. I pushed no more after your HOLD, and what ranks nothing is not committed either.

**Pushed (both before the hold; both involve a ranking, so you may want them reverted)**
- 60a563c (D3): a "lower line" section for same-file, same-date pairs in the brief.
- 92cdfad (D2): `supersede(kind="state"|"correction")` lifts the date refusal for "correction". The edge records the kind.

**Uncommitted in /home/user/wt/b484d** (nothing run on it; tests not yet adapted)
- `consolidate.py`, `resolve.py`, `consolidate_driver.py` and `test_consolidate_driver.py` hold a half-built version of the new rule. Candidate pairs are A/B in claim-id order and no date is read. The kinds are correction, withdrawal and answer.
- D4 (`--newest-for NNNN:K`) and `--allow-no-kind` for the second wave are in that same uncommitted `consolidate_driver.py`.
- The commit step can be split to keep D4 and drop the rest.

**Counts** (the listing half, which I have not built)
- Applied SUPERSEDES links: 177, on a copy of markets-data's current graph.
- Taken second-wave pairs not applied (readers 514 to 547, at 87b3647b): 425, from 185 files.
- Estimate: 392 KB of blocks, so about 11 parts of 40,000 bytes.

**Where order or choice between claims is made in `tools/kgraph/` (outside context.py)**
- resolve.py:275-293, `_when`: a claim's date from `said_on` or the file name.
- resolve.py:317-331, `supersede`: refuses a link whose new claim is dated earlier.
- Old `candidates`, still in HEAD: it skips a claim dated later than the read's claim and sorts by date.
- grounding.py:213-215, 286, 325: a claim with a SUPERSEDES link into it is marked "a later claim says otherwise" and not taken as evidence.
- store.py:389-391: `check` reports the superseded claim as no longer addressable.
- Not claims: signal_packet.py:230 (known-at by `knowledge_time` or `said_on`; the tick guard, untouched), extract.py:451 and :520 (newest hand-back statement and newest answer message), auditor_called.py:98 and :116 (newest line of a run), store.py:140 (latest revision).
- Not scanned: verify.py, defend.py and outcome.py beyond a grep.

## Hand-back 7 of 7

E5, E4 and E3 are pushed to ccr-e06e2ba0-esr681 and their checks are clean. The commits are 8bd9b21 (E5 and E4, one change, since both are in `plan-read`) and 9a97158 (E3); the tip is 9a97158. I have started none of E1, E2 or E6. The old D1 to D3 work is discarded, and `--newest-for` is not carried.

**E5 and E4 (8bd9b21)**
- `plan-read` takes `--docs-file F` (one `<repo>:<path>[#L<a>-L<b>]` per line, whole documents and ranges together) in place of `--doc`. It takes `--pieces-per-reader N` in place of `--readers K`: N consecutive pieces per reader, of any documents.
- `plan-read --all-unread` writes `<out>/docs-unread.txt` from the coverage rule and prints the counts. It writes nothing into the graph.
  - A document not read is dealt whole.
  - A changed document is dealt as the lines of today's text that no claim cites. A claim read at an older commit cites where its quote is found today, by two named tests: "exact" and "white space". A quote found by neither cites nothing.
  - A document that is not a committed file is listed with its reason.
- E4: `--only-unread` now offers again every uncited line. Only a stretch of blank or `---` lines alone is named and skipped, with each range printed as `LEFT OUT <document> L<a>-L<b>: <reason>`.
- The pieces of a document partition it exactly; a range is widened to whole entries, as before. `take-all` and `load-all` work on the result unchanged.
- Failing first: three new checks failed on the old driver and pass now. `test_read_driver`: 7 passed.

**Dry run on a scratch copy of the current graph and checkouts**
- Counts: 118 documents (114 not read, 4 changed since read), 23,271 lines to read, 635 pieces, 212 readers at 3 pieces each. The briefs are 4,390,902 bytes in all. It took 45 s.
- The 23,271 lines count the unread lines of the 4 changed documents as well as the 114 whole ones, which is why it is more than coverage's 16,102.
- Exact command:
```
export MARKETS_DATA=/home/user/markets-data
python3 -m tools.kgraph.read_driver --data /home/user/markets-data --platform <paper-trading-platform checkout> plan-read --all-unread --max-bytes 15500 --out <dir> --pieces-per-reader 3 --first-run NNNN
```
- Then `take-all --dir <dir> ...` and `load-all --dir <dir> ...` as before. Add `--retry-thrown-out` to `load-all` if wanted.

**E3 (9a97158)**
- **Kept beside each read.** `load-all` and `extract.load_result` keep every claim the loader refuses. Each is written beside its read as `run-NNNN-<piece name>.thrown-out.json`, with its whole JSON, the piece, the run and the reason. A file is never written over. This was checked on runs 478 to 482: 24 refused claims in 8 files, each equal to the reader's own claim.
- **Listing.** `read_driver thrown-out --reads graph/reads [--from-graph] [--write-files] [--retry-thrown-out]` lists every refusal by reason, by run and by piece. `--from-graph` also reads the 342 `task:thrown-out:` Tasks the loader has always kept, and `--write-files` writes those beside their reads.
- **The named test.** There is one, "relocated": the quote's words, whole and in a row, are on the piece's lines, but not on the lines the reader gave. It uses the loader's own `locate_quote` and nothing looser.
  - A claim refused for a short quote, no text or a bad statement kind is not admitted. It stays listed for a second reading.
  - The loader already ignores white space and line wrap inside a range. So what "relocated" admits is the claim whose quote is on the piece but whose lines are wrong.
  - `--retry-thrown-out` loads the claims this test admits. It writes `retried.json` and marks `admitted_by_test` on each claim.
- **Counts (listing run on a scratch copy of the graph at 87b3647b)**
  - Runs 478 to 482 and 493 to 503: 260 thrown out.
  - By reason: 143 "no quote, or fewer than 6 words" and 117 "quote not on its lines word for word".
  - By run: 478:16, 479:4, 480:14, 481:7, 482:3, 493:55, 494:16, 495:13, 496:9, 497:32, 498:12, 499:8, 500:41, 501:24, 502:2, 503:4.
  - "relocated" would load 115 of the 260. 145 stay listed.
  - All runs in the graph: 342 thrown out (166 short-quote, 176 not on lines); 161 admitted by "relocated".
- Checks: `test_thrown_out.py` (3 passed, 109 s; the three checks are in it) and `test_read_driver` (7 passed, which includes the new `.thrown-out.json` check); `test_manual_reading_steps` 7 passed.
- Not admitted: pieces cut at a commit this worktree lacks (for example the Markets plan document at cfea06b665) can't be re-prepared here. They are listed as "not retried: ... does not have" and nothing is lost.

**Not mine**
- `test_extract_pieces_by_bytes` fails 2. It read the live decisions file, whose lines have since moved, and it fails the same on the tip before my change.
- `test_stage4b_resolve` has 2 failures from commits this worktree lacks; I saw them earlier and left them alone.

**Still to do (reaches me by message):** E1 the deletion (with `test_no_ranking.py` and the list of removed lines), and a re-check of `--newest-for` (D4), which is not carried.

**Tool calls for this stretch:** Bash ~35, Write 1, Read 0, Edit 0, SubagentHandback 1.
