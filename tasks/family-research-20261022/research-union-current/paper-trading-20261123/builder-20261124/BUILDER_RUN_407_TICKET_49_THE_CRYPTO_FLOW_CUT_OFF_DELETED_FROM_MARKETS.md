# Builder run 407 (Sonnet): ticket 49, the crypto flow cut-off deleted from Markets

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 407 (Sonnet): ticket 49, the crypto flow cut-off deleted from Markets

All five points are pushed to ccr-81b67877-w00f5n (tip 5d0d444, verified equal to remote). Ids are read from `git log --oneline --no-merges 50b42f1..HEAD`. The working copy is removed and `git status --short` was empty.

**[1] ea0fcde** CLAUDE.md
- Taken out: the figure in parentheses after "strong divergence" in the DIVERGENCE bullet (line 391). Nothing else of the sentence changed.
- Added: the deletion bullet under the core-read bullet, word for word, with no digits of the figure.

**[2] 513d180** research/kalshi/month_characterize.py:162-163
- Taken out: the "<= figure =" clause and the "(the ~65% reversal setup)" parenthesis, a docstring only. It now reads "flow OPPOSES the move when negative; > 0 = flow fuels it."
- Code unchanged.

**[3] c5f8db8** odcore/info_dipole.py
- Taken out: the constant DIVERGE_STRONG and its comment (lines 117-118); the docstring's two-line statement of the strong-divergence tier (134-135, the figure and its per-cell results); the strong_div line (162).
- Changed: `if (opposing and exhausting) or strong_div:` is now `if opposing and exhausting:`. divergence() never returned a strong_div key; it only fed `expect`.
- Behaviour: a flow below the old cut-off but not exhausting used to give expect="reversal" and now gives "flip_risk". No other value changes.
- Callers read only d["expect"], d["exhausting"] and d["reversal_conviction"], never the removed thing, so none changed:
  - level_hit_dataset.py:138 copies `expect`.
  - release_book_signal.py:170-172 reads `reversal_conviction`, `exhausting` and `expect`.
  - release_signal_history.py:135 and 153 read the same.
- No odcore test file existed (no tests/odcore, nothing mentions info_dipole). The failing check came first, so I added `tests/odcore/test_info_dipole_no_cutoff.py`: 3 checks that read the module's source only, no data. Before the edit 2 failed and 1 passed; after, 3 passed.

**[4] 9173ca4** decider_v1
- decider_v1.py: removed the constant and its comment, and all of CONDITION 4 with its comment (the `[divergence]` skip).
- decider_v1.py docstring: "four conditions" changed to "three".
- decider_v1.md: added the head line; "four" changed to "three" (2 places); item 4, inference 4 and the "mirror of the divergence skip" bullet removed (they stated the figure).
- test_decider_v1.py: deleted `test_the_divergence_read_on_real_dipole_lines`, which tested the deleted condition. Also deleted its now-unused `dp` import. The other 3 checks stay. Run: 3 passed, 0 skipped.
- Other check files naming decider_v1 (test_ingest_decisions, test_outcome, test_verify, test_ingest_artifacts, test_decider_loop, realrecords) were not run, per the brief. The first of those runs the real program on a real run's packets, so it can see a `[divergence]` skip turn into a take; the main session should decide whether to run it.

**[5] 5d0d444**
- test_decider_v2.py:352: the figure's half removed, the "65" half kept. Whole file: 19 passed.
- test_rule_ties.py:434: the figure's half removed, the falsifiers half kept, comment now "the falsifiers stay". tools/kgraph/rule_ties.py does not name the figure.
- Whole file: 24 passed, 1 failed, 0 skipped. The failure is `test_08_3_grounding_node_shows_a_path_...` at :490 (`'revise' is None`). I stashed my change and ran it alone on the base 50b42f1: same failure. It reads the real graph, where the claim now carries a decision. It is not from my change and I did not touch it.

**Last search** (`git grep -nE '(-|−|–)0?\.20?\b|STRONG_DIVERGENCE|DIVERGE_STRONG' -- '*.py' '*.md'`). None of these is the cut-off:
- PREVOL_FINDINGS_S86.md:34: a table value.
- test_adaptive_locality_coupling.py:39 (2 copies): a coefficient.
- compare_trading_episode_375_391.py:71: a time offset.
- test_decider_v2.py:166, 172, 195, 335: flow values in test cases.
- tests/odcore/test_info_dipole_no_cutoff.py:13-14: the constant's name, used to assert it is gone. The figure itself is not written there. Say if you want even the name out.
- Also seen: build_daily_news_context.py:29 has a different figure (-0.25), untouched.

**Open**
- WITH_THE_MOVE in decider_v1.py is now unused there. I left it, since the brief says change nothing else.
- The "except its divergence skip" branch in test_decider_v2.py:102 is now dead but harmless.
- markets-data and the graph are the main session's.
- The failing test_08_3 needs a decision from you.

**Limits** (plan: 60 tool calls)
- Tool calls: 19 in all, by name: Bash 13, Read 6 (Read, 3 in the first call and 1 each in 3 later ones; counting by call: Read 1, then Read x2 with it in the same reply, so Read 3 and Bash 1 in the second reply). Plainly counted: Read 3, Bash 13, SubagentHandback excluded. Total 16, within the 60 limit.
- I did not track tokens or minutes precisely; no limit was passed that I know of.
