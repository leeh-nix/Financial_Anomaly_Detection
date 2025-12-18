import os

USER_AGENT = "someone01@gmail.com"

OUTDIR = "data"
FIGDIR = os.path.join(OUTDIR, "figures")

os.makedirs(OUTDIR, exist_ok=True)
os.makedirs(FIGDIR, exist_ok=True)

BASE_FACTS = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"

TICKER_TO_CIK = {
    "GE": "0000040545",
    "TSLA": "0001318605",
    "GOOGL": "0001652044",
    "META": "0001326801",
    "CISCO": "0000858877",
    "NFLX": "0001065280",
    "AAPL": "0000320193",
}

CONCEPTS = {
    "revenue": [
        "Revenues",
        "SalesRevenueNet",
        "RevenueFromContractWithCustomerExcludingAssessedTax",
    ],
    "cogs": ["CostOfRevenue", "CostOfGoodsAndServicesSold"],
    "operating_expense": ["OperatingExpenses"],
    "operating_income": ["OperatingIncomeLoss"],
    "gross_profit": ["GrossProfit"],
    "net_income": ["NetIncomeLoss"],
    "assets": ["Assets"],
    "liabilities": ["Liabilities"],
    "equity": ["StockholdersEquity"],
    "cash": ["CashAndCashEquivalentsAtCarryingValue"],
    "receivables": ["AccountsReceivableNetCurrent"],
    "inventory": ["InventoryNet"],
    "shares_outstanding": [
        "CommonStockSharesOutstanding",
        "EntityCommonStockSharesOutstanding",
    ],
}
