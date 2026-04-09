import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="AI Investor", layout="centered")

st.title("📊 AI Portfolio Manager")

TICKERS = ["AAPL", "MSFT", "NVDA", "TSLA", "LVMH.PA"]

def get_data(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info
    
    return {
        "ticker": ticker,
        "roe": info.get("returnOnEquity", 0) or 0,
        "growth": info.get("revenueGrowth", 0) or 0,
        "debt": info.get("debtToEquity", 0) or 0,
        "price": info.get("currentPrice", 0) or 0
    }

def score(data):
    s = 0
    s += min(data["roe"] * 10, 2)
    s += min(data["growth"] * 10, 2)
    if data["debt"] < 100:
        s += 1
    return round(s, 2)

data = []

for t in TICKERS:
    d = get_data(t)
    d["score"] = score(d)
    data.append(d)

df = pd.DataFrame(data).sort_values(by="score", ascending=False)

st.subheader("🏆 Top Actions")
st.dataframe(df)

st.subheader("💰 Allocation recommandée")

total_score = df["score"].sum()

alloc = []
for _, row in df.iterrows():
    weight = (row["score"] / total_score) * 100
    alloc.append({
        "Ticker": row["ticker"],
        "Allocation %": round(weight, 2)
    })

alloc_df = pd.DataFrame(alloc)
st.dataframe(alloc_df)

st.subheader("📈 Graphique")

ticker = st.selectbox("Choisir une action", TICKERS)
hist = yf.download(ticker, period="1y")

st.line_chart(hist["Close"])