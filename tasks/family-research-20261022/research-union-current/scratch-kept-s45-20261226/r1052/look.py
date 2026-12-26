import sys, json, numpy as np, pandas as pd, pyarrow.parquet as pq, collections
D=sys.argv[1]; P=sys.argv[2]; R=f'/home/user/out/rows/{D}'
rec=json.load(open(f'{P}/SWING-TRADES-{D}.json'))
t=pq.read_table(f'{P}/research-swing-trades-{D}.parquet').to_pandas()
low=pq.read_table(f'{R}/afterwards/swing-lows/research-swing-lows-{D}.parquet',columns=['low_line','direction','print_position_on_tape']).to_pandas()
s3=pq.read_table(f'{R}/afterwards/swing-candidates/research-swing-candidates-{D}.parquet',columns=['candidate','direction','print_position_on_tape']).to_pandas()
s5=pq.read_table(f'{R}/afterwards/swing-bails/research-swing-bails-{D}.parquet',columns=['candidate','bail2_fired','bail2_received_ns','bail3_fired','bail3_print_position_on_tape','print_position_on_tape','direction']).to_pandas()
n=len(low)
print('DAY',D,'lines',len(t),'lows',n)
for nm,x in(('step3',s3),('step5',s5)): print(nm,'first lines are the lows in order:',bool((x.direction[:n].values==low.direction.values).all() and (x.print_position_on_tape[:n].values==low.print_position_on_tape.values).all()), 'later lines a new price:',int((x.candidate[n:]=='a new price').sum()))
al=t[t.no_start==''].copy()
# all kinds against step 5 by the valley's own low
key={(a,b):i for i,(a,b) in enumerate(zip(low.print_position_on_tape,low.direction))}
bad3=badc=miss=0; hit=0
for r in al.itertuples():
    i=r.earliest_low_line if r.kind in('at the low','above','higher, under the low') else key.get((r.first_seen_position_on_tape,r.direction))
    if i is None: miss+=1; continue
    hit+=1
    e3=s5.bail3_print_position_on_tape[i] if s5.bail3_fired[i] else None
    ec=s5.bail2_received_ns[i] if s5.bail2_fired[i] else None
    a=r.b3_print_position_on_tape; b=t.b2_by_the_clock_received_ns
    if (e3 is None)!=bool(pd.isna(a)) or (e3 is not None and int(e3)!=int(a)): bad3+=1
print('b3 every kind against step 5 by the valley: held',hit,'differ',bad3,'no valley line',miss)
tab=pq.read_table(f'{P}/research-swing-trades-{D}.parquet',columns=['b2_by_the_clock_received_ns','no_start','kind','earliest_low_line','first_seen_position_on_tape','direction']).to_pylist()
ns=pq.read_table(f'{R}/afterwards/swing-bails/research-swing-bails-{D}.parquet',columns=['bail2_received_ns']).to_pydict()['bail2_received_ns']
for r in tab:
    if r['no_start']: continue
    i=r['earliest_low_line'] if r['kind'] in('at the low','above','higher, under the low') else key[(r['first_seen_position_on_tape'],r['direction'])]
    e=ns[i] if s5.bail2_fired[i] else None
    if e!=r['b2_by_the_clock_received_ns']: badc+=1
print('b2 by the clock every kind against step 5: differ',badc)
W=['b1','bq','b2','b3','x1','x2','x3p','x3q','j1','j2']
for d in('up','down'):
  own,oth=('origin_best_bid','origin_best_ask') if d=='up' else ('origin_best_ask','origin_best_bid')
  for k in t.kind.unique():
    a=al[(al.direction==d)&(al.kind==k)]; c=t[(t.direction==d)&(t.kind==k)]
    gap=((a.origin_best_ask-a.origin_best_bid)*1000).round()
    x=((a.origin_line20=='against the trade')&(a.origin_line60=='with the trade'))
    both=(a.x1_ticks_from_the_origin==1)
    print(f'\n== {D} {d} | {k}: starts {len(c)} lows {c.lows_it_stands_for.sum()} most lows on one {c.lows_it_stands_for.max()} no_start {len(c)-len(a)}; origin: gap tenths {np.nanpercentile(gap,[0,10,50,90,100])} no own q {int(a[own].isna().sum())} no other {int(a[oth].isna().sum())}; dipole with {int(a.dipole_with_at_the_origin.sum())}; x1 state already stood {int(x.sum())}; x1 at the very next tick {int(both.sum())}; start already guard moved at x3q origin {int(((a.x3q=="closed at the origin")&(a.x3q_guard_moves>0)).sum())}; share print w other kinds {int((a.other_kinds_at_this_print_side_and_bail_level!="").sum())}')
    for w in W:
      e=a[w].value_counts(); s=a[a[w]=='closed']; q=s[f'{w}_own_quote_steps_from_the_origin']; g=gap[s.index]
      res=s[f'{w}_result'].value_counts()
      print(f"  {w:4} closed {len(s)} origin {int(e.get('closed at the origin',0))} nolife {int(a[w].str.startswith('no life').sum())} open {int(e.get('open at the end of the trade day',0))} | above {res.get('above',0)} same {res.get('unchanged',0)} below {res.get('below',0)} noq {res.get('no own-side quote',0)} | above more than the gap {int((q>g).sum())} | distinct closing ticks {s[f'{w}_position_on_tape'].nunique()} | median s {s[f'{w}_seconds_from_the_origin'].median():.2f} max s {s[f'{w}_seconds_from_the_origin'].max():.0f} | within the same ns {int((s[f'{w}_seconds_from_the_origin']==0).sum())}")
    j=rec['counts'][d][k]['j1_and_the_handover']; print('  j1/j2',j, 'j1 spoke',dict(a.j1_spoke.value_counts()),'j2',dict(a.j2_spoke.value_counts()))
    tie=a[(a.b3_position_on_tape==a.dipole_first_with_position_on_tape)&a.b3_position_on_tape.notna()]
    print('  b3 at the very tick the dipole comes over',len(tie),'| guard moved before x3p close',int(((a.x3p=='closed')&(a.x3p_guard_moves>0)).sum()),'x3q',int(((a.x3q=='closed')&(a.x3q_guard_moves>0)).sum()),'| x2_then',dict(a.x2_then.value_counts()), '| clock earlier than tick',int((a.b2_by_the_clock_seconds_before_the_tick>0).sum()),'clock filled tick open',int((a.b2_by_the_clock_received_ns.notna()&(a.b2=='open at the end of the trade day')).sum()))
def show(x,ind=0):
    for k,v in x.items():
        if isinstance(v,dict) and 'lines' in v: print(' '*ind,k,{a:b for a,b in v.items() if not isinstance(b,(dict,list))}); show({a:b for a,b in v.items() if isinstance(b,dict)},ind+2)
        elif isinstance(v,dict) and k in('at a print below the ride\'s high so far','the_lower_prints_only'): print(' '*ind,k); show(v,ind+2)
for d in('up','down'):
    h=rec['the_record_of_the_holds_and_the_ride_exit'][d]
    print('\nHOLDS',D,d,'lines',h['lines'])
    for k,v in h.items():
        if k=='lines': continue
        print(' ',k,{a:b for a,b in v.items() if not isinstance(b,(dict,list))})
        if k.startswith('at a new high'):
            for a,b in v['by_the_two_lines'].items(): print('     ',a,b)
txt=json.dumps({k:v for k,v in rec.items() if k!='columns'})+json.dumps(rec['columns'])
import re
for w in ('win','lose','profit','loss','good','bad','better','best way','fail','right','wrong','succe','P&L','result'): print('word',w,len(re.findall(r'\b'+w,txt,re.I)), [txt[max(0,m.start()-40):m.end()+30] for m in list(re.finditer(r'\b'+w,txt,re.I))[:3]] if w!='result' else '')
