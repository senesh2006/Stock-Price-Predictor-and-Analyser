import json
import os

PORTFOLIO_FILE = "portfolio.json"

def load_portfolio():
    if not os.path.exists(PORTFOLIO_FILE):
        return {}
    try:
        with open(PORTFOLIO_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def save_portfolio(portfolio):
    with open(PORTFOLIO_FILE, 'w') as f:
        json.dump(portfolio, f, indent=4)

def add_stock(symbol, quantity, buy_price):
    portfolio = load_portfolio()
    if symbol in portfolio:
        # Average down logic could go here, for now just overwriting or adding to qty
        current_qty = portfolio[symbol]['quantity']
        current_cost = portfolio[symbol]['buy_price'] * current_qty
        new_cost = buy_price * quantity
        total_qty = current_qty + quantity
        avg_price = (current_cost + new_cost) / total_qty
        
        portfolio[symbol] = {'quantity': total_qty, 'buy_price': avg_price}
    else:
        portfolio[symbol] = {'quantity': quantity, 'buy_price': buy_price}
    save_portfolio(portfolio)

def remove_stock(symbol):
    portfolio = load_portfolio()
    if symbol in portfolio:
        del portfolio[symbol]
        save_portfolio(portfolio)
    return portfolio

def get_portfolio_summary():
    return load_portfolio()
