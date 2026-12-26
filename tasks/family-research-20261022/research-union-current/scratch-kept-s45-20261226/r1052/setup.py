import subprocess, shutil, pathlib
B=pathlib.Path('/home/user/out/r1052/trees'); B.mkdir(exist_ok=True)
base=B/'m00_unchanged'; base.mkdir(exist_ok=True)
p1=subprocess.run(['git','-C','/home/user/Markets','archive','50c3069','root','crypto_ng','tests/root/test_swing_trades.py'],stdout=subprocess.PIPE,check=True)
subprocess.run(['tar','x','-C',str(base)],input=p1.stdout,check=True)
src=(base/'root/swing_trades.py').read_text()
M={
'm01_x1_from_the_origins_own_tick':[('int(np.searchsorted(w["exit"], origin, "right"))','int(np.searchsorted(w["exit"], origin, "left"))')],
'm02_b2_at_or_below':[('int(np.searchsorted(w["back"], origin, "right")), lambda v: v < level)','int(np.searchsorted(w["back"], origin, "right")), lambda v: v <= level)')],
'm03_guard_moves_without_a_dip':[('            state[1], state[2] = v, None\n','            elif state[2] is None and state[1] > state[0]:\n                state[0], state[3] = state[1], state[3] + 1\n            state[1], state[2] = v, None\n')],
'm04_handover_at_or_before':[('tick_of[x] < with_row)','tick_of[x] <= with_row)')],
'm05_b3_from_the_print_bail_itself':[('int(w["after"][int(w["up"][u]) - 1])','int(w["after"][j1])')],
'm06_x2_half_or_more':[('(2 * piece < highest + level)','(2 * piece <= highest + level)')],
'm07_holds_sides_not_turned':[('turn = np.where(own_way, 1, -1)','turn = np.where(own_way, 1, 1)')],
'm08_tie_given_to_one':[('return tick, " and ".join(SPOKE[x] for x in names if tick_of[x] == tick)','return tick, [SPOKE[x] for x in names if tick_of[x] == tick][0]')],
'm09_own_quote_at_the_closing_tick':[('moved = change(own[settled], own[e])','moved = change(own[settled], w["own_on_row"][tick])')],
'm10_x3q_not_read_at_the_origin':[('if own[settled] < state[0]:','if False:')],
'm11_x3q_guard_before_the_events_own_prints':[('        while j < n and eop[j] == e:                        #','        held_guard = state[0]\n        while j < n and eop[j] == e:                        #'),('if by_quote is None and own[e] < state[0]:','if by_quote is None and own[e] < held_guard:')],
'm12_x2_without_a_way_up':[(' & (highest > level)','')],
'm13_a8_break_at_the_print_not_counted':[('np.searchsorted(w["low_broke"], at, "right")','np.searchsorted(w["low_broke"], at, "left")')],
'm14_origin_lines_read_one_tick_later':[('origin_line20=STANDS[int(w["s20"][origin])], origin_line60=STANDS[int(w["s60"][origin])]','origin_line20=STANDS[int(w["s20"][min(origin + 1, len(w["s20"]) - 1)])], origin_line60=STANDS[int(w["s60"][min(origin + 1, len(w["s60"]) - 1)])]')],
'm15_clock_of_b2_wrong_on_the_four_other_kinds':[('f["b2_by_the_clock_received_ns"] = moment','moment = moment if prefix == "at_the_low" or tick_of["b2"] is None else int(received[tick_of["b2"]])\n            f["b2_by_the_clock_received_ns"] = moment')],
'm16_origin_columns_said_known_at_the_start':[('said the same way", AT_THE_ORIGIN_KNOWN)','said the same way", AT_THE_START)'),('the best bid at the origin, dollars (empty: none)", AT_THE_ORIGIN_KNOWN)','the best bid at the origin, dollars (empty: none)", AT_THE_START)')],
'm17_came_read_as_the_pages_shorthand':[('came = ~rides["the_peak"].astype(bool) & ~rides','came = ~rides')],
}
for name,ch in M.items():
    d=B/name
    if d.exists(): shutil.rmtree(d)
    shutil.copytree(base,d)
    t=src
    for a,b in ch:
        assert t.count(a)==1,(name,t.count(a),a)
        t=t.replace(a,b)
    (d/'root/swing_trades.py').write_text(t)
    compile(t,name,'exec')
    print(name,'ok')
