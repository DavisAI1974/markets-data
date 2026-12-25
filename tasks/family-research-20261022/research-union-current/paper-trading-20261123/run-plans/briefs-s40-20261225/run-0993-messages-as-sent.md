# Messages sent to builder run 993 after its start (fortieth session), each as sent

## Message 1 (2026-12-25, before 12:29 UTC by the commit that follows it in the ledger)

From the main session, one correction to your brief (run 993): this machine has no /usr/bin/time. Where the brief says to measure with `/usr/bin/time -v`, use `/home/user/out/bin/peak <command...>` instead: it runs the command and prints on stderr one line "PEAK: wall clock N s; peak resident memory N MB; exit N". Example: `flock /home/user/tmp-pytest/research.lock /home/user/out/bin/peak python3 -m tools.decider.research_ends 20231002 --part starts --out /home/user/out/ends/starts`. Nothing else in the brief changes. Go on with your work; no reply is needed.
