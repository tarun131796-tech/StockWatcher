import streamlit as st
import yfinance as yf
import pandas as pd

st.title("Stock Dashboard 📊")

# --- 1. SIDEBAR: WATCHLIST ---
st.sidebar.header("Your Watchlist")

# Display items in the watchlist
if "watchlist" in st.session_state:
    for stock in st.session_state.watchlist:
        st.sidebar.write(f"• {stock}")
else:
    st.sidebar.write("No stocks saved yet.")

st.sidebar.divider()

# --- 2. CACHING FUNCTION (Performance) ---
@st.cache_data
def load_data(ticker):
    # Downloads data for the current year
    data = yf.download(ticker, start="2024-01-01", end="2024-12-31")
    return data

# --- 3. MAIN INPUT ---
ticker = st.text_input("Enter Stock Ticker (e.g., AAPL, GOOGL, MSFT)", value="AAPL").upper()

if st.button("Analyze Stock"):
    if ticker:
        try:
            # Load data using the cached function
            with st.spinner('Fetching data...'):
                df = load_data(ticker)

            # Check if data is empty (invalid ticker)
            if df.empty:
                st.error("No data found. Please check the ticker symbol.")
            else:
                # --- 4. LAYOUT: METRICS ---
                st.subheader(f"Analysis for {ticker}")
                
                # Get the latest Close price and Max/Min
                latest_price = df['Close'].iloc[-1]
                highest_price = df['High'].max()
                lowest_price = df['Low'].min()

                col1, col2, col3 = st.columns(3)
                
                # We use float() to handle the value cleanly
                with col1:
                    st.metric("Latest Close", f"${float(latest_price):.2f}")
                with col2:
                    st.metric("Year High", f"${float(highest_price):.2f}")
                with col3:
                    st.metric("Year Low", f"${float(lowest_price):.2f}")

                # --- 5. VISUALIZATION ---
                st.divider()
                st.subheader("Price History")
                st.line_chart(df['Close'])

                # --- 6. STATE MANAGEMENT: ADD TO WATCHLIST ---
                st.divider()
                if st.button(f"Add {ticker} to Watchlist"):
                    if ticker not in st.session_state.watchlist:
                        st.session_state.watchlist.append(ticker)
                        st.success(f"Added {ticker} to sidebar!")
                        st.rerun() # Force sidebar to update immediately
                    else:
                        st.warning(f"{ticker} is already in your watchlist.")
        
        except Exception as e:
            st.error(f"An error occurred: {e}")