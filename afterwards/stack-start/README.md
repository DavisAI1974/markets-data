# `afterwards/stack-start/`: THE STACKING FOR THE JOB START, trade day 2023-10-02 (placed 2026-12-25, thirty-ninth session)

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
| `afterwards/stack-start/stack-base-run_of_the_best_ask-20231002-start-slice0of1.csv` | 11570 | `561c3680cbe5099bd448d9df9f49b46b9068bedf489d2c51a60a6e77fdde2477` |
| `afterwards/stack-start/stack-base-run_of_the_best_bid-20231002-start-slice0of1.csv` | 11759 | `ed123e4527adf0780a89b9a47d4ac326d8c32025d89f81b4444d7b8f7a280260` |
| `afterwards/stack-start/stack-base-trade_leg-20231002-start-slice0of1.csv` | 13266 | `d6ea2a91b26e0ebeef4467ed9b418ad3b5def28120ed3585905d193a38eb86ff` |
| `afterwards/stack-start/stack-exceptions-run_of_the_best_ask-20231002-start-slice0of1.parquet` | 110473 | `4b9d44c0302d89875cacaa2a73a03c3613b9a1019e9f9139b5f156bd5de2464f` |
| `afterwards/stack-start/stack-exceptions-run_of_the_best_bid-20231002-start-slice0of1.parquet` | 125240 | `b89830fd57f2aad844a69594b47e1b1008e673eac45ad673d859ab860597b622` |
| `afterwards/stack-start/stack-exceptions-trade_leg-20231002-start-slice0of1.parquet` | 494713 | `5de19f7e383d7a52e2d61e4a99cb3c1e4928ce8ef0be510b4ff5794c092e8cf2` |
| `afterwards/stack-start/stack-left-out-run_of_the_best_ask-20231002-start-slice0of1.csv` | 63517 | `2008b98ef4edf0d9260d92de6a8a3f9c375097c7847454246a00bbc61757a1c1` |
| `afterwards/stack-start/stack-left-out-run_of_the_best_bid-20231002-start-slice0of1.csv` | 62731 | `f287e6a5452a6ae6f31c2dd1e6ba41bb3cbe0f990f1c04165dbc620b02ca1bde` |
| `afterwards/stack-start/stack-left-out-trade_leg-20231002-start-slice0of1.csv` | 24885 | `52d50ede1c7180a3bd589b4e701115346a4527c4e5947ab8fdec42f7ef7b954a` |
| `afterwards/stack-start/stack-readings-run_of_the_best_ask-20231002-start-slice0of1.json` | 7896140 | `ed6ddbae9f3e8e13e9421fe991ac585f91adf78b18ba5396ad081598baa9f2b2` |
| `afterwards/stack-start/stack-readings-run_of_the_best_bid-20231002-start-slice0of1.json` | 7881561 | `1d7d915e1bfb75707950da530ffc7198c9295aeec9188a7e60dd28d8fd2bbd08` |
| `afterwards/stack-start/stack-readings-trade_leg-20231002-start-slice0of1.json` | 7881595 | `a33fd807a912548b4b18e2fc4be56793bdf0959df62b09bafde15e48201fa8ad` |
| `afterwards/stack-start/stack-second-run_of_the_best_ask-20231002-start-slice0of1.parquet` | 20278832 | `f4d470b49982a491c79fdc241110901f1c31dff5e56074e6ab3345b1cbf0d26e` |
| `afterwards/stack-start/stack-second-run_of_the_best_bid-20231002-start-slice0of1.parquet` | 19384688 | `14c1d5541fd4d776bd1f53564ee592c2b93462a436aeb20b6ff5f8f923b2cdc1` |
| `afterwards/stack-start/stack-second-trade_leg-20231002-start-slice0of1.parquet` | 22765372 | `c180c5a24cc80285ae892e23c73c994d77e63d298aa610f878e2113c67dbc2a4` |
| `afterwards/stack-start/stack-slid-run_of_the_best_ask-20231002-start-slice0of1.csv` | 2675678 | `6aa21fb1759f348be5198feb866a295e575e476cba89f7e3d17f10dd500ee685` |
| `afterwards/stack-start/stack-slid-run_of_the_best_bid-20231002-start-slice0of1.csv` | 2679099 | `84e6872145065494ee302c8ad80746578c9473a7ed8a2c1f9b38bec32596425f` |
| `afterwards/stack-start/stack-slid-trade_leg-20231002-start-slice0of1.csv` | 3230717 | `106799918611278eae24fe297b4f4d8079910139b034baffef13e55e9fc00c67` |
