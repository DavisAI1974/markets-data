# Ticket 48's table of trade day 2023-10-03: every stored step line with everything in play at its tick (made and kept 2026-11-30, thirty-fifth session)

Greg, 2026-11-30: "We should be looking at the whole day to do the research and probably all 4 days"; then "Do 1": the research
reads trade days 2023-10-02, 2023-10-03 and 2023-10-17; trade day 2023-10-18 is kept unseen as the test and has no table.

PROVISIONAL. One trade day (6 pm Eastern the evening before to 5 pm Eastern). Made from stored files only (markets-data
`root-rows-20231003`), by `python3 -m root.research_steps 20231003 --rows <the stored files> --out <a folder> --row-columns-per-walk 40`
on Markets `6391084`, as the table of 2023-10-02 was (markets-data `research-steps-20231002`, `c373dcb`).
`research-steps-20231003.parquet`: 73785365 bytes, sha256 `4276b0639dda699e5b052a7687d8e112e548482f615e30801b46f8c0cecfa1c6`. Its log and receipt are beside it.

THE `after.` COLUMNS ARE KNOWN ONLY AFTERWARDS: nothing under `after.` is ever handed to a decider. On its own branch for the
same reason as the first: the paper test's feeder takes every file of a trade day's folder as a stored layer.
