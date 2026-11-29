# Reviewer run 376 (Opus): ticket 45, reader two

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 376 (Opus): ticket 45, reader two, tickets 01, 02, 03, 04, 06, 26, 32, 38, 43, 25, 37

The detail is in /home/user/out/review45/READER_two_RUN_376.md.

- 01: THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "then each later proposal" ("there is none yet")
- 02: THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "outcome not yet seen" (each of the ten is registered as after an outcome was seen)
- 03: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT
- 04: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT
- 06: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT (the real graph holds no CONTRADICTS link, as the file says)
- 26: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT
- 32: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT
- 38: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT (the 18:00 ET window and the four-trade-day gate were not located in signal_packet.py or known_at.py)
- 43: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT (2b6ddcec is not in either local markets-data)
- 25: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT
- 37: EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT, for the own platform; the old runner's five record versions have no graph entity at their own commit

Open after this read:
- For a builder (candidates, nothing the done-lines ask for):
  - verify.py:55: an after-the-fact root is known by its name only.
  - file_proposer.py:122: calls may_see_outcome with no run.
  - The packet's 18:00 ET window and the four-trade-day gate were not located.
- For the main session:
  - The permission classifier refused my `auditor_called` call for all eleven tickets. Every "exited 0" stands only on the ticket files.
  - 2b6ddcec (ticket 43) is not in either local markets-data.
  - Ticket 06's first state section still lists seven ids that do not exist; the correction below it gives the real ones.
  - Markets checkout HEAD is 080e5d3, not the tip eec56b1. I grepped at the tip.
- What code cannot hold:
  - that a reviewer did not open what it was told not to
  - the same agent under two run numbers
  - `rests_on` and `--rests-on-none` rest on the caller's word
  - what a live decider opens outside its mailbox
  - whether the follower is alive

Tool calls: Bash 25 (one refused), Read 2. 27 in all, hand-back apart.
