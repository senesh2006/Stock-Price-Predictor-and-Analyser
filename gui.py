import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import data_fetcher
import indicators
import visualizer
import portfolio
import alerts
import predictor
import threading

# --- Professional Dark Theme Palette ---
BG_COLOR = "#121212"        # Very dark grey/black
PANEL_COLOR = "#1E1E1E"     # Slightly lighter for cards/sections
FG_COLOR = "#E0E0E0"        # Off-white text
ACCENT_COLOR = "#BB86FC"    # Purple accent (Material Design inspired)
SECONDARY_COLOR = "#03DAC6" # Teal for secondary actions
SUCCESS_COLOR = "#CF6679"   # Reddish for errors (Material) -> actually let's use standard green/red for finance
PROFIT_COLOR = "#00C853"    # Green
LOSS_COLOR = "#FF3D00"      # Red
GRID_COLOR = "#333333"
FONT_MAIN = ("Segoe UI", 10)
FONT_HEADER = ("Segoe UI", 16, "bold")
FONT_TITLE = ("Segoe UI", 24, "bold")

class FinancialApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Financial Analysis Pro")
        self.geometry("1400x900")
        self.configure(bg=BG_COLOR)
        
        # --- Style Configuration ---
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # General Frame/Label Styles
        self.style.configure("TFrame", background=BG_COLOR)
        self.style.configure("Panel.TFrame", background=PANEL_COLOR)
        
        # Label Styles
        self.style.configure("TLabel", background=BG_COLOR, foreground=FG_COLOR, font=FONT_MAIN)
        self.style.configure("Panel.TLabel", background=PANEL_COLOR, foreground=FG_COLOR, font=FONT_MAIN)
        self.style.configure("Header.TLabel", background=BG_COLOR, foreground=ACCENT_COLOR, font=FONT_HEADER)
        self.style.configure("Title.TLabel", background=BG_COLOR, foreground=FG_COLOR, font=FONT_TITLE)
        
        # Button Styles
        self.style.configure("TButton", 
                             font=("Segoe UI", 10, "bold"), 
                             background=ACCENT_COLOR, 
                             foreground="#000000", 
                             borderwidth=0, 
                             focuscolor="none")
        self.style.map("TButton", 
                       background=[('active', SECONDARY_COLOR)], 
                       foreground=[('active', 'black')])
        
        self.style.configure("Outline.TButton",
                             background=PANEL_COLOR,
                             foreground=ACCENT_COLOR,
                             borderwidth=1,
                             relief="solid")

        # Notebook (Tabs)
        self.style.configure("TNotebook", background=BG_COLOR, borderwidth=0)
        self.style.configure("TNotebook.Tab", 
                             background=PANEL_COLOR, 
                             foreground=FG_COLOR, 
                             padding=[20, 10], 
                             font=("Segoe UI", 11))
        self.style.map("TNotebook.Tab", 
                       background=[("selected", ACCENT_COLOR)], 
                       foreground=[("selected", "black")])

        # Treeview (Table)
        self.style.configure("Treeview", 
                             background=PANEL_COLOR, 
                             foreground=FG_COLOR, 
                             fieldbackground=PANEL_COLOR,
                             rowheight=30,
                             font=("Consolas", 10),
                             borderwidth=0)
        self.style.configure("Treeview.Heading", 
                             background="#333333", 
                             foreground="white", 
                             font=("Segoe UI", 10, "bold"),
                             relief="flat")
        self.style.map('Treeview', background=[('selected', ACCENT_COLOR)], foreground=[('selected', 'black')])

        # --- Layout ---
        self.create_header()
        
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Tab Frames
        self.tab_dashboard = ttk.Frame(self.notebook)
        self.tab_analysis = ttk.Frame(self.notebook)
        self.tab_portfolio = ttk.Frame(self.notebook)
        self.tab_alerts = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_dashboard, text="  Dashboard  ")
        self.notebook.add(self.tab_analysis, text="  Analysis & AI  ")
        self.notebook.add(self.tab_portfolio, text="  Portfolio  ")
        self.notebook.add(self.tab_alerts, text="  Alerts  ")

        self.setup_dashboard()
        self.setup_analysis()
        self.setup_portfolio()
        self.setup_alerts()

    def create_header(self):
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, padx=20, pady=15)
        ttk.Label(header_frame, text="Financial Analysis Tool", style="Title.TLabel").pack(side=tk.LEFT)
        ttk.Label(header_frame, text="v2.0 Pro Edition", foreground="gray").pack(side=tk.LEFT, padx=10, pady=(10,0))

    # --- Dashboard Tab ---
    def setup_dashboard(self):
        # Two columns: Quick Quote (Left), Market Overview (Right)
        
        # Left Column - Quick Quote
        left_col = ttk.Frame(self.tab_dashboard, style="TFrame")
        left_col.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(20, 10), pady=20)
        
        ttk.Label(left_col, text="Quick Quote", style="Header.TLabel").pack(anchor="w", pady=(0, 10))
        
        quote_panel = ttk.Frame(left_col, style="Panel.TFrame", padding=20)
        quote_panel.pack(fill=tk.X, anchor="n")
        
        search_frame = ttk.Frame(quote_panel, style="Panel.TFrame")
        search_frame.pack(fill=tk.X)
        
        self.dash_entry = tk.Entry(search_frame, font=("Segoe UI", 14), bg="#333333", fg="white", insertbackground="white", relief="flat")
        self.dash_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10), ipady=5)
        ttk.Button(search_frame, text="SEARCH", command=self.get_dashboard_quote).pack(side=tk.LEFT)
        
        self.dash_result_label = ttk.Label(quote_panel, text="Enter a symbol...", style="Panel.TLabel", justify="left")
        self.dash_result_label.pack(fill=tk.X, pady=20)
        
        # Right Column - Market Overview
        right_col = ttk.Frame(self.tab_dashboard, style="TFrame")
        right_col.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 20), pady=20)
        
        header_frame = ttk.Frame(right_col)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(header_frame, text="Market Overview (Top 30)", style="Header.TLabel").pack(side=tk.LEFT)
        ttk.Button(header_frame, text="Refresh", command=self.refresh_market_overview).pack(side=tk.RIGHT)
        
        # Table for Top Stocks
        cols = ("Symbol", "Price", "Change %")
        self.market_tree = ttk.Treeview(right_col, columns=cols, show="headings", height=15)
        for col in cols:
            self.market_tree.heading(col, text=col)
            self.market_tree.column(col, anchor="center")
            
        self.market_tree.pack(fill=tk.BOTH, expand=True)

        # Start background thread to load market data
        threading.Thread(target=self.refresh_market_overview, daemon=True).start()

    def get_dashboard_quote(self):
        symbol = self.dash_entry.get().upper()
        if not symbol: return
        
        price = data_fetcher.get_current_price(symbol)
        info = data_fetcher.get_company_info(symbol)
        
        if price:
            name = info.get('longName', symbol)
            sector = info.get('sector', 'N/A')
            pe = info.get('trailingPE', 'N/A')
            mkt_cap = info.get('marketCap', 'N/A')
            
            # Format Market Cap
            if isinstance(mkt_cap, (int, float)):
                if mkt_cap > 1e12: mkt_cap = f"${mkt_cap/1e12:.2f}T"
                elif mkt_cap > 1e9: mkt_cap = f"${mkt_cap/1e9:.2f}B"
            
            summary = (
                f"{name} ({symbol})\n"
                f"────────────────────────\n"
                f"Price:      ${price:,.2f}\n"
                f"Sector:     {sector}\n"
                f"P/E Ratio:  {pe}\n"
                f"Market Cap: {mkt_cap}\n"
            )
            self.dash_result_label.config(text=summary, font=("Consolas", 14))
        else:
            self.dash_result_label.config(text=f"Could not fetch data for {symbol}")

    def refresh_market_overview(self):
        # Run in thread to allow UI to show loading state if needed, but tk must be updated in main thread
        # For simplicity in this structure, we'll fetch then update.
        
        symbols = data_fetcher.get_top_symbols()
        
        # This part should ideally be async or threaded better for 30 stocks
        # We will fetch a batch of data using yfinance's threading if possible
        # or just quick loop.
        
        # Clear (needs to be thread safe if called from thread)
        # We'll use after to schedule UI updates
        
        def update_ui(data_list):
            self.market_tree.delete(*self.market_tree.get_children())
            for item in data_list:
                sym, price, change = item
                tag = 'up' if change >= 0 else 'down'
                self.market_tree.insert("", tk.END, values=(sym, f"${price:.2f}", f"{change:+.2f}%"), tags=(tag,))
            
            self.market_tree.tag_configure('up', foreground=PROFIT_COLOR)
            self.market_tree.tag_configure('down', foreground=LOSS_COLOR)

        def worker():
            results = []
            import yfinance as yf
            # Batch fetch is much faster
            tickers = yf.Tickers(" ".join(symbols))
            
            for sym in symbols:
                try:
                    # Accessing tickers.tickers[sym] might trigger download if not cached
                    # ticker = tickers.tickers[sym]
                    # history = ticker.history(period="2d")
                    # Optimized: just get info or fast history
                    # yfinance batch download is best for this
                    pass
                except:
                    pass
            
            # Use download method for batch speed
            data = yf.download(symbols, period="2d", progress=False)['Close']
            
            for sym in symbols:
                try:
                    if sym in data.columns:
                        closes = data[sym].dropna()
                        if len(closes) >= 2:
                            curr = float(closes.iloc[-1])
                            prev = float(closes.iloc[-2])
                            change_pct = ((curr - prev) / prev) * 100
                            results.append((sym, curr, change_pct))
                except: pass
            
            self.after(0, update_ui, results)

        threading.Thread(target=worker, daemon=True).start()


    # --- Analysis Tab ---
    def setup_analysis(self):

        # Controls Frame
        control_panel = ttk.Frame(self.tab_analysis, style="Panel.TFrame", padding=15)
        control_panel.pack(fill=tk.X, padx=20, pady=20)
        
        # Row 1: Inputs
        r1 = ttk.Frame(control_panel, style="Panel.TFrame")
        r1.pack(fill=tk.X)
        
        ttk.Label(r1, text="Symbol:", style="Panel.TLabel").pack(side=tk.LEFT)
        self.analysis_entry = tk.Entry(r1, font=("Segoe UI", 12), bg="#333333", fg="white", insertbackground="white", width=10)
        self.analysis_entry.pack(side=tk.LEFT, padx=10)
        
        self.period_var = tk.StringVar(value="1y")
        ttk.OptionMenu(r1, self.period_var, "1y", "1mo", "3mo", "6mo", "1y", "2y", "5y", "max").pack(side=tk.LEFT, padx=10)
        
        ttk.Button(r1, text="PLOT CHART", command=self.plot_analysis_chart).pack(side=tk.LEFT, padx=20)
        
        # Row 2: Indicators
        r2 = ttk.Frame(control_panel, style="Panel.TFrame")
        r2.pack(fill=tk.X, pady=(15, 0))
        
        self.check_sma = tk.BooleanVar()
        self.check_bb = tk.BooleanVar()
        self.check_pred = tk.BooleanVar()
        
        # Manual checkbox styling is hard with ttk, using standard tk checkbuttons but styled
        cb_bg = PANEL_COLOR
        cb_fg = FG_COLOR
        cb_select = "#444"
        
        tk.Checkbutton(r2, text="SMA (20)", variable=self.check_sma, bg=cb_bg, fg=cb_fg, selectcolor=cb_select, activebackground=cb_bg, activeforeground=cb_fg).pack(side=tk.LEFT, padx=10)
        tk.Checkbutton(r2, text="Bollinger Bands", variable=self.check_bb, bg=cb_bg, fg=cb_fg, selectcolor=cb_select, activebackground=cb_bg, activeforeground=cb_fg).pack(side=tk.LEFT, padx=10)
        
        # AI/Prediction Checkbox specially styled
        tk.Checkbutton(r2, text="AI Trend Prediction (Linear Reg)", variable=self.check_pred, 
                       bg=cb_bg, fg=ACCENT_COLOR, selectcolor=cb_select, activebackground=cb_bg, activeforeground=ACCENT_COLOR, font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=30)

        # Chart Area
        self.chart_frame = ttk.Frame(self.tab_analysis)
        self.chart_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

    def plot_analysis_chart(self):
        symbol = self.analysis_entry.get().upper()
        if not symbol: return
        
        data = data_fetcher.fetch_stock_data(symbol, period=self.period_var.get())
        if data is None:
            messagebox.showerror("Error", f"Could not fetch data for {symbol}")
            return
            
        indicators_dict = {}
        if self.check_sma.get():
            indicators_dict['SMA'] = indicators.calculate_sma(data)
        if self.check_bb.get():
            indicators_dict['Bollinger'] = indicators.calculate_bollinger_bands(data)
        if self.check_pred.get():
            # Get prediction df
            pred_df = predictor.predict_next_days(data, days=30)
            indicators_dict['Prediction'] = pred_df
            
        fig = visualizer.plot_stock_history(data, symbol, indicators=indicators_dict)
        
        # Clear previous
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
            
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


    # --- Portfolio Tab ---
    def setup_portfolio(self):
        # Top Bar
        top_bar = ttk.Frame(self.tab_portfolio, padding=20)
        top_bar.pack(fill=tk.X)
        
        ttk.Label(top_bar, text="My Holdings", style="Header.TLabel").pack(side=tk.LEFT)
        
        btn_frame = ttk.Frame(top_bar)
        btn_frame.pack(side=tk.RIGHT)
        
        ttk.Button(btn_frame, text=" Add Stock ", command=self.add_portfolio_stock).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text=" Remove ", command=self.remove_portfolio_stock).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text=" Refresh ", command=self.refresh_portfolio).pack(side=tk.LEFT, padx=5)
        
        # Table
        cols = ("Symbol", "Qty", "Avg Price", "Current Price", "P/L", "Value")
        self.port_tree = ttk.Treeview(self.tab_portfolio, columns=cols, show="headings", height=20)
        
        for col in cols:
            self.port_tree.heading(col, text=col)
            align = "center" if col == "Symbol" else "e" # right align numbers
            self.port_tree.column(col, anchor=align)
            
        self.port_tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.refresh_portfolio()

    def refresh_portfolio(self):
        # Clear
        for item in self.port_tree.get_children():
            self.port_tree.delete(item)
            
        my_port = portfolio.load_portfolio()
        total_val = 0
        total_pl = 0
        
        # Use batch fetch for efficiency
        symbols = list(my_port.keys())
        current_prices = {}
        if symbols:
            import yfinance as yf
            # Quick batch fetch current prices
            # Use download for last 1 day to get close
            try:
                data = yf.download(symbols, period="1d", progress=False)['Close']
                # if single symbol, data is Series, if multi, DataFrame
                if len(symbols) == 1:
                    current_prices[symbols[0]] = float(data.iloc[-1])
                else:
                    for s in symbols:
                        if s in data.columns:
                            current_prices[s] = float(data[s].iloc[-1])
            except: pass

        for symbol, data in my_port.items():
            qty = data['quantity']
            buy_price = data['buy_price']
            
            # Fallback if batch failed or missing
            if symbol in current_prices:
                current = current_prices[symbol]
            else:
                current = data_fetcher.get_current_price(symbol) or 0
            
            val = current * qty
            pl = (current - buy_price) * qty
            
            total_val += val
            total_pl += pl
            
            tag = 'up' if pl >= 0 else 'down'
            self.port_tree.insert("", tk.END, values=(symbol, qty, f"${buy_price:.2f}", f"${current:.2f}", f"{pl:+.2f}", f"${val:.2f}"), tags=(tag,))
            
        # Summary
        self.port_tree.insert("", tk.END, values=("", "", "", "TOTAL:", f"{total_pl:+.2f}", f"{total_val:.2f}"), tags=('summary',))
        self.port_tree.tag_configure('up', foreground=PROFIT_COLOR)
        self.port_tree.tag_configure('down', foreground=LOSS_COLOR)
        self.port_tree.tag_configure('summary', background="#333333", font=("Segoe UI", 10, "bold"))

    def add_portfolio_stock(self):
        symbol = simpledialog.askstring("Add Stock", "Symbol:")
        if not symbol: return
        qty = simpledialog.askinteger("Add Stock", "Quantity:")
        if not qty: return
        price = simpledialog.askfloat("Add Stock", "Buy Price:")
        if not price: return
        
        portfolio.add_stock(symbol.upper(), qty, price)
        self.refresh_portfolio()

    def remove_portfolio_stock(self):
        selected = self.port_tree.selection()
        if not selected: return
        item = self.port_tree.item(selected[0])
        symbol = item['values'][0]
        if not symbol: return # Summary line or empty
        
        portfolio.remove_stock(symbol)
        self.refresh_portfolio()


    # --- Alerts Tab ---
    def setup_alerts(self):
        top_bar = ttk.Frame(self.tab_alerts, padding=20)
        top_bar.pack(fill=tk.X)
        
        ttk.Label(top_bar, text="Price Alerts", style="Header.TLabel").pack(side=tk.LEFT)
        ttk.Button(top_bar, text="Add Alert", command=self.add_alert_ui).pack(side=tk.RIGHT, padx=5)
        ttk.Button(top_bar, text="Check Now", command=self.check_alerts_ui).pack(side=tk.RIGHT, padx=5)
        
        self.alerts_list = tk.Listbox(self.tab_alerts, bg=PANEL_COLOR, fg=FG_COLOR, font=("Consolas", 12), borderwidth=0, highlightthickness=0)
        self.alerts_list.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.refresh_alerts_list()

    def refresh_alerts_list(self):
        self.alerts_list.delete(0, tk.END)
        my_alerts = alerts.load_alerts()
        for a in my_alerts:
            status = " [!]" if a['triggered'] else " [-]"
            text = f"{status} {a['symbol']:<6} | Condition: {a['condition']:<5} {a['target_price']}"
            self.alerts_list.insert(tk.END, text)
            if a['triggered']:
                self.alerts_list.itemconfig(tk.END, {'fg': ACCENT_COLOR})

    def add_alert_ui(self):
        symbol = simpledialog.askstring("Alert", "Symbol:")
        if not symbol: return
        price = simpledialog.askfloat("Alert", "Target Price:")
        if not price: return
        cond = simpledialog.askstring("Alert", "Condition (above/below):")
        if cond not in ['above', 'below']: return
        
        alerts.add_alert(symbol.upper(), price, cond)
        self.refresh_alerts_list()

    def check_alerts_ui(self):
        my_alerts = alerts.load_alerts()
        symbols = list(set(a['symbol'] for a in my_alerts))
        
        prices = {}
        if symbols:
            import yfinance as yf
            try:
                data = yf.download(symbols, period="1d", progress=False)['Close']
                if len(symbols) == 1:
                    prices[symbols[0]] = float(data.iloc[-1])
                else:
                    for s in symbols:
                        if s in data.columns:
                            prices[s] = float(data[s].iloc[-1])
            except: pass
            
        triggered = alerts.check_alerts(prices)
        if triggered:
            msg = "\n".join(triggered)
            messagebox.showinfo("Alerts Triggered!", msg)
        else:
            messagebox.showinfo("Alerts", "No new alerts triggered.")
            
        self.refresh_alerts_list()
