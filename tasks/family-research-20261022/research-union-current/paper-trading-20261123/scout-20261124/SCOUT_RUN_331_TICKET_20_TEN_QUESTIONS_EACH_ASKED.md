# Scout run 331 (Haiku): ticket 20, ten questions each answered from the graph's text for that question

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 331 (Haiku): ticket 20, ten questions each answered from the graph's text for that question

1. **Q2, are the paper runs of 2026-11-24 scored?** No. The text says they are not scored.
   Rests on: line 40, c:cab8f4addb11, "tonight's runs are not scored"; line 42, c:a845336bb46f, "the runs of the night are not scored"; line 98, c:4996ba57220f, "status recorded: not scored"; line 118, c:7df4c5929710, "it is NOT SCORED"; line 147 (open, not answered), c:2d444d137ad2, "Greg asked whether the agents are scoring these runs like the plan says."

2. **Q4, which figure does the keep-if-better loop steer by?** Not chosen in the text. The figure was never set.
   Rests on: line 136, c:68b14c4d078d, "the figure each keep-if-better loop goes by (stage 3)" (open with Greg); line 139, c:3d6ed9d5da9a, "the figure the loop keeps or reverts by, which is Greg's to choose and was never chosen"; line 109, c:6dadb88cb787, "The control file's figure is not chosen (direction null), so a loop only records."; line 64, c:195e2ad36bd1, "With no figure chosen the harness records and neither keeps nor reverts". Line 145, c:54444b6da993, covers the agent token budget figure, a different item.

3. **Q6, what must a checkout hold before a trial or check is run?** The whole history, not a shallow copy. The text states this only for a trial; no separate rule for a check appears.
   Rests on: line 50, c:f779dd4908c8, "A trial must be run in a checkout with the whole history."; line 83, c:3ffeaf6c760e, "A trial must run in a checkout with the repository's whole history, since a shallow copy names every rule's commit wrongly."

4. **Q9, where are the keys named, and is he asked for one?** Named in `paper-trading-20261123/KEYS_WHERE_THEY_ARE.md`. The text gives two positions on whether he is asked, and they are not reconciled.
   Rests on: line 43, c:a781fcb4de69, "A key table is added to paper-trading-20261123/KEYS_WHERE_THEY_ARE.md"; line 88, c:4fe669f664dc, "The keys are written as names and places only in paper-trading-20261123/KEYS_WHERE_THEY_ARE.md."; line 107, c:c422120a8a22 (flagged as a tastytrade platform item), "The three sandbox keys are TASTY_SANDBOX_CLIENT_ID, TASTY_SANDBOX_CLIENT_SECRET and TASTY_SANDBOX_REFRESH_TOKEN."; line 97, c:557df45b2966, the two Pushover values are "already in GitHub Actions". On being asked: line 41, c:f98d5cb5773c, "keys are never asked of him"; line 66, c:ae10765149cc, "Greg is not to be asked for a key."; line 94, c:0d9270df1944, "The text does not say that Greg is not asked for a key." The first two are rules; the third says the text is silent.

5. **Q10, when may the phone page be deployed?** The text gives a rule against deploying during a run, a rule that deploys are by hand, and a Greg go from 2026-11-24. Line 96 says the no-deploy-during-a-run rule is not in the text, which contradicts lines 56 and 59. Both are reported.
   Rests on: line 56, c:931e6c72c604, "The page is not to be deployed during a run."; line 59, c:22762fb637ed, "Never deploy the phone page during a run"; line 57, c:7f7acdd7db4f, "A change to the page is deployed by hand."; line 112, c:da3c38b24124, "Automatic deploys on the phone page are OFF"; line 96, c:4885b9a043c9, "The text does not include the rule never to deploy the phone page during a run"; line 40, c:ce0456c71df4, "Greg gave the go to deploy the page and to make a run to see it."; line 43, c:ff92736a1216, "to start when the two runs in flight have ended and the page is redeployed"; line 132, c:1bd6c4e49439, "Later, on Greg's word: the live page and the phone notice."

6. **Q11, who answers at the tick?** Two different statements. One says the matter is left to Greg; the other records an answer already given to Greg.
   Rests on: line 81, c:047406ecc091, "Who answers at the tick is left for Greg to say."; line 56, c:5d325d03d1ad, "The answer given to Greg was no on both questions: the 32 written rules decide at the tick."; line 55, c:2752b6aa6bbe, "The plan has the written rules decide at the tick, and agents change the rules between runs (stage 7f)."; line 84, c:d303956044c6, "it is Greg's to decide whether Frankie decides at the tick"; line 85, c:da53cd2389d9, "Whether Frankie decides at the tick (stage 8d) is still Greg's to say before it is built."; line 54, c:4885b9a043c9, "nor who decides at the tick" (stated as not in the text).

7. **Q12, which one file does a trial of the decider loop change?** Two claims name different files, and they are not reconciled.
   Rests on: line 90, c:710ebbda91e4, "The loop's one changeable file is the decider program, starting from 'take every signal'"; line 123, c:01528b9b89ad, "The control file's one changeable file is paper_platform/execution_plans/loop-trial.json."; line 124, c:c7de4a34545c, "One file may be changed by a trial, loop-trial.json, which does not exist yet."; line 122, c:5910a707f076, "The proposer takes one change back to loop-trial.json."

8. **Q13, how were the two lines of agent run 47 settled?** Not settled in the text. Greg gave no pick, and both lines were kept in the file.
   Rests on: line 99, c:ef6c0617d61c, "Greg gave no pick between the two lines of run 47."; line 44, c:dd296d7a795d (marked as a reading), "Both lines of run 47 stay in the file."; line 116, c:9a49015511ca, "The file agent-runs.jsonl has two lines that both say run 47."; line 117, c:4e65a48baad8, "One of the two run 47 lines is a correcting line of the last session."

9. **Q14, what is the next piece of work?** The text names several items and does not single one out. Handoff AA's order of work is cited but its content is not in the text.
   Rests on: line 110, c:95dde1fc1571, "The order of work is in handoff AA, under the heading What the next session does first."; line 44, c:cdb93e78e0db, "Greg's go for the agents' work is a go to build it."; line 134 (marked as a reading), c:bbda1c008b98, "the next session builds and starts the agents' part in the platform as the plan has it"; line 133, c:cd69de3e3e2f, "The builder's work includes the manual."; line 51, c:f37633e1cf9f, "The next run covers 6:30 pm to 7:00 pm Eastern of trade day 2023-10-02"; line 137, c:5742320ceba8, "Greg asked for the next 30 minutes as run 2."

10. **Q16, what goes wrong in a shallow checkout?** A shallow copy names every rule's commit wrongly. Some commits are missing from the shallow copies, and one count of source lines named the oldest commit.
    Rests on: line 50, c:3ffeaf6c760e, "since a shallow copy names every rule's commit wrongly"; line 102, c:dd038c7d82da, "Some commits are missing from the session's shallow copies."; line 144, c:2721c739f4a6, "In the session's shallow copies, 62 of the 67 Source lines added named the oldest commit the copy holds."; line 53, c:3f9d5efaeef4, "No graph command that names a file's commit is run from a shallow copy." Line 138, c:c61679902699, marked "(a later claim says otherwise: c:e86aed070bbd)", describes a checkout "without file contents" and is reported as marked.

Tool calls: 10, all Read (the ten named files, one call each). No other calls.
