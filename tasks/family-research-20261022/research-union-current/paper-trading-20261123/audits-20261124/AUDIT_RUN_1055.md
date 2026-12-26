# Performance auditor run 1055

Read-only audit of run 1054 from git and the graph. Its brief is at markets-data `12393fee`. Nothing was edited, committed, fetched or written to the graph. No AWS or outside service was called, and nothing of trade day 2023-10-18 was opened.

## Run 1054

**From the record alone.** Run 1054 is the main session's own line, not an agent's run. It has no transcript, no plan of limits (`run-plans/` has no `run-1054.json`) and no token, tool-call or wall-clock figure (all `null` on its line). So there are no limits to set against figures and no spend to break down.

### 1. Registered text against the text committed before the join table

A key-by-key JSON comparison of `claim-files/*.json` at `1d5d019a` and `6f81229f` covered 14 files, with the same names at both. What the main session says is so. Only three kinds of difference exist:

- **`outcome_visibility.what`:** in all 14, one identical sentence is appended at the end and the old text is unchanged. It begins `REGISTERED IN THE REAL GRAPH ON GREG'S WORD OF 2026-12-26 ("And commit the 14") AFTER the join table had been made...`.
- **`rests_on[*].line_start` and `line_end`:** every changed number moved by +365. All 36 grounds have their quote at the cited lines, checked at each of the two commits against that commit's own version of the cited file.
- **`exact_claim`:** differs in one file only, `hold_a_way_back_with_the_line_with_the_trade_and_back_half_or_less.json` (1017 to 1233 characters). One sentence differs.
  - Old: `Where it speaks at a print at the same price as the print before is on the trades' own lines and is NOT in this claim.`
  - New: `Where it speaks at a print at the same price as the print before is NOT in this claim and is counted NOWHERE yet: the join table holds no column of a hold (this sentence was corrected on 2026-12-26 after reviewer run 1052 read the built program: as first committed it said such a print "is on the trades' own lines", which is not so).`

No other key differs in any file.

**What "before the outcome" does and does not cover.** At `1d5d019a` the 14 texts already said what the proposer had seen on the three research trade days (entries BS-04, BS-05, BS-06, X-04 or PT-01, varying by claim; one says nothing of that way out had been counted). The claim `hold_a_new_high_with_both_lines_against` says `THE VERY COMPARISON THIS CLAIM MAKES, on all six cells` had been seen in a first look. What had not been seen is the join table's result in steps at the settled quote. The graph carries `outcome_seen: True` on all 14.

### 2. The times, from git commit times

| Order | What | Committed (UTC, 2026-12-26) |
|---|---|---|
| 1 | markets-data `1d5d019a`, the claims' text | 13:16:08 |
| 2 | Markets `50c3069`, the join table's program | 14:18:48 |
| 3 | planes `9da50bf`, tables of 2023-10-02 | 15:06:32 |
| 3 | planes `9ed2cab`, tables of 2023-10-03 | 15:06:32 |
| 5 | planes `6fe3580`, tables of 2023-10-17 | 15:06:33 |
| 6 | markets-data `9a68ee62`, entry BS-07 | 15:07:11 |
| 7 | markets-data `6f81229f`, claims as registered | 15:17:02 |

- **The answer is yes:** the claims' text was in git before the join table's program and before its placed tables. Earlier writings stand at `5764f94a` (12:49:37) and `92b4630e` (13:06:17).
- `root/swing_trades.py` is first added in Markets at `50c3069`.
- The placed tables' commit subjects name Markets `8cdb7ef` (15:06:19), the mended program, not `50c3069`.
- Git cannot show whether an uncommitted table or program existed earlier.

### 3. The registration

`real-graph-register-output.txt` (committed at `12393fee`) holds 14 blocks, each `EXIT=0`, with 14 distinct claim ids, each `revised: 0` and `withdrawn: []`.

I read `graph/nodes/Claim.jsonl` by script; its working copy equals `12393fee`. I did not use `defend show`, which can write a record on a refusal. For each of the 14:

- One line in the graph, revision 1, `written_by` and `proposer_run` both `run:1054`, written from 15:18:29 to 15:19:37.
- It carries the words that it was registered after the join table was made, and `outcome_seen: True`.
- `exact_claim` and `outcome_visibility.what` equal the claim file at `6f81229f`, with 2 falsifiers in each, as in the file.

The ids are `claim:reg-` followed by `984790d04de4`, `f9e7274d6b51`, `5c583d5e296c`, `59722609265f`, `335409532eeb`, `4554fe4ddc1d`, `e7eefb9c04c3`, `e80da6bf88cc`, `1ae71db7eed3`, `b91ddf976117`, `d23c409e6a89`, `271f0dbb8fe6`, `2b13ab120317` and `825400cf86b3`.

**Other claims.** Between `6f81229f` and `12393fee`, `Claim.jsonl` gained 14 ids, with none modified and none gone. No other claim was revised or withdrawn.

**Writes by the registrations.** The graph lines written by `run:1054` are 14 Claim, 14 Artifact, 2 Source, 14 MENTIONS, 28 PRODUCED and 25 SUPPORTS. That is 97, equal to the sum of the `new` fields.

**Writes in the same commit that are not the registrations.** `code:tools.kgraph.ingest_agent_runs@8cdb7ef50c` wrote:

- 27 AgentRun records (23 new run ids, among them `run:1054`);
- DERIVED_FROM edges;
- a new revision of the runs-record Source (34 to 35);
- a revision of an existing node, `run:1027`, from revision 2 to 3. Its figures moved to the run's third part (for example `hand_backs` 2 to 3, `tool_calls` 76 to 82).

**Independent challenge.** `defend undefended` (exit 0, peak 748 MB, `git status` empty before the main session's later edits) lists all 14 at revision 1. None has a challenge, as the main session says.

**Not verified.** The line and the decisions entry say `the graph's check: no breach`. I did not run that check. A search of the step folder and `scratch-kept-s45-20261226/` at `12393fee` found no saved output of it. It rests on the main session's record.

### 4. His word

I cannot see the main session's conversation. The words rest on its record. A background note attached to my start also carries `And commit the 14. What are the open questions?`, which matches the record; I have no other check of it.

The decisions file did not hold the words at my first search. By 15:23:38 it did, uncommitted in the working copy, at line 11687: `HIS WORD TO REGISTER THE FOURTEEN CLAIMS (2026-12-26): "And commit the 14. What are the open questions?"`. It is at `/home/user/markets-data/tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`. Line 11685, also new, still says `nothing is registered. STILL HIS: his word to register...`; line 11687 below it records that it was then done.

### 5. The line in `agent-runs.jsonl`

The newest line of run 1054 is line 1705, which corrects line 1704's placeholder outcome. The working copy equals `12393fee` when read.

**What matches the record:**
- 14 of 14 taken, each new at revision 1, and the 14 ids as listed.
- The output file was kept.
- No claim has a challenge.
- Each claim says it is registered after the join table was made and read.
- The claims were written before the join table existed (section 2).
- The "his word" and "graph's check" statements are limited as in sections 4 and 3.

**What it leaves out:**
- The runs' record was ingested into the real graph in the same commit, including the revision of `run:1027`.
- The graph's own `run:1054` node is revision 1 only and still reads `fourteen claims registered under this run; written after the registration, in this line's next revision`. The corrected line 1705 was not in the graph at `12393fee`.
- One sentence of the H2 claim was mended before registration. `6f81229f`'s subject says so; the line does not.

## This audit's own count and one departure

- **Tool calls:** 16, all Bash, the hand-back apart, against a limit of 40. There were no sub-agents, no retries and no graph writes.
- **Departure from the head's rule:** two empty inline commands, `python3 -c "print()"`, ran outside `/home/user/out/bin/peak`. They read and wrote nothing. My scripts and `defend undefended` ran under it and under the heavy lock.
- **Scratch files:** `/home/user/out/a1055/`.

## WHAT CHANGES HOW WE WORK

- Run the runs-record ingest again after a line is corrected, or the graph keeps the placeholder outcome (`run:1054` does now).
- When a commit says it registers claims and also ingests runs, its line or subject says both, since the ingest revised an existing node (`run:1027`).
- Keep the graph check's output file beside the register output when a line says `no breach`.
- Where these 14 claims are cited, say "committed before the join table", not "before any outcome": each is marked `outcome_seen: True`.
