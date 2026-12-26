"""The bookmarks of a picture book (text, written by the architect's books.py: '<mm>-<dd> flip <n>, to <side>').
Prints the count by day named, and whether any names a day other than the three research days. python3 -I."""
import sys, collections, re
from pypdf import PdfReader
for p in sys.argv[1:]:
    r = PdfReader(p); t = [o.title for o in r.outline]; c = collections.Counter(x[:5] for x in t)
    bad = [x for x in t if not re.match(r'^(10-02|10-03|10-17) flip \d+, to (buying|selling)$', x)]
    print(p.split('/')[-1], '| pages', len(r.pages), '| bookmarks', len(t), '| by day', dict(c), '| not of the three days or not of the form:', bad, '| first', t[:2], 'last', t[-1:])
