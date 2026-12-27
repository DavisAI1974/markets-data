"""THE STACKS THE FIRST PAPER RUN OFFERS (forty-ninth session, job 1), written as a file in the walk's own form (a list of
{why, starts, count, layers, out, prove}, read by root.fitting_walk.from_file).

NOTHING IS PICKED ANEW HERE AND NOTHING IS RANKED: the list is (1) the architect's five bases as they stand (the walk's own
BASES, his count); (2) the same five with the count on our low; (3) EVERY ROW THE ENTRY "N-27, THE THIRD LAY OF THE WALK" NAMES
in its kept output K.6 (reading/read_l_entry_rows.py, parts A, B and the third-lay part of C: both sides of a layer where the
entry laid both, the conditions C-2 to C-6 among them); (4) the cell of condition C-1 (the five kinds left at the first of x3p
and the turning, each count, and with the rule `prove`). A stack said twice is written once. The order is the order of this
file's parts. It reads NO result: the count of trades a stack took on a trade day is read from the walk's placed files by
count_first_run_trades.py, apart."""
import json
import sys
from pathlib import Path

from root import fitting_walk as P
from root import swing_fitting as SF

T, KEPT, HIS = P.TURNING, P.HIS, P.HIS_COUNT
LOW8 = ("line60", "fall_into_the_low_at_0_8", KEPT)
F60, UL, FIVE, PUSH, C14 = P.F60, P.UNDER_THE_LOW, list(P.FIVE), P.BIG_PUSH, P.BIG_AGAINST
OUT, SEEN = [], set()


def add(part, what, starts, count, layers, way, prove=False):
    s = P.spec(list(starts), tuple(count) if count else None, [tuple(l) for l in layers], tuple(way), prove)
    why = P.why_not_said(s)
    assert why is None, (what, why)
    k = P.key_of(s)
    if k in SEEN:
        return
    SEEN.add(k)
    OUT.append(dict(part=part, said_as=what, key=k, words=P.words_of(s)))


def M(name, word):
    return ("member", name, word)


L20W = lambda w: M(f"origin_line20_flips_with_less_against_{w}_weighted", "above zero")
A = lambda line, s, t: (P.FLIP_AGAINST, line, s, t)

for name, s in P.BASES.items():
    add("1, his five bases as they stand", name, s["starts"], s["count"], s["layers"], s["out"], s["prove"])
for name, s in P.BASES.items():
    add("2, the same five with the count on our low", name + ", the count on our low", s["starts"], LOW8, s["layers"], s["out"], s["prove"])

p = "3, the rows the entry names (K.6, part A: the positive numbers better)"
add(p, "the flip stack, the count on our low: held to the turning", [F60], LOW8, [PUSH], (T,))
add(p, "the flip stack, the count on our low: held, with his next big flip against", [F60], LOW8, [PUSH], (T, C14))
add(p, "the flip stack, the count on our low: held, with the next flip against at 0.9 in fall_into_the_low on line60", [F60], LOW8, [PUSH], (T, A("line60", "fall_into_the_low", 9)))
add(p, "the flip stack, the count on our low: under bail 3, with his next big flip against", [F60], LOW8, [PUSH], ("b3", T, C14))
add(p, "the higher-low stack, the count on our low: held to the turning", [UL], LOW8, [], (T,))
add(p, "the higher-low stack, the count on our low: held, with the next flip against at 0.7 in print_steps on line20", [UL], LOW8, [], (T, A("line20", "print_steps", 7)))
add(p, "the higher-low stack, the count on our low: held, with his next big flip against", [UL], LOW8, [], (T, C14))
add(p, "the higher-low stack, the count on our low: held + the last call of line60's low stands at the bail level", [UL], LOW8, [M("line60_last_call_low_steps_from_the_bail_level", "zero")], (T,))
add(p, "the higher-low stack, the count on our low: held + a second count on line20, weighted by the mean of the four, with the trade", [UL], LOW8, [L20W(SF.MEAN)], (T,))
add(p, "the higher-low stack, the count on our low: held + the larger size of the best 3 levels with the trade", [UL], LOW8, [M("origin_size_of_the_best_3_levels", "with the trade")], (T,))
add(p, "the five kinds, the count on our low: held to the turning", FIVE, LOW8, [], (T,))
add(p, "the five kinds, the count on our low: held + it ended a push at or above 0.9 in the mean of the four on line20", FIVE, LOW8, [("push", "line20", SF.MEAN, 9)], (T,))
add(p, "the five kinds, the count on our low: held + a second count on line20, weighted by the mean of the four, with the trade", FIVE, LOW8, [L20W(SF.MEAN)], (T,))
add(p, "the five kinds, the count on our low: with his next big flip against", FIVE, LOW8, [], (T, C14))
add(p, "the five kinds, the count on our low: with his next big flip against + it ended a push at or above 0.6 in the mean of the four on line60", FIVE, LOW8, [("push", "line60", SF.MEAN, 6)], (T, C14))
add(p, "the five kinds, the count on our low: with his next big flip against + the last flip of line60 at or above 0.6 in the mean of the four: with the trade", FIVE, LOW8, [("last flip at or above", "line60", SF.MEAN, 6, P.WITH)], (T, C14))
add(p, "the five kinds, the count on our low: with his next big flip against + it ended a push at or above 0.8 in print_steps on line20", FIVE, LOW8, [("push", "line20", "print_steps", 8)], (T, C14))

p = "3, the rows the entry names (K.6, part B: the negative numbers to level; the conditions C-2 to C-6 are among them)"
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    h = f"the higher-low stack under the ride exit x2 and the turning, {nm}: "
    add(p, h + "as it stands", [UL], count, [], ("x2", T))
    add(p, h + "+ the larger size at the best quote with the trade", [UL], count, [M("origin_size_at_the_best_quote", "with the trade")], ("x2", T))
    add(p, h + "+ the larger size at the best quote against the trade (C-5)", [UL], count, [M("origin_size_at_the_best_quote", "against the trade")], ("x2", T))
    add(p, h + "+ the dipole with the trade", [UL], count, [("dipole",)], ("x2", T))
    add(p, h + "+ the dipole not with the trade (C-5)", [UL], count, [M("dipole_with_at_the_origin", "false")], ("x2", T))
    add(p, h + "+ the 20-second line with the trade", [UL], count, [M("origin_line20", "with the trade")], ("x2", T))
    add(p, h + "+ a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("x2", T))
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    h = f"the higher-low stack under the guard at the print x3p and the turning, {nm}: "
    add(p, h + "as it stands", [UL], count, [], ("x3p", T))
    add(p, h + "+ a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("x3p", T))
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    h = f"the higher-low stack under the exit state x1 and the turning (C-2), {nm}: "
    add(p, h + "as it stands", [UL], count, [], ("x1", T))
    add(p, h + "+ a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("x1", T))
    add(p, h + "+ the larger size at the best quote with the trade", [UL], count, [M("origin_size_at_the_best_quote", "with the trade")], ("x1", T))
    add(p, h + "with the rule prove", [UL], count, [], ("x1", T), True)
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    h = f"the higher-low stack under bail 3, the turning and his next big flip against, {nm}: "
    add(p, h + "as it stands", [UL], count, [], ("b3", T, C14))
    add(p, h + "+ it ended a push at or above 0.7 in prints on line20", [UL], count, [("push", "line20", "prints", 7)], ("b3", T, C14))
    add(p, h + "+ the last flip of line60 at or above 0.6 in the mean of the four: with the trade", [UL], count, [("last flip at or above", "line60", SF.MEAN, 6, P.WITH)], ("b3", T, C14))
    add(p, h + "+ a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("b3", T, C14))
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    h = f"the five kinds under the turning and his next big flip against (C-4), {nm}: "
    add(p, h + "as it stands", FIVE, count, [], (T, C14))
    add(p, h + "+ a second count on line20, weighted by print steps, with the trade", FIVE, count, [L20W("print_steps")], (T, C14))
    add(p, h + "+ a second count on line20, print steps at 0.3, with the trade", FIVE, count, [M("origin_line20_flips_with_less_against_print_steps_at_0_3", "above zero")], (T, C14))
    add(p, h + "+ it ended a push at or above 0.6 in the mean of the four on line60", FIVE, count, [("push", "line60", SF.MEAN, 6)], (T, C14))
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    h = f"the five kinds under the ride exit x2 and the turning (C-3), {nm}: "
    add(p, h + "as it stands", FIVE, count, [], ("x2", T))
    add(p, h + "+ a second count on line20, weighted by print steps, with the trade", FIVE, count, [L20W("print_steps")], ("x2", T))
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    h = f"the flip stack under bail 3, the turning and his next big flip against, {nm}: "
    add(p, h + "as it stands", [F60], count, [PUSH], ("b3", T, C14))
    add(p, h + "+ the 20-second line with the trade", [F60], count, [PUSH, M("origin_line20", "with the trade")], ("b3", T, C14))

p = "3, the rows the entry names (K.6, part C: the count on our low as the count, his count's side at the origin as a layer)"
for nm, starts, layers, mem in (("the flip stack held", [F60], [PUSH], f"count_at_the_origin_with_less_against_{SF.MEAN}_at_0_9"),
                               ("the higher-low stack held", [UL], [], f"origin_line60_flips_with_less_against_{SF.MEAN}_at_0_9"),
                               ("the five kinds held", FIVE, [], f"origin_line60_flips_with_less_against_{SF.MEAN}_at_0_9")):
    for word, said in (("above zero", "his count with the trade"), ("below zero", "his count against the trade"), ("zero", "his count at zero")):
        add(p, f"{nm}, the count on our low: {said}", starts, LOW8, layers + [M(mem, word)], (T,))

p = "4, the cell of condition C-1 (the five kinds left at the first of x3p and the turning)"
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    add(p, f"the five kinds under the guard at the print x3p and the turning, {nm}: as it stands", FIVE, count, [], ("x3p", T))
    add(p, f"the five kinds under the guard at the print x3p and the turning, {nm}: with the rule prove", FIVE, count, [], ("x3p", T), True)

here = Path(__file__).resolve().parent
items = []
for o in OUT:
    starts, count, layers, out, prove = json.loads(o["key"])
    items.append(dict(why=f"{o['part']}: {o['said_as']}", starts=starts, count=count, layers=layers, out=out, prove=prove))
(here / "first-paper-run-stacks.json").write_text(json.dumps(items, indent=0) + "\n")
(here / "first-paper-run-stacks-said.json").write_text(json.dumps(OUT, indent=1) + "\n")
back = P.from_file(here / "first-paper-run-stacks.json")
assert [P.key_of(s) for _, s in back] == [o["key"] for o in OUT], "the file read back is not the list written"
parts = {}
for o in OUT:
    parts[o["part"]] = parts.get(o["part"], 0) + 1
print(f"stacks written: {len(OUT)} (each said once), read back equal by the walk's own reader")
for k, n in parts.items():
    print(f"   {n:>3}  {k}")
