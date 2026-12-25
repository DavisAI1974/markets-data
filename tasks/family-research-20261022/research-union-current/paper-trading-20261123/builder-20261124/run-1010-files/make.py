"""Builder run 1010: the proposed known-at entries, the table beside them, R3's table, the known-at-tick list, and the block for
tools/kgraph/known_at.py. Reads layers-3days.json (made by layers.py from planes.git), builder 1004's proposal, the unpacked daily
files of the three research trade days and the platform's rule files. Writes only under /home/user/out/b1010/."""
import collections, csv, glob, gzip, json, re, sys
from pathlib import Path

WT = Path("/home/user/wt/b1010")
PF = Path("/home/user/paper-trading-platform")
OUT = Path("/home/user/out/b1010")
ROWS = Path("/home/user/out/rows/20231017/afterwards")
BR = "root-rows-20231017:afterwards/"
B1004 = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/builder-20261124/run-1004-files")
DATE, RUN = "2026-12-25", "builder run 1010"

cat = json.load(open(OUT / "layers-3days.json"))
U, DAYS_OF, PATH = {}, collections.defaultdict(list), collections.defaultdict(set)
for day, v in cat.items():
    for k, x in v["layers"].items():
        if x["has_entry"]:
            continue
        assert all(p.startswith("afterwards/") for p in x["paths"]), (k, x["paths"])
        U.setdefault(k, [])
        U[k] += [c for c in x["columns"] if c not in U[k]]
        DAYS_OF[k].append(day)
        PATH[k] |= {p for p in x["paths"]}

old = json.load(gzip.open(B1004 / "known-at-entries-proposed.json.gz", "rt"))["entries"]
EXC = {}                                             # R2: layer -> 1004's in-packet entry, kept exactly
for e in old:
    if e["kind"] in ("tick", "known") and (e["layer"].startswith("research-cases") or e["layer"] == "research-steps"):
        EXC[e["layer"]] = dict(kind=e["kind"], time=e["time"], pos=e["pos"], via_rows=e["via_rows"], names=e["columns"]["names"])
assert len(EXC) == 7, sorted(EXC)
for k, e in EXC.items():
    assert not [c for c in e["names"] if c not in U[k]], k


def line(rel, n, words, root=ROWS, prefix=BR):
    text = (root / rel).read_text().split("\n")[n - 1]
    assert words in text, (rel, n, words, text[:300])
    return f"{prefix}{rel}:{n}: {words}"


def code(rel, words, root=WT, prefix=""):
    hits = [i for i, l in enumerate((root / rel).read_text().split("\n"), 1) if words in l]
    assert hits, (rel, words)
    return f"{prefix}{rel}:{hits[0]}: {words}"


R36, R37 = "README-thirty-sixth-session-research.md", "README-thirty-seventh-session-research.md"
FOLDER = {
    "combine": line(R36, 6, "the program's result and the quote's own beside each row"),
    "together": line(R36, 5, "every `after-ticks-` file holds results"),
    "together-20261130": line(R37, 3, "each file holds something known only later than its tick"),
    "prebirth": line(R37, 3, "each file holds something known only later than its tick"),
    "prebirth-combine": line(R37, 3, "each file holds something known only later than its tick"),
    "uncovered-fires": line(R37, 3, "each file holds something known only later than its tick"),
    "exhaustion-hold": line(R37, 3, "each file holds something known only later than its tick"),
    "rules-coverage": line(R37, 3, "each file holds something known only later than its tick"),
    "exhaustion-shapes": line("exhaustion-shapes/README.md", 9, "known only at its end"),
    "research-after": line("research-after/README.md", 23, "EVERY COLUMN HERE IS KNOWN ONLY AFTERWARDS"),
    "research-steps": line("research-steps/README.md", 11, "THE `after.` COLUMNS ARE KNOWN ONLY AFTERWARDS"),
    "research-read": code("tools/decider/research_read.py", "known only afterwards"),
    "stack-start": line("stack-start/README.md", 10, "WHY IT IS UNDER `afterwards/`"),
    "start-run": line("start-run/README.md", 12, "WHY IT IS UNDER `afterwards/`"),
    "cases-20261225": line("cases-20261225/README.md", 4, "every table here is counted against what came after the tick"),
    "layers-L1": line("layers-L1/README.md", 6, "because some columns are known later than the tick"),
    "ends-20261225": line("ends-20261225/READ-FIRST.txt", 5, "A result counted to an end needs ticks later than the start"),
}


import subprocess


def shown_at_tip(path):
    return subprocess.run(["git", "--git-dir=/home/user/planes.git", "show", f"{cat['2023-10-17']['commit']}:{path}"], capture_output=True, check=True).stdout.decode()


ADDED = "afterwards/ends-20261225/READ-FIRST-ADDED-20261225-points-4-and-5.txt"
ADDED_WORDS = "WHY IT IS UNDER afterwards/. A result counted to an end needs ticks later than the start."
assert ADDED_WORDS in shown_at_tip(ADDED).split("\n")[11]
ADDED_PATHS = {l.split("\t")[1] for l in (OUT / "moved-root-rows-20231017.txt").read_text().split("\n") if l}
assert len(ADDED_PATHS) == 165
NEW = {k for k in U if PATH[k] <= ADDED_PATHS | {p.replace("20231017", "20231002") for p in ADDED_PATHS} | {p.replace("20231017", "20231003") for p in ADDED_PATHS}}


def folder_sentence(layer):
    return f"root-rows-20231017:{ADDED}:12: {ADDED_WORDS}" if layer in NEW else FOLDER[folder_of(layer)]


def folder_of(layer):
    return sorted({p.split("/")[1] for p in PATH[layer]})[0]


# ------------------------------------------------------------------------------------------------ R3: calc-rules_say
RS = "calc-rules_say"
sys.path.insert(0, str(PF))
sys.path.insert(0, str(WT))
from paper_platform.rulebook import catalogue        # noqa: E402
from paper_platform.cl_facts import FACTS            # noqa: E402
rules = catalogue()
names = sorted(rules)
want_cols = ["position_on_tape", "received_time_ns"] + [f"{r}__{k}" for r in names for k in ("armed", "fires", "closes")] + [f"fact__{n}" for n in sorted(FACTS)]
assert U[RS] == want_cols and len(want_cols) == 114, len(U[RS])
P = "paper_platform/"
TXT = {f: (PF / P / f).read_text().split("\n") for f in ("cl_facts.py", "cl_rules_from_files.py", "rulebook.py", "inputs.py", "cl_facts.py")}


def ln(f, words):
    hits = [i for i, l in enumerate(TXT[f], 1) if words in l]
    assert hits, (f, words)
    return ",".join(map(str, hits))


def fact_lines(name):
    return f"{P}cl_facts.py:{ln('cl_facts.py', chr(34) + name + chr(34) + ',')}" if name else ""


def method(prefix, name):
    return f"{prefix}{name} {P}cl_facts.py:{ln('cl_facts.py', 'def ' + prefix.replace('.', '') + name)}"


WRITER = "tools/decider/rules_say.py"
CAUSAL = f"message: the current row only, fed in place order (tools/decider/row_feed.py:174-189; {P}feed.py:104-156); t: {P}inputs.py:47-101"
terms = collections.Counter()
for r in names:
    if rules[r]["family"] == "CX":
        conds = list(rules[r].get("confirm_all", [])) + [c for v in rules[r].get("directional_confirm", {}).values() for c in v]
        conds += list(rules[r].get("close_any", [])) + [c for v in rules[r].get("directional_close", {}).values() for c in v] + list(rules[r].get("release_any", []))
        for c in conds:
            left, _op, right = c.split()
            for x in (left, right):
                terms[x.split(".")[0] if "." in x else x] += 1
assert set(terms) <= {"p", "q", "t", "0", "A", "B"}, terms      # CX conditions name only the previous print, the confirming print and this tick
r3 = []
for c in want_cols:
    if c in ("position_on_tape", "received_time_ns"):
        r3.append((c, "shown", f"{WRITER}:171 from t['position'], t['received']; {P}inputs.py:74-76: this row's own place and received time", ""))
        continue
    if c.startswith("fact__"):
        n = c[6:]
        unsided = n.startswith(("unsided_", "first_unsided_"))
        src = f"{P}cl_facts.py:{ln('cl_facts.py', 'fact=' + chr(34) + n)}" if unsided else fact_lines(n)
        r3.append((c, "shown", f"{WRITER}:108-116 and :175: so only if the fact was made at this message; made at {src}", f"reads: {FACTS[n]}. {CAUSAL}"))
        continue
    r, k = c.split("__")
    rule = rules[r]
    if rule["family"] == "CL":
        a = rule["arms_on"]
        unsided = bool(rule.get("reads_unsided_prints")) and a.startswith(("unsided_", "first_unsided_"))
        fl = f"{P}cl_facts.py:{ln('cl_facts.py', 'fact=' + chr(34) + a)}" if unsided else fact_lines(a)
        if k == "armed":
            how = f"{WRITER}:108-117: the side of the arming fact `{a}` made at this message ({fl}); {P}cl_rules_from_files.py:69-75"
        elif k == "fires":
            how = f"{WRITER}:108-119 and :152-155: signals of this message; arming fact `{a}` ({fl}), at or before it; "
            how += (f"emitted at this tick ({P}cl_rules_from_files.py:96-99)" if rule.get("reads_unsided_prints") else
                    f"confirmed only at the exchange event's last message ({P}cl_rules_from_files.py:77-94, :89), standing facts asked of the running state now: "
                    + ", ".join(f"{s} {P}cl_facts.py:{ln('cl_facts.py', 'def ' + s + '(self')}" for s in rule["fires_when"]))
        else:
            how = f"{WRITER}:120-150: an idea opened at an earlier or this tick closes where this tick's state says; {P}cl_rules_from_files.py:101-114; closing facts "
            how += ", ".join(f"{s} {P}cl_facts.py:{ln('cl_facts.py', 'def close_' + s)}" for s in rule["closes_when"] if s != "hump_ended_as_prints_left_its_span") or "none"
            if "hump_ended_as_prints_left_its_span" in rule["closes_when"]:
                how += f"; hump timer {WRITER}:90-94 and {P}cl_facts.py:403-419 (only trades received before this message)"
        r3.append((c, "shown", how, f"rule file {P}rules/{r}.json. {CAUSAL}"))
    else:
        if rule["role"] != "manager":
            how = {"armed": f"{WRITER}:159-165: confirmation(p = the previous print, q = this print) {P}rulebook.py:59-73",
                   "fires": f"{WRITER}:159-169: the same confirmation, and no idea of the rule standing (ideas opened earlier)",
                   "closes": f"{WRITER}:121-150: management(p, q of the opening, t = this tick) {P}rulebook.py:76-88"}[k]
        else:
            how = {"armed": f"{WRITER}:178-205: manager_action(rule, idea, p = previous print, this tick) {P}rulebook.py:91-97",
                   "fires": f"{WRITER}:200-205: the same, at this tick, for an idea opened earlier",
                   "closes": f"{WRITER}:186-197: management at this tick on the manager's own stored p, q (earlier) {P}rulebook.py:76-88"}[k]
        r3.append((c, "shown", how, f"rule file {P}rules/{r}.json: every condition names only p, q, t. {CAUSAL}"))
assert [x[0] for x in r3] == want_cols

# ------------------------------------------------------------------------------------------------ the entries
RS_SHOWN = ("every one of the 114 columns is made from this tick and what came before it: tools/decider/rules_say.py:89-176 with "
            "paper_platform/inputs.py:65-102, cl_rules_from_files.py, cl_facts.py, rulebook.py, fed in place order by "
            "tools/decider/row_feed.py:167-189; column by column in r3-rules-say-columns.csv of builder run 1010. NOT YET CONFIRMED BY A REVIEWER")
COMB = "root-rows-20231017:afterwards/cases-20261225/price/all-three-trade-days/"
EXC_SHOWN = {
    "research-cases.csv": "tools/decider/research_cases.py:294-307 and :321-333 (start tick: the trade's own start; N-03's cell from the pieces read at the start tick; ST-03's from the tick before)",
    "research-cases-price.csv": "tools/decider/research_cases.py:1094-1113 (row of the start tick k) and :1262-1268; price_step :1009-1012 is read over the whole trade day's prices",
    "research-cases-starts-hump-start": "tools/decider/research_cases.py:1391-1395, :1398-1412 (the row of the start tick k), :1429-1431; price_step :1009-1012",
    "research-cases-starts-move-first-step": "tools/decider/research_cases.py:1348-1368, :1398-1412 (the row of the start tick k), :1429-1431; price_step :1009-1012",
    "research-cases-starts-move-second-step": "tools/decider/research_cases.py:1348-1370, :1398-1412 (the row of the start tick k), :1429-1431; price_step :1009-1012",
    "research-cases-starts-rule-opening": "tools/decider/research_cases.py:1373-1388, :1398-1412 (the row of the start tick k), :1429-1431; price_step :1009-1012",
    "research-steps": "root/research_steps.py:11-24 (stored values of the step line's own tick) and :174-181, :240-245 (the leakage rule, proved on every value laid in play)",
}
entries, table = [], []
for k in sorted(U):
    cols = U[k]
    if k == RS:
        entries.append(dict(layer=k, sel="ALL", kind="tick", time="received_time_ns", pos="position_on_tape", via_rows=False, shown=RS_SHOWN))
        table.append((k, len(cols), "tick", "R3", RS_SHOWN, " ".join(DAYS_OF[k])))
    elif k in EXC:
        e = EXC[k]
        entries.append(dict(layer=k, sel={"names": e["names"]}, kind=e["kind"], time=e["time"], pos=e["pos"], via_rows=e["via_rows"], shown=EXC_SHOWN[k]))
        table.append((k, len(e["names"]), e["kind"], "R2", EXC_SHOWN[k], " ".join(DAYS_OF[k])))
        why = FOLDER[folder_of(k)]
        entries.append(dict(layer=k, sel={"except_names": e["names"]}, kind="afterwards", time=None, pos=None, via_rows=False, shown=why))
        table.append((k, len([c for c in cols if c not in e["names"]]), "afterwards", "R1", why, " ".join(DAYS_OF[k])))
    else:
        if k == "calc-research_together-found-on":
            why = line(R36, 5, "holds values known AT THE TICK") + "; AFTERWARDS by Greg, 2026-12-25, forty-first session: \"split\""
        else:
            why = folder_sentence(k)
        entries.append(dict(layer=k, sel="ALL", kind="afterwards", time=None, pos=None, via_rows=False, shown=why))
        table.append((k, len(cols), "afterwards", "R1", why, " ".join(DAYS_OF[k])))


def prose(sel):
    if sel == "ALL":
        return "all" if True else ""
    if "names" in sel:
        return f"the {len(sel['names'])} columns " + ", ".join(sel["names"])
    return f"every column except the {len(sel['except_names'])} of the line above for this layer"


def placed(e):
    if e["kind"] == "afterwards":
        return "afterwards layer: kept, joined to every decision, out of the packet a decider reads at the instant"
    if e["kind"] == "known":
        return f"packet: placed by {e['time']}, {e['pos']} breaking a tie, at or before the signal's own tick"
    if e["time"]:
        return f"packet: placed by {e['time']}, {e['pos']} breaking a tie, at or before the signal's own tick"
    return f"packet: placed by the tick at {e['pos']} (that tick's received time from the rows, the tape position breaking a tie)"


changes = [dict(date=DATE, layer=e["layer"], columns=prose(e["sel"]), placed=placed(e), shown_by=f"{RUN} (PROPOSED, not yet read by the reviewer): {e['shown']}",
                replaces="nothing: the layer had no entry") for e in entries]
json.dump({"what": "PROPOSED additions to `changes` of KNOWN_AT_TABLE_38_20261129.json (builder run 1010, ticket 44). NOTHING IS PLACED.",
           "changes": changes}, open(OUT / "known-at-entries-proposed.json", "w"), indent=1)
with open(OUT / "known-at-entries-proposed.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["layer", "column_count", "kind", "rule", "sentence_it_rests_on", "trade_days_that_hold_the_layer"])
    w.writerows(table)
with open(OUT / "r3-rules-say-columns.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["column", "shown_or_not", "writer_file_and_line_and_what_it_reads", "beside"])
    w.writerows(r3)

# ------------------------------------------------------------------------------------------------ known at a tick, kept out by R1
in_packet = {(e["layer"], c) for e in entries if e["kind"] != "afterwards"
             for c in (U[e["layer"]] if e["sel"] == "ALL" else e["sel"]["names"])}
known = {}                                           # (layer, column) -> (category, label, source)
AT, BEFORE, LATER = "at the row's own tick", "before the row's own tick", "at a tick later than the row's own"


def add(layer, col, cat_, label, source):
    if layer in U and col in U[layer] and (layer, col) not in in_packet:
        known.setdefault((layer, col), (cat_, label, source))


def table_rows(rel):
    return [(i, r) for i, r in enumerate(csv.DictReader(open(ROWS / rel, newline="")), 2)]


for i, r in table_rows("cases-20261225/A/all-three-trade-days/research-cases-columns.csv"):
    v = r["known"]
    if v.startswith("at the "):
        cat_ = BEFORE if "before" in v else LATER if "200th" in v else AT
        add("research-cases.csv", r["column"], cat_, v, f"cases-20261225/A/all-three-trade-days/research-cases-columns.csv:{i}")
price = [("cases-20261225/price/all-three-trade-days/research-cases-price-columns.csv", "research-cases-price.csv")]
price += [(f"cases-20261225/price/all-three-trade-days/{p.name}", None) for p in sorted((ROWS / "cases-20261225/price/all-three-trade-days").glob("research-cases-starts-columns-*.csv"))]
for rel, layer in price:
    for i, r in table_rows(rel):
        v = r["known"]
        k = layer or r["file"].replace("-<trade day>.parquet", "")
        if not v.startswith(("known", "the dipole's side")):
            continue
        cat_ = BEFORE if "before" in v and "known at the tick before" in v else LATER if ("exit's own tick" in v or "end tick" in v or "200th" in v) else AT
        add(k, r["column"], cat_, v, f"{rel}:{i}")
for p in sorted((ROWS / "ends-20261225/starts").glob("ends-starts-columns-*.csv")):
    rel = f"ends-20261225/starts/{p.name}"
    layer = "ends-starts-" + p.stem[len("ends-starts-columns-"):]
    for i, r in table_rows(rel):
        v = r["known"]
        if v == "only afterwards":
            continue
        add(layer, r["column"], AT if v == "at the start tick" else LATER, v, f"{rel}:{i}")
L1 = "layers-L1/research-layers-columns.csv"
for i, r in table_rows(L1):
    v = r["when its value is known"]
    cat_ = AT if v.startswith("known at the start tick") else BEFORE
    for layer in ("research-layers", "research-layers-book", "research-layers-mbo"):
        add(layer, r["column"], cat_, v, f"{L1}:{i}")
SR = "start-run/columns-by-when-known.csv"
AFTERS = ("known only", "how the run went", "reads later than the tick")
not_matched_files = collections.Counter()
for i, r in table_rows(SR):
    v, pat = r["when its value is known"], r["file"]
    if v.startswith(AFTERS):
        continue
    name = re.sub(r"(-<trade day>|-<day>|_<day>)", "", pat.rsplit("/", 1)[-1])
    name = re.sub(r"(\.parquet|\.jsonl\.gz)$", "", re.sub(r"-part(\*|NNN|<n>)?", "", name))
    hits = [k for k in U if k == name]
    if not hits:
        not_matched_files[pat] += 1
    cat_ = (BEFORE if v.startswith("known at the tick before") or v.startswith("known before the first step")
            else LATER if v.startswith(("known at the first step (not at the tick", "needs the move's direction")) else AT)
    for k in hits:
        add(k, r["column"], cat_, v, f"{SR}:{i}")
# writers' statements where no table of columns speaks
for c in U.get("calc-research_together-found-on", []):
    add("calc-research_together-found-on", c, AT, "holds values known AT THE TICK", f"{R36}:5")
LEG = ("leg__", "bid_run__", "ask_run__", "hump__", "hump_between_ticks__")
for k in ("research-combine-pieces", "research-combine-marks"):
    sel = next(e["columns"] for e in old if e["layer"] == k and e["kind"] == "tick")["names"]
    for c in sel:
        base = c.split(" | ")[0].split(" (figure)")[0]
        dot = base.split(".", 1)[-1]
        if dot.startswith(LEG) or "seconds the ticks to the mark took" in c or "tape trades from the start to the mark" in c or "amount & direction" in c:
            continue                                  # reviewer 1006, groups B and C: they carry what came later
        add(k, c, AT, "the writer: at its start tick (the marks table: the mark tick); builder 1004 proposed it at tick, reviewer 1006 did not name it",
            "tools/decider/research_combine.py P13a (line 7)")
steps_names = set(EXC["research-steps"]["names"])
for k in [k for k in U if k.startswith("RESEARCH_READ_LINES_")]:
    for c in U[k]:
        if c in steps_names:
            add(k, c, AT, "the same column name as a known-at-the-step column of research-steps (research_read.py reads that table)", "root/research_steps.py:11-24")
for c in U.get("research-prebirth-trades.csv", []):
    parts = c.split(" | ")
    if len(parts) >= 3 and parts[1] in ("tick before the start", "start of the hump it began in", "start of the hump before that", "end of the trade before") and "known only afterwards" not in c:
        add("research-prebirth-trades.csv", c, BEFORE, "the column's own name: read " + parts[1], "tools/decider/research_prebirth.py:285 (only the amounts placed among the day's trades are afterwards)")
import io
for kind in ("leg-second-step", "rule-CL04", "rule-CL07", "rule-CL14", "rule-CL17"):
    rel = f"ends-20261225/at-tick/ends-at-tick-columns-{kind}.csv"
    for i, r in enumerate(csv.DictReader(io.StringIO(shown_at_tip("afterwards/" + rel))), 2):
        assert r["known"] in ("at the start tick", "at the end of the start's own event"), r
        add(f"ends-at-tick-{kind}", r["column"], AT if r["known"] == "at the start tick" else LATER, r["known"], f"{rel}:{i}")
with open(OUT / "known-at-tick-kept-out-by-R1.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["layer", "column", "when_it_is_known_against_the_rows_tick", "label_or_statement", "file_and_line (under afterwards/ of the daily files unless a program)"])
    for (layer, col), v in sorted(known.items()):
        w.writerow([layer, col, *v])
NO_LABEL = sorted(k for k in U if U[k] and not any(l == k for l, _c in known) and k not in EXC and k != RS)
(OUT / "layers-with-no-per-column-label-read.txt").write_text("".join(f"{k}\t{len(U[k])}\n" for k in NO_LABEL))

# ------------------------------------------------------------------------------------------------ the module's block
groups = collections.defaultdict(list)
for e in entries:
    if e["sel"] == "ALL" and e["kind"] == "afterwards":
        groups[e["shown"]].append(e["layer"])
out = ["# ---- builder run 1010 (2026-12-25, ticket 44): PROPOSED, NOT YET READ BY THE REVIEWER. The layers that had no entry (all stored under",
       "# afterwards/). ENTRIES below mirrors the lines this run proposes for `changes` of SOURCE_FILE; SOURCE_COMMIT is the file as it was.", ""]


def wrap(items, indent="    "):
    lines, cur = [], indent
    for x in items:
        t = repr(x) + ", "
        if len(cur) + len(t) > 180:
            lines.append(cur.rstrip())
            cur = indent
        cur += t
    lines.append(cur.rstrip())
    return lines


out.append("# whole layers kept afterwards, by the sentence each rests on")
out.append("_AFTERWARDS_20261225 = (")
for why, ls in groups.items():
    out.append(f"    ({why!r}, (")
    out += wrap(ls, "        ")
    out.append("    )),")
out.append(")")
out.append("")
out.append("# R2: the named exceptions, each kept exactly as builder 1004 proposed it and reviewer 1006 found to follow from its source:")
out.append("# (layer, kind, time, pos, via_rows, the columns in the packet, what shows it, the sentence its other columns rest on)")
out.append("_IN_PACKET_20261225 = (")
for k in sorted(EXC):
    e = EXC[k]
    out.append(f"    ({k!r}, {e['kind']!r}, {e['time']!r}, {e['pos']!r}, {e['via_rows']!r}, (")
    out += wrap(e["names"], "        ")
    out.append(f"    ), {EXC_SHOWN[k]!r},")
    out.append(f"        {FOLDER[folder_of(k)]!r}),")
out.append(")")
out.append("")
out.append("ENTRIES += tuple(dict(layer=layer, columns='ALL', kind='afterwards', time=None, pos=None, strict=False, via_rows=False, note='', shown_by=why)")
out.append("                 for why, layers_ in _AFTERWARDS_20261225 for layer in layers_)")
out.append("ENTRIES += tuple(e for layer, kind, time, pos, via_rows, names_, shown, why in _IN_PACKET_20261225 for e in (")
out.append("    dict(layer=layer, columns={'names': names_}, kind=kind, time=time, pos=pos, strict=False, via_rows=via_rows, note='', shown_by=shown),")
out.append("    dict(layer=layer, columns={'except_names': names_}, kind='afterwards', time=None, pos=None, strict=False, via_rows=False, note='', shown_by=why)))")
out.append("")
out.append("# R3: every one of its 114 columns reads nothing past its tick (builder run 1010; a reviewer confirms before anything is placed)")
out.append("ENTRIES += (dict(layer='calc-rules_say', columns='ALL', kind='tick', time='received_time_ns', pos='position_on_tape', strict=False, via_rows=False, note='',")
out.append(f"                 shown_by={RS_SHOWN!r}),)")
(OUT / "module-block.py.txt").write_text("\n".join(out) + "\n")

# ------------------------------------------------------------------------------------------------ counts
print("layers added to the branches at 18:03-18:04 UTC", len(NEW), "with columns", sum(1 for k in NEW if U[k]), "columns", sum(len(U[k]) for k in NEW))
print("layers without an entry, union", len(U), "columns", sum(map(len, U.values())), "entries", len(entries))
for day in cat:
    mine = {k: x["columns"] for k, x in cat[day]["layers"].items() if not x["has_entry"]}
    c = collections.Counter()
    for k, cols in mine.items():
        for col in cols:
            c["tick" if k == RS else (EXC[k]["kind"] if k in EXC and col in EXC[k]["names"] else "afterwards")] += 1
    print(day, "layers", len(mine), "columns", sum(map(len, mine.values())), dict(c))
c = collections.Counter()
for k, n, kind, *_ in table:
    c[kind] += n
print("union columns by kind", dict(c))
print("R3 shown", sum(1 for x in r3 if x[1] == "shown"), "not shown", sum(1 for x in r3 if x[1] != "shown"), "CX operands", dict(terms))
kc = collections.Counter(v[0] for v in known.values())
print("known-at-tick kept out:", len(known), dict(kc), "layers", len({l for l, _ in known}))
print("start-run table files with no layer of that name", dict(not_matched_files))
print("layers with columns for which no per-column label or statement was read:", len(NO_LABEL), "columns", sum(len(U[k]) for k in NO_LABEL))
