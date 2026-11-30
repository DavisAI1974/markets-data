# Builder run 484 (Sonnet): ticket 28, the reading step and the consolidation brief in parts

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 484 (Sonnet): ticket 28, the reading step and the consolidation brief in parts

All four points are pushed to ccr-e06e2ba0-esr681. The tip is merge 028b226 (it merges other builders' commits). On that tip I ran the four new check files once: 17 passed (test_extract_take 6, test_extract_pieces_by_bytes 2, test_consolidate_parts 6, test_manual_reading_steps 3). The existing test_consolidate.py ran on the P3 code and gave 16 passed, 314 s. Each new check was red first, for the intended reason (missing attribute or flag), before the code was written.

**P1: `extract take`** (check: tests/agent_program/test_extract_take.py, commit a4e9438)
- Lines: extract.py +68, check file +128.
- It reads the transcripts of runs 478 to 482 at markets-data e987663f. For all nine pieces the written JSON equals the file the main session took by hand, and the printed counts equal the stored counts.
- Run 482's first piece, L11028-L11110, is refused. That transcript does hold JSON, but only for L11300, so the refusal names the missing piece.
- Also refused: JSON for a piece the pieces file does not name (run 480's transcript against run 478's pieces file), and a piece missing from the JSON (two pieces answered in two messages). Nothing is written in these cases.
- The no-JSON case is not in the real records. It sits in the separated section: run 480's real transcript with its assistant text blocks removed, marked `# change:`. The refusal reads "no message of the transcript is claims JSON at all".

**P2: `prompt --max-bytes`** (check: test_extract_pieces_by_bytes.py, commit 9f87062)
- Lines: extract.py +67/-11, check file +88.
- It writes one brief and one pieces file per piece, named `<stem>-L<a>-<b>.txt` and `.txt.pieces.json`.
- On the real decisions file at e987663f, range L10627-L11345 at 15,500 bytes gives exactly the nine cuts the main session made by hand.
- At 1,500 bytes, cuts fall only at entry starts, no line is lost or doubled, and a piece is over N only when it is one whole entry.

**P3: consolidation brief in parts** (check: test_consolidate_parts.py, commit f8e8cb7)
- Lines: consolidate.py +238/-54, check file +192.
- `brief --max-bytes N` writes `FILE.part-001-of-00K.ext`. Each part has the brief's own head and whole pairs only. The foot goes in the last part.
- On the real graph at e987663f, for run:0482 and run:0478, the parts hold exactly the whole brief's pairs, each in one part, none over N.
- `apply --max-bytes N --part I:FILE [--part ...]` takes the answers one at a time or together.
  - Each answered part gets its own Task. The read is "through the step" only when all parts are answered.
  - `status` shows "i of K parts answered" until then.
  - The final Task's figures equal those of a whole empty answer.
  - Re-answering a part, a part outside 1..K, or a different N is refused.
- The case the real graph does not hold sits in the separated section: a real pair answered for the wrong part is refused and counted. It carries a `# change:` comment, and the reason text is the check's own words.
- The check does not stop a reader from answering a pair meant for another part, but `apply` refuses it if it is not in the part being answered.

**P4: the manual** (check: test_manual_reading_steps.py, commit 1e6f6f1)
- Lines: README_AGENT_PROGRAM.md +29/-14, check file +44.
- "A new reader's run, step by step" now follows the main session's order. It says in one line each the two faults (thinking-only reader, wrong count in a hand-back) and that `take` catches them.
- The check confirms every flag the manual gives is in that command's own `--help`.

**Command lines for one document**
```
python3 -m tools.kgraph.extract prompt --doc markets-data:<path>#L<a>-L<b> --max-bytes 15500 --out <dir>
python3 -m tools.kgraph.extract take --transcript <t.jsonl.gz> --pieces <dir>/<stem>-L<a>-<b>.txt.pieces.json --out graph/reads/<run>-<stem>-L<a>-<b>.json
python3 -m tools.kgraph.ingest_agent_runs
python3 -m tools.kgraph.extract load --result graph/reads/<file> --run run:00NN --pieces <the .pieces.json>
python3 -m tools.kgraph.extract coverage ; python3 -m tools.kgraph check
python3 -m tools.kgraph.consolidate brief --read run:00NN --out b.txt --max-bytes 40000
python3 -m tools.kgraph.consolidate apply --read run:00NN --run run:00MM --max-bytes 40000 --part 1:<a1> --part 2:<a2> ...
python3 -m tools.kgraph.consolidate status
```

**Open**
- The old `test_stage4b_extract.py` fails 4 and errors 9 with "agent-runs.jsonl has uncommitted changes in markets-data". The same failures occur on the untouched tip with my work stashed, so it is the live markets-data working copy, not this change. I did not retest that file.
- I did not run `load` against the real graph, because that writes.

**Limits:** no model calls, no sub-agents, no graph writes. About 40 tool calls (Bash, Read, Write-by-heredoc; the count is approximate), about 1.2 hours of wall clock. I checked `pgrep` before the heavy checks, and ran them one at a time.
