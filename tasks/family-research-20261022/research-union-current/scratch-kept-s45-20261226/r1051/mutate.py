import os, shutil, subprocess, sys
from pathlib import Path
SRC, OUT = Path("/home/user/Markets"), Path("/home/user/out/r1051")
text = (SRC/"root/look_ahead.py").read_text()
M = {
"m00_unchanged": [],
"m01_book_before_is_the_moves_own_event": [('before, at_end = m["event"] - 1, m["event"]','before, at_end = m["event"], m["event"]')],
"m02_line_at_or_earlier": [('np.searchsorted(moment, m["begins"], "left") - 1','np.searchsorted(moment, m["begins"], "right") - 1')],
"m03_bids_from_the_wrong_end": [("top = prices[s][:-deepest - 1:-1] if s == 0 else","top = prices[s][:deepest] if s == 0 else")],
"m04_slide_turn_changed": [("(span * k) // (SLIDES + 1)","(span * k) // (SLIDES + 2)")],
"m05_only_middle_slides_changed": [("(span * k) // (SLIDES + 1)","(span * (k if k in (1, SLIDES) else 1)) // (SLIDES + 1)")],
"m06_distance_doubled_for_turns_and_K_levels": [("before = _three(_state_before(g, begins - d) * sd)","before = _three(_state_before(g, begins - (2 * d if name.endswith('_turn') or '_best_' in name and '_levels' in name else d)) * sd)")],
"m07_still_stood_strict": [('(m["event"][k] <= ended)','(m["event"][k] < ended)'),('(m["begins"][k] <= ended_at)','(m["begins"][k] < ended_at)')],
"m08_came_after_from_the_begin": [('(when - m["settled"]).astype(float), np.nan)\n            c[f"{name}_came_with_after_events"]','(when - m["begins"]).astype(float), np.nan)\n            c[f"{name}_came_with_after_events"]')],
"m09_turn_carried_over_an_empty_line": [("(moved != 0) | empty | np.r_[True, empty[:-1]]","(moved != 0)")],
"m10_undone_only_beyond": [("v <= values[stack[-1]]","v < values[stack[-1]]")],
"m11_no_stop_at_the_halt": [("(at >= 0) & (when < closes)","(at >= 0)")],
"m12_fewer_than_K_left_at_zero": [("for k in range(k, len(LEVELS)): ","for k in range(0): ")],
"m13_depth_wrong_where_no_trade_opens_the_next_event": [('    return r\n\n\ndef _stands','    follows = np.minimum(r["end_rows"] + 1, len(r["trade"]) - 1)\n    r["depth"][0, 1:, ~r["trade"][follows]] += 1000\n    return r\n\n\ndef _stands')],
"m14_walk_not_held_against_the_rows": [("checks.need(_stands(lines, prices, total, i, best, best_size, totals, levels),","checks.need(True,")],
"m15_300s_span_is_299": [("span = seconds * NS_PER_SECOND","span = (seconds if file else seconds - 1) * NS_PER_SECOND")],
"m16_event_end_of_a_print_read_as_the_prints_time": [("settled=t_end[event],","settled=(moment if kind == 'print' else t_end[event]),")],
"m17_line_together_is_last_not_own": [('together = (k_with >= 0) & (m["settled"][np.clip(k_with, 0, last)] >= at)','together = (k_with >= 0) & (m["begins"][np.clip(k_with, 0, last)] == at)')],
"m18_K_levels_from_the_wrong_end_best_one_right": [("for j, price in enumerate(top):","for j, price in enumerate(top[:1] + ((prices[s][:deepest] if s == 0 else prices[s][::-1][:deepest]) if len(prices[s]) > 2 * deepest else top)[:max(0, len(top) - 1)]):")],
"m19_distance_at_or_before": [('at = np.searchsorted(g["moment"], when, "left") - 1','at = np.searchsorted(g["moment"], when, "right") - 1')],
"m20_since_events_one_more_for_a_line": [('else _between(t_end, since, m["begins"]), np.nan)','else _between(t_end, since, m["begins"]) + 1, np.nan)')],
}
only = sys.argv[1:]
for name, subs in M.items():
    if only and name[:3] not in only: continue
    d = OUT/"mut"/name
    shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for p in ("root","crypto_ng"): shutil.copytree(SRC/p, d/p, ignore=shutil.ignore_patterns("__pycache__"))
    t = text
    for a, b in subs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    (d/"root/look_ahead.py").write_text(t)
    (d/"t").mkdir(); shutil.copy(SRC/"tests/root/test_look_ahead.py", d/"t/test_look_ahead.py")
    env = dict(os.environ, PYTHONPATH=str(d), PYTHONDONTWRITEBYTECODE="1", RESEARCH_DAY="20231002")
    where = subprocess.run([sys.executable,"-c","from root import look_ahead as L; print(L.__file__)"],cwd=d,env=env,capture_output=True,text=True).stdout.strip()
    with open(d/"out.txt","w") as f:
        rc = subprocess.run([sys.executable,"-m","pytest","-q","--tb=line","-rf","-p","no:cacheprovider","--basetemp=/home/user/tmp-pytest/r1051/"+name[:3],"t/test_look_ahead.py"],cwd=d,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
    lines = [l[:260] for l in (d/"out.txt").read_text().splitlines() if l.startswith(("FAILED","ERROR")) or " passed" in l or " failed" in l or " error" in l]
    print("##", name, "file", where, "EXIT", rc); print("\n".join(lines), flush=True)
    if name != "m00_unchanged": shutil.rmtree("/home/user/tmp-pytest/r1051/"+name[:3], ignore_errors=True)
