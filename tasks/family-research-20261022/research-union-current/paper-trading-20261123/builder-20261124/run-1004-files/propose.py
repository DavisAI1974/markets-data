"""Ticket 44, point 3: PROPOSED known-at entries for the layers no entry names, research trade days 2023-10-02, -03, -17. Places nothing.
Reads layers-3days.json (made by layers.py from planes.git) and the READ-FIRST / column tables extracted to docs/."""
import csv, json, re, fnmatch, collections
OUT = "/home/user/out/b1004"
B = "root-rows-20231017:"
d = json.load(open(f"{OUT}/layers-3days.json"))

def doc(path):
    return open(f"{OUT}/docs/" + path.replace("/", "__")).read().split("\n")

def say(path, line, words=None):
    text = doc(path)[line - 1]
    if words:
        assert words in text, (path, line, words)
        text = words
    return f"{B}{path}:{line}: {text}"

def code(path, line, words):
    text = open("/home/user/wt/b1004/" + path).read().split("\n")[line - 1]
    assert words in text, (path, line, text)
    return f"{path}:{line}: {text.strip()}"

def find(path, words):
    return next(i for i, l in enumerate(open("/home/user/wt/b1004/" + path).read().split("\n"), 1) if words in l)

R36, R37 = "afterwards/README-thirty-sixth-session-research.md", "afterwards/README-thirty-seventh-session-research.md"
FOLDER = {  # folder under afterwards/ -> the sentence that says when its values are known
    "combine": lambda: say(R36, 6, "length counted in seconds, tape trades and ticks, the program's result and the quote's own beside each row"),
    "together": lambda: say(R36, 5, "every `after-ticks-` file holds results"),
    "together-20261130": lambda: say(R37, 3, "Everything here is under `afterwards/` because each file holds something known only later than its tick"),
    "prebirth": lambda: say(R37, 3, "each file holds something known only later than its tick"),
    "prebirth-combine": lambda: say(R37, 3, "each file holds something known only later than its tick"),
    "uncovered-fires": lambda: say(R37, 3, "each file holds something known only later than its tick"),
    "exhaustion-hold": lambda: say(R37, 3, "each file holds something known only later than its tick"),
    "rules-coverage": lambda: say(R37, 3, "each file holds something known only later than its tick"),
    "exhaustion-shapes": lambda: say("afterwards/exhaustion-shapes/README.md", 9, "a trade's length and ending are known only at its end"),
    "research-after": lambda: say("afterwards/research-after/README.md", 23, "EVERY COLUMN HERE IS KNOWN ONLY AFTERWARDS."),
    "research-steps": lambda:  say("afterwards/research-steps/README.md", 11, "THE `after.` COLUMNS ARE KNOWN ONLY AFTERWARDS") + " (the receipt of the run, written when it ends)",
    "research-read": lambda: code("tools/decider/research_read.py", find("tools/decider/research_read.py", "known only afterwards"), "known only afterwards"),
    "stack-start": lambda: say("afterwards/stack-start/README.md", 10),
    "cases-20261225": lambda: say("afterwards/cases-20261225/README.md", 4, "every table here is counted against what came after the tick"),
    "start-run": lambda: say("afterwards/start-run/README.md", 12),
    "layers-L1": lambda: say("afterwards/layers-L1/README.md", 6, "Under `afterwards/` because some columns are known later than the tick"),
}
# (table of columns, the file it speaks of (None: its own column says), column name of the answer)
TABLES = ["afterwards/start-run/columns-by-when-known.csv", "afterwards/layers-L1/research-layers-columns.csv",
          "afterwards/cases-20261225/A/all-three-trade-days/research-cases-columns.csv",
          "afterwards/cases-20261225/price/all-three-trade-days/research-cases-price-columns.csv",
          "afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-columns-move-first-step-move-second-step-rule-opening-hump-start.csv",
          "afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-columns-move-first-step.csv",
          "afterwards/cases-20261225/price/all-three-trade-days/research-cases-starts-columns-hump-start.csv"]
LABELS = []  # (file pattern, column, answer, line in the table, table)
for t in TABLES:
    rd = csv.reader(doc_lines) if False else csv.reader(open(f"{OUT}/docs/" + t.replace("/", "__"), newline=""))
    head = next(rd)
    for row in rd:
        r = dict(zip(head, row))
        pat = r.get("file") or ("research-layers-<day>.parquet" if "layers-L1" in t else "research-cases-<day>.csv")
        LABELS.append((pat, r["column"], r.get("when its value is known") or r.get("known"), rd.line_num, t))

def label(path, column, day):
    name, ymd = path.rsplit("/", 1)[1], day.replace("-", "")
    hits = []
    for pat, col, ans, line, t in LABELS:
        if col != column:
            continue
        p = pat.replace("<trade day>", ymd).replace("<day>", ymd)
        whole = "layers-L1" in t and "/layers-L1/" in "/" + path     # that table speaks of the wide line, the book and the MBO tables together
        if whole or (fnmatch.fnmatch(name, p.rsplit("/", 1)[-1]) and not (("-book" in name) != ("-book" in p) or ("-mbo" in name) != ("-mbo" in p))):
            hits.append((ans, f"{B}{t}:{line}: {column} -- {ans}"))
    answers = {a for a, _ in hits}
    if len(answers) == 1:
        return hits[0]
    return (None, None) if not hits else ("TWO", " || ".join(s for _, s in hits))

# how a label of those tables places a column of a line keyed at a start (the line's own tick is the start tick)
AT_START = ("at the start tick", "known at the start tick", "known at the tick before the first step", "at the tick before the start",
            "read at the tick before the start; known by the start tick", "known at the first step (not at the tick before it)",
            "needs the move's direction (known at the first step)", "known before the first step; later than the tick before it on the moves marked",
            "known at the hump's beginning", "known at the hump's beginning (at or before the read)")

def classify(ans):
    if ans.startswith(AT_START) or ans.startswith("from the moment it became known"):
        if "only afterwards" in ans and "move's first step: its kind" not in ans:
            return "not placed"
        return "at"
    if ans.startswith(("known only afterwards", "only afterwards", "how the run went", "known only at the hump's end", "known from the 200th tick",
                       "at the 200th tick", "known at that exit's own tick", "known at the program's end tick")):
        return "after"
    return "not placed"

cols = collections.defaultdict(dict)   # layer -> column -> (path, day)
days = collections.defaultdict(set)
for day, v in d.items():
    for k, x in v["layers"].items():
        if x["has_entry"] and not x["unnamed"]:
            continue
        days[k].add(day)
        for c in (x["columns"] if x["columns"] else [""]):
            cols[k].setdefault(c, (x["paths"][0], day))

rows = []   # layer, column, trade days, place, sentence
entries, not_placed = [], []
STEPS_AFTER = lambda: code("root/research_steps.py", find("root/research_steps.py", "`after.<layer>.<column>` what the table keeps"), "keeps `afterwards`")
for k in sorted(cols):
    place = {}   # column -> (place, why, entry-key)
    for c, (path, day) in cols[k].items():
        folder = path.split("/")[1]
        name = path.rsplit("/", 1)[1]
        all_cols = cols[k]
        keyed = any(x in all_cols for x in ("trade", "onset_position_on_tape", "position_on_tape", "start_position_on_tape", "after.position_on_tape"))
        if k == "calc-rules_say":
            place[c] = ("beside the rows: known at tick (WAITS ON HIS WORD: kept under afterwards/ until he says)", say(R36, 7, "values known at the tick; kept here until he says how the 32 are used"), "tick-rows")
        elif k == "calc-research_together-found-on":
            place[c] = ("not placed: known at the tick and may sit beside the rows only on his word; where the found-on trade day is later than this one, the choice of columns used later results", say(R36, 5, "`calc-research_together-found-on-<B>-<this day>` holds values known AT THE TICK (another trade day's choice of columns laid on this one) and may sit beside the rows on his word"), None)
        elif k == "research-steps":
            if c.startswith("after."):
                place[c] = ("afterwards", STEPS_AFTER(), "steps-after")
            else:
                place[c] = ("beside: known at the step line's known tick", code("root/research_steps.py", find("root/research_steps.py", "The leakage rule (P2) is proved"), "leakage rule (P2)"), "steps-at")
        elif k.startswith(("research-combine-exceptions-", "research-combine-take-unexplained")):
            place[c] = ("afterwards", code("tools/decider/research_combine.py", find("tools/decider/research_combine.py", "where the base says `other` yet"), "shortest third") + " (which lines these files hold is chosen by how long the trade ran)", "after")
        elif k in ("research-combine-pieces", "research-combine-marks"):
            R = "tools/decider/research_combine.py"
            base = c.replace(" | relative to the trade", "").replace(" (figure)", "")
            placed_word = (c + " (figure)") in all_cols
            if c.startswith("result:") or c in ("ticks_it_went_on", "ticks_to_the_quotes_next_change", "kind_of_ending", "end_row") or c.startswith(("length_", "place_by_", "third")):
                place[c] = ("afterwards", code(R, find(R, "The trade's length is known only at its end"), "known only at its end"), "after")
            elif "first 10 reads" in base:
                place[c] = ("afterwards", code(R, find(R, "P13a  THE PIECES"), "at its start tick") + " (this column is read over the reads AFTER the start: its own name says so)", "after")
            elif placed_word:
                place[c] = ("afterwards", code(R, find(R, "is the number placed in three groups by place"), "WHOLE trade day"), "after")
            else:
                at = "mark_position_on_tape" if k.endswith("marks") else "onset_position_on_tape"
                why = code(R, find(R, "P13a  THE PIECES"), "at its start tick") if not k.endswith("marks") else code(R, find(R, "P13a  THE PIECES"), "at its start tick") + " (the marks table lays the same readings at the mark tick, column mark_position_on_tape)"
                place[c] = (f"beside: known at the line's tick ({at}); the file is kept under afterwards/", why, "at:" + at)
        elif c == "":
            place[c] = ("afterwards", FOLDER[folder]() + " (a text or script file: it has no columns)", "after")
        else:
            ans, why = label(path, c, day)
            if ans is not None:
                got = "not placed" if ans == "TWO" else classify(ans)
                if got == "after":
                    place[c] = ("afterwards", why, "after")
                elif got == "at":
                    at = "onset_position_on_tape" if "onset_position_on_tape" in all_cols else "start_position_on_tape"
                    if "before" in ans and "tick_position_on_tape" in all_cols:
                        at = "tick_position_on_tape"
                    if at in all_cols:
                        place[c] = (f"beside: known at the line's tick ({at}); the file is kept under afterwards/", why, "at:" + at)
                    else:
                        place[c] = ("not placed: known by the start tick but the table holds no tape position to tie it", why, None)
                else:
                    place[c] = ("not placed: the table of columns does not say one tick for it", why, None)
            elif folder in ("research-after",) or name.startswith("after-ticks"):
                place[c] = ("afterwards", FOLDER[folder](), "after")
            elif folder == "stack-start":
                place[c] = ("afterwards", FOLDER[folder](), "after")
            elif keyed:
                place[c] = ("not placed: one line a trade, move, fire or tick that mixes readings known at the tick with later ones, and no record says which this column is", FOLDER[folder](), None)
            else:
                place[c] = ("afterwards", FOLDER[folder](), "after")
    groups = collections.defaultdict(list)
    for c, (p, why, g) in place.items():
        rows.append((k, c, " ".join(sorted(days[k])), p, why))
        if g is None:
            not_placed.append((k, c, p, why))
        else:
            groups[g].append(c)
    for g, names in sorted(groups.items()):
        whole = len(names) == len(place)
        columns = "ALL" if whole else {"names": names}
        why = sorted({place[c][1] for c in names})
        shown = why[0] if len(why) == 1 else f"{len(why)} sentences, one a column, in known-at-entries-proposed.csv; the first: {why[0]}"
        e = dict(layer=k, columns=columns, kind="afterwards", time=None, pos=None, strict=False, via_rows=False, note="PROPOSED, not placed", shown_by=shown)
        if g == "tick-rows":
            e.update(kind="tick", time="received_time_ns", pos="position_on_tape", note="PROPOSED; waits on his word (kept under afterwards/ until he says)")
        elif g == "steps-at":
            e.update(kind="known", time="step_line.known_received_time_ns", pos="step_line.known_position")
        elif g.startswith("at:"):
            e.update(kind="tick", time=None, pos=g[3:], via_rows=True, note="PROPOSED; the file is stored under afterwards/: moving these columns into a packet is a decision")
        entries.append(e)

json.dump({"what": "PROPOSED known-at entries (tools/kgraph/known_at.py form) for ticket 44; NOTHING IS PLACED. Trade days 2023-10-02, -03, -17 only.",
           "entries": entries, "not_placed": [dict(layer=a, column=b, why=c, sentence=e) for a, b, c, e in not_placed]},
          open(f"{OUT}/known-at-entries-proposed.json", "w"), indent=1)
with open(f"{OUT}/known-at-entries-proposed.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["layer", "column", "trade_days", "proposed_place", "sentence_it_rests_on (file:line: words)"])
    w.writerows(rows)

def bucket(p):
    return "not placed" if p.startswith("not placed") else "afterwards" if p == "afterwards" else "beside"
for day in d:
    mine = [r for r in rows if day in r[2].split() and r[1] in (d[day]["layers"].get(r[0], {}).get("columns") or [""])]
    c = collections.Counter(bucket(r[3]) for r in mine)
    lay = collections.defaultdict(set)
    for r in mine:
        lay[r[0]].add(bucket(r[3]))
    lc = collections.Counter(next(iter(s)) if len(s) == 1 else "mixed" for s in lay.values())
    print(day, "layers", len(lay), dict(lc), "columns", sum(1 for r in mine if r[1]), dict(collections.Counter(bucket(r[3]) for r in mine if r[1])))
print("union layers", len(cols), "rows", len(rows), "entries", len(entries), "not placed", len(not_placed))
print(collections.Counter((r[0] if not r[0].startswith("research-cases-starts") else "starts") for r in rows if r[3].startswith("not placed")))
