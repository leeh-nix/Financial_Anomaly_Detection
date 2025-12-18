def clean_financials(df):
    df = df.copy()
    df = df.sort_values("period_end").reset_index(drop=True)

    if "fp" in df:
        df = df[(df["fp"].isna()) | (df["fp"] == "FY")]

    df["year"] = df["period_end"].dt.year

    required = ["revenue", "net_income", "assets", "equity"]
    exists = [c for c in required if c in df]
    df = df.dropna(subset=exists, how="any")

    thresh = int(0.3 * len(df))
    df = df.dropna(axis=1, thresh=thresh)

    return df
