# Reviewer run 408 (Opus): ticket 49, the one read of the deletion in Markets

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 408 (Opus): ticket 49, the one read of the deletion in Markets

**1. Is the figure gone from Markets.** The brief's grep at 5d0d444 finds 4 text files that are not the cut-off: PREVOL_FINDINGS_S86.md:34 (a table cell), test_adaptive_locality_coupling.py:39 (two copies, a coefficient), compare_trading_episode_375_391.py:71 (a time offset), and test_decider_v2.py:166/172/195/335 (flow values). tests/odcore/test_info_dipole_no_cutoff.py:13-19 names the constant and `strong_div` but does not write the figure. Whether those names go too is Greg's call. The grep also matches about 75 binary files (artifacts/recovered-c-drive/...tar.gz.part*, renders/.../NG_20250912_fri.png), which I did not read.

**2. divergence().** info_dipole.py:156 now reads `if opposing and exhausting`. `reversal_conviction` (:164) never used the removed tier, so it is unchanged. The only value that changes is the `expect` label.
- level_hit_dataset.py:138 copies it and :276 writes it into the dataset row.
- release_book_signal.py:172 stores it in BookRead, :284 writes it to JSON and :383 prints it. The scalar (:169-170) uses only exhausting and reversal_conviction, so it is unchanged.
- release_signal_history.py:135 does not read expect. :153 writes it into the read dict, and hit and direction come from imb_level.
- Nothing in Markets computes on `expect`. Only stored and printed labels change.
- odcore/fingerprint.py does not import divergence, and nothing reads the removed name.
- **Not named by the builder:** root/info_measure.py:69 pins `OPERATOR_BLOB` to the old blob of info_dipole.py (the `index 6a62f4d..` line of c5f8db8). run() at :135-136 now refuses to run. root/DECLARED_CONSTANTS.md:348 describes the same pin.

**3. decider_v1.** All of condition 4 is gone. Nothing else of the logic changed, and `WITH_THE_MOVE` (:18) is now unused, which does no harm. The deleted test_the_divergence_read_on_real_dipole_lines asserted only the `[divergence]` skip and its take counterpart. The new head line at decider_v1.md:1 says the program "is not run in any trial, test or loop". That is not so: test_decider_v1.py, test_decider_v2.py:100 and test_ingest_decisions.py:62 all run it.

**4. test_08_3 root cause.** One run: 1 failed, 1 passed (test_rule_ties.py:490, `'revise' is None`).
- The fixture `dirs` (test_rule_ties.py:33-48) hands over the working-tree Markets.
- grounding.py:113 reads `dirs["Markets"]/CLAUDE.md` as it stands.
- Claim `claim:reg-0a407e8e67f2` (graph at 94d4f788) has source `src:Markets:CLAUDE.md`, lines 381-382, and its quote contains the cut-off figure.
- That quote is found once in CLAUDE.md at 50b42f1 and 0 times at ea0fcde and 5d0d444. So :146-150 return "gone", which gives "revise". paths_before was [] for the same reason.
- markets-data HEAD is not the cause: the graph is read at 94d4f788 and the claim file at 297dc0f5.
- The builder's "fails on 50b42f1 too" stashed only its uncommitted edit, so ea0fcde was still in its tree.
- The right change: the check's subject is the deleted divergence condition, and its grounding now truthfully says "revise". So the check goes with the deletion and is named. Re-pinning CLAUDE.md to 50b42f1 would put the figure back into a check.

**5. Other checks (text only, not run).**
- Run the current decider_v1.py on real packets: test_ingest_decisions.py:62 and test_decider_v2.py:96-108. In the second, the `[divergence]` branch at :102 can no longer fire.
- Read at named commits: test_outcome.py (claims at GRAPH_COMMIT) and test_verify.py:173 (the artifact at its `code_commit`).
- test_ingest_artifacts.py:82 asserts decider_v1.py's version is `04f4378...`. ingest_artifacts.py:277 reads `git log -1 -- rel` at HEAD, which is now 9173ca4. Read from the text, it will fail.
- test_decider_loop.py does not name decider_v1.

**Beyond the ticket:** test_decider_v2.py:352 dropped the check that the figure is absent from decider_v2. decider_v2.py:194 refers to "the research's number" without digits.

## Open after this read
- **Builder:** root/info_measure.py:69 and DECLARED_CONSTANTS.md:348, the pin is now broken. test_rule_ties.py:487-498, delete and name. decider_v1.md:1, the claim is not so. test_ingest_artifacts.py:82.
- **Main session:** run test_ingest_decisions.py and test_ingest_artifacts.py once on the tip. The binary hits in artifacts/.
- **Greg:** whether to re-pin the ROOT operator blob. Whether constant names in a check count as a mention. That the stored `expect` labels change from "reversal" to "flip_risk" for opposing, non-exhausting windows past the old cut-off.
- **What code cannot hold:** git history, and the kept transcripts.

Tool calls: Read 4, Bash 11 (15). The ROOT pin and the test_ingest_artifacts.py:82 failure are inferred from code text; neither check was run.
