"""Consistency checks on Supplementary Tables S1-S3 that need no random-number generator.

Reads the three transcribed tables and prints numbered observations: summaries recomputed and
compared with the article text, row counts against the stated n, the sex column, the ranges of
the generated block in Table S3, row P26, and the near-identical rows of Table S1.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name):
    rows = list(csv.DictReader(open(HERE / name, encoding='utf-8')))
    return rows, list(rows[0])


S1, H1 = load('table_S1_thymoma_donors.csv')
S2, H2 = load('table_S2_parathyroid_adenoma_donors.csv')
S3, H3 = load('table_S3_thyroidectomy_controls.csv')


def col(rows, name):
    return np.array([float(r[name]) for r in rows])


k = 0


def obs(text):
    global k
    k += 1
    print(f'{k}. {text}')


# 1-3. summaries against the text (Results 2.1 gives means, 2.4.1 medians)
CA, PTH = 'Ionic Ca (mg/dL)', 'PTH (pg/mL)'
text = {
    'S1': ('mean ≈ 4.1 mg/dL, mean ≈ 73 pg/mL (2.1); median ≈ 4.1 mg/dL (2.4.1)', S1, 'Ionic Ca (mg/dl)'),
    'S2': ('mean ≈ 8.6 mg/dL, mean ≈ 105 pg/mL (2.1); median ≈ 8.6 mg/dL, PTH ≈106 pg/mL (2.4.1)', S2, 'Ionic Ca (mg/dL)'),
    'S3': ('mean ≈ 4.7 mg/dL, mean ≈ 155 pg/mL (2.1); median ≈ 4.7 mg/dL, PTH ≈157 pg/mL (2.4.1)', S3, CA),
}
for t, (said, rows, ca_name) in text.items():
    ca, pth = col(rows, ca_name), col(rows, PTH)
    line = (f'Table {t} (all {len(rows)} rows): Ca mean {ca.mean():.2f}, median {np.median(ca):.2f}; '
            f'PTH mean {pth.mean():.1f}, median {np.median(pth):.1f}.')
    if t == 'S3':
        ca25, pth25 = ca[:25], pth[:25]
        line += (f' P1-P25 only (the generated rows): Ca mean {ca25.mean():.2f}, median {np.median(ca25):.2f}; '
                 f'PTH mean {pth25.mean():.1f}, median {np.median(pth25):.1f}.')
    obs(line + f' Text: {said}.')

# 4. row counts against the stated n
obs(f'Rows listed: Table S1 {len(S1)}, Table S2 {len(S2)}, Table S3 {len(S3)}. '
    'Results 2.1 and 2.4.1 give n = 27, 28 and 26; Methods 4.2 gives n = 27, 30 and 28.')

# 5. sex column
for t, rows in (('S2', S2), ('S3', S3)):
    alt = all(r['Sex'] == ('F' if i % 2 == 0 else 'M') for i, r in enumerate(rows))
    obs(f'Table {t}: the Sex column alternates F, M, F, M ... over all {len(rows)} rows: {alt}.')
alt8 = all(r['Sex'] == ('F' if i % 2 == 0 else 'M') for i, r in enumerate(S1[7:]))
obs(f'Table S1: the Sex column alternates F, M from P8 to P25: {alt8}.')

# 6. ranges of the generated block in Table S3, and P26
RECIPE = [(CA, 4.38, 4.94), (PTH, 129.37, 175.03), ('Anti-AChR (nmol/L)', 0.005, 0.015),
          ('TSH (µUI/mL)', 3.06, 3.74), ('Calcitonin (pg/mL)', 2.07, 2.53)]
inside = all(lo <= float(r[c]) <= hi for r in S3[:25] for c, lo, hi in RECIPE)
outside = [c for c, lo, hi in RECIPE if not lo <= float(S3[25][c]) <= hi]
obs(f'Table S3: every P1-P25 laboratory value lies inside its column\'s uniform range: {inside}. '
    f'P26 lies outside the range in {len(outside)} of 5 columns ('
    + ', '.join(f'{c} {S3[25][c]}' for c in outside) + ').')
exact = [c for c, lo, hi in RECIPE if abs(col(S3, c).mean() - (lo + hi) / 2) < 1e-9]
obs(f'Table S3: the mean of all 26 rows equals the centre of the uniform range exactly in {len(exact)} of 5 '
    'columns (' + ', '.join(f'{c} {col(S3, c).mean():.4g}' for c in exact) + '). '
    'P26 is the value that makes this so; replay.py computes it from the rounded P1-P25 values.')

# 7. the uniform bounds are symmetric about a round centre
parts = []
for c, lo, hi in RECIPE:
    centre, half = (lo + hi) / 2, (hi - lo) / 2
    parts.append(f'{c}: {lo}-{hi} = {centre:.4g} ± {100 * half / centre:.0f}%')
obs('Table S3 uniform bounds: ' + '; '.join(parts) + '.')

# 8. Table S3 values against the reference ranges in Methods 4.3
pth = col(S3, PTH)
ca = col(S3, CA)
obs(f'Table S3: PTH ranges {pth.min()}-{pth.max()} pg/mL (Methods 4.3 normal range 15-65); '
    f'{int((pth > 65).sum())} of {len(pth)} above 65. Ionic Ca ranges {ca.min()}-{ca.max()} mg/dL '
    f'(reference 3.8-4.8); {int((ca > 4.8).sum())} of {len(ca)} above 4.8.')

# 9. Table S1, rows P8-P25
blk = S1[7:]
ages = sorted({r['Age'] for r in blk})
parts = []
for c in H1[3:]:
    v = col(blk, c)
    parts.append(f'{c} {v.min():g}-{v.max():g}')
obs(f'Table S1, P8-P25 ({len(blk)} rows): Age {ages}; ' + '; '.join(parts)
    + '. Rows P1-P7 range more widely, e.g. PTH '
    + f'{col(S1[:7], "PTH (pg/mL)").min():g}-{col(S1[:7], "PTH (pg/mL)").max():g}.')

# 10. printed form of Table S2 (the same trailing-zero pattern as Python's float printing)
short = [f'{r["Patient"]} {c} {r[c]}' for r in S2 for c in H2[3:]
         if len(r[c].split('.')[1]) < max(len(q[c].split('.')[1]) for q in S2) and not r[c].endswith('.0')]
dot0 = [f'{r["Patient"]} {c} {r[c]}' for r in S2 for c in H2[3:] if r[c].endswith('.0')]
obs(f'Table S2: {len(short)} cells are printed with fewer decimals than the rest of their column '
    f'(e.g. {", ".join(short[:3])}), and {len(dot0)} with a trailing ".0" ({", ".join(dot0)}). '
    'Table S3 shows the same pattern, which replay.py matches with Python str(round(x, dp)). '
    'No generator reproduces Table S2 (screen/table_S2).')
