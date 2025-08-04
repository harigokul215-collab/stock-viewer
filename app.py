import streamlit as st
import yfinance as yf

st.title("Simple Stock Market Viewer")

# User input for ticker symbol
ticker = st.text_input("Enter Stock Ticker (e.g. AAPL, MSFT):", "AAPL")

# Download stock data
if ticker:
    stock_data = yf.download(ticker, period="1mo")
    st.write(f"Showing data for: {ticker}")
    st.dataframe(stock_data)
    st.line_chart(stock_data['Close'])
else:
    st.write("Please enter a valid ticker symbol.")
