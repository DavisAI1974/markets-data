# Run 1004: messages as sent

Each message is kept here word for word before it is sent.

## Message 1 (written 2026-12-25T16:05:11Z, sent after this commit)

Greg's word on the queue: small checks no longer wait on the heavy lock; stop your waiting command and run it again now without the lock.

SMALL CHECKS RUN SIDE BY SIDE (Greg, 2026-12-25: "Run the small checks side by side to shorten the queue"). A SMALL check is a check command whose peak was read under 2,000 MB today (by `/home/user/out/bin/peak`, or in `SUMMARY-graph.txt`). A small check takes NO lock and runs beside the others, on three conditions: (1) `free -m` shows 6,000 MB or more available when it starts (read it in the same command; if less, wait on `flock /home/user/tmp-pytest/heavy.lock` as before); (2) its `--basetemp` is a folder no other running command uses (two commands of your own at once need two folders); (3) it still runs under `timeout` and `/home/user/out/bin/peak`, and its peak is in your hand-back. A command whose peak is over 2,000 MB, or was never read, is NOT small: it takes the locks as before and runs alone among the heavy ones (builder 993's whole check file, 4,367 MB, keeps both locks). Nothing else of your brief changes: a check that does not complete is a failure; nothing is committed with a check unrun.

FOR YOU NOW: your command `flock /home/user/tmp-pytest/heavy.lock ... pytest tests/agent_program/test_thrown_out.py ... --basetemp=/home/user/tmp-pytest/b1004` (process 12226) is still waiting on the lock if `ps -p 12226` shows it. `test_thrown_out` peaked at 968 MB today and `test_run_plan` at 177 MB: both are small. If 12226 is still waiting, stop it (`kill 12226`, your own program) and start the same command again at once WITHOUT `flock`, with `--basetemp=/home/user/tmp-pytest/b1004-b`, with the Bash tool's background option, and end your reply. If it already has the lock or has ended, leave it. From here on your small checks may run two at a time, each with its own basetemp folder. Then go on with your brief as it stands; one hand-back at the end.
