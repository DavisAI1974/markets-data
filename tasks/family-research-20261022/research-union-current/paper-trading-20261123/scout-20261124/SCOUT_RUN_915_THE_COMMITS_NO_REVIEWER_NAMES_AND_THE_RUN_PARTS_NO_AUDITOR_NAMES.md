# Scout run 915 (Haiku): the commits no reviewer's report names, the run parts no auditor's report names

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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

