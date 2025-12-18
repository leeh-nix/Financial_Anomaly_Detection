import pandas as pd


def derive_primary_signal(row):
    signals = []

    if row.get("debt_to_equity_anomaly", False):
        signals.append("Leverage spike")
    if row.get("net_income_anomaly", False):
        signals.append("Profitability shock")
    if row.get("revenue_growth_anomaly", False):
        signals.append("Revenue deviation")
    if row.get("net_income_growth_anomaly", False):
        signals.append("Earnings volatility")

    if not signals and row.get("ml_anomaly") == -1:
        signals.append("Multivariate anomaly")

    return signals[0] if signals else "—"


def build_anomaly_summary(df):
    rows = []

    for _, row in df.iterrows():
        z_flags = []
        if row.get("debt_to_equity_anomaly", False):
            z_flags.append("Debt/Equity")
        if row.get("net_income_anomaly", False):
            z_flags.append("Net Income")
        if row.get("revenue_growth_anomaly", False):
            z_flags.append("Revenue Growth")
        if row.get("net_income_growth_anomaly", False):
            z_flags.append("NI Growth")

        ml_flag = "Yes" if row.get("ml_anomaly") == -1 else "No"

        if z_flags or ml_flag == "Yes":
            rows.append(
                {
                    "Year": int(row["year"]),
                    "Z-Score Anomalies": ", ".join(z_flags) if z_flags else "None",
                    "ML Anomaly": ml_flag,
                    "Primary Signal": derive_primary_signal(row),
                }
            )
    summary_df = pd.DataFrame(rows)
    return summary_df.sort_values(by=["ML Anomaly", "Year"], ascending=[False, True])
