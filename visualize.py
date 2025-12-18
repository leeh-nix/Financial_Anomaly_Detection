import matplotlib.pyplot as plt
import os

def plot_revenue_vs_net_income(df, figdir, ticker):
    plt.figure(figsize=(10,5))
    plt.plot(df["year"], df["revenue"], label="Revenue")
    plt.plot(df["year"], df["net_income"], label="Net Income")
    plt.legend(); plt.grid(True)
    path = os.path.join(figdir, f"{ticker}_rev_net.png")
    plt.savefig(path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_de_ratio_anomalies(df, figdir, ticker):
    plt.figure(figsize=(10,5))
    plt.plot(df["year"], df["debt_to_equity"], label="D/E")
    an = df[df["debt_to_equity_anomaly"] == True]
    plt.scatter(an["year"], an["debt_to_equity"], s=140)
    plt.legend(); plt.grid(True)
    path = os.path.join(figdir, f"{ticker}_de_ratio_anom.png")
    plt.savefig(path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_ml_anomalies(df, figdir, ticker):
    plt.figure(figsize=(10,5))
    plt.plot(df["year"], df["debt_to_equity"])
    ml = df[df["ml_anomaly"] == -1]
    plt.scatter(ml["year"], ml["debt_to_equity"], s=180)
    plt.grid(True)
    path = os.path.join(figdir, f"{ticker}_ml_anom.png")
    plt.savefig(path, dpi=300, bbox_inches="tight")
    plt.close()
