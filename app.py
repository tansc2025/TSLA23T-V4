
import os
import math
import requests
import numpy as np
import pandas as pd
import streamlit as st
import yfinance as yf
try:
    from streamlit_autorefresh import st_autorefresh
except Exception:
    st_autorefresh = None

APP_TITLE = "TSLA23T Trading Rules System"
DEVELOPER = "TSLA23T"

# =========================================================
# CSS: cyber / neon mobile-style UI inspired by user sample
# =========================================================
st.set_page_config(page_title="TSLA23T", page_icon="📈", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;800&family=Noto+Sans+TC:wght@400;600;700&display=swap');

:root {
  --bg: #05080f;
  --panel: rgba(8, 14, 24, 0.92);
  --panel2: rgba(10, 19, 32, 0.95);
  --blue: #2f7da8;
  --cyan: #7ac9ff;
  --gold: #f6c72d;
  --green: #00d77a;
  --red: #ff255b;
  --text: #ccd9e8;
  --muted: #6e91ad;
}

.stApp {
  background: radial-gradient(circle at 50% 12%, rgba(246,199,45,0.14), transparent 28%),
              linear-gradient(180deg, #05070c 0%, #02050a 100%);
  color: var(--text);
}

section[data-testid="stSidebar"] {
  background: #05080f;
  border-right: 1px solid rgba(47,125,168,0.35);
}

.grid-bg {
  position: relative;
  background-color: rgba(4, 8, 14, 0.96);
  border: 1px solid rgba(47,125,168,0.35);
  border-radius: 34px;
  box-shadow: 0 0 40px rgba(246,199,45,0.10), inset 0 0 30px rgba(47,125,168,0.06);
  overflow: hidden;
}
.grid-bg::before {
  content: "";
  position: absolute; inset: 0;
  background-image: linear-gradient(rgba(12, 90, 120, 0.18) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(12, 90, 120, 0.18) 1px, transparent 1px);
  background-size: 80px 80px;
  opacity: 0.55;
  pointer-events: none;
}
.grid-bg > * { position: relative; z-index: 2; }

.cover {
  max-width: 760px;
  margin: 0 auto 28px auto;
  min-height: 900px;
  padding: 90px 56px 55px 56px;
  text-align: center;
}
.logo {
  font-family: 'Orbitron', sans-serif;
  font-size: 74px;
  letter-spacing: 12px;
  font-weight: 800;
  line-height: 1.05;
  background: linear-gradient(90deg, #ffd84f 0%, #fff2ba 46%, #f0b600 100%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  text-shadow: 0 0 26px rgba(246,199,45,.32);
  margin-bottom: 28px;
}
.sublogo {
  font-family: 'Orbitron', sans-serif;
  color: #4b92bd;
  letter-spacing: 14px;
  font-size: 19px;
  margin-bottom: 3px;
}
.version {
  font-family: 'Orbitron', sans-serif;
  color: #73aed2;
  letter-spacing: 7px;
  font-size: 20px;
  margin-bottom: 80px;
}
.chinese-title {
  font-family: 'Noto Sans TC', sans-serif;
  font-size: 34px;
  letter-spacing: 12px;
  color: #9bd6ff;
  margin-bottom: 34px;
}
.bybox {
  font-family: 'Orbitron', sans-serif;
  color: var(--gold);
  border: 1px solid rgba(246,199,45,.60);
  border-radius: 5px;
  letter-spacing: 8px;
  padding: 22px 12px;
  margin: 0 auto 72px auto;
  max-width: 590px;
  box-shadow: 0 0 18px rgba(246,199,45,.12);
  font-size: 20px;
}
.feature-row {display: flex; flex-wrap: wrap; gap: 26px; justify-content: center; margin: 25px auto;}
.pill {
  font-family: 'Noto Sans TC', sans-serif;
  border-radius: 8px;
  padding: 12px 28px;
  font-size: 22px;
  font-weight: 700;
  letter-spacing: 2px;
  background: rgba(5,8,15,0.72);
}
.pill.red {color: var(--red); border: 1px solid rgba(255,37,91,.75); box-shadow: inset 0 0 14px rgba(255,37,91,.10);}
.pill.green {color: var(--green); border: 1px solid rgba(0,215,122,.75); box-shadow: inset 0 0 14px rgba(0,215,122,.10);}
.pill.gold {color: var(--gold); border: 1px solid rgba(246,199,45,.65);}
.enter-btn {
  display: inline-block;
  margin-top: 74px;
  width: 420px;
  max-width: 90%;
  padding: 24px 30px;
  border-radius: 7px;
  background: linear-gradient(90deg, #d49f00, #ffe35a, #d49f00);
  color: #05080f;
  font-family: 'Noto Sans TC', sans-serif;
  font-size: 28px;
  font-weight: 900;
  letter-spacing: 8px;
  box-shadow: 0 0 42px rgba(246,199,45,.30);
}
.footer-tags {
  margin-top: 58px;
  font-family: 'Noto Sans TC', sans-serif;
  color: #275f86;
  letter-spacing: 7px;
  font-size: 20px;
  line-height: 1.8;
}

.card {
  border: 1px solid rgba(47,125,168,.55);
  border-radius: 16px;
  padding: 30px;
  background: rgba(4, 8, 14, 0.93);
  box-shadow: inset 0 0 26px rgba(47,125,168,.08);
  margin-bottom: 26px;
}
.ticker-title {
  font-family: 'Noto Sans TC', sans-serif;
  font-size: 34px;
  color: var(--gold);
  font-weight: 800;
  margin-bottom: 6px;
}
.ticker-badge {
  display: inline-block; background: rgba(246,199,45,.20); color: #ffd84f; padding: 5px 18px; border-radius: 7px;
  font-family: 'Orbitron', sans-serif; letter-spacing: 4px;
}
.price {font-family:'Orbitron'; font-size: 54px; font-weight: 800; color: var(--red); margin: 8px 0 2px 0;}
.price.green { color: var(--green); }
.mini {font-family:'Orbitron'; color: var(--red); font-size: 22px;}
.mini.green {color: var(--green);}
.metric {
  display:inline-block; margin: 8px 10px 8px 0; padding: 10px 16px; border:1px solid rgba(105,146,176,.45); border-radius:7px;
  color:#8aadc8; font-family:'Orbitron'; font-size:17px; background:rgba(7,15,26,.72)
}
.signal {display:inline-block; padding:10px 18px; border-radius:20px; margin:8px 8px 0 0; font-family:'Noto Sans TC'; font-weight:700;}
.signal.green {color:var(--green); border:1px solid rgba(0,215,122,.75); background:rgba(0,215,122,.08);}
.signal.red {color:var(--red); border:1px solid rgba(255,37,91,.75); background:rgba(255,37,91,.08);}
.signal.gold {color:var(--gold); border:1px solid rgba(246,199,45,.75); background:rgba(246,199,45,.08);}
.signal.blue {color:var(--cyan); border:1px solid rgba(122,201,255,.75); background:rgba(122,201,255,.08);}
.warning-line {display:inline-block; padding:12px 20px; border-radius:20px; color:var(--gold); border:1px solid rgba(246,199,45,.55); background:rgba(246,199,45,.05); margin-top:10px; font-family:'Noto Sans TC';}

h1,h2,h3 {color:#d8e7f3; font-family:'Noto Sans TC', sans-serif;}
.stButton>button {background:linear-gradient(90deg,#d49f00,#ffe35a,#d49f00); color:#05080f; border:0; font-weight:900; border-radius:8px; padding:.65rem 1.5rem;}
small {color:var(--muted)}
</style>
""", unsafe_allow_html=True)

# =========================================================
# Technical indicators
# =========================================================
def rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1/period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1/period, adjust=False).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    return 100 - (100 / (1 + rs))


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for ma in [5, 10, 20, 50, 60, 240]:
        df[f"MA{ma}"] = df["Close"].rolling(ma).mean()
    df["RSI14"] = rsi(df["Close"], 14)
    ema12 = df["Close"].ewm(span=12, adjust=False).mean()
    ema26 = df["Close"].ewm(span=26, adjust=False).mean()
    df["MACD"] = ema12 - ema26
    df["MACD_signal"] = df["MACD"].ewm(span=9, adjust=False).mean()
    df["MACD_hist"] = df["MACD"] - df["MACD_signal"]
    mid = df["Close"].rolling(20).mean()
    std = df["Close"].rolling(20).std()
    df["BB_mid"] = mid
    df["BB_upper"] = mid + 2 * std
    df["BB_lower"] = mid - 2 * std
    df["BB_pctB"] = (df["Close"] - df["BB_lower"]) / (df["BB_upper"] - df["BB_lower"])
    df["Volume20"] = df["Volume"].rolling(20).mean()
    return df


def download_data(ticker: str, period: str = "2y", interval: str = "1d") -> pd.DataFrame:
    # yfinance / Yahoo Finance data source. For intraday watch, choose 1m/5m/15m.
    # Note: public quote feeds may be delayed and are intended for personal/research use.
    df = yf.download(ticker, period=period, interval=interval, auto_adjust=False, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [c[0] for c in df.columns]
    df = df.dropna(how="all")
    if df.empty:
        return df
    df.index = pd.to_datetime(df.index)
    return add_indicators(df)


def make_chart_timeframe(df: pd.DataFrame, timeframe: str) -> pd.DataFrame:
    """Prepare chart dataframe for Daily / Weekly / Yearly views.
    Daily: uses original daily candles and SMA5/10/20/50/60/240.
    Weekly: resamples to weekly candles and adds 10W, 30W, 40W MA.
    Yearly: keeps long-term daily candles and adds MA50/MA240 plus peak/bottom helpers.
    """
    if df.empty:
        return df
    if timeframe == "Weekly":
        w = pd.DataFrame({
            "Open": df["Open"].resample("W-FRI").first(),
            "High": df["High"].resample("W-FRI").max(),
            "Low": df["Low"].resample("W-FRI").min(),
            "Close": df["Close"].resample("W-FRI").last(),
            "Volume": df["Volume"].resample("W-FRI").sum(),
        }).dropna()
        w["10W_MA"] = w["Close"].rolling(10).mean()
        w["30W_MA"] = w["Close"].rolling(30).mean()
        w["40W_MA"] = w["Close"].rolling(40).mean()
        # Weekly momentum helpers
        w["Weekly_RSI14"] = rsi(w["Close"], 14)
        ema12 = w["Close"].ewm(span=12, adjust=False).mean()
        ema26 = w["Close"].ewm(span=26, adjust=False).mean()
        w["Weekly_MACD"] = ema12 - ema26
        return w
    if timeframe == "Yearly":
        y = df.copy()
        y["Major_Peak_252D"] = y["High"].rolling(252).max()
        y["Major_Bottom_252D"] = y["Low"].rolling(252).min()
        return y
    return df


def weekly_30ma_status(wdf: pd.DataFrame):
    if wdf.empty or "30W_MA" not in wdf.columns or len(wdf.dropna(subset=["30W_MA"])) < 2:
        return None
    r = wdf.iloc[-1]
    prev = wdf.dropna(subset=["30W_MA"]).iloc[-2]
    if pd.isna(r["30W_MA"]):
        return None
    slope_up = r["30W_MA"] > prev["30W_MA"]
    if r["Close"] > r["30W_MA"] and slope_up:
        return ("Weekly above rising 30W MA", "green", f"Close {r['Close']:.2f} > 30W MA {r['30W_MA']:.2f}")
    if r["Close"] < r["30W_MA"] and not slope_up:
        return ("Weekly below falling 30W MA", "red", f"Close {r['Close']:.2f} < 30W MA {r['30W_MA']:.2f}")
    return ("Weekly 30W MA neutral", "gold", f"Close {r['Close']:.2f}; 30W MA {r['30W_MA']:.2f}")

# =========================================================
# Signal rules
# =========================================================
def mark_swings(df: pd.DataFrame, left_right: int = 3) -> pd.DataFrame:
    df = df.copy()
    n = left_right
    df["SwingHigh"] = False
    df["SwingLow"] = False
    highs = df["High"].values
    lows = df["Low"].values
    for i in range(n, len(df)-n):
        if highs[i] == max(highs[i-n:i+n+1]):
            df.iloc[i, df.columns.get_loc("SwingHigh")] = True
        if lows[i] == min(lows[i-n:i+n+1]):
            df.iloc[i, df.columns.get_loc("SwingLow")] = True
    return df


def latest_bb_divergence(df: pd.DataFrame):
    df = mark_swings(df)
    highs = df[df["SwingHigh"] & df["BB_pctB"].notna()].tail(2)
    lows = df[df["SwingLow"] & df["BB_pctB"].notna()].tail(2)
    signals = []
    if len(lows) == 2:
        prev, cur = lows.iloc[0], lows.iloc[1]
        if cur["Low"] < prev["Low"] and cur["BB_pctB"] > prev["BB_pctB"]:
            signals.append(("BB反彈", "green", f"Current bottom lower, but BB %B higher: {prev['BB_pctB']:.2f} → {cur['BB_pctB']:.2f}", 18))
    if len(highs) == 2:
        prev, cur = highs.iloc[0], highs.iloc[1]
        if cur["High"] > prev["High"] and cur["BB_pctB"] < prev["BB_pctB"]:
            signals.append(("BB反跌", "red", f"Current peak higher, but BB %B lower: {prev['BB_pctB']:.2f} → {cur['BB_pctB']:.2f}", 18))
    return signals


def latest_gap_alert(df: pd.DataFrame, gap_pct_threshold: float = 1.0, volume_mult_threshold: float = 1.5):
    if len(df) < 2:
        return []
    today = df.iloc[-1]
    prev = df.iloc[-2]
    signals = []
    gap_pct = (today["Open"] - prev["Close"]) / prev["Close"] * 100
    vol_mult = today["Volume"] / today["Volume20"] if not pd.isna(today.get("Volume20", np.nan)) and today["Volume20"] else np.nan
    if today["Open"] > prev["High"] and gap_pct >= gap_pct_threshold:
        name = "GAP UP 高開突破" if pd.isna(vol_mult) or vol_mult < volume_mult_threshold else "GAP UP 高量突破"
        signals.append((name, "green", f"Open {today['Open']:.2f} > previous high {prev['High']:.2f}; gap {gap_pct:.2f}%" + (f"; volume {vol_mult:.2f}x" if not pd.isna(vol_mult) else ""), 25 if not pd.isna(vol_mult) and vol_mult >= volume_mult_threshold else 15))
    if today["Open"] < prev["Low"] and gap_pct <= -gap_pct_threshold:
        name = "GAP DOWN 低開跌破" if pd.isna(vol_mult) or vol_mult < volume_mult_threshold else "GAP DOWN 高量跌破"
        signals.append((name, "red", f"Open {today['Open']:.2f} < previous low {prev['Low']:.2f}; gap {gap_pct:.2f}%" + (f"; volume {vol_mult:.2f}x" if not pd.isna(vol_mult) else ""), 25 if not pd.isna(vol_mult) and vol_mult >= volume_mult_threshold else 15))
    return signals


def ma_cluster_alert(df: pd.DataFrame):
    if len(df) < 25:
        return []
    r = df.iloc[-1]
    if any(pd.isna([r["MA5"], r["MA10"], r["MA20"]])):
        return []
    width = (max(r["MA5"], r["MA10"], r["MA20"]) - min(r["MA5"], r["MA10"], r["MA20"])) / r["Close"] * 100
    if width <= 2.0 and r["MA5"] > r["MA10"] > r["MA20"] and r["Close"] > r["MA5"]:
        return [("老王 5/10/20 糾結向上", "green", f"MA cluster width {width:.2f}%", 12)]
    if width <= 2.0 and r["MA5"] < r["MA10"] < r["MA20"] and r["Close"] < r["MA5"]:
        return [("老王 5/10/20 糾結向下", "red", f"MA cluster width {width:.2f}%", 12)]
    return []


def core_alerts(df: pd.DataFrame):
    sig = []
    r = df.iloc[-1]
    if not pd.isna(r.get("MACD", np.nan)):
        sig.append(("MACD零軸以上" if r["MACD"] > 0 else "MACD零軸以下", "green" if r["MACD"] > 0 else "red", f"MACD {r['MACD']:.2f}", 5))
    if not pd.isna(r.get("RSI14", np.nan)):
        if r["RSI14"] >= 80:
            sig.append(("RSI鈍化 (>80)", "gold", "強趨勢，勿逆操作", 8))
        elif r["RSI14"] <= 20:
            sig.append(("RSI低檔 (<20)", "gold", "小心反彈，勿追空", 8))
    return sig


def relative_strength_alert(stock_df, bench_df, days=20):
    if bench_df is None or bench_df.empty or len(stock_df) < days+1 or len(bench_df) < days+1:
        return []
    s_ret = stock_df["Close"].iloc[-1] / stock_df["Close"].iloc[-days-1] - 1
    b_ret = bench_df["Close"].iloc[-1] / bench_df["Close"].iloc[-days-1] - 1
    diff = (s_ret - b_ret) * 100
    if diff > 3:
        return [("強于大盤", "green", f"20D vs benchmark: +{diff:.2f} pp", 8)]
    if diff < -3:
        return [("弱于大盤", "red", f"20D vs benchmark: {diff:.2f} pp", 8)]
    return []


def build_signals(ticker, df, bench_df, settings):
    signals = []
    signals += latest_gap_alert(df, settings["gap_pct"], settings["volume_mult"])
    signals += latest_bb_divergence(df)
    signals += ma_cluster_alert(df)
    signals += core_alerts(df)
    signals += relative_strength_alert(df, bench_df, settings["rs_days"])
    rows = []
    for name, colour, details, score in signals:
        direction = "買入觀察" if colour == "green" else "賣出/做空觀察" if colour == "red" else "注意"
        rows.append({"Date": df.index[-1].date().isoformat(), "Ticker": ticker, "Signal": name, "Direction": direction, "Details": details, "Score": score, "Colour": colour})
    return rows

# =========================================================
# Optional Telegram helper
# =========================================================
def send_telegram(message: str):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        return False, "Telegram not configured."
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    try:
        r = requests.post(url, json={"chat_id": chat_id, "text": message}, timeout=10)
        return r.ok, r.text
    except Exception as e:
        return False, str(e)

# =========================================================
# Cover Page
# =========================================================
mode = st.sidebar.radio("Page", ["封面 Cover", "交易系統 Scanner"], index=0)
chart_timeframe = st.sidebar.selectbox("Chart timeframe", ["Daily", "Weekly", "Yearly"], index=0, help="Default is Daily. Weekly includes 10W, 30W, 40W MA. Yearly shows long-term MA50/MA240 and major peak/bottom.")

with st.sidebar:
    st.markdown("---")
    st.header("Scanner Settings")
    tickers_raw = st.text_area("Counters", value="TSLA, RKLB, NVDA, PLTR")
    benchmark = st.selectbox("Benchmark", ["QQQ", "SPY", "DIA", "IWM"], index=0)
    interval = st.selectbox("Price update interval", ["1d", "15m", "5m", "1m"], index=0, help="1d is best for your MA60/MA240 rules. 1m/5m is for near-live intraday monitoring.")
    period_options = ["5d", "1mo", "6mo", "1y", "2y", "5y"] if interval != "1d" else ["6mo", "1y", "2y", "5y"]
    period = st.selectbox("Data period", period_options, index=min(2, len(period_options)-1))
    auto_refresh = st.checkbox("Auto-refresh live quotes", value=False)
    refresh_seconds = st.number_input("Refresh every N seconds", min_value=30, max_value=3600, value=60, step=30)
    gap_pct = st.number_input("Gap threshold (%)", min_value=0.1, max_value=20.0, value=1.0, step=0.1)
    volume_mult = st.number_input("High volume threshold", min_value=1.0, max_value=10.0, value=1.5, step=0.1)
    send_tg = st.checkbox("Send Telegram alert", value=False)

settings = {"gap_pct": gap_pct, "volume_mult": volume_mult, "rs_days": 20}
if 'auto_refresh' in globals() and auto_refresh and st_autorefresh is not None:
    st_autorefresh(interval=int(refresh_seconds) * 1000, key="tsla23t_live_refresh")
elif 'auto_refresh' in globals() and auto_refresh and st_autorefresh is None:
    st.sidebar.warning("Install streamlit-autorefresh to enable automatic refresh.")

if mode == "封面 Cover":
    st.markdown(f"""
    <div class="grid-bg cover">
      <div class="logo">TSLA23T</div>
      <div class="sublogo">TRADING RULE SYSTEM</div>
      <div class="version">V4.0</div>
      <div class="chinese-title">量化交易規則篩選系統</div>
      <div class="bybox">Design by Author<br>{DEVELOPER}</div>
      <div class="feature-row">
        <span class="pill red">做空規則 x13</span>
        <span class="pill green">做多規則 x13</span>
        <span class="pill green">老王指標</span>
      </div>
      <div class="feature-row">
        <span class="pill red">RSI背離</span>
        <span class="pill green">MACD訊號</span>
        <span class="pill red">回測分析</span>
      </div>
      <div class="feature-row">
        <span class="pill gold">GAP UP</span>
        <span class="pill gold">GAP DOWN</span>
        <span class="pill green">BB反彈</span>
        <span class="pill red">BB反跌</span>
      </div>
      <div class="enter-btn">▶ 進入系統</div>
      <div class="footer-tags">均線・RSI・MACD・布林通道・老王法則・飄旗形態・GAP</div>
    </div>
    """, unsafe_allow_html=True)
    st.info("Use the sidebar to switch to **交易系統 Scanner**. Live quote updating is powered by yfinance/Yahoo Finance polling. For domain hosting, deploy to Streamlit Community Cloud or a VPS and point your domain/subdomain to it.")

else:
    st.markdown("<h1 style='font-family:Orbitron;color:#f6c72d;letter-spacing:5px;'>TSLA23T V4 — 持有觀望 / 交易訊號</h1>", unsafe_allow_html=True)
    st.caption("Cyber-style dashboard developed by TSLA23T. V4 adds Daily / Weekly / Yearly chart views with Daily as default and 30-week MA for weekly analysis. Signals are educational technical alerts only, not financial advice.")

    tickers = [t.strip().upper() for t in tickers_raw.replace("\n", ",").split(",") if t.strip()]
    if st.button("Run Scanner", type="primary"):
        bench_df = download_data(benchmark, period=period, interval=interval)
        all_rows = []
        chart_data = {}
        for ticker in tickers:
            with st.spinner(f"Scanning {ticker}..."):
                df = download_data(ticker, period=period, interval=interval)
                if df.empty:
                    st.error(f"No data found for {ticker}")
                    continue
                chart_data[ticker] = df
                all_rows.extend(build_signals(ticker, df, bench_df, settings))

        if all_rows:
            alerts_df = pd.DataFrame(all_rows)
            for ticker in tickers:
                if ticker not in chart_data:
                    continue
                df = chart_data[ticker]
                r = df.iloc[-1]
                day_chg = (r["Close"] - df.iloc[-2]["Close"]) / df.iloc[-2]["Close"] * 100 if len(df) > 1 else 0
                rows = alerts_df[alerts_df["Ticker"] == ticker] if not alerts_df.empty else pd.DataFrame()
                total_score = int(rows["Score"].sum()) if not rows.empty else 0
                price_colour = "green" if day_chg >= 0 else "red"
                st.markdown(f"""
                <div class="card">
                  <div class="ticker-title"><span class="ticker-badge">{ticker}</span> — 持有觀望</div>
                  <div class="price {price_colour}">${r['Close']:.2f}</div>
                  <div class="mini {price_colour}">{'▲' if day_chg >= 0 else '▼'} {day_chg:.2f}% &nbsp;&nbsp; Score: {total_score}</div>
                  <div style="margin-top:22px;">
                    <span class="metric">RSI: {r.get('RSI14', np.nan):.1f}</span>
                    <span class="metric">MACD: {r.get('MACD', np.nan):.2f}</span>
                    <span class="metric">MA5: {r.get('MA5', np.nan):.2f}</span>
                    <span class="metric">MA20: {r.get('MA20', np.nan):.2f}</span>
                    <span class="metric">MA50: {r.get('MA50', np.nan):.2f}</span>
                  </div>
                """, unsafe_allow_html=True)
                if rows.empty:
                    st.markdown("<span class='signal blue'>暫無主要訊號</span>", unsafe_allow_html=True)
                else:
                    for _, a in rows.iterrows():
                        st.markdown(f"<span class='signal {a['Colour']}'>{a['Signal']}</span>", unsafe_allow_html=True)
                    important = rows[rows["Colour"].isin(["gold", "red"])]
                    if not important.empty:
                        st.markdown(f"<br><span class='warning-line'>⚠ {important.iloc[0]['Details']}</span>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

                st.markdown(f"<div class='card'><h3>K線圖 — <span class='ticker-badge'>{ticker}</span> {chart_timeframe} Chart</h3>", unsafe_allow_html=True)
                cdf = make_chart_timeframe(df, chart_timeframe)
                if chart_timeframe == "Weekly":
                    plot_df = cdf[["Close", "10W_MA", "30W_MA", "40W_MA"]].tail(120)
                    status = weekly_30ma_status(cdf)
                    if status:
                        s_name, s_colour, s_detail = status
                        st.markdown(f"<span class='signal {s_colour}'>{s_name}</span><br><small>{s_detail}</small>", unsafe_allow_html=True)
                elif chart_timeframe == "Yearly":
                    plot_df = cdf[["Close", "MA50", "MA240", "Major_Peak_252D", "Major_Bottom_252D"]].tail(756)
                    st.markdown("<span class='signal blue'>Long-term view: MA50 / MA240 / 252D peak-bottom</span>", unsafe_allow_html=True)
                else:
                    plot_df = cdf[["Close", "MA5", "MA10", "MA20", "MA50", "MA60", "MA240"]].tail(180)
                    st.markdown("<span class='signal blue'>Default Daily chart: MA5 / MA10 / MA20 / MA50 / MA60 / MA240</span>", unsafe_allow_html=True)
                st.line_chart(plot_df)
                st.markdown("</div>", unsafe_allow_html=True)

            st.subheader("Detailed Alert Table")
            st.dataframe(alerts_df.drop(columns=["Colour"]), use_container_width=True)
            csv = alerts_df.drop(columns=["Colour"]).to_csv(index=False).encode("utf-8-sig")
            st.download_button("Download CSV", csv, "TSLA23T_alerts.csv", "text/csv")
            if send_tg:
                msg = "TSLA23T alerts\n" + "\n".join([f"{r.Ticker}: {r.Signal} ({r.Direction})" for r in alerts_df.itertuples()])
                ok, response = send_telegram(msg[:3900])
                st.write("Telegram:", "Sent" if ok else response)
        else:
            st.info("No alerts triggered for the selected counters.")
    else:
        st.markdown("<div class='card'>Enter your counters in the sidebar, choose Chart timeframe (Daily default / Weekly / Yearly), then press <b>Run Scanner</b>.</div>", unsafe_allow_html=True)
