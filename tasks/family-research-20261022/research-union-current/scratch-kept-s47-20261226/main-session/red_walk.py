"""THE CHECK OF THE WALK HELD AGAINST THE PROGRAM BROKEN ON PURPOSE (2023-10-02, the forty-seventh session).
For each named fault: a scratch copy of root/ and the check file is made, ONE line of the copy of root/fitting_walk.py is changed,
the broken program is run by the check's own fixture and three of its tests are run on what it wrote. A fault the check does not
catch is said as NOT CAUGHT. Nothing of it is kept but this script and its output; no figure of it is a result.
usage: red_walk.py <output file>   (takes the locks itself, one fault after another)"""
import os, shutil, subprocess, sys, time
from pathlib import Path

SRC = Path("/home/user/Markets")
WORK = Path("/home/user/out/s47/walk/mut")
FAULTS = [
    ("a tie in one exchange event goes to the one of the ten",
     'parts = sorted(parts, key=lambda p: (p["code"] == BY_TEN, p["code"]))', 'parts = sorted(parts, key=lambda p: (p["code"] != BY_TEN, p["code"]))'),
    ("prove lets through a start that stands AT the last start's quote",
     "if prove and side == sd[i] and (here[i] - ref) * sd[i] <= 0:", "if prove and side == sd[i] and (here[i] - ref) * sd[i] < 0:"),
    ("the architect's reading of the count turns at zero",
     "turned = np.flatnonzero(way * sign <= 0 if reading == OURS else way * sign < 0)", "turned = np.flatnonzero(way * sign <= 0)"),
    ("reading (ii) adds the gap",
     'self.across = self.own - U["gap"][offered]', 'self.across = self.own + U["gap"][offered]'),
    ("the open trade's mark is in the closed sum",
     "sum_own=float(own.sum()), sum_own_with_the_open_mark", "sum_own=float(own.sum()) + mark_own, sum_own_with_the_open_mark"),
    ("a call with no low is no start under a way out with none of the ten",
     'free = ~((T["seen_at_its_tick"] == "true") & np.isin(T["no_way_out_read"], (E,) + THE_BAILS_REASONS) & ~np.isnan(T["tick_position_on_tape"]))', 'free = X["apart"].copy()'),
    ("the slide goes round the other way",
     "passes[where] = np.roll(m, -s)", "passes[where] = np.roll(m, s)"),
    ("the count at the origin misses a call at the origin's own row",
     'i0 = np.searchsorted(c["ticks"], np.where(U["there"], U["origin"], -1), "right") - 1', 'i0 = np.searchsorted(c["ticks"], np.where(U["there"], U["origin"], -1), "left") - 1'),
    ("a close is read at its tick's own row, not at the end of its exchange event",
     '    sd, e = U["sd"][has], end[has]', '    sd, e = U["sd"][has], row[has]'),
    ("a start at the very end of the event a trade closed in is refused",
     "i = bisect_left(o, max(c[i], o[i] + 1), i + 1)", "i = bisect_left(o, max(c[i] + 1, o[i] + 1), i + 1)"),
]
out = open(sys.argv[1], "w")


def say(text):
    out.write(text + "\n")
    out.flush()


caught = 0
for n, (name, old, new) in enumerate(FAULTS):
    work = WORK / f"fault-{n:02d}"
    shutil.rmtree(work, ignore_errors=True)
    (work / "tests" / "root").mkdir(parents=True)
    shutil.copytree(SRC / "root", work / "root", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(SRC / "tests" / "root" / "test_fitting_walk.py", work / "tests" / "root")
    program = work / "root" / "fitting_walk.py"
    text = program.read_text()
    assert text.count(old) == 1, (name, text.count(old))
    program.write_text(text.replace(old, new))
    env = dict(os.environ, RESEARCH_DAY="20231002", WALK_ONE_STACK_IN="100000", GIT_OPTIONAL_LOCKS="0", PYTHONPATH=f"{work}:{SRC}")   # root/ from the scratch copy, every other package from the working copy
    env.pop("FITTING_WALK_MADE", None)
    began = time.time()
    r = subprocess.run(["flock", "/home/user/tmp-pytest/heavy.lock", "flock", "/home/user/tmp-pytest/research.lock", sys.executable, "-m", "pytest",
                        "tests/root/test_fitting_walk.py", "-x", "-q", "-p", "no:cacheprovider", f"--basetemp={work}/tmp",
                        "-k", "second_walk or every_stacks_line or every_reading or the_ten_ways"], cwd=work, env=env, capture_output=True, text=True)
    lines = [l for l in r.stdout.splitlines() if l.startswith(("FAILED", "ERROR")) or " passed" in l or " failed" in l]
    first = next((l for l in r.stdout.splitlines() if l.startswith("E  ")), "")
    where = next((l for l in r.stdout.splitlines() if l.startswith("tests/root/test_fitting_walk.py:")), "")
    was = 'CAUGHT' if r.returncode == 1 else 'NOT CAUGHT' if r.returncode == 0 else 'THE CHECK DID NOT RUN'      # 1: a test failed; 0: all passed; else: no test ran
    caught += r.returncode == 1
    say(f"FAULT {n}: {name}\n   changed: {old.strip()}  ->  {new.strip()}\n   the check: {was} (rc={r.returncode}, {time.time() - began:.0f} s)")
    for l in lines:
        say("   " + l[:400])
    say("   " + first[:500])
    say("   " + where[:200])
    shutil.rmtree(work, ignore_errors=True)
say(f"faults: {len(FAULTS)}; caught: {caught}; not caught: {len(FAULTS) - caught}")
say(f"EXIT={0 if caught == len(FAULTS) else 1} ended {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
