"""The main session's own: the header of the first paper run as a table a person can read, ONE ROW A STACK, IN THE ORDER OF THE FILE
OF STACKS (no order by a figure: nothing is ranked), both readings side by side. It reads the run's header.json only and adds no
figure of its own. argv: the run's folder, the file to write."""
import json, sys
from pathlib import Path
h = json.loads((Path(sys.argv[1]) / "header.json").read_text())
num = lambda v: f"{v:g}"
L = ["# The first paper run, stack by stack (trade day 2023-10-02; the 86 stacks traded at the tick by the feed alone)", "",
     "One row a stack, IN THE ORDER OF THE FILE OF STACKS: nothing is ranked and no stack is named over another. Every figure is the run's own",
     "(`run-1/header.json`), in price steps ($0.001 is one step), GROSS: no fee, no fill, no cost, no mid price. BOTH READINGS SIDE BY SIDE:",
     "(i) own = the own-side quote at the close less the own-side quote at the origin; (ii) across = the same less the gap at the origin.",
     "`cl` is the closed trades alone, `m` with the mark of a trade still open at the trade day's end. THE STACKS ARE FITTED: they were reached",
     "after sums of this same trade day were seen; a row here says nothing of a trade day a stack was not fitted to. Provisional.", "",
     "| stack | where it comes from | lines offered | passing | passing while a trade was open | passed over by `prove` | trades | closed | open | (i) own cl | (i) own m | (ii) across cl | (ii) across m |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for s in h["stacks"]:
    L.append(f"| {s['stack']} | {s['why']} | {s['lines_offered']} | {s['passing']} | {s['passing_while_a_trade_was_open']} | {s['passed_over_by_prove']} | {s['trades']} | "
             f"{s['closed']} | {s['open']} | {num(s['sum_own'])} | {num(s['sum_own_with_the_open_mark'])} | {num(s['sum_across'])} | {num(s['sum_across_with_the_open_mark'])} |")
L += ["", "## What each stack is, in words (the same order)", ""]
for s in h["stacks"]:
    L.append(f"- **{s['stack']}**: {s['said']}")
Path(sys.argv[2]).write_text("\n".join(L) + "\n", encoding="utf8")
print("rows:", len(h["stacks"]))
