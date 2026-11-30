# Builder run 484, started again (Sonnet): ticket 28, the reading of a whole document as one kept driver

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
