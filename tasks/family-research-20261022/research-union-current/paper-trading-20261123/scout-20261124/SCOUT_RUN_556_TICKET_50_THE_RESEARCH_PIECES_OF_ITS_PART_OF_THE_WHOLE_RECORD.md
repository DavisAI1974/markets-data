# Scout run 556 (Haiku): ticket 50, the research pieces of its part of the whole record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 556 (Haiku): ticket 50, the research pieces of lines 7797 to 8898 of ROOT_GAMEPLAN_DECISIONS.md

## Answer first

- My part is ROOT_GAMEPLAN_DECISIONS.md lines 7797 to 8898 (the twenty-sixth to the thirtieth session). I read every line of it. The last line read is 8897 ("the main session's own runs on the tip."); 8898 is the blank end of the range.
- Pieces found: 13 (P1 to P13 below). Questions naming a reading nobody has made yet: 12 (Q1 to Q12 below). Items read that are not pieces: listed apart in the last section.
- No trade day is opened by me. The only trade day named in my part for a run is 2023-10-02, and that is a paper run, not a piece (lines 8241 to 8247 and 8373 to 8398). Trade days 2023-10-03, 2023-10-17 and 2023-10-18 are not named in my part for any piece. Where the record names no trade day for a piece, I say so.
- The record's commit ids below are copied from the record's text. I did not run git in this run (no git tool is available to me), so they are not checked against git's output.
- Limits (run-0556.json): max_tool_calls 60, used 19 (not passed). max_model_calls 60, used about 10 turns including this one (not passed). max_tokens 900,000: the harness total is not visible to me; the total_tokens counter in my context read 14,973,088 after my first reads and 14,903,119 after my last read, which is the counter's change and not a measured run total. max_wall_clock_s 3600: not measured by me (no timer is visible to me). No figure was passed that I can measure, so I went on to the end of the job.

## Tool calls by name (19 in all, the hand-back apart)

- Read x16: the inventory brief; head.md; run-0556.json; BRIEF_STANDING_20261124.md (offset 6, limit 21: its "Every agent" section); BRIEF_STANDING_20261124.md (offset 258, limit 60: its last section); ROOT_GAMEPLAN_DECISIONS.md at offsets 7796, 7916, 8036, 8156, 8275, 8395, 8515, 8635 (120 lines each), then the grep output file saved by the harness (a read of the persisted result of the second Grep, to find line numbers in my range), then ROOT_GAMEPLAN_DECISIONS.md at offsets 8754 (120 lines) and 8873 (26 lines). Each join overlaps by one line; the reads cover 7796 to 8898 with no gap.
- Grep x3: "^## " on BRIEF_STANDING_20261124.md (to find its section headings); a whole-file pattern on ROOT_GAMEPLAN_DECISIONS.md for dipole/exhaustion/divergence/depth and related words; a second whole-file pattern for quoted phrases ("figure deleted", "65 per cent", "no ground", "condition 7", "20-second line", "claim:reg", "dipole_peaks", "Codex's two", and similar). The Grep results cover the whole file, so I used them only to find line numbers and read the hits in my range myself.

Standing rules this run followed: the brief's "THERE IS NO RANKING, NOTHING IS LEFT OUT, A LIMIT IS GONE THROUGH" section (BRIEF_STANDING_20261124.md lines 259 to 267). Nothing was ordered, scored or picked. Where the record gives two lines on a piece, both are given.

## Pieces

### P1. Operator discovery coefficients (Codex's discovery pipeline, "operator_coefficients"), with the April engine
- Kind: not said.
- Reading, in the record's words: "market-data window -> log returns -> spectral encoding -> retrieval -> decoder -> operator_coefficients (normally 128 numbers)" (line 7820 to 7822, quoting Codex). Named code: `refrag/adapters/markets_refrag_adapter.py`, `markets_bar_loader.py`, `od_refrag_adapter.py`, `refrag/refrag_discovery/runtime/operator_decoder.py`, `operator_orchestrator.py`, and the originals `markets/vendored_build_kit/_markets_*.py` (7822 to 7825). Branch `od-refrag/markets-handoff`, commit `93ac56f`, 87 files, code and static definitions only (7819). The record also names "both operator tools, the April engine and the discovery pipeline" as "the od part" of ticket 47 (7844 to 7845).
- Laid against: nothing run. The 30-minute test is to run the agents "with and without the operator discovery coefficients to find out the effect of od" (7833 to 7834). The record's reading of it (Claude's, his to correct): the two arms are the same commit of the rules, the same stretch of tape, differing only in the coefficients given to the decider, laid side by side decision by decision with no pooled figure (7840 to 7845).
- Cautions in the record: "READ BY THE MAIN SESSION SO FAR: the branch's README, whole. NOT READ: any of its code. Nothing is said of what the pipeline can or cannot do until its code is read" (7828 to 7830). "Known gap: _markets_combined_info_flow_kfold.py was not located. The gate and centroid exporter need it; coefficient generation does not" (7825 to 7826). The 30-minute test "starts only on his go" (7846 to 7847). Ticket 47 "moves from first on the list to last" (7836 to 7837).
- Later correction or withdrawal: none in lines 7797 to 8898 for this piece.
- Where written in my part: 7818 to 7849 (pipeline 7818 to 7831; the order and the test 7832 to 7849).
- Trade days: none named in my part.

### P2. Per-tick dipole and exhaustion columns of the daily rows (a data layer), left out of what a decider is given
- Kind: not said (a data layer read at the tick; the record does not give its kind).
- Reading, in the record's words: "418 of 458 columns of the daily sheets are not given to a decider" (7972 to 7973, the twenty-fourth session's ticket 38 entry). This reviewer's figures: "27 in the packet, 13 after the fact, 418 not placed", and "the per-tick dipole and exhaustion columns are among what is left out" (7974 to 7975).
- Laid against: the packet of a decider, measured by a reviewer in the twenty-sixth session (7974 to 7975).
- Cautions and later lines (both given): the record's own statement, "EVERY DATA LAYER REACHES THE AGENTS: SAID AGAIN, AND IT WAS NOT FIXED" (7970 to 7971). Later in my part: "TICKETS 38 AND 14 ARE MARKED DONE ... Ticket 38 is the one he said again and again ... all 63 stored layers go through the known-at table, 50 placed in the packet by the time each row became known, the rest named with their reason" (8475 to 8477). The record does not say, in my part, whether the per-tick dipole and exhaustion columns are among the 50 placed or the rest named.
- Where written in my part: 7972 to 7977; 8475 to 8478.
- Trade days: not named in my part.

### P3. Dipole peaks (`root/dipole_peaks.py`): a possible fault, not checked on the data
- Kind: not said.
- Reading: the stored dipole peak program `root/dipole_peaks.py`, named as carried to the next session's start page.
- Laid against: not checked on the data (the record's words, 8058).
- Cautions: "the possible fault in `root/dipole_peaks.py`, not checked on the data" (8058). Carried: "each as one yes or no" (8058 to 8059).
- Later correction or withdrawal: none in my part.
- Where written in my part: 8054 to 8059.
- Trade days: none named in my part.

### P4. The crypto and ng program's own trades: its 20 columns (the program's own trades, a data layer)
- Kind: not said. (Observation and verification status of this program's trades is set in the record's CLAUDE.md, outside my part.)
- Reading: the 20 columns of "the crypto and ng program's own trades" (8056 to 8057), carried to the start page as one of the three points raised from the data-layer read.
- Laid against: not stated in my part.
- Cautions: "each as one yes or no" (8058 to 8059). Nothing in my part says the columns were checked.
- Later correction: none in my part.
- Where written in my part: 8056 to 8059.
- Trade days: not named in my part.

### P5. Second decider, condition 7: skip a with-the-move entry when the 60-second dipole line at the tick stands against it
- Kind: ENTRY (skip), per the second decider's written program.
- Reading, in the record's words: "condition 7 skips a with-the-move entry when the 60-second dipole line at the tick stands against it, by its sign, no number" (8626 to 8628). Builder run 319 was sent on "for the dipole line its decider did not read (the ticket's line and the plan's point [2] name it; the rule files CL11, CX01 and CX02 gave a quoted ground)" (8619 to 8621).
- Laid against: nothing run in my part. "NO REAL QUESTION HOLDS A STATE ... the program's checks put stand-in states on real signal rows, each marked; the state values in those checks are not market data" (8597 to 8601). The claim for condition 7 is registered as `reg-5ec722f37bd7` (8849 to 8850) on the first write (8887 to 8893).
- Counts as written: "its plan of the twenty-ninth session ... says eleven, the count before condition 7: 45" (8706 to 8708, the reviewer run 325 plan of 45 tool calls, not a count of this condition).
- Cautions: "a condition without a natural gas number reads a sign or a direction of move, or is left out and named" (8572 to 8573). The no-crypto-number rule: "the [figure deleted] and the 65 per cent were measured on crypto; his rule of 2026-11-23" (8571 to 8572). "The first check of the program on a real state is the first pass on tape, which is his go (ticket 40)" (8600 to 8601). "G. THE SECOND DECIDER HAS NO REAL STATE TO BE CHECKED ON UNTIL THE 30 MINUTE TEST: 'I'm fine either way'. TAKEN AS: it stands as it is" (8821 to 8822).
- Later correction or withdrawal: none in my part.
- Where written in my part: 8571 to 8573; 8597 to 8601; 8619 to 8629; 8706 to 8708; 8821 to 8822; 8848 to 8850; 8887 to 8893.
- Trade days: not named in my part for the check; the stand-in states are "on real signal rows" (8600), with no day given.

### P6. Second decider: "reads both lines and the depth"
- Kind: not said (the depth is named, not described, in my part).
- Reading: "THE SECOND DECIDER NOW READS BOTH LINES AND THE DEPTH (builder run 319's second part, Markets `1459049` and `d66c259`, checked in git)" (8626 to 8627). "Both lines" are the 60-second dipole line and the 20-second line.
- Laid against: none in my part.
- Cautions: the depth reading is not described in my part; the record does not say what it reads of the depth.
- Later correction or withdrawal: none in my part.
- Where written in my part: 8626 to 8627.
- Trade days: not named in my part.

### P7. Second decider as a whole: its written claims and their ids
- Kind: ENTRY (take or skip at the signal's tick; four conditions and inference claims, per the record).
- Reading: the program and its check file at Markets `2527a9a`, its page `b719c6e`, the control file's line `904506f`, each marked PROPOSED (8594 to 8596). Its claim files are copied to `paper-trading-20261123/claims-20261124/decider_v2/` (8596 to 8598). Each claim is a claim file; at the write there are sixteen (8833 and 8848 to 8853).
- Counts as written, in the order of the record: "Its eleven claim files" (8597); "Fifteen claim files (four conditions, eleven inferences)" (8628 to 8629); "the second decider has SIXTEEN claims" after inference-8 was written again and inference-9 added (8832 to 8833); "the other fourteen claim files still name the program at `1459049`" (8833 to 8834); the sixteen sealed briefs (8851 to 8852).
- The sixteen claim ids, as written at 8848 to 8853: condition-4 `claim:reg-3359f1f1bb0f`; condition-5 `reg-5effbc05fb61`; condition-6 `reg-378ed45c50a7`; condition-7 `reg-5ec722f37bd7`; inference-4a `reg-eb5b1cc6dcd8`; 4b `reg-4156ac062bb1`; 4c `reg-1f8ff89ec91d`; 5a `reg-eaf17e38d737`; 5b `reg-30214eb1a57d`; 6a `reg-e5ac2760ae7f`; 6b `reg-894f1853c391`; 7a `reg-b921e72c5149`; 7b `reg-9c4bfcbd4826`; 7c `reg-f533bd52cbb7`; 8 `reg-a8a7513e5206`; 9 `reg-cf84e8fe0ed3`.
- Laid against: no run of the rules in my part. Check files for the sixteen: `test_decider_v2.py` 13 passed (8714 to 8715, the short-file run on a scratch copy; the count as written). "Run 343 ... BUILDER RUN 343 IS AUDITED (run 344: no limit passed; its own tally 8 short; [A] seen failing first; [C] and [D] had no check written)" (8856 to 8857).
- Cautions: "the state values in those checks are not market data" (8600 to 8601). "The write into the real graph waits for run 343" (8778 to 8779). "THE CHECK SUITE on that copy was started and its state is at the foot of start page AH" (8853 to 8855). The first write: "it made the write with four checks of `test_ingest_artifacts.py` failing, because none of the four shows a fault in what is written" (8890 to 8893).
- Later correction or withdrawal: none in my part.
- Where written in my part: 8594 to 8601; 8619 to 8629; 8700 and 8713 to 8715; 8706 to 8708; 8829 to 8836; 8842 to 8855; 8856 to 8857; 8887 to 8893; 8820 to 8822.
- Trade days: none named in my part. The record says none of the checks read a real state (8597 to 8601).

### P8. No-ground rule: what a decider does when the packet gives no ground
- Kind: ENTRY (take or skip at the signal's tick).
- Reading, the record's own rule (the main session's choice, Greg's to correct): "(1) the rule's own signal is the ground to take; (2) a decider skips when something in the packet speaks against the signal, and says what; (3) a decider SKIPS when the packet does not hold what it needs to read at the signal's tick (no state at the tick, no signal line): it cannot read, so it does not trade ('if we don't have a good signal we should skip'); (4) with the state there and nothing against, the signal stands and the answer is take" (8766 to 8771).
- Greg's words put to him: "1. As is 2. Remove it 3. Do what is best" (8754 to 8755); "SKIP OR TAKE ON NO GROUND: 'Do what is best' (his earlier words to the same question: 'If we don't have a good signal we should skip')" (8762 to 8763). Greg first asked: "Do we have to hard code something or can it decide? If we don't have a good signal we should skip but do we have to write it?" (8732 to 8734).
- Earlier text, before the change: "take or skip on no ground stays as the first decider has it, in one constant, until he answers the sheet" (8572 to 8573). Also: "one of them that is how a decider behaves at the tick (skip or take when the packet gives no ground) is on the sheet" (8455 to 8456).
- What changes, the record's words: "the second decider's answer for case (3), from take to skip" (8771 to 8772). "What does not change: the first decider (registered and challenged; nothing replaced), which is named as taking in case (3)" (8775 to 8776).
- Cautions: "A written program's conditions are all grounds to SKIP, and 'no ground' there means 'nothing speaks against the rule's signal'; set to skip, the second decider would skip every signal and a trial of it would show nothing" (8764 to 8766). The rule is "his to correct" (8763).
- Later correction or withdrawal: none in my part; the rule is said again in 8829 to 8832 (run 343 handed back with the rule in both texts).
- Where written in my part: 8453 to 8456; 8571 to 8573; 8731 to 8734; 8754 to 8776; 8829 to 8832.
- Trade days: none named in my part.

### P9. First written decider: the divergence condition reads the 20-second line; its threshold (record's "[figure deleted]")
- Kind: ENTRY (the first decider's divergence condition, which decides a take or a skip).
- Reading, in the record's words: "the decider reads the 20-second line where the research's divergence read stands" (8451 to 8452, a challenge's point). The threshold is written in the record as "[figure deleted]" (the record's own deletion; the figure is not written here).
- Laid against: the challenge of the ten claims (P10), reviewer run 307 (8443 to 8446). "Nothing was changed in the decider on them, and no claim was revised" (8452 to 8453).
- Cautions: "that the [figure deleted] and the 65 per cent are crypto measurements no ground carries over to natural gas" (8451). "The [figure deleted] of the first written decider does not decide anything of ours" is NOT in my part; it is at line 9106 (grep-seen, outside my part, not read by me). The second decider's note: "the [figure deleted] and the 65 per cent were measured on crypto" (8571 to 8572).
- Later correction or withdrawal, both given: in my part, the question F: "F, THE FIRST DECIDER'S [figure deleted]: 'What is the number and how did we get it?' A QUESTION OF HIS: answered to him; nothing is changed until he says" (8819 to 8820); "NOT ANSWERED ... still his: F (the first decider's [figure deleted]) and Codex's two strategy documents" (8869). Outside my part, seen only in grep output and not read as part of my part: line 9438 "THE [figure deleted] IS DELETED, COMPLETELY"; line 9106 "THE CRYPTO NUMBER IS NOT USED ... the first decider is NOT tried" (both are later lines of the record, outside lines 7797 to 8898; the scout for that part reads them).
- Where written in my part: 8451 to 8453; 8571 to 8573; 8775 to 8776; 8798; 8819 to 8820; 8869.
- Trade days: none named in my part; the record names the crypto measurements as the source of the figure (8571 to 8572).

### P10. First written decider: ten claims, and their ten independent challenges
- Kind: ENTRY (the first written decider's rule claims; the claims' own text is not in my part).
- Reading: "THE TEN CLAIMS OF THE FIRST WRITTEN DECIDER ARE ON THE REAL GRAPH: registered by the main session under the proposer's run 119 (markets-data `cc4c9a36`), scratch copy first, with the code of Markets `10d2185`" (8437 to 8440).
- Laid against: "Each of the ten has an independent challenge on record": reviewer run 307 (Opus), given only the ten sealed briefs; ten challenge files applied with `defend challenge` (markets-data `5cf761e2`, scratch first), ten Evaluation nodes (8443 to 8447).
- Cautions: "Each claim says of itself that it was registered after an outcome had been seen (the decider's page says it was written with the trade days already studied); the tool keeps that and does not refuse it" (8440 to 8442). The box of ticket 04 was marked and taken back the same day because a queued run "ran on the moving tip with the data as it stands: 7 failed, 13 passed" (8457 to 8472). The challenges' points (for the next steps): P9's text, 8449 to 8453.
- Later correction or withdrawal: none in my part for the ten claims. The first decider "is NOT tried" appears outside my part (line 9106, grep-seen, not read by me).
- Where written in my part: 8437 to 8453; 8457 to 8472; 8775 to 8776.
- Trade days: none named in my part.

### P11. Claude's strategy version documents and two CLAUDE.md sections, read by eleven scouts (the pieces inside are not enumerated in my part)
- Kind: not said. These documents hold the research versions (the record calls them "versions"). Their pieces are not listed in my part; this entry gives the record's counts and the record's own description of the reads.
- Reading: "`strategy-20261123-claude/EVIDENCE.md` (388 lines) and `strategy-20261123-claude/VERSIONS.md` (785 lines), cut by the reader's own rule (at a heading or a top-level bullet) into nine pieces of at most 150 lines; and for ticket 08 the two sections of Markets `CLAUDE.md` its done-line names (the trading rules, lines 116 to 260; the dipole research, lines 382 to 413)" (8802 to 8807).
- Counts as written: "Eleven scouts (runs 345 to 355) ... each one piece, extraction mode" (8808 to 8810). "The eleven reads of tickets 07 and 08 are back (scouts 345 to 355, ...): 94, 94, 73, 119, 125, 102, 127, 139, 40, 145 and 38 claims. Every read of the session is kept as a file in `paper-trading-20261123/reads-20261129/`" (8836 to 8838). The mapping of each count to a piece is not in my part.
- Cautions: "NOT LOADED: the second write. Their auditors (356, 357) have plans and were NOT started" (8838 to 8839). The session "ran short before the first write was made" (8839 to 8841). Reads are "JSON only" (8837 to 8838). "By the three reads of this session ... the eleven are expected well under their limits; that is an expectation, not a measure" (8810 to 8811).
- Later correction or withdrawal: none in my part.
- Where written in my part: 8801 to 8811; 8836 to 8841; 8861 to 8868 (D answered "yes" at 8866).
- Trade days: not applicable (documents, not tape).

### P12. Codex's two strategy documents (not read at the time of my part)
- Kind: not said.
- Reading: `strategy-20261123-codex/EVIDENCE.md` (34 lines) and `strategy-20261123-codex/VERSIONS.md` (171 lines), at markets-data `ad109214`, on branch `codex/ng-blind-20261123`, not merged (8812 to 8815). The rule files name four paths; the build checklist counted "3 documents" (8813 to 8814).
- Laid against: not read in my part. "They are not read: the reader takes a document from the working copy only, and that folder was made blind of Claude's (its `BLIND_FORMATION.md`), so bringing it over is his to say" (8815 to 8817).
- Cautions: "NOT ANSWERED ... still his: ... Codex's two strategy documents" (8869).
- Later correction or withdrawal: none in my part. (Later lines outside my part are grep-seen only, at 9053 and 9099; not read by me as part of my part.)
- Where written in my part: 8803 to 8817; 8869.
- Trade days: not applicable.

### P13. Ticket 28's ninety-seven unread documents (a pile of documents; listed here so none is dropped)
- Kind: not said. The record calls them "97 documents" and says their pieces are not known.
- Reading: "the 97 documents of ticket 28 (97 documents unread on 2026-11-24 ...)" is outside my part; in my part: "NOT the 97 documents of ticket 28 and not the reads of tickets 07 and 08, which are still his" (8738 to 8740).
- Laid against: none. "E, TICKET 28 (the 97 unread documents): 'Not yet'. DECIDED BY HIM: they are not read; ticket 28 waits" (8818 to 8819), later "E, TICKET 28 ... 'Only when needed'" (8867 to 8868).
- Cautions and both lines: "not read" (8818 to 8819); "ONLY WHEN NEEDED: a document is read when a ticket needs it, told to him with its limits as the reads of ticket 20 were; no read of the whole pile" (8867 to 8868).
- Where written in my part: 8739 to 8740; 8798; 8818 to 8819; 8867 to 8868.
- Trade days: not applicable.

## Questions in my part naming a reading nobody has made yet (words and file:line)

- Q1 (7828 to 7830): the Codex discovery pipeline's code: "NOT READ: any of its code. Nothing is said of what the pipeline can or cannot do until its code is read."
- Q2 (7850 to 7854): the missing helper `_markets_combined_info_flow_kfold.py`: "DESKTOP MAY HOLD WHAT IS MISSING ... I think desktop might have the missing info we need"; "asking Desktop is his." (not a reading made.)
- Q3 (7833 to 7834): "I want to run the agents with and without the operator discovery coefficients to find out the effect of od." Not started; needs his go (7846 to 7847).
- Q4 (8057 to 8058): "the 20 columns of the crypto and ng program's own trades; the tables that are not on all four daily branches; the possible fault in `root/dipole_peaks.py`, not checked on the data" are "carried on the next session's start page, each as one yes or no" (8056 to 8059). Three readings not made.
- Q5 (8600 to 8601): "The first check of the program on a real state is the first pass on tape, which is his go (ticket 40)."
- Q6 (8636 to 8638; 8648 to 8649): the content test of ticket 20: "whether that counts as 'the content test passing' is his to say"; "Ticket 20 now waits on him (the reads, or what the test is to mean)."
- Q7 (8732 to 8734; answered 8762 to 8763): "Do we have to hard code something or can it decide? If we don't have a good signal we should skip but do we have to write it?" (answered by Greg as "Do what is best"; the main session's choice at 8763 to 8776.)
- Q8 (8455 to 8456; 8572 to 8573): "skip or take when the packet gives no ground ... is on the sheet" (the same question as Q7; the sheet's answer is at 8762).
- Q9 (8797 to 8799; answers at 8800 to 8869): the sheet's questions D to L, of which F is not answered in my part: "F, THE FIRST DECIDER'S [figure deleted]: 'What is the number and how did we get it?' A QUESTION OF HIS: answered to him; nothing is changed until he says" (8819 to 8820); "NOT ANSWERED in that message, still his: F (the first decider's [figure deleted]) and Codex's two strategy documents" (8869).
- Q10 (8812 to 8817): Codex's two strategy documents: "bringing it over is his to say" (8816 to 8817).
- Q11 (8738 to 8740; 8867 to 8868): the 97 unread documents of ticket 28: "Only when needed."
- Q12 (8453 to 8455 and 8762 to 8776): the main session's no-ground choice "his to correct" (8763), with Greg's answer "Do what is best" (8762).

## Not pieces (read, listed so none is dropped)

- The 30-minute test of the deciders (G12): a test that uses the pieces above; it has no piece of its own in my part. Its go and limits: 8175 to 8178 region is outside my part; in my part: 8675 to 8676, 8702 to 8712, 8782, 8799, 8806? (not), and 8822.
- The 2023-10-02 five-minute paper run (run 7be0085a..., GitHub run 10): limits told to him at 8241 to 8247; the run and its branch at 8373 to 8398; no decider, no answers, no model. A run, not a piece.
- Ticket 20's three reads of build documents: 177, 76 and 150 claims from the build checklist, ticket 44's file and start page AG (8793 to 8796). Build-process claims, not pieces of the tape.
- Ticket 46's consolidation, the candidate pairs and the graph's claim counts: outside my part for the most part; in my part, the first write of the graph: 8842 to 8855 and 8887 to 8893 (the write is a graph action, not a piece).
- Code faults (not pieces): `answers.py` silent drops, "the applied count, the key clash, the `crypto_ng.tick.NS` use" (8161 to 8162); "the invented market inputs of the platform's test_answers.py are listed open at the foot of ticket 14: replacing them needs real records of a kept paper run" (8163 to 8165). The record's own words on invented inputs are kept as written.
- Desktop lead and the helper file: see Q2.
- The auditor count check at the thirtieth session close: "`COUNTS runs=351 not_audited=11 ...`" (8870 to 8873). A process figure, not a piece.

## Lines grep saw outside my part (not read as my part; for the scouts of those parts)

These lines were in my Grep output, outside 7797 to 8898. I did not read them as part of my part; they are pointers only: 9053 (Codex's documents, "CODEX'S TWO STRATEGY DOCUMENTS"); 9090 (the crypto handoff's counts, a crypto figure); 9099 to 9100 (Codex's documents brought over); 9106 to 9107 (the crypto number is not used; the first decider is not tried); 9438 and 9444 (the [figure deleted] is deleted); 8975 and 8986 (the first decider's divergence condition's grounds, revision 2).

## Last line read

ROOT_GAMEPLAN_DECISIONS.md line 8897 ("the main session's own runs on the tip."), inside the read at offset 8873 (26 lines, through 8898).
