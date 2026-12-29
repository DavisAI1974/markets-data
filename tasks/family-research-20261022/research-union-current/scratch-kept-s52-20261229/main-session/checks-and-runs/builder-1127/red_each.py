"""Each new string assertion on its own, over the fixed part of the programs in the current folder. Names only are printed."""
import sys
sys.path.insert(0, ".")
from root import fitting_walk as FW
from tools.decider import agent_question as aq, agent_sample as sample, stack_trader as st
f = aq.fixed_part(st.load_stacks(sys.argv[1]), "named")
join = {n: w for n, w, _ in FW.STR.OWN}
calls = {n: w for n, w, _ in FW.SF.CALL_OWN}
got = [("A-1 take with one of the ten", "A take whose way out holds one of the ten is recorded with its reason and not laid where the line's `apart` is true" in f),
       ("A-1 take with none of the ten", "a take whose way out holds none of the ten is recorded and not laid where the line's `apart_free` is true" in f),
       ("A-1 closed at the origin or no quote", "a take is likewise not laid where the line is closed at the origin for the way out you name, or a quote is missing at the origin" in f),
       ("A-1 the apart line", "On a line that is `apart` none of the ten is read at the origin and no close of the ten comes; its row still carries its quotes, its dipole's word and its members" in f),
       ("A-1 the old sentence gone", "for an apart line nothing is read at the origin and no close comes" not in f),
       ("A-1 a call with no low", "; empty: " + FW.SF.NO_LOW in f),
       ("B-1 none yet in last_call", "in last_call, no call of that line to that way has been handed" in f)]
got += [(f"B-2 {m}", f"table 0: {join[m]}; table 1: {calls[m]}" in f) for m in
        ("start_steps_from_the_bail_level", "origin_own_quote_steps_from_the_bail_level",
         "start_steps_above_the_trade_days_low_so_far", "start_place_in_the_trade_days_range_so_far")]
got += [("B-3 line60 after line20", f"m__origin_line20: {join['origin_line20']} | m__origin_line60: " in f),
        ("B-3 low_line and that file", "(`low_line` is not handed) (that file is not handed)" in f)]
got += [(f"B-3 bracket {n}", f"(`{n}` is not handed)" in f) for n in
        ("level_at_the_event_end", "back_of_is", "back_in_own_quote_steps_from_bail_2", "back_in_other_quote_steps_from_bail_2", "root.look_ahead")]
got += [("B-3 NOT_HERE gone", "NOT_HERE" not in f), ("B-3 very columns gone", "the very columns a decider is handed" not in f),
        ("B-3 the tie rule", "(of several at one tick the one with the highest hump number)" in f),
        ("B-3 bail level said once", "THE BAIL LEVEL: THE BAIL LEVEL" not in f), ("B-3 no ').);'", "read.);" not in f and "cannot be read);" in f)]
got += [(f"B-4 {what}", words in f) for what, words in (
    ("with or without m__", "with or without the `m__` it carries"),
    ("a layer no stack holds", "A layer no stack holds is named by its pieces (the member, the form, the line)."),
    ("turning words", '`turning` or "the count turning"'),
    ("print across words", '`print across` or "the print across the trade day\'s first print"'),
    ("flip against words", '`flip against` or "the next flip of <line> at or above 0.<tenth> in `<standing>`, against the trade"'),
    ("count layer form", '("the count is with the trade (line, `form`, read as: reading)" among them)'))]
got += [("B-4 standing columns in tables", "standing__prints, standing__contracts" in aq.fixed_part(st.load_stacks(sys.argv[1]), "tables")),
        ("B-5 as far as reported", "a broken stream's output is counted only as far as the stream reported it" in sample.NOT_IN_THE_SUM),
        ("B-5 can be higher", "can be higher than the sum by that request's output" in sample.NOT_IN_THE_SUM)]
for name, ok in got:
    print("green" if ok else "RED  ", name)
print(f"{len(got)} assertions; red: {sum(1 for _, ok in got if not ok)}")
