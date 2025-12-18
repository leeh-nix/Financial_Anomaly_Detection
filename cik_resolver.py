import streamlit as st
import requests

SEC_TICKER_CIK_URL = "https://www.sec.gov/files/company_tickers.json"

HEADERS = {"User-Agent": "someone01@example.com"}

_CIK_CACHE = {}


@st.cache_data
def resolve_cik(ticker: str) -> str:
    ticker = ticker.upper()
    if ticker in _CIK_CACHE:
        return _CIK_CACHE[ticker]

    resp = requests.get(SEC_TICKER_CIK_URL, headers=HEADERS, timeout=30)
    resp.raise_for_status()

    for item in resp.json().values():
        if item["ticker"].upper() == ticker:
            cik = str(item["cik_str"]).zfill(10)
            _CIK_CACHE[ticker] = cik
            return cik

    raise ValueError(f"Ticker '{ticker}' not found in SEC database")
