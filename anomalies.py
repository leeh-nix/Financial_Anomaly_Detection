import numpy as np
from sklearn.ensemble import IsolationForest

def detect_zscore_anomalies(df, column, thresh=2.0):
    df = df.copy()
    df[f"{column}_z"] = (df[column] - df[column].mean()) / df[column].std()
    df[f"{column}_anomaly"] = df[f"{column}_z"].abs() > thresh
    return df


def add_isolation_forest_anomalies(df):
    df = df.copy()

    feature_cols = [
        "revenue", "net_income", "assets", "liabilities",
        "debt_to_equity", "revenue_growth", "net_income_growth"
    ]

    train_df = df[feature_cols].dropna()

    iso = IsolationForest(
        n_estimators=200,
        contamination=0.15,
        random_state=42
    )

    iso.fit(train_df)

    preds = iso.predict(train_df)       # -1 anomaly, 1 normal
    scores = iso.decision_function(train_df)

    df["ml_anomaly"] = 0
    df.loc[train_df.index, "ml_anomaly"] = preds

    df["ml_score"] = np.nan
    df.loc[train_df.index, "ml_score"] = scores

    return df
