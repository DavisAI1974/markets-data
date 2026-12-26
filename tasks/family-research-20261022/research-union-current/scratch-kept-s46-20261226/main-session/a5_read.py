"""Addendum 5 of the architect: unpack the pictures and the workbook into their own folder (the inner archive of programs and
tables is NOT unpacked; nothing of it is run), say whether the workbook names the unseen trade day, and print every sheet's
size and first rows. usage: python3 -I a5_read.py <the zip> <own folder> [rows]"""
import sys, zipfile, re, pathlib
src, own = sys.argv[1], pathlib.Path(sys.argv[2])
rows = int(sys.argv[3]) if len(sys.argv) > 3 else 12
z = zipfile.ZipFile(src)
for i in z.infolist():
    name = pathlib.PurePosixPath(i.filename).name
    if name.endswith((".png", ".xlsx", ".md")):
        (own / name).write_bytes(z.read(i))
x = zipfile.ZipFile(own / "THE_STACK_TRADES.xlsx")
blob = b"".join(x.read(n) for n in x.namelist())
print("the workbook names 2023-10-18 in any form:", bool(re.search(rb"10-18|1018|10/18|Oct(ober)? 18", blob)))
import openpyxl
wb = openpyxl.load_workbook(own / "THE_STACK_TRADES.xlsx", read_only=True, data_only=True)
for ws in wb.worksheets:
    print("=" * 20, ws.title, ws.max_row, "x", ws.max_column)
    for r, row in enumerate(ws.iter_rows(values_only=True)):
        if r >= rows:
            break
        print(" | ".join("" if v is None else str(v)[:60] for v in row))
