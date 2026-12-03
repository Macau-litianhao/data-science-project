# Data files

Four unmodified CSV exports from [Our World in Data](https://ourworldindata.org/), used by
`../stroke_paradox_analysis.ipynb`. Nothing here is generated, cleaned, or rewritten — the
notebook does all filtering at run time so that the raw files stay auditable.

All four files share the same three key columns: `Entity` (display name), `Code` (ISO 3166-1
alpha-3, blank for aggregates) and `Year`.

| # | File | Value column(s) | Unit | Rows | Coverage | Upstream source |
|--:|:--|:--|:--|--:|:--|:--|
| 1 | `01_stroke_age_standardized_death_rate.csv` | `Age-standardized death rate from stroke among both sexes` | deaths per 100,000, age-standardised | 4,422 | 2000-2021 | WHO, Global Health Estimates 2021 |
| 2 | `02_stroke_total_deaths.csv` | `Total deaths from stroke among both sexes` | persons per year | 4,422 | 2000-2021 | WHO, Global Health Estimates 2021 |
| 3 | `03_population_total.csv` | `Population` | persons | 58,824 | 1950-2023 | UN, World Population Prospects 2024 |
| 4 | `04_population_by_age_group.csv` | `Ages 65+`, `Ages 25-64`, `Ages 15-24`, `Ages 5-14`, `Under-5s` | persons per band | 19,388 | 1950-2023 | UN, World Population Prospects 2024 |

## Things to know before using these files

**Aggregate rows are present.** Files 1 and 2 contain OWID and UN regions (`OWID_WRL`,
`OWID_EUR`, …) alongside countries. They carry no `Code`, which is how the notebook filters
them out. Any analysis that skips this step will double-count.

**Files 1 and 2 align exactly.** Both cover the same 4,422 country-years for 2000-2021, so an
inner join loses nothing; the notebook verifies this rather than assuming it.

**The stroke columns are pre-aggregated.** They are combined over sex and over age. Age-specific
or sex-specific death rates cannot be derived from these files, which is the binding limitation
of the project — see section 6 of the main README.

**Population runs longer than mortality.** Files 3 and 4 start in 1950, but stroke data stops at
2021 and starts at 2000, so the population series is trimmed to the analysis window.

## Source URLs

- Stroke deaths and rates: https://ourworldindata.org/grapher/deaths-from-strokes-ghe
- Total population: https://ourworldindata.org/grapher/population
- Population by age group: https://ourworldindata.org/grapher/population-by-age-group

## Checksums

The four files are byte-for-byte what OWID served at the time of download. OWID revises
its series when WHO or the UN publish new estimates, so if a rerun disagrees with the
numbers in the main README, verify these sums first — a mismatch means the inputs changed,
not that the analysis broke.

```text
6f9c8a8812b74ed21597fab3336f130aef516d03cdac66fe3635cbee9bbef40c  01_stroke_age_standardized_death_rate.csv
8f92610a3ce9a98042fd25e6ebc148f2cd92a5e2317b9d4a1c467708daa8a7ca  02_stroke_total_deaths.csv
6e72d4ffe8f0e940df60c90b13c8ad6eda85043b995b244e8b3e20b1e833b541  03_population_total.csv
602e74d0b95aa509a664dbb5b19c4ac8d280a48ec1e572a4cee044e1a458ade5  04_population_by_age_group.csv
```

Check on Linux or macOS with `sha256sum data/*.csv`, on Windows with
`Get-FileHash data\*.csv -Algorithm SHA256`.

## Licence

CC BY 4.0. Attribution: Our World in Data, built on WHO Global Health Estimates 2021 and
UN World Population Prospects 2024. Redistributed here unmodified for academic use.
