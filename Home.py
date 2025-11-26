import streamlit as st

st.set_page_config(
    page_title="Stock Watcher",
    page_icon="📈",
    layout="wide"
)

st.title("Welcome to Stock Watcher 🕵️‍♂️")

st.markdown("""
This app demonstrates the power of Streamlit!
- **Real-time Data:** Fetches stock prices using `yfinance`.
- **Performance:** Uses Caching to load data instantly.
- **Interactivity:** Save your favorite stocks to a Watchlist.

👈 **Navigate to the Dashboard in the sidebar to get started.**
""")

# Initialize the global watchlist if it doesn't exist
if "watchlist" not in st.session_state:
    st.session_state.watchlist = []

st.info(f"Current Watchlist: {st.session_state.watchlist}")