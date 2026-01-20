import yfinance as yf

def fetch_stock_data(symbol, period="1y", interval="1d"):
    try:
        ticker = yf.Ticker(symbol)
        data = ticker.history(period=period, interval=interval)
        if data.empty:
            return None
        return data
    except Exception:
        return None

def get_current_price(symbol):
    try:
        ticker = yf.Ticker(symbol)
        history = ticker.history(period="1d")
        if not history.empty:
            return float(history['Close'].iloc[-1])
        return None
    except Exception:
        return None

def get_company_info(symbol):
    try:
        ticker = yf.Ticker(symbol)
        return ticker.info
    except Exception:
        return {}

def get_top_symbols():
    # A curated list of top market movers / popular stocks
    # Fetching real S&P 100/500 list dynamically can be slow and error-prone without API key
    return [
        "AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "TSLA", "META", "BRK-B", "TSM", "UNH",
        "JNJ", "JPM", "XOM", "V", "PG", "MA", "HD", "CVX", "ABBV", "PEP",
        "KO", "LLY", "MRK", "AVGO", "COST", "TMO", "MCD", "CSCO", "ACN", "ABT"
    ]
