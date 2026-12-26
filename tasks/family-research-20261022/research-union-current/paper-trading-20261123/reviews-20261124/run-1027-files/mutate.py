"""Reviewer 1027: can the laid check fail. The check's own four assertions functions run on a walk where one exit's saying is changed in memory (no file is changed)."""
import sys, io, contextlib
sys.path.insert(0, "/home/user/out/r1027/src")
from tests.agent_program import test_wiring_job_d_laid as T
from tests.agent_program import test_row_feed_run as base
from tools.decider import feed_rows as fr
fr.load_engine(base.PLATFORM)
from tools.decider import row_deciders as rd
was, was_closes = rd.exit_readers, rd.Laid._closes
def never(name):
    def f(): return [(n, h, (lambda s: ("stay", "changed", {})) if n == name else says, r) for n, h, says, r in was()]
    return f
def drop_rule_close(self, rows): return [k for k in was_closes(self, rows) if k[0] != "CL09"]
for label, readers, closes in (("as it is", was, was_closes), ("exit state never closes", never("line_against_the_trade_once_the_dipole_is_with (exit)"), was_closes),
                        ("o4 never closes", never("o4_step_against"), was_closes), ("the step exit never closes", never("step_with_the_20s_line_on_its_side (exit)"), was_closes),
                        ("CL09's own closes lost", was, drop_rule_close)):
    rd.exit_readers, rd.Laid._closes = readers, closes
    w = T.walk_the_driver(base.TO_NS)
    for t in (T.test_d1_every_start_is_beside_every_exit_and_a_laid_trade_says_what_it_cannot_read, T.test_d1_the_laid_starts_and_their_ends_against_the_stored_lines,
              T.test_d1_no_line_rests_on_a_later_tick_a_shorter_stretch_writes_the_same_lines_up_to_its_end):
        try:
            with contextlib.redirect_stdout(io.StringIO()): t(w)
            print(label, "|", t.__name__[8:60], "| passes")
        except AssertionError as e: print(label, "|", t.__name__[8:60], "| FAILS", str(e)[:120].replace("\n", " "))
