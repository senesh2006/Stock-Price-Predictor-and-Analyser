import data_fetcher
import indicators
import portfolio
import alerts
import os
import sys

def verify():
    print("Verifying core modules...")
    
    # 1. Fetch Data
    print("1. Testing Data Fetcher...")
    try:
        price = data_fetcher.get_current_price("AAPL")
        if price and isinstance(price, float):
            print(f"   PASS: Price fetched for AAPL: {price}")
        else:
            print("   FAIL: Could not fetch price.")
            
        data = data_fetcher.fetch_stock_data("AAPL", period="1mo")
        if data is not None and not data.empty:
            print(f"   PASS: History fetched. Rows: {len(data)}")
        else:
            print("   FAIL: Could not fetch history.")
    except Exception as e:
        print(f"   FAIL: Exception: {e}")

    # 2. Indicators
    print("2. Testing Indicators...")
    try:
        if data is not None:
            sma = indicators.calculate_sma(data)
            print(f"   PASS: SMA calculated. Last value: {sma.iloc[-1]}")
        else:
            print("   SKIP: No data for indicators.")
    except Exception as e:
        print(f"   FAIL: Exception: {e}")

    # 3. Portfolio
    print("3. Testing Portfolio...")
    try:
        portfolio.add_stock("TEST", 10, 100.0)
        p = portfolio.load_portfolio()
        if "TEST" in p and p["TEST"]["quantity"] == 10:
            print("   PASS: Portfolio add/load working.")
        else:
            print("   FAIL: Portfolio mismatch.")
            
        portfolio.remove_stock("TEST")
        p = portfolio.load_portfolio()
        if "TEST" not in p:
            print("   PASS: Portfolio remove working.")
        else:
            print("   FAIL: Portfolio remove failed.")
    except Exception as e:
        print(f"   FAIL: Exception: {e}")

    # 4. Alerts
    print("4. Testing Alerts...")
    try:
        alerts.add_alert("AAPL", 5000, "above") # Unlikely to be true
        my_alerts = alerts.load_alerts()
        if any(a['symbol'] == 'AAPL' and a['target_price'] == 5000 for a in my_alerts):
            print("   PASS: Alert added.")
        else:
            print("   FAIL: Alert add failed.")
    except Exception as e:
        print(f"   FAIL: Exception: {e}")
        
    print("Verification complete.")

if __name__ == "__main__":
    verify()
