# Builder run 995 (Sonnet): ticket 28, the mends of the mark program after reviewer 994: its hand-backs word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 995 (Sonnet): ticket 28, stopped at point (6); points (2) to (5) committed, (1) and (7) to (9) not made

**The answer first.**
- **Stopped on the two-failure rule.** The new check for point (6) failed, I fixed it once, and it failed again. I did not run it a third time.
- **Committed locally, not pushed:** points (2), (3), (4) and (5), in `/home/user/wt/b995` on `b995marks`, last commit `0a5ea39`.
- **Uncommitted:** point (6), one check file.
- **Not made:** point (1) (measured, no code written) and points (7), (8), (9). Your message arrived while point (2)'s run was going. I have started none of its three points.
- **Point (1) needs your word before I write it.** The loader's rule does not give the reviewer's totals (below).

## Point (6): the failure

The check is `test_m1_his_words_are_never_marked_however_his_name_is_written`, moved into the separated section with a real base record. Both failures were in my choice of base claim. The code under test was not at fault.
1. Base `claim:8ec4949cb951` gave `E       KeyError: 'claim:8ec4949cb951'` (1 failed, 14 passed). That claim is not in the graph at `d83c0398`, which the check reads; it was loaded later.
2. The one fix was base `claim:a617ee7ed46b`, which is in that graph. It gave `E       AssertionError: assert (None == 'Claude')` (1 failed, 14 passed). Its `said_by` is None. My own earlier printout showed that, and I wrote `"Claude"` anyway.

**The fix I would make next, not run:** base `claim:e04c81af7e3d`. It is in the graph at `d83c0398` (git grep finds it in `graph/nodes/Claim.jsonl`), and on the current graph it is a `measurement` said by `'Claude'` that `left_reason` passes. `claim:289af0302c5e` is the same on those points.

The uncommitted diff is in the working tree and copied to `/tmp/claude-0/s/744531584472/scratchpad/b995/point6_uncommitted.patch`. It removes the old check, with its made-up base and strings, and appends this:

```python
def test_m1_his_words_are_never_marked_however_his_name_is_written(world):
    """M1 (reviewer 911): ... The base is a real record of the graph, claim:a617ee7ed46b (a measurement said by
    Claude), which may be marked; the said_by strings are the graph's own, read from it here: "Greg" (a claim's own) and those of the four registered claims'
    rests_on that name him. Each case below is that base with exactly the one thing named changed."""
    store, dirs, root = world
    claims = {c["id"]: c["attrs"] for c in store.nodes("Claim")}
    base = claims["claim:a617ee7ed46b"]
    assert base["said_by"] == "Claude" and base["statement_kind"] == "measurement" and research_home.left_reason(base) is None
    nested = sorted({s for cid in REGISTERED for s in _nested_said_by(claims[cid]) if re.search(r"\bGreg\b", s)})
    assert any(s.startswith("Greg Davis, 2026-11-29, as recorded in the questionnaire file line 173") for s in nested)
    assert any(s.startswith("Markets CLAUDE.md as committed; the bullet quotes Greg on 2026-11-23") for s in nested)
    assert any(a.get("said_by") == "Greg" for a in claims.values())
    for said in ["Greg", *nested]:
        assert research_home.left_reason({**base, "said_by": said})[0] == "said_by_greg", said                   # change: said_by, to a real string of the graph
    assert research_home.left_reason({**base, "text": "Greg: " + base["text"]})[0] == "names_greg"               # change: the text names him
    assert research_home.left_reason({**base, "quote": "Greg: " + base["quote"]})[0] == "names_greg"             # change: the quote names him
    assert research_home.left_reason({**base, "statement_kind": "decision"})[0] == "decision"                    # change: the kind
    assert research_home.left_reason({**base, "said_by": None}) is None                                          # change: said_by, to none
    assert research_home.left_reason({**base, "said_by": "Gregory"}) is None                                     # change: said_by, to another name
```

## The committed points

Every commit came after a clean run of the whole check file in an earlier call.

| Point | Check (all in `tests/agent_program/test_research_home_marks.py`) | Failed first with | Code changed in `tools/kgraph/research_home.py` | Commit (from git) | Count at that commit |
|---|---|---|---|---|---|
| (2) | `test_a_left_claim_keeps_why_it_was_reached_and_in_its_own_field_why_it_is_left` | 1 failed | the left line keeps `why` (why it was reached, with the lines) and carries the reason it is left in `left_why` | `8362c5e8bfb90179092ed48c4d3f5992fea60796` | 11 passed in 113.38s |
| (3) | `test_a_document_whose_path_is_gone_has_a_line_of_its_own_printed_by_list_and_mark`, `test_the_list_file_holds_a_line_for_each_document_passed_over`, `test_a_document_that_cannot_be_read_is_printed_as_skipped` (separated section) | 3 failed | `due` collects `skipped_documents` and `gone_documents`, each with its claim count; new `_print_passed_over` for `list` and `mark`; both go into the list file and `mark`'s result | `a5f7192659c379365407861209134f537854635c` | 14 passed in 164.10s |
| (4) | `test_every_command_of_the_docstring_is_one_the_program_accepts` | `unrecognized arguments: --data D --graph-dir G` | the docstring's two commands, plus one sentence on skipped documents | `6b162c01ddbb4e63a4784c5a074cb99540b8dc8d` | 15 passed in 163.74s |
| (5) | `test_m1_on_the_real_graph_no_claim_whose_said_by_names_greg_is_marked` | no failing run possible: a check-only change | none | `0a5ea3948261a8fc780f88387ce88cf5efa771da` | 15 passed in 158.35s |

- **Point (2):** two existing assertions now read `left_why` where they read `why` for the reason a claim is left.
- **Point (5):** the check now asserts that the own-`said_by` set is empty, and says so. It then asks about the four registered claims by id: their `rests_on` names him, their kind is `state`, and none is marked.

## Point (1): what differs

Measured read-only on the real graph, over the 1,704 claims whose quote is not found by exact search.

| Rule | Not there | Exactly once | More than once | Inside a range: to be marked / his or names him / other |
|---|---:|---:|---:|---|
| Reviewer 994 | 933 | 751 | 20 | 32 / 18 / 37 |
| Runs of white space collapsed (`extract._norm`, as `grounding.py:113` reads) | 933 | 751 | 20 | 32 / 18 / 37 |
| The loader's rule (`extract.py:309` `locate_quote`: words in a row, punctuation and markup ignored) | 906 | 771 | 27 | 32 / 18 / 38 |

- The 32 ids to be marked are the same under both rules.
- A plain line end read as one space finds only 53. The wrapped lines are indented, so it takes the whole run of white space.
- Your brief says to use the loader's rule, and also to meet the reviewer's figures or stop. Both cannot hold.
- **The loader's rule must not replace the exact search.** 165 claims found exactly once today get a different answer under it, mostly "more than once". One of them, `claim:289af0302c5e`, is marked today and would stop being marked. So exact search has to stay first, with the second rule used only when the exact string is nowhere.

**Your word needed:** which rule comes after the exact search, `locate_quote` (906 / 771 / 27) or `_norm` (933 / 751 / 20)? On "written after": the code cannot know it, so I would never give that reason.

## `list` on the real graph

**Before, at `2a84c8f`:** `1021 in all; left: 135 whose said_by names Greg, 62 whose text or quote names him, 21 decisions, 739 of a kind that is not a result; 2263 not located and left; the one file's origin pointers: 62 (DEC lines of 81ea0221)`

**At `0a5ea39`:** the same line, word for word. By document it is 49, 364, 184 and 424. Above it are now `0 documents skipped, 23 whose path is not there` and one line for each.

There are no "after" lines for (1), (7) or (8), because none of them is made.

## What differs from the brief, and what is open

- **Gone paths are 23, not 9.** The 9 the reviewer counted are the `markets-data` ones, with 0 claims. There are also 14 `Markets` paths under `tasty/`, and one of them, `tasty/RUNNING_LIST.md`, holds 68 claims. None of the 14 is in the working copy the program ran from.
- **Sources still passed over without a line.** A Source whose repository is not checked out is skipped silently at `research_home.py`'s `repo not in dirs` test.
  - Without `--platform`, that is 46 platform sources (33 with claims).
  - There are also 83 sources under `markets-data@...` branch names and 3 under `link`, none with claims.
  - No point asked for this and I did not change it.
- **The attribution lines differ from the brief's.** The brief gave "Claude Fable 5.2". My session's attribution instruction gives "Claude Sonnet 5.6", which is the model that wrote the commits, so the four commits carry that line with the session line. Amend them if you want the other.
- **Still to make:** (6) with the base claim changed, (1) on your word, then (7), (8) and (9).

**What code cannot hold:** whether a quote that is not found was written after `81ea0221`.

## Tool calls and limits

- **Tool calls:** Bash 24, Grep 1, Read 0, so 25, and 26 with this hand-back, against 80.
- **Sub-agents:** 0, and no retries.
- **Graph writes:** 0 into the real graph. `git status --short` in `/home/user/markets-data` showed no changed file.
- **Wall clock:** about 30 minutes, against 7,200 s; the last clock read was 13:03:08 UTC.
- **Tokens (900,000) and model calls (80):** I cannot read either from here.
- **Trade day 2023-10-18:** no file of it was opened. One path naming it (a `family-20231018` index, not there) appears in the `list` output.
- **Disk and processes:** my test scratch folder is removed. The `b993` and `suite-s40-graph` runs I saw are not mine and I left them alone.

