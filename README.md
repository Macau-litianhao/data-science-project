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

The first two rows move in opposite directions. Both are correct. Resolving the contradiction is the whole point of the project.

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
| Visualise | Chart 1: deaths as bars against the age-standardised rate as a line (dual axis). Chart 2: change in the five age bands | `matplotlib` |

Two deliberate choices keep the analysis honest. The join is an inner join, so every retained country-year is supported by both the rate and the count table. And the crude rate is computed from China's *actual* population in each year rather than from a fixed denominator.

---

## 5. Key findings

![The paradox in one picture: deaths rising while the age-standardised rate falls](figures/01_stroke_paradox.png)

**Chart 1 — the paradox.** Total deaths climb from 1.89 to 2.53 million while the age-standardised rate declines from 187.1 to 117.5 per 100,000. The decline is not monotonic: the rate peaks in 2004 before turning down, so "stroke risk has been falling since 2000" is a slight overstatement.

![The ageing mechanism: growth in China's 65+ population versus every younger band](figures/02_ageing_mechanism.png)

**Chart 2 — the mechanism.** The 65+ population more than doubled (+111.4%), while every younger band shrank: ages 25-64 grew only 24.0%, and ages 15-24, 5-14, and under-5 fell by 20.3%, 21.9%, and 13.3% respectively.

### The bracketing argument

The three growth rates bracket the answer:

| Comparison | Growth | Reading |
|:--|--:|:--|
| Total population | +12.4% | growth alone **under-predicts** the rise in deaths |
| **Stroke deaths** | **+33.6%** | sits between the two extremes |
| Population aged 65+ | +111.4% | one-for-one growth with the elderly **over-predicts** it |

Deaths grew faster than the population but far more slowly than the 65+ group. The evidence is therefore consistent with two things happening at once: population ageing pushing deaths up, and genuine age-specific risk pushing them down. The crude rate (+18.9%) is the compromise between the two.

---

## 6. Limitation

The ageing explanation is an **indirect comparison, not a formal demographic decomposition**. Separating "how much of the rise is ageing" from "how much is age-specific risk" would require age-specific stroke death *counts*, which are not present in these four files — the available age breakdown covers population only. The notebook therefore establishes the direction and the mechanism, but should not be read as claiming a precise percentage attributable to ageing.

A second, related caveat: the WHO estimates are modelled, and any revision to cause-of-death coding over a 21-year window propagates into these series.

### What I would do next

1. **Fetch age-specific stroke deaths** (WHO GHE disaggregated by age band, or the Global Burden of Disease study) and run a proper decomposition — Kitagawa or Arriaga — to split the 33.6% rise into ageing and risk components.
2. **Add a comparison country** with a different ageing trajectory, such as Japan or Brazil, to test whether the same bracket appears.
3. **Replace the dual-axis chart** with a two-panel figure sharing one x-axis, which removes the visual implication that the two series cross.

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
checks that both figures were regenerated and that every number quoted in this README appears in
the output. It ends with a pass/fail table and exits non-zero on failure:

```text
numbers quoted in the README
  PASS  4,268     merged country-year rows survive the join
  PASS  -37.2%    fall in the age-standardised rate, 2000-2021
  PASS  +33.6%    rise in total stroke deaths
  ...
PASS  19.2s, 0 problem(s)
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
own directory, so launch it from the repository root, and it writes the two charts into
`figures/`. No absolute paths, no downloads, and no network access are required after cloning. A
clean run takes about 15 seconds.

### Reproducibility check

| Expectation | Where it is verified |
|:--|:--|
| 4,268 country-year rows survive the merge, no missing values introduced | notebook §2.3 |
| Reconstructed deaths match reported counts | notebook §2.6 |
| 37.2% (rate), 33.6% (deaths), 12.4% (population), 18.9% (crude rate) | notebook §2.5 |
| 111.4% growth in the 65+ group | notebook §3.3 |
| `figures/01_stroke_paradox.png` and `figures/02_ageing_mechanism.png` regenerated | notebook §3.1, §3.2 |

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
│   └── 02_ageing_mechanism.png            # chart 2, written by the notebook
├── stroke_paradox_analysis.ipynb          # the complete analysis, documented inline
├── run_all.py                             # one-command reproduction + number checks
├── requirements.txt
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
