"""THE COMPLETE HISTORY, written from the history scouts' hand-backs (runs 1084 to 1089) and the source files themselves.

For every window a scout placed under ABOUT IT, the words are taken again FROM THE SOURCE FILE, uncut: the whole line where it is short, else the
window widened on both sides to the ends of its sentences (a graph line that is one JSON record is given by its fields, whole). Every other window is
listed by number. Nothing is ranked, folded or left out; the windows stand in the order of the files they come from. It reads text files only, never a
file named for trade day 2023-10-18 or 2023-10-16 (the extract passed those over), and runs no program of ours.

    python3 make_history_page.py --check           the counts only
    python3 make_history_page.py --write <file>    the page
"""
import glob, json, re, sys
from pathlib import Path
RU = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
ROOTS = {"MD": Path("/home/user/markets-data"), "MK": Path("/home/user/Markets"), "PTP": Path("/home/user/paper-trading-platform")}
INDEX = json.loads((RU / "the-real-time-calculations-s50/history-windows/INDEX.json").read_text())
BY = {w["window"]: w for w in INDEX["index"]}
SHORT = 2500
END = re.compile(r"[.!?][\"')\]*`]*\s+")

def scouts():
    out = {}
    for path in sorted(glob.glob(str(RU / "paper-trading-20261123/scout-20261124/SCOUT_RUN_10*_THE_COMPLETE_HISTORY_WINDOWS_*.md"))):
        t = Path(path).read_text()
        run = int(re.search(r"SCOUT_RUN_(\d+)_", path).group(1))
        b, c = t.index("(B) ABOUT IT"), t.index("(C) NOT ABOUT IT")
        d = t.index("(D) THE COUNT")
        about = [int(x) for x in re.findall(r"^\s*W(\d{4}) \|", t[b:c], re.M)]
        heads = {int(m.group(1)): m.group(0).strip() for m in re.finditer(r"^\s*W(\d{4}) \|.*$", t[b:c], re.M)}
        not_about = []
        for a, z in re.findall(r"W(\d{4})(?:\s*-\s*W(\d{4}))?", t[c:d]):
            not_about += list(range(int(a), int(z or a) + 1))
        out[run] = dict(path=Path(path).name, about=about, heads=heads, not_about=not_about)
    return out

def whole(w):
    path = ROOTS[w["repo"]] / w["file"]
    assert not re.search(r"2023-?10-?1[68]", str(path)), path
    line = path.read_text(errors="replace").split("\n")[w["line"] - 1]
    if path.suffix == ".jsonl":
        try:
            rec = json.loads(line)
        except ValueError:
            rec = None
        if isinstance(rec, dict):
            keep = {}
            def take(d, prefix=""):
                for k, v in d.items():
                    if isinstance(v, dict):
                        take(v, prefix + k + ".")
                    elif isinstance(v, (str, int, float)) and not isinstance(v, bool) and v != "" and k not in ("embedding", "sha256", "hash"):
                        keep[prefix + k] = v
            take(rec)
            return "a graph record, its fields whole", "\n".join(f"- {k}: {v}" for k, v in keep.items())
    if len(line) <= SHORT:
        return "the whole line", line.strip()
    a, b = w["from_char"], w["to_char"]
    before = [m.end() for m in END.finditer(line, 0, a)]
    a2 = before[-1] if before else 0
    after = END.search(line, b)
    b2 = after.start() + 1 if after else len(line)
    return f"characters {a2} to {b2} of the line's {len(line)}: the window widened to the ends of its sentences", line[a2:b2].strip()

def main():
    S = scouts()
    about = sorted(x for s in S.values() for x in s["about"])
    not_about = sorted(x for s in S.values() for x in s["not_about"])
    both = sorted(set(about) & set(not_about))
    missing = sorted(set(BY) - set(about) - set(not_about))
    twice = sorted(x for x in set(about) if about.count(x) > 1)
    print(f"scouts {sorted(S)}; about it {len(about)}; not about it {len(not_about)}; in both {both}; named twice {twice}; "
          f"in neither {len(missing)} {missing[:40]}; windows {len(BY)}")
    if "--write" not in sys.argv:
        return
    out = Path(sys.argv[sys.argv.index("--write") + 1])
    run_of = {x: run for run, s in S.items() for x in s["about"]}
    L, seen, last_file = [], {}, None
    for x in about:
        w = BY[x]
        how, text = whole(w)
        name = f"{w['repo']}:{w['file']}"
        if name != last_file:
            L += ["", f"## {name}", ""]
            last_file = name
        L.append(f"### W{x:04d} | line {w['line']} | scout run {run_of[x]} | {how}")
        key = text
        if key in seen:
            L += [f"The same words as W{seen[key]:04d}.", ""]
        else:
            seen[key] = x
            L += [text, ""]
    head = [
        "# THE COMPLETE HISTORY OF WHAT WAS SAID ON WHO MAKES THE CALCULATIONS IN REAL TIME (2026-12-27 UTC, fiftieth session)", "",
        "Greg, 2026-12-27, of scout run 1074: \"Get the complete history though. Get him back out to complete what he missed\".", "",
        f"HOW IT WAS MADE. `scratch-kept-s50-20261227/main-session/make_history_extract.py` wrote, uncut, every place in the text files of the three working copies where a real-time word stands "
        f"or Root stands beside a calculation word: {len(BY)} windows from {INDEX['files_read']} files (`the-real-time-calculations-s50/history-windows/`, 13 parts; what it passed over by rule is "
        f"counted in its `INDEX.json`). Six scouts (runs {', '.join(str(r) for r in sorted(S))}) read every window and placed each as ABOUT IT or NOT ABOUT IT; where a scout was not sure, the window "
        f"went under ABOUT IT. This page then took the words of every ABOUT IT window AGAIN FROM ITS SOURCE FILE: the whole line where it is short, else the window widened to the ends of its "
        f"sentences; a graph record by its fields. Made by `scratch-kept-s50-20261227/main-session/make_history_page.py`.", "",
        f"THE COUNT. About it: {len(about)} windows. Not about it: {len(not_about)} windows. Together {len(about) + len(not_about)} of {len(BY)}"
        + ("." if not missing and not both else f"; IN NEITHER LIST: {missing}; IN BOTH: {both}.") + " Nothing here is ranked; the windows stand in the order of their files; a date is a fact of "
        "its source, not a weight. MD is markets-data, MK is Markets, PTP is the platform.", "",
        "WHAT IT IS NOT. It is the record of what the text files of the three working copies hold. A talk that was never written into a file (he said it may have been a ChatGPT conversation) is "
        "not in it and cannot be.", ""]
    tail = ["", "## NOT ABOUT IT, by window number", "",
            ", ".join(f"W{x:04d}" for x in not_about), ""]
    out.write_text("\n".join(head + L + tail))
    print("written", out, len("\n".join(head + L + tail)), "characters;", len(seen), "distinct texts of", len(about))

main()
