# The Chinese Stroke Paradox: More Deaths Despite Lower Risk

A small, fully reproducible analysis of stroke mortality in China between 2000 and 2021.

**Status:** Completed (course portfolio project, CISC7204, University of Macau, 2026)
**Author:** Li Tianhao (MC663312)
**Notebook:** [`stroke_paradox_analysis.ipynb`](stroke_paradox_analysis.ipynb) · **Figures:** [`figures/`](figures) · **Data:** [`data/`](data)

---

## Contents

1. [At a glance](#1-at-a-glance)
2. [The problem](#2-the-problem)
3. [Data](#3-data)
4. [Methods and tools](#4-methods-and-tools)
5. [Key findings](#5-key-findings)
6. [Limitation](#6-limitation)
7. [Reproducing the analysis](#7-reproducing-the-analysis)
8. [Repository structure](#8-repository-structure)
9. [Licences and citation](#9-licences-and-citation)
10. [Author](#10-author)

---

## 1. At a glance

| Measure, China 2000 → 2021 | 2000 | 2021 | Change |
|:--|--:|--:|--:|
| Age-standardised stroke death rate (per 100,000) | 187.1 | 117.5 | **-37.2%** |
| Total stroke deaths | 1.89 million | 2.53 million | **+33.6%** |
| Total population | - | - | +12.4% |
| Population aged 65+ | - | - | +111.4% |
| Crude death rate (deaths / actual population) | - | - | +18.9% |
| Ageing multiplier (crude rate / standardised rate) | 0.80 | 1.51 | **+89.4%** |

The first two rows move in opposite directions. Both are correct. Resolving the contradiction is the whole point of the project, and the last row is the resolution: population growth (×1.124) and a heavier age structure (×1.894) multiply out to more deaths, while falling risk per person (×0.628) pulls them back. The three multipliers compose exactly to the observed +33.6%.

---

## 2. The problem

Between 2000 and 2021, China's **age-standardised** stroke death rate fell by 37.2%, from 187.1 to 117.5 deaths per 100,000. Over exactly the same years, the **number** of stroke deaths rose by 33.6%, from about 1.89 million to 2.53 million. Both figures are correct, and they appear to contradict each other. Public discussion of health statistics routinely treats "the death rate is falling" and "deaths are rising" as incompatible claims, which makes the pair easy to weaponise in either direction.

**Research question:** Can the apparent contradiction be resolved using only public country-level data — and if so, what demographic mechanism accounts for it?

The short answer, established below: the two measures answer different questions. The age-standardised rate is a measure of *individual risk under a fixed age structure*; the total death count is a measure of *burden across the real population*. The link between them is population ageing: China's 65+ population grew by 111.4% while the total population grew by 12.4%.

---

## 3. Data

Four public CSV files, downloaded from **Our World in Data** and stored in `data/`. Two indicators originate from the **World Health Organization**, two from the **United Nations**. No personal, confidential, or restricted data is used anywhere in this repository.

| File | Indicator | Coverage | Rows | Upstream source |
|:--|:--|:--|--:|:--|
| `01_stroke_age_standardized_death_rate.csv` | Age-standardised stroke death rate, both sexes | 2000-2021 | 4,422 | WHO, *Global Health Estimates 2021* |
| `02_stroke_total_deaths.csv` | Total stroke deaths, both sexes | 2000-2021 | 4,422 | WHO, *Global Health Estimates 2021* |
| `03_population_total.csv` | Total population | 1950-2023 | 58,824 | UN, *World Population Prospects 2024* |
| `04_population_by_age_group.csv` | Population by five age bands | 1950-2023 | 19,388 | UN, *World Population Prospects 2024* |

### Data dictionary

| Column | Appears in | Meaning |
|:--|:--|:--|
| `Entity` | all four files | Country or region name as published by OWID; includes non-country aggregates such as `World` and `OWID_` regions |
| `Code` | all four files | ISO 3166-1 alpha-3 country code; blank for aggregates, which is what makes them filterable |
| `Year` | all four files | Calendar year |
| `Age-standardized death rate from stroke among both sexes` | file 01 | Deaths per 100,000, standardised to a fixed reference age structure |
| `Total deaths from stroke among both sexes` | file 02 | Persons per year |
| `Population` | file 03 | Persons |
| `Ages 65+`, `Ages 25-64`, `Ages 15-24`, `Ages 5-14`, `Under-5s` | file 04 | Persons per band |

Three properties of this data drive the rest of the analysis. The stroke columns are already aggregated over sex and age, so sex-specific or age-specific death rates cannot be computed from these files. `Code` — not `Entity` — is the reliable join key, because display names differ across tables. And the population files extend far beyond the stroke window, so they must be trimmed to 2000-2021 before any comparison.

**Usage permissions.** Our World in Data releases its downloadable datasets under a Creative Commons **CC BY 4.0** licence, which permits reuse and redistribution provided that attribution is given. The underlying estimates remain the work of WHO and the UN Population Division and are cited in full in the notebook's References section and in section 9 below. The files are redistributed here unmodified, for academic use, with that attribution retained.

---

## 4. Methods and tools

| Stage | What was done | Tools |
|:--|:--|:--|
| Load | Read the four CSVs, inspect shape, dtypes, and missing values | `pandas` |
| Clean | Filter out OWID regional and global aggregates, keeping only rows with a valid ISO-3 country code | `pandas` |
| Join | Inner-join the two stroke tables on `Entity` + `Year`, then attach population | `pandas` |
| Derive | Compute the crude rate as deaths ÷ population × 100,000; build a 2000-vs-2021 comparison table | `pandas` |
| Validate | Reconstruct the reported death count from the crude rate to confirm the arithmetic | `pandas` |
| Visualise | Chart 1: two stacked panels sharing one year axis, deaths above and the rate below. Chart 2: change in the five age bands. Chart 3: waterfall of the decomposition | `matplotlib` |

Two deliberate choices keep the analysis honest. The join is an inner join, so every retained country-year is supported by both the rate and the count table. And the crude rate is computed from China's *actual* population in each year rather than from a fixed denominator.

---

## 5. Key findings

![The paradox in two panels: total deaths rising above, the age-standardised rate falling below](figures/01_stroke_paradox.png)

**Chart 1 — the paradox.** The upper panel counts total deaths, which climb from 1.89 to 2.53 million; the lower panel plots the age-standardised rate, which declines from 187.1 to 117.5 per 100,000. The decline is not monotonic: the rate peaks in 2004 before turning down, so "stroke risk has been falling since 2000" is a slight overstatement. The two panels are stacked rather than overlaid on two y-axes, because a twin axis lets the series appear to cross wherever the two arbitrary limits meet, and that crossing reads as a finding when it is an artefact of the scales.

![The ageing mechanism: growth in China's 65+ population versus every younger band](figures/02_ageing_mechanism.png)

**Chart 2 — the mechanism.** The 65+ population more than doubled (+111.4%), while every younger band shrank: ages 25-64 grew only 24.0%, and ages 15-24, 5-14, and under-5 fell by 20.3%, 21.9%, and 13.3% respectively.

### The bracketing argument

The three growth rates bracket the answer:

| Comparison | Growth | Reading |
|:--|--:|:--|
| Total population | +12.4% | growth alone **under-predicts** the rise in deaths |
| **Stroke deaths** | **+33.6%** | sits between the two extremes |
| Population aged 65+ | +111.4% | one-for-one growth with the elderly **over-predicts** it |

Deaths grew faster than the population but far more slowly than the 65+ group. That bracket is enough to rule out any single-cause story: population growth alone under-predicts the rise, and one-for-one growth with the elderly over-predicts it.

### From a bracket to an exact split

A bracket says "somewhere between +12.4% and +111.4%". An identity pins it down, because deaths can be written as a product of three known quantities:

```text
deaths                  = population x crude rate
                        = population x age-standardised rate x ageing multiplier

where  ageing multiplier = crude rate / age-standardised rate
```

The multiplier compares the crude rate, which uses the population that actually exists, with the age-standardised rate, which uses one fixed reference age structure. Below 1 the population is younger than the reference; above 1 it is older, and each death weighs more heavily in the crude rate.

| Factor | 2000 | 2021 | Multiplier | Change |
|:--|--:|--:|--:|--:|
| Population | 1.27 billion | 1.43 billion | ×1.124 | +12.4% |
| Age-standardised rate (per 100,000) | 187.1 | 117.5 | ×0.628 | -37.2% |
| Ageing multiplier | 0.797 | 1.510 | ×1.894 | +89.4% |
| **Total deaths** | **1.89 million** | **2.53 million** | **×1.336** | **+33.6%** |

1.1235 × 0.6277 × 1.8944 = 1.3360, which is the observed change in deaths to four decimal places. The notebook asserts this rather than eyeballing it.

![Where the 33.6% rise comes from: population, ageing, and risk](figures/03_decomposition.png)

**Chart 3 — the decomposition.** Read left to right: population growth adds 0.23 million deaths, ageing adds 1.90 million, falling age-specific risk removes 1.50 million, and the run ends at the observed 2.53 million. The two large effects are opposite in sign and almost cancel — without the risk decline, deaths would have reached roughly 4.0 million.

> **What the split is, and is not.** It is arithmetic, not causal. The ageing multiplier is a residual, so it absorbs the age structure *and* anything else that separates the crude from the standardised rate. It answers "how much of the rise tracks the population being older", not "how many deaths did ageing cause" — that needs stroke deaths by age band, which these files do not contain.

---

## 6. Limitation

Section 5 splits the rise exactly — ×1.124 population, ×1.894 ageing, ×0.628 risk — but an exact split is still **arithmetic, not attribution**. The ageing multiplier is a residual (crude rate over standardised rate), so it absorbs the age structure together with anything else that separates those two measures. The notebook therefore shows how much of the rise tracks the population being older; it does not show how many deaths ageing caused.

Closing that gap needs a formal demographic decomposition (Kitagawa or Arriaga), which requires stroke death **counts by age band**. The four files here contain age-specific population only, so the split cannot be pushed further without additional data. In the same direction, the ageing multiplier is computed against one reference standard; a different standard population would shift its level, though not the direction of the finding.

A second, related caveat: the WHO estimates are modelled, and any revision to cause-of-death coding over a 21-year window propagates into these series.

### What I would do next

1. **Fetch age-specific stroke deaths** (WHO GHE disaggregated by age band, or the Global Burden of Disease study) and convert the arithmetic split into a Kitagawa or Arriaga decomposition, which would attribute the ×1.894 multiplier to specific age bands.
2. **Add a comparison country** with a different ageing trajectory, such as Japan or Brazil, to test whether the same three multipliers appear.
3. **Put a range on the split.** All three multipliers are point estimates built from modelled WHO series; recomputing them against an earlier release of the same four files would show how much of the ×1.894 survives revision, which is the honest complement to an exact arithmetic split.

---

## 7. Reproducing the analysis

### One command

```bash
git clone https://github.com/Macau-litianhao/data-science-project.git
cd data-science-project
pip install -r requirements.txt
python run_all.py
```

`run_all.py` executes the notebook against a fresh kernel, writes the result to `_build/`, then
checks that all three figures were regenerated and that every number quoted in this README appears in
the output. It ends with a pass/fail table and exits non-zero on failure:

```text
numbers quoted in the README
  PASS  4,268     merged country-year rows survive the join
  PASS  -37.2%    fall in the age-standardised rate, 2000-2021
  PASS  +33.6%    rise in total stroke deaths
  PASS  +12.4%    growth in total population
  PASS  +18.9%    rise in the crude rate
  PASS  +111.4%   growth in the population aged 65+
  PASS  +89.4%    growth in the ageing multiplier, crude / standardised rate
  ...
PASS  16.9s, 0 problem(s)
```

Two extra flags: `--check` verifies the committed outputs without executing anything (useful when
you only want to confirm the numbers), and `--in-place` overwrites the committed notebook instead
of writing to `_build/`.

On the reference environment the regenerated PNGs come out byte-identical to the committed ones.
A different `matplotlib` version may redraw them slightly; the numbers are what matter and they
are checked independently.

### By hand

```bash
# 1. Clone the repository
git clone https://github.com/Macau-litianhao/data-science-project.git
cd data-science-project

# 2. Create an isolated environment (Python 3.10+; verified on 3.14.6)
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Jupyter and run the notebook from top to bottom
jupyter lab stroke_paradox_analysis.ipynb
```

Run all cells in order (Kernel → Restart & Run All). The notebook reads `data/` relative to its
own directory, so launch it from the repository root, and it writes the three charts into
`figures/`. No absolute paths, no downloads, and no network access are required after cloning. A
clean run takes about 15 seconds.

### Reproducibility check

| Expectation | Where it is verified |
|:--|:--|
| 4,268 country-year rows survive the merge, no missing values introduced | notebook §2.3 |
| Reconstructed deaths match reported counts | notebook §2.6 |
| 37.2% (rate), 33.6% (deaths), 12.4% (population), 18.9% (crude rate) | notebook §2.5 |
| 111.4% growth in the 65+ group | notebook §3.3 |
| The three multipliers compose to the observed change (asserted, not eyeballed) | notebook §3.4 |
| `figures/01_stroke_paradox.png`, `02_ageing_mechanism.png`, `03_decomposition.png` regenerated | notebook §3.1, §3.2, §3.4 |

If any of these numbers differ, the data files have changed and the findings in section 5 should not be trusted.

---

## 8. Repository structure

```text
data-science-project/
├── data/
│   ├── README.md                          # column dictionary for the four files
│   ├── 01_stroke_age_standardized_death_rate.csv
│   ├── 02_stroke_total_deaths.csv
│   ├── 03_population_total.csv
│   └── 04_population_by_age_group.csv
├── figures/
│   ├── 01_stroke_paradox.png              # chart 1, written by the notebook
│   ├── 02_ageing_mechanism.png            # chart 2, written by the notebook
│   └── 03_decomposition.png               # chart 3, written by the notebook
├── stroke_paradox_analysis.ipynb          # the complete analysis, documented inline
├── run_all.py                             # one-command reproduction + number checks
├── requirements.txt
├── CITATION.cff                           # how to cite this repository
├── LICENSE
└── README.md
```

`_build/` appears after a run of `run_all.py` and is git-ignored: it holds the executed scratch
copy of the notebook so a failed experiment cannot overwrite the committed outputs.

---

## 9. Licences and citation

- **Code** in this repository: MIT, see [`LICENSE`](LICENSE).
- **Data** in `data/`: CC BY 4.0, © Our World in Data / WHO / UN Population Division. Redistributed unmodified with attribution.

World Health Organization. (2024). *Global Health Estimates 2021: Deaths by cause, age, sex, by country and by region, 2000–2021* [Data set]. Distributed by Our World in Data. https://ourworldindata.org/grapher/deaths-from-strokes-ghe

United Nations, Department of Economic and Social Affairs, Population Division. (2024). *World Population Prospects 2024: Total population and population by age group* [Data set]. Distributed by Our World in Data. https://ourworldindata.org/grapher/population

---

## 10. Author

Li Tianhao (MC663312) — MSc Data Science (Precision Medicine), University of Macau. Analysis completed as part of CISC7204 *Data Analysis and Visualisation*. Individual project.

Portfolio entry: https://macau-litianhao.github.io/data-science-portfolio/
