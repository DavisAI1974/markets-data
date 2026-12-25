# `afterwards/stack-start/`: THE STACKING FOR THE JOB START, trade day 2023-10-03 (placed 2026-12-25, thirty-ninth session)

WHAT IT IS: for every stored move of the trade day (trade legs, runs of the best bid, runs of the best ask; the START run of `afterwards/start-run/`), each base
reading with every other reading laid on it as a second piece, on the two comparisons "took a second step against over at its first step" and "took a third step
against stopped at two"; the exceptions of each base; the same counting on results slid along the trade day by a quarter, a half and three quarters (the guard).
PROVISIONAL AND GROSS; each trade day its own; nothing pooled or ranked. Made by Markets `tools/decider/research_layers_stack.py` at commit `d7fe0a7` (the mend
of the key fields: a field that names the move is never laid as a reading; reviewer 920's points A to D), from the START run, nine heavy steps and three merges,
every one exit 0 (the script and its printout are kept beside the tables of the three trade days together).

WHY IT IS UNDER `afterwards/`: its lines are keyed by the move and counted against what the move did after its first step, which is known only later than the
tick. The test's feed never reads `afterwards/`. Nothing here is handed to a decider.

THIS TRADE DAY'S FILES (one set for each kind of move): `stack-base-*` (each base alone), `stack-second-*` (a base with a reading), `stack-exceptions-*`,
`stack-slid-*` (the guard), `stack-readings-*` (what was laid and what was set aside by rule), `stack-left-out-*` (every line left out, with its reason).
THE TABLES OF THE THREE TRADE DAYS TOGETHER (the cells, all exceptions and what moves each, the readings on all six pairs of trade days with the slid counts, the
third bases, what is still unexplained) are on the branch `root-rows-20231017`, `afterwards/stack-start/all-three-trade-days/` (they are made from the three trade days together and are kept once). The three tables `stack-readings-six-pairs-*` were written by the program as CSV (541 to 651 MB each) and are
kept as parquet with the same text in every cell (every column text; one was read back and compared cell by cell).

WHAT IT SAYS: the one research file, markets-data `tasks/family-research-20261022/research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md`, entry "ST-06 MADE AGAIN".
NOT MADE AGAIN YET: the same stacking for the job DIRECTION.

| file | bytes | sha256 |
|---|---|---|
| `afterwards/stack-start/stack-base-run_of_the_best_ask-20231003-start-slice0of1.csv` | 11757 | `c8eb8fa583ea59c8388aecef7484c0e132d594a06807a1249e79625f825bb7e1` |
| `afterwards/stack-start/stack-base-run_of_the_best_bid-20231003-start-slice0of1.csv` | 11374 | `77f067c6e5c86f77fa37456601702f0922081653640281c2f116a619f4d03c68` |
| `afterwards/stack-start/stack-base-trade_leg-20231003-start-slice0of1.csv` | 13290 | `ffbf7799b8257dd384a45280242125ad304f5480efa077a96426e71de5df1b36` |
| `afterwards/stack-start/stack-exceptions-run_of_the_best_ask-20231003-start-slice0of1.parquet` | 46715 | `58887e7a4d2ed6bfe8616327d9c9cfaecddf448d135bf566e81006c185daaf61` |
| `afterwards/stack-start/stack-exceptions-run_of_the_best_bid-20231003-start-slice0of1.parquet` | 50651 | `f660843b1aa4ee19cc7670e19861b1bdef10bde769458356e6708224a15ebce6` |
| `afterwards/stack-start/stack-exceptions-trade_leg-20231003-start-slice0of1.parquet` | 174457 | `382235b9ca8658af0e285fe5cdd95f2198095692e6f87a13c7557d6824e6ada4` |
| `afterwards/stack-start/stack-left-out-run_of_the_best_ask-20231003-start-slice0of1.csv` | 70692 | `360f333cc9157e204c7f330fb115f8306c88e380599fedad075b4b4023598993` |
| `afterwards/stack-start/stack-left-out-run_of_the_best_bid-20231003-start-slice0of1.csv` | 70381 | `fbae0b104ab1eea5a91247704e95458d03a8d305d755811b127950fb609d1a75` |
| `afterwards/stack-start/stack-left-out-trade_leg-20231003-start-slice0of1.csv` | 28958 | `dfcca43323ee340ae0009a0128806fac2e0a8de225485afe47b0b50a2fdb1041` |
| `afterwards/stack-start/stack-readings-run_of_the_best_ask-20231003-start-slice0of1.json` | 7983653 | `8ff45d36352f737735d9b442e1b261c4fd12f5c40b4cb1f8161f2df2ec475dff` |
| `afterwards/stack-start/stack-readings-run_of_the_best_bid-20231003-start-slice0of1.json` | 7983649 | `8cc93ab53730d6947786ff3080c1174142ce45a4cd6e3ef9020c37599fe1078e` |
| `afterwards/stack-start/stack-readings-trade_leg-20231003-start-slice0of1.json` | 7983709 | `94432767e3e6df963c98f9cb5b2e596439a64a4e5bac8ca84c50a7d4a4af7330` |
| `afterwards/stack-start/stack-second-run_of_the_best_ask-20231003-start-slice0of1.parquet` | 19656159 | `0cd0d9743839a83a67f898b50397d7e8332d5e89a52750b084b764bd7e3aa269` |
| `afterwards/stack-start/stack-second-run_of_the_best_bid-20231003-start-slice0of1.parquet` | 19350240 | `af6d1a1c33304a49374ab120207625f8ba22b51aa7711e3326fdaf6537a6ba61` |
| `afterwards/stack-start/stack-second-trade_leg-20231003-start-slice0of1.parquet` | 22733181 | `e32d8d97990e861db78ffa61298adb9ceb232f9cafed1cb423f24e1c61c62d28` |
| `afterwards/stack-start/stack-slid-run_of_the_best_ask-20231003-start-slice0of1.csv` | 2700950 | `9f229324671cdfea4dd5fafb4d80c00647ec0dac48e4bd20ce9189d0f616835e` |
| `afterwards/stack-start/stack-slid-run_of_the_best_bid-20231003-start-slice0of1.csv` | 2695411 | `d27388ab8789376233cc4f3f5baf31df33c15f0ac348ae63e38f5479699aa872` |
| `afterwards/stack-start/stack-slid-trade_leg-20231003-start-slice0of1.csv` | 3253415 | `5f99db0d7015678724a10d74585e497949aec2dcd183aea2f71d6fc8bc93ad5e` |
