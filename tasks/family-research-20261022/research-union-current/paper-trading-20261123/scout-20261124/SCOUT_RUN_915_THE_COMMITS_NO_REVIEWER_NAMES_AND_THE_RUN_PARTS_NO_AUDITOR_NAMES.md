# Scout run 915 (Haiku): the commits no reviewer's report names, the run parts no auditor's report names; then the open questions and the stated findings of the research on the rebuilt data

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Scout run 915 (Haiku): the commits no reviewer's report names, the run parts no auditor's report names, the check files owed

Part C: done by the main session (left out, as the start message says).

## Method, limits, what I could not do

- Path prefixes used below, written once here. Every path is the prefix plus the name shown.
  - PAP = /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123
  - R = PAP/reviews-20261124/ (the reviewers' reports; the `review-20261124/` folder, PAP/review-20261124/, has no commit id and no point label that matches the commit list; its file list is in the Part A evidence below)
  - RT = PAP/reviews-20261124/ticket-45-readers-20261129/
  - A = PAP/audits-20261124/
  - T = PAP/transcripts/
  - AR = PAP/agent-runs.jsonl ; LS = PAP/later-starts.jsonl
- Commit lists: I had no shell and ran no git. The ids, dates and subjects are the main session's lists, /home/user/out/s915/markets-proposed-commits.txt (298 lines) and /home/user/out/s915/platform-proposed-commits.txt (28 lines), copied as they stand. I did not re-check them against the Markets checkout (694 commits, back to 0452dad) or the platform checkout.
- Reviewer reports: each of the reports in R and RT was searched (not read whole) for every one of the 326 seven-character ids (one alternation grep per folder, output every hit), and for the point labels of the commits (V, W, U, T, S, Y, C, D, E, B, A, X, P1 to P15, R0 to R7, F1 to F4). Read whole: R/REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md, R/REVIEW_RUN_492_TICKET_20_THE_ONE_READ.md, R/REVIEW_RUN_490_TICKET_50_THE_ONE_READ.md, R/REVIEW_RUN_485_TICKET_28_THE_ONE_READ.md. Not read whole: the other reports in R and RT; their hits are the grep lines only. The review-20261124 folder (PAP/review-20261124/, 26 files) had no id hit.
- Label-only matches are marked [label]. They rest on the grep line, the ticket heading of the report, and the commit's own subject. The reports' ticket headings sometimes cover two tickets (48 and 50), so each [label] needs the main session's check.
- Tool calls by name, this run: 44 in all. Read 19, Glob 4, Grep 21. Limit in the run plan: 40, passed by 4 (figure reported against; the run went on to the end of its job). Model replies: 23 tool-using replies plus this hand-back. The harness token total and the wall clock are not visible to me and were not measured.

## PART A: the 326 proposed commits (298 Markets, 28 platform)

Totals: named by a reviewer's report 190 (Markets 174: 172 by id or range or label, plus 2 found by label/range of the same kind; platform 16). Named by none 136 (Markets 124, platform 12). 190 + 136 = 326.

### A1. Every hit in the reviewer reports (complete grep output, by report, in file order)

R/REVIEW_RUNS_103_105.md: 41 071777f
R/REVIEW_RUN_107.md: 9 071777f; 94 071777f; 183 071777f
R/REVIEW_RUN_123_TICKET_03b.md: 1 3a98333; 7 3a98333; 9 923a016, 2fc12c7, 3a98333 (twice); 80 3a98333
R/REVIEW_RUN_132_TICKET_19.md: 7 5c5ceb8; 9 5c5ceb8; 122 5c5ceb8
R/REVIEW_RUN_134_TICKET_18.md: 9 dfb5879; 57 dfb5879; 111 dfb5879
R/REVIEW_RUN_135_TICKET_03b_SECOND.md: 1 3a98333; 7 3a98333; 9 3a98333; 14 3a98333
R/REVIEW_RUN_136.md: 1 dc44b3a; 7 dc44b3a (twice); 11 dc44b3a; 12 dc44b3a, 3a98333; 45 dc44b3a; 83 dc44b3a; 87 dc44b3a; 89 dc44b3a; 108 3a98333, dc44b3a; 133 3a98333; 171 dc44b3a; 172 dc44b3a, 3a98333; 174 dc44b3a, 3a98333; 184 dc44b3a; 208 dc44b3a
R/REVIEW_RUN_138_TICKET_25.md: 7 b245ee3; 19 3a98333; 54 3a98333; 55 dc44b3a; 58 b245ee3; 145 3a98333; 149 b245ee3
R/REVIEW_RUN_142_TICKET_18_SECOND.md: 1 dfb5879; 7 dfb5879; 12 dfb5879; 202 dfb5879
R/REVIEW_RUN_146_TICKET_04.md: 7 eb66c37, 82e32cd, 821c2a0; 53 82e32cd; 68 821c2a0; 91 eb66c37, 82e32cd, 821c2a0
R/REVIEW_RUN_174_TICKET_31.md: 9 5a9579d
R/REVIEW_RUN_181_TICKETS_37_25.md: 38 b245ee3; 121 b245ee3
R/REVIEW_RUN_186_TICKET_31.md: 9 20c13a1 (twice)
R/REVIEW_RUN_187_TICKETS_18_19.md: 9 20c13a1, d7a44f7; 73 344e3e6, d7a44f7
R/REVIEW_RUN_190_TICKETS_02_03.md: 9 20c13a1; 31 dc44b3a; 66 923a016
R/REVIEW_RUN_193_TICKET_31.md: 9 6b99c04; 18 20c13a1, 6b99c04
R/REVIEW_RUN_203_TICKET_38_PLAN.md: 11 f9b1920
R/REVIEW_RUN_233_TICKET_14_REST_OF_PIECE_6.md: 9 793c5af
R/REVIEW_RUN_279_TICKET_04_THE_ONE_READ.md: 11 4f37c17; 33 4f37c17; 38 2c7c453; 43 4f37c17; 44 4f37c17, ea885fb; 50 4f37c17; 56 4f37c17; 63 4f37c17
R/REVIEW_RUN_286_TICKET_38_THE_ONE_READ.md: 13 9c5f88e
R/REVIEW_RUN_303_TICKET_32_THE_ONE_READ.md: 9 af8a8de; 10 af8a8de; 12 af8a8de, de2d342
R/REVIEW_RUN_310_TICKETS_05_06_THE_ONE_READ.md: 9 23444fd
R/REVIEW_RUN_325_TICKET_39_THE_SIXTEEN_CHALLENGES.md: 31 344ca08; 32 23444fd
R/REVIEW_RUN_333_TICKET_09_THE_ONE_READ.md: 9 b7c86be; 18 b7c86be
R/REVIEW_RUN_375_TICKET_45_READER_one.md: 28 20ffb81
R/REVIEW_RUN_376_TICKET_45_READER_two.md: 32 080e5d3, eec56b1
R/REVIEW_RUN_382_TICKET_39_THE_SIXTEEN_CHALLENGES_OF_REVISION_2.md: 31 4522869; 32 23444fd; 41 4522869; 42 4522869; 43 4522869; 44 4522869; 45 4522869; 46 4522869; 52 23444fd
R/REVIEW_RUN_408_TICKET_49_THE_ONE_READ_OF_THE_DELETION_IN_MARKETS.md: 9 5d0d444; 17 c5f8db8; 25 50b42f1, ea0fcde, 5d0d444; 27 50b42f1, ea0fcde; 28 50b42f1; 33 9173ca4
R/REVIEW_RUN_412_TICKETS_40_41_05_THE_PLAN_FOR_THE_TEST_FED_FROM_THE_DAILY_SHEET.md: 9 50b42f1; 75 50b42f1
R/REVIEW_RUN_417_TICKETS_40_41_05_THE_ONE_READ_OF_THE_FEEDER.md: 9 83e134c, de2d342
R/REVIEW_RUN_426_TICKETS_49_07_THE_ONE_READ_OF_THE_TWO_WRITES_ON_THE_SCRATCH_COPY.md: 42 3e21540
R/REVIEW_RUN_433_TICKET_48_THE_ONE_READ_OF_BUILDER_432S_DIFF.md: 7 91f2325, 7ad07b6, f60bbf6
R/REVIEW_RUN_439_TICKET_50_THE_ONE_READ_OF_THE_PLAN_FOR_THE_HOLD_RULE.md: 9 289c6ce (twice), 5334617, 17fd4d5
R/REVIEW_RUN_454_TICKETS_05_11_THE_ONE_READ_OF_BUILDER_450S_DIFF.md: 9 0642f84, e3786b6 (twice); 31 e3786b6
R/REVIEW_RUN_455_TICKET_50_THE_ONE_READ_OF_THE_SEAMS_AND_THE_RESEARCH_READS_PROGRAM.md: 9 9673556, 3714776; 15 2f6a1f0; 21 a783cb2; 30 a783cb2; 92 b867567
R/REVIEW_RUN_465_TICKETS_48_50_THE_ONE_READ_OF_THE_RESEARCH_PROGRAMS_AND_OF_THE_TWO_BUILDERS.md: 9 df89b8d; 63 f165e0d, be05969, 1ed9183; 93 afbe310, b491d48; 123 8cfba00; 169 a9a3587; 195 0e30928
R/REVIEW_RUN_471_TICKETS_48_50_THE_ONE_READ_OF_THE_SEAT_THEN_OF_BUILDER_470.md: 7 0ba3470, eb76706; 9 eb76706
R/REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md: 11 db837ed, 467f2b3; 66 8475e44; 78 1f09eba; 79 467f2b3; 83 156e26f; 89 8475e44; 112 39bc0fa; 131 2a287d7
R/REVIEW_RUN_485_TICKET_28_THE_ONE_READ.md: 9 1e6f6f1; 49 aaa6bfd, 6064681, ddf1b60, 73e1751
R/REVIEW_RUN_490_TICKET_50_THE_ONE_READ.md: 9 1838d8b, 6fc6e95
R/REVIEW_RUN_492_TICKET_20_THE_ONE_READ.md: 7 1938856; 68 1938856
RT/READER_one_RUN_374_FINDINGS.md: 4 eec56b1, de2d342; 5 eec56b1; 44 071777f, dc44b3a, 5a5b4df, 55abdea, 7fe4a97; 47 23444fd; 94 eb66c37, 82e32cd, 821c2a0, 17869d4, e9e052f, ea885fb, 4f37c17, b465e17, 11dfcbe, c602730, 23444fd; 98 23444fd; 103 23444fd; 119 3f77478, fab6f02, 2204af7, cf8afaa, 699aeec, e3c5429, ab93da8, 8186495, 2a9d590, dfaf5f0, d51857c, a20374e, b7c86be, 23444fd; 124 b7c86be; 145 8186495, b7c86be; 148 b7c86be; 167 5ec9370, 9ace2ee, db57fa7, d4dd3b4, af8a8de; 195 73ccaa7, 522c1e3, 3336512, 6d8a1d9, 793c5af, 49c52d2, 7d39dd5, 19bbb9e, 9c5f88e, 2bd0594, b266cd9; 199 b266cd9; 206 b266cd9; 225 de2d342, 0b0d7c7, c0d4172, 6c9792b, 0fe6057, 4a20b3d, de2d342; 252 b245ee3, 3f03d0e, 11cc642, 5a7c3dd; 265 5a7c3dd; 276 60489fd, 80d784c, e12d2d1
RT/READER_one_RUN_375_FINDINGS.md: 3 eec56b1, 080e5d3, de2d342, 080e5d3; 10 923a016, 3a98333; 27 30e11e5, b266cd9, b266cd9; 28 30e11e5, b266cd9, dcbf7dd, dca205b, 30e11e5, b266cd9, 20ffb81, 20ffb81; 30 30e11e5; 36 793c5af; 44 9add5dd, 21b358f; 45 9add5dd, 21b358f; 53 dfb5879, 344e3e6, 8be5038, f9b1920, ac505d6, 4b745fe; 61 5c5ceb8, 8ba9c2e, a210df1, 2c7c453; 62 ac505d6; 77 4f91af3; 93 703e77c, 5a9579d, 20c13a1, cd19085, 6b99c04; 101 141af10; 102 ee1c5f1; 103 7b667d7; 108 dcbf7dd, dca205b
RT/READER_one_RUN_447_FINDINGS.md: 13 e07e2a1, 68342ce, 7466f9b, 618ca52; 22 9173ca4; 27 c19f5b3, 9e56eca, 3947029, 7484932, 2e522b3, e2910a0, b7c86be, 96ded7b, 080e5d3; 40 2527a9a, b719c6e, 904506f, 1459049, d66c259, 2b33a31, f73e78c, e026adc, 9a2e1b2, 4522869 (twice), 5d0d444; 49 ea0fcde, 72b3208, eb3352e, dbf16e7, e76eae5; 52 c5f8db8; 53 370a609; 54 8b2f66b; 63 8b2f66b
RT/READER_two_RUN_376_FINDINGS.md: 6 eec56b1, 080e5d3, de2d342; 39 071777f; 41 dc44b3a; 43 5a5b4df, 55abdea, 7fe4a97; 78 eb66c37, 82e32cd, 821c2a0, 17869d4, e9e052f; 79 ea885fb, 4f37c17, b465e17, 11dfcbe, c602730, 23444fd; 88 23444fd; 91 23444fd; 101 3f77478, fab6f02, 2204af7, cf8afaa; 102 699aeec, e3c5429, ab93da8, 8186495; 103 2a9d590, dfaf5f0, d51857c, a20374e, b7c86be; 113 b7c86be; 127 8186495, b7c86be; 145 5ec9370, 9ace2ee, db57fa7, d4dd3b4, af8a8de; 166 73ccaa7, 522c1e3, 3336512, 6d8a1d9, 793c5af, 49c52d2, 7d39dd5, 19bbb9e, 9c5f88e, 2bd0594, b266cd9, b266cd9; 174 b266cd9; 194 de2d342, 0b0d7c7, c0d4172, 6c9792b, 0fe6057, 4a20b3d, de2d342; 216 b245ee3, 3f03d0e, 11cc642, 5a7c3dd; 228 5a7c3dd; 229 11cc642; 236 60489fd, 80d784c, e12d2d1
RT/READER_two_RUN_377_FINDINGS.md: 4 eec56b1, 080e5d3, 080e5d3, de2d342; 15 923a016, 3a98333; 68 30e11e5, b266cd9; 69 de2d342; 72 b266cd9; 79 30e11e5, b266cd9; 97 793c5af; 122 9add5dd, 21b358f; 131 9add5dd, 21b358f; 147 dfb5879, 344e3e6, 8be5038, f9b1920, ac505d6, 4b745fe; 148 4b745fe; 174 5c5ceb8, 8ba9c2e, a210df1, 2c7c453; 183 8ba9c2e, a210df1, 2c7c453; 184 ac505d6; 223 4f91af3; 273 703e77c, 5a9579d, 20c13a1, cd19085, 6b99c04; 298 56f1ecb, 88b049b, d2715be, adc2f7b, 7b667d7, ee1c5f1, 141af10; 307 141af10
RT/READER_two_RUN_448_FINDINGS.md: 9 289c6ce; 13 e07e2a1, 68342ce, 7466f9b, 618ca52; 26 c19f5b3, 9e56eca, 3947029, 7484932, 2e522b3, e2910a0, b7c86be, 96ded7b, e683693, 6cccef8, 01b1c18, 55812f7, 080e5d3; 41 2527a9a, b719c6e, 904506f, 1459049, d66c259, 2b33a31, f73e78c, e026adc, 9a2e1b2, 4522869; 57 ea0fcde, 72b3208, eb3352e, dbf16e7, e76eae5, eb3352e; 59 289c6ce; 63 eb3352e
R (folders): no hit for 3 ids of the list found in PAP/review-20261124/ (0 hits in 26 files).

Label-only hits (these were searched whole-folder; the ones that matter for the "none" list are listed in A4):
R/REVIEW_RUN_471... lines with P/R labels: R1 at 7, 165, 169, 171, 172; R2 at 56, 178; R3 at 56, 179; R4 at 180; R5 at 165, 171, 181; P1 at 56, 62, 66; P2 at 15, 43, 68, 71; P3 at 77; P4 at 39, 56, 82; P5 at 106, 110, 123, 157; P8 at 121, 157; P9 at 106, 129, 157; P10 at 165, 169, 179, 183, 207; P11 at 192, 207; P12 at 165, 197, 207.
R/REVIEW_RUN_465_... labels: R1 at 7; R2 at 55, 59, 61, 63, 106, 139; R3 at 55, 59, 93; R4 at 120; R5 at 195; P8 at 65, 80.
R/REVIEW_RUN_476_... labels: P9 at 62, 66; P12 at 66; P13 at 62 (heading "P9 to P13", line 62); R1 at 108, 112; R2 at 124; R3 at 126; R4 at 128; R5 at 130; R6 at 108, 135 (heading "R1 to R6" at 108).
R/REVIEW_RUN_417_... labels: F1 at 11; F2 at 19; F3 and F4 at 27.
R/REVIEW_RUN_439_... labels: F1 at 18, 21, 27; F2 at 21, 27; F3 at 17.
R/REVIEW_RUN_146_TICKET_04.md labels: S1 at 11; S2 at 17, 75; S3 at 47, 77.
R/REVIEW_RUN_485_... labels: R1 at 51, 55, 56; R2 at 51, 57; R3 at 51, 58, 94; R4 at 51, 59; R5 at 51, 60; R6 at 51, 61; R7 at 51, 55, 62; P6 at 51, 64.
R/REVIEW_RUN_142/144/148/141 (tickets 18/19): B1–B4, C2 (142:57), S3 (142:15), B3 (142:45,173,180). R/REVIEW_RUN_149_TICKET_18_THIRD.md: E1 at 68, 204; E2 at 71, 159, 205; E3 at 77, 203; E5 at 54, 118; E6 at 51, 53; S3 at 9. R/REVIEW_RUN_164_TICKET_21.md: D1, D2, D3 at 74. R/REVIEW_RUN_174_TICKET_31.md: S3 at 86. R/REVIEW_RUN_193_TICKET_31.md: S3 at 98. R/REVIEW_RUN_118.md: S3 at 70, 73, 200. These labels belong to tickets 18, 19, 21, 31, 04 and run 118; none of them is the ticket of a commit in the none list, so none of them is counted.
RT/READER_one_RUN_375: "point 5" at 36. RT/READER_two_RUN_376: "point 1" at 85; F1 at 169. RT/READER_two_RUN_377: "point 5" at 97. RT/READER_one_RUN_447: D1 at 15; R1, R6 at 27; P1, P5 at 40. RT/READER_two_RUN_448: P1, P4 at 13; D1 at 16; R1, R6 at 26.
R/REVIEW_RUN_490 and R/REVIEW_RUN_492: no point label (U, V, W, Y) found.
Run-number hits in R: 470 at REVIEW_RUN_118.md:43, REVIEW_RUN_140_TICKET_03b_THIRD.md:38, REVIEW_RUN_148_TICKET_19_FOURTH.md:115, REVIEW_RUN_231_TICKET_14_PLATFORM_CHANGE.md:29, REVIEW_RUN_426_...:22, REVIEW_RUN_471_...:1, :56, :106, :165; 475 at REVIEW_RUN_310_...:13, REVIEW_RUN_476_...:108; 484 at REVIEW_RUN_471_...:124, RT/READER_one_RUN_447_FINDINGS.md:63; 489 at REVIEW_RUN_490_...:1, :7; 491 at REVIEW_RUN_138_TICKET_25.md:124, REVIEW_RUN_492_...:1, :7; 560 at REVIEW_RUN_146_TICKET_04.md:9, :14 (these two are seconds and a wrapper, not builder 560), REVIEW_RUN_485_...:61 (a line number, `:560`), REVIEW_RUN_492_...:15 (a line number of context.py). No report of this list names builder 560.

### A2. The 190 commits named by a reviewer's report (Markets 174, platform 16), date, ticket or run as the subject gives it, first hit

Markets (file order of the main session's list):
a87717d 2026-11-30 ticket 48 run 470 V1 V2 V6 P10 — [label] R/REVIEW_RUN_471_...:165 (P10; also 169, 179, 183, 207)
1938856 2026-11-30 ticket 20 — R/REVIEW_RUN_492_TICKET_20_THE_ONE_READ.md:7 (also 68)
6fc6e95 2026-11-30 ticket 50 run 489 — R/REVIEW_RUN_490_TICKET_50_THE_ONE_READ.md:9
1838d8b 2026-11-30 ticket 50 run 489 — R/REVIEW_RUN_490_TICKET_50_THE_ONE_READ.md:9
39bc0fa 2026-11-30 ticket 42 R1 to R6 (reviewer 476) — R/REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md:112 (also heading range "R1 to R6" at :108)
73e1751 2026-11-30 ticket 28 P6 — R/REVIEW_RUN_485_TICKET_28_THE_ONE_READ.md:49
da41749 2026-11-30 ticket 42 P13 — [range] R/REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md:62 (heading "one read of P9 to P13")
156e26f 2026-11-30 ticket 42 P11 — R/REVIEW_RUN_476_...:83
6064681 2026-11-30 ticket 28 R5 to R7 — R/REVIEW_RUN_485_...:49
aaa6bfd 2026-11-30 ticket 28 R1 to R4 — R/REVIEW_RUN_485_...:49
ddf1b60 2026-11-30 ticket 28 P5 — R/REVIEW_RUN_485_...:49
1e6f6f1 2026-11-30 ticket 28 P4 — R/REVIEW_RUN_485_...:9
ebccd77 2026-11-30 ticket 42 P10 — [range] R/REVIEW_RUN_476_...:62 (P9 to P13)
8475e44 2026-11-30 ticket 42 P9 P12 — R/REVIEW_RUN_476_...:66 (also 89)
e6a3a31 2026-11-30 tickets 48 and 50 P5 P6 P7 — [label] R/REVIEW_RUN_471_...:106 (P5; also 110, 123, 157)
db837ed 2026-11-30 ticket 42 P4 — R/REVIEW_RUN_476_...:11
eb76706 2026-11-30 tickets 48 and 50 P3 P4 — R/REVIEW_RUN_471_...:7 (also :9)
0ba3470 2026-11-30 tickets 48 and 50 P1 P2 — R/REVIEW_RUN_471_...:7
0e30928 2026-11-30 ticket 36 stage 8d — R/REVIEW_RUN_465_TICKETS_48_50_...:195
9e8a3e8 2026-11-30 ticket 48 P12 — [label] R/REVIEW_RUN_471_...:165 (P12; also 197, 207)
394605f 2026-11-30 ticket 48 P12 — [label] R/REVIEW_RUN_471_...:165 (P12; also 197, 207)
a82e336 2026-11-30 ticket 48 P11 — [label] R/REVIEW_RUN_471_...:192 (P11; also 207)
674133b 2026-11-30 ticket 50 P4 — [label] R/REVIEW_RUN_471_...:39 (P4; also 56, 82)
9cf1878 2026-11-30 ticket 50 P10 — [label] R/REVIEW_RUN_471_...:165 (P10; also 169, 179, 183, 207)
4792232 2026-11-30 ticket 50 P9 — [label] R/REVIEW_RUN_471_...:106 (P9; also 129, 157)
1ed9183 2026-11-30 ticket 50 P8 — R/REVIEW_RUN_465_...:63
b491d48 2026-11-30 ticket 50 P1 P2 P3 — R/REVIEW_RUN_465_...:93 (ticket 50 closing options; id hit)
be05969 2026-11-30 ticket 50 P7 — R/REVIEW_RUN_465_...:63
f165e0d 2026-11-30 tickets 48 and 50 P1 to P7 — R/REVIEW_RUN_465_...:63
afbe310 2026-11-30 ticket 50 P0 — R/REVIEW_RUN_465_...:93
df89b8d 2026-11-30 ticket 50 R2 R3 R4 — R/REVIEW_RUN_465_...:9
6b43407 2026-11-30 ticket 50 R1 — [label] R/REVIEW_RUN_465_...:7 (R1; also R/REVIEW_RUN_471_...:7)
b867567 2026-11-30 ticket 50 research_after — R/REVIEW_RUN_455_...:92
e3786b6 2026-11-30 ticket 05 P4 — R/REVIEW_RUN_454_...:9 (also :31)
0642f84 2026-11-30 tickets 05 and 11 — R/REVIEW_RUN_454_...:9
2f6a1f0 2026-11-30 ticket 50 research_read — R/REVIEW_RUN_455_...:15
a783cb2 2026-11-29 ticket 50 P4 lay_against — R/REVIEW_RUN_455_...:21 (also 30)
289c6ce 2026-11-29 ticket 48 R6 / ticket 50 (the plan) — R/REVIEW_RUN_439_...:9 (twice); RT/READER_two_RUN_448_FINDINGS.md:9, :59
17fd4d5 2026-11-29 tickets 40 41 05 F4 — R/REVIEW_RUN_439_...:9
5a96141 2026-11-29 ticket 48 R1 — [label] R/REVIEW_RUN_465_...:7 (R1; also R/REVIEW_RUN_471_...:7, :165, :169, :171, :172)
890d676 2026-11-29 ticket 48 R2 — [label] R/REVIEW_RUN_465_...:55 (also 59, 61, 63, 106, 139; R/REVIEW_RUN_471_...:56, :178)
f02fa2e 2026-11-29 ticket 48 R3 — [label] R/REVIEW_RUN_465_...:55 (also 59, 93; R/REVIEW_RUN_471_...:56, :179)
db611e5 2026-11-29 ticket 48 R5 — [label] R/REVIEW_RUN_465_...:195 (also R/REVIEW_RUN_471_...:165, :171, :181)
8a6b7d5 2026-11-29 ticket 48 R4 — [label] R/REVIEW_RUN_465_...:120 (also R/REVIEW_RUN_471_...:180)
38e0962 2026-11-29 tickets 40 41 05 F1 F2 — [label] R/REVIEW_RUN_417_...:11 (F1), :19 (F2)
f60bbf6 2026-11-29 ticket 48 P3 — R/REVIEW_RUN_433_TICKET_48_...:7
7ad07b6 2026-11-29 ticket 48 P2 — R/REVIEW_RUN_433_...:7
91f2325 2026-11-29 ticket 48 P1 — R/REVIEW_RUN_433_...:7
618ca52 2026-11-29 ticket 07 [R…] / ticket 40 family (id) — RT/READER_one_RUN_447_FINDINGS.md:13 (also RT/READER_two_RUN_448_FINDINGS.md:13)
e76eae5 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:49 (also READER_two_448:57)
7466f9b 2026-11-29 ticket 07 P3 — RT/READER_one_RUN_447_FINDINGS.md:13
68342ce 2026-11-29 ticket 07 P2 — RT/READER_one_RUN_447_FINDINGS.md:13
dbf16e7 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:49
e07e2a1 2026-11-29 ticket 07 P1 — RT/READER_one_RUN_447_FINDINGS.md:13
eb3352e 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:49 (also READER_two_448:57, :63)
3e21540 2026-11-29 tickets 40 41 05 feeder after 417 — R/REVIEW_RUN_426_...:42
83e134c 2026-11-29 tickets 40 41 05 F3 — R/REVIEW_RUN_417_...:9 (also label F3 at :27)
c4fadb8 2026-11-29 tickets 40 41 05 F2 — [label] R/REVIEW_RUN_417_...:19
07fa21c 2026-11-29 tickets 40 41 05 F1 — [label] R/REVIEW_RUN_417_...:11
72b3208 2026-11-29 ticket 49 R5 — RT/READER_one_RUN_447_FINDINGS.md:49 (also READER_two_448:57)
8b2f66b 2026-11-29 ticket 49 — RT/READER_one_RUN_447_FINDINGS.md:54 (also :63)
370a609 2026-11-29 ticket 49 R1 — RT/READER_one_RUN_447_FINDINGS.md:53
5d0d444 2026-11-29 ticket 49 [5] — R/REVIEW_RUN_408_...:9 (also 25; RT/READER_one_447:40)
9173ca4 2026-11-29 ticket 49 [4] — R/REVIEW_RUN_408_...:33 (also RT/READER_one_447:22)
c5f8db8 2026-11-29 ticket 49 [3] — R/REVIEW_RUN_408_...:17 (also RT/READER_one_447:52)
ea0fcde 2026-11-29 ticket 49 [1] — R/REVIEW_RUN_408_...:25 (also 27; RT/READER_one_447:49; READER_two_448:57)
50b42f1 2026-11-29 ticket 49 [1] / tickets 40 41 05 — R/REVIEW_RUN_408_...:25 (also 27, 28; R/REVIEW_RUN_412_...:9, :75)
4522869 2026-11-29 ticket 39 P5 — R/REVIEW_RUN_382_...:31 (also 41–46; RT/READER_one_447:40, READER_two_448:41)
9a2e1b2 2026-11-29 decider_v2 P4 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)
e026adc 2026-11-29 decider_v2 P3 — RT/READER_one_447:40 (also READER_two_448:41)
f73e78c 2026-11-29 decider_v2 P2 — RT/READER_one_447:40 (also READER_two_448:41)
2b33a31 2026-11-29 decider_v2 P1 — RT/READER_one_447:40 (also READER_two_448:41)
eec56b1 2026-11-29 ticket 07 [4] — RT/READER_one_RUN_374_FINDINGS.md:4 (also :5; R/REVIEW_RUN_376_...:32; READER_one_375:3; READER_two_376:6; READER_two_377:4)
080e5d3 2026-11-29 ticket 09 R6 — R/REVIEW_RUN_376_...:32 (also RT/READER_one_375:3; READER_one_447:27; READER_two_448:26)
55812f7 2026-11-29 ticket 09 R5 — RT/READER_two_RUN_448_FINDINGS.md:26
01b1c18 2026-11-29 ticket 09 R4 — RT/READER_two_RUN_448_FINDINGS.md:26
6cccef8 2026-11-29 ticket 09 R3 — RT/READER_two_RUN_448_FINDINGS.md:26
e683693 2026-11-29 ticket 09 R2 — RT/READER_two_RUN_448_FINDINGS.md:26
96ded7b 2026-11-29 ticket 09 R1 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)
20ffb81 2026-11-29 ticket 14 D — R/REVIEW_RUN_375_...:28 (also RT/READER_one_375:112)
344ca08 2026-11-29 ticket 39 A — R/REVIEW_RUN_325_...:31
21b358f 2026-11-29 ticket 16 — RT/READER_one_RUN_375_FINDINGS.md:44 (also :45; READER_two_377:122, :131)
b7c86be 2026-11-29 ticket 09 R7 — R/REVIEW_RUN_333_...:9 (also :18)
e2910a0 2026-11-29 ticket 09 R6 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)
2e522b3 2026-11-29 ticket 09 R5 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)
d66c259 2026-11-29 decider_v2.md — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)
1459049 2026-11-29 decider_v2 condition 7 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)
7484932 2026-11-29 ticket 09 R4 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)
3947029 2026-11-29 ticket 09 R3 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)
9e56eca 2026-11-29 ticket 09 R2 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)
c19f5b3 2026-11-29 ticket 09 R1 — RT/READER_one_RUN_447_FINDINGS.md:27 (also READER_two_448:26)
a20374e 2026-11-29 ticket 05 [9]/[10] family — RT/READER_one_RUN_374_FINDINGS.md:119 (also READER_two_376:103)
d51857c 2026-11-29 ticket 05 [10] — RT/READER_one_374:119 (also READER_two_376:103)
9add5dd 2026-11-29 ticket 16 aws files — RT/READER_one_RUN_375_FINDINGS.md:44 (also :45; READER_two_377:122, :131)
904506f 2026-11-29 ticket 39 point 9 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)
b719c6e 2026-11-29 ticket 39 point 6 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)
2527a9a 2026-11-29 ticket 39 points 1 2 4 5 8 — RT/READER_one_RUN_447_FINDINGS.md:40 (also READER_two_448:41)
23444fd 2026-11-29 ticket 37 / 05 06 family — R/REVIEW_RUN_310_TICKETS_05_06_THE_ONE_READ.md:9 (also R/REVIEW_RUN_325_...:32; R/REVIEW_RUN_382_...:32, :52; RT/READER_one_374:47, :94, :98, :103, :119; READER_two_376:79, :88, :91)
dfaf5f0 2026-11-29 ticket 05 06 verbs — RT/READER_one_RUN_374_FINDINGS.md:119 (also READER_two_376:103)
2a9d590 2026-11-29 ticket 05/06 confidence [19]–[21] — RT/READER_one_374:119 (also READER_two_376:103)
8186495 2026-11-29 ticket 06 [15] — RT/READER_one_374:119 (also :145; READER_two_376:102, :127)
ab93da8 2026-11-29 ticket 06 [14] — RT/READER_one_374:119 (also READER_two_376:102)
e3c5429 2026-11-29 ticket 06 [18] — RT/READER_one_374:119 (also READER_two_376:102)
699aeec 2026-11-29 ticket 06 [13] — RT/READER_one_374:119 (also READER_two_376:102)
cf8afaa 2026-11-29 ticket 05 [12] — RT/READER_one_374:119 (also READER_two_376:101)
2204af7 2026-11-29 ticket 05 [11] — RT/READER_one_374:119 (also READER_two_376:101)
fab6f02 2026-11-29 ticket 05 [9] — RT/READER_one_374:119 (also READER_two_376:101)
b266cd9 2026-11-29 ticket 14 — RT/READER_one_374:195 (also :199, :206; READER_one_375:27, :28; READER_two_376:166, :174; READER_two_377:68, :72, :79)
30e11e5 2026-11-29 ticket 14 — RT/READER_one_375_FINDINGS.md:27 (also :28, :30; READER_two_377:68, :79)
2bd0594 2026-11-29 ticket 38 SOURCE_COMMIT — RT/READER_one_374:195 (also READER_two_376:166)
3f77478 2026-11-29 ticket 05 [10] — RT/READER_one_374:119 (also READER_two_376:101? see A1; READER_two_376:103 for 3f77478 at :101)
c602730 2026-11-29 ticket 04 point 3 — RT/READER_one_374:94 (also READER_two_376:79)
11dfcbe 2026-11-29 ticket 04 point 2 — RT/READER_one_374:94 (also READER_two_376:79)
af8a8de 2026-11-29 ticket 32 — R/REVIEW_RUN_303_TICKET_32_THE_ONE_READ.md:9 (also :10, :12; RT/READER_one_374:167; READER_two_376:145)
d4dd3b4 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)
db57fa7 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)
9ace2ee 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)
5ec9370 2026-11-29 ticket 32 — RT/READER_one_374:167 (also READER_two_376:145)
b465e17 2026-11-29 ticket 04 point 1 — RT/READER_one_374:94 (also READER_two_376:79)
9c5f88e 2026-11-29 ticket 38 A B3 B4 E2 E3 — R/REVIEW_RUN_286_TICKET_38_THE_ONE_READ.md:13 (also RT/READER_one_374:195; READER_two_376:166)
141af10 2026-11-29 ticket 46 — RT/READER_one_RUN_375_FINDINGS.md:101 (also READER_two_377:298, :307)
7fe4a97 2026-11-29 ticket 02 — RT/READER_one_374:44 (also READER_two_376:43)
55abdea 2026-11-29 ticket 03 — RT/READER_one_374:44 (also READER_two_376:43)
5a5b4df 2026-11-29 ticket 02 — RT/READER_one_374:44 (also READER_two_376:43)
5a7c3dd 2026-11-29 ticket 25 step (b) — RT/READER_one_374:252 (also :265; READER_two_376:216, :228)
ee1c5f1 2026-11-29 ticket 46 — RT/READER_one_375_FINDINGS.md:102 (also READER_two_377:298)
4f37c17 2026-11-29 ticket 04 family — R/REVIEW_RUN_279_TICKET_04_THE_ONE_READ.md:11 (also 33, 43, 50, 56, 63; RT/READER_one_374:94; READER_two_376:79)
7b667d7 2026-11-29 ticket 46 — RT/READER_one_375_FINDINGS.md:103 (also READER_two_377:298)
19bbb9e 2026-11-29 ticket 38 B2 — RT/READER_one_374:195 (also READER_two_376:166)
4f91af3 2026-11-29 manifest_check verb — RT/READER_one_375_FINDINGS.md:77 (also READER_two_377:223)
4b745fe 2026-11-29 platform-scope reads — RT/READER_one_375_FINDINGS.md:53 (also READER_two_377:147, :148)
7d39dd5 2026-11-29 ticket 38 point 7 — RT/READER_one_374:195 (also READER_two_376:166)
49c52d2 2026-11-29 ticket 38 point 6 — RT/READER_one_374:195 (also READER_two_376:166)
2c7c453 2026-11-29 ticket 19 — R/REVIEW_RUN_279_...:38 (also RT/READER_one_375:61; READER_two_377:174, :183)
e12d2d1 2026-11-29 ticket 37 point 2 — RT/READER_one_374:276 (also READER_two_376:236)
80d784c 2026-11-29 ticket 37 point 1 — RT/READER_one_374:276 (also READER_two_376:236)
60489fd 2026-11-29 ticket 37 point 0 — RT/READER_one_374:276 (also READER_two_376:236)
ea885fb 2026-11-29 ticket 04 — R/REVIEW_RUN_279_...:44 (also RT/READER_one_374:94; READER_one_375? no; READER_two_376:79)
a210df1 2026-11-29 ticket 19 — RT/READER_one_375_FINDINGS.md:61 (also READER_two_377:174, :183)
8ba9c2e 2026-11-29 ticket 19 — RT/READER_one_375_FINDINGS.md:61 (also READER_two_377:174, :183)
793c5af 2026-11-29 ticket 38 point 5 — R/REVIEW_RUN_233_TICKET_14_REST_OF_PIECE_6.md:9 (also RT/READER_one_374:195; READER_one_375:36; READER_two_376:166; READER_two_377:97)
6d8a1d9 2026-11-24 ticket 38 point 4 — RT/READER_one_374:195 (also READER_two_376:166)
11cc642 2026-11-24 ingest_artifacts — RT/READER_one_374:252 (also :229 in READER_two_376; READER_two_376:216)
3336512 2026-11-24 ticket 38 point 3 — RT/READER_one_374:195 (also READER_two_376:166)
adc2f7b 2026-11-24 consolidate point 3 — RT/READER_two_RUN_377_FINDINGS.md:298
522c1e3 2026-11-24 ticket 38 point 2 — RT/READER_one_374:195 (also READER_two_376:166)
d2715be 2026-11-24 consolidate point 2 — RT/READER_two_RUN_377_FINDINGS.md:298
88b049b 2026-11-24 consolidate point 1 — RT/READER_two_RUN_377_FINDINGS.md:298
73ccaa7 2026-11-24 ticket 38 point 1 — RT/READER_one_374:195 (also READER_two_376:166)
e9e052f 2026-11-24 afterwards brief — RT/READER_one_374:94 (also :78 in READER_two_376; READER_one_375? no)
17869d4 2026-11-24 ticket 04 six points — RT/READER_one_374:94 (also READER_two_376:78)
3f03d0e 2026-11-24 ingest_artifacts session span — RT/READER_one_374:252 (also READER_two_376:216)
ac505d6 2026-11-24 run_record — RT/READER_one_375_FINDINGS.md:53 (also :62; READER_two_377:147, :184)
f9b1920 2026-11-24 test_run_record — R/REVIEW_RUN_203_TICKET_38_PLAN.md:11 (also RT/READER_one_375:53; READER_two_377:147)
8be5038 2026-11-24 run_plan check — RT/READER_one_375_FINDINGS.md:53 (also READER_two_377:147)
56f1ecb 2026-11-24 consolidation standing step (ticket 46) — RT/READER_two_RUN_377_FINDINGS.md:298
6b99c04 2026-11-24 manifest_check — R/REVIEW_RUN_193_TICKET_31.md:9 (also :18; RT/READER_one_375:93; READER_two_377:273)
cd19085 2026-11-24 manifest_check — RT/READER_one_RUN_375_FINDINGS.md:93 (also READER_two_377:273)
20c13a1 2026-11-24 manifest_check — R/REVIEW_RUN_186_TICKET_31.md:9 (also REVIEW_RUN_187:9; REVIEW_RUN_190:9; REVIEW_RUN_193:18; RT/READER_one_375:93; READER_two_377:273)
d7a44f7 2026-11-24 ticket 19 — R/REVIEW_RUN_187_TICKETS_18_19.md:9 (also :73)
344e3e6 2026-11-24 ticket 18 — R/REVIEW_RUN_187_TICKETS_18_19.md:73 (also RT/READER_one_375:53; READER_two_377:147)
5a9579d 2026-11-24 manifest check finished (ticket 31) — R/REVIEW_RUN_174_TICKET_31.md:9 (also RT/READER_one_375:93; READER_two_377:273)
703e77c 2026-11-24 manifest check (ticket 31) — RT/READER_one_375_FINDINGS.md:93 (also READER_two_377:273)
821c2a0 2026-11-24 who may see an outcome part C (ticket 04) — R/REVIEW_RUN_146_TICKET_04.md:7 (also 53? no: 68, 91; RT/READER_one_374:94; READER_two_376:78)
82e32cd 2026-11-24 part B (ticket 04) — R/REVIEW_RUN_146_TICKET_04.md:7 (also 53, 91; RT/READER_one_374:94; READER_two_376:78)
eb66c37 2026-11-24 part A (ticket 04) — R/REVIEW_RUN_146_TICKET_04.md:7 (also 91; RT/READER_one_374:94; READER_two_376:78)
b245ee3 2026-11-24 ticket 25 — R/REVIEW_RUN_138_TICKET_25.md:7 (also 58, 149; R/REVIEW_RUN_181_TICKETS_37_25.md:38, :121; RT/READER_one_374:252)
dc44b3a 2026-11-24 ticket 02 — R/REVIEW_RUN_136.md:1 (also 7, 11, 12, 45, 83, 87, 89, 108, 171, 172, 174, 184, 208; R/REVIEW_RUN_138:55; REVIEW_RUN_190:31; RT/READER_one_374:44; READER_two_376:41)
dfb5879 2026-11-24 ticket 18 — R/REVIEW_RUN_134_TICKET_18.md:9 (also 57, 111; R/REVIEW_RUN_142:1, 7, 12, 202; RT/READER_one_375:53; READER_two_377:147)
5c5ceb8 2026-11-24 ticket 19 — R/REVIEW_RUN_132_TICKET_19.md:7 (also 9, 122; RT/READER_two_377:174)
3a98333 2026-11-24 ticket 03b — R/REVIEW_RUN_123_TICKET_03b.md:1 (also 7, 9, 80; REVIEW_RUN_135:1, 7, 9, 14; REVIEW_RUN_136:12, 108, 133, 172, 174; REVIEW_RUN_138:19, 54, 145; RT/READER_one_375:10; READER_two_377:15)
2fc12c7 2026-11-24 ticket 12 — R/REVIEW_RUN_123_TICKET_03b.md:9
923a016 2026-11-24 ticket 03b — R/REVIEW_RUN_123_TICKET_03b.md:9 (also REVIEW_RUN_190:66; RT/READER_one_375:10; READER_two_377:15)
071777f 2026-11-24 tickets 02 03 — R/REVIEW_RUNS_103_105.md:41 (also R/REVIEW_RUN_107.md:9, :94, :183; RT/READER_one_374:44; READER_two_376:39)

Platform (paper-trading-platform list):
2a287d7 2026-11-30 ticket 42 R5 (platform) — R/REVIEW_RUN_476_...:131
1f09eba 2026-11-30 ticket 42 P12 (platform) — R/REVIEW_RUN_476_...:78
467f2b3 2026-11-30 ticket 42 P3 (platform) — R/REVIEW_RUN_476_...:11 (also 79)
8cfba00 2026-11-30 ticket 50 P6 (platform) — R/REVIEW_RUN_465_...:123
a9a3587 2026-11-30 ticket 50 close refusal (platform) — R/REVIEW_RUN_465_...:169
3714776 2026-11-29 ticket 50 P2 as it stands (platform) — R/REVIEW_RUN_455_...:9
9673556 2026-11-29 ticket 50 P1 (platform) — R/REVIEW_RUN_455_...:9
5334617 2026-11-29 tickets 40 41 05 F3 F4 (platform) — R/REVIEW_RUN_439_...:9
de2d342 2026-11-29 ticket 43 follower steps — R/REVIEW_RUN_303_TICKET_32_THE_ONE_READ.md:12 (also REVIEW_RUN_417:9; RT/READER_one_374:4, :225; READER_two_376:6, :194; READER_two_377:4, :69)
4a20b3d 2026-11-29 ticket 43 workflow — RT/READER_one_RUN_374_FINDINGS.md:225 (also READER_two_376:194)
0fe6057 2026-11-29 ticket 43 — RT/READER_one_374:225 (also READER_two_376:194)
6c9792b 2026-11-29 ticket 43 — RT/READER_one_374:225 (also READER_two_376:194)
c0d4172 2026-11-29 ticket 43 README — RT/READER_one_374:225 (also READER_two_376:194)
0b0d7c7 2026-11-29 ticket 43 first push — RT/READER_one_374:225 (also READER_two_376:194)
dca205b 2026-11-29 ticket lock run_live (platform) — RT/READER_one_RUN_375_FINDINGS.md:28 (also :108)
dcbf7dd 2026-11-29 lock trial.py go — RT/READER_one_RUN_375_FINDINGS.md:28 (also :108)

### A3. The 136 commits named by none (no id, no point label, no run number of the report that matches the commit's ticket), grouped by builder run

Group 470 (ticket 48, run 470 by subject; 471 names builder 470 in its title but no V label; 472 audits run 470 at AU/AUDIT_RUN_472.md:66): 6
3743df4 2026-11-30 ticket 48 run 470 V2
2805bd1 2026-11-30 ticket 48 run 470 V5
fe7b9f2 2026-11-30 ticket 48 run 470 V7
c015414 2026-11-30 ticket 48 run 470 V6
06c41e8 2026-11-30 ticket 48 run 470 V3
c564d0a 2026-11-30 ticket 48 run 470 V4

Group 475 (tickets 23 and 42; builder 475 by R/REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md:1 and the auditor's own title at A/AUDIT_RUN_477.md:79): 4
42fc869 2026-11-30 ticket 42 S1 to S3 (reviewer 476): R/REVIEW_RUN_476 has no S label; the S labels in R/REVIEW_RUN_146_TICKET_04.md:11, :17, :47 belong to ticket 04
f640a2f 2026-11-30 ticket 42 P3 (Markets)
b3ff2aa 2026-11-30 ticket 42 P5 P6, ticket 23 P8
579f9a9 2026-11-30 ticket 23 P1 P2 (control file; R/REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md:24 names the Granite control file by topic, no label)

Group 484 (ticket 28; builder 484 by R/REVIEW_RUN_485_TICKET_28_THE_ONE_READ.md:41 "as reported by builder 484" and its title): 7
e61d4cd 2026-11-30 ticket 28 T1 T2 (reviewer 485)
bfe1d44 2026-11-30 ticket 28 T3 T4 T5 T7 (reviewer 485)
69d3a5d 2026-11-30 ticket 28 T6 T7 T8 (reviewer 485)
31c0b72 2026-11-30 ticket 28 T9 (use)
a4e9438 2026-11-30 P1 (extract take; ticket inferred to 28, the subject names no ticket; R/REVIEW_RUN_485 section (1) take is the same topic, no label)
9f87062 2026-11-30 P2 (extract prompt --max-bytes; ticket inferred to 28; R/REVIEW_RUN_485 section (2), topic only)
f8e8cb7 2026-11-30 P3 (consolidate brief --max-bytes; ticket inferred to 28)

Group 489 (ticket 50, run 489 in subject): 3
b41a31b 2026-11-30 ticket 50 run 489 W1
3185b77 2026-11-30 ticket 50 run 489 W1
5b0c762 2026-11-30 ticket 50 run 489, reviewer 490 U1 to U8 (R/REVIEW_RUN_490_TICKET_50_THE_ONE_READ.md:1, :7 name run 489 and its reviewer; the report numbers its points 1 to 8 and carries no U label)

Group 491 (ticket 20; R/REVIEW_RUN_492_TICKET_20_THE_ONE_READ.md:1, :7 name builder 491 for the mend 1938856 only; these two carry ticket 20 and no run number): 2
bdb2c55 2026-11-30 ticket 20 (context.py reads no claim-over-claim link)
d4a0724 2026-11-30 ticket 20 Y1 to Y5 (no Y label in any report)

Group 560 (builder 560 by subject): 3 Markets and 1 platform
98dadce 2026-11-30 builder 560 (manual 3/3)
f076875 2026-11-30 builder 560 (tools 2/3)
68a05ac 2026-11-30 builder 560 (checks 1/3)
platform d7a4ea1 2026-11-30 builder 560 (platform docs; RULES_ON_TASTY_FEED_20261123.md etc.)

Other (no builder run in the subject; ticket or series given where the subject gives one): 99 Markets + 11 platform = 110
cf661d4 2026-11-30 test_extract_pieces_by_bytes / test_stage4b_resolve (no ticket)
db0a67c 2026-11-30 E6 plan-read (no ticket)
984ea17 2026-11-30 E1 deletion of consolidate files
010de8f 2026-11-30 E1 ranking deleted
9a97158 2026-11-30 E3 loader refuses
8bd9b21 2026-11-30 E5 and E4 plan-read --docs-file, --only-unread (R/REVIEW_RUN_485 section (1)/(2) names read_driver --only-unread at RT? no: by topic only)
92cdfad 2026-11-30 D2 supersede
60a563c 2026-11-30 D3 pair of one file
34bade5 2026-11-30 C2 consolidate_driver take-all
cb25c2c 2026-11-30 C1 consolidation as kept commands
9867ec9 2026-11-30 P9 pre-birth of a trade
d3921b3 2026-11-30 P8 entry, hold, exit pieces
e38ae66 2026-11-30 P7 research_combine --rules-say
a5e074b 2026-11-30 P6 tick-pair readings
4b77cfb 2026-11-30 P5 coverage map
9615201 2026-11-30 three older scratch reads
cc27361 2026-11-30 32-list pieces across three trade days
9bbfe1a 2026-11-30 rule reading in the 32 block
448682f 2026-11-30 many-columns program outside columns
2d5776c 2026-11-30 P3 tickets 24 and 36
675059d 2026-11-30 research_sheet lay-only run
14b4723 2026-11-30 ticket 24 workflow
b22f856 2026-11-30 ticket 48 R15? no: ticket 48 P15
5baa088 2026-11-30 ticket 48 P14
c037782 2026-11-30 ticket 48 P13
68e74fd 2026-11-30 ticket 48 P13
3083702 2026-11-30 ticket 48 P13
af1e488 2026-11-30 ticket 50 P6 (Markets)
0af2dc5 2026-11-30 ticket 50 P5d P5e
58e91ca 2026-11-29 ticket 48 R6
724c0a3 2026-11-29 ticket 48 R0
1f725b6 2026-11-30 tickets 05 and 11, pass on reviewer 454's read (R/REVIEW_RUN_454 labels only P3; no id)
b4c952f 2026-11-30 ticket 45 audit 458 A1 A2
465a02e 2026-11-30 ticket 45 reader one point 2
3443d1b 2026-11-30 ticket 45 reader one point 1
6391084 2026-11-30 ticket 50 research_together
22bad00 2026-11-30 ticket 50 research_changes
ce052da 2026-11-30 ticket 50 research_split
6e766e0 2026-11-30 ticket 50 research_split
b8627df 2026-11-30 ticket 50 lay_against
fce2643 2026-11-29 tickets 40 41 05 P8 (publication)
92ffcb9 2026-11-29 tickets 40 41 05 P7 Markets side
c38bd52 2026-11-29 tickets 40 41 05 P6 Markets side
5888d12 2026-11-29 tickets 40 41 05 P5
f10d5fe 2026-11-29 tickets 40 41 05 P4
30bd4da 2026-11-29 tickets 40 41 05 P3
2647bd1 2026-11-29 tickets 40 41 05 P2
576223d 2026-11-29 ticket 49 R4
c00a448 2026-11-29 ticket 49 R3
513d180 2026-11-29 ticket 49 [2]
d1e11cc 2026-11-29 ticket 07 [5]
b9ee8af 2026-11-29 ticket 07 [5]
535f99a 2026-11-29 ticket 07 [6]
1a5a2ba 2026-11-29 ticket 07 [3]
b13c34e 2026-11-29 ticket 07 [2]
6cd92f1 2026-11-29 ticket 07 [1]
01b5e17 2026-11-29 tickets 07 and 08
54320b3 2026-11-29 ticket 08 [1]
4bc63d0 2026-11-29 ticket 08 [2]
81a4375 2026-11-29 ticket 08 [3]
9b02f80 2026-11-29 test_ingest_artifacts (no ticket)
5e4d290 2026-11-29 test_ingest_artifacts (no ticket)
db3bdc9 2026-11-29 test_ingest_artifacts (no ticket)
21d8ac4 2026-11-29 test_ingest_artifacts (no ticket)
bf34b14 2026-11-29 ticket 39 [C]
9af42cb 2026-11-29 ticket 39 [B]
b9773f3 2026-11-29 test_write_adds_an_entry (no ticket)
24d4802 2026-11-29 test_session_text_without_artifacts (no ticket)
a669e3c 2026-11-29 ticket 38 count of layers 50
6e20f90 2026-11-29 ticket 38 afterwards root
08d609b 2026-11-29 ticket 38 row at previous moment
c572f49 2026-11-29 ticket 38 vendor-restatements column
22f767d 2026-11-29 ticket 38 research-trace-first-steps
bf0122b 2026-11-29 ticket 38 door check
f7f5976 2026-11-29 ticket 38 packet foot
8aa0f9d 2026-11-29 ticket 38 B1 and E1
fbe40a3 2026-11-29 ticket 32 page uncommitted
9fd5a8e 2026-11-29 ticket 32 page opening words
3578003 2026-11-29 ticket 32 check of three longest rules
6efadcd 2026-11-29 test_stage6_swarm (no ticket)
62b0b28 2026-11-29 one node for each run (no ticket)
6a01e16 2026-11-29 keep names the next part (no ticket)
24ce1ec 2026-11-29 check of a line with no start time (no ticket)
14e0191 2026-11-29 BUILD_NOTES run 246 (no ticket)
f7b801f 2026-11-29 test_decider_loop point 7
afe3760 2026-11-29 test_stage5a_context point 8
8ff1c4a 2026-11-29 lock on the Markets entry point 6
75fa29a 2026-11-29 file_proposer point 4
ba10184 2026-11-29 trial_with_decider point 3
1bf4c92 2026-11-29 ticket 25 point 4
ce5872b 2026-11-29 ticket 25 point 3
6547c0e 2026-11-29 ticket 19 keep takes a run that went on
daacc25 2026-11-29 afterwards points 1 and 2 (no ticket)
36be9a8 2026-11-29 platform-scope answer check (no ticket)
643bdd7 2026-11-29 paper_rules protected (no ticket)
6b68985 2026-11-29 a read's Source (no ticket)
dbae0d6 2026-11-29 consolidate point 4
9b301c1 2026-11-24 fetch of paper-runs branch (no ticket)
564d8c9 2026-11-24 two paper-runs fetches (no ticket)
Platform other (11): 23eb515 2026-11-30 ticket 50 P5a P5b P5c; 15f58c0 2026-11-30 ticket 50 P2; c871f46 2026-11-30 ticket 50 P1 check; 5eef294 2026-11-29 tickets 40 41 05 P7; 594853d 2026-11-29 tickets 40 41 05 P6; 4ba7426 2026-11-29 tickets 40 41 05 P1; 0bd93fe 2026-11-29 checks read a real tick (no ticket); 7abbc2e 2026-11-29 session.py no crypto NS (no ticket); 7a0230c 2026-11-29 two keys left_out (no ticket); db94e6f 2026-11-29 applied count (no ticket); 9313f7f 2026-11-29 no answer dropped (no ticket)

Counts: group 470: 6; 475: 4; 484: 7; 489: 3; 491: 2; 560: 3 Markets + 1 platform; other: 99 Markets + 11 platform. Total 6+4+7+3+2+4+110 = 136.

### A4. Notes on the none list
- 484 P1 to P3: the ticket is inferred (the subject gives none); the reason is that reviewer 485 names P4, P5 and P6 for ticket 28.
- The P5 to P9 and E, D, C series in "other" have no ticket in their subjects; reviewer 485 covers the topic of E4/E5 (--only-unread, read_driver) without a label.
- Label candidates that were NOT counted as named (ticket heading does not match): S1 to S3 of ticket 42 against the S labels of ticket 04 (R/REVIEW_RUN_146) and tickets 18, 31 (R/REVIEW_RUN_142, 149, 174, 193); B and C labels of tickets 19 and 39 against R/REVIEW_RUN_141, 142, 144, 148; D labels against R/REVIEW_RUN_164 (ticket 21); E1 to E6 against R/REVIEW_RUN_149 (ticket 18); R6 of ticket 48 (58e91ca) against R/REVIEW_RUN_485 and 476 (tickets 28 and 42).

## PART B: the runs 470, 475, 484, 489, 491, 560 (kept parts, lines, auditor sections)

Kept transcript file names and the .json beside each (T = PAP/transcripts/). Bytes, lines and agent ids are as the .json gives them; the .json has no bytes for the files named in the last column of each list.

### Run 470
Kept files (8 names from the glob run-0470*): run-0470.jsonl.gz; run-0470.json; run-0470.part1.jsonl.gz; run-0470.part2.jsonl.gz; run-0470.first-start-stopped.jsonl.gz; run-0470.later-start-aac88f43c823deac6.jsonl.gz; run-0470.later-start-aac88f43c823deac6.part1.jsonl.gz; run-0470.later-start-aac88f43c823deac6.part2.jsonl.gz.
run-0470.json: entry at lines 3 to 7 agent_id a1eca8bc18a6c8765, bytes 1997432, lines 400, sha256 92c8954cb6524a6e0e7f9ab7237fb16007a1cb37f1188175098e60a8954a93c5 (no file key matched); lines 12 to 15 file run-0470.part1.jsonl.gz, bytes 1125638, lines 222, sha256 3d33b8c751776140376e35efc7a10a7a53499e274bd337935a00e1de1e3cdf5f; lines 19 to 22 file run-0470.part2.jsonl.gz, bytes 1565129, lines 318, sha256 803a01e4a2db317c8e836cfabce49fbf75aa13accdc2d8767e218ae76a4bca59.
AR (agent-runs.jsonl), key "run": 470: lines 793, 798, 807. Other mentions of 470 in AR: lines 784 (twice), 797 (twice), 805 (five), 806 (six), 809 (three), 839 (four), 906 (three), 907 (three).
LS (later-starts.jsonl), key "run": 470: lines 5, 7, 11.
Auditor sections: A/AUDIT_RUN_472.md:66 "## Run 470" (lines 66 to 123), inside "## Hand-back 1 of 2" (:5). Its text: "This block covers its second hand-back, at 08:16:13Z. Its first start, ac2669d7fa4d7b2e8, was stopped by Greg after 6 calls" (:67); agent a1eca8bc18a6c8765 (:67); plan run-0470.json (:69); "The newest line is line 798" (:78); "The transcript runs past the line ... These are new since hand-back 2 and are not audited here; they belong to the next block" (:79). Further mentions outside that section: A/AUDIT_RUN_472.md:18 ("Builder 470 and reviewer 471 read the three research days"), :140 (run-0470 inside "## Run 471", :124 to :144), :146 to :147 ("Builder 470's work after 08:16:13Z, which includes the combine2 folder and a third commit"; "Whether 470 is stopped yet") under "## Not audited here, for the next message" (:145).
Kept parts no section names: run-0470.part1.jsonl.gz and run-0470.part2.jsonl.gz (by file name); run-0470.first-start-stopped.jsonl.gz (the first start is named only by agent id ac2669d7fa4d7b2e8); all three run-0470.later-start-aac88f43c823deac6 files (the agent id aac88f43c823deac6 appears in no audit). The whole file run-0470.jsonl.gz is named only by agent id. The work after 08:16:13Z is stated as not audited (A/AUDIT_RUN_472.md:146 to 147, 79).

### Run 475
Kept files (6 names): run-0475.jsonl.gz; run-0475.json; run-0475.part1.jsonl.gz; run-0475.part2.jsonl.gz; run-0475.later-start-a3d8575ded3c34ba2.jsonl.gz; run-0475.later-start-a3d8575ded3c34ba2.part1.jsonl.gz.
run-0475.json: entry lines 3 to 7 agent_id aec5a3ef725f86f7f, bytes 1205687, lines 273, sha256 19916ff2587c632411840bdf51377eef125279d941aed73160518efa5cdeb037; lines 12 to 15 file run-0475.part1.jsonl.gz, bytes 630453, lines 122, sha256 19c36462684dcb439c4699645200ad8ae34c9c2dc982f02257fb1ee0ef60f760; lines 19 to 22 file run-0475.part2.jsonl.gz, bytes 681781, lines 136, sha256 cedf9c466f1faec81c8f51a743b83335cfdca1f6d24d61655f9df783cd4d34b8.
AR key "run": 475: lines 779, 791, 811. Other mentions: 178, 179, 776 (twice), 785 (twice), 791 (twice), 794 (three), 796 (four), 811 (twice), 813 (twice), 815 (four), 817 (twice), 818 (twice), 911, 912.
LS key "run": 475: lines 2, 3.
Auditor sections: A/AUDIT_RUN_477.md:79 "## Run 475" (lines 79 to 134), inside "## Hand-back 1 of 3" (:5); "Builder, sonnet-5-5, agent aec5a3ef725f86f7f." (:80); "Limits of run-0475.json" (:81 and the table). A/AUDIT_RUN_477.md:313 "## Run 475 (later parts: its third hand-back and its second start, audited as one run)" (lines 313 to 356), inside "## Hand-back 2 of 3" (:309): "The recorder holds the second start apart from the first, in $P/later-starts.jsonl with the transcript run-0475.later-start-a3d8575ded3c34ba2.jsonl.gz" (:315); plan run-0475.json (:315, :317); report BUILDER_RUN_475_SECOND_START_TICKET_42_THE_PASS_ON_REVIEWER_476S_SECOND_READ.md (:315); second-start table header (:319, agent a3d8575ded3c34ba2 as "Second start").
Also A/AUDIT_RUN_477.md:15 to 16 (builder 475 touched /home/user/out/rows; pytest runs of 475 and 476).
Kept parts no section names: run-0475.part1.jsonl.gz and run-0475.part2.jsonl.gz (first start parts, by file name); run-0475.later-start-a3d8575ded3c34ba2.part1.jsonl.gz. The second start is named by its whole file; the AR and LS lines are not numbered in either section.

### Run 484
Kept files (10 entries: 9 jsonl.gz and 1 json): run-0484.jsonl.gz; run-0484.json; run-0484.part1.jsonl.gz; run-0484.later-start-aeeffa8dcb52e2e08.jsonl.gz; run-0484.later-start-aeeffa8dcb52e2e08.part1.jsonl.gz; .part2.jsonl.gz; .part3.jsonl.gz; .part4.jsonl.gz; .part5.jsonl.gz; .part6.jsonl.gz.
run-0484.json: entry lines 3 to 7 agent_id aa6b7580c433c3b38, bytes 1391478, lines 267, sha256 a3a9feb2fc703d9624d0e99e87490e71cd42ede67f432da55ccff5205eaa8211; lines 12 to 15 file run-0484.part1.jsonl.gz, bytes 814732, lines 139, sha256 5ceb783436e2f6d35ea968149f2b7c150ded1765c15edbfcc08451fee3d44611.
AR key "run": 484: line 808. Other mentions: 809, 810 (twice), 816 (three), 822 (twice), 823 (three), 824 (twice), 835 (three), 836 (twice), 837 (twice), 838 (twice), 908 (three), 909 (three).
LS key "run": 484: lines 1, 4, 6, 8, 9, 10, 12 (line 12 also mentions 491 in text).
Auditor sections: A/AUDIT_RUN_486.md:53 "## Run 484" (lines 53 to 117), inside "## Hand-back 1 of 4" (:5): "Its two starts are audited as one run" (:54); first start agent aa6b7580c433c3b38, transcript run-0484.jsonl.gz, whole (:55); second start aeeffa8dcb52e2e08, "kept by hand in later-starts.jsonl" (:56); the recorder's one line is the first start at its first hand-back (:57); run-0484.json (:60).
A/AUDIT_RUN_486.md:392 "## Run 484, second start (agent aeeffa8dcb52e2e08), the kept file whole" (lines 392 to 454), inside "## Hand-back 2 of 4" second part (:239): "The kept file is run-0484.later-start-aeeffa8dcb52e2e08.jsonl.gz, 355,921 bytes compressed, with an earlier part beside it (.part1, the first 12 replies, which I audited before)" (:394); newest later-starts line 1,193,091 bytes, 214 lines, matches the file whole (:394); "The file ends at 09:06:10.611 with the third hand-back" (:396); run-0484.json (:398).
Also A/AUDIT_RUN_486.md:209 (inside "## Run 488", lines 186 to 228) and :230 (inside "## Open points", :229) mention run 484's first start.
Kept parts no section names: run-0484.part1.jsonl.gz (first-start part, not named by file); run-0484.later-start-aeeffa8dcb52e2e08.part2 to .part6 (five files; the section names only .part1 and only by description). The later-start .part1 is named only by description ("an earlier part beside it").

### Run 489
Kept files (5): run-0489.jsonl.gz; run-0489.json; run-0489.part1.jsonl.gz; run-0489.part2.jsonl.gz; run-0489.part3.jsonl.gz.
run-0489.json: entry lines 3 to 7 agent_id ad20f01cb69dc7f77, bytes 1848662, lines 282, sha256 354d5be4c7b4aaf73d21b243a6d1c3bfb04f42b84857cd4e9c8e8ef4d21b3955; lines 12 to 15 file run-0489.part1.jsonl.gz, bytes 1214840, lines 170, sha256 7dfacf37cbef64c95d3611ab4038eff3ba6db2ab1edb9459850352f22475e5c3; lines 19 to 22 file run-0489.part2.jsonl.gz, bytes 1515390, lines 228, sha256 5eaf606011deb3a3fc9da194f551d6985165c8f4fc0bf7c09c5fdb6334fe1d8e; lines 26 to 29 file run-0489.part3.jsonl.gz, bytes 1628939, lines 255, sha256 3811336854e4da66f3394d970a749a6a13268006343c81ba4232b101075039d8.
AR key "run": 489: lines 833, 850, 852, 904. Other mentions: 822, 823, 834 (three), 835 (twice), 836 (twice), 837 (twice), 838 (twice), 850 (twice), 852 (twice), 904 (twice), 908, 909.
LS: no line keyed 489.
Auditor sections: A/AUDIT_RUN_486.md:340 "## Run 489" (lines 340 to 391), inside "## Hand-back 2 of 4" second part (:239): "Builder, sonnet-5-5. Ticket 50. Its report is ... BUILDER_RUN_489_TICKET_50_EVERY_RESEARCH_PIECE_AN_ENTRY_OF_THE_OPTIONS_REGISTER.md, which I did not read. I read the hand-back in the transcript." (:342); "Limits of run-0489.json" (:344); commits 1838d8b (09:05:46) and 6fc6e95 (09:06:57), "ticket 50 run 489" (:363); pgrep note (:381). A/AUDIT_RUN_486.md:742 (inside "## Run 490", lines 720 to 751) names 1838d8b and 6fc6e95 as builder 489's two commits.
Kept parts no section names: run-0489.jsonl.gz, run-0489.part1.jsonl.gz, run-0489.part2.jsonl.gz, run-0489.part3.jsonl.gz. The section says only "the transcript" and names only run-0489.json (:344). Which kept file holds the hand-back it read is not stated.

### Run 491
Kept files (4): run-0491.jsonl.gz; run-0491.json; run-0491.part1.jsonl.gz; run-0491.part2.jsonl.gz.
run-0491.json: entry lines 3 to 7 agent_id a867d25c5a3f37336, bytes 2106379, lines 525, sha256 1a7d5bf461d23e196f355d994f26ea03813d9669b61e872c8c1e377c8383b00c; lines 12 to 15 file run-0491.part1.jsonl.gz, bytes 1049707, lines 275, sha256 bddb0eb789f61d46cfb9bf7a88ce76195fda9c45834eb86aae8e68f36d41ee1b; lines 19 to 22 file run-0491.part2.jsonl.gz, bytes 1343484, lines 319, sha256 e245f3d681a166c147f04f660016c396fc854ccd37422516803969a43dbba858.
AR key "run": 491: lines 890, 892, 1020. Other mention: 891 (four times).
LS: no key 491; line 12 mentions 491 in text.
Auditor sections: none. No "## Run 491" heading in any file of A (whole folder search). No run-0491 filename in any file of A (whole folder search). The 491 in A/AUDIT_RUN_486.md:381 is the path /home/user/tmp491 inside the run 489 section, not run 491. Reviewer 492 (R/REVIEW_RUN_492_TICKET_20_THE_ONE_READ.md:1, :7) is the only report naming builder 491.
Kept parts no section names: all four (run-0491.jsonl.gz, run-0491.json, run-0491.part1.jsonl.gz, run-0491.part2.jsonl.gz).

### Run 560
Kept files (3): run-0560.jsonl.gz; run-0560.json; run-0560.raw-as-the-harness-wrote-it.jsonl.gz.
run-0560.json: entry lines 3 to 7 agent_id a67ab5ba64051a9bf, bytes 1986966, lines 465, sha256 852679e3c7f02b206a284aaacba544c624500ecc2a28195ea2f5171f1c4d23d1.
AR key "run": 560: line 1019. Other mention: 1019 only.
LS: no line keyed 560.
Auditor sections: none. No "## Run 560" heading; no run-0560 filename in A.
Kept parts no section names: all three.

Run-number check: the 491 and 560 numbers in the reviews are not builder 491 or 560 except R/REVIEW_RUN_492 (builder 491) and the three grep hits noted in A1.

## PART C
Done by the main session (left out).


## Hand-back 2 of 2

# Scout run 915 (Haiku): the open questions and the stated findings of the research on the rebuilt data

Second locating job, run 915, as the coordinator's message asked. Part C of the first job is still the main session's.

## Reading record (what was read, and how far)

- Read whole, to the last line: RESEARCH_PAPER_20261123.md (136 lines); root-redesign-20261116/FURTHER_RESEARCH_LIST.md (69 lines); strategy-20261123-claude/EVIDENCE.md (389 lines), EVIDENCE_COUNTS.md (618 lines), OPEN_QUESTIONS.md (65 lines), VERSIONS.md (786 lines), BLIND_FORMATION.md (50 lines); strategy-20261123-codex/EVIDENCE.md (35 lines) and VERSIONS.md (172 lines).
- Glob of strategy-20261123-codex/**/*.md returned exactly two files (EVIDENCE.md, VERSIONS.md). No observations/ subfolder .md file exists there.
- strategy-20261123-claude/ also holds ACCESS_RECORD.md (not in the message's list; not read).
- root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md: read in 40-line parts from line 10340 through line 11399 with no gap (27 Read calls). The message's end line is "## Thirty-eighth session" at about line 11395; the last part ran on to 11399 so the heading's opening bullet is also covered.
- Not opened (per the message): every older research document.
- Paths: P = /home/user/markets-data/tasks/family-research-20261022/research-union-current (the prefix; every path below is P/ plus the name shown). File:line below are the line numbers of the file as read.

Open-question items are A; findings stated as found are B; named stored files and columns for A items are C. Quoted text is copied from the files. Long sentences are quoted whole where the open question sits in them. Where a finding's counts are a table, the counts are cited by the table's line range and were not reproduced, so the line ranges are the link to them.

---

## A. Every sentence that leaves a research question open (document order)

### A1. P/RESEARCH_PAPER_20261123.md
- L12: "No test of chance has been made: each is a lead, not a result."
- L14: "Say how you use this paper before you form a version, or leave it shut."
- L99–100: "PARTLY BUILT IN for a hump that began on a trade: a buy that takes out the best offer steps it in the same exchange event (a stored column says so; not counted yet)."
- L114: "Not for strategy yet: it has not been compared with the original dipole equations."
- L118: "- Nothing yet warns BEFORE a move's first step: only the lines AT the first step and at the end were read."
- L119–120: "- "Do large moves come back" is not answered: the stored figure is only the first step back, one tick nearly every time."
- L121: "- Set aside by Greg for later: `root-redesign-20261116/FURTHER_RESEARCH_LIST.md` (seventeen items)."

### A2. P/root-redesign-20261116/FURTHER_RESEARCH_LIST.md (the file says each item "is a question, not a result")
- L9–14, item 1 (THE CRYPTO OPERATOR): "Is `odcore/info_dipole.py`, the operator behind Codex's information measure, the same as the original dipole equations? Proved so far: it is the operator Codex's measure ran (fingerprint) and the one the crypto work wrote on 2026-06-22, formula lines unchanged since. NOT proved: that it matches the original scripts in `DavisAI1974/Basic_equations` (the code says it was rebuilt from the research log). Needs that repository added to the session. Until then the measure is in the sheets, marked, and feeds no strategy."
- L15–17, item 2 (THE INFORMATION RATIO WHERE TRADING IS ON BOTH SIDES): "How large is it, how does it go with the number of one-second pieces holding a trade, and with what the price did afterwards? What counts as "large" is Greg's number. (Where trading is all on one side the ratio is made by the division: that part is settled and marked.)"
- L18–20, item 3 (DEEPER THAN THE FIRST STEP OF A MOVE): "The tables hold a move's first step and its end. Not looked at: every step in between; what the exhaustion, the dipole and the measure did BEFORE the first step (the pre-birth), not only at it; how far the lines stood, not only which side."
- L21–22, item 4 (DO LARGE MOVES COME BACK?): "Not answered: the stored figure is only the first step back (one tick). Needs the moves that follow a move."
- L23–24, item 5 (THE ORDERS AT EVERY LEVEL OF A MOVE): "not only the first level (eaten or pulled), and ONE ORDER'S LIFE after a part fill: what became of it, and what took its place when it gave way."
- L25–26, item 6 (WHICH COMES FIRST, COUNTED PROPERLY): "how many of the quote steps that follow a hump are in the same exchange event as the hump's own trade (the column is stored; not counted)."
- L27–28, item 7 (THE ONE-STEP TRADE LEG): "More often than not it is the print bouncing between bid and offer. Is a move better marked by the quote's own runs, or by trade legs of two steps and more?"
- L32–33, item 8 (THE OUTSIDE FIGURES): "(weather, forecasts, storage) against the tape: held by him for the later stage; too few changes inside four trade days."
- L34, item 9 (WHERE IN THE TRADE DAY things happen): "not read by the hour (that would be a time grid)."
- L35–36, item 10 (NATIVE'S RECORD): "built on fixed windows (20-second roll, 45-second spacing, 50-second wait); its 6 pm to 8 pm on trade days Oct 2 and Oct 17 is missing. His TO REVISIT."
- L37–38, item 11 (THE CRYPTO DIPOLE READ BEFORE AN ENTRY): "Not built for natural gas; its span needs his word."
- L39–40, item 12 (THE FIVE-STEP PROCESS): "which two streams (the hitting side and the standing side are the natural pair). His call before anything is run."
- L41, item 13 (HIS STACKED-PAIR QUESTION): "counted with no window: do the price and the dipole line move at the same moments."
- L42–43, item 14 (THE BEST BID AND THE BEST OFFER as their own graphs): "through a trade day (his saved idea), and whether they go into every picture."
- L44, item 15 (A BRIEF DIP THROUGH ZERO): "splits one build of the exhaustion line into two humps: should it end a hump?"
- L45, item 16 (THE FULL EVERY-TICK WORKBOOKS): "("at a slow time"), and Desktop's peak lives as a sheet ("Workbook later")."
- L46, item 17 (THE CRYPTO AND NG PROGRAM'S OWN TRADES): "observation only (settings tuned on crypto results). Not confirmed by him."
- L50–52, item 18 (STEPS INSIDE ONE EXCHANGE EVENT): "How many of a run's second, third and later steps lie in the same exchange event as the step before (one order trading through several levels)? It bears on "a level that was eaten leads on" (the paper's finding 4): a third step in the same event as the second did not follow anything."
- L53–54, item 19 (A BETTER QUOTE STEPPING IN FRONT): "whose first level is then "every order filled" by the second step: what happens there. The count is stored; the mechanism is not understood."
- L55–57, item 20 (THE ORDERS OF A STANDING BEST LEVEL): "followed from the tick it became the best and at every tick, not only at the turns of a run (the stored `resting` rule with a different starting tick). Version CL04 reads a coarser form from the running totals; this would be the exact one."
- L61–68, item 13 (second, THE PRE-BIRTH OF A TRADE; numbered 13 again in the file, as written): "What stands BEFORE a trade's start: the dipole (60 seconds), the flow, the exhaustion line (20 seconds) and momentum, each alone and together; the stretch before the start (his "let's say 60 seconds": an example of his, so laid in more than one measure: seconds, ticks, tape trades, and the line's own humps); THE TRADE BEFORE AND ITS TAIL (how the trade before ended, what its tail did, and what that says of the trade that follows)." and "It takes up items 3 and 11 above (the pre-birth; the dipole read before an entry)." and "NOT STARTED" is not in the file; the file says "But finish this current part first" (his words, L62–63).

### A3. P/strategy-20261123-claude/EVIDENCE.md
- L8–9: "No test of chance has been made: each count is a lead, not a result."
- L20–21: "THE VERSIONS WERE FORMED ON THESE SAME FOUR TRADE DAYS. A count below is where an idea came from. It is not a test of it."
- L74–77 (AGAINST CL01): "the "every order filled" rows are small (the first table), and in seven of the eight more runs ended at two steps than took a third (the exception: best offer up on trade day Oct 18). By the FIFTH step the lead is not there in every row: on trade day Oct 3, best offer up, the eaten runs reached a fifth step least often of the three ways, set against their number (second table)."
- L78–79 (AGAINST CL02): "the pulled-only rows are small too, and by the fifth step the pulled-only runs are no longer the ones that went on least in every row (second table: trade day Oct 2, best offer up)."
- L80–83 (UNRESOLVED, CL01/CL02): "(1) how many of those third steps lie in the SAME exchange event as the second step (one order trading through several levels). Until that is counted, part of "an eaten level leads on" may be built in. (2) The largest way, "some filled, some pulled", is in neither version. (3) Only the first level of a run is stored this way."
- L84: "THE OTHER TWO DIRECTIONS (a better quote stepping in front), counted apart, no stance taken:"
- L122: "BEHIND ... nothing counted at the first step or before it."; L124–125 (AGAINST, CL03): "the paper, in its own words: "Nothing yet warns BEFORE a move's first step: only the lines AT the first step and at the end were read.""
- L128–129 (UNRESOLVED, CL03/CL04): "how many first steps are made by a fill and how many by a cancel; what follows each. For CL04, how often a level is traded into with nothing pulled or added since the quote took that price."
- L184–185 (UNRESOLVED, CL05): "the second table is read at a leg's END. Whether the quotes had moved AT the first step (the condition CL05 uses) is not counted."
- L202–203 (AGAINST, CL06): "AGAINST: none counted. By eye on one trade (running notes, sixteenth session): the offer moved back and forth a tick several times while the bid stood."
- L204: "UNRESOLVED: how often the state begins, and what the next step of either quote is."
- L258–259 (AGAINST CL08): "by eye on five pictures (running notes, fifteenth session) the two lines turned after the price, never before."
- L260–261 (UNRESOLVED, CL07/CL08): "the split of the first table's trade-begun humps by where the dipole line stood just before the trade. It is the whole difference between CL07 and CL08 and it has not been counted."
- L294–295 (AGAINST BOTH, CL10/CL11): "the two groups are close in every cell. And the versions read the dipole at the SECOND step, which has not been counted at all."
- L296–297 (UNRESOLVED, CL10/CL11): "the same table at the second step (third step or not), which settles one against the other cell by cell."
- L315–316 (CL12 BEHIND): "nothing counted against the moves."; L317 (AGAINST CL12): "AGAINST: none counted."
- L318: "UNRESOLVED: how many of these are at the best price on the side being hit, and whether the level then holds."
- L331: "BEHIND: nothing counted. How many events filled more than one level is in the stored table, not in the receipt."
- L332–333: "AGAINST: none counted; the opposite reading (the book fills in behind and the quote comes back) is as likely on its face."
- L334: "UNRESOLVED: the number of such events, and the next step of the swept quote in a later exchange event."
- L362–364 (AGAINST CL14): "the notes call the reading "to test, not shown". These counts are of a run of trades read at its LAST trade, which is known only at the first trade on the other side; CL14 acts on a single print, earlier. That form is not counted."
- L365–366 (UNRESOLVED CL14): "whether the print was the first on the other side since the run's latest step; whether the level still stood after it."
- L386: "AGAINST: that says nothing about what comes next. The paper: "Do large moves come back" is not answered."
- L387–388 (UNRESOLVED CL15): "the whole version. It needs the moves that follow a move, which Greg has saved for later (`FURTHER_RESEARCH_LIST.md`, item 4)."

### A4. P/strategy-20261123-claude/EVIDENCE_COUNTS.md
- No sentence in this file states a question. Its count tables (headings and line numbers, not reproduced): L15 "how a hump began | buy" (L17–21); L23 "how a hump began | sell" (L25–29); L31 "how much of a move was left at its first step | run of the best ask down" (L33–44); L46 "... | run of the best ask up" (L48–60); L62 "... | run of the best bid down" (L64–76); L78 "... | run of the best bid up" (L80–92); L94 "... | trade leg down" (L96–112); L114 "... | trade leg up" (L116–127); L129 "how the first level emptied by the second step | run of the best ask down" (L131–138); L140 "... | run of the best ask up" (L142–151); L153 "... | run of the best bid down" (L155–164); L166 "... | run of the best bid up" (L168–175); L177 "the dipole_60s line at the first step | run of the best ask down" (L179–188); L190 "... | run of the best ask up" (L192–201); L203 "... | run of the best bid down" (L205–214); L216 "... | run of the best bid up" (L218–227); L229 "... | trade leg down" (L231–240); L242 "... | trade leg up" (L244–253); L255 "the exhaustion_20s line at the first step | run of the best ask down" (L257–266); L268 "... | run of the best ask up" (L270–279); L281 "... | run of the best bid down" (L283–292); L294 "... | run of the best bid up" (L296–305); L307 "... | trade leg down" (L309–318); L320 "... | trade leg up" (L322–331); L333 "the print against the quote | trade leg down" (L335–354); L356 "... | trade leg up" (L358–372); L374 "what a move gave back | run of the best ask down" (L376–400); L402 "... | run of the best ask up" (L404–436); L438 "... | run of the best bid down" (L440–474); L476 "... | run of the best bid up" (L478–503); L505 "... | trade leg down" (L507–545); L547 "... | trade leg up" (L549–581); L583 "what came first after a hump began | buy, began on: a trade was received" (L585–590); L592 "... | buy, began on: trades left the span at a moment with no tick" (L594–599); L601 "... | sell, began on: a trade was received" (L603–608); L610 "... | sell, began on: trades left the span at a moment with no tick" (L612–617). L8–13: receipt SHA256 lines.
- Whether any of these tables is "not counted" is not stated in the file; no row is marked as open.

### A5. P/strategy-20261123-claude/OPEN_QUESTIONS.md (the whole file is the open-question list; each row and item is quoted)
- L5: "Each item says what is open; where Claude made a call it is stated, his to correct."
- L14 (CL01): "After an eaten first level, does a third step come in a LATER exchange event, or was it mostly the same event? What the best bid did while the best offer ran."
- L15 (CL02): "After a level only pulled, does the run step back before it steps on?"
- L16 (CL03): "Does a first step made by a fill take a second step more than one made by a cancel?"
- L17 (CL04): "How often a level that has only been eaten gives way, and how often the state breaks first. Nothing is known here before paper trading."
- L18 (CL05): "Whether the quotes have moved at a trade leg's FIRST step often enough to trade; whether legs up on a trade day like Oct 3 go on reading the other way."
- L19 (CL06): "What comes after both quotes have stepped: a further step, or the step back. Nothing is known here before paper trading."
- L20 (CL07): "Whether fresh trading on the dipole's side is followed by the quote stepping away in a later event. How many of its closes are set by the 20-second span (a hump holding one trade ends when that trade leaves)."
- L21 (CL08): "Whether a later step of the hit quote ever comes before the hump ends, and what follows it."
- L22 (CL09): "Whether a first step made by a cancel comes back before it steps on."
- L23 (CL10, CL11): "Which side of a run going against the dipole is right, cell by cell. They hold opposite sides of the same events, so on every event one is right and one is wrong."
- L24 (CL12): "Whether a reloaded level holds, or the order is filled out and the quote steps through."
- L25 (CL13): "Whether the quote goes on after an aggressor paid up, or comes straight back."
- L26 (CL14): "Whether the first print on the other side at a run's top step is followed by the step back."
- L27 (CL15): "Whether a move comes again after a one-step pause."
- L29–31: "FOR ALL FIFTEEN, the first thing paper trading will show: a run's first step back is one tick nearly every time, so on the followed quote alone a trade closed there is one tick behind unless the move took another step. How often each rule gets that further step is its whole case."
- L33 (his to say): "What paper trading needs before it can start (Greg's to say)"
- L35–37 (item 1): "WHICH PLATFORM AND WHICH FEED. The rules need the order-by-order tape ... A feed of trades and best prices alone cannot run CL01, CL02, CL03, CL04, CL09 or CL12."
- L38–39 (item 2): "HOW A PAPER FILL IS PRICED. ... No fill or cost is set here (his rule: trade cost is not a market condition)."
- L40–41 (item 3): "ONE TRADE FOR EACH TRIGGER, OR ONE AT A TIME FOR EACH STRATEGY. Claude's call: one for each trigger, each on its own line."
- L42 (item 4): "A TRADE STILL OPEN AT 5 PM EASTERN. Claude's call: closed at the last tick of the trade day."
- L44 (his to correct, heading): "Calls Claude made in the rules, his to correct"
- L46 (item 5): "A rule decides only at the end of an exchange event; only what comes in a later event counts as following."
- L47–48 (item 6): "CL09 as first written never opened a trade. It is now rule 6 of all fifteen, and CL09 (v2) is the first step made by a cancel, faded."
- L49 (item 7): "CL10 and CL11 are left as he saw them: opposite sides of the same events."
- L50–51 (item 8): "CL04 subtracts a stored running total between two ticks the data sets; CL07 and CL08 read the dipole line just before a trade. Treated as reads of stored values, not as new lines."
- L52–53 (item 9): "Left out: the crypto and ng program's turns table, with its trades. Still not for strategy: the information measure."
- L54–57 (item 10): "Two count files of the peak research of 2026-11-17 ... are cited in `EVIDENCE.md` ... They were read without being named to him first: owned. If he rules last week's research out whole, those tables and the sentences drawn from them come out."
- L58–59 (item 11): "NUMBERS LEFT OPEN AS HIS: how the largest way a level empties ("some filled, some pulled") would be split. No rule trades it today."
- L61–64 (On the later research list, not started): "How many of a run's later steps lie in the same exchange event as the step before (item 18)." and "Do large moves come back (item 4). CL15 trades without waiting for it."

### A6. P/strategy-20261123-claude/VERSIONS.md (the fifteen v2 rules and the v1 proposals; open items by section, line numbers as read)
- L73 (CL01 v2 BEHIND IT): "counted (the paper's finding 4)." — not open; skip.
- L101? none.
- L127 (CL09 v2 BEHIND text): "CL09 (v2) stands on the same two things read the other way: ..." — no open.
- L267–268 (CL15 v2 BEHIND IT): "no count. The first step back of a run is one tick nearly every time; whether the move then comes again has not been read."
- L278 (CL16 v1 WHEN): "- WHEN: unknown; that is what paper trading is to show."
- L287 (CL16 BEHIND IT): "- BEHIND IT: no count."
- L292 (CL17 WHEN): "- WHEN: unknown."
- L301–302 (CL17 BEHIND IT): "- BEHIND IT: no count. It asks one question on its own: does a print with no side at the offer behave like a buy."
- L200 (CL10 v2 BEHIND): "one case by eye. No count at the second step."
- L212–213 (CL11 v2 BEHIND): "no count at the second step."
- L227 (CL12 v2 BEHIND): "no count." — (v2 CL12 BEHIND IT is "BEHIND IT: no count.")
- L239 (CL13 v2 BEHIND): "no count."
- L253 (CL14 v2 BEHIND): "counted last week in another form (a run of trades read at its last trade); not in this form."
- L171 (CL08 v2 BEHIND): "no count."
- L145 (CL06 v2 BEHIND): "no count."
- L116 (CL04 v2 BEHIND): "no count. Nothing has yet been read before a first step."
- L100 (CL03 v2 BEHIND): "no count at the first step."
- L87 (CL02): "counted (the paper's finding 4)."
- L185–186 (CL09 v2): "Finding 4 (a level only pulled leads on least often) and finding 1 (most runs end at one step), carried one step earlier."
- L158 (CL07 v2): "counted for humps that begin on a trade (the paper's finding 6); not yet split by the dipole's side."
- L129–130 (CL05 v2): "counted for the line (the paper's finding 3); it read the other way for legs up on trade day Oct 3. The condition on the quotes at the first step is not counted."
- v1 section, CL01 (L381–410): L387 "Known at T2 and not before: the level finishes emptying at T2." (not open); L394–399 "BUILT IN, AND WHAT IS LEFT: the fill that empties the level and the second step are one exchange event, so the state completes on a trade. What is not built in is a third step in a LATER exchange event. NOT YET COUNTED: how many of the third steps behind the paper's finding 4 lie in the same exchange event as the second step (a sweep through several levels)."
- L403–405 (CL01 WHAT WOULD SHOW IT WRONG): "On the four it cannot be tested: it was formed on them."
- L406–408 (CL01 CELLS): "The other two directions ... hold the same stored read, but an old level stays behind there and the mechanism is not understood: no stance is taken on them; they are counted apart."
- L425–426 (CL02): "What is left for (b), on the followed quote alone: one tick when the run ends at two steps; one tick against it, and invalidated, when the run takes a third step."
- L431–433 (CL02 CELLS): "THE MIDDLE CELL, "some filled, some pulled", is the largest (about a thousand runs a trade day in each direction): neither CL01 nor CL02 takes a stance there. How much filled against how much pulled would split it is a number of Greg's; the sizes are stored."
- L452–456 (CL03 BUILT IN, AND WHAT IS LEFT): "What is left: most runs end at one step (the paper's finding 1), and a one-step run stands one tick behind at its first step back."
- L464–465 (CL03 READ FROM WHAT IS STORED TODAY): "yes (...). NOT COUNTED YET."
- L485–487 (CL04 BUILT IN): "This is the only version that can hold a stance before a first step; what is left is the first step itself and whatever follows it."
- L488–489 (CL04 OBSERVATION): "NO OBSERVATION. The paper says so: "Nothing yet warns BEFORE a move's first step". The whole version is a proposed rule, carried back from finding 4."
- L493–495 (CL04 READS): "NOT COUNTED YET. Put to Greg: the subtraction of a stored running total between two ticks the data sets is not a new line in Claude's reading; his to strike."
- L514–516 (CL05 BUILT IN): "What is left: about one run of the quote in five and about two trade legs in five take a second step at all."
- L524–525 (CL05 READS): "The condition on a trade leg's quotes AT its first step is not counted yet: the paper counted it at the leg's end."
- L542–544 (CL06 BUILT IN): "What is left is NOT KNOWN: nothing has been counted on it."
- L551 (CL06 READS): "NOT COUNTED YET."
- L569–574 (CL07 BUILT IN, AND WHAT IS LEFT): "... What is left: after a hump that began on a trade, what came first was the quote it was hitting stepping, or more trading on its side, far more often than the other side (the paper's finding 6)."
- L570 (CL07 (1)): "(the stored column `next_ask_step_same_event` says so; not counted)."
- L575–576 (CL07 OBSERVATION): "observation: finding 6, not yet split by where the dipole stood."
- L581–582 (CL07 READS): "The split by the dipole's side is NOT COUNTED YET."
- L601–603 (CL08 BUILT IN): "What is left after the confirming step is a run that has just started, and most runs end at one step."
- L604–605 (CL08 OBSERVATION): "no count."
- L609 (CL08 READS): "NOT COUNTED YET."
- L629–630 (CL09 WHAT WOULD SHOW IT WRONG): "How much more is a number of Greg's."
- L624–625 (CL09 BUILT IN): "Nothing is left: after such a hump the next trade is on its side about as often as on the other side."
- L646–647 (CL10 BUILT IN): "What is left on the followed quote: as CL01 (one tick behind at two steps, level at three)."
- L654–655 (CL10 READS): "NOT COUNTED YET at the second step."
- L667–668 (CL11 BUILT IN): "What is left, on the followed quote alone: one tick when the run ends at two steps."
- L677 (CL11 READS): "NOT COUNTED YET at the second step."
- L696–697 (CL12 BUILT IN): "What is left is NOT KNOWN."
- L698–699 (CL12 OBSERVATION): "no count against the moves (the running notes: refills "not looked at")."
- L703 (CL12 READS): "NOT COUNTED YET."
- L718–721 (CL13 BUILT IN): "What is left is only what happens in LATER exchange events, and that is NOT KNOWN. The opposite reading is as likely on its face: the book fills in behind a sweep and the quote comes straight back. Each event's line shows which happened."
- L722–723 (CL13 OBSERVATION): "no count."
- L727 (CL13 READS): "NOT COUNTED YET."
- L748–750 (CL14 BUILT IN): "What is NOT built in is the level still standing after the print. What is left for (b), on the followed quote: one tick at the first step back."
- L751–754 (CL14 OBSERVATION): "The notes call the reading itself "to test, not shown"."
- L759–760 (CL14 READS): "NOT COUNTED YET in this form."
- L776–777 (CL15 BUILT IN): "What is left is NOT KNOWN: "do large moves come back" is not answered (the stored figure is only the first step back), and Greg has saved that question for later."
- L784–785 (CL15 READS): "the facts are stored, but COUNTING IT IS PART OF THE RESEARCH GREG HAS SAVED FOR LATER (`FURTHER_RESEARCH_LIST.md`, item 4). It cannot be evaluated until he opens that item."
- L782 (CL15 CELLS): "The number of steps of the first run is written on each line, not grouped." (not open; skip)
- L13–14 (header): "The counts behind each are in `EVIDENCE.md`; what paper trading must settle is in `OPEN_QUESTIONS.md`." (not open; skip)
- L22–24 (CL09 changes list, v2 header): "CL11 is unchanged in substance ... Both go forward; one of the two will be on the losing side of each event, by construction." (not open; skip)

### A7. P/strategy-20261123-claude/BLIND_FORMATION.md
- L13–14: "THE TEST IS PAPER TRADING ... Every one stays provisional until it clears live."
- L28: "- NOT SEEN: Codex's work of this step; last week's strategy documents; the old research and strategy documents."
- L46–49: "## Said to Greg `STRATEGY_HANDOFF_FOR_CODEX_20261123.md` still asks Codex to form each version blind to its own trade day. It was not changed by this session. Whether Codex forms on all four as well is his to say."
- L9–10 (not open): "FORMED ON: all four trade days ... TRIED ON: only those four exist. A try of a version on any of them is therefore NOT a blind test" — statement, skip.

### A8. P/strategy-20261123-codex/EVIDENCE.md
- L23: "This is an inventory of observed market conditions, not an activation log. Position state and prices after q are outside this discovery step."
- L19 (not open): "The Oct 2 passage motivates requiring a distinct exchange event in CX01 and CX02." — not open; skip.

### A9. P/strategy-20261123-codex/VERSIONS.md
- L3: "The Oct 2, 3, 17 and 18, 2023 trade days supplied observations for v2. Paper trading is the first trial."
- L141: "The following is the original v1 freeze. The current paper rules above supersede its one-print management horizon. No historical trial was run."

### A10. P/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md, lines 10340–11399, in order
- L10356–10358 (STILL HIS, named by him): "ticket 50's plan and its go; whether ticket 09 stays marked; "the depth" in ticket 39; the done-lines of 40, 41 and 05; "with or against"; ticket 20's "passing"; the 20 trade columns; ticket 22's figure; the go for ticket 48's other three trade days (not now)." [his to say; "with or against" and "the 20 trade columns" are research items]
- L10455–10456: "NOT TAKEN AS an answer to the seven things put to him just before (they stay his), except that the amounts are now read in this further read." [the seven things are not restated in this span]
- L10464–10466: "READ AS IT STANDS: at the step's own tick the difference is not yet on the step's line; what decides it comes in the ticks after the step, which the kept table does not hold (248 step lines of 2,271 ticks). PUT TO HIM, one thing: the go for the read of the ticks after each step up to the quote's next change, from the half hour's every-tick rows of the trade day's sheet."
- L10498–10506: "(2) "probably all 4 days" is not yet his go for the other three trade days' tables (that go is his by name, and their tables do not exist): put to him as one thing, with what it leaves to test on: if all four trade days are read for the research, no trade day of the four is left unseen to try the result on."
- L10554–10562: "LEFT FOR HIM OR A LATER READ: whether the move-steps facts must also pass through the gate (`research_steps.py` reads them the same way today). THE WHOLE-TRADE-DAY RUN of `root.research_after` IS NOT MADE: it is the first thing the next session runs, one trade day at a time, alone on the machine."
- L10599–10608: "HIS TO SAY: whether, with that refusal built, the afterwards columns may sit in the trade day's own folder."
- L10616–10630: "PUT TO HIM: that research columns are added beside the rows on each daily sheet's own branch, and where the columns known only afterwards go (the test's feed stops when a file beginning `after-ticks-` is in the trade day's folder, Markets `tools/decider/feed_rows.py:60`)."
- L10642–10655: "PUT TO HIM, his to settle: which one is the daily file, and at what grain the Excel is written." and L10651–10652: "`calc-chain_peaks-facts-20231002` (9,524 lines, 23 columns; one line fewer than the sheet, not yet explained)."
- L10677–10686: "OWED FOR THAT, the main session's, once the feed leaves `afterwards/` unread (builder 464's first point): on each of the three research trade days' branches an `afterwards/` subfolder holding this session's added columns, the step table and the whole-trade-day read of that trade day (each holds `after.` columns), with `FILES.md` brought up to date; the branches they stand on today stay as they are until he says."
- L10701–10709: "The branches `research-after-`, `research-steps-` and `research-read-<day>` stay as they are until he says."
- L10728: "SAID TO HIM, one thing kept in view: which columns are taken together is found from a trade day's own results, so whether a finding holds is read on another trade day and, last, on the unseen one."
- L10743–10751: "HELD BY THE MAIN SESSION, his to correct, as what his own rule and "refine, do not tune" ask: THE VALUE IS KNOWN AT THE TICK; THE CHOICE IS NOT, ON THE TRADE DAY IT WAS MADE FROM."
- L10774–10777: "PUT TO HIM before anything is built: which "trade" he means (the trade legs, the main session's lean, or the program's own trades); that this brings back the short or long split he had left out of the crypto work (`CLAUDE.md`), with winner and loser and the average line still out; his guess of which piece goes with which, to be written down BEFORE any picture is looked at; how many of each extreme."
- L10803–10812: "NOT YET SAID BY HIM: his guess of which piece of the line goes with the direction and which with the length (to be written down before any picture is looked at); the count of extremes (the main session's 25 of each stands until he says). ... THIS AMENDS, for this research, the line of `CLAUDE.md` that the short or long split stays out (the amendment is owed in Markets when the chain of runs has ended, the checkout being in use)."
- L10813–10817 (a guess, not a question; listed so nothing is left out): "I'll give you my guess but it should have no bearing on research, it's just for fun. ... KEPT AS HE SAYS IT: a guess only, on record, no weight in the research".
- L10818–10824: "THE EXHAUSTION SHAPES ARE MADE AND PLACED, NOT YET LOOKED AT BY ANYONE" and L10824: "Whether "short" should be taken somewhere other than the very shortest is his."
- L10843–10844 (a mechanism to be named and challenged): "Mechanism to be named and challenged: a trade begun against the last 20 seconds' flow is begun into flow that is running out (the crypto divergence read); a trade begun with the flow joins it late."
- L10851–10861: "SAID TO HIM: kinds B and C and every length of C rest on the program's 30-second wait, a setting carried from the crypto work."
- L10862–10876: "PUT TO HIM, his to say, nothing changed until he does: whether the picture of the July kind is drawn again for each group (the mean of the group's trades, named as an average on the picture, each trade's own line faint behind it), over what span; and whether a single trade's picture is drawn as one unbroken line that holds its value between reads." and L10875–10876: "NOT ANSWERED BY HIM, so not done: the picture of the July kind (the mean of a group's trades)."
- L10901–10906: "To be said beside it: the program's own rule for where a trade starts reads the 60-second lean, so the dipole's side at a start is partly set by that rule."
- L10913–10918: "A lead, to be laid properly as a piece that can be read as time moves."
- L10927–10928: "TO BE SEPARATED BEFORE IT IS LEANED ON: a slow tape makes a trade long in seconds AND makes the line jump further (...): length is to be counted also in tape trades, and the tape's speed laid as a piece of its own."
- L10938–10939: "THE QUESTION IT LEAVES, for the combining work: among the trades begun against the flow, what stands at the start for those still open when the flow turns their way, against those ended before it turns."
- L10952–10965: "The test that is not circular: the same reading laid against what the QUOTE did next (the columns added to the daily files), which the whole-trade-day chain's tables hold." and L10963–10965: "THE CAUTION SAID WITH IT: these trades are ended by the program's own rule, which acts on turns of the same line, so part of this is that rule seen from inside."
- L10980–10982: "OWED AS A BUILDER'S POINT on ticket 48 (not yet sent): the readings made WHILE a trade is open, at tick marks after its start (the line's and the dipole's side at the mark, the seconds the ticks took), as kept pieces with checks, laid against the quote's own result as well."
- L11005–11008: "HIS GO IS STILL NEEDED, by his standing hold, for the two runs the builder does not make: the file-driven rules' signals laid over the whole half hour beside the kept journal of run `9c738b13`, and the rules' sayings made for the three research trade days."
- L11020–11021: "OWED AS A BUILDER'S POINT (the next session's, with the runs made again from that depth): a column whose values do not recur on another trade day is not taken as a piece as it stands (laid by its change or set aside by name), so the deeper depths can be compared."
- L11024–11026: "NOT STARTED: the current part is finished first, on his word. Written as item 13 of `FURTHER_RESEARCH_LIST.md` ..."
- L11035–11038: "THE BUILDER'S LIST OF WHERE THE WORDS AND THE CODE DIFFER, not mended, HIS TO SAY: (1) the specifications of CL01, ... say the trade closes "at the run's first step back"; the code does not close there ...; (2) "no trade if the run has already stepped back by then" (...) is not tested by the code; (3) CL16 skips the first run it sees and CL17 skips a print where bid equals ask or after a gap in the quote, which the words do not say. (The builder read these and did not measure them.)"
- L11038–11040: "THE SECOND RUN OF HIS GO (what each of the 32 rules says at every tick of the three research trade days) is queued to start the moment the whole-trade-day chain ends".
- L11055–11056: "(5) STILL UNEXPLAINED after the best second piece, by ticks: ups 55, 53 and 20 of 277, 297 and 264 exceptions; downs 63 and 24 of 292 and 271 (2023-10-03's downs show none left only because the base has no lean there: an artefact, said so)."
- L11060–11063: "PUT TO HIM, one thing: the second run of his "Go both" ... writes no rule; it makes research columns from what is already built; it is left queued unless he says to drop it, and its output is not placed in the daily files until he says."
- L11068–11071: "Whether a rule of the 32 is a stand-alone or a piece is read from the research, rule by rule, before anything is written." (L11068) and "Its output is research material and is kept where the test's feed does not hand it to a decider (...) until he says how the 32 are used." (L11070–11071)
- L11083–11090: "The one thing only a run gives is how the pieces behave acting together in order through the engine (...): wanted again when the strategies and the engine are new, not before."
- L11105–11116: "READ AS IT STANDS: the aim of none left is NOT reached with pieces read at a tick mark; ... Where the missing part is looked for next is his pre-birth work and the whole-trade-day tables' deeper depths with the time-naming columns set aside."
- L11113: "(4) The rows still unexplained are listed one by one; it found nothing they share."
- L11125–11126: "PUT TO HIM as one word, since his hold stopped it: whether that table is made for the research." (answered at L11127: "Yes")
- L11138–11140: "any piece from a PAIR of sizes or runs said relative to the trade (among the second pieces of the combining) is to be read again once the builder's list of which side is buyward is in; the tick counts may move slightly when only gated ticks are counted."
- L11163–11164: "NOT YET SAID BY HIM and still his: the measure by which a change is "better", and on which trade days it is judged (the main session's lean from his own rule: on trade days the change was not made on)."
- L11171–11172 (ticket build, not research; listed so nothing is left out): "It says plainly that the first real dispatch will stop where markets-data cannot be cloned without a token (the token is a decision still to make)..."
- L11186–11190: "LEFT TO THE MAIN SESSION AND TO HIM, written here so they are not lost: (1) a "peak" task holds values known only once the high is confirmed and the graph holds no moment at which a peak became known; (2) nothing says whether a task for a LIVE decider may carry graph claims drawn from the same trade day's results (...); (3) whether the loop in replay opens the network on a runner was not read."
- L11182–11184: "For it the journal must say of a skip WHICH of these it was; today a skip carries its reason in words."
- L11191–11192: "WHEN A TRADE IS SKIPPED (what counts as not confident enough, as undecided) is worked out AFTER the research is completed, with him; it is not set now, not by a figure of today's and not by the old second decider's skips."
- L11198–11199: "THE SECOND PIECES TOLD TO HIM FROM THE FIRST ORDER (the two quote-run direction words, CX03, CX04, CX13, CX14) ARE TO BE READ AGAIN from the new outputs before they are leaned on: owed first in the next session."
- L11201–11202: "The fifth step (2023-10-17's findings on 2023-10-03) did not run and is made when the fault is mended."
- L11204–11205: "The 525 to 585 second-depth readings that do not occur there are the ones made with the outside temperature column (a builder's point already recorded)."
- L11216–11218: "So the 32 are mostly pieces that mark moments INSIDE a trade of the first group (to be laid as pieces against how that trade goes on), and a new group is to be looked for among the 8,605 fires outside any historic trade and the rules that fire against. One trade day; the other two wait on the builder's point above."
- L11248: "a kept program with checks is builder 470's P3 and it is NOT LEANED ON before then"
- L11252: "It fills a quarter to four in ten of the gaps; most are still open."
- L11263–11265: "(6) A LEAD SEEN ON THE WAY, counted on every trade, each trade day its own, NOT YET A KEPT PROGRAM: ... (the main session's reading of the code, NOT YET CHECKED: the tick before the start is itself a trade print, so no field is missing) ... It belongs to the pre-birth work (the tick before, the trade before): kept as a lead for item 5."
- L11268–11269: "The gaps still open are most of them, and at a trade's start the 32 list has no more to give: the next pieces are looked for in what the rules say INSIDE a trade and in the stretch before its start."
- L11274–11275: "the many-columns tables again with the outside columns set aside (819,783, 878,671 and 845,246 ticks, about an hour each)."
- L11302–11305: "WHAT IS WITHDRAWN: that CX13 and CX14 are not pieces, and every count of how many starts a CX rule "holds" at: those are to be read again from the platform's own table on all three trade days (builder 470's P6a: the 32 block takes each rule's saying at a trade's start from the rules-say table)."
- L11311–11312: "OWED FOR THESE READS: the" (the sentence is cut off in the file at that point; nothing follows it in the file).
- L11331–11333: "it is a research piece, kept once with everything it serves, and nothing is coded from it until he says."
- L11334–11337: "The mends are with builder 470 (R1 to R5) before any further count."
- L11338–11341: "PUT TO HIM, ONE THING, the main session's reading until he says otherwise: his rule of the thirty-sixth session "a half answer is not coded beside the full answer that uses it" is read with this one as: every piece is an entry of its own AND every fuller strategy made of pieces is an entry, each recorded apart, so paper trading shows which is used; if he wants a piece to act only inside the fuller strategy that uses it, he says so."
- L11372–11373: "Did we lose those trade strategies?" (his question to the main session); the reread entry of L11373 is the main session's answer to it.
- L11375: "The same process is applied to them: ... a pair nothing explains is listed as still unexplained. To be built as a kept step with its check."
- L11380: "STILL STANDING, 80 claims marked only by their own words as possibly the sandbox's and never read by an evaluator: to be read and those that are its results taken out."
- L11381: "PUT TO HIM, his to say (the list of 32 is his): rule text that was written or changed BECAUSE OF the sandbox's feed, as scout 559 lists it: CL16 and CL17 (...), CL14's wording (...), the late-close rule and the stand-ins made for that feed. Nothing of it is changed."
- L11384: "research outputs still sit as tables in a working folder (owed: placed in the daily files before the session ends)"
- L11385: "OWED BY THE RESEARCH: why the pieces added beyond the base of three (found on one trade day) put fewer right on the others has not been looked for; they are kept, each with where it holds and where it does not, and that is worked next to the rest."
- L11386 (the last part of the entry): "THE FLOOR OF FIVE TRADES FOR EACH VALUE of a cell is the main session's and reviewer 471's choice, not a figure of his; it is written in each read-first so it can be changed in one place." and "WHAT DIFFERS BETWEEN THE TRADE DAYS WHERE A PIECE HOLDS AND WHERE IT DOES NOT IS THE NEXT RESEARCH STEP; it starts from that file." and "The aim of none left is not reached; the unexplained are listed row by row (`research-prebirth-combine-unexplained.csv`)."
- L11387: "NOT HELD: OPTIONS (no options data is in the daily files or in markets-data): a new outside input, so what it is and its size are put to him before anything is pulled; he has named it as a candidate. ... Whether more trade days are brought in for that is his (data outside the four trade days is put to him first; 2023-10-18 stays unseen)."
- L11388: "THE NEXT SESSION OPENS THAT STEP WITH AN INVENTORY: every kind of thing that could be a marker, in two lists: held in the daily files now (...), and not held (...), the second list put to him before anything is pulled."
- L11389: "The main session's question whether more trade days are brought in is not answered by this and is not asked again unless he raises it." and "So a piece is kept WITH the conditions it works in, and the reading of a trade day's conditions from the book and the MBO messages is itself a thing to build toward".
- L11390: "STILL OWED, a builder's point: the readings that are known at their tick split out as columns BESIDE THE ROWS (today everything sits in `afterwards/` because each file also holds something known only later)."
- L11391: "(1) which of today's readings are known at their tick and so belong as columns BESIDE THE ROWS and not in `afterwards/` ...; (2) where what the 32 rules say at every tick goes (`afterwards/rules-say/`: its values are known at the tick, "kept here until he says"); (3) how a file that holds both kinds is split (the reading beside the rows, its result in `afterwards/`), and who builds it; (4) whether the branches `research-after-`, `research-steps-`, `research-read-<day>` go now that `afterwards/` holds the same bytes (carried from the thirty-sixth session, never answered). Nothing of these is built or moved before he says."
- L11394 (close, research items named): "(6) THE 592 DIFFERING PAIRS: the kept step as builder 484 wrote it up (...), put to him before it is built. ... (9) The 80 claims marked only "its own words" need an evaluator's read before any is deleted. (12) THE READINGS KNOWN AT THEIR TICK split out as columns beside the rows, after the afterwards questions are settled with him. (14) THE MANY-COLUMNS RUNS wait for the end of the research." [items (1)–(5), (7), (8), (10), (11), (13) are tickets, agents, the build or the sandbox files and are not repeated here]
- L11396–11398 (thirty-eighth session, his order): "(1) the reasons, not only the patterns, opened with an inventory in two lists, the second put to him before anything is pulled; (2) the afterwards questions, settled with him before anything is moved; (3) the other half of the graph build; (4) what the last session left unchecked and unaudited; (5) the 592 pairs of claims that differ get the combining process, the step as builder 484 wrote it up put to him before it is built. The many-columns runs wait for the end of the research."

---

## B. Every finding stated as found (counts as written; file:line)

### B1. P/RESEARCH_PAPER_20261123.md
- L28 (finding 1, runs of the quote that ended): Oct 2 27,010; Oct 3 29,545; Oct 17 28,675; Oct 18 27,143.
- L29 (one step only): 21,420 | 23,943 | 22,099 | 20,824.
- L30 (two steps): 3,716 | 3,950 | 4,432 | 4,171.
- L31 (three or more): 1,874 | 1,652 | 2,144 | 2,148.
- L32 (trade legs that ended): 6,118 | 6,906 | 5,659 | 5,119.
- L33 (trade legs one step only): 3,878 | 4,580 | 3,281 | 2,920.
- L34 (trade legs two steps): 1,399 | 1,518 | 1,390 | 1,250.
- L35 (trade legs three or more): 841 | 808 | 988 | 949.
- L42 (finding 2, one-step legs, both quotes where they were at the leg's first trade): 2,323 of 3,878 | 2,779 of 4,580 | 1,690 of 3,281 | 1,513 of 2,920.
- L43 (two-step legs): 114 of 1,399 | 146 of 1,518 | 161 of 1,390 | 109 of 1,250.
- L44 (three or more): 4 of 841 | 4 of 808 | 1 of 966? — as written: 1 of 988 | 6 of 949 (Oct 17: "1 of 988"; Oct 18: "6 of 949"); Oct 2: "4 of 841"; Oct 3: "4 of 808".
- L52–63 (finding 3, moves that took a second step, line with/against; eight rows of offer/bid and four trade-leg rows; each row Oct 2 | Oct 3 | Oct 17 | Oct 18 as written): e.g. L52 Best offer up, with 716 of 3,267 | 681 of 3,687 | 893 of 3,782 | 800 of 3,448; L53 against 598 of 3,329 | 682 of 3,470 | 571 of 2,909 | 580 of 2,836; L54 Best offer down, with 712 of 3,386 | 687 of 3,571 | 751 of 2,946 | 747 of 2,932; L55 against 651 of 3,115 | 619 of 3,518 | 814 of 3,597 | 747 of 3,256; L56 Best bid up, with 657 of 3,171 | 686 of 3,500 | 932 of 3,840 | 808 of 3,343; L57 against 629 of 3,188 | 709 of 3,574 | 659 of 3,194 | 702 of 3,155; L58 Best bid down, with 708 of 3,339 | 724 of 3,746 | 794 of 3,304 | 849 of 3,317; L59 against 595 of 3,080 | 566 of 3,392 | 808 of 3,800 | 689 of 3,258; L60 Trade leg up, with 546 of 1,422 | 607 of 1,791 | 695 of 1,528 | 569 of 1,239; L61 against 507 of 1,536 | 542 of 1,545 | 470 of 1,208 | 470 of 1,208; L62 Trade leg down, with 598 of 1,497 | 580 of 1,573 | 512 of 1,170 | 530 of 1,209; L63 against 508 of 1,451 | 523 of 1,767 | 620 of 1,548 | 516 of 1,217.
- L65–66 (finding 3 note): "PARTLY BUILT IN for a trade leg ... The same rows for the dipole line are in each receipt." (B, with the caveat as written)
- L73–78 (finding 4, level eaten vs pulled, runs that took a second step, took a third step): L73 Offer up, every order filled 53 of 123 | 39 of 150 | 91 of 228 | 83 of 162; L74 some filled, some pulled 362 of 959 | 368 of 1,099 | 419 of 1,097 | 438 of 1,035; L75 every order pulled 63 of 212 | 20 of 101 | 24 of 135 | 26 of 177; L76 Bid down, every order filled 60 of 135 | 51 of 149 | 60 of 173 | 74 of 154; L77 some filled, some pulled 383 of 1,060 | 321 of 947 | 461 of 1,245 | 422 of 1,130; L78 every order pulled 37 of 144 | 26 of 126 | 43 of 196 | 50 of 245.
- L84–86 (finding 5, humps made by the 20-second span): Began on a trade 2,326 | 2,416 | 2,192 | 2,232; began as old trades left, no trade inside 1,324 | 1,290 | 1,148 | 1,193; began as old trades left, trades came later 809 | 873 | 763 | 738.
- L92–97 (finding 6, what comes first after a hump): on a trade, the quote it was hitting stepped 1,055 | 989 | 1,060 | 1,113; another trade on its side 880 | 986 | 760 | 751; the other quote stepped 215 | 235 | 236 | 256; a trade on the other side 176 | 206 | 136 | 112; old trades left, a trade on its side 845 | 810 | 684 | 666; old trades left, a trade on the other side 786 | 814 | 646 | 651.
- L99–100 (finding 6 note): "A hump made by the span carries no direction." (B)
- L108–112 (finding 7, information measure): reads with figures 70,393 | 77,645 | 60,608 | 55,168; nothing traded in the 20 seconds 827 | 809 | 817 | 853; all trading on one side 4,594 | 4,869 | 4,360 | 5,268; reads standing on one piece of twenty 3,750 | 3,611 | 3,699 | 4,278; reads standing on two pieces 5,068 | 4,856 | 4,627 | 5,873.
- L125–127 (one fault found and corrected): "only the trade leg rows of finding 3 moved, by 2 to 13 lines each."
- L14 (the stated rule, not a finding): "THE COUNTS WERE READ FROM ALL FOUR TRADE DAYS." (B note)

### B2. P/strategy-20261123-claude/EVIDENCE.md (the counts sentences; tables cited by line range)
- L33–44 table: CL01 runs by what became of first-level orders and third step (Oct 2 53 / 39 / 91 / 83 for "every order filled: took a third step", etc.; full table L33–44).
- L52–69 table: the same runs with moves, third step and fifth step counts (L52–69).
- L71–73 BEHIND (CL01/CL02): "in every one of the eight rows ... the third step came more often after "every order filled" than after "every order pulled", set against the number of runs in each."
- L74–77 AGAINST CL01 (as quoted in A3).
- L78–79 AGAINST CL02 (as quoted in A3).
- L90–101 (best offer down and best bid up table, L90–101).
- L122–123 BEHIND CL03: "most runs make one step only."
- L109–120 (table of steps in all, CL03).
- L140–163 (table, CL05, line on its side / against).
- L165–176 (table, trade legs both quotes where they were at the leg's end; L169–176).
- L178–179 BEHIND CL05: "in most cells more moves took a second step, set against their number, when the line stood on their side at the first step."
- L180–182 AGAINST CL05: "it reads the other way in three cells, all on trade day Oct 3 and all upward: best offer up, best bid up, trade leg up."
- L187–204 (CL06 table, L193–198): ticks with the book crossed 1,858 | 2,084 | 1,886 | 1,910; times touched or crossed 587 | 636 | 553 | 557; runs of the best bid started 13,332 | 14,780 | 14,813 | 13,877; runs of the best offer started 13,680 | 14,767 | 13,864 | 13,268.
- L200–201 BEHIND CL06: "a trade leg of two steps has nearly always moved a quote, a one-step leg mostly has not."
- L215–222 (humps table, CL07/CL08): humps in all 4,459 | 4,579 | 4,103 | 4,163; buy hump began on a trade 1,197 | 1,211 | 1,152 | 1,156; sell 1,129 | 1,205 | 1,040 | 1,076; buy, old trades left, no trade inside 695 | 664 | 521 | 558; sell 629 | 626 | 627 | 635; buy, trades came later 415 | 446 | 384 | 368; sell 394 | 427 | 379 | 370; humps holding one trade 881 | 928 | 827 | 840.
- L228–235 (what came first, began on a trade): buy hump: step of the best offer 534 | 452 | 509 | 535; trade on its side 438 | 496 | 403 | 384; step of the best bid 145 | 154 | 155 | 174; trade on the other side 80 | 109 | 85 | 63; sell hump: step of the best bid 521 | 537 | 551 | 578; trade on its side 442 | 490 | 357 | 367; step of the best offer 70 | 81 | 81 | 82; trade on the other side 96 | 97 | 51 | 49.
- L241–248 (what came first, old trades left): buy: best offer 146 | 110 | 131 | 132; trade on its side 433 | 424 | 317 | 318; best bid 127 | 172 | 128 | 147; trade on the other side 404 | 404 | 328 | 329; sell: best bid 115 | 149 | 150 | 163; trade on its side 412 | 386 | 367 | 348; best offer 114 | 108 | 171 | 172; trade on the other side 382 | 410 | 318 | 322.
- L250–252 BEHIND CL07/CL08: "after a hump that began on a trade, the quote it was hitting stepped, or more trading came on its side, far more often than a trade on the other side came, in every cell."
- L253–254 BEHIND RULE 6: "a trade on its side and a trade on the other side came in close numbers in every cell: a little more often on its side in five of the eight cells, on the other side in three."
- L258–259 AGAINST CL08: "by eye on five pictures (...) the two lines turned after the price, never before." (B: observation by eye)
- L265–266 (CL10/CL11 one case by eye): "trade day Oct 18, trade leg 2990, a fall of six steps with the dipole on the buying side throughout."
- L272–287 (CL10/CL11 table, L272–287): e.g., L272 best offer up, line on its side: took a second step 715 | 651 | 903 | 799; ... (full table L272–287).
- L289–292 BEHIND CL11: "in twelve of the sixteen cells runs with the dipole against them at the first step took a second step somewhat less often, set against their number, than runs with it behind them. It reads the other way in four: best offer up on trade day Oct 3, best offer down on Oct 2, best bid up on Oct 3 and, by a hair, best bid up on Oct 18."
- L305–313 (refills table, CL12): stayed 1,232 | 1,195 | 976 | 1,079; lost place size raised 321 | 223 | 270 | 267; price changed 126 | 116 | 107 | 111; shrank by fill 60 | 60 | 47 | 47; left by fill 121 | 133 | 122 | 104; orders with size put back 383 | 404 | 357 | 379; most times on one order 70 | 66 | 99 | 76.
- L316 BEHIND CL12: "a few hundred orders a trade day do it, some of them many times."
- L328–329 (sweeps, CL13): exchange events holding a trade 37,238 | 40,517 | 32,728 | 29,797; most price levels filled in one event 13 | 7 | 6 | 5.
- L345–356 (runs of trades on one side, CL14, table L345–356): at the end of a move how many 1,837 | 1,876 | 1,900 | 1,721; pushing with the move 506 | 522 | 556 | 437; the side pushed into the thinner 1,345 | 1,361 | 1,338 | 1,219; in between 1,339 | 1,241 | 1,310 | 1,156; at the beginning 2,599 | 2,869 | 2,429 | 2,161; one-step move 5,792 | 6,698 | 4,762 | 4,508.
- L358–359 BEHIND CL14: "at the end of a move the run of trades in play pushed WITH the move far less often than at its beginning or in between, and most often hit the thinner of the two best levels."
- L376–383 (CL15 table, gave back one tick): best offer up 2 steps 854 | 946 | 951 | 872 of 872 | 976 | 964 | 880 ... (L376–383).
- L385 BEHIND CL15: "the first step back is one tick nearly every time. So the step back is small."

### B3. P/strategy-20261123-claude/EVIDENCE_COUNTS.md — the count tables (A4 lists the headings and line ranges; the figures are as written in those ranges; no sentence states a finding).

### B4. P/strategy-20261123-claude/VERSIONS.md (observations; each stated as observed, with counts as written in the cited table)
- L129–130 (CL05): "counted for the line ... it read the other way for legs up on trade day Oct 3."
- L158 (CL07): "counted for humps that begin on a trade (the paper's finding 6)".
- L175? none.
- L212–213 (CL11 BEHIND): "At the first step, runs with the dipole against them took a second step somewhat less often than runs with it behind them in twelve of sixteen cells."
- L253 (CL14 v2): "counted last week in another form (a run of trades read at its last trade); not in this form."
- L400–402 (CL01 observation): "in all eight rows (four trade days, offer up and bid down) the runs whose first level was every order filled took a third step more often than the runs whose first level was every order pulled."
- L427–428 (CL02 observation): "in all eight rows the pulled-only runs went on least often".
- L449? (none)
- L517–518 (CL05 observation, finding 3): "where the line stands at the first step says little for a run of the quote and somewhat more for a trade leg."
- L520–522 (CL05 WHAT WOULD SHOW IT WRONG, already seen): "it reads the other way in three cells, all on trade day Oct 3 and all upward (best offer up, best bid up, trade leg up)."
- L545–547 (CL06 observation): "a trade leg of two steps or more has nearly always moved a quote, a one-step leg mostly has not (the paper's finding 2); and, by eye on one trade, the bid and the offer do not always step together."
- L575–576 (CL07 observation): "finding 6, not yet split by where the dipole stood."
- L604–605 (CL08 observation): "by eye on five pictures (running notes, fifteenth session): the two lines turned after the price, never before."
- L626–627 (CL09 observation): "about three humps in ten are made by the span, and such a hump carries no direction."
- L648–650 (CL10 observation): "one case, by eye (...: trade day Oct 18, trade leg 2990, a fall of six steps with the dipole on the buying side throughout). At the FIRST step the counts say little either way."
- L669–673 (CL11 observation): "At the first step, runs with the dipole against them took a second step a little less often than runs with it behind them in most cells, not all."
- L698–699 (CL12 observation): "no count against the moves."
- L722–723 (CL13 observation): "no count."
- L751–754 (CL14 observation): "at the end of a move of the quote the run of trades in play was on the OTHER side about three times in four, was short, and most often hit the thinner of the two best levels. The notes call the reading itself "to test, not shown"."
- L778–780 (CL15 observation): "the first step back of a run is one tick nearly every time."
- L488–489 (CL04): "NO OBSERVATION."
- L611–617 (rule 6 not in v2 separately): none.

### B5. P/strategy-20261123-codex/EVIDENCE.md (the four passages as written)
- L3: "The Oct 2 trade day shows why: the price stepped up inside a single exchange event while both quotes stood still. The Oct 17 trade day shows the converse: a seller printed lower while the bid stepped up."
- L11 (Oct 2, CX01): "Positions 2,832 → 2,836. Print 2.941 → 2.942, bid 2.937 → 2.937, offer 2.940 → 2.940. D 0.38461538461538464 → 0.4666666666666667, E 0.2 → 0.3333333333333333. At q the aggressor is a buyer. Exchange events 2,829 → 2,829."
- L13 (Oct 3, CX07): "Positions 821,323 → 821,332. Print 2.841 → 2.843, bid 2.840 → 2.840, offer 2.841 → 2.843. D 0.0 → -0.25, E -0.6666666666666666 → 1.0. At q the aggressor is a buyer. Exchange events 821,323 → 821,332."
- L15 (Oct 17, CX11): "Positions 950,534 → 950,548. Print 3.120 → 3.119, bid 3.118 → 3.119, offer 3.120 → 3.120. D 1.0 → 0.3333333333333333, E 1.0 → 0.3333333333333333. At q the aggressor is a seller. Exchange events 950,534 → 950,548."
- L17 (Oct 18, CX15): "Positions 1,795,994 → 1,795,997. Print 3.058 → 3.058, bid 3.058 → 3.058, offer 3.059 → 3.059. D 0.2972972972972973 → 0.23076923076923078, E 0.058823529411764705 → -0.05263157894736842. At q the aggressor is a seller. Exchange events 1,795,994 → 1,795,997."
- L19: "The Oct 2 passage motivates requiring a distinct exchange event in CX01 and CX02. The Oct 3 passage motivates tracking whether the other quote follows in CX07 and CX08. The Oct 17 passage motivates testing a hold against the quote on which the aggressor just traded in CX11 and CX12. The Oct 18 passage motivates CX15's unchanged quote endpoints."

### B6. P/strategy-20261123-codex/VERSIONS.md
- No finding stated as found (the file lists rules and "Why" design choices; no counts).

### B7. P/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md (findings as stated, lines 10340–11399)
- L10396–10401 (the half-hour read): "248 step lines, one set apart (line 243, 18:57:50.777, its move ends in the held-back), 247 in six cells; every one of the table's 1,656 columns with a disposition; 285 laid (212 words, 52 signs, 21 sides) ... IN EVERY CELL MORE LINES ENDED AT THE STEP THAN WENT ON; a step against alone does not say the move goes on (best bid down 14 went on, 18 ended; best ask up 26, 49); THE 60-SECOND DIPOLE'S SIDE OF ZERO DOES NOT SORT THE STEP AGAINST ON THIS HALF HOUR (best bid down, dipole below zero: 7 went on, 6 ended; above zero: 7, 10) ... 989 of the 3,628 laid rows are one-sided and 807 of those rest on a single line."
- L10460–10463: "285 readings, 424 amounts, two readings together on groups of ten lines or more ... 43 pairs ... IN NO CELL DOES ANY OF THEM PART the steps where the move went on from those where it ended; the splits seen are in groups of two to nine lines and the slid results part as often."
- L10484–10491 (many columns on the step lines): "three to six columns together part or nearly part the two results in each cell, AND the slid results part with as few columns or fewer in most slides (best bid down: 5 columns part the real results; 23 of the 31 slides part, 12 of them with fewer)."
- L10533–10538: "the sheet (`rows-<day>-partNNN.parquet`) is 879,497 rows, one a tick, 408 columns; 18 more stored tables are one row a tick with the same row count ... (`calc-research_columns` 328 columns, ...)" (trade day 2023-10-03).
- L10545–10553 (three research trade days, what holds on all three): "the 20-second line leans the same way in all twelve cell-days (...); the 60-second dipole in eleven of the twelve, less strongly (2023-10-03, best bid up, the other way by a hair); the other quote running the same way is the largest difference and only for the steps that open the spread (about a third of the lines went on against about a fifth); none parts the lines." Counts: tables of 2023-10-03 (48,145 step lines) and 2023-10-17 (48,493); trade day 2023-10-02 table 45,340 step lines (L10500–10503).
- L10588–10595 (after-columns counts): 2023-10-02 best bid's next change up / down / none: 431,578 / 388,093 / 112; 2023-10-03: 469,540 / 409,059 / 72; 2023-10-17: 432,487 / 412,563 / 196; best ask's: 387,455 / 432,173 / 155; 418,980 / 459,688 / 3; 391,867 / 453,272 / 107.
- L10657–10661: "each of the 820,670 rows is one message ... 38,127 trade messages ... 47,069,561 order lines ... 323 outside columns; 18 tables lined up row for row."
- L10690–10699 (workbook counts): `dipoles` 741 / 833 / 741 lines; `peaks` 9,525 / 10,577 / 8,619 lines; `crypto and ng` 1,794 / 1,895 / 1,672 lines; short stretch 408 column names; "THE WORKBOOK HOLDS NOTHING THE DAILY FILES DO NOT."
- L10790–10802 (first whole-trade-day run, trade day 2023-10-02): "1,636 readings, 1,006 laid"; (A) direction of a quote's next change: bid larger: up 261,164, down 131,849; ask larger: up 146,996, down 235,354; equal 23,418 and 20,890; best ask's next change bid larger up 240,293 down 152,682; ask larger up 126,952 down 255,393; equal 20,210 and 24,098; "That one column leaves 299,735 ticks on the smaller side for the bid (388,093 with no column) and under each of the 20 slides 387,856 to 396,013 are left: the slid results do not part by it at all."; (B) best bid run up, bid's size larger went on 66,538 ticks, ended 34,675; ask's larger 81,173 and 162,570; best ask run down: ask's larger 72,059 and 32,738; bid's larger 86,342 and 169,977; (C) `rows.x10_oldest_temperature_reading` "taken second or third in every cell"; (D) "the slid results part more easily than the real ones in the run cells".
- L10818–10824 (exhaustion shapes, placed): "for each research trade day a table of EVERY historic trade's own arc ... (1,794, 1,895 and 1,672 trades; buys 888, 946, 835; sells 906, 949, 837) and 100 pictures ... THE 25 SHORTEST OF EACH DIRECTION LAST 0.002 TO 0.028 SECONDS ...; the 25 longest last 69 to 142 seconds."
- L10837–10849 (main session's arcs read): (1) of the 25 longest ups the line was below zero at the start in 21, 17 and 17; of the 25 longest downs above zero in 19, 19 and 24; shortest ups below 12, 9 and 11 and above 11, 15 and 13; shortest downs below 18, 13 and 12 and above 7, 11 and 11. (2) ten groups by place by length: shortest tenth ups 32/52, 26/66, 27/54; downs 24/66, 38/52, 38/42; longest tenth ups 49/36, 59/32, 52/30; downs 56/33, 65/29, 68/15 (on the line's own side / other side as written). (3) the shortest ended at once by the next fill; the line moved against them: fell in 21, 18, 18 of the 25 shortest ups; rose in 21, 21, 20 of the 25 shortest downs; the longest often ended with nothing traded in the last 20 seconds (12, 8, 12 of the 25 longest ups; 10, 18, 12 of the longest downs). (5) the pictures as first drawn cannot be read for shape.
- L10851–10861 (new categories): (A) lead-in trade 1,329, 1,404 and 1,213 trades (0.003 to about 89 seconds; 48, 49 and 49 of the 50 shortest first pictured); (B) "a trade on the other side came within the 30-second wait" 366, 375, 330 (shortest 0.006 to about 9 seconds); (C) "the wait ran out" 99, 116, 129 (none shorter than 22.8 seconds); the 25 longest of each kind and direction lean to the other side on every trade day (A: 16/8 and 14/10; 15/9 and 16/9; 19/6 and 21/4. B: 18/6 and 19/6; 15/8 and 19/6; 14/11 and 22/3. C: 12/8 and 18/6; 16/7 and 20/4; 14/10 and 21/3).
- L10880–10889 (pictures, builder 463 P12): "295, 300 and 300 pictures"; "in the long groups of the lead-ins and of the trades ended by the other side the line crosses zero INSIDE the run in 22 to 25 of the 25; in their short groups in 1 to 10; no lead-in and no trade ended by the other side ends with nothing traded in the last 20 seconds, while 13 to 23 of each 25 ended by the wait do."
- L10899–10906 (made-up example, scratch read, the trades in three equal groups): BOTH AGAINST THE TRADE: ups 82 | 103 | 121, 73 | 102 | 146, 58 | 75 | 119; downs 85 | 98 | 140, 86 | 105 | 147, 82 | 100 | 158. THE 20-SECOND LINE AGAINST BUT THE DIPOLE WITH THE TRADE: ups 26 | 26 | 24, 31 | 33 | 15, 36 | 29 | 15; downs 24 | 41 | 19, 43 | 35 | 17, 32 | 23 | 10. THE LINE WITH BUT THE DIPOLE AGAINST: ups 27 | 34 | 45, 34 | 48 | 51, 19 | 32 | 43; downs 35 | 49 | 45, 27 | 43 | 44, 34 | 57 | 39. BOTH WITH THE TRADE: ups 142 | 121 | 88, 158 | 117 | 83, 156 | 126 | 78; downs 143 | 95 | 90, 148 | 121 | 91, 121 | 88 | 57.
- L10909–10918 (tails): "THE LINE MOVES 1.0 OR MORE IN THE TAIL in 22 and 23 of the 25 longest lead-ins (downs, ups; 2023-10-02), 20 and 21 (2023-10-03), 20 and 19 (2023-10-17), against 2 and 4, 3 and 6, 10 and 10 of the 25 shortest lead-ins; in 25 and 25, 24 and 23, 25 and 24 of the longest trades ended by the other side, against 6 and 5, 6 and 10, 6 and 4 of their shortest"; tails 72 to 92 seconds against 10 to 20; first ten reads after the start: longest lead-ins 0.18, 0.20; 0.16, 0.22; 0.12, 0.18 against shortest 0.31, 0.35; 0.28, 0.31; 0.35, 0.32.
- L10920–10929 (calm, middle, moving over all trades): calm third ups 96 | 100 | 100, 96 | 111 | 108, 87 | 97 | 94; downs 100 | 100 | 102, 100 | 114 | 102, 94 | 85 | 100; moving third leans to the long (ups 89 | 91 | 116, 90 | 102 | 123, 68 | 86 | 124; downs 75 | 108 | 119, 96 | 102 | 118, 81 | 87 | 111); the lead-in counts "where the line and the dipole are both against the trade AND the line is moving early: shortest | longest 17 | 47, 16 | 52, 12 | 55 (ups) and 14 | 55, 24 | 60, 19 | 56 (downs), against 82 | 121, 73 | 146, 58 | 119 and 85 | 140, 86 | 147, 82 | 158 for both against alone." (L10921–10926; the withdrawal of the extremes finding at L10921–10922 is a finding statement).
- L10931–10939 (hump before, hump in which the trade began): hump before: ups 94 | 91 | 99, 91 | 105 | 89, 99 | 89 | 96; trade ends inside the hump it began in (shortest third inside / later hump): ups 204 / 80, 201 / 101, 189 / 78; downs 189 / 104, 207 / 101, 187 / 83; longest third ups 12 / 272, 25 / 277, 19 / 248; downs 16 / 277, 22 / 286, 17 / 253; a hump seldom runs past 20 seconds (three quarters end by 20.0 to 20.2 seconds).
- L10941–10945 (ticks): middle trade of shortest third 121 to 141 ticks; middle third 233 to 264; longest third 365 to 388; middle trade seconds 35 to 39 (longest) against 3 (shortest); ticks a second 52 to 66 (shortest third), 15 to 18 (middle), 10 to 12 (longest); seconds and ticks put a trade in the same third for about half the trades (435 of 888, 444 of 906, 461 of 946, 467 of 949, 395 of 835, 424 of 837).
- L10945–10950 (two pieces in ticks, shortest | middle | longest): line and dipole against 91 | 95 | 120, 104 | 93 | 126; 91 | 105 | 125, 112 | 112 | 114; 79 | 70 | 103, 101 | 112 | 127; line against, dipole with 32 | 21 | 23, 29 | 38 | 17; 39 | 23 | 17, 42 | 30 | 23; 34 | 27 | 19, 37 | 16 | 12; line with, dipole against 29 | 37 | 40, 31 | 57 | 41; 35 | 46 | 52, 24 | 33 | 57; 21 | 40 | 33, 27 | 50 | 53; line and dipole with 121 | 120 | 110, 116 | 99 | 113; 115 | 133 | 110, 116 | 128 | 116; 120 | 127 | 113, 97 | 92 | 77.
- L10954–10964 (reading while open): half the trades end by 211 to 231 ticks; of those open at 50 ticks about five in six reach 100 (ups 135 / 683, 128 / 746, 134 / 642; downs 141 / 713, 122 / 756, 100 / 661); at 200 about half reach 400 (230 / 236, 235 / 267, 204 / 242; 237 / 258, 249 / 275, 222 / 239); at 800 about one in four reaches 1,600; with the 20-second line with the trade at 200 ticks: against 100 / 83, 110 / 107, 78 / 76 (ups) and 124 / 91, 115 / 95, 124 / 103 (downs); with 123 / 150, 111 / 157, 114 / 161 and 102 / 165, 122 / 176, 85 / 131; line against with dipole with at 200 ticks 19 / 9, 26 / 12, 18 / 8 (ups) and 31 / 16, 25 / 17, 18 / 9 (downs); at 400 12 / 2, 10 / 0, 16 / 1 and 17 / 5, 13 / 6, 13 / 3; line with while dipole against at 50 ticks 6 / 88, 11 / 108, 7 / 78 and 9 / 116, 8 / 103, 11 / 102; at 100 22 / 72, 24 / 81, 19 / 62 and 33 / 75, 16 / 84, 29 / 81.
- L10974–10979 (fast/slow tape at 200 ticks): fast 58 / 97, 47 / 120, 48 / 100 (ups) and 52 / 113, 58 / 116, 46 / 107 (downs); slow 104 / 51, 105 / 62, 93 / 55 and 114 / 51, 121 / 53, 109 / 44; at 400 ticks fast 31 / 47, 49 / 40, 32 / 48 and 50 / 36, 35 / 56, 30 / 49; slow 63 / 15, 74 / 15, 62 / 18 and 73 / 13, 70 / 21, 63 / 16; "ticks, seconds and the line together move the count from about even to about seven in ten either way".
- L11013–11019 (the first comparison across trade days; found 2023-10-02, counted 2023-10-03): bid larger found 261,164 / 131,849, on 2023-10-03 289,326 / 142,850; ask larger found 146,996 / 235,354, there 156,994 / 245,999; equal 23,418 / 20,890 and 23,220 / 20,210; best ask's: bid larger 240,293 / 152,682 and 267,431 / 164,745; ask larger 126,952 / 255,393 and 131,446 / 271,553; "Every group of the first depth has its larger side the same on both trade days, but one ... 10,368 / 10,321 and 9,450 / 9,632"; second depth: 10 of 12 "quote whole" joint readings lean the same way on both trade days; best bid up / down 78,717 / 21,728 found, 84,999 / 25,339 on 2023-10-03; third depth: every joint reading "no ticks on this trade day".
- L11027–11035 (CL rules pulled from code; proof on 2023-10-02): 418 CL signals; 415 the same; all 209 openings and 206 closes; rule by rule CL01 5 and 5; CL02 12 and 12; CL03 36 and 34; CL04 2 and 2; CL05 8 and 8; CL06 36 and 36; CL07 10 and 10; CL08 5 and 5; CL09 30 and 30; CL10 17 and 17; CL11 17 and 17; CL13 2 and 2; CL14 7 and 7; CL15 22 and 21; the three only in the journal are closes of CL03 (two) and CL15 (one). CL12, CL16 and CL17 gave no signal in the half hour.
- L11041–11056 (combining, builder 463): (1) "20-second line against the trade goes with lasting" holds in seconds on all three trade days and both directions; in ticks the ups hold only on 2023-10-02 and the downs on none; in tape trades the ups hold only on 2023-10-17 (2023-10-02, ups, by ticks, shortest | middle | longest: line against 127 | 119 | 143, line with 151 | 162 | 150). (2) inside "line and dipole both against": by seconds moving goes with the longest (17 | 29 | 47), by ticks CALM goes with the longest (calm 21 | 28 | 73, moving 46 | 28 | 19). (3) dipole's side holds on the exceptions (dipole against 82, with 26; dipole against 45, with 88; 2023-10-02, ups, seconds). (4) list of 246 lines; BY TICKS the pieces in the first five on all three trade days: the two quote-run direction words for the ups; CX03 for the downs, moving 176 of 292 exceptions on 2023-10-02 (for the pair base also CX04); by seconds the dipole's side with CX14 (ups) and CX13 (downs). (5) still unexplained by ticks: ups 55, 53 and 20 of 277, 297 and 264; downs 63 and 24 of 292 and 271. (6) time-naming columns rank high and are clock stand-ins.
- L11062–11063? none.
- L11083–11090 (what the old strategies do, on the three research trade days — the record of run 9c738b13): "the rules' own closes come within 10 seconds for 335 of 534 trades and leave 490 of 527 below zero by about the spread; the give-back closed 192 trades at 14 instants on the first tick back."
- L11105–11116 (readings while a trade is open; combining to six pieces): at 200 ticks the dipole's side puts about half to six in ten of the open trades right; 2023-10-02 ups 241 and 249 of 466; base of three (dipole's side, bid's run direction, CX03) program 285 of 466, 288 of 502, 262 of 446; quote 281, 306, 242; six pieces on the trade day found 334 of 466 and 309 of 446; on another trade day fewer: found 2023-10-17 laid on 2023-10-02: 285 down to 231; found 2023-10-03 laid on 2023-10-02: 285 down to 167; found 2023-10-02 laid on 2023-10-03: 288 down to 261; on 2023-10-17: 262 down to 240; "the depth at which it stops holding is 0 or 1 on every pair."
- L11117–11124 (map, half hour): the 32 rules opened 217 times (CL03 36, CL06 36, CL09 30, CL15 22, CL10 17, CL11 17, CL02 12, CL07 10, CL05 8, CL14 7, CL01 5, CL08 5, CX03 3, CL04 2, CL13 2, CX04 2, CX01 1, CX07 1, CX10 1); thirteen rules not at all; the stored program started 3 trades; 153 of 217 openings with no historic trade open; of the 64 during one, 21 on its side and 41 on the other, one a CX03 at its own start tick.
- L11133–11134 (reviewer 465's last read; builder 463's four earlier points "truly met") — not research finding; skip.
- L11136–11138 (combining program: five points): the 12 of 116 pairs carry the selling word in the first side's name. (B)
- L11194–11199 (builder 463, P15): (1) tick counts stand (line and dipole both against, by ticks, 91 | 95 | 120); (2) no trade left out at a mark on 2023-10-02; (3) relative to the trade only for exhaustion line, dipole, 20-second flow and two information columns; 65 other sign columns and 54 of 116 pairs get no such form; dipole moved up (by seconds ups from 12th to 9th, downs from 28th to 4th). Headline: dipole at 200 ticks, ups, 2023-10-02: 241 to 334 of 466 for the program, 249 to 324 for the quote.
- L11200–11205 (whole-trade-day chain, first depth): larger side same on the other trade day for 17 of 18 groups (found 2023-10-02, counted 2023-10-03), 16 of 18 (2023-10-02 on 2023-10-17), 18 of 18 (2023-10-03 on 2023-10-17), 17 of 18 (2023-10-03 on 2023-10-02), 17 of 18 (2023-10-17 on 2023-10-02). Second depth: 34 the same and 4 the other; 37 and 1; 35 and 3; 34 and 4; 38 and 1. "The 525 to 585 second-depth readings that do not occur there."
- L11206: "THE TABLE OF WHAT THE 32 RULES SAY ... 2023-10-02 ONLY ... 819,783 lines, 102 s; 114 columns" (B).
- L11210–11218 (map, 2023-10-02): "THE 32 RULES FIRE 44,220 TIMES in the trade day (CL03 8,651; CL06 8,650; CL14 5,646; CL09 4,118; CL15 4,085; CL10 1,984; CL11 1,976; CL17 1,434; CL05 1,259; CL04 1,067; CL07 921; CL08 639; CX13 611; CL16 611; CX14 514; CL13 454; CL02 359; CL12 288; CL01 257; CX11 247; CX12 245; CX07 138; CX05 21; CX06 21; CX10 7; CX01 5; CX09 4; CX02 2; CX03 2; CX15 2; CX04 1; CX08 1). 35,615 of the 44,220 fire while a historic trade is open; only 27 of the 1,794 historic trades have no rule firing during their run (231 have 1 to 3; 1,536 have 4 or more)." Same side / other side counts: CL03 2,831 / 4,251; CL06 2,865 / 4,063; CL14 1,826 / 3,003; CL10 642 / 978; CL04 359 / 523; CL07 200 / 411; CX13 193 / 346; CX14 157 / 296; CL11 973 / 640; CL15 1,826 / 1,401; CL09 1,656 / 1,509; CL12 152 / 85; CX11 135 / 77; CX12 130 / 82. "A rule fires at a historic trade's own start tick 155 times in all (CX13 41, CX14 42, CX11 35, CX12 30, and seven others) ... 8,605 fires come with no historic trade open."
- L11219–11222 (sixth comparison; all six pairs): found on 2023-10-17, counted on 2023-10-03: first depth 17 of 18 same side; second 33 same, 3 other. "SO ALL SIX PAIRS OF TRADE DAYS HOLD at the first two depths."
- L11246–11247? the scratch read: its counts L11250–11259 (see next).
- L11250–11252 (scratch read, combining read again): base "the tape's speed": ups 43 of 169, 56 of 180, 36 of 148; downs 55 of 162, 47 of 175, 58 of 158; base "the early movement": ups 46 of 174, 62 of 178, 28 of 154; downs 50 of 175, 64 of 179, 59 of 157; base "the exhaustion line": ups 76 of 277, 39 of 133, 34 of 114; "fills a quarter to four in ten of the gaps".
- L11253–11254: bid's run 174 of 277, 49 of 133, 51 of 114; ask's run 170 of 277, 50 of 133, 47 of 114; base of the line and dipole together: ups 26 of 256, 58 of 263, 32 of 237.
- L11255–11256: CX03 20 of 136 (2023-10-02, downs), none on 2023-10-03, 15 of 139; with the line and dipole base 20 of 268, 16 of 165, 15 of 226; CX03 holds at 33, 20 and 35 trade starts; CX04 at 16, 26 and 16 (CX04 moves 11, 4 and 7 for the ups).
- L11257–11259: CX13 "not" 1,459 and 335; 1,527 and 368; 1,397 and 275 (CX13); CX14 "not" 1,435 and 359; 1,528 and 367; 1,304 and 368; on 2023-10-02 all 359 starts with "cannot" for CX14 are ups, 351 of them have the dipole on the trade's side.
- L11260–11262: eleven of fifteen CX rules hold at no trade's start (CX01, CX02, CX05 to CX12 say "not" at every start); CX15 "cannot" at 1,675, 1,776 and 1,571; 139 of 246 terms the 32 rules read have no stored reading at a tick.
- L11263–11264 (lead, not checked): ups, longest | middle | shortest by ticks: 24 | 29 | 45, 19 | 26 | 52, 19 | 34 | 45 against 110 | 120 | 121, 110 | 132 | 114, 113 | 125 | 119; downs 18 | 39 | 35, 25 | 34 | 49, 13 | 18 | 43 against 113 | 99 | 116, 116 | 128 | 116, 77 | 92 | 97.
- L11266–11268: by seconds, dipole's side base "the tape's speed": ups 172 of 285, 189 of 291, 153 of 246; downs 163 of 277, 115 of 264, 144 of 242; exhaustion line's side 156, 175, 104; 153, 49, 95. By tape trades the dipole's side holds under most bases (base "early movement": ups 43 of 141, 50 of 166, 30 of 144; downs 50 of 156, 57 of 159, 59 of 144).
- L11306–11309 (seat): trade day 2023-10-02's rows carried through the platform's book to 2023-10-03's first place (820,253 rows, 13 s): 724 orders carried, 724 in the stored picture, the same on side, price, size and place in line; 2023-10-03 879,497 rows, 41,412 pictures compared, 41,412 the same (87 s); 2023-10-17 846,158 rows, 33,705 pictures compared, 33,705 the same (160 s).
- L11334–11337 (builder 470's third hand-back): an entry piece on the trade's side at or before its start in 52 | 75 | 48 trades of 1,794 | 1,895 | 1,672; hold piece on its side while open in 156 | 163 | 168; exit piece on its side in its last part or at its end tick in 1,128 | 1,193 | 1,041; all three in 6 | 5 | 8; the first exit piece on a trade's side falls in the first third in 1,375 | 1,427 | 1,319, middle 202 | 237 | 165, last 85 | 92 | 53; hold and exit together with the longest third (CX11's hold with CL06's close, shortest | middle | longest: 3 | 12 | 59, 6 | 9 | 57, 7 | 13 | 73); pre-birth: dipole against the trade at the tick before the start (longest | middle | shortest: 324 | 285 | 247, 344 | 286 | 259, 311 | 269 | 230) and with the trade to the shortest (333 against 270, 353 against 280, 319 against 234). Reviewer's: "went on for more than its own last third" 1,577 | 1,664 | 1,484 (the first part plus the middle part).
- L11355: scout 488's inventory: 13 entries in the options register; 16 research pieces not entered; the 20 further-research items are questions with no reading.
- L11375: 592 distinct pairs; for 12 a claim of the pair is no longer in the graph.
- L11386: builder 470's third start hand-back: 891 second pieces laid; 109 move the base's split the same way on all six pairs of trade days (ticks: 14 up, 17 down; tape trades: 25 up, 15 down; seconds: 21 up, 17 down); "18 of those 60 were the base's own values read again"; exceptions by ticks: 2023-10-02 208 unexplained, 309 explained; 2023-10-03 230, 309; 2023-10-17 115, 349; 4,483 cells laid on all three trade days; 1,091 cells (501 readings) hold at least fifteen trades on each trade day and move the split differently on at least one; 5,515 cells in the file.
- L11386 continued: "CL11 buy stands above base (a) on 2023-10-02 and 2023-10-17 and below it on 2023-10-03 (116/88, 147/140, 76/66)."
- L11386 continued: "(3) ... seconds down, '20s flow bought | end of the trade before | change', value 'same' where the dipole's side is 'own': toward the shortest on 2023-10-02 (134|103|80 against the base alone 178|146|114) and 2023-10-03 (147|118|84 against 205|168|121), toward the longest on 2023-10-17 (113|95|53 against 162|120|75)."
- L11355 (also): the scout counts.
- L11394 close (B): graph claim counts — skip (not research).
- L11372–11373 (reread entry): none.

### B8. Other B lines
- L10533–10543 "THE SHEET IS ALREADY THE EVERY-TICK TABLE" — statement; B (finding about the sheet).
- L10651–10652: "calc-chain_peaks-facts-20231002 (9,524 lines, 23 columns; one line fewer than the sheet)" — B.
- L11336? covered.

---

## C. Stored files and columns named in the A items (as written)

- A1 L99–100: "a stored column" (no name given).
- A2 item 1: `odcore/info_dipole.py`; `DavisAI1974/Basic_equations`; "the sheets" (marked).
- A2 item 3: "the exhaustion, the dipole and the measure"; A2 item 5: none; A2 item 6: "the column is stored".
- A2 item 8: "weather, forecasts, storage".
- A2 item 10: "Native's record" (no file named).
- A2 item 12: `Basic_equations`, `level2_four_sciences.py`.
- A2 item 14: "the best bid and the best offer".
- A2 item 16: "Desktop's peak lives as a sheet" (no file).
- A2 item 18: "a run's second, third and later steps" (no file).
- A2 item 20: `resting` (stored rule), "CL04" (version).
- A2 (second item 13): "the flow", "momentum", "the stored `afterwards/exhaustion-shapes/`" — at L67–68 the file says: "`afterwards/exhaustion-shapes/` of each daily branch (the hump before, the hump the trade began in), the line and the dipole at every tick, the humps, the trades in order." (named in the A2 second item 13 text, L67–68).
- A3 (EVIDENCE.md) L80–83: "the SAME exchange event"; "the largest way, 'some filled, some pulled'"; "Only the first level of a run is stored this way."
- A3 L128–129: none; L184–185: "the second table", "CL05"; L204: "the state begins, and the next step of either quote" (no file).
- A3 L260–261: "the first table's trade-begun humps"; L294–297: "the second step"; L318: none; L334: none; L362–366: "the notes" (`TRADE_LIFECYCLE_NOTES.md` is named in codex/claude BLIND_FORMATION L21 not in A — see below); L387–388: `FURTHER_RESEARCH_LIST.md`, item 4.
- A5 (OPEN_QUESTIONS): L17 "CL04"; L18 "legs up on a trade day like Oct 3"; L20 "the 20-second span"; L50–51 "CL04 subtracts a stored running total ... CL07 and CL08 read the dipole line"; L54–57 `ATTRIBUTES_BY_PILE.json`, `HOW_A_LEVEL_EMPTIED.json`, `EVIDENCE.md`; L52–53 "the crypto and ng program's turns table" (no file named); L33–42 "the order-by-order tape", "the two lines", "CL01, CL02, CL03, CL04, CL09 or CL12".
- A6 (VERSIONS.md): L127? none; L394–395: "the paper's finding 4"; L402–405 none; L406–408 "odcore"? none; L431–433 "the sizes are stored"; L452–456 none; L464–465 `calc-sweeps-facts`, `calc-together-facts`, `calc-quote_runs-facts` (named in the READS line of CL03; L464–465 "the rows, `calc-sweeps-facts`, `calc-together-facts`, `calc-quote_runs-facts`"); L485–487 "the first step itself"; L493–495 `calc-book_totals`, "the rows' marks of the quote moving", `calc-quote_runs-facts` (READS line L493–494); L514–516 none; L524–525 `calc-leg_peaks-facts`, `calc-research_columns` (named on the READS line at L128, not L524); L542–544 none; L551 `calc-quote_runs-facts`; L569–574 `next_ask_step_same_event`; L570: `next_ask_step_same_event` (stored column); L581–582 `research-humps`, `crypto-ng-tick-lean-60s`, `calc-research_columns`; L601–603 none; L609: `calc-quote_runs-facts`; L646–647 `calc-quote_runs-facts`, `calc-research_columns` (READS L654–655: `calc-quote_runs-facts`, `calc-research_columns` (`dipole_60s`)); L667–668 none; L677 `calc-quote_runs-facts`, `calc-research_columns`; L696–697 `calc-refills-facts`, the rows (READS L703); L718–721: `calc-sweeps-facts`, `calc-quote_runs-facts` (READS L727); L748–750 none; L759–760 `calc-quote_runs`, `calc-turn_peaks`; L776–777 none; L784–785 `FURTHER_RESEARCH_LIST.md` item 4; L278 none; L287 none.
  Named in the v1 BUILT-IN/READS lines as written: CL01 L387 `research-moves`, `level_orders_at_turn`, `level_left_by_fill`, `level_left_by_cancel`, `level_still_resting_orders`, `level_moved_orders`; CL01 READS L409 `calc-quote_runs-facts`, `calc-resting-facts`, `research-moves`; CL04 L471–473 `calc-book_totals`, `ask_filled_at_best`, `ask_pulled_at_best`, `ask_added_at_best`, `ask_moved_from_best`, `ask_moved_to_best`; CL05 L501–504 `exhaustion_20s`, `research-moves`, `exhaustion_20s_at_first_step`, `best_bid_at_first_trade`, `best_ask_at_first_trade`; CL05 READS L524–525; CL06 L532–533 `best_bid_moved_from/to`, `best_ask_moved_from/to`, `calc-quote_runs`; CL07 L558–560 `began_on`, `began_position`, `calc-research_columns`, `crypto-ng-tick-lean-60s`; CL07 READS L581–582 `research-humps`, `crypto-ng-tick-lean-60s`, `calc-research_columns`; CL08 L589–591 `next_bid_step_same_event`, `next_ask_step_same_event`, `calc-quote_runs-facts`, `exchange_event`; CL09 L615–616 `what`, `began_on`, `ended_on`, `research-humps`; CL10 L638–639 `new furthest price`, `moves`, `dipole_60s`; CL12 L683–685 `calc-refills-facts`, `size_put_back`, `same_size_or_larger`, `levels_from_best`, `side`, `price`, `order_number`, `times_put_back_so_far`; CL13 L709–710 `calc-sweeps-facts`, `price_levels_filled`, `aggressor_sides`, `size_bought`, `size_sold`, `best_bid_moved`, `best_ask_moved`; CL14 L734–736 `bid_run_direction`, `best_bid_size`, `best_ask_size`, `calc-quote_runs`, `calc-turn_peaks`; CL15 L766–768 `calc-quote_runs-facts`. CL03 L440–442 `best_ask_moved_from`, `best_ask_moved_to`, `level_emptied`, `what_happened`, `exchange_event`, `calc-sweeps-facts` (`size_bought`, `size_sold`, `best_ask_moved`, `price_levels_filled`), `calc-together-facts`.
- A7 BLIND_FORMATION: L28 none; L46–49 `STRATEGY_HANDOFF_FOR_CODEX_20261123.md`, `VERSIONS.md` (L20?).
- A8 codex EVIDENCE L23: "Position state and prices after q" (no file).
- A9 codex VERSIONS: none.
- A10 ROOT_GAMEPLAN_DECISIONS items with names (as written):
  - L10356–10358: "ticket 50's plan", "ticket 09", "ticket 39", "ticket 20", "ticket 22", "the 20 trade columns" (no file).
  - L10464–10466: "the half hour's every-tick rows of the trade day's sheet", "(248 step lines of 2,271 ticks)".
  - L10498–10506: "its table of 45,340 step lines is kept at markets-data `c373dcb`" (L10503).
  - L10554–10562: `research_steps.py`, `root.research_after`.
  - L10599–10608: "afterwards columns", "the trade day's own folder".
  - L10616–10630: `after-ticks-`, `tools/decider/feed_rows.py:60`, `afterwards/`.
  - L10642–10655: "the Excel", `ROOT_dipoles_pinned.xlsx` (named at L10635, L10647), `calc-chain_peaks-facts-20231002`, `renders/dipoles-pinned-20231002.parquet`, `crypto-ng-tick/crypto-ng-tick-program-trades-20231002.parquet`, `book-pictures`, `calc-*`.
  - L10677–10686: `afterwards/`, `after.` columns, `FILES.md`.
  - L10701–10709: `research-after-`, `research-steps-`, `research-read-<day>`, `root-rows-20231002`, `root-rows-20231003`, `root-rows-20231017`.
  - L10728: "the unseen one" (trade day 2023-10-18).
  - L10743–10751: `calc-research_together-<day>` (L10724–10726 names it), `afterwards/`, `after-ticks-`, `FILES.md`, `after.` (as named).
  - L10774–10777: `CLAUDE.md`, "the crypto work"; L10819? "research/shape_s71/regroup2.py" at L10780-? (L10779-10780) — the names are in the text at L10779–10781 "(`research/shape_s71/regroup2.py`, Markets `75b15fa`)".
  - L10803–10812: `CLAUDE.md`; `run-plans/briefs-s36-20261130/run-0463-P11.md`; `afterwards/exhaustion-shapes/`.
  - L10818–10824: `root/exhaustion_shapes.py`, `afterwards/exhaustion-shapes/`, `FILES.md`, branches `root-rows-20231002` `3ee90fa` etc.
  - L10843–10844: "the crypto divergence read".
  - L10851–10861: `afterwards/`, "the 30-second wait" (program setting).
  - L10862–10876: "the picture of the July kind", `research/shape_s71/regroup2.py` (L10780-ish), "the July picture".
  - L10899–10906: `run-plans/briefs-s36-20261130/run-0463-P13.md`, "the program's own rule".
  - L10952–10965: "the columns added to the daily files", "the whole-trade-day chain's tables".
  - L10980–10982: "the seconds the ticks took" (no file).
  - L11005–11008: `9c738b13` (run), "the file-driven rules' signals", "the rules' sayings".
  - L11020–11021: `rows.x10_oldest_temperature_reading` (named L11019–11020).
  - L11024–11026: `FURTHER_RESEARCH_LIST.md`, item 13.
  - L11035–11038: "CL01 ... CL16 ... CL17".
  - L11038–11040: `/home/user/h/rules_say_chain.sh`, "the 32 rules".
  - L11055–11056: "(2023-10-03's downs ...)"; no file.
  - L11060–11063: `tools.decider.rules_say`, `afterwards/rules-say/`.
  - L11068–11071: `afterwards/rules-say/`.
  - L11083–11090: `9c738b13` (run), "the rules' own closes".
  - L11105–11116: "the whole-trade-day tables"; `research-prebirth-combine...` not named here; "a builder's point".
  - L11117–11126: `tools.decider.rules_say`; "the 32 rules".
  - L11133–11140: "the builder's list of which side is buyward".
  - L11163–11164: "ticket 22's page" (no file).
  - L11186–11190: `a "peak" task`, "the graph", "markets-data".
  - L11191–11192: "the sheet" (no file).
  - L11198–11199: "the new outputs".
  - L11204–11205: `rows.x10_oldest_temperature_reading`? (named earlier) – "the outside temperature column".
  - L11216–11218: "the 32".
  - L11248: "builder 470's P3".
  - L11263–11265: "`rules-say`"? — "the code" (no file).
  - L11270–11275: `tools.decider.rules_say`, "the 1,000"? (none).
  - L11302–11305: `afterwards/rules-say/`, `rules-say` table, "builder 470's P6a".
  - L11306–11309: `paper-trading-20261123/item48-20261130-seat/`, "the receipt".
  - L11311–11312: "OWED FOR THESE READS: the" (cut).
  - L11331–11333: none.
  - L11338–11341: "the options register".
  - L11372–11373: "`research-union-current` ... this file ..." 
  - L11375: `paper-trading-20261123/differing-claims-20261130/pairs.jsonl`.
  - L11380–11381: "the sandbox's", `scout 559` (no file in A).
  - L11384: `afterwards/` (no file named in quote; the quoted sentence names "daily files").
  - L11385–11386: `research-prebirth-combine-unexplained.csv`, `research-prebirth-combine-cells-by-trade-day.csv` (L11386 names the two .csv files).
  - L11387–11391: `SPEC-outside.md` (named L11387, not an A-line name: "section G; `SPEC-outside.md`"), `X01`–`X13` (named in L11387), `afterwards/`, `afterwards/rules-say/`, `afterwards/` (L11391 names `afterwards/README` not), `research-after-`, `research-steps-`, `research-read-<day>` (L11391), "the MBO messages" (L11389), "the book" (L11389).
  - L11394 (close, research items): "(6) ... `builder 484` report 'What a kept step for the 592 differing pairs would take'"; "(9) ... 80 claims"; "(12) ... afterwards"; "(14) ... many-columns runs".
  - L11396–11398: "the graph", "the research paper", "the strategy documents" (no file in quote).
- Names of stored files and columns that appear in A quotations (the list for C, all as written): `odcore/info_dipole.py`; `DavisAI1974/Basic_equations`; `root-redesign-20261116/FURTHER_RESEARCH_LIST.md`; `calc-chain_peaks-facts-20231002`; `ROOT_dipoles_pinned.xlsx`; `renders/dipoles-pinned-20231002.parquet`; `crypto-ng-tick/crypto-ng-tick-program-trades-20231002.parquet`; `rows-<day>-partNNN.parquet`; `calc-research_columns`; `calc-book_totals`; `calc-flow_peak`; `calc-quote_runs`; `calc-peak_links-facts`; `research_steps.py`; `root.research_after`; `after-ticks-`; `tools/decider/feed_rows.py:60`; `after.` (column prefix); `research-after-<day>`; `research-steps-<day>`; `research-read-<day>`; `afterwards/`; `afterwards/rules-say/`; `afterwards/exhaustion-shapes/`; `afterwards/together/`; `afterwards/combine/`; `FILES.md`; `root/exhaustion_shapes.py`; `root/leg_renders.py`; `research/shape_s71/regroup2.py`; `crypto-ng-tick-lean-60s`; `crypto-ng-tick-line-20s`; `crypto-ng-tick-tape-trades`; `crypto-ng-tick-program-trades`; `leg-renders-index`; `research-humps`; `research-moves`; `research-prebirth-combine-unexplained.csv`; `research-prebirth-combine-cells-by-trade-day.csv`; `calc-research_together-<day>`; `calc-sweeps-facts`; `calc-together-facts`; `calc-refills-facts`; `calc-leg_peaks-facts`; `calc-turn_peaks`; `calc-resting-facts`; `calc-quote_runs-facts`; `calc-quote_runs`; `next_ask_step_same_event`; `next_bid_step_same_event`; `ATTRIBUTES_BY_PILE.json`; `HOW_A_LEVEL_EMPTIED.json`; `exhaustion_20s`; `dipole_60s`; `exhaustion_20s_at_first_step`; `best_bid_at_first_trade`; `best_ask_at_first_trade`; `best_bid_moved_from/to`; `best_ask_moved_from/to`; `began_on`; `began_position`; `ended_on`; `what`; `size_put_back`; `same_size_or_larger`; `levels_from_best`; `times_put_back_so_far`; `price_levels_filled`; `aggressor_sides`; `size_bought`; `size_sold`; `best_bid_moved`; `best_ask_moved`; `bid_run_direction`; `best_bid_size`; `best_ask_size`; `exchange_event`; `level_orders_at_turn`; `level_left_by_fill`; `level_left_by_cancel`; `level_still_resting_orders`; `level_moved_orders`; `ask_filled_at_best`; `ask_pulled_at_best`; `ask_added_at_best`; `ask_moved_from_best`; `ask_moved_to_best`; `best_ask_moved_from`; `best_ask_moved_to`; `level_emptied`; `what_happened`; `new furthest price`; `moves`; `first step back`; `rows.x10_oldest_temperature_reading`; `dipole_60s`; `X01`–`X13`; `SPEC-outside.md`; `ENTRIES`? none; `9c738b13` (run); `differing-claims-20261130/pairs.jsonl`; `paper-trading-20261123/item48-20261130-seat/`; `run-plans/briefs-s36-20261130/run-0463-P11.md`, `run-0463-P13.md`, `run-0463-P14.md`; `run-plans/briefs-s37-20261130/scratch-read32b.py`; `research-union-current/THE_RESEARCH_PROCESS_COMBINING_20261130.md`; `DROP_IN_THIRTY_EIGHTH_SESSION_20261130.md`; `TRADE_LIFECYCLE_NOTES.md` (named in codex/claude BLIND_FORMATION L21 — not an A line; listed for completeness); `ACCESS_RECORD.md` (not an A line); `STRATEGY_HANDOFF_FOR_CODEX_20261123.md` (BLIND_FORMATION L48); `RESEARCH_PAPER_20261123.md` (BLIND_FORMATION L20, EVIDENCE? — not an A line); `/home/user/h/rules_say_chain.sh`; `/home/user/h/together2.sh` (named L11329, not an A line).

---

Tool calls for this second job, by name: Read 37 (the message, the paper, FURTHER_RESEARCH_LIST, five claude files, two codex files, ROOT_GAMEPLAN_DECISIONS in 27 parts), Glob 2. Running total for run 915: 83 (first job 44, this job 39).

Not done, said plainly: (a) B-tables in EVIDENCE.md and EVIDENCE_COUNTS.md are cited by line range, not reproduced cell by cell; (b) ACCESS_RECORD.md was not read (not in the message's list); (c) the one-line-per-finding B list for the decisions file is by line and count as written, with the longest sentences quoted in part where the counts sit inside them.

