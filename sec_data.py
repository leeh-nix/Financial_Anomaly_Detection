import requests
import pandas as pd
import time
import os
from config import USER_AGENT, BASE_FACTS, CONCEPTS


def fetch_companyfacts(cik: str, session: requests.Session):
    url = BASE_FACTS.format(cik=cik.zfill(10))
    r = session.get(url, headers={"User-Agent": USER_AGENT}, timeout=30)
    r.raise_for_status()
    time.sleep(0.2)
    return r.json()


def pick_unit_series(concept_obj, prefer=("USD", "USD/shares", "shares")):
    units = concept_obj.get("units", {})
    for u in prefer:
        if u in units:
            return units[u]
    if units:
        return next(iter(units.values()))
    return None


def extract_concept_series(facts: dict, candidates):
    rows = []
    usgaap = facts.get("facts", {}).get("us-gaap", {})

    for name in candidates:
        if name in usgaap:
            series = pick_unit_series(usgaap[name])
            if series:
                for item in series:
                    val = item.get("val")
                    if isinstance(val, (int, float)):
                        rows.append({
                            "concept": name,
                            "end": item.get("end"),
                            "fy": item.get("fy"),
                            "fp": item.get("fp"),
                            "form": item.get("form"),
                            "filed": item.get("filed"),
                            "val": float(val),
                        })

    df = pd.DataFrame(rows)
    if len(df):
        df["end"] = pd.to_datetime(df["end"], errors="coerce")
    return df


def assemble_company_quarters(ticker, cik, years, filing_type, session):
    facts = fetch_companyfacts(cik, session)

    frames = []
    for colname, cand in CONCEPTS.items():
        s = extract_concept_series(facts, cand)
        if len(s):
            s["col"] = colname
            frames.append(s)

    if not frames:
        return pd.DataFrame()

    long_df = pd.concat(frames, ignore_index=True)

    if filing_type:
        long_df = long_df[(long_df["form"].eq(filing_type)) | (long_df["form"].isna())]

    if long_df["end"].notna().any():
        cutoff = pd.Timestamp.today() - pd.DateOffset(years=years)
        long_df = long_df[long_df["end"] >= cutoff]

    wide = (
        long_df.sort_values(["end", "col"])
        .pivot_table(index="end", columns="col", values="val", aggfunc="last")
        .reset_index()
        .sort_values("end")
        .reset_index(drop=True)
    )

    wide.insert(0, "ticker", ticker)
    wide.insert(1, "cik", cik)

    fp_map = (
        long_df.dropna(subset=["end", "fp"])
        .sort_values(["end"])
        .drop_duplicates(subset=["end"])
        .set_index("end")["fp"]
    )
    wide["fp"] = wide["end"].map(fp_map.to_dict())
    wide = wide.rename(columns={"end": "period_end"})
    return wide
