import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.markdown("---")

st.set_page_config(page_title="S&P 500 Market Trends", layout="wide")

st.title("📈 S&P 500 Market Trends Dashboard")

df = pd.read_csv("sp500.csv")
df['date'] = pd.to_datetime(df['date'])

st.subheader("Dataset Preview")
st.dataframe(df.head(), use_container_width=True)

symbol = st.selectbox("Select Stock Symbol", df['symbol'].unique())

filtered_df = df[df['symbol'] == symbol]

st.subheader(f"Closing Price Trend for {symbol}")

plt.figure(figsize=(10, 4))
plt.plot(filtered_df['date'], filtered_df['close'])
plt.xlabel("Date")
plt.ylabel("Closing Price")
st.pyplot(plt)