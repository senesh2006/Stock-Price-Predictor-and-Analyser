import json
import os

ALERTS_FILE = "alerts.json"

def load_alerts():
    if not os.path.exists(ALERTS_FILE):
        return []
    try:
        with open(ALERTS_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_alerts(alerts):
    with open(ALERTS_FILE, 'w') as f:
        json.dump(alerts, f, indent=4)

def add_alert(symbol, target_price, condition):
    alerts = load_alerts()
    alerts.append({
        "symbol": symbol, 
        "target_price": target_price, 
        "condition": condition, # 'above' or 'below'
        "triggered": False
    })
    save_alerts(alerts)

def check_alerts(current_prices):
    alerts = load_alerts()
    triggered_alerts = []
    
    for alert in alerts:
        if alert['triggered']:
            continue
            
        symbol = alert['symbol']
        if symbol in current_prices:
            price = current_prices[symbol]
            target = alert['target_price']
            condition = alert['condition']
            
            if condition == 'above' and price > target:
                alert['triggered'] = True
                triggered_alerts.append(f"ALERT: {symbol} is above {target} (Current: {price})")
            elif condition == 'below' and price < target:
                alert['triggered'] = True
                triggered_alerts.append(f"ALERT: {symbol} is below {target} (Current: {price})")
                
    save_alerts(alerts)
    return triggered_alerts
