def add_ratios(df):
    df = df.copy()

    df["gross_profit"] = df["revenue"] - df["cogs"]
    df["gross_margin"] = df["gross_profit"] / df["revenue"]
    df["net_margin"] = df["net_income"] / df["revenue"]

    df["debt_to_equity"] = df["liabilities"] / df["equity"]
    df["debt_ratio"] = df["liabilities"] / df["assets"]

    df["roa"] = df["net_income"] / df["assets"]
    df["roe"] = df["net_income"] / df["equity"]

    df["revenue_growth"] = df["revenue"].pct_change()
    df["net_income_growth"] = df["net_income"].pct_change()

    df["inventory_ratio"] = df["inventory"] / df["revenue"]
    df["receivable_ratio"] = df["receivables"] / df["revenue"]

    df["eps"] = df["net_income"] / df["shares_outstanding"]

    return df
