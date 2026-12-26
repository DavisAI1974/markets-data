# Messages sent to performance auditor run 1011 (agent a97d19eb2e1ae63ca), word for word

## Message 1 (2026-12-26; read from `date -u`: 2026-12-26T00:30:49Z): fifteen ended runs to audit

Sent as: "From the main session, the second message of your run 1011: fifteen runs of the forty-first session have ended and are kept. THE WHOLE MESSAGE IS THE FILE /home/user/out/main/msg-1011-1.txt: read it to its end now and follow it." The file, whole:

From the main session, the second message of your run 1011: FIFTEEN RUNS OF THE FORTY-FIRST SESSION HAVE ENDED AND ARE KEPT. Audit each as its own block (`## Run NNNN` at column 0) against its own plan (`run-plans/run-1NNN.json`) and brief (`run-plans/briefs-s41-20261225/run-1NNN.md`; where a `run-1NNN-messages-as-sent.md` lies beside it, the messages are part of what the run was told), exactly as your brief and the standing brief's section say. Hand back THE NEW BLOCKS ONLY, under the same first line `# Performance auditor run 1011`. Nothing is averaged or totalled across runs. A limit of your own is reported against and the audit goes on to its end: every one of the fifteen gets its block; if one hand-back cannot hold them all, hand back what is done and say which are left, and the main session sends you on.

THE FIFTEEN, with the kept transcript of each (`transcripts/run-1NNN.jsonl.gz`, `run-1NNN.json` beside; never print a transcript) and its hand-back word for word:
- 1009 builder (ticket 44, failures 1 and 3 to 7; tip `576e4d1`): `builder-20261124/BUILDER_RUN_1009_*.md`.
- 1010 builder (ticket 44, failure 2; `0c03230`): `builder-20261124/BUILDER_RUN_1010_*.md`.
- 1012 reviewer: `reviews-20261124/REVIEW_RUN_1012_*.md`.
- 1013 builder (job C; `449cad8`): `builder-20261124/BUILDER_RUN_1013_*.md`.
- 1014 builder (job B; `0791df8`; two hand-backs): `builder-20261124/BUILDER_RUN_1014_*.md`.
- 1015 builder (job A; resumed twice by message; four hand-backs; tips `37d6335`, `ed53197`, `295d1ed`; its record has three lines, the later two revisions): `builder-20261124/BUILDER_RUN_1015_*.md`. Its transcript was kept three times (`run-1015.part*.jsonl.gz` and the whole).
- 1016, 1017, 1018, 1021, 1022, 1023, 1024, 1025, 1026 reviewers: `reviews-20261124/REVIEW_RUN_10NN_*.md` each.
THE HARNESS'S TOKEN TOTAL where the record's line says 0 or an earlier figure (read by the main session from the harness's notice when each ended; set it beside the transcript's own sum): 1016 261,322; 1017 303,968; 1018 375,338; 1021 193,129; 1023 174,433; 1026 369,656; 1015 241,279 at its last end.
WHAT THE RUNS OR THE MAIN SESSION SAID OF THEMSELVES, for you to check in the transcripts and say what they show:
- 1015: one new check of its own was KILLED BY THE MACHINE TWICE at about 13 GB (the machine's log: two python3 processes stopped for lack of memory about a minute apart); it says both ran behind the heavy lock. Say what its transcript shows: the lock, what else was running, whether it started the second after reading the first's end. Over its token limit.
- 1024: its `sweep.py` (about 4,500 to 4,700 MB) ran WITHOUT the lock.
- 1025: five of its reading scripts (68 to 216 MB) ran without the lock though never measured before; it read no clock at its start.
- 1026: two small scripts ran without `peak`; no clock at its start.
- 1009 and 1014: over their token or wall-clock limits.
- For every builder: that no commit was made with a check unrun in an earlier call, that a check that did not complete was counted as a failure, the peak of its heaviest command against the machine's 15 GB, which lock each heavy command took, and whether anything was pushed, fetched or pulled. For every run: whether anything of trade day 2023-10-18 was opened; whether an AWS tool was called.
NOT IN THIS MESSAGE (still running; they come by a later message): 1008, 1019, 1020.
