"""THE WHOLE HISTORY, UNCUT, FOR THE SCOUTS (the fiftieth session; auditor run 1076's lines 5, 6 and 7): every place in the text files of the three
working copies where a real-time word stands, or where Root stands beside a calculation word, written as numbered windows that a scout's Read can
take whole (a scout's own search cuts long lines, which is how run 1074 left the decisions file's long lines unread).

usage: make_history_extract.py --count            (prints the counts only)
       make_history_extract.py --write <folder>   (writes part-NN.md and INDEX.json there)
A window: the match with 700 characters before and after it inside its own line (the whole line where it is shorter); windows of one line that
touch are joined. Nothing is ranked or left out; a file is skipped only by the rules printed in INDEX.json."""
import json, re, subprocess, sys
from pathlib import Path
REPOS = {"MK": Path("/home/user/Markets"), "MD": Path("/home/user/markets-data"), "PTP": Path("/home/user/paper-trading-platform")}
TEXT = {".md", ".txt", ".json", ".jsonl", ".py", ".yml", ".yaml", ".sh", ".ps1", ".js", ".toml", ".cfg", ".csv", ".patch", ""}
A = re.compile(r"real[ .\-]?time|\brt\b|\blive calc|\bgoes? live\b|\bgoing live\b|live feed|live tape|live trading environment|"
               r"tak(?:e|es|ing) over|took over|who (?:makes|calculates|does)|do(?:es)? the calcs?\b|doing the calcs?\b|"
               r"second (?:version of )?root|as (?:each|the) tick arrives|as it arrives|from the tape alone|maker at the tick", re.I)
ROOT = re.compile(r"(?<![/\w.\-`])root(?![/\w.\-]|\s*=)", re.I)
NEAR = re.compile(r"calc|live\b|real|\brt\b|tick by tick|at the tick|job\b|frankie|granite|\bboss\b|\brole\b|t[ao]ke?s? over|comput", re.I)
LIVE = re.compile(r"\blive\b", re.I)
CALC = re.compile(r"calc", re.I)
SKIP_DIR = ("/.git/", "/artifacts/", "/architect-options-20261226/", "/node_modules/", "/__pycache__/", "/transcripts/", "/the-real-time-calculations-s50/",
            "/briefs-s50-20261227/", "/scratch-kept-s50-20261227/")
SKIP_NAME = re.compile(r"2023-?10-?18|2023-?10-?16|SCOUT_RUN_107[45]|AUDIT_RUN_1076|run-107[4-9]|DROP_IN_FIFTIETH")
W = 700

def files():
    for tag, root in REPOS.items():
        names = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout.decode().split("\0")
        for n in names:
            if not n:
                continue
            p = "/" + n
            if tag == "MK" and (n.startswith("tasks/") or n.startswith("artifacts/")):
                yield tag, n, "skipped: Markets tasks/ or artifacts/ (old outputs)"; continue
            if any(s in p for s in SKIP_DIR):
                yield tag, n, "skipped: a closed or packed folder, or this session's own files"; continue
            if SKIP_NAME.search(n):
                yield tag, n, "skipped: named for a closed trade day, or this session's own run"; continue
            if Path(n).suffix.lower() not in TEXT:
                yield tag, n, "skipped: not a text file by its ending"; continue
            yield tag, n, None

def windows(line):
    spans = [(m.start(), m.end()) for m in A.finditer(line)]
    for m in ROOT.finditer(line):
        lo, hi = max(0, m.start() - 300), min(len(line), m.end() + 300)
        if NEAR.search(line[lo:hi]):
            spans.append((m.start(), m.end()))
    for m in LIVE.finditer(line):
        if CALC.search(line[max(0, m.start() - 250):m.end() + 250]):
            spans.append((m.start(), m.end()))
    out = []
    for s, e in sorted(spans):
        lo, hi = max(0, s - W), min(len(line), e + W)
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out

def main():
    found, skipped, read = [], {}, 0
    for tag, n, why in files():
        if why:
            skipped[why] = skipped.get(why, 0) + 1; continue
        p = REPOS[tag] / n
        try:
            if p.stat().st_size > 60_000_000:
                skipped["skipped: over 60 MB"] = skipped.get("skipped: over 60 MB", 0) + 1; continue
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
            skipped["skipped: not readable as text"] = skipped.get("skipped: not readable as text", 0) + 1; continue
        read += 1
        for i, line in enumerate(text.split("\n"), 1):
            for lo, hi in windows(line):
                found.append((tag, n, i, lo, hi, len(line), line[lo:hi]))
    def group(f):
        tag, n = f[0], f[1]
        doc = Path(n).suffix.lower() in (".md", ".txt")
        return (2 if tag == "MD" and n.startswith("graph/") else 0 if tag == "MD" and doc else 1 if doc else 3)
    found.sort(key=lambda f: (group(f), f[0], f[1], f[2], f[3]))
    print("windows by group (0 markets-data documents, 1 Markets and platform documents, 2 the graph, 3 code, tests and other files):",
          [sum(1 for f in found if group(f) == g) for g in range(4)], "characters:", [sum(len(f[6]) for f in found if group(f) == g) for g in range(4)])
    by_file = {}
    for f in found:
        by_file[(f[0], f[1])] = by_file.get((f[0], f[1]), 0) + 1
    chars = sum(len(f[6]) for f in found)
    print("files read", read, "| windows", len(found), "| characters", chars, "| files with a window", len(by_file))
    for k, v in sorted(skipped.items()):
        print("  ", v, k)
    top = sorted(by_file.items(), key=lambda kv: -kv[1])
    for (tag, n), v in top[:45]:
        print("   %5d  %s:%s" % (v, tag, n))
    if sys.argv[1] == "--write":
        out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
        part, size, parts, index = [], 0, [], []
        def flush():
            nonlocal part, size
            if part:
                k = len(parts) + 1
                (out / f"part-{k:02d}.md").write_text("\n".join(part) + "\n"); parts.append(k); part, size = [], 0
        for w, (tag, n, i, lo, hi, ln, text) in enumerate(found, 1):
            head = f"### W{w:04d} | {tag}:{n} | line {i} | characters {lo} to {hi} of {ln}"
            body = "\n".join(text[j:j + 1400] for j in range(0, len(text), 1400))
            block = head + "\n" + body + "\n"
            if size + len(block) > 70_000 or (part and group(found[w - 1]) != group(found[w - 2])):
                flush()
            part.append(block); size += len(block)
            index.append(dict(window=w, part=len(parts) + 1, group=group(found[w - 1]), repo=tag, file=n, line=i, from_char=lo, to_char=hi, line_chars=ln))
        flush()
        (out / "INDEX.json").write_text(json.dumps(dict(made_by="scratch-kept-s50-20261227/main-session/make_history_extract.py", files_read=read, windows=len(found),
            characters=chars, parts=len(parts), skipped=skipped, pattern_real_time=A.pattern, pattern_root=ROOT.pattern, pattern_near_root=NEAR.pattern,
            window_characters_each_side=W, wrapped_at=1400, index=index), indent=0) + "\n")
        print("parts", len(parts))

main()
