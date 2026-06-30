def run_portfolio_tracker():
    # Hardcoded dictionary to define stock prices[cite: 2]
    stock_market_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "NVDA": 120,
        "MSFT": 420,
        "GOOG": 175
    }
    
    portfolio = {}
    
    print("--- CodeAlpha Stock Portfolio Tracker ---")
    print("Available stocks to track:", list(stock_market_prices.keys()))
    
    # User inputs loop[cite: 2]
    while True:
        ticker = input("\nEnter stock symbol to add (or type 'done' to calculate): ").upper().strip()
        if ticker == 'DONE':
            break
            
        if ticker not in stock_market_prices:
            print("❌ Stock symbol not found in our market database. Please select from the list.")
            continue
            
        try:
            quantity = int(input(f"Enter the quantity of shares for {ticker}: "))
            if quantity <= 0:
                print("❌ Quantity must be greater than 0.")
                continue
                
            # Accumulate quantity if stock is input multiple times
            portfolio[ticker] = portfolio.get(ticker, 0) + quantity
            print(f"✅ Added {quantity} shares of {ticker} to your tracking portfolio.")
        except ValueError:
            print("❌ Invalid input! Please enter a valid whole number for the quantity.")

    # Calculate total investment value[cite: 2]
    print("\n" + "="*35)
    print("       YOUR INVESTMENT SUMMARY       ")
    print("="*35)
    
    total_portfolio_value = 0
    report_lines = []
    
    for ticker, qty in portfolio.items():
        price = stock_market_prices[ticker]
        item_total = qty * price
        total_portfolio_value += item_total
        
        line = f"{ticker}: {qty} shares @ ${price} each = ${item_total}"
        print(line)
        report_lines.append(line)
        
    summary_text = f"\n➡️ Total Portfolio Investment Value: ${total_portfolio_value}"
    print(summary_text)
    
    # Optionally save the result in a .txt file[cite: 2]
    try:
        with open("portfolio_report.txt", "w") as file:
            file.write("=== CodeAlpha Stock Portfolio Tracker Report ===\n")
            for line in report_lines:
                file.write(line + "\n")
            file.write(summary_text + "\n")
        print("\n💾 Success: Portfolio report safely saved to 'portfolio_report.txt'!")
    except Exception as e:
        print(f"⚠️ Error saving file: {e}")

if __name__ == "__main__":
    run_portfolio_tracker()
