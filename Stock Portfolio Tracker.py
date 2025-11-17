# Stock Portfolio Tracker

# Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "GOOGL": 140,
    "MSFT": 320,
    "TSLA": 250,
    "AMZN": 130
}

print("Welcome to the Stock Portfolio Tracker!")
print("Available stocks and their prices:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

total_value = 0

while True:
    stock_name = input("\nEnter a stock symbol (e.g., AAPL) or 'done' to finish: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please choose from the list.")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    # Calculate investment for this stock
    value = stock_prices[stock_name] * quantity
    total_value += value

    print(f"Added {quantity} shares of {stock_name}. Value = ${value}")

# Final Output
print("\n----------------------------------")
print(f"Total Investment Value = ${total_value}")
print("----------------------------------")

