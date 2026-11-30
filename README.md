# The columns added to the sheet of trade day 2023-10-02: what is known only afterwards, one line a tick (made 2026-11-30, thirty-sixth session)

Greg, 2026-11-30: "Can't we use the excel sheet as the table and just add columns?"

PROVISIONAL. One trade day (18:00 Eastern the evening before to 17:00 Eastern on 2023-10-02). Made from stored files only
(markets-data `root-rows-20231002` at `360fdaa`) by `python3 -m root.research_after 20231002 --rows <the stored files> --out <a folder outside them> --expect-rows 819783`
on Markets `df89b8d`. Nothing went through the engine or the tape.

WHAT IT IS: 819783 lines, one for each tick the rows gate passes, in the sheet's own order, one file for each sheet part
(joined to the sheet by `after.position_on_tape`, not by row number). 14 columns, every one beginning `after.`: for the best bid
and the best ask each, the direction of the quote's NEXT change, its received time and the ticks between; and for each
run of that quote in progress at the tick, whether its next stored line is a step or its end.

| File | Bytes | sha256 |
|---|---|---|
| `after-ticks-20231002-part000.parquet` | 2508690 | `fb760c69dcd5a9251e9af711e008e22733b533f34873791f57c13781306d998d` |
| `after-ticks-20231002-part001.parquet` | 2127314 | `e5591c2eb002a40a2e4d85817c008db90a2d006d4916e954e5ad7ebe98c01a16` |
| `after-ticks-20231002-part002.parquet` | 2170462 | `111e894d6c54bec3250cd0975da29668bcd553485503ebeab6867efb4646f668` |
| `after-ticks-20231002-part003.parquet` | 335684 | `f70f5e47bb97c0168dbbb1c39dc8b3d1dd855f56afffb63928a6d034a65826b2` |
| `after-ticks-RECEIPT-20231002.json` | 2029 | `aca1f169817068757ad0d58d9122c0897b6edcdb9e306e0b7379c30560cdc57c` |
| `run-research-after-20231002.log` | 126 | `42be17d3524e9c4d6051cc6d2e04ad3fcbfeaaa12df1d394287c64c271b71762` |

EVERY COLUMN HERE IS KNOWN ONLY AFTERWARDS. Nothing of it is ever handed to a decider; it is laid against what stood at a tick,
afterwards only. WHY ITS OWN BRANCH and never the trade day's folder or branch: the paper test's feeder takes every file of the trade
day's folder as a stored layer (and refuses by name any file beginning `after-ticks-`). Fetch it by name: `git fetch origin research-after-20231002`.
