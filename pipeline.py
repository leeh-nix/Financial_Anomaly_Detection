from sec_data import assemble_company_quarters
from cleaning import clean_financials
from ratios import add_ratios
from anomalies import detect_zscore_anomalies, add_isolation_forest_anomalies
from visualize import *
from reporting import generate_pdf_report
from config import TICKER_TO_CIK, FIGDIR, OUTDIR
from cik_resolver import resolve_cik
import requests



# @st.cache_data
def run_pipeline(tickers, years=10, filing_type="10-K"):
    results = {}

    for ticker in tickers:
        # cik = TICKER_TO_CIK[ticker]
        cik = resolve_cik(ticker)

        with requests.Session() as session:
            raw = assemble_company_quarters(ticker, cik, years, filing_type, session)

        clean = clean_financials(raw)
        ratio = add_ratios(clean)

        df = ratio.copy()
        for m in [
            "debt_to_equity",
            "net_income",
            "revenue_growth",
            "net_income_growth",
        ]:
            df = detect_zscore_anomalies(df, m)

        df = add_isolation_forest_anomalies(df)

        plot_revenue_vs_net_income(df, FIGDIR, ticker)
        plot_de_ratio_anomalies(df, FIGDIR, ticker)
        plot_ml_anomalies(df, FIGDIR, ticker)

        generate_pdf_report(df, FIGDIR, OUTDIR, ticker=ticker)

        results[ticker] = df

    return results
