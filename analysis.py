import pandas as pd
import os
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind

# LOAD DATA
sent = pd.read_csv("data/fear_greed_index.csv")
trades = pd.read_csv("data/historical_data.csv")

print("Sentiment shape:", sent.shape)
print("Trades shape:", trades.shape)


# INSPECT DATA
print("\nSENTIMENT INFO")
print(sent.info())

print("\nTRADES INFO")
print(trades.info())


# DATE CONVERSION
sent["date"] = pd.to_datetime(sent["date"]).dt.date
trades["date"] = pd.to_datetime(trades["Timestamp"], unit="ms").dt.date


# MERGE DATASETS
df = trades.merge(
    sent[["date","classification"]],
    on="date",
    how="left"
)

print("\nCLASSIFICATION COUNTS:")
print(df["classification"].value_counts(dropna=False))


# CLEAN DATA
df = df.dropna(subset=["classification"])
print("\nRows after cleaning:", len(df))


# DAILY METRICS TABLE
daily = df.groupby(["Account","date","classification"]).agg(
    pnl=("Closed PnL","sum"),
    trades=("Account","count"),
    avg_size=("Size USD","mean")
).reset_index()

print("\nDaily sample:")
print(daily.head())


# PERFORMANCE ANALYSIS
print("\nAvg PnL by Sentiment")
print(daily.groupby("classification")["pnl"].mean())


# STATISTICAL TEST
fear = daily[daily["classification"]=="Fear"]["pnl"]
greed = daily[daily["classification"]=="Greed"]["pnl"]

stat, p = ttest_ind(fear, greed, equal_var=False)

print("\nT-test result:")
print("statistic =", stat)
print("p-value =", p)


# BEHAVIOR ANALYSIS
print("\nAvg Trades Per Day by Sentiment")
print(daily.groupby("classification")["trades"].mean())

print("\nAvg Trade Size by Sentiment")
print(daily.groupby("classification")["avg_size"].mean())


# SEGMENT TRADERS
daily["activity_level"] = pd.qcut(
    daily["trades"],
    3,
    labels=["Low","Medium","High"]
)

print("\nPnL by Activity Level:")
print(daily.groupby("activity_level")["pnl"].mean())


# SAVE OUTPUT FILES
os.makedirs("outputs", exist_ok=True)

daily.to_csv("outputs/01_daily_metrics.csv", index=False)

daily.groupby("classification")["pnl"].mean().to_csv(
    "outputs/02_pnl_by_sentiment.csv"
)

daily.groupby("classification")["trades"].mean().to_csv(
    "outputs/03_trades_by_sentiment.csv"
)

daily.groupby("classification")["avg_size"].mean().to_csv(
    "outputs/04_size_by_sentiment.csv"
)

daily.groupby("activity_level")["pnl"].mean().to_csv(
    "outputs/05_pnl_by_activity.csv"
)


# SAVE CHART
daily.groupby("classification")["pnl"].mean().plot(kind="bar")
plt.title("Average PnL by Sentiment")
plt.tight_layout()
plt.savefig("outputs/06_pnl_chart.png")
plt.close()

print("\nAll outputs saved to outputs/ folder")
