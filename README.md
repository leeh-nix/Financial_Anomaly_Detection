# Fraud Detection through Financial Anomalies (FDA-2)

This project implements an automated system to identify financial anomalies in SEC EDGAR filings that may indicate potential fraud risk. The system applies statistical and machine learning techniques to multi-year financial statement data and presents results through an interactive dashboard and downloadable reports.

---

## Project Objectives
- Extract multi-year financial data from SEC EDGAR filings
- Perform data cleaning and feature engineering on financial metrics
- Apply statistical (Z-score) and ML-based (Isolation Forest) anomaly detection
- Compare multi-year trends to identify sudden deviations
- Provide an automated pipeline and interactive dashboard for analysis

---

## Data Source
- **SEC EDGAR Company Facts API**
- Annual financial filings (Form 10-K)
- Publicly reported U.S. GAAP financial data

---

## Methodology
1. **Data Extraction**
   - Financial data is retrieved from SEC EDGAR using company tickers and resolved CIK identifiers.

2. **Data Preprocessing**
   - Cleaning, normalization, and alignment of fiscal periods.

3. **Feature Engineering**
   - Financial ratios such as margins, leverage, growth rates, and efficiency metrics.

4. **Anomaly Detection**
   - Z-score analysis for statistical anomalies.
   - Isolation Forest for multivariate anomaly detection.

5. **Visualization and Reporting**
   - Interactive Streamlit dashboard.
   - Automated PDF and DOCX report generation.


---

## Installation
Create a virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```
Run pipeline and stremlit dashboard:
```bash
streamlit run app.py
```