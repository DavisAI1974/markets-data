# Ticket 48's table of trade day 2023-10-02: every stored step line with everything in play at its tick (kept 2026-11-29, thirty-fourth session)

Greg, 2026-11-29: "Let's save the table so we don't keep rebuilding it".

PROVISIONAL. One trade day (6 pm Eastern the evening before to 5 pm Eastern on 2023-10-02). Made from stored files only
(markets-data `root-rows-20231002` at `360fdaa`), by `python3 -m root.research_steps 20231002 --rows <the stored files>
--out <a folder> --row-columns-per-walk 40` on Markets `289c6ce`. Made twice (2026-11-29T22:48:31Z and 23:11:11Z): the
same bytes both times.

| File | Bytes | sha256 |
|---|---|---|
| `research-steps-20231002.parquet` | 69,476,238 | `6909dfd24a90883144553d1e91eaf7b6c4ef8ec20d75d70f19d62d2c5e9e9440` |
| `RESEARCH-STEPS-20231002.json.gz` (the second run's receipt) | 1,630,423 | `1f8c9b1d377708b7448e268998d550878de7b5893c05ba3edb3024967e623857` |
| `run-20231002.log` (the second run's log) | 2,334 | `6a214f4ddd14a7c0a6d045dd002a22ada07ce6112ceb75c22dac481d7b5886b8` |

WHAT IT IS: 45,340 lines, one for each stored step line; 1,656 columns: the step line's own 32 (`step_line.`), the
sheet's row at its tick (`rows.`, 408), every layer the known-at table places at a tick, the facts that still stand at
the step (`standing.`), and 350 afterwards columns (`after.`).

TWO THINGS THAT HOLD FOR ANYONE WHO OPENS IT:
1. THE `after.` COLUMNS ARE KNOWN ONLY AFTERWARDS (`after.steps_left` among them). Nothing under `after.` is ever handed
   to a decider at the instant it decides; it is laid against a call afterwards only.
2. HELD BACK UNSEEN (Greg, 2026-11-29: the work stays on the same 30 minutes until it is nailed): only the lines with
   `step_line.known_received_time_ns` from 1696199400000000000 up to 1696201200000000000 (18:30:00 to 19:00:00 Eastern)
   are read. Put that filter on the file as it is opened; the other lines are the different data for afterwards.

WHY ITS OWN BRANCH and not the trade day's branch: the feeder of the paper test takes every file of the trade day's
folder as a stored layer; this table holds afterwards columns and must never arrive there. Fetch it by name:
`git fetch origin research-steps-20231002`.

The record: markets-data, `tasks/family-research-20261022/research-union-current/paper-trading-20261123/item48-20261129/`.
