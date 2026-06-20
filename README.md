# MATH 499 Market Prediction Portfolio Candidate

Cleaned market-prediction notebook candidate based on Peter's MATH 499 work.

This candidate is intended to show applied machine-learning workflow in a finance/time-series context. It is not a live-trading system, investment advice, or production forecasting product.

## What It Demonstrates

- Market data ingestion with Python notebooks.
- Feature exploration and correlation analysis.
- Regression modeling with scikit-learn and XGBoost.
- Comparing predictions across equity index, crypto, and FX-style assets.
- Practical notebook cleanup: outputs removed, provider credentials externalized, duplicate/reference material excluded.

## Included Notebooks

- `notebooks/SPX Daily Prediction.ipynb`
- `notebooks/BTC Daily Prediction.ipynb`
- `notebooks/US30 Daily Prediction.ipynb`
- `notebooks/Daily GBPUSD.ipynb`

## Not Included

- Raw reference PDFs and trading books.
- Duplicate notebooks and copy files.
- Hard-coded market-data credentials.
- Notebook checkpoints, generated caches, and local data dumps.

## Local Validation

From this folder:

```bash
python3 tests/validate_math499_candidate.py
```

The validator checks that notebooks parse as JSON, outputs are cleared, hard-coded credentials are absent, and required portfolio files exist.

## Environment Notes

Some original data-loading cells used Alpha Vantage / pandas-datareader style APIs. The cleaned notebooks use:

```python
MARKET_DATA_TOKEN = os.getenv("MARKET_DATA_TOKEN", "demo")
```

Set a real provider credential locally only if re-running those cells. Do not commit real credentials.

## Portfolio Positioning

This is currently the strongest cleaned ML candidate for Peter's portfolio direction, but it should still be presented honestly as coursework/applied research rather than as a production trading strategy.
