import numpy as np
import pandas as pd

def predict_next_days(data, days=30):
    """
    Predicts future prices using Linear Regression on the closing prices.
    Returns a DataFrame with the predicted dates and prices.
    """
    if data is None or data.empty:
        return None
        
    # Prepare data for regression
    data = data.reset_index()
    data['Date_Ordinal'] = pd.to_datetime(data['Date']).map(pd.Timestamp.toordinal)
    
    X = data['Date_Ordinal'].values.reshape(-1, 1)
    y = data['Close'].values
    
    # Simple linear regression: y = mx + c
    # We use numpy polyfit for efficiency (degree 1)
    # Using last 60 points for better short-term trend following
    lookback = min(len(X), 60)
    X_recent = X[-lookback:]
    y_recent = y[-lookback:]
    
    slope, intercept = np.polyfit(X_recent.flatten(), y_recent, 1)
    
    # Generate future dates
    last_date = data['Date'].iloc[-1]
    future_dates = [last_date + pd.Timedelta(days=i) for i in range(1, days + 1)]
    future_ordinals = np.array([d.toordinal() for d in future_dates]).reshape(-1, 1)
    
    predicted_prices = slope * future_ordinals + intercept
    
    # Create result DataFrame
    prediction_df = pd.DataFrame({
        'Date': future_dates,
        'Predicted_Close': predicted_prices.flatten()
    })
    prediction_df.set_index('Date', inplace=True)
    
    return prediction_df
