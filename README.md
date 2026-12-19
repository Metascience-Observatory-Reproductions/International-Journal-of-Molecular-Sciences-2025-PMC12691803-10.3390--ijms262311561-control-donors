# Reproducing data in "Cross-Expression of Thymic and Parathyroid Hormone Receptors Supports the Hypothesis of a Parathyroid–Thymus Port System" with a random number generator

**Summary**

- All 130 laboratory values of Supplementary Table S3 (ionic calcium, TSH, PTH, calcitonin and
  anti-AChR for patients P1–P26 of the thyroidectomy control group) are reproduced exactly.
- Patients P1–P25 are Python's `random.seed(11)` followed by 125 `random.uniform(lo, hi)` draws,
  25 per column, each rounded with `round()`. Every printed cell also has the form Python prints
  for that rounded number (`3.5`, `0.01`, `168.0`).
- Row P26 is not drawn. In every column it is the value that makes the mean of all 26 rows equal
  the centre of that column's uniform range (4.66, 3.40, 152.2, 2.30 and 0.010).
- The paper presents the table as "Individual demographic and biochemical characteristics of
  donors", with values "retrospectively retrieved from institutional electronic records"
  (Methods 4.3). It does not say that any value was simulated.

**Paper.** Comanescu M.-P., Boișteanu O., Hînganu D., Lozneanu L., Lupu F. C., Grigorovici R.,
Grigorovici A., Lunguleac T., Hînganu M. V. "Cross-Expression of Thymic and Parathyroid Hormone
Receptors Supports the Hypothesis of a Parathyroid–Thymus Port System." *International Journal of
Molecular Sciences* 2025; 26(23): 11561.
[doi:10.3390/ijms262311561](https://doi.org/10.3390/ijms262311561) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12691803).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.3390/ijms262311561](https://doi.org/10.3390/ijms262311561) and download its
   Supplementary Materials, the PDF `ijms-3970275-supplementary.pdf` (on PMC it is inside
   `ijms-26-11561-s001.zip`). Table S3, "Individual demographic and biochemical characteristics of
   donors who underwent subtotal thyroidectomy (control group)", starts at the foot of page 2 and
   ends at the top of page 3. The values are the five laboratory columns, Ionic Ca (mg/dL),
   TSH (µUI/mL), PTH (pg/mL), Calcitonin (pg/mL) and Anti-AChR (nmol/L), for patients P1–P26.
   `table_S3_thyroidectomy_controls.csv` in this repository is a transcription of the whole table
   (with Sex and Age), so you can check it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/International-Journal-of-Molecular-Sciences-2025-PMC12691803-10.3390--ijms262311561-control-donors.git
   cd International-Journal-of-Molecular-Sciences-2025-PMC12691803-10.3390--ijms262311561-control-donors
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses Python's built-in `random` module (a Mersenne Twister whose integer
   `seed()`, `random()` and `uniform()` give the same numbers in every Python 3 version); NumPy is
   used only by `checks.py`.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table S3, patients P1-P26, Python random.seed(11), random.uniform(lo, hi), round():
     Ionic Ca (mg/dL)     draws   0-24  uniform(4.38, 4.94), 2 dp: 26 of 26 reproduced
     PTH (pg/mL)          draws  25-49  uniform(129.37, 175.03), 1 dp: 26 of 26 reproduced
     Anti-AChR (nmol/L)   draws  50-74  uniform(0.005, 0.015), 3 dp: 26 of 26 reproduced
     TSH (µUI/mL)         draws  75-99  uniform(3.06, 3.74), 2 dp: 26 of 26 reproduced
     Calcitonin (pg/mL)   draws 100-124 uniform(2.07, 2.53), 2 dp: 26 of 26 reproduced
     (each count includes P26 = 26 * (lo + hi) / 2 - sum of the rounded P1-P25 values)
     printed text equal to Python str(round(value, dp)): 130 of 130

   130 of 130 Table S3 laboratory cells reproduced at the printed precision.
   ```
   Success is the last line `130 of 130 ...` and exit status 0. The script also writes
   `compare.csv`, with the published value, the exact generated value and their difference for
   every cell.
5. **Check it by hand, without this repository's code.** Paste into any Python 3 session:
   ```python
   import random
   random.seed(11)
   ca = [round(random.uniform(4.38, 4.94), 2) for _ in range(25)]
   pth = [round(random.uniform(129.37, 175.03), 1) for _ in range(25)]
   print(ca[:4])
   print(pth[:4])
   ```
   It prints `[4.63, 4.69, 4.9, 4.64]` and `[140.4, 130.7, 150.6, 149.5]`:

   | printed | Table S3 cell |
   |---|---|
   | 4.63, 4.69, 4.9, 4.64 | Ionic Ca (mg/dL), P1, P2, P3, P4 |
   | 140.4, 130.7, 150.6, 149.5 | PTH (pg/mL), P1, P2, P3, P4 |

## Table

Supplementary Table S3 lists 26 patients (P1–P26) with Sex, Age and five laboratory values. Its
caption is "Individual demographic and biochemical characteristics of donors who underwent
subtotal thyroidectomy (control group)."

What the paper says about these values:

- Results 2.1: "A total of 81 patients were analyzed across the three study cohorts: thymectomised
  patients ( n = 27, Table S1 ), individuals with primary parathyroid adenoma ( n = 28, Table S2 ),
  and patients undergoing thyroidectomy with parathyroid reimplantation ( n = 26, Table S3 )."
- Results 2.1: "In the thyroidectomy-reimplantation cohort, ionic calcium values (mean ≈ 4.7
  mg/dL) were within normal limits, but PTH levels were higher (mean ≈ 155 pg/mL), suggesting
  transient compensatory hypersecretion following surgical manipulation. Thyroid parameters
  remained stable, and anti-AChR titers were minimal ( Table S3 )."
- Methods 4.3: "For all patients included in the three groups, serum biochemical parameters were
  retrospectively retrieved from institutional electronic records and, when available, confirmed
  through follow-up analyses performed within three months after surgery." The same section names
  the assays, e.g. "Parathyroid hormone (PTH) was quantified using a second-generation
  electrochemiluminescence immunoassay (ECLIA) with normal values between 15 and 65 pg/mL", and
  says "All measurements were performed in duplicate under standard internal quality control
  procedures."
- Data Availability Statement: "The original contributions presented in this study are included
  in the article and Supplementary Materials ."

The words simulated, synthetic, random and seed do not occur in the article's text, and the
Supplementary Materials describe Table S3 only by its caption.

## Finding

The complete program (Python 3, standard library only). It prints the five laboratory columns of
Table S3 exactly as published, all 26 rows:

```python
import random

random.seed(11)
n = 25  # patients P1-P25

# Draws 0-24: ionic calcium (mg/dL), uniform between 4.38 and 4.94, 2 decimals
ionic_ca = [round(random.uniform(4.38, 4.94), 2) for _ in range(n)]
# Draws 25-49: PTH (pg/mL), uniform between 129.37 and 175.03, 1 decimal
pth = [round(random.uniform(129.37, 175.03), 1) for _ in range(n)]
# Draws 50-74: anti-AChR (nmol/L), uniform between 0.005 and 0.015, 3 decimals
anti_achr = [round(random.uniform(0.005, 0.015), 3) for _ in range(n)]
# Draws 75-99: TSH (µUI/mL), uniform between 3.06 and 3.74, 2 decimals
tsh = [round(random.uniform(3.06, 3.74), 2) for _ in range(n)]
# Draws 100-124: calcitonin (pg/mL), uniform between 2.07 and 2.53, 2 decimals
calcitonin = [round(random.uniform(2.07, 2.53), 2) for _ in range(n)]

# Row P26 is not drawn: in each column it is the value that makes the mean of
# all 26 rows equal the centre of that column's range.
ionic_ca.append(round(26 * 4.66 - sum(ionic_ca), 2))
pth.append(round(26 * 152.2 - sum(pth), 1))
anti_achr.append(round(26 * 0.010 - sum(anti_achr), 3))
tsh.append(round(26 * 3.40 - sum(tsh), 2))
calcitonin.append(round(26 * 2.30 - sum(calcitonin), 2))

# Table S3 column order: Ionic Ca, TSH, PTH, Calcitonin, Anti-AChR
for i in range(26):
    print(f"P{i + 1}", ionic_ca[i], tsh[i], pth[i], calcitonin[i], anti_achr[i])
```

- **Distributions.** Each laboratory column of P1–P25 is 25 uniform draws on its own interval,
  rounded to the printed decimals: ionic Ca 4.38–4.94, PTH 129.37–175.03, anti-AChR 0.005–0.015,
  TSH 3.06–3.74, calcitonin 2.07–2.53. Each interval is symmetric about a round centre: 4.66 ± 6%,
  152.2 ± 15%, 0.010 ± 50%, 3.40 ± 10% and 2.30 ± 10%.
- **Stream positions.** One seed, 125 consecutive draws, in the order Ca, PTH, anti-AChR, TSH,
  calcitonin (not the table's column order). No draw is skipped.
- **Derived row.** P26 is computed from the rounded P1–P25 values; from the unrounded values it
  would differ in every column (e.g. PTH 96.2 instead of the published 96.0). P26 lies outside
  the uniform range in all five columns.
- **Printed form.** All 130 cells are printed exactly as Python prints the rounded float: trailing
  zeros are dropped (`3.5`, `2.5`, `0.01`), and a whole PTH value keeps one decimal (`168.0`,
  `96.0`).
- **Not generated.** The Sex and Age columns are not reproduced. Sex alternates F, M, F, M down
  all 26 rows.
- The paper does not say that any value in Table S3 was simulated.

See "How to reproduce" for running and checking it.

## Published vs generated values

Generated values rounded to the printed decimals, from `compare.csv` (which also holds the exact
values and differences). Row P26 is the derived row.

<table>
<tr><th rowspan="2">Patient</th><th colspan="2">Ionic Ca (mg/dL)</th><th colspan="2">TSH (µUI/mL)</th><th colspan="2">PTH (pg/mL)</th><th colspan="2">Calcitonin (pg/mL)</th><th colspan="2">Anti-AChR (nmol/L)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>P1</td><td>4.63</td><td>4.63</td><td>3.5</td><td>3.5</td><td>140.4</td><td>140.4</td><td>2.24</td><td>2.24</td><td>0.005</td><td>0.005</td></tr>
<tr><td>P2</td><td>4.69</td><td>4.69</td><td>3.14</td><td>3.14</td><td>130.7</td><td>130.7</td><td>2.28</td><td>2.28</td><td>0.007</td><td>0.007</td></tr>
<tr><td>P3</td><td>4.9</td><td>4.9</td><td>3.35</td><td>3.35</td><td>150.6</td><td>150.6</td><td>2.51</td><td>2.51</td><td>0.014</td><td>0.014</td></tr>
<tr><td>P4</td><td>4.64</td><td>4.64</td><td>3.2</td><td>3.2</td><td>149.5</td><td>149.5</td><td>2.29</td><td>2.29</td><td>0.01</td><td>0.01</td></tr>
<tr><td>P5</td><td>4.66</td><td>4.66</td><td>3.24</td><td>3.24</td><td>167.8</td><td>167.8</td><td>2.33</td><td>2.33</td><td>0.015</td><td>0.015</td></tr>
<tr><td>P6</td><td>4.71</td><td>4.71</td><td>3.72</td><td>3.72</td><td>153.1</td><td>153.1</td><td>2.47</td><td>2.47</td><td>0.009</td><td>0.009</td></tr>
<tr><td>P7</td><td>4.48</td><td>4.48</td><td>3.61</td><td>3.61</td><td>158.6</td><td>158.6</td><td>2.15</td><td>2.15</td><td>0.006</td><td>0.006</td></tr>
<tr><td>P8</td><td>4.67</td><td>4.67</td><td>3.27</td><td>3.27</td><td>152.2</td><td>152.2</td><td>2.14</td><td>2.14</td><td>0.011</td><td>0.011</td></tr>
<tr><td>P9</td><td>4.73</td><td>4.73</td><td>3.66</td><td>3.66</td><td>159.6</td><td>159.6</td><td>2.49</td><td>2.49</td><td>0.013</td><td>0.013</td></tr>
<tr><td>P10</td><td>4.82</td><td>4.82</td><td>3.2</td><td>3.2</td><td>150.3</td><td>150.3</td><td>2.45</td><td>2.45</td><td>0.008</td><td>0.008</td></tr>
<tr><td>P11</td><td>4.43</td><td>4.43</td><td>3.33</td><td>3.33</td><td>142.1</td><td>142.1</td><td>2.18</td><td>2.18</td><td>0.006</td><td>0.006</td></tr>
<tr><td>P12</td><td>4.55</td><td>4.55</td><td>3.64</td><td>3.64</td><td>174.9</td><td>174.9</td><td>2.16</td><td>2.16</td><td>0.008</td><td>0.008</td></tr>
<tr><td>P13</td><td>4.43</td><td>4.43</td><td>3.5</td><td>3.5</td><td>174.8</td><td>174.8</td><td>2.41</td><td>2.41</td><td>0.015</td><td>0.015</td></tr>
<tr><td>P14</td><td>4.83</td><td>4.83</td><td>3.13</td><td>3.13</td><td>167.7</td><td>167.7</td><td>2.5</td><td>2.5</td><td>0.013</td><td>0.013</td></tr>
<tr><td>P15</td><td>4.77</td><td>4.77</td><td>3.73</td><td>3.73</td><td>161.7</td><td>161.7</td><td>2.16</td><td>2.16</td><td>0.006</td><td>0.006</td></tr>
<tr><td>P16</td><td>4.4</td><td>4.4</td><td>3.21</td><td>3.21</td><td>143.8</td><td>143.8</td><td>2.51</td><td>2.51</td><td>0.007</td><td>0.007</td></tr>
<tr><td>P17</td><td>4.93</td><td>4.93</td><td>3.24</td><td>3.24</td><td>139.9</td><td>139.9</td><td>2.48</td><td>2.48</td><td>0.006</td><td>0.006</td></tr>
<tr><td>P18</td><td>4.92</td><td>4.92</td><td>3.59</td><td>3.59</td><td>142.6</td><td>142.6</td><td>2.35</td><td>2.35</td><td>0.006</td><td>0.006</td></tr>
<tr><td>P19</td><td>4.75</td><td>4.75</td><td>3.28</td><td>3.28</td><td>132.6</td><td>132.6</td><td>2.26</td><td>2.26</td><td>0.013</td><td>0.013</td></tr>
<tr><td>P20</td><td>4.72</td><td>4.72</td><td>3.26</td><td>3.26</td><td>164.4</td><td>164.4</td><td>2.12</td><td>2.12</td><td>0.007</td><td>0.007</td></tr>
<tr><td>P21</td><td>4.47</td><td>4.47</td><td>3.11</td><td>3.11</td><td>147.7</td><td>147.7</td><td>2.09</td><td>2.09</td><td>0.011</td><td>0.011</td></tr>
<tr><td>P22</td><td>4.39</td><td>4.39</td><td>3.12</td><td>3.12</td><td>168.0</td><td>168.0</td><td>2.51</td><td>2.51</td><td>0.009</td><td>0.009</td></tr>
<tr><td>P23</td><td>4.68</td><td>4.68</td><td>3.46</td><td>3.46</td><td>147.0</td><td>147.0</td><td>2.18</td><td>2.18</td><td>0.007</td><td>0.007</td></tr>
<tr><td>P24</td><td>4.41</td><td>4.41</td><td>3.23</td><td>3.23</td><td>173.1</td><td>173.1</td><td>2.39</td><td>2.39</td><td>0.012</td><td>0.012</td></tr>
<tr><td>P25</td><td>4.49</td><td>4.49</td><td>3.47</td><td>3.47</td><td>168.1</td><td>168.1</td><td>2.19</td><td>2.19</td><td>0.006</td><td>0.006</td></tr>
<tr><td>P26</td><td>5.06</td><td>5.06</td><td>4.21</td><td>4.21</td><td>96.0</td><td>96.0</td><td>1.96</td><td>1.96</td><td>0.03</td><td>0.03</td></tr>
</table>

## Supporting observations

From `python checks.py` (its own observation numbers in brackets):

1. **Text summaries** [1–3]. For Table S3, the mean of all 26 rows is ionic Ca 4.66 mg/dL and PTH
   152.2 pg/mL; the medians are 4.67 and 151.4. Results 2.1 gives "mean ≈ 4.7 mg/dL" and "mean ≈
   155 pg/mL"; Results 2.4.1 gives "median ≈ 4.7 mg/dL" and PTH "≈157 pg/mL". Over P1–P25 alone
   the PTH mean is 154.4 and the median 152.2. The Table S1 and S2 summaries in the text (Ca ≈ 4.1
   and 8.6 mg/dL; PTH ≈ 73 and 105 pg/mL) match those tables to the stated rounding (4.11, 71.8;
   8.61, 105.3).
2. **Column means at the range centres** [9, 10]. The 26-row mean of every laboratory column of Table S3
   equals the centre of its uniform range exactly: 4.66, 3.4, 152.2, 2.3 and 0.01.
3. **Row counts** [4]. Table S1 lists 25 patients, Table S2 28 and Table S3 26. Results 2.1 and 2.4.1
   give n = 27, 28 and 26; Methods 4.2 gives n = 27, 30 and 28.
4. **Sex column** [5–7]. Sex alternates F, M over all rows of Table S2 (28) and Table S3 (26), and over
   P8–P25 of Table S1.
5. **Table S1, P8–P25** [12]. These 18 rows all have Age 41 and lie in narrow bands: ionic Ca
   4.106–4.114, TSH 3.36–3.44, PTH 71.76–71.84, calcitonin 2.36–2.44, anti-AChR 6.086–6.094.
   P1–P7 range more widely (PTH 59–103.63).
6. **Reference ranges** [11]. All 26 PTH values in Table S3 (96.0–174.9 pg/mL) are above the 15–65
   pg/mL normal range quoted in Methods 4.3; 6 of 26 ionic Ca values are above its 3.8–4.8 mg/dL
   reference range.
7. **Table S2 printing** [13]. 12 cells of Table S2 are printed with fewer decimals than the rest of
   their column (e.g. TSH `3.4`, PTH `96.7`) and one PTH value as `104.0`, the same pattern as
   Table S3.

## Other tables

The original screen read 31 number sequences from the supplementary PDF and matched only the
Table S3 PTH column. The transcribed Tables S1, S2 and S3 were screened again with
`rngdetect screen` (ordered and sorted matching against every generator and seed in its index;
the slower `--deep` pass timed out on the CPU and was not used). The output is saved under
`screen/`: all five laboratory columns of Table S3 match `random.seed(11)` at draws 0, 25, 50, 75
and 100; no column of Table S1 or S2, and not the Age column of Table S3, matched. Tables S4 and S5
hold group summaries (mean ± SD), not individual values.

The Table S3 values are not plotted in any figure of the article or its Supplementary Materials
(Figure S7 shows TMSB10 H-scores), so there is no figure comparison.

## Not explained

- **Sex and Age of Table S3.** Neither column is reproduced. Age was screened with the other columns
  (`screen/table_S3`) and matched nothing. Sex is a strict F/M alternation.
- **Tables S1 and S2.** No generator reproduces them (`screen/table_S1`, `screen/table_S2`). The
  18 near-identical rows of Table S1 (observation 5) and the alternating Sex columns are not
  explained.
- **Draws before and after.** The block starts at the first draw after `random.seed(11)` and ends
  at draw 124. What, if anything, the stream was used for after that is not known.

## Open checks

- A related article by the same first author, on a cohort with and without parathyroid
  reimplantation, is cited as reference 6 (Rom. J. Oral Rehabil. 2024; 16: 65–71,
  doi:10.62610/RJOR.2024.2.16.7). It could not be retrieved here; whether it reports values for
  the same patients is not checked.
- The cohort sizes differ between Results (n = 26 for Table S3) and Methods 4.2 (n = 28).
- Table S3's caption calls the group "donors who underwent subtotal thyroidectomy (control group)",
  while Results 2.1 calls it "patients undergoing thyroidectomy with parathyroid reimplantation".

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, 2026-12-19).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- Python's `random.seed(11)` seeds the Mersenne Twister from the integer 11 by
  `init_by_array`, so its stream differs from NumPy's `RandomState(11)`. `random.uniform(a, b)`
  is `a + (b - a) * random.random()`, and each `random()` uses two 32-bit words (53-bit double).
- The bounds are the two-decimal values that reproduce every cell; nearby bounds can too, since
  the values are printed to 1–3 decimals. The PTH bounds 129.37 and 175.03 equal 152.2 × 0.85 and
  152.2 × 1.15, and the other columns' bounds are likewise centre × (1 ± p) (observation 2 and the
  Finding bullets).
- The screen first matched 18 of the PTH values (P1–P19 with P2 set aside) with the map
  129.4 + 45.6 × u; with the bounds above all 25 drawn PTH values, and P2, reproduce.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | ijms-3970275-supplementary.pdf, page 2 (Table S3, PTH) | `random.seed(11)`, then 44 × `129.4 + 45.6 * random.random()` | — | 25–43 | 18 of 18 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table_S3_thyroidectomy_controls.csv` | Table S3 transcribed, all 26 rows and 8 columns |
| `table_S1_thymoma_donors.csv`, `table_S2_parathyroid_adenoma_donors.csv` | Tables S1 and S2 transcribed |
| `replay.py` | regenerates the 130 laboratory cells of Table S3 and writes `compare.csv` |
| `compare.csv` | published, generated and diff for every reproduced cell |
| `checks.py` | summaries, row counts and patterns that need no generator |
| `screen/` | `rngdetect screen` output for the three transcribed tables |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research received no external funding."
