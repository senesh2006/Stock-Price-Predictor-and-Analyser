import sys
from gui import FinancialApp

def main():
    app = FinancialApp()
    app.mainloop()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()
