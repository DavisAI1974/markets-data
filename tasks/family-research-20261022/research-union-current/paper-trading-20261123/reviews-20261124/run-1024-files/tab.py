"""Totals from the TABLE FILE's own words (not the module): entries, then changes in order, a later line covering the columns it names."""
import json,re,glob,collections,gzip,csv,io,sys
import pyarrow.parquet as pq
sys.path.insert(0,'/home/user/wt/b1020'); from tools.kgraph import signal_packet as sp, known_at as ka
T=json.load(open('/home/user/out/b1020/KNOWN_AT_TABLE_38_20261129.json'))
def kind(p):
    if p.startswith('packet:'): return 'packet'
    if p.startswith('afterwards layer'): return 'afterwards'
    if p.startswith("out:") or p.startswith('the crypto and ng program'): return 'out'
    raise SystemExit(p)
def sel(layer,s,cols,prev):
    if s=='all' or s.startswith('all 408') or s.startswith('all ('): return set(cols)
    if layer=='calc-research_columns':
        pre=('leg__','bid_run__','ask_run__','hump__','hump_between_ticks__'); b={c for c in cols if c.startswith(pre)}
        return b if s.startswith('the 316') else set(cols)-b
    if s=='every column except the next_ columns': return {c for c in cols if not c.startswith('next_')}
    if s=='every column whose name begins next_': return {c for c in cols if c.startswith('next_')}
    if s.startswith('every column except the four below'): return set(cols)-{'native_polarity','native_magnitude','native_terminal_phase','native_stage_count','dipoles_known_plus','dipoles_known_minus','dipoles_known_no_polarity'}
    m=re.match(r'every column except the (\d+) of the line above',s)
    if m: assert len(prev)==int(m.group(1)) or layer=='research-steps',(layer,len(prev)); return set(cols)-prev
    m=re.match(r'the (\d+) columns (.*)',s)
    if m:
        n=set(m.group(2).split(', ')); assert len(n)==int(m.group(1)),layer; return n&set(cols)
    if s.startswith('the mark columns'): return set(cols)-{'what_became_of_it','program_trade'}
    if s.startswith('position_on_tape, received_time_ns and the flow'): return set(cols)-{'program_trade_under_way','starts_program_trade','ends_program_trade'}
    m=re.match(r'(every column except|all but) (.*)',s)
    if m: return set(cols)-set(re.split(r', | and ',m.group(2)))
    n=set(re.split(r', | and ',s)); assert n<=set(cols) ,(layer,s); return n
cat=json.load(open('/home/user/out/b1010/layers-3days.json'))
src=sp.PlaneSource('/home/user/planes.git')
for day in cat:
    y=day.replace('-',''); c,g,_=sp.plane_catalog(src,day); tot=collections.Counter(); dis=[]; twice=0
    assert set(g)==set(cat[day]['layers'])
    outl=collections.Counter()
    for k,ps in g.items():
        cols=pq.ParquetFile(f'/home/user/out/rows/{y}/{ps[0]}').schema_arrow.names if ps[0].endswith('.parquet') else cat[day]['layers'][k]['columns']
        at={}; prev=set()
        lines=[e for e in T['entries'] if e['layer']==k]+[e for e in T['changes'] if k==e['layer'] or (e['layer'].startswith('trade-legs-6pm-to-8pm-legs,') and k in ('trade-legs-6pm-to-8pm-legs','trade-legs-6pm-to-8pm-stretches')+(('trade-legs-6pm-to-8pm-trades',) if '-trades' in e['layer'] else ()))]
        assert lines,k
        for e in lines:
            s=sel(k,e['columns'],cols,prev); prev=s
            for x in s: at[x]=kind(e['placed'])
        assert set(at)==set(cols),(k,set(cols)-set(at))
        tot.update(at.values()); 
        for x,v in at.items():
            m=ka.resolve(k,[x])[x]['kind']; m='packet' if m in ka.IN_PACKET else m
            if m!=v: dis.append((k,x,v,m))
            if v=='out': outl[k]+=1
    print(day,len(g),dict(tot),'table and module differ on',dis[:5],len(dis),dict(outl))
