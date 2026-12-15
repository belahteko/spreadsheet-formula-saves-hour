#!/usr/bin/env python3
"""Write the make.fun entry text to the output path.

Output path resolution: $ENTRY_OUT, else $MAKEFUN_OUTPUT_DIR/entry.txt,
else /output/entry.txt. Enforces the 1-1000 character gate.
"""
import os
import sys

ENTRY = """One-cell pivot: category totals, biggest first (Google Sheets)
Paste in D1 (A=category, B=amount, data from row 2):
=LET(c,UNIQUE(FILTER(A2:A,A2:A<>"")),SORT(HSTACK(c,MAP(c,LAMBDA(x,SUMIF(A2:A,x,B2:B)))),2,FALSE))
When: monthly expenses or sales by category — replaces building, sorting and refreshing a pivot table; new categories and rows appear automatically.
Example A:B -> spills into D:E
Food | 120
Rent | 900
Travel | 300
Food | 80
Rent | 100
Result:
Rent | 1000
Travel | 300
Food | 200
Error checklist:
• #REF! — something sits in D:E below/right; clear the spill area.
• Total too low — amounts stored as text are skipped by SUMIF; reformat B as numbers (watch leading ' or spaces).
• One category, two rows — "Food" vs "Food "/typos are distinct; fix spelling in A.
• #N/A or wrong totals — no data rows under the header, or A/B swapped; semicolon locales: swap , for ; in the formula.
"""


def main() -> int:
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        print(f"entry length {len(ENTRY)} outside 1-1000 gate", file=sys.stderr)
        return 1
    # Guard against a truncated edit: the formula line and the worked
    # example's result must both survive intact before anything is written.
    if "\n=LET(c,UNIQUE(FILTER(" not in ENTRY or "Rent | 1000" not in ENTRY:
        print("entry text is missing its formula or example result", file=sys.stderr)
        return 1
    out = os.environ.get("ENTRY_OUT")
    if not out:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        out = os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
