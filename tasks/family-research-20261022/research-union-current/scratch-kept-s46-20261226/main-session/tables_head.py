"""Read each table of the architect's measurement folders by its head, its columns and its counts.
Never prints a table whole. Paths are given as arguments. Run with python3 -I."""
import sys, csv, collections, os
csv.field_size_limit(10**9)
def one(path):
    with open(path, newline='') as f:
        r = csv.reader(f); head = next(r); rows = 0; first = []; days = collections.Counter(); cnt = {}
        dcol = [i for i, h in enumerate(head) if h.lower() in ('day', 'trade day', 'reading_of', 'laid_on', 'way', 'kind', 'way_of_trading', 'bail', 'mode', 'stop_follows_the_best_price', 'matched')]
        for i in dcol: cnt[head[i]] = collections.Counter()
        for row in r:
            rows += 1
            if rows <= 2: first.append(row)
            for i in dcol:
                if i < len(row): cnt[head[i]][row[i]] += 1
    print('=====', os.path.basename(path), '| lines of data', rows, '| columns', len(head))
    print('  columns:', ' | '.join(head))
    for row in first: print('  line:', ' | '.join(x[:60] for x in row))
    for k, c in cnt.items():
        if len(c) <= 30: print('  count by', k + ':', dict(c))
        else: print('  count by', k + ':', len(c), 'different values')
for p in sys.argv[1:]: one(p)
