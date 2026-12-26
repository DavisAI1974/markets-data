import numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ink,sec,grid,blue,org='#191919','#666666','#e6e6e6','#257de0','#f47230'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':grid,'axes.labelcolor':sec,'xtick.color':sec,'ytick.color':sec,'text.color':ink,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':grid,'grid.linewidth':.8,'axes.axisbelow':True})
d=pd.read_pickle('/home/claude/data/run/ticks.pkl'); s=d[d.in_stretch].reset_index(drop=True); h=np.load('/home/claude/data/run/holds_per_tick.npy'); assert len(s)==len(h)==2271 and h.sum()==460981
fig,ax=plt.subplots(1,3,figsize=(17,5.2),gridspec_kw=dict(width_ratios=(1,1,.85))); x=np.arange(1,2272)
ax[0].plot(x,h,color=blue,lw=1.6); ax[0].set_title('Hold calls made at each tick',loc='left',fontsize=12.5,fontweight='bold'); ax[0].set_xlabel('tick of the half hour (2,271 plotted)'); ax[0].set_ylabel('open trades asked'); ax[0].annotate('349 still open\nat the last tick',(2271,349),(1500,90),color=ink,arrowprops=dict(arrowstyle='-',color=sec,lw=.8)); ax[0].set_ylim(0)
k=h>0; y=s.venue_ns.values[k]/1e6/h[k]; ax[1].scatter(x[k],y,s=7,color=blue,alpha=.35,lw=0); ax[1].set_yscale('log'); ax[1].set_title('Time a hold call took, tick by tick',loc='left',fontsize=12.5,fontweight='bold'); ax[1].set_xlabel(f'tick of the half hour ({k.sum():,} plotted; 11 had no open trade)'); ax[1].set_ylabel('milliseconds a hold call (log)')
ax[1].set_yticks([2,3,4,6,10]); ax[1].minorticks_off(); ax[1].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:f'{v:g}'))
b=[('Both journals, unpacked',12435723360+15627880343),('Both journals, gzip as kept',262827058+677400789),('Hold journal, gzip as kept',262827058),('Hold journal, changes only',3878697+806974)]
yy=np.arange(4)[::-1]; ax[2].barh(yy,[v/1e6 for _,v in b],height=.42,color=blue); ax[2].set_xscale('log'); ax[2].minorticks_off(); ax[2].set_yticks(yy,[n for n,_ in b],color=ink); ax[2].grid(axis='y',visible=False); ax[2].set_xlim(1,3e5); ax[2].set_xlabel('megabytes (log)'); ax[2].xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:f'{v:,.0f}'))
for q,(n,v) in zip(yy,b): ax[2].text(v/1e6*1.25,q,f'{v/1e6:,.1f}' if v<1e8 else f'{v/1e6:,.0f}',va='center')
ax[2].set_title('The same record, four sizes',loc='left',fontsize=12.5,fontweight='bold')
fig.suptitle('The half-hour paper run: cost follows open trades, and each call gets dearer',x=.01,ha='left',fontsize=15,fontweight='bold'); fig.text(.01,.01,'Run 13dd4a06, trade day 2023-10-02, 18:30 to 19:00 Eastern. From ticks.jsonl.gz, holds.jsonl.gz, events.jsonl.gz.',color=sec,fontsize=9.5); fig.tight_layout(rect=(0,.035,1,.95)); fig.savefig('/home/claude/work/FIG1_RUN_COST.png',dpi=140)
L=pd.read_csv('/home/claude/work/every_low.csv'); fig,ax=plt.subplots(2,3,figsize=(16,9.4),sharex=True,sharey=True); tot=0
for j,dd in enumerate((20231002,20231003,20231017)):
    for i,w in enumerate(('up','down')):
        q=L[(L.trade_day==dd)&(L.way==w)]; tot+=len(q); a=ax[i,j]; n=len(q)
        p=q.best_steps_by_print_before_the_break.values; c=q.best_steps_by_own_side_quote_before_the_break.values; m=max(p.max(),c.max()); K=np.arange(0,m+1)
        a.plot(K+1,n/(K+1),color=sec,lw=1.5,ls=(0,(6,4)),label='a price with no lean: lows / (steps + 1)'); a.step(K+1,[(p>=k).sum() for k in K],where='mid',color=blue,lw=2,label='by the trade print'); a.step(K+1,[(c>=k).sum() for k in K],where='mid',color=org,lw=2,label="by the quote on the trade's side")
        a.set_xscale('log'); a.set_yscale('log'); a.set_ylim(.8,8000); a.set_xticks([1,2,3,6,11,21,51,101],['0','1','2','5','10','20','50','100']); a.minorticks_off(); a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:f'{v:,.0f}'))
        a.set_title(f'{str(dd)[:4]}-{str(dd)[4:6]}-{str(dd)[6:]}, {"bought at a low" if w=="up" else "sold at a high"}: {n:,}',loc='left',fontsize=12)
        if i: a.set_xlabel('price steps gone the trade’s way before the low broke')
        if not j: a.set_ylabel('lows that went at least this far')
assert tot==len(L)==30290
fig.suptitle('How far price went from every low before that low broke, each day and way its own',x=.01,ha='left',fontsize=15,fontweight='bold'); H,l=ax[0,0].get_legend_handles_labels(); fig.legend(H[1:]+H[:1],l[1:]+l[:1],loc='upper left',bbox_to_anchor=(.005,.955),ncol=3,frameon=False); fig.text(.01,.008,'All 30,290 "a new price" candidates; none left out. Lows not broken by the end of the trade day are counted to the end. Highs are the same trade turned over.',color=sec,fontsize=9.5); fig.tight_layout(rect=(0,.025,1,.925)); fig.savefig('/home/claude/work/FIG2_EVERY_LOW.png',dpi=130)
