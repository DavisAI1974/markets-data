#!/bin/bash
# After the run: its folder kept in markets-data; a file of 90 MB or more is cut into parts with a sha256 manifest (nothing is changed in it).
set -u
SRC=$(ls -d /home/user/wt/md-run/paper-trading/*/ | grep -v "/go/\|/previews/" | head -1); RUN=$(basename $SRC)
DST=/home/user/markets-data/paper-trading/$RUN; mkdir -p $DST
python3 - "$SRC" "$DST" <<'PY'
import sys, hashlib, json, os
src, dst = sys.argv[1], sys.argv[2]
PART = 90 * 1024 * 1024
man = []
for name in sorted(os.listdir(src)):
    p = os.path.join(src, name)
    if not os.path.isfile(p):
        raise SystemExit(f"not a file: {p}")
    size = os.path.getsize(p); h = hashlib.sha256(); parts = []
    with open(p, "rb") as f:
        if size < PART:
            b = f.read(); h.update(b); open(os.path.join(dst, name), "wb").write(b)
        else:
            i = 0
            while True:
                b = f.read(PART)
                if not b: break
                h.update(b); pn = f"{name}.part{i:03d}"
                open(os.path.join(dst, pn), "wb").write(b)
                parts.append(dict(name=pn, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())); i += 1
    man.append(dict(file=name, bytes=size, sha256=h.hexdigest(), parts=parts or None))
json.dump(dict(what="the files of this run's folder as the run wrote them; a file of 90 MB or more is kept as parts, in order: joined byte for byte (cat <file>.part* > <file>) they are the file, whose sha256 is given", files=man), open(os.path.join(dst, "FILES.json"), "w"), indent=1)
for m in man: print(m["file"], m["bytes"], len(m["parts"] or []), "parts")
PY
echo "$RUN"; du -sh $DST
