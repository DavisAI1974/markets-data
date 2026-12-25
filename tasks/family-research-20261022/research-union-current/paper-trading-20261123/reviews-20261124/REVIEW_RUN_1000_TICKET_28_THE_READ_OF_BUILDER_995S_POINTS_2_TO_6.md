# Reviewer run 1000 (Opus): ticket 28, the read of builder 995's points 2 to 6 and of the check that failed twice: its hand-backs word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 1000 (Opus): ticket 28, the read of builder 995's points 2 to 6

**The answer first.**
- **Point 6:** in both failures only the check's base claim was at fault. `left_reason` did what M1 asks. Both proposed bases hold at `d83c0398`; exact lines are in section 1.
- **Points 2 to 5:** the code does what reviewer 994 asked. No marked or left claim changes, and nothing that had a line loses it. Some labels are not true of the code (section 2).
- **Point 1:** nothing in the graph stands against the main session's rule. Two things need the builder's attention before it writes the check:
  1. **The target figures 933 / 751 / 20 belong to today's graph. The check file reads `d83c0398`, where the same rule gives 88 / 736 / 19.** A check asserting the first set in the `world` fixture fails with right code. Inside a range it is 32 / 18 / 37 in both graphs.
  2. **664 claims that have a line today (with an untrue reason) would lose their line and get none.** They become "located, outside every range", and the code passes over that case in silence (`research_home.py:180-181`).
- **The 14 `tasty/` paths are not Markets Sources.** They are `src:paper-trading-platform:tasty/...`. The builder's hand-back and my brief both say Markets.

**What was read.**
- `/home/user/wt/b995` by commit id only.
- The real graph at markets-data `9e2a56e4`.
- The kept patch, the builder's hand-back and its messages.

I extracted `tools/kgraph` at `0a5ea39` into `/tmp/claude-0/s/744531584472/scratchpad/r1000/` and ran read-only Python from there. I ran no check file.

## 1. Point 6, the check that failed twice

**(a) Which was at fault.** The check's base claim, both times.
- `claim:8ec4949cb951` is not in the graph at `d83c0398`.
- `claim:a617ee7ed46b` is there with `said_by` None, so the check's own line `base["said_by"] == "Claude"` failed. `left_reason` was not at fault.

**(b) The proposed bases, read at `d83c0398`:**

| | `claim:e04c81af7e3d` | `claim:289af0302c5e` |
|---|---|---|
| kind | measurement | measurement |
| said_by | Claude | Claude |
| quote | "bid larger, found 261,164 / 131,849, on 2023-10-03 289,326 / 142,850;" | "`crypto and ng`: 1,794 / 1,895 / 1,672" |
| text | present | present |
| `left_reason` at `0a5ea39` | None | None |
| what `due` does with it at `0a5ea39` | not located (its quote runs over a line end) | marked on today's graph; at `d83c0398` its line 10694 lies inside M-01's range |

I ran every case of the check as plain Python on both bases. All gave the expected answer:
- The three `said_by` strings give `said_by_greg`.
- His name in the text, and in the quote, gives `names_greg`.
- Kind `decision` gives `decision`.
- `said_by` None and "Gregory" give None.
- The two nested strings are in the four registered claims at `d83c0398` and begin as the check expects.

I give `289af0302c5e` below. "May be marked" is then true of the whole program both before and after point 1. With `e04c81af7e3d` it is true of `left_reason` only, until point 1 is in.

**(c) Does it hold M1, and is each case one change?**
- **One change each:** yes. Each case is the real record with one field changed.
- **It notices the old fault:** with `said_by == "Greg"` put back as an exact match, the two nested strings would fail it (from reading).
- **What it does not hold:** "however his name is written". `_GREG` is case-sensitive (`:108`). The graph's `said_by`, `text` and `quote` fields hold `GREG` 23 times, `greg` 11 times and `Davis` once. None is in any of the 1,021 marks or the 32 to come; I searched all their fields in any case, source path aside. The name should say what is checked.

**The exact lines.** Take out the old check (`:81-92`). Leave `REGISTERED` and `_nested_said_by` where they are. Append at the end of the separated section:

```python
def test_m1_his_words_are_never_marked_in_each_form_of_his_name_the_graph_holds(world):
    """M1 (reviewer 911): the exemption was an exact match on said_by == "Greg". A claim is left where its said_by names him in any form that holds the word Greg, or its
    text or quote names him, or its kind is a decision. The base is a real record of the graph, claim:289af0302c5e (a measurement said by Claude), which may be marked.
    The said_by strings are the graph's own, read from it here: "Greg" (a claim's own said_by) and those of the four registered claims' rests_on that name him (no claim's
    own said_by). Each case is that base with exactly the one thing named changed."""
    store, dirs, root = world
    claims = {c["id"]: c["attrs"] for c in store.nodes("Claim")}
    base = claims["claim:289af0302c5e"]
    assert base["said_by"] == "Claude" and base["statement_kind"] == "measurement" and base["text"] and base["quote"]
    assert research_home.left_reason(base) is None
    nested = sorted({s for cid in REGISTERED for s in _nested_said_by(claims[cid]) if re.search(r"\bGreg\b", s)})
    assert any(s.startswith("Greg Davis, 2026-11-29, as recorded in the questionnaire file line 173") for s in nested)
    assert any(s.startswith("Markets CLAUDE.md as committed; the bullet quotes Greg on 2026-11-23") for s in nested)
    assert any(a.get("said_by") == "Greg" for a in claims.values())
    for said in ["Greg", *nested]:
        assert research_home.left_reason({**base, "said_by": said})[0] == "said_by_greg", said          # change: said_by, to a real string of the graph
    assert research_home.left_reason({**base, "text": "Greg: " + base["text"]})[0] == "names_greg"      # change: the text, his name put before it
    assert research_home.left_reason({**base, "quote": "Greg: " + base["quote"]})[0] == "names_greg"    # change: the quote, his name put before it
    assert research_home.left_reason({**base, "statement_kind": "decision"})[0] == "decision"           # change: the kind
    assert research_home.left_reason({**base, "said_by": None}) is None                                 # change: said_by, to none
    assert research_home.left_reason({**base, "said_by": "Gregory"}) is None                            # change: said_by, to another name
```

## 2. Points 2 to 5, the diff 2a84c8f..0a5ea39

**`8362c5e` (point 2).**
- `:188` keeps `why` and adds `left_why`.
- The new check matches the wording of `why` for both rules, and holds `left_why` against `left_reason`.
- I found no other program under `tools/` that reads the left lines, so the changed meaning of `why` breaks no reader.

**`a5f7192` (point 3).**
- `due`, `list`, `mark`, the list file and `mark`'s result all carry skipped and gone documents with their claim counts.
- The check counts the gone paths itself instead of asking the code.
- Points on it:
  - **`:235`, `:237`: the printed line does not name the repository.** That is how 14 platform paths came to be reported as Markets'. The node id is in the record (`source`) and is not printed.
  - **`:233` says "so none is passed over unsaid", and `:23` says much the same.** Not true while `:143` passes over a repository that is not checked out. Point 10 closes it.
  - **`:21-23` says "Run again it writes no link and no new list (the same marks, no doubles)".** The list body now also holds the passed-over lines. The same marks run from another folder, or one more claim on a gone document, write a new list file. No link is doubled.
  - **`:151` catches `RuntimeError` only.** Three Sources have a folder as their path (`.../replay-artifacts/2023100[2,3]/root-frames/` and `.../20231017/root-frames/`). They are absent today. Were a folder there, `read_bytes` in `source_node` would raise `IsADirectoryError`, and `list` and `mark` would end in a traceback.
  - **`:82` returns "" when git cannot show the file.** The document then counts as having no head line, with no line said. I found no such case today.
- In the check file:
  - `:162` asserts `skipped_documents == []`, and `:23` takes the live platform checkout. An uncommitted edit there to any file that is a Source fails the check with no fault in the code.
  - `:295` calls EVIDENCE.md "the decisions file's". It is a document of its own under `strategy-20261123-claude/`.

**`6b162c0` (point 4).**
- The two commands stand in the accepted order, and the check runs them through the program's own parser.
- The check's docstring says "its placeholders filled". They are taken as written (D, G, FOLDER).

**`0a5ea39` (point 5).**
- The empty set is asserted empty and said to be so. The four registered claims are asked about by id, name, kind and mark.
- `:107-108` still asks about three documents only, while the check's name says "no claim". RESEARCH_PAPER, EVIDENCE_COUNTS and OPEN_QUESTIONS also carry the head line and are not in it.

**What falls away in the diff:** nothing that had a line before. The 1,021 marks, the 957 left and the 2,263 not located came out the same in my run of `due` at `0a5ea39`.

## 3. Point 1, the rule after the exact search

I wrote the rule as told (exact first; white space collapsed only where the exact string is nowhere) and ran it on both graphs:

| Decisions file, exact string nowhere | `d83c0398` (what the check reads) | today's graph |
|---|---:|---:|
| not there | 88 | 933 |
| once | 736 | 751 |
| more than once | 19 | 20 |
| inside a range: to be marked | 32 | 32 |
| inside: his, or names him | 18 (14 and 4) | 18 (14 and 4) |
| inside: other kinds | 37 | 37 |
| once, outside every range | 649 | 664 |

**What I looked for against the rule:**
- **A quote found inside a longer number or word:** 0, in the 751 and in the marks found by exact search.
- **A collapsed match that crosses an empty line:** 0.
- **The 32 against his words:** I read the text of all 32; none is his sentence.
  - Three stand near his name: `claim:b9a094e65f04` (inside a bullet that begins "HIS WORDS", in the "TAKEN AS" part the main session wrote), `claim:32dc49ebde1f` and `claim:1bbbf9b72bfa`.
  - Two are build figures: `claim:4342bf3a3a35` (token limits) and `claim:1bbbf9b72bfa` (tests passed). Point 7 decides those.
- **`claim:289af0302c5e` stays marked.**

**One limit of "exact first", with its cases.** 113 claims are found once exactly but not once with white space collapsed. For five of these, one place is inside a range and the other outside:
- `claim:8a6377aac434` (plan) and `claim:f3377afe394f` (decision): lines 10782-10783 outside, 10867 inside.
- `claim:143c1b83f782` (state): 10836-10837 inside, 11247 outside.
- `claim:fce626f443a3` (rule): 10501-10502 inside, 11341 outside.
- `claim:df00b86a0d48` (state): 11070-11071 outside, 11391 inside.

None of the five is a measurement and none of the 113 is marked, so no mark is wrong. For those claims "ONCE" is true of the exact string only, and the docstring should say so.

**What the code must take care of:**
- **The 664.** `:180-181` is a bare `continue`. Reviewer 994 counted 13,043 such claims already without a line; they become 13,707. The totals would still add up in the graph and not in the printout. A count line is enough.
- **The lines of a collapsed match.** The position in the collapsed text is not a position in `dec_text`. It needs its own word-to-line map (given below).
- **The existing assertion `:76-77`** allows only the two old wordings, so it must change in the same commit.

## 4. The builder's two finds

**The 23 gone paths: 9 of markets-data and 14 of the platform.**
- The nine have 0 claims.
- The platform's 14 are gone because the platform checkout has no `tasty/` folder. The commits their Source nodes name are in neither local clone, so I could not read whether those files ever carried the head line.
- `tasty/RUNNING_LIST.md`: 68 claims, none a `measurement`, 19 of them said by Greg. With today's rule none could be marked whatever its head says, so no mark is missed or made wrongly.

**The number depends on the folder the program runs from.** `repo_dirs` takes the platform from beside the Markets folder. With no platform found I got 9 gone. The builder got 23, because `/home/user/wt/paper-trading-platform` is a link to another builder's copy (`b423-platform`).
- The builder's "without `--platform`, 46 sources" is true only where no such sibling exists.
- The list for the record should come from `/home/user/Markets` with `--platform /home/user/paper-trading-platform` given.

**Repositories not checked out, measured without a platform:**
- platform: 46 sources, 33 with claims, 136 claims
- `markets-data@root-rows-<day>`: 19 for each of four branch names (76)
- `markets-data@paper-runs/...`: 7 as the builder counts, 6 in my printout's branch list
- `link`: 3
- Only the platform's have claims.

No platform file that is present carries the head line, so nothing is wrongly left there today.

**Also without a line:** 18 claims have no source at all. Neither rule can reach them.

**The way one of these could go wrong later:** a document marked while its path was there, and gone afterwards. Its old marks stand, the claims stay out of the text, and `list` says only "path not there". No such case exists today, as no mark has been made.

## 5. Anything else

- **A claim of Greg's marked:** none among the 1,021 and the 32, by `said_by`, text, quote, or his name in any case in any field.
- **A claim with no copy in the one file marked:** the diff does not change this. It remains as reviewer 994 found it (15 claims with none of their figures there) until point 7 is in. `mark` is not to be run before that.
- **Claims that differ:** `context.py` groups a CONTRADICTS pair only when both are in the text. If one is marked, the other stands without it. The graph holds 0 CONTRADICTS links today.
- **Claims that name a marked claim's id inside themselves:** 0.
- **Marks already made in the real graph:** none; `mark` still refuses there.

## For the builder

1. **Point 6:** the lines of section 1, in place of `tests/agent_program/test_research_home_marks.py:81-92`.
2. **Point 1, `tools/kgraph/research_home.py:96-104` and `:167-178`.** This gave the table of section 3 on both graphs. Import `_norm` from `.extract`.
```python
def _flat_ws(text_lines):
    """The text with runs of white space collapsed (as extract._norm), where each word starts in it, and the line each word stands on."""
    words = [(w, n) for n, l in enumerate(text_lines, 1) for w in l.split()]
    starts, k = [], 0
    for w, _ in words:
        starts.append(k)
        k += len(w) + 1
    return " ".join(w for w, _ in words), starts, [n for _, n in words]


def _place_and_count(quote, text, starts, flat):
    """(its lines or None, how many places). The exact string first; only where it is nowhere, with runs of white space collapsed on both sides."""
    if not quote.strip():
        return None, 0
    n = text.count(quote)
    if n:
        return _place_of(quote, text, starts), n
    ftext, fstarts, flines = flat
    q = _norm(quote)
    n = ftext.count(q)
    if n != 1:
        return None, n
    k = ftext.find(q)
    return (flines[bisect.bisect_right(fstarts, k) - 1], flines[bisect.bisect_right(fstarts, k + len(q) - 1) - 1]), 1
```
   - **Reasons:** "its quote is not in the decisions file as it stood at 81ea0221, by the exact search or with white space collapsed", and "its quote stands in N places of the decisions file as it stood at 81ea0221, so its place there is not told". Change the check's `:76-77` with it.
   - **The check's figures in the `world` fixture (`d83c0398`):** 88 / 736 / 19, and inside 32 / 18 / 37. The figures 933 / 751 / 20 are for `list` on the real graph, reported and not asserted there.
   - **The docstring `:15-16`:** add the second way, and that "once" is said of the exact string where that is found.
3. **`:180-181`:** count the claims located outside every range. Return the count from `due` and `mark`, print it in both, and write it as one line of the list file. On today's graph: 13,043 before point 1 and 13,707 after it.
4. **`:235` and `:237`:** print `x['source']` (it holds the repository) in place of `x['document']`. The checks at `:172` and `:311` change with it.
5. **`:151`:** `except (RuntimeError, OSError) as e:`.
6. **`:21-23`:** "writes no link again; a new list only where a line of it differs (a mark, a reason, or a document passed over)".
7. **`test_research_home_marks.py:107-108`:** drop the three-document condition, so it asks about every claim whose `said_by` names him, as its name says.
8. **`test_research_home_marks.py:295`:** "(EVIDENCE.md of strategy-20261123-claude)". **`:254`:** "its placeholders taken as written".
9. **Point 10:** besides the repositories, one line for the claims with no source (18 today). `:233` becomes true once this is in.
10. **`:108`, not needed for any claim today:** `re.compile(r"\bGreg\b", re.I)` would also hold "GREG" and "greg". It changes none of the 1,021 marks or the 32.

## For the main session

- **Send the builder the `d83c0398` figures before it runs point 1's check.** Its message B gives 933 / 751 / 20, which fail in that fixture and would count toward the two-failure rule.
- Correct the record: the 14 `tasty/` Sources are the platform's, not Markets'.
- Run the final `list` and `mark` from `/home/user/Markets` with `--platform` given.
- `mark` waits for points 1, 7 and 8, as reviewer 994's figures still stand.
- **What code cannot hold:** whether a claim that does not name him restates his words, and what head the 14 gone platform files had.

## For Greg

Nothing new.

## Tool calls and limits

- **Tool calls:** Bash 18, no other tool; 19 with this hand-back, against 60.
- **Sub-agents:** 0. **Retries:** 0. **Graph writes:** 0. `git status --short` in markets-data gave no line at my last script.
- **Wall clock (5,400 s), tokens (800,000), model calls (60):** I took no clock at the start and cannot read the other two. My last script ended at 13:10:01 UTC (`date -u`).
- **Trade day 2023-10-18:** nothing of it was opened. One path and one branch name carrying that date appear in my printouts. No claim text naming it was printed.

