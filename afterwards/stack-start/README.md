# `afterwards/stack-start/`: THE STACKING FOR THE JOB START, trade day 2023-10-17 (placed 2026-12-25, thirty-ninth session)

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
third bases, what is still unexplained) ARE IN THIS FOLDER, under `all-three-trade-days/`. The three tables `stack-readings-six-pairs-*` were written by the program as CSV (541 to 651 MB each) and are
kept as parquet with the same text in every cell (every column text; one was read back and compared cell by cell).

WHAT IT SAYS: the one research file, markets-data `tasks/family-research-20261022/research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md`, entry "ST-06 MADE AGAIN".
NOT MADE AGAIN YET: the same stacking for the job DIRECTION.

| file | bytes | sha256 |
|---|---|---|
| `afterwards/stack-start/stack-base-run_of_the_best_ask-20231017-start-slice0of1.csv` | 11588 | `403ea3526317b075a74cb659cfeede41b82ac4aa3afe740c1f12a7f3c90f91a5` |
| `afterwards/stack-start/stack-base-run_of_the_best_bid-20231017-start-slice0of1.csv` | 12194 | `9aac48b4682a56a7d42f88f9dcaccc1d895cadfcfb90db75d02f90c1f655baba` |
| `afterwards/stack-start/stack-base-trade_leg-20231017-start-slice0of1.csv` | 13441 | `7c8a24c77b739f8acbed30f814a4a978889f2ab01c1660951d98d39bc054457b` |
| `afterwards/stack-start/stack-exceptions-run_of_the_best_ask-20231017-start-slice0of1.parquet` | 101361 | `666d1510367db146d8910916c41dfcf117a316510e6006b03e795dc48c18ecf0` |
| `afterwards/stack-start/stack-exceptions-run_of_the_best_bid-20231017-start-slice0of1.parquet` | 79762 | `8b3776c175d5eec38f79707c51ff8fcbf589a6ab761b8435da6d74ecd56da118` |
| `afterwards/stack-start/stack-exceptions-trade_leg-20231017-start-slice0of1.parquet` | 1274555 | `1c857024d7488c77682759718f8ad03e1d50b45ba26abea5dfeb1e7c85cb66ba` |
| `afterwards/stack-start/stack-left-out-run_of_the_best_ask-20231017-start-slice0of1.csv` | 63198 | `d4f61285061e6aa8c2efb31585555f434f2d8bb555df2df9a0f0965548bdecff` |
| `afterwards/stack-start/stack-left-out-run_of_the_best_bid-20231017-start-slice0of1.csv` | 67299 | `6b4df6c1de44aeab9c4e84a4ac162c72c92c798f9ee9178cef197e6f6a2a065a` |
| `afterwards/stack-start/stack-left-out-trade_leg-20231017-start-slice0of1.csv` | 21611 | `9811bff266507b08bb2817e898008634b556d4fb4532066db47bee52e0678e2c` |
| `afterwards/stack-start/stack-readings-run_of_the_best_ask-20231017-start-slice0of1.json` | 9150908 | `8678e0908ae83e667856fe1368f9b06eaefa30f7501e7416669d101da433fe98` |
| `afterwards/stack-start/stack-readings-run_of_the_best_bid-20231017-start-slice0of1.json` | 9136325 | `40d5ac3a3964a30f6a3e8917d0fefa9f486ea344ca6e0c930fb2825510f4be2d` |
| `afterwards/stack-start/stack-readings-trade_leg-20231017-start-slice0of1.json` | 9150974 | `17f6af5c40082169b7049992d534b49494c08d9ad026fc578c74c86472238c75` |
| `afterwards/stack-start/stack-second-run_of_the_best_ask-20231017-start-slice0of1.parquet` | 25714659 | `dfdc8e61acfd273a539146ad6b463e84bcc82cad4faaa05eaec870c78e8e4fbc` |
| `afterwards/stack-start/stack-second-run_of_the_best_bid-20231017-start-slice0of1.parquet` | 25563147 | `99401d27bd16725dc0beef708c86cb0d6fdcdf46046bdc8caf7da0e56f0d6be4` |
| `afterwards/stack-start/stack-second-trade_leg-20231017-start-slice0of1.parquet` | 26448463 | `b24874d24a460d32c2443f591c59b09fb0bf7e12e2b81ff08e834313272d7880` |
| `afterwards/stack-start/stack-slid-run_of_the_best_ask-20231017-start-slice0of1.csv` | 3105147 | `f74b0c8819fd5bc6ef3c59eb8a76a8e5548e0873dccc86f223170eaab87a00d8` |
| `afterwards/stack-start/stack-slid-run_of_the_best_bid-20231017-start-slice0of1.csv` | 3087822 | `39be3fb9fe1e3ade811ff7aedaaa4eaa7bf4121c7f9b81f997090c950977961b` |
| `afterwards/stack-start/stack-slid-trade_leg-20231017-start-slice0of1.csv` | 3847624 | `aa01da8c93522e09200e3fd80d6c77fa5ab8b1ba08a2ed9b72717a799c703d97` |
| `afterwards/stack-start/all-three-trade-days/stack-cells-run_of_the_best_ask-start.parquet` | 35787767 | `05be21194f607b2fc5a8d7fa2d9e55c7e5f417fe4221ef5d1662b61d4722ced7` |
| `afterwards/stack-start/all-three-trade-days/stack-cells-run_of_the_best_bid-start.parquet` | 35667744 | `1c1c77cb9b9c8178cc64d01d6c0d6c22fb31f8d14da05668aee16d1540792bc9` |
| `afterwards/stack-start/all-three-trade-days/stack-cells-trade_leg-start.parquet` | 40593047 | `df0ddeec72e96df79e79f964074911d2a8497ab6d228fb8567d1ed562115aad7` |
| `afterwards/stack-start/all-three-trade-days/stack-exceptions-all-run_of_the_best_ask-start.csv` | 10991350 | `c05ac708af1846dfe5d23bf152d3810748c925981979d617edeef8ad2f2bb153` |
| `afterwards/stack-start/all-three-trade-days/stack-exceptions-all-run_of_the_best_bid-start.csv` | 11118127 | `73ae80834c2b2586125622ab83d301ba4b8024ec1f82055de42b4f34153fb4e2` |
| `afterwards/stack-start/all-three-trade-days/stack-exceptions-all-trade_leg-start.csv` | 10424327 | `8310b89dab101f165c391bbcfc91649e0d35222069ac1775dcc673e40fd133cd` |
| `afterwards/stack-start/all-three-trade-days/stack-exceptions-moved-by-run_of_the_best_ask-start.parquet` | 1117314 | `9a5d27c451bd172b76844dedaf07688ec93a787a9d6d150800e129925060d5e4` |
| `afterwards/stack-start/all-three-trade-days/stack-exceptions-moved-by-run_of_the_best_bid-start.parquet` | 1097505 | `6419aa3502e338e282b58752fe8bded767fcb2cbdea0bc5ee89fc860f83254ce` |
| `afterwards/stack-start/all-three-trade-days/stack-exceptions-moved-by-trade_leg-start.parquet` | 6762540 | `4d578d254f47e787e8c39c75cf63ea83cc6363fced1d7c8e3c9a3362390f63fe` |
| `afterwards/stack-start/all-three-trade-days/stack-set-aside-run_of_the_best_ask-start.csv` | 117456 | `122a8cf4e2eb65e57e64b5d42b3dcc9a69496a2dee9901c00788b823e81e5124` |
| `afterwards/stack-start/all-three-trade-days/stack-set-aside-run_of_the_best_bid-start.csv` | 117456 | `122a8cf4e2eb65e57e64b5d42b3dcc9a69496a2dee9901c00788b823e81e5124` |
| `afterwards/stack-start/all-three-trade-days/stack-set-aside-trade_leg-start.csv` | 117456 | `122a8cf4e2eb65e57e64b5d42b3dcc9a69496a2dee9901c00788b823e81e5124` |
| `afterwards/stack-start/all-three-trade-days/stack-still-unexplained-run_of_the_best_ask-start.csv` | 9991354 | `b4b6b9548e243082aa67f76857dd7d81580f8c7b60bd474b3eeccd38a53d2d9e` |
| `afterwards/stack-start/all-three-trade-days/stack-still-unexplained-run_of_the_best_bid-start.csv` | 10242095 | `f8e9872cd3b5a73baacb8f7774b7738f80210db4a22b77b74323bc3089feaefe` |
| `afterwards/stack-start/all-three-trade-days/stack-still-unexplained-trade_leg-start.csv` | 5030417 | `b03555993d5f3b3661fa92680c3dbf12f8da14ddffb89fcf90ddf0aa6246211a` |
| `afterwards/stack-start/all-three-trade-days/stack-third-bases-run_of_the_best_ask-start.json` | 12021578 | `812a0f4a3da21ae12b954ba637abc0e174bd8ca8b62dd821dec9b6ab14b4fe59` |
| `afterwards/stack-start/all-three-trade-days/stack-third-bases-run_of_the_best_bid-start.json` | 11017526 | `0442a479c92c5f47a89dc8911e9392f2af0ef3038103b49bc49558f19ff5962c` |
| `afterwards/stack-start/all-three-trade-days/stack-third-bases-trade_leg-start.json` | 20299126 | `3ecd0d431f616badb933ae4e0f3fdabc7aa9752c20ea87d7a921c5cc43a738ee` |
| `afterwards/stack-start/all-three-trade-days/stack-third-bases-facts-run_of_the_best_ask-start.csv` | 23507617 | `de7eee7e9f510683b814bf23554c7b8d864d520ab71c237f9195f666c235fc4f` |
| `afterwards/stack-start/all-three-trade-days/stack-third-bases-facts-run_of_the_best_bid-start.csv` | 20175255 | `6d0a9da9553af236de0de8f9d67bbdeac4643ff72d7323bca6b11ca9367b3c16` |
| `afterwards/stack-start/all-three-trade-days/stack-third-bases-facts-trade_leg-start.csv` | 60509569 | `b9eb6e0aef08763c845a711db08568fa8454dceac6cf04d4b4d80d4f9498fcb9` |
| `afterwards/stack-start/all-three-trade-days/stack-readings-six-pairs-run_of_the_best_ask-start.parquet` | 3762715 | `725af530f94495e46a09e28d74231b52df94170cdbd3ec15aed582892b5a5395` |
| `afterwards/stack-start/all-three-trade-days/stack-readings-six-pairs-run_of_the_best_bid-start.parquet` | 3742298 | `1b84c4d5083236a6cab9d3b9fa3db0d7eb7429009a569aa6e1850bf263941430` |
| `afterwards/stack-start/all-three-trade-days/stack-readings-six-pairs-trade_leg-start.parquet` | 4433596 | `427ab9706586759b612f5a2e588be5ea7a4a22af7d533226d1cdda5630a19cf9` |
| `afterwards/stack-start/all-three-trade-days/run-script.sh` | 1475 | `8a1940718c876b982cf3670ceab063ee6bb395d28921ff3978aa257fb5d54716` |
| `afterwards/stack-start/all-three-trade-days/run-printout.txt` | 7473 | `d363aef906f0ba4dd23f9b45cd36a51d3bb7e5f58beb5afdbb29f16879566cea` |
| `afterwards/stack-start/all-three-trade-days/main-session-read-20261225.txt` | 6661 | `66a80def2f481503c49bc384271d8fca4aabeaff03012db1c577918fafc21d2f` |
