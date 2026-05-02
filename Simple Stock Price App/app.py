import streamlit as st
import yfinance as yf

st.write("""
# Stock Price App
""")

ticker = st.text_input('Enter Stock Ticker (e.g. GOOGL, AAPL, TSLA): ', '')

if st.button("Show Chart") and ticker:
       try:
              data = yf.Ticker(ticker).history(period='max')

              if data.empty:
                     st.error('Invalid Ticker or no Data Available')

              else:
                     st.subheader('Closing Price')
                     st.line_chart(data['Close'])

                     st.subheader('Volume')
                     st.line_chart(data['Volume'])
              
       except Exception as e:
              st.error(f'Error {e}')




