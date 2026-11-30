# The columns added to the sheet of trade day 2023-10-17: what is known only afterwards, one line a tick (made 2026-11-30, thirty-sixth session)

Greg, 2026-11-30: "Can't we use the excel sheet as the table and just add columns?"

PROVISIONAL. One trade day (18:00 Eastern the evening before to 17:00 Eastern on 2023-10-17). Made from stored files only
(markets-data `root-rows-20231017` at `733442a`) by `python3 -m root.research_after 20231017 --rows <the stored files> --out <a folder outside them> --expect-rows 845246`
on Markets `df89b8d`. Nothing went through the engine or the tape.

WHAT IT IS: 845246 lines, one for each tick the rows gate passes, in the sheet's own order, one file for each sheet part
(joined to the sheet by `after.position_on_tape`, not by row number). 14 columns, every one beginning `after.`: for the best bid
and the best ask each, the direction of the quote's NEXT change, its received time and the ticks between; and for each
run of that quote in progress at the tick, whether its next stored line is a step or its end.

| File | Bytes | sha256 |
|---|---|---|
| `after-ticks-20231017-part000.parquet` | 2309188 | `e50df2724667dd8d6450dda8958611b88c2bc3ca525b7e605e323f76f4fe9617` |
| `after-ticks-20231017-part001.parquet` | 2484806 | `5960837803ebd3e04e44772a24e13e81ade2923c8a257cb594b7c9d62f98bb4d` |
| `after-ticks-20231017-part002.parquet` | 2414863 | `512c0b665675d8a908290b3bd62a135e2eb75fd17cb2b8c719fa85d1554a39cf` |
| `after-ticks-20231017-part003.parquet` | 708093 | `c2bbb54a2c6443a0804ded19f2c2553447a1e8671cf9ffa2fb8bd172f6d19ca3` |
| `after-ticks-RECEIPT-20231017.json` | 2029 | `5b535f488b83cb8e508db171cec83ea5f11ab3056bc6159c6fcdd6e3174b0871` |
| `run-research-after-20231017.log` | 126 | `70b2029af40525dc8769f738df9426b87b096d5bd17d94bcd171ded0f041744f` |

EVERY COLUMN HERE IS KNOWN ONLY AFTERWARDS. Nothing of it is ever handed to a decider; it is laid against what stood at a tick,
afterwards only. WHY ITS OWN BRANCH and never the trade day's folder or branch: the paper test's feeder takes every file of the trade
day's folder as a stored layer (and refuses by name any file beginning `after-ticks-`). Fetch it by name: `git fetch origin research-after-20231017`.
