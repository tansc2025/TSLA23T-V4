
# TSLA23T Trading Rules System V4.0

Developed by: **TSLA23T**

V4 adds **Daily / Weekly / Yearly chart views**. The default chart is **Daily**.

## V4 New Features

### 1. Daily Chart — Default
Daily is the default chart mode when the app opens.

Displayed moving averages:

```text
MA5
MA10
MA20
MA50
MA60
MA240
```

This supports your 老王 5/10/20 rules, O'Neil 50MA rules, seasonal 60MA rules, and yearly 240MA rules.

### 2. Weekly Chart
Weekly mode resamples daily data into weekly candles.

Displayed weekly moving averages:

```text
10W MA
30W MA
40W MA
```

The **30-week MA** is included as requested.

Weekly status labels:

```text
Weekly above rising 30W MA
Weekly below falling 30W MA
Weekly 30W MA neutral
```

### 3. Yearly / Long-Term Chart
Yearly view shows a longer-term daily chart with:

```text
MA50
MA240
252D Major Peak
252D Major Bottom
```

This helps with previous peak / bottom comparison for BB反彈 and BB反跌 thinking.

## Existing Rule Engine

- Gap-up alert: today open > previous high
- Gap-down alert: today open < previous low
- High-volume gap classification
- BB反彈: price lower low, BB %B higher low
- BB反跌: price higher high, BB %B lower high
- 老王 5/10/20 MA cluster
- MACD zero-line signal
- RSI extreme warning
- Relative strength vs benchmark

## Install

```bash
pip install -r requirements.txt
streamlit run app.py
```

## How to use

1. Open the app.
2. Select **交易系統 Scanner** in the sidebar.
3. Choose **Chart timeframe**:
   - Daily — default
   - Weekly — includes 30W MA
   - Yearly — long-term view
4. Enter counters such as:

```text
TSLA, RKLB, NVDA, PLTR
```

5. Press **Run Scanner**.

## Disclaimer

This app is for educational technical-alert scanning only. It is not financial advice and does not place trades.
