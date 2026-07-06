
# TSLA23T Domain and Live Price API Guide

## 1. Live share-price update included

The app uses `yfinance`, which fetches data from Yahoo Finance. In V3, the sidebar includes:

- `1d` daily candles for your main trading rules such as MA60 and MA240.
- `15m`, `5m`, and `1m` intraday intervals for near-live monitoring.
- Auto-refresh option to poll prices every selected number of seconds.

Important: public data feeds may be delayed and are not guaranteed exchange-grade real-time data. For professional real-time alerts, replace the data provider with a paid market-data API such as Polygon, Alpaca, Twelve Data, Finnhub, or your broker's API.

## 2. Domain not included automatically

A domain name cannot be generated inside the code package. You need to purchase or use a domain, for example:

- `tsla23t.com`
- `tsla23t.app`
- `scanner.tsla23t.com`
- `trade.tsla23t.com`

## 3. Easiest deployment option: Streamlit Community Cloud

1. Create a GitHub repository.
2. Upload `app.py`, `requirements.txt`, `README.md`, and `rules_config.json`.
3. Go to Streamlit Community Cloud.
4. Create a new app and select your GitHub repository.
5. Set the main file as `app.py`.
6. Deploy.

You will receive a URL similar to:

```text
https://your-app-name.streamlit.app
```

## 4. Custom domain option

If you want a real custom domain such as `scanner.tsla23t.com`, use one of these approaches:

### Option A: Use GitHub Pages iframe wrapper

Create a simple `index.html` that embeds the Streamlit app URL. Then point your domain to GitHub Pages.

### Option B: Use your own VPS

Run Streamlit on a VPS and use NGINX or Apache as a reverse proxy with HTTPS.

Typical structure:

```text
User browser → https://scanner.tsla23t.com → NGINX/Apache → Streamlit localhost:8501
```

## 5. API upgrade placeholders

The current app uses yfinance because it is simple and low-cost for a starter version. For production, create a `.streamlit/secrets.toml` file and add your paid API key, for example:

```toml
POLYGON_API_KEY = "your_key_here"
ALPACA_API_KEY = "your_key_here"
ALPACA_SECRET_KEY = "your_secret_here"
```

Then update `download_data()` in `app.py` to use your chosen provider.

## 6. Recommended setup for you

For your current stage:

```text
Starter / classroom / personal testing: yfinance + Streamlit Cloud
More serious live alerts: Polygon or Alpaca API + VPS/custom domain
Production paid app: proper database + paid API + authentication + custom domain
```

## Safety and compliance

This app is for educational technical alert scanning only. It is not financial advice and does not place trades.


## V4 chart update

V4 includes three chart modes:

```text
Daily   = default chart, MA5/10/20/50/60/240
Weekly  = 10W MA / 30W MA / 40W MA
Yearly  = MA50 / MA240 / 252D major peak-bottom
```

The chart mode selector is in the sidebar.
