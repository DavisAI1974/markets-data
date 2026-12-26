"""A workbook by its sheets: size, head, first lines, counts by trade day. Never printed whole. python3 -I, path as argument."""
import sys, collections
from openpyxl import load_workbook
wb = load_workbook(sys.argv[1], read_only=True, data_only=False)
for ws in wb.worksheets:
    rows = 0; days = collections.Counter(); kinds = collections.Counter(); shown = 0
    print('===== sheet', repr(ws.title), '| dimensions', ws.calculate_dimension())
    for r in ws.iter_rows(values_only=True):
        rows += 1
        if shown < int(sys.argv[2]) and any(v is not None for v in r):
            print('  line %d (%d cells):' % (rows, len(r)), ' | '.join(str(v)[:70] for v in r if v is not None)[:int(sys.argv[3])]); shown += 1
        if r and isinstance(r[0], str) and r[0][:5] == '2023-': days[r[0]] += 1
        if len(r) > 4 and isinstance(r[4], str) and rows > 1: kinds[r[4]] += 1
    print('  lines', rows, '| by trade day', dict(days), '| by fifth column', dict(kinds) if len(kinds) < 12 else len(kinds))
