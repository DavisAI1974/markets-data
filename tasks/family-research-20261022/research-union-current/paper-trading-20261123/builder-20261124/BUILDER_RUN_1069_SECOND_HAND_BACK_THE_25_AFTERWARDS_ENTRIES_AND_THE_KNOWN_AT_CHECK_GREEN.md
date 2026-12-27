# Builder run 1069 (2026-12-27 UTC, forty-ninth session): its SECOND hand-back, word for word (after the main session's answer to its stop: the 25 entries of kind afterwards, the check green whole, B2's Markets half committed)

BUILDER RUN 1069, SECOND HAND-BACK. (a), (b), (c), the check and the commit are done as the added section of the brief says. The known-at check is green whole: 15 passed.

THE TWO COMMITS (both carry an SSH signature, which this machine cannot verify because no allowedSignersFile is set; neither is pushed)
1. markets-data `5dda8274f394afdf23e90c5bf379e4ae94d3cc3a`: `tasks/family-research-20261022/research-union-current/paper-trading-20261123/tickets-44-20261124/KNOWN_AT_TABLE_38_20261129.json`. 200 lines added, `changes` 716 to 741. The script checked that the 716 earlier changes and every other key are unchanged.
2. Markets `a9929142a81d8f4a0d7a30bfffa614f9634f5e5f`: `tools/kgraph/known_at.py` and `tests/agent_program/test_known_at.py`, holding run 1066's B2 edits and mine. 135 insertions, 6 deletions. Run 1067's three files are still uncommitted and I did not touch them.

(1) THE PATHS: PASSED
Branch tips `2b98c858`, `38bc3d57`, `e8f92c18`. The union holds 763 layers. Exactly 25 had no entry, and the only entries with no layer were stack-lines, stack-calls and stack-closes. Every file of the 25 lies under `afterwards/`. Each path is now written in full in that layer's `shown_by` in commit 1.

(2) THE READERS (accepted by the main session)
- No change: `tools/decider/feed_rows.py` (split and placing_entry 309-310; `layer_files` skips the top `afterwards/`, about 86-89), `feed_counts.py` 119-127, `row_deciders.py` 621-626, `root/research_steps.py` 198-201, 350-351, 516-519, 555-575 and `root/swing_candidates.py` 179-188.
- Text references only: `closing_pieces.py` 78, `closing_options.py` 432 and 435.
- Changes: the planes path of `tools/kgraph/signal_packet.py` (`plane_catalog` 864-875, `plane_state` 899-937, after-the-fact file 1081-1099, names removed at 1295-1297), reached from `tools/decider/serve.py` 336-338 and 412-415.
  - Before, it raised at a layer with no entry. Now it opens the 25 and lists them by reference. All 25 are over 5,000 rows, so no cell is copied, and none reaches a decider.
  - This is from reading the code. I ran no serve or packet build.
- Still owed, per your answer: the reviewer reads `signal_packet.py` 899-937, 1044-1103 and 1283-1297 before any run of the door.

WHAT WAS WRITTEN
- **(a)** One change per layer, dated 2026-12-27: `columns` "all", `placed` "afterwards layer: " followed by the brief's note with your added phrase. The form has no note or kind key, so the note sits in `placed`.
- **Receipts in `shown_by`:** each was checked to exist on all three branches. `research-fitting-groups-calls`, `-groups-starts`, `-sets-calls` and `-sets-starts` have none, and each of those entries says why.
- **(b)** `SOURCE_COMMIT` is commit 1. I added `_NOTE_20261227` and an `ENTRIES +=` block of 25, after run 1066's three and before `ROW_SECTIONS`. Its `shown_by` text is generated from the committed JSON: kind `afterwards`, time and pos None.

(c) EVERY TABLE AND ASSERTION CHANGED (before is HEAD `77f5e03`)
- New table `_AFTERWARDS_COLUMNS_20261227`, with `SPLIT.update` giving (0, n, 0) for each of the 25.
- `TOTALS = (2646, 35753, 17)` is now `(2646, 40500, 17)`, and its comment "622 layers" now says 647.
- `DAY_TOTALS`: 10-02 is TOTALS. 10-03 goes from `(2626, 35680, 17)` to `(2626, 40427, 17)`. 10-17 goes from `(2646, 39463, 17)` to `(2646, 44210, 17)`.
- `assert len(footers) == 622 and ...` is now `== 647`.
- `assert set(ka.layers()) == union and len(union) == 738` is now `assert set(ka.layers()) - set(NOT_PLACED_YET) == union and len(union) == 763`. Run 1066 added the subtraction and its companion line about `NOT_PLACED_YET`.
- `... len(set(ka.layers())) == 63 + 675 and len(added) == 675` is now `... len(set(ka.layers()) - set(NOT_PLACED_YET)) == 63 + 700 and len(added - set(NOT_PLACED_YET)) == 700`. Run 1066's `assert set(NOT_PLACED_YET) <= added` stays.
- Run 1066's other additions (`NOT_PLACED_YET`, `STACK_LAYERS` and its parametrized test) are unchanged.
- No assertion says less than it did, apart from run 1066's exclusion of the three not-yet-placed layers, which it pairs with its own assertions.

HOW EACH ADDED FIGURE WAS MADE (by script, none typed by hand)
- **Columns per layer:** counted from each layer's own footers on the 10-02 branch, using the check's own `_columns` reader and joining the parts.
- **Totals:** the old afterwards figure plus the sum over the 25 for that trade day. The sum is 4,747 columns on each of the three days, and no layer's columns differ between days.
- **647 and 763:** the number of layers on the 10-02 branch and in the three days' union, from `plane_catalog`.
- **700:** 763 less the file's `layers_counted` of 63.

THE CHECK
Run whole, in the background, under `peak`, with no lock, with `MARKETS_PLANES_GIT`, `MARKETS_DATA` and `STACK_LAYERS_MADE=/home/user/out/stack-layers/2023-10-02`:
`15 passed in 140.44s (0:02:20)` / `PEAK seconds=140.8 mb=257 rc=0` / `EXIT=0 2026-12-27T02:42:45Z`

FOR THE MAIN SESSION
`paper-trading-20261123/MANIFEST.json` holds an entry for the source JSON (bytes 478306, sha256 `b663ea9b...`). That is the state at `849d5eba`. It has been stale since run 1066's commit `1705ce11`, and is further out after commit 1. Run 1066 looked only at the root manifest. The file is not one of mine, so I did not edit it.

LEFT ON DISK
Only `/home/user/out/r1069/check-known-at.out`. I deleted my scripts, the pytest scratch folder, and also `paths.out` and `copy.out`, which my first hand-back cites. The paths are in commit 1, and the copy result is stated above.

SLIPS
- The session ended during one of my commands. I confirmed from the files and git that it had no effect, then wrote and ran the script again. This is not a retry of a failed command.
- In the first part, one command both wrote and ran a script.
- In the first part, I read line ranges the brief had not listed, to answer (2).
- The diff is not shown in full here. The changed lines are listed above, and the whole diff is in the two commits.

No paper run, push, fetch, pull or cloud tool. Nothing of 2023-10-18 or 10-16 was opened, and no result of any table was printed.

TOOL CALLS over the whole run: 39, counting the interrupted command and this hand-back (limit 70).
