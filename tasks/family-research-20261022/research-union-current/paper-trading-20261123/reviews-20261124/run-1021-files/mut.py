# pytest plugin: breaks the trigger or the build in memory, by the env word MUT (nothing on disk is changed)
import os
from tools.kgraph import context
from tools.token_test import trigger as T
M=os.environ.get("MUT","none"); B=context.build
def drop_line(t,c):
    k=f" [c:{c.split(':',1)[1]} | "
    return "\n".join(l for l in t.split("\n") if k not in l)
class Ctx:
    estimate_tokens=staticmethod(context.estimate_tokens)
    @staticmethod
    def build(*a,**k):
        r=dict(B(*a,**k)); c=r["included"][len(r["included"])//2]
        if M=="text_drop": r["text"]=drop_line(r["text"],c)
        if M=="list_drop": r["included"]=[x for x in r["included"] if x!=c]
        if M=="both_drop": r["text"]=drop_line(r["text"],c); r["included"]=[x for x in r["included"] if x!=c]
        if M=="foot": r["text"]=r["text"].split("## NOT IN THIS TEXT")[0]
        return r
if M in("text_drop","list_drop","both_drop","foot"): T.context=Ctx
if M=="build_drop":      # the build itself loses a claim from text and included, for trigger and check alike
    def b(*a,**k):
        r=dict(B(*a,**k)); c=r["included"][len(r["included"])//2]
        r["text"]=drop_line(r["text"],c); r["included"]=[x for x in r["included"] if x!=c]; return r
    context.build=b
if M=="mark":
    from tools.kgraph import research_home as H
    K=H.kept
    def kept(store):
        k=dict(K(store)); r=sorted(c["id"] for c in store.nodes("Claim")); 
        for x in r[::7]: k[x]={}
        return k
    H.kept=kept
