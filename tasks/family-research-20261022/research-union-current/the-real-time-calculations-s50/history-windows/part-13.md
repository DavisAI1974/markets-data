### W1518 | MK:tests/agent_program/test_live_platform.py | line 41 | characters 0 to 42 of 42
    return tip, live.commits_of(root, tip)

### W1519 | MK:tests/agent_program/test_live_platform.py | line 56 | characters 0 to 117 of 117
    reps = live.follow_commits(root, run, commits, platform=plat, graph_dir=tmp_path / "gA", exp_dir=tmp_path / "eA")

### W1520 | MK:tests/agent_program/test_live_platform.py | line 83 | characters 0 to 101 of 101
    again = live.follow(root, run, platform=plat, graph_dir=tmp_path / "gA", exp_dir=tmp_path / "eA")

### W1521 | MK:tests/agent_program/test_live_platform.py | line 93 | characters 0 to 123 of 123
    rep = live.follow(root, R0, at=commits[40], platform=_platform(root), graph_dir=tmp_path / "g", exp_dir=tmp_path / "e")

### W1522 | MK:tests/agent_program/test_live_platform.py | line 173 | characters 0 to 105 of 105
    early = next(c for c in commits if max(r["sequence"] for r in live.read_at(root, R0, c)["rows"]) > s)

### W1523 | MK:tests/agent_program/test_manifest_check.py | line 262 | characters 0 to 25 of 25
def _real_manifest(root):

### W1524 | MK:tests/agent_program/test_manifest_check.py | line 270 | characters 0 to 31 of 31
    text = _real_manifest(root)

### W1525 | MK:tests/agent_program/test_manifest_check.py | line 282 | characters 0 to 31 of 31
    text = _real_manifest(root)

### W1526 | MK:tests/agent_program/test_manifest_check.py | line 292 | characters 0 to 31 of 31
    text = _real_manifest(root)

### W1527 | MK:tests/agent_program/test_manifest_check.py | line 306 | characters 0 to 40 of 40
    m = json.loads(_real_manifest(root))

### W1528 | MK:tests/agent_program/test_manifest_check.py | line 318 | characters 0 to 31 of 31
    text = _real_manifest(root)

### W1529 | MK:tests/agent_program/test_manifest_check.py | line 332 | characters 0 to 31 of 31
    text = _real_manifest(root)

### W1530 | MK:tests/agent_program/test_manifest_check.py | line 391 | characters 0 to 57 of 57
    repo = _scratch(tmp_path, root, _real_manifest(root))

### W1531 | MK:tests/agent_program/test_manifest_check.py | line 408 | characters 0 to 118 of 118
    # real paper-rules/20261109/tasks/plan.md, both added in the one commit (the real root file came in a root commit)

### W1532 | MK:tests/agent_program/test_read_driver.py | line 43 | characters 0 to 131 of 131
    real = subprocess.run(["git", "-C", str(root), "show", f"{AT}:graph/nodes/Claim.jsonl"], capture_output=True, text=True).stdout

### W1533 | MK:tests/agent_program/test_research_sheet.py | line 299 | characters 0 to 114 of 114
    first = {(r["cell"], r["depth"], r["joint_json"]): r for r in csv.DictReader(gzip.open(own, "rt", newline=""))

### W1534 | MK:tests/agent_program/test_research_sheet.py | line 363 | characters 0 to 47 of 47
    with gzip.open(src, "rt", newline="") as f:

### W1535 | MK:tests/agent_program/test_research_together.py | line 12 | characters 0 to 49 of 49
from tools.decider import research_together as rt

### W1536 | MK:tests/agent_program/test_research_together.py | line 28 | characters 0 to 44 of 44
    return rt.together(path, FROM_NS, TO_NS)

### W1537 | MK:tests/agent_program/test_research_together.py | line 97 | characters 0 to 38 of 38
        real = rt._take(codes, labels)

### W1538 | MK:tests/agent_program/test_research_together.py | line 99 | characters 0 to 65 of 65
            t, w = rt._take(codes, np.roll(labels, one["slide"]))

### W1539 | MK:tests/agent_program/test_rule_ties.py | line 43 | characters 0 to 114 of 114
        pytest.skip(f"markets-data commit {GRAPH_AT} is not in the checkout {root}: the real record is not there")

### W1540 | MK:tests/agent_program/test_rule_ties.py | line 747 | characters 0 to 94 of 94
    if subprocess.run(["git", "-C", str(root), "cat-file", "-e", REAL_WRITE_AT + "^{commit}"],

### W1541 | MK:tests/agent_program/test_rule_ties.py | line 749 | characters 0 to 127 of 127
        pytest.skip(f"SKIPPED, NOT PASSED: markets-data commit {REAL_WRITE_AT} (the real write of ticket 07) is not in {root}")

### W1542 | MK:tests/agent_program/test_rule_ties.py | line 751 | characters 0 to 118 of 118
    arc = subprocess.run(["git", "-C", str(root), "archive", REAL_WRITE_AT, "graph"], capture_output=True, check=True)

### W1543 | MK:tests/agent_program/test_short_page.py | line 206 | characters 0 to 104 of 104
    assert "- sheet line 62: Ticket 29: who makes the gold set the readers are measured against?\n" in s

### W1544 | MK:tests/agent_program/test_stack_trader.py | line 98 | characters 0 to 69 of 69
    with gzip.open(out / st.TRADES_FILE, "rt", encoding="utf8") as f:

### W1545 | MK:tests/agent_program/test_stage3_proposer.py | line 47 | characters 0 to 96 of 96
    real = [json.loads(l) for l in (root / iar.RUNS_FILE).read_text().splitlines() if l.strip()]

### W1546 | MK:tests/agent_program/test_stage3_ratchet.py | line 116 | characters 0 to 64 of 64
def test_keep_and_revert_on_real_commits(tmp_path, root, clone):

### W1547 | MK:tests/agent_program/test_stage3_workflow.py | line 197 | characters 0 to 122 of 122
    env = {"PATH": os.environ["PATH"], "COMMITS": commits, "PROGRAM": "p.md", "RUNNER_TEMP": "/rt", "MARKETS_DATA": "/md"}

### W1548 | MK:tests/agent_program/test_stage4b_det.py | line 63 | characters 0 to 107 of 107
            real = [str(c) for n in names for c in (Path(n), Path(rel).parent / n) if (root / c).is_file()]

### W1549 | MK:tests/agent_program/test_stage4b_det.py | line 107 | characters 0 to 101 of 101
    raw = json.loads(_git(root, "show", f"{det.branch_ref('2023-10-02')}:CALC-sweeps-20231002.json"))

### W1550 | MK:tests/agent_program/test_stage4b_resolve.py | line 132 | characters 0 to 33 of 33
    real_graph = GraphStore(root)

### W1551 | MK:tests/agent_program/test_stage5a_context.py | line 288 | characters 0 to 65 of 65
    store, root, dirs = real["store"], real["root"], real["dirs"]

### W1552 | MK:tests/agent_program/test_stage5a_context.py | line 323 | characters 0 to 57 of 57
    root, graph = real["root"], real["scratch"] / "graph"

### W1553 | MK:tests/agent_program/test_stage6_swarm.py | line 61 | characters 0 to 15 of 15
def real(root):

### W1554 | MK:tests/agent_program/test_stage6_swarm.py | line 105 | characters 0 to 62 of 62
def scratch(real, root, tmp_path, day="2023-10-02", name="g"):

### W1555 | MK:tests/agent_program/test_stage6_swarm.py | line 203 | characters 0 to 78 of 78
def test_plan_for_each_trade_day_and_the_refusals(root, real, book, tmp_path):

### W1556 | MK:tests/agent_program/test_stage6_swarm.py | line 268 | characters 0 to 31 of 31
def _real_plan(root, tmp_path):

### W1557 | MK:tests/agent_program/test_stage6_swarm.py | line 276 | characters 0 to 57 of 57
def test_what_is_sent_to_the_model(real, root, tmp_path):

### W1558 | MK:tests/agent_program/test_stage6_swarm.py | line 279 | characters 0 to 37 of 37
    plan = _real_plan(root, tmp_path)

### W1559 | MK:tests/agent_program/test_stage6_swarm.py | line 306 | characters 0 to 98 of 98
def test_file_caller_hands_back_what_a_session_agent_put_there(real, root, worker_read, tmp_path):

### W1560 | MK:tests/agent_program/test_stage6_swarm.py | line 307 | characters 0 to 37 of 37
    plan = _real_plan(root, tmp_path)

### W1561 | MK:tests/agent_program/test_stage6_swarm.py | line 332 | characters 0 to 104 of 104
def test_every_returned_claim_is_written_or_kept_as_thrown_out(real, root, book, worker_read, tmp_path):

### W1562 | MK:tests/agent_program/test_stage6_swarm.py | line 333 | characters 0 to 38 of 38
    sc = scratch(real, root, tmp_path)

### W1563 | MK:tests/agent_program/test_stage6_swarm.py | line 377 | characters 0 to 101 of 101
def test_the_cutoff_splits_sent_to_review_and_held_with_none_lost(real, root, worker_read, tmp_path):

### W1564 | MK:tests/agent_program/test_stage6_swarm.py | line 378 | characters 0 to 38 of 38
    sc = scratch(real, root, tmp_path)

### W1565 | MK:tests/agent_program/test_stage6_swarm.py | line 381 | characters 0 to 35 of 35
        s2 = scratch(real, root, d)

### W1566 | MK:tests/agent_program/test_stage6_swarm.py | line 396 | characters 0 to 45 of 45
    s7 = scratch(real, root, tmp_path / "c7")

### W1567 | MK:tests/agent_program/test_stage6_swarm.py | line 402 | characters 0 to 116 of 116
def test_a_real_answer_set_against_another_real_events_cells_is_thrown_out_whole(real, root, worker_read, tmp_path):

### W1568 | MK:tests/agent_program/test_stage6_swarm.py | line 408 | characters 0 to 38 of 38
    sc = scratch(real, root, tmp_path)

### W1569 | MK:tests/agent_program/test_stage6_swarm.py | line 426 | characters 0 to 98 of 98
        R.load_worker_result(scratch(real, root, tmp_path, name="g6"), worker_read, "run:nothing")

### W1570 | MK:tests/agent_program/test_stage6_swarm.py | line 429 | characters 0 to 128 of 128
def test_the_first_real_read_of_the_old_contract_is_refused_where_it_holds_a_bare_number(real, root, old_worker_read, tmp_path):

### W1571 | MK:tests/agent_program/test_stage6_swarm.py | line 432 | characters 0 to 38 of 38
    sc = scratch(real, root, tmp_path)

### W1572 | MK:tests/agent_program/test_stage6_swarm.py | line 480 | characters 0 to 57 of 57
def _loaded(real, root, worker_read, tmp_path, name="g"):

### W1573 | MK:tests/agent_program/test_stage6_swarm.py | line 481 | characters 0 to 49 of 49
    sc = scratch(real, root, tmp_path, name=name)

### W1574 | MK:tests/agent_program/test_stage6_swarm.py | line 486 | characters 0 to 103 of 103
def test_refute_brief_has_each_claim_with_its_events_numbered_cells(real, root, worker_read, tmp_path):

### W1575 | MK:tests/agent_program/test_stage6_swarm.py | line 487 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1576 | MK:tests/agent_program/test_stage6_swarm.py | line 500 | characters 0 to 101 of 101
def test_refute_loader_one_evaluation_for_each_check(real, root, worker_read, refute_read, tmp_path):

### W1577 | MK:tests/agent_program/test_stage6_swarm.py | line 501 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1578 | MK:tests/agent_program/test_stage6_swarm.py | line 526 | characters 0 to 119 of 119
def test_a_contradiction_is_a_claim_of_its_own_with_a_contradicts_link(real, root, worker_read, refute_read, tmp_path):

### W1579 | MK:tests/agent_program/test_stage6_swarm.py | line 533 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1580 | MK:tests/agent_program/test_stage6_swarm.py | line 542 | characters 0 to 133 of 133
def test_a_check_for_a_claim_not_in_the_brief_is_kept_as_a_task_and_the_others_go_on(real, root, worker_read, refute_read, tmp_path):

### W1581 | MK:tests/agent_program/test_stage6_swarm.py | line 545 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1582 | MK:tests/agent_program/test_stage6_swarm.py | line 557 | characters 0 to 117 of 117
def test_one_check_that_raises_does_not_stop_the_others(real, root, worker_read, refute_read, tmp_path, monkeypatch):

### W1583 | MK:tests/agent_program/test_stage6_swarm.py | line 559 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1584 | MK:tests/agent_program/test_stage6_swarm.py | line 579 | characters 0 to 135 of 135
def test_synthesis_names_a_marked_claim_by_id_and_gives_none_of_its_words(real, root, worker_read, refute_read, tmp_path, monkeypatch):

### W1585 | MK:tests/agent_program/test_stage6_swarm.py | line 580 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1586 | MK:tests/agent_program/test_stage6_swarm.py | line 596 | characters 0 to 161 of 161
def test_the_refuters_brief_and_its_evaluation_name_a_marked_claim_by_id_and_give_none_of_its_words(real, root, worker_read, refute_read, tmp_path, monkeypatch):

### W1587 | MK:tests/agent_program/test_stage6_swarm.py | line 597 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1588 | MK:tests/agent_program/test_stage6_swarm.py | line 608 | characters 0 to 97 of 97
def test_synthesis_names_only_that_events_claims(real, root, worker_read, refute_read, tmp_path):

### W1589 | MK:tests/agent_program/test_stage6_swarm.py | line 609 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1590 | MK:tests/agent_program/test_stage6_swarm.py | line 635 | characters 0 to 114 of 114
def test_no_verdict_word_and_no_pooled_figure_on_any_node_or_link(real, root, worker_read, refute_read, tmp_path):

### W1591 | MK:tests/agent_program/test_stage6_swarm.py | line 636 | characters 0 to 51 of 51
    sc = _loaded(real, root, worker_read, tmp_path)

### W1592 | MK:tests/agent_program/test_stage6_swarm.py | line 653 | characters 0 to 113 of 113
def test_a_run_over_files_holds_its_budget_and_records_each_call(real, root, worker_read, refute_read, tmp_path):

### W1593 | MK:tests/agent_program/test_stage6_swarm.py | line 657 | characters 0 to 50 of 50
    sc = scratch(real, root, tmp_path, name="run")

### W1594 | MK:tests/agent_program/test_stage6_swarm.py | line 659 | characters 0 to 68 of 68
    probe = _loaded(real, root, worker_read, tmp_path, name="probe")

### W1595 | MK:tests/agent_program/test_stage6_swarm.py | line 686 | characters 0 to 52 of 52
    sc2 = scratch(real, root, tmp_path, name="run2")

### W1596 | MK:tests/agent_program/test_stage6_swarm.py | line 694 | characters 0 to 52 of 52
    sc3 = scratch(real, root, tmp_path, name="run3")

### W1597 | MK:tests/agent_program/test_stage6_swarm.py | line 707 | characters 0 to 69 of 69
        real, root, worker_read, refute_read, tmp_path, monkeypatch):

### W1598 | MK:tests/agent_program/test_stage6_swarm.py | line 710 | characters 0 to 50 of 50
    sc = scratch(real, root, tmp_path, name="run")

### W1599 | MK:tests/agent_program/test_stage6_swarm.py | line 711 | characters 0 to 68 of 68
    probe = _loaded(real, root, worker_read, tmp_path, name="probe")

### W1600 | MK:tests/agent_program/test_stage6_swarm.py | line 734 | characters 0 to 52 of 52
    sc2 = scratch(real, root, tmp_path, name="run2")

### W1601 | MK:tests/agent_program/test_take_blocks_in_one_message.py | line 37 | characters 0 to 74 of 74
    rows = [json.loads(ln) for ln in gzip.open(t, "rt", encoding="utf-8")]

### W1602 | MK:tests/root/test_outside.py | line 1 | characters 0 to 116 of 116
"""Checks of ROOT's `outside` part on the real source files (SPEC-outside.md). No made-up data: every test reads the

### W1603 | MK:tests/root/test_pin.py | line 1 | characters 0 to 114 of 114
"""Checks of ROOT's `pin` part (section G) on the real made tables. No made-up data. The check of every stored row

### W1604 | MK:tests/root/test_research_steps.py | line 391 | characters 0 to 105 of 105
    stored = [json.loads(line) for line in gzip.open(folder / "native-episodes-20231002.jsonl.gz", "rt")]

### W1605 | MK:tests/root/test_tape.py | line 121 | characters 0 to 114 of 114
    """Calculations live in root/calcs/ and receive ticks only through tape.for_calculations(). A calculation file

### W1606 | MK:tests/root/test_tape.py | line 127 | characters 0 to 66 of 66
    for path in sorted((REPO / 'root' / 'calcs').glob('**/*.py')):

### W1607 | MK:tools/decider/count_for_planning.py | line 75 | characters 0 to 55 of 55
    with opener(laid_path, "rt", encoding="utf8") as f:

### W1608 | MK:tools/decider/falsifier_checks.py | line 63 | characters 0 to 72 of 72
    return [json.loads(l) for l in gzip.open(p, "rt", encoding="utf-8")]

### W1609 | MK:tools/decider/falsifier_checks.py | line 68 | characters 0 to 103 of 103
    sig_lines = gzip.open(kept["signals.jsonl.gz"]["file"], "rt", encoding="utf-8").read().splitlines()

### W1610 | MK:tools/decider/lay_cl_signals.py | line 80 | characters 0 to 40 of 40
    with gzip.open(journal, "rt") as fh:

### W1611 | MK:tools/decider/research_cases.py | line 76 | characters 0 to 46 of 46
    with opener(path, "rt", newline="") as fh:

### W1612 | MK:tools/decider/research_sheet.py | line 709 | characters 0 to 48 of 48
    with gzip.open(path, "rt", newline="") as f:

### W1613 | MK:tools/decider/research_sheet.py | line 776 | characters 0 to 48 of 48
    with gzip.open(path, "rt", newline="") as f:

### W1614 | MK:tools/decider/row_deciders.py | line 123 | characters 0 to 102 of 102
    return gzip.open(packed, "rt", encoding="utf8") if packed.exists() else path.open(encoding="utf8")

### W1615 | MK:tools/decider/stack_compare.py | line 100 | characters 0 to 76 of 76
    with gzip.open(run_folder / st.TRADES_FILE, "rt", encoding="utf8") as f:

### W1616 | MK:tools/kgraph/extract.py | line 611 | characters 0 to 58 of 58
    with opener(transcript, "rt", encoding="utf-8") as fh:

### W1617 | MK:tools/kgraph/packet.py | line 44 | characters 0 to 102 of 102
invariance of the calculation that made the column, and it is checked where the column is made (ROOT),

### W1618 | MK:tools/kgraph/platform_scope.py | line 146 | characters 0 to 107 of 107
 - anything about the 2023 tape, ROOT, Frankie, Native, Granite, the dipole and the exhaustion as formulas;

### W1619 | MK:tools/kgraph/run_plan.py | line 189 | characters 0 to 29 of 29
    with op(path, "rt") as f:

### W1620 | MK:tools/kgraph/signal_packet.py | line 128 | characters 0 to 59 of 59
    commit = live.resolve_commit(root, run, at=at, ref=ref)

### W1621 | MK:tools/kgraph/signal_packet.py | line 129 | characters 0 to 50 of 50
    return live.read_at(root, run, commit)["rows"]

### W1622 | MK:tools/token_test/arms.py | line 81 | characters 0 to 113 of 113
def _request(arm, call, model, text_blocks, *, effort, max_tokens, cache, batch, rt, context_source, extra=None):

### W1623 | MK:tools/token_test/arms.py | line 90 | characters 0 to 85 of 85
         "purpose": call.get("purpose"), "purpose_family": rt["family"], "route": rt,

### W1624 | MK:tools/token_test/arms.py | line 136 | characters 0 to 114 of 114
                                         max_tokens=max_tokens, cache=False, batch=False, rt=routes[c["call_id"]],

### W1625 | MK:tools/token_test/arms.py | line 140 | characters 0 to 114 of 114
                                         max_tokens=max_tokens, cache=False, batch=False, rt=routes[c["call_id"]],

### W1626 | MK:tools/token_test/arms.py | line 155 | characters 0 to 114 of 114
                                         max_tokens=max_tokens, cache=False, batch=False, rt=routes[c["call_id"]],

### W1627 | MK:tools/token_test/arms.py | line 179 | characters 0 to 107 of 107
                                   batch=False, rt=routes[c["call_id"]], context_source="context_fn(call)",

### W1628 | MK:tools/token_test/arms.py | line 187 | characters 0 to 37 of 37
            rt = routes[r["call_id"]]

### W1629 | MK:tools/token_test/arms.py | line 188 | characters 0 to 34 of 34
            if not rt["in_table"]:

### W1630 | MK:tools/token_test/arms.py | line 190 | characters 0 to 30 of 30
            elif rt["urgent"]:

### W1631 | MK:tools/token_test/arms.py | line 191 | characters 0 to 129 of 129
                apart.append({"call_id": r["call_id"], "reason": f"urgent ({rt['family']}): needs an answer inside the session"})

### W1632 | MK:tools/token_test/baseline.py | line 241 | characters 0 to 109 of 109
        return [], f"no Granite job record (box job or critic spool) found under {root}", unreadable, not_rec

### W1633 | MK:tools/token_test/replay.py | line 299 | characters 0 to 23 of 23
        rt = res.result

### W1634 | MK:tools/token_test/replay.py | line 301 | characters 0 to 40 of 40
        err = getattr(rt, "error", None)

### W1635 | MK:tools/token_test/replay.py | line 309 | characters 0 to 110 of 110
        line.update({"cost": {"total": None, "why": f"batch result {rt.type}: no usage"}, "stop_reason": None,

### W1636 | MK:tools/token_test/replay.py | line 310 | characters 0 to 85 of 85
                     "result_type": rt.type, "result_reason": reason, "output": None,

### W1637 | MK:tools/token_test/replay.py | line 311 | characters 0 to 101 of 101
                     "output_not_given_because": f"batch result {rt.type}", "granite_output": go_out,

### W1638 | PTP:.github/workflows/live_ng_paper.yml | line 10 | characters 0 to 94 of 94
        description: Strategy policies to use with the NG contract identified by the live feed

### W1639 | PTP:crypto_ng/__init__.py | line 19 | characters 0 to 113 of 113
Nothing here may be imported by the Kalshi work, by ROOT's calculations or by a strategy. The trades it makes are

### W1640 | PTP:paper_platform/record_mbo.py | line 169 | characters 0 to 62 of 62
                raise CaptureFailure("live feed disconnected")

### W1641 | PTP:paper_platform/record_mbo.py | line 172 | characters 0 to 69 of 69
                raise CaptureFailure("live feed heartbeat timed out")

### W1642 | PTP:paper_platform/record_mbo.py | line 193 | characters 0 to 85 of 85
                    raise CaptureFailure("live feed closed with an error") from error

### W1643 | PTP:paper_platform/run_clock.py | line 26 | characters 0 to 101 of 101
    clock, in seconds. This is for a run that follows the live feed: only there do the wall clock and

### W1644 | PTP:paper_platform/session.py | line 244 | characters 0 to 106 of 106
        # A run that follows the live feed stops before 5 pm Eastern when its 5.75 hours would land in the

### W1645 | PTP:paper_platform/static/htmx-2.0.8/htmx.min.js | line 1 | characters 17883 to 20396 of 51250
ush(i)}n++}return t}function tt(e,t,n){return Ge.exec(e.charAt(0))&&e!=="true"&&e!=="false"&&e!=="this"&&e!==n&&t!=="."}function nt(r,o,i){if(o[0]==="["){o.shift();let e=1;let t=" return (function("+i+"){ return (";let n=null;while(o.length>0){const s=o[0];if(s==="]"){e--;if(e===0){if(n===null){t=t+"true"}o.shift();t+=")})";try{const l=On(r,function(){return Function(t)()},function(){return true});l.source=t;return l}catch(e){fe(te().body,"htmx:syntax:error",{error:e,source:t});return null}}}else if(s==="["){e++}if(tt(s,n,i)){t+="(("+i+"."+s+") ? ("+i+"."+s+") : (window."+s+"))"}else{t=t+s}n=o.shift()}}}function O(e,t){let n="";while(e.length>0&&!t.test(e[0])){n+=e.shift()}return n}function rt(e){let t;if(e.length>0&&Ye.test(e[0])){e.shift();t=O(e,Qe).trim();e.shift()}else{t=O(e,E)}return t}const ot="input, textarea, select";function it(e,t,n){const r=[];const o=et(t);do{O(o,C);const l=o.length;const c=O(o,/[,\[\s]/);if(c!==""){if(c==="every"){const u={trigger:"every"};O(o,C);u.pollInterval=d(O(o,/[,\[\s]/));O(o,C);var i=nt(e,o,"event");if(i){u.eventFilter=i}r.push(u)}else{const f={trigger:c};var i=nt(e,o,"event");if(i){f.eventFilter=i}O(o,C);while(o.length>0&&o[0]!==","){const a=o.shift();if(a==="changed"){f.changed=true}else if(a==="once"){f.once=true}else if(a==="consume"){f.consume=true}else if(a==="delay"&&o[0]===":"){o.shift();f.delay=d(O(o,E))}else if(a==="from"&&o[0]===
":"){o.shift();if(Ye.test(o[0])){var s=rt(o)}else{var s=O(o,E);if(s==="closest"||s==="find"||s==="next"||s==="previous"){o.shift();const h=rt(o);if(h.length>0){s+=" "+h}}}f.from=s}else if(a==="target"&&o[0]===":"){o.shift();f.target=rt(o)}else if(a==="throttle"&&o[0]===":"){o.shift();f.throttle=d(O(o,E))}else if(a==="queue"&&o[0]===":"){o.shift();f.queue=O(o,E)}else if(a==="root"&&o[0]===":"){o.shift();f[a]=rt(o)}else if(a==="threshold"&&o[0]===":"){o.shift();f[a]=O(o,E)}else{fe(e,"htmx:syntax:error",{token:o.shift()})}O(o,C)}r.push(f)}}if(o.length===l){fe(e,"htmx:syntax:error",{token:o.shift()})}O(o,C)}while(o[0]===","&&o.shift());if(n){n[t]=r}return r}function st(e){const t=a(e,"hx-trigger");let n=[];if(t){const r=Q.config.triggerSpecsCache;n=r&&r[t]||it(e,t,r)}if(n.length>0){return n}else if(h(e,"form")){return[{trigger:"submit"}]}else if(h(e,'input[type="button"], input[type="submit"]')){return[{trigger:"click"}]}else if(h(e,ot)){return[{trigger:"change"}]}else{return[{trigger:"click"}]}}function lt(e){oe(e).cancelled=true}function ct(e,t,n){const r=oe(e);r.timeout=b().setTimeout(function(){i

### W1646 | PTP:paper_platform/static/htmx-2.0.8/htmx.min.js | line 1 | characters 24825 to 26628 of 51250
ith(name(), "hx-on-") or starts-with(name(), "data-hx-on-") ]]');function Ot(e,t){if(Et(e)){t.push(ce(e))}const n=Ct.evaluate(e);let r=null;while(r=n.iterateNext())t.push(ce(r))}function Ht(e){const t=[];if(e instanceof DocumentFragment){for(const n of e.childNodes){Ot(n,t)}}else{Ot(e,t)}return t}function Tt(e){if(e.querySelectorAll){const n=", [hx-boost] a, [data-hx-boost] a, a[hx-boost], a[data-hx-boost]";const r=[];for(const i in jn){const s=jn[i];if(s.getSelectors){var t=s.getSelectors();if(t){r.push(t)}}}const o=e.querySelectorAll(R+n+", form, [type='submit'],"+" [hx-ext], [data-hx-ext], [hx-trigger], [data-hx-trigger]"+r.flat().map(e=>", "+e).join(""));return o}else{return[]}}function Rt(e){const t=At(e.target);const n=Nt(e);if(n){n.lastButtonClicked=t}}function qt(e){const t=Nt(e);if(t){t.lastButtonClicked=null}}function At(e){return g(ce(e),"button, input[type='submit']")}function Lt(e){return e.form||g(e,"form")}function Nt(e){const t=At(e.target);if(!t){return}const n=Lt(t);if(!n){return}return oe(n)}function It(e){e.addEventListener("click",Rt);e.addEventListener("focusin",Rt);e.addEventListener("focusout",qt)}function Dt(t,e,n){const r=oe(t);if(!Array.isArray(r.onHandlers)){r.onHandlers=[]}let o;const i=function(e){On(t,function(){if(ft(t)){return}if(!o){o=new Function("event",n)}o.call(t,e)})};t.addEventListener(e,i);r.onHandlers.push({event:e,listener:i})}function
 Pt(t){Pe(t);for(let e=0;e<t.attributes.length;e++){const n=t.attributes[e].name;const r=t.attributes[e].value;if(l(n,"hx-on")||l(n,"data-hx-on")){const o=n.indexOf("-on")+3;const i=n.slice(o,o+1);if(i==="-"||i===":"){let e=n.slice(o+1);if(l(e,":")){e="htmx"+e}else if(l(e,"-")){e="htmx:"+e.slice(1)}else if(l(e,"htmx-")){e="htmx:"+e.slice(5)}Dt(t,e,r)}}}}function kt(t){ae(t,"htmx:beforeProcessNode");c

### W1647 | PTP:paper_platform/test_cl_observations.py | line 58 | characters 0 to 88 of 88
    # Contains real timer-driven closes for both rules without reaching a file boundary.

### W1648 | PTP:root/__init__.py | line 1 | characters 0 to 103 of 103
"""ROOT, rebuilt from 2026-11-16: the first calculations from the order tape, pinned onto one timeline.

### W1649 | PTP:root/calcs/__init__.py | line 1 | characters 0 to 108 of 108
"""ROOT part 2: the calculations added on top of the foundation, one file each. A calculation receives ticks

### W1650 | PTP:root/calcs/flow_peak.py | line 1 | characters 0 to 113 of 113
"""ROOT part 2, calculation `flow_peak`: the signed trade flow at every tick, and every exhaustion peak (Step 1).

### W1651 | PTP:root/calcs/leg_peaks.py | line 1 | characters 0 to 107 of 107
"""ROOT part 2, calculation `leg_peaks`: the trade legs beside the peaks (Step 2, piece I, the print legs).

### W1652 | PTP:root/calcs/peak_links.py | line 1 | characters 0 to 104 of 104
"""ROOT part 2, calculation `peak_links`: how each peak stands to the peaks around it (Step 2, piece A).

### W1653 | PTP:root/calcs/peak_story.py | line 1 | characters 0 to 96 of 96
"""ROOT part 2, calculation `peak_story`: what each peak did before and after (Step 1, piece 2).

### W1654 | PTP:root/calcs/quote_runs.py | line 1 | characters 0 to 117 of 117
"""ROOT part 2, calculation `quote_runs`: the runs of the best bid and of the best ask (Step 2, piece I, first part).

### W1655 | PTP:root/outside.py | line 13 | characters 0 to 115 of 115
drive market price in rt markets!! We have hourly temps available for each day. Use them"): no fund standing over a

### W1656 | PTP:root/outside.py | line 330 | characters 0 to 100 of 100
    shared = sorted({rt for (m, rt) in runs if m == 'GFS'} & {rt for (m, rt) in runs if m == 'NAM'})

### W1657 | PTP:root/outside.py | line 363 | characters 0 to 107 of 107
    """Observed weather hour by hour (Greg, 2026-11-17: "The temp changes are what drive market price in rt

