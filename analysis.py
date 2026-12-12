"""
Ukraine macroeconomic analysis, 2015-2024.

Python version of my Excel coursework (growth rates, indices, logarithms,
moving averages, descriptive statistics, rank and percentile).

Run:  python analysis.py
Output: CSV tables and PNG charts in the "output" folder.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # draw charts to files, no window needed
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "ukraine_macro_2015_2024.csv"
OUTPUT_DIR = BASE_DIR / "output"

LABELS = {
    "gdp_bn_usd": "GDP, bn USD",
    "unemployment_pct": "Unemployment rate, %",
    "uah_per_usd": "Exchange rate, UAH per USD",
}


def load_data() -> pd.DataFrame:
    """Read the dataset; the year is the row index."""
    return pd.read_csv(DATA_FILE, index_col="year")


def growth_table(df: pd.DataFrame) -> pd.DataFrame:
    """Absolute change and growth rate (%) compared with the previous year."""
    change = df.diff().add_suffix("_change")
    growth = (df.pct_change() * 100).add_suffix("_growth_pct")
    return pd.concat([change, growth], axis=1)


def index_table(df: pd.DataFrame) -> pd.DataFrame:
    """Index with the first year = 100, so all indicators are comparable."""
    return (df / df.iloc[0] * 100).add_suffix("_index")


def log_table(df: pd.DataFrame) -> pd.DataFrame:
    """Natural logarithm and its yearly change (approx. growth rate)."""
    logs = np.log(df)
    return pd.concat(
        [logs.add_suffix("_ln"), logs.diff().add_suffix("_ln_change")], axis=1
    )


def moving_average(df: pd.DataFrame, window: int = 3) -> pd.DataFrame:
    """Moving average over `window` years; smooths short-term noise."""
    return df.rolling(window).mean().add_suffix(f"_ma{window}")


def descriptive_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Same measures as Excel's Descriptive Statistics tool."""
    stats = pd.DataFrame(
        {
            "Mean": df.mean(),
            "Standard Error": df.std() / np.sqrt(len(df)),
            "Median": df.median(),
            "Standard Deviation": df.std(),
            "Sample Variance": df.var(),
            "Kurtosis": df.kurt(),
            "Skewness": df.skew(),
            "Range": df.max() - df.min(),
            "Minimum": df.min(),
            "Maximum": df.max(),
        }
    )
    return stats.T


def rank_percentile(df: pd.DataFrame) -> pd.DataFrame:
    """Rank (1 = highest) and percentile, as in Excel's Rank and Percentile.

    Percentile = share of other observations that are strictly lower.
    """
    n = len(df)
    rank = df.rank(ascending=False, method="min").astype(int).add_suffix("_rank")
    percentile = df.apply(
        lambda col: col.apply(lambda value: (col < value).sum() / (n - 1))
    ).add_suffix("_percentile")
    return pd.concat([rank, percentile], axis=1)


# ---------- charts ----------

def plot_levels(df: pd.DataFrame, ma: pd.DataFrame) -> None:
    fig, axes = plt.subplots(3, 1, figsize=(8, 9), sharex=True)
    for ax, col in zip(axes, df.columns):
        ax.plot(df.index, df[col], marker="o", label="Actual")
        ax.plot(ma.index, ma[f"{col}_ma3"], linestyle="--", label="3-year moving average")
        ax.set_ylabel(LABELS[col])
        ax.grid(alpha=0.3)
        ax.legend()
    axes[0].set_title("Ukraine: key indicators, 2015-2024")
    axes[-1].set_xlabel("Year")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "levels_and_moving_average.png", dpi=150)
    plt.close(fig)


def plot_index(idx: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    for col in idx.columns:
        ax.plot(idx.index, idx[col], marker="o", label=LABELS[col.replace("_index", "")])
    ax.axhline(100, color="grey", linewidth=1)
    ax.set_title("Indicators compared on one scale (first year = 100)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Index")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "index_comparison.png", dpi=150)
    plt.close(fig)


def plot_gdp_growth(growth: pd.DataFrame) -> None:
    series = growth["gdp_bn_usd_growth_pct"].dropna()
    colors = ["tab:red" if v < 0 else "tab:blue" for v in series]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(series.index, series.values, color=colors)
    ax.axhline(0, color="black", linewidth=1)
    ax.set_title("Ukraine: annual GDP growth, %")
    ax.set_xlabel("Year")
    ax.set_ylabel("Growth, %")
    ax.set_xticks(series.index)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "gdp_growth.png", dpi=150)
    plt.close(fig)


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = load_data()

    growth = growth_table(df)
    idx = index_table(df)
    logs = log_table(df)
    ma = moving_average(df)
    stats = descriptive_stats(df)
    ranks = rank_percentile(df)

    growth.round(3).to_csv(OUTPUT_DIR / "growth.csv")
    idx.round(3).to_csv(OUTPUT_DIR / "index.csv")
    logs.round(3).to_csv(OUTPUT_DIR / "logarithms.csv")
    ma.round(3).to_csv(OUTPUT_DIR / "moving_average.csv")
    stats.round(3).to_csv(OUTPUT_DIR / "descriptive_statistics.csv")
    ranks.round(3).to_csv(OUTPUT_DIR / "rank_percentile.csv")

    plot_levels(df, ma)
    plot_index(idx)
    plot_gdp_growth(growth)

    print("Descriptive statistics:")
    print(stats.round(3))
    print()
    print("Highlights:")
    print(f"- GDP peak: {df['gdp_bn_usd'].idxmax()} ({df['gdp_bn_usd'].max()} bn USD)")
    print(f"- Highest unemployment: {df['unemployment_pct'].idxmax()} ({df['unemployment_pct'].max()}%)")
    print(f"- GDP growth in 2022: {growth.loc[2022, 'gdp_bn_usd_growth_pct']:.1f}%")
    print(f"- UAH/USD index in {idx.index[-1]}: {idx.iloc[-1]['uah_per_usd_index']:.1f}")
    print(f"\nFiles saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
