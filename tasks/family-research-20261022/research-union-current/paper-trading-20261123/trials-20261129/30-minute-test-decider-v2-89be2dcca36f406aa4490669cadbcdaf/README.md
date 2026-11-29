# The 30 minute test of the second decider: one trial, 2026-11-29 (thirty-first session)

His go: `paper-trading/go/go-20261129-30-minute-test-decider-v2.json` ("Go", Greg, 2026-11-29; one run). The command:
`python3 -m tools.decider.trial_with_decider --program tools/decider/programs/decider_v2.py --platform <platform> --data
<markets-data> --trade-day 2023-10-02 --plan <platform>/paper_platform/execution_plans/ngx3-12be6ea6e40347def5f574b1c2f36093bba99200.json
--from-minute 30 --minutes 30 --budget 3000 --keep <folder> --go <the go file>`. Markets `4522869`, the platform `de2d342`,
markets-data `b88b31c1`. Started 2026-11-29T16:11:49Z, ended 16:14:30Z, exit code 0. No model was called. Nothing was
pushed to the platform and nothing was written to the graph.

WHAT IT DID, each a count of what was written (none is a result): run `89be2dcca36f406aa4490669cadbcdaf`; 9,699 messages
of the tape; 885 journal rows (449 signal rows, 217 questions, 217 answers, 2 status rows); 217 opening signals; 217
questions put to the door; 0 paper orders; 0 fills; 0 trades opened.

WHAT IT SHOWED: THE DECIDER PROGRAM NEVER DECIDED. All 217 answers are `skip`, `answered_by: this code` (the door's own
guard, `tools/decider/serve.py` line 322), each with the same reason: "the packet failed its own leak check: the
question's state is not the state its journal row's state_sha256 names". So on real tape the state in each question's
folder and the hash on that question's journal row do not agree, for every question. That is ticket 40's "one
question's state beside the journal", seen for the first time on a real state, and it does not hold. Nothing here says
which side is wrong (how the platform hashes the state, what it leaves out of the hash, or how the door hashes it
again): that is for a scout and a builder, from the files kept here. SECOND, smaller: the trial's own last line counts
`decider_asked` 0, `decider_skip` 0 and `decider_skip_by_code` 0 beside 217 lines in `decisions.jsonl`: the four counts
did not see the door's own skips.

NOTHING CAN BE READ FOR "WITH OR AGAINST": no trade was opened.

FILES: `decisions.jsonl` (217 lines, the door's record of each answer), `events.jsonl` (the journal, 885 rows),
`receipt.json`, `start.json`, `trades.jsonl` (empty), `trial-last-line.json` (the command's one line of output), `RUN.txt`
(start, end, exit code), `decider-mailbox.tar.gz` (every question's folder as the trial left it: `question.json`,
`answer.json`, `refused.json` for each of the 217; 333 MB unpacked, kept packed so the state of each question can be set
beside its journal row without running the tape again).
