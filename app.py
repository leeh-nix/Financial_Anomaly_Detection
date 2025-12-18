import streamlit as st
from builder import build_anomaly_summary
from pipeline import run_pipeline

st.title("Financial Anomaly Detection Dashboard")

POPULAR_TICKERS = ["GE", "AAPL", "MSFT", "TSLA", "AMZN", "META", "GOOGL", "NVDA"]

selected_ticker = st.sidebar.selectbox(
    "Choose from popular companies", POPULAR_TICKERS, index=0
)

custom_ticker = st.sidebar.text_input("Or enter a custom ticker", "").upper().strip()

ticker = custom_ticker if custom_ticker else selected_ticker
years = st.sidebar.slider("Years", 5, 20, 10)

if st.sidebar.button("Run Analysis"):
    results = run_pipeline([ticker], years=years)

    try:
        results = run_pipeline([ticker], years=years)
        df = results[ticker]
        # st.dataframe(df)
    except Exception as e:
        st.error(str(e))
    # finally:
    #     df = results[ticker]

    summary_df = build_anomaly_summary(df)  # type: ignore

    st.subheader(f"Anomaly Summary of {ticker}")
    # st.dataframe(summary_df, use_container_width=True)

    if len(summary_df):
        st.dataframe(summary_df, use_container_width=True)
    else:
        st.info("No significant anomalies detected in the selected period.")

    ################

    st.subheader("Key Observations")

    if not summary_df.empty:
        for _, r in summary_df.iterrows():
            st.write(
                f"- **{r['Year']}**: {r['Primary Signal']} "
                f"(ML Flag: {r['ML Anomaly']})"
            )
    else:
        st.write("No significant anomalies detected in the selected period.")

    ################

    st.subheader("Revenue & Net Income")
    st.line_chart(df.set_index("year")[["revenue", "net_income"]])  # type: ignore
    st.caption(
        "Divergence between revenue and net income may indicate rising costs, "
        "one-time charges, or operational restructuring impacts."
    )

    st.subheader("Debt-to-Equity")
    st.line_chart(df.set_index("year")[["debt_to_equity"]])  # type: ignore
    st.caption(
        "Sharp increases in leverage can signal financial stress and may increase "
        "incentives for earnings management."
    )

    st.subheader("ML Anomaly Score")
    st.line_chart(df.set_index("year")[["ml_score"]])  # type: ignore
    st.caption(
        "Isolation Forest identifies years that deviate across multiple financial "
        "dimensions simultaneously, warranting further investigation."
    )
