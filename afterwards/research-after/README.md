# The columns added to the sheet of trade day 2023-10-03: what is known only afterwards, one line a tick (made 2026-11-30, thirty-sixth session)

Greg, 2026-11-30: "Can't we use the excel sheet as the table and just add columns?"

PROVISIONAL. One trade day (18:00 Eastern the evening before to 17:00 Eastern on 2023-10-03). Made from stored files only
(markets-data `root-rows-20231003` at `c8a0b75`) by `python3 -m root.research_after 20231003 --rows <the stored files> --out <a folder outside them> --expect-rows 878671`
on Markets `df89b8d`. Nothing went through the engine or the tape.

WHAT IT IS: 878671 lines, one for each tick the rows gate passes, in the sheet's own order, one file for each sheet part
(joined to the sheet by `after.position_on_tape`, not by row number). 14 columns, every one beginning `after.`: for the best bid
and the best ask each, the direction of the quote's NEXT change, its received time and the ticks between; and for each
run of that quote in progress at the tick, whether its next stored line is a step or its end.

| File | Bytes | sha256 |
|---|---|---|
| `after-ticks-20231003-part000.parquet` | 2241070 | `bcb5c8002d360058fcb7ced676364b1e81ca022392cb429d9df08130efa00045` |
| `after-ticks-20231003-part001.parquet` | 2203690 | `cde1ba2d6c7d4b51dd35a44edc24e3af74a37571ea957166b027de94aa4d6622` |
| `after-ticks-20231003-part002.parquet` | 2489160 | `7019bea5d21aa8f3b0ed34424b72ea32b989c2bf70833e27991b945cc9594988` |
| `after-ticks-20231003-part003.parquet` | 1121600 | `61d8c450f532eb6e3a9a8672de84d96b5519be6c907342d592bdf1646e3bbdeb` |
| `after-ticks-RECEIPT-20231003.json` | 2030 | `9f4a4e65c7d340a3467ee16a1bead6d983fc3afb8b5d673cf240aa706e249798` |
| `run-research-after-20231003.log` | 126 | `c32300f172c6e90acc1cb4090170ede5db9564595236816a8549bd26e1b21e0f` |

EVERY COLUMN HERE IS KNOWN ONLY AFTERWARDS. Nothing of it is ever handed to a decider; it is laid against what stood at a tick,
afterwards only. WHY ITS OWN BRANCH and never the trade day's folder or branch: the paper test's feeder takes every file of the trade
day's folder as a stored layer (and refuses by name any file beginning `after-ticks-`). Fetch it by name: `git fetch origin research-after-20231003`.
