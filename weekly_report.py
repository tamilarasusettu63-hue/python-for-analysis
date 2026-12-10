"""Automated weekly sales report.

Run:  python weekly_report.py                (uses sales.csv, writes to reports/<latest week>/)
      python weekly_report.py --input other.csv --out my_reports
Schedule it (Linux/Mac cron, every Monday 8:00):
      0 8 * * 1  cd /path/to/python-for-analysis && python weekly_report.py
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid", context="notebook")


def load_and_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["store"] = df["store"].str.strip().str.title()
    df["week_start"] = pd.to_datetime(df["week_start"])
    df = df.drop_duplicates()
    df["units"] = df["units"].fillna(0)
    df["revenue"] = df["units"] * df["unit_price"]
    return df


def summarise(df: pd.DataFrame) -> dict:
    latest, previous = sorted(df["week_start"].unique())[-1], sorted(df["week_start"].unique())[-2]
    weekly = df.groupby("week_start")["revenue"].sum()
    return {
        "latest": pd.Timestamp(latest),
        "latest_rev": weekly[latest],
        "prev_rev": weekly[previous],
        "by_store": df.groupby("store")["revenue"].sum().sort_values(ascending=False),
        "by_product": df.groupby("product")["revenue"].sum().sort_values(ascending=False),
        "pivot": df.pivot_table(index="store", columns="category", values="revenue", aggfunc="sum"),
        "weekly_by_store": df.pivot_table(index="week_start", columns="store", values="revenue", aggfunc="sum"),
    }


def make_charts(s: dict, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.barplot(x=s["by_store"].index, y=s["by_store"].values / 1e6, color="#2563eb", ax=ax)
    ax.set(title="Revenue by store", xlabel="", ylabel="Revenue (million)")
    fig.tight_layout(); fig.savefig(out / "revenue_by_store.png", dpi=130); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.lineplot(data=s["weekly_by_store"] / 1e3, dashes=False, ax=ax)
    ax.set(title="Weekly revenue by store", xlabel="Week", ylabel="Revenue (thousand)")
    ax.legend(title="")
    fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(out / "weekly_trend.png", dpi=130); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.heatmap(s["pivot"] / 1e6, annot=True, fmt=".2f", cmap="Blues", cbar_kws={"label": "Revenue (million)"}, ax=ax)
    ax.set(title="Revenue: store x category", xlabel="", ylabel="")
    fig.tight_layout(); fig.savefig(out / "store_category_heatmap.png", dpi=130); plt.close(fig)


def write_report(s: dict, out: Path) -> None:
    change = (s["latest_rev"] / s["prev_rev"] - 1) * 100
    text = f"""# Weekly sales report: week of {s['latest']:%d %b %Y}

- Revenue this week: **{s['latest_rev']:,.0f}** ({change:+.1f}% vs previous week)
- Top store (all weeks so far): **{s['by_store'].index[0]}**
- Top product by revenue: **{s['by_product'].index[0]}**

## Revenue by store
{s['by_store'].to_frame('revenue').to_markdown(floatfmt=',.0f')}

## Store x category
{s['pivot'].to_markdown(floatfmt=',.0f')}
"""
    (out / "report.md").write_text(text)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="sales.csv")
    ap.add_argument("--out", default="reports")
    args = ap.parse_args()

    df = load_and_clean(args.input)
    s = summarise(df)
    out = Path(args.out) / f"{s['latest']:%Y-%m-%d}"
    out.mkdir(parents=True, exist_ok=True)
    make_charts(s, out)
    write_report(s, out)
    print(f"Report for week of {s['latest']:%Y-%m-%d} saved in {out}/")


if __name__ == "__main__":
    main()
