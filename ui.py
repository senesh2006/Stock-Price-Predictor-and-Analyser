from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text

console = Console()

def print_header():
    title = Text("Financial Analysis Tool", style="bold magenta", justify="center")
    console.print(Panel(title, border_style="cyan"))

def print_menu():
    table = Table(title="Menu", show_header=True, header_style="bold green", box=None)
    table.add_column("Option", style="cyan", justify="center")
    table.add_column("Description", style="white")
    
    table.add_row("1", "Get Stock Quote")
    table.add_row("2", "View Price History (Chart)")
    table.add_row("3", "Portfolio Management")
    table.add_row("4", "Manage Alerts")
    table.add_row("5", "Exit")
    
    console.print(table)

def print_portfolio(portfolio, current_prices):
    table = Table(title="Your Portfolio", show_header=True, header_style="bold yellow")
    table.add_column("Symbol", style="cyan")
    table.add_column("Qty", justify="right")
    table.add_column("Avg Price", justify="right")
    table.add_column("Current Price", justify="right")
    table.add_column("P/L", justify="right")
    
    total_pl = 0
    
    for symbol, data in portfolio.items():
        qty = data['quantity']
        buy_price = data['buy_price']
        current = current_prices.get(symbol, 0)
        
        pl = (current - buy_price) * qty
        total_pl += pl
        
        pl_style = "green" if pl >= 0 else "red"
        
        table.add_row(
            symbol, 
            str(qty), 
            f"${buy_price:.2f}", 
            f"${current:.2f}", 
            f"[{pl_style}]${pl:.2f}[/{pl_style}]"
        )
        
    console.print(table)
    
    total_style = "bold green" if total_pl >= 0 else "bold red"
    console.print(f"Total P/L: [{total_style}]${total_pl:.2f}[/{total_style}]")

def show_error(message):
    console.print(f"[bold red]Error:[/bold red] {message}")

def show_success(message):
    console.print(f"[bold green]Success:[/bold green] {message}")
