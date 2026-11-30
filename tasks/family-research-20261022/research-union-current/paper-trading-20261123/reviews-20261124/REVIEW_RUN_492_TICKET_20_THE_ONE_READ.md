# Reviewer run 492 (Opus): ticket 20, the one read of builder 491's mend

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 492 (Opus): ticket 20, the one read of builder 491's mend (Markets 1938856)

**1. Is it a rule or a question in disguise?** The code is a rule. tools/kgraph/context.py:226, 236, 242 and 389 add no word, file name, claim id or count from the ten questions. Closeness is `len(held[c] & usable)`, using the existing `COMMON_SHARE` at :83. The two checks are different: they carry the questions (see 5).

**2. Recency, the cut list and the called-last claims**
- In the sections, date now orders only claims that hold the same number of task words (:383, then :389). In the rule section, closeness also outranks the restated-in count (:388). That is the mend as stated.
- Within decisions, his own decisions still come first (:392), and they outrank closeness. Hop outranks closeness too (:390).
- `ids.sort(key=standing)` is still the last sort (:393). So in the sections, a claim with a later claim set over it, or a claim marked as the tastytrade platform's, is called last whatever words it holds.
- **The by-words fill differs.** `by_words_order` (:240-242) has no `standing` key, before the change or after it. Word count is now its first key. Concrete case: a superseded rule holding 2 task words fills before a standing rule holding 1. `fill(by_words_order, False)` at :560 then spends the budget in that order. So in the fill, word count outranks called-last. Not read: where `render()` places `sec[3]` lines.
- The cut list: only order changed. The pool, `cut`, `not_reached` and `shown_extra` are made as before (:237-239, :561-570), so the cut list still names everything that is cut.

**3. No task, or a one-common-word task.** With no task, `closeness = {}` and every claim gets 0 (:389). With a task whose only word is held by more than 10% of claims, `usable` is empty and every claim gets 0. Both sorts are stable, so the text is the same as before. A one-word task where the word is under 10% does reorder.

**4. Weighting each word by how few claims hold it**
- It is a rule in the same sense: computed from the graph, no question in it.
- What it breaks:
  - Real-valued weights rarely tie, so "prioritize recent" at :383 would almost never act.
  - One rare word in a task outweighs the rest, e.g. a misspelling or an id-like token.
  - The order moves with every ingest, because document frequency (df) and the 10% line change: 634 claims at 6,346, 970 at 9,709.
- Its check must:
  - (a) build Q14 and Q16 on one pinned graph and require both answer sets;
  - (b) require that two claims holding the same weight keep date order;
  - (c) require the no-task text to be byte-identical to the text before the change;
  - (d) state the expected order from `df` computed in the check, not from claim ids.
- Bucketing the weights to integers would keep the date order inside each bucket.

**5. The two new checks** (tests/agent_program/test_stage5a_context.py, +42 lines)
- Both use the questions' own words ("Who answers at the tick?" is Q11; "What is the next piece of work?" is Q14).
- Both assert fixed ids: `claim:d19920a667cb` and `claim:119d275b9a6c`. That is the question in disguise.
- The pairwise loop in the first check is near a rule test, but:
  - it hard-codes `{"answers","tick"}` instead of `usable`, so if "tick" is over the 10% line, the check counts a word the code ignores;
  - it ignores hop (:390), which outranks closeness;
  - it covers decisions only, and nothing in the by-words fill.

**6. Graph 0e4f0009 vs the current graph.** At the current graph (9,709 claims, after consolidation), what must be asked again:
- which task words are `usable`;
- where each answer claim now is, since it may now be folded, superseded or renamed;
- whether each of the ten questions, plus Q16, holds its answer in the rebuilt text and cut list.

Those runs are heavy, so they are the main session's. Until then, the checks pinned to 0e4f0009 say nothing about the current graph.

## Open after this read
For the builder:
- context.py:240-242: add `by_words_order.sort(key=standing)` as the last sort.
- Test file, new block: replace the id assertions with rule checks.
  - Derive claim pairs from `df`/`usable` computed inside the check.
  - Assert closeness-then-date order in the sections and in the fill.
  - Assert called-last order in both.
  - Assert the no-task text is byte-identical to the parent commit's.
- If the rare-word weighting is built: integer buckets, with checks (a)-(d) from point 4.

For the main session:
- Rebuild the ten texts plus Q16 on the current markets-data graph.
- Re-find each answer's claim ids there.

What code cannot hold:
- Q14's group-table claims share no word with the question ("pieces" vs "piece").
- The Q2/Q9 state lines are ones the builder says contradict the text.

## Figures against the limits
- Tool calls: 13 of 50 (Read 9, Grep 2, Bash 2).
- Graph writes 0, sub-agents 0, model calls 0.
- No check or `context` run.
- Files: /tmp/claude-0/-home-user/ed640c13-b3ad-59a9-91ce-31bce18cbcdc/scratchpad/ctx.py is a copy of context.py at 1938856.
