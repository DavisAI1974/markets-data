import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,LogNorm
ink,sec,grid='#191919','#666666','#e6e6e6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':grid,'axes.labelcolor':sec,'xtick.color':sec,'ytick.color':sec,'text.color':ink,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':grid,'grid.linewidth':.8,'axes.axisbelow':True})
cm=LinearSegmentedColormap.from_list('b',['#a9cdf5','#257de0','#0b2f5c']); L=pd.read_csv('runway_legs.csv'); q=L[L.alive_30]; tot=0
fig,ax=plt.subplots(2,3,figsize=(16,9.6),sharex=True,sharey=True)
for j,d in enumerate((20231002,20231003,20231017)):
    for i,w in enumerate(('up','down')):
        x=q[(q.day==d)&(q.way==w)]; a=ax[i,j]; m=np.isfinite(x.dip30); tot+=int(m.sum()); s=x[m]
        sc=a.scatter(s.dip30,s.run30_s.clip(lower=.1),c=s.n60.clip(lower=1),cmap=cm,norm=LogNorm(1,200),s=26,alpha=.85,lw=.6,ec='white'); a.set_yscale('log'); a.axvline(0,color=sec,lw=1)
        a.set_title(f'{str(d)[:4]}-{str(d)[4:6]}-{str(d)[6:]}, {w} legs: {len(s)}',loc='left',fontsize=12); a.minorticks_off(); a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:f'{v:g}'))
        if i: a.set_xlabel('dipole 30 s into the leg (left = against the leg)')
        if not j: a.set_ylabel('seconds of the leg still to come')
print(tot,len(q)); assert tot==len(q)==1344
cb=fig.colorbar(sc,ax=ax,shrink=.55,pad=.015,ticks=[1,5,20,50,200],format='%g',extend='max'); cb.set_label('trades in the 60 s before (dark = fast tape)',color=sec); cb.outline.set_visible(False)
fig.suptitle("The August runway chart's claim on October 2023: the long runways are mostly the slow tape",x=.045,ha='left',fontsize=15,fontweight='bold',y=.965)
fig.text(.045,.012,'Every 3-step print leg still alive 30 s after its first extreme: 1,344 of 2,158, none averaged. My reading of "3-tick leg" and "runway"; no program for it turned up by name on the current branch.',color=sec,fontsize=9.5)
fig.savefig('/home/claude/out/FIG3_AUGUST_RUNWAY_ON_OCTOBER.png',dpi=125,bbox_inches='tight')
