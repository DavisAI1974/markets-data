# The messages sent to builder run 1013 after its start, word for word

## Message 1 (2026-12-25, about 18:25 UTC): the disk

From the main session: the machine's disk was FULL between about 18:23 and 18:25 UTC (the main session's own doing: a working copy being made; space is freed, 9.4 GB free now). If any command of yours failed in that time with "No space left on device" (or a write error of any kind), it is not a result: run that one again, whole, and say so in your hand-back. Also: keep what you write small (9.4 GB is all the machine has free; a check's temp folder is removed when the check is done). Nothing else changes; carry on.

## Message 2 (2026-12-25, after 2026-12-25T19:14:10Z, the last time read before it): `test_decider.py` is not run by the builder

From the main session: DO NOT RUN `tests/agent_program/test_decider.py`. On this machine that file grows past 12,400 MB and was stopped by the machine earlier today at its 25th check; run beside anything it can take another agent's process down with it. You have it queued behind the heavy lock: STOP THAT ONE QUEUED COMMAND OF YOURS NOW (by its process id; only yours), before it gets the lock. The main session runs that file itself, last and alone, on your tip. In your hand-back say that `test_decider.py` was not run by you and why, and name which of your changed programs it reads. Your other check files stand as you queued them (they are 3 to 4 GB each: the heavy lock is right for them). Nothing else changes.

## Message 3 (2026-12-25, after 2026-12-25T19:14:10Z, the last time read before it): C4's checks moved to a file of their own

From the main session, one more thing on C4: your new checks of the state hash stand in `tests/agent_program/test_decider.py`, the file that grows past 12,400 MB when run whole. MOVE THEM, as they are and asserting no less, into a check file of their own (for example `tests/agent_program/test_signal_packet_state_hash.py`) that does not load `test_decider.py`'s heavy fixtures, so the proof on the 217 kept questions and the hold of the mirror to the platform's own function can be run whole by anyone on this machine; one commit; update the comment in `signal_packet.py` that names the check file. Run that new file whole, once, and give its last line and peak in your hand-back. `test_decider.py` itself goes back to what it was at `a46a1c1` unless something else of yours is in it (say so if there is).
