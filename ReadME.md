# Stock Price Forecasting Dashboard

A web-based application that analyzes and forecasts stock prices using time series modeling. The app allows users to select or search for stocks and generates short-term forecasts using the ARIMA model.

---

## Overview

This project demonstrates the application of time series forecasting techniques on real-world stock data. It integrates live market data, performs preprocessing, and visualizes both historical trends and future predictions through an interactive dashboard.

---

## Features

- Real-time stock data fetching using Yahoo Finance  
- Search or select stocks dynamically  
- Time series visualization of historical prices  
- ARIMA-based forecasting  
- Confidence interval visualization  
- Key insights including price trends and expected change  
- Interactive Streamlit dashboard  

---

## Tech Stack

- Python  
- Streamlit  
- Pandas  
- NumPy  
- Matplotlib  
- Statsmodels  
- yfinance  

---

## Project Structure

```
stock-forecast-app/
│
├── app.py # Main Streamlit application
├── requirements.txt # Project dependencies
├── README.md # Project documentation
└── .gitignore # Ignored files (optional)
```

---

## How It Works

1. User selects a stock from the dropdown or enters a stock symbol  
2. The app fetches historical data using yfinance  
3. Data is cleaned and missing values are handled  
4. Time series is modeled using ARIMA (1,1,1)  
5. Forecast is generated for a selected number of days  
6. Results are displayed with confidence intervals and key metrics  

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ayushsawant11/Stock-Price-Forecasting-Dashboard.git
cd stock-forecast-app
```
### 2. Create Vertual Environmentpython 
python -m venv venv
venv\Scripts\activate   # For Windows

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Run the App
streamlit run app.py

---

## Usage

- Select a stock from the sidebar dropdown  
- Or search for a custom stock (e.g., SBIN or SBIN.NS)  
- Adjust forecast duration using the slider  
- View:
  - Historical price trends  
  - Forecasted prices  
  - Confidence intervals  
  - Key insights (price and percentage change)  

---

## Live Demo
https://stock-price-forecasting-dashboard-ayush.streamlit.app/


## Example Stock Symbols

| Company        | Symbol       |
|---------------|-------------|
| DLF           | DLF.NS       |
| TCS           | TCS.NS       |
| Infosys       | INFY.NS      |
| Reliance      | RELIANCE.NS  |
| SBI           | SBIN.NS      |
| HDFC Bank     | HDFCBANK.NS  |

---

## Limitations

- ARIMA assumes linear relationships and may not capture complex market patterns  
- Predictions are based only on historical price data  
- External factors such as news, events, and macroeconomics are not included  
- Short-term forecasting is more reliable than long-term  

---

## Future Improvements

- Integration of LSTM and deep learning models  
- Addition of technical indicators (RSI, MACD)  
- Multi-stock comparison feature  
- Candlestick chart visualization using Plotly  
- Improved UI/UX and performance optimization  
- Real-time live price updates  

---

## Author

Ayush Sawant  
Artificial Intelligence and Data Science Student  

---

## Disclaimer

This project is intended for educational purposes only. Stock price predictions are inherently uncertain and should not be used for financial or investment decisions.

