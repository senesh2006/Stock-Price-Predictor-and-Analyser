import matplotlib.pyplot as plt
import pandas as pd

def plot_stock_history(data, symbol, indicators=None):
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 6))
    
    ax.plot(data.index, data['Close'], label='Close Price', color='#00ff00', linewidth=1)
    
    if indicators:
        if 'SMA' in indicators:
            ax.plot(data.index, indicators['SMA'], label='SMA', color='#ffff00', linestyle='--')
        if 'Bollinger' in indicators:
            upper, lower = indicators['Bollinger']
            ax.plot(data.index, upper, label='Upper BB', color='#00ffff', linestyle=':', alpha=0.5)
            ax.plot(data.index, lower, label='Lower BB', color='#00ffff', linestyle=':', alpha=0.5)
        if 'Prediction' in indicators:
            pred_data = indicators['Prediction']
            ax.plot(pred_data.index, pred_data['Predicted_Close'], label='Prediction (Trends)', color='#ff00ff', linestyle='--', linewidth=2)
            
    ax.set_title(f"{symbol} Stock Price History", fontsize=16, color='white')
    ax.set_xlabel("Date", color='gray')
    ax.set_ylabel("Price (USD)", color='gray')
    ax.legend()
    ax.grid(True, alpha=0.2)
    
    plt.tight_layout()
    return fig
