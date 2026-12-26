import sys,json; sys.dont_write_bytecode=True
sys.path[:0]=[sys.argv[1],'/home/user/paper-trading-platform']
from pathlib import Path
from tools.decider import closing_pieces as cp
json.dump({c['entry']:c['claim'] for c in cp.claims(Path('/home/user/paper-trading-platform'))},open(sys.argv[2],'w'))
json.dump({n:len(o.mechanism) for r in(cp.PIECES,cp.RULES) for n,o in r.items()},open(sys.argv[2]+'.m','w'))
