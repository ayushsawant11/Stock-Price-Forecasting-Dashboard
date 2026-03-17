import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from statsmodels.tsa.arima.model import ARIMA

# Page config
st.set_page_config(page_title="Stock Forecast App", layout="wide")

# Title
st.title("Stock Price Forecasting Dashboard")

# Sidebar
st.sidebar.header("Settings")

# Stock dictionary (Name → Symbol)
stock_dict = {
    "DLF": "DLF.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "Reliance": "RELIANCE.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "SBI": "SBIN.NS",
    "ITC": "ITC.NS",
    "L&T": "LT.NS",
    "Wipro": "WIPRO.NS",
    "Axis Bank": "AXISBANK.NS",
    "Maruti": "MARUTI.NS",
    "HUL": "HINDUNILVR.NS"
}

# 🔍 Search + Dropdown logic
search_stock = st.sidebar.text_input("Search Stock (e.g., SBIN.NS)")

if search_stock:
    stock_name = search_stock.upper()
    if not stock_name.endswith(".NS"):
        stock_name = stock_name + ".NS"
else:
    selected_company = st.sidebar.selectbox("Select Stock", list(stock_dict.keys()))
    stock_name = stock_dict[selected_company]

# Forecast days
forecast_days = st.sidebar.slider("Forecast Days", 7, 60, 30)

st.write(f"Showing analysis for: {stock_name}")

# Load data
@st.cache_data
def load_data(stock):
    return yf.download(stock, period="1y")

with st.spinner("Fetching stock data..."):
    df = load_data(stock_name)

# Error handling
if df.empty:
    st.error("Failed to fetch data. Check stock symbol.")
    st.stop()

# Handle columns safely
if 'Close' in df.columns:
    df['CLOSE'] = df['Close']
elif 'Adj Close' in df.columns:
    df['CLOSE'] = df['Adj Close']
else:
    st.error("No valid price data found.")
    st.stop()

# Clean data
df['CLOSE'] = pd.to_numeric(df['CLOSE'], errors='coerce')
df = df.dropna()

if df.empty:
    st.error("No usable data after cleaning.")
    st.stop()

# Layout
col1, col2 = st.columns(2)

# 📊 Historical Chart
with col1:
    st.subheader("Historical Price")
    st.line_chart(df['CLOSE'])

# 📉 ARIMA Model
model = ARIMA(df['CLOSE'], order=(1, 1, 1))
fitted_model = model.fit()

# Forecast
forecast_result = fitted_model.get_forecast(steps=forecast_days)
forecast = forecast_result.predicted_mean
conf_int = forecast_result.conf_int()

# Future dates
last_date = df.index[-1]
forecast_index = pd.date_range(
    start=last_date + pd.Timedelta(days=1),
    periods=forecast_days,
    freq='B'
)

forecast.index = forecast_index
conf_int.index = forecast_index

# 📈 Forecast Chart
with col2:
    st.subheader("Forecast")

    fig, ax = plt.subplots(figsize=(6, 4))

    ax.plot(df.index[-100:], df['CLOSE'].iloc[-100:], label='Historical')
    ax.plot(forecast.index, forecast, label='Forecast', linestyle='dashed')

    ax.fill_between(
        forecast.index,
        conf_int.iloc[:, 0],
        conf_int.iloc[:, 1],
        alpha=0.3
    )

    ax.legend()
    ax.grid(True)

    st.pyplot(fig)

# 📊 Metrics
st.subheader("Key Insights")

last_price = df['CLOSE'].iloc[-1].item()
forecast_price = forecast.iloc[-1].item()
change = forecast_price - last_price
percent_change = (change / last_price) * 100

col3, col4, col5 = st.columns(3)

with col3:
    st.metric("Last Price", f"{last_price:.2f}")

with col4:
    st.metric("Forecast Price", f"{forecast_price:.2f}")

with col5:
    st.metric(
        "Expected Change",
        f"{change:.2f}",
        delta=f"{percent_change:.2f}%"
    )