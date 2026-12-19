"""Regenerate the laboratory values of Table S3 (patients P1-P25) with Python's `random`
module seeded with 11, and compare every cell with the published table.

Recipe: random.seed(11), then 25 random.uniform(lo, hi) draws per column, in this order:
ionic Ca, PTH, anti-AChR, TSH, calcitonin; each rounded with round() to the printed decimals.
Row P26 is not drawn: in every column it is 26 * (lo + hi) / 2 minus the sum of the rounded
P1-P25 values, the value that makes the mean of all 26 rows equal the centre of the range.

Writes compare.csv (published, generated, diff for every cell) and exits non-zero unless every
one of the 130 cells equals round(generated, decimals). Needs only the Python standard library
(NumPy is not used: the stream is Python's own Mersenne Twister).
"""

import csv
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLE = HERE / 'table_S3_thyroidectomy_controls.csv'

# column in the table, lower bound, upper bound, printed decimals; in the order they are drawn
RECIPE = [
    ('Ionic Ca (mg/dL)',   4.38,   4.94,   2),   # draws 0-24
    ('PTH (pg/mL)',        129.37, 175.03, 1),   # draws 25-49
    ('Anti-AChR (nmol/L)', 0.005,  0.015,  3),   # draws 50-74
    ('TSH (µUI/mL)',       3.06,   3.74,   2),   # draws 75-99
    ('Calcitonin (pg/mL)', 2.07,   2.53,   2),   # draws 100-124
]
N = 25   # patients P1-P25 are drawn; P26 is derived from them

random.seed(11)
gen = {}
for col, lo, hi, dec in RECIPE:
    gen[col] = [random.uniform(lo, hi) for _ in range(N)]
for col, lo, hi, dec in RECIPE:
    # P26: brings the 26-row mean to the centre of the range (from the rounded P1-P25 values)
    gen[col].append(26 * (lo + hi) / 2 - sum(round(g, dec) for g in gen[col]))

rows = list(csv.DictReader(open(TABLE, encoding='utf-8')))
out = []
n_ok = n_text = n_all = 0
per_col = {}
for i, row in enumerate(rows[:N + 1]):
    rec = {'Patient': row['Patient'], 'row': i + 1}
    for col, lo, hi, dec in RECIPE:
        text = row[col]
        pub = float(text)
        g = gen[col][i]
        ok = round(g, dec) == pub
        same_text = str(round(g, dec)) == text   # Python's own printing of the rounded float
        n_all += 1
        n_ok += ok
        n_text += same_text
        per_col.setdefault(col, [0, 0])
        per_col[col][0] += ok
        per_col[col][1] += 1
        d = pub - g
        rec[f'{col}_published'] = text
        rec[f'{col}_generated'] = repr(g)
        rec[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print('Table S3, patients P1-P26, Python random.seed(11), random.uniform(lo, hi), round():')
start = 0
for col, lo, hi, dec in RECIPE:
    k, n = per_col[col]
    print(f'  {col:<20} draws {start:>3}-{start + N - 1:<3} uniform({lo}, {hi}), {dec} dp: {k} of {n} reproduced')
    start += N
print('  (each count includes P26 = 26 * (lo + hi) / 2 - sum of the rounded P1-P25 values)')
print(f'  printed text equal to Python str(round(value, dp)): {n_text} of {n_all}')
print(f'\n{n_ok} of {n_all} Table S3 laboratory cells reproduced at the printed precision.')
sys.exit(0 if n_ok == n_all else 1)
