"""Reviewer 992: the two quotes read together (sum of the two changes = twice the middle's change; the gap's change), all starts, real and moved along."""
import count992_lib as L, numpy as np, csv, collections
W=csv.writer(open("joint992.csv","w")); W.writerow("day kind direction exit base what middle_with middle_same middle_against gap_narrower gap_same gap_wider quotes_opposite_ways gap1 gap2_3 gap4up left_with left_same left_against".split())
for day in L.DAYS:
    D=L.load(day); K=L.kinds(D)
    g=(D.ask-D.bid)//D.step; print(day,"gap over all ticks 1 | 2-3 | 4 and more:",int((g==1).sum()),int(((g>1)&(g<4)).sum()),int((g>=4).sum()),"crossed or locked",int((g<=0).sum()))
    for x,q in K.items():
        k=np.searchsorted(D.pos,np.array(q["pos"],np.int64)); me=np.array(q["me"],np.int64)
        if not len(k): continue
        o=np.argsort(k,kind="stable"); k,me=k[o],me[o]
        V={"real":k}
        for sh in (.25,.5,.75):
            V["ticks %s"%sh]=(k+int(D.n*sh))%D.n
            lk=np.empty(len(k),int)
            for z in np.unique(D.like[k]):
                pool=np.nonzero(D.like==z)[0]; mm=D.like[k]==z; lk[mm]=pool[(np.searchsorted(pool,k[mm])+int(len(pool)*sh))%len(pool)]
            V["like %s"%sh]=lk
        for w,kk in V.items():
            for e in ("mark_50","mark_200","mark_800","exit_state"):
                j=L.exits(D,kk,me,e)
                for b in ("start","event_end"):
                    bt=L.basetick(D,kk,b); ones=np.ones(len(kk),int); vb,va=L.change(D,"bid",ones,bt,j),L.change(D,"ask",ones,bt,j); ok=(vb!=L.NA)&(va!=L.NA)
                    for dn,dv in (("up",1),("down",-1)):
                        m=ok&(me==dv); mid=(vb+va)[m]*dv; gp=(va-vb)[m]; gg=g[bt[m]]
                        if not (me==dv).any(): continue
                        left=["","",""]
                        if w=="real":
                            I=np.nonzero(me==dv)[0]; kp=I[L.thin(k[I],j[I],D.n)]; kp=kp[ok[kp]]; z=(vb+va)[kp]*dv; left=[int((z>0).sum()),int((z==0).sum()),int((z<0).sum())]
                        W.writerow([day,x,dn,e,b,w,int((mid>0).sum()),int((mid==0).sum()),int((mid<0).sum()),int((gp<0).sum()),int((gp==0).sum()),int((gp>0).sum()),int((np.sign(vb[m])*np.sign(va[m])<0).sum()),int((gg==1).sum()),int(((gg>1)&(gg<4)).sum()),int((gg>=4).sum()),*left])
