# Ukraine Macroeconomic Analysis (2015-2024)

A Python project that analyses three key indicators of the Ukrainian economy: **GDP**, **unemployment rate** and the **UAH/USD exchange rate**. It repeats my Excel coursework in Python, so the whole analysis can be rerun with one command.

## What the project does

| Step | Method |
|------|--------|
| Growth | Yearly change and growth rate (%) |
| Index | All indicators rebased to first year = 100, so they can be compared |
| Logarithms | Natural log and log change (approximate growth rate) |
| Smoothing | 3-year moving average |
| Descriptive statistics | Mean, median, standard deviation, variance, skewness, kurtosis, range |
| Ranking | Rank and percentile of every year |
| Charts | Levels with moving average, index comparison, GDP growth |

The results match the tables I built by hand in Excel (HW 4 and HW 5).

## Main results

- GDP peaked in **2021 at 200.1 bn USD**, fell by **19.8% in 2022**, and recovered to 190 bn USD in 2024.
- Unemployment was highest in **2022 (21.1%)** and fell to 14.5% by 2024.
- The hryvnia lost value steadily: the UAH/USD index reached **184.4** in 2024 (2015 = 100).

![Index comparison](index_comparison.png)

## How to run

```bash
pip install -r requirements.txt
python analysis.py
```

Tables (CSV) and charts (PNG) are saved to the `output/` folder.

## Project structure

```
ukraine-macro-analysis/
├── analysis.py                    # all calculations and charts
├── ukraine_macro_2015_2024.csv    # input data
├── *.png                          # example charts
├── requirements.txt
└── README.md
```

## Tools

Python, pandas, NumPy, Matplotlib.

## Data

Annual indicators for Ukraine used in university coursework. Source: *(add the original source of the data here)*.

## Author

Daria Hel, International Commerce and Investment, Taras Shevchenko National University of Kyiv.
