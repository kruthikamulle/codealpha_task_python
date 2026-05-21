# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

# Variable to store total investment value
total_investment = 0

# Dictionary to store portfolio
portfolio = {}

# User input
n = int(input("Enter number of stocks: "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    # Check if stock exists
    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
    else:
        print("Stock not available.")

# Display portfolio
print("\nStock Portfolio")
for stock, quantity in portfolio.items():
    print(stock, "-", quantity, "shares")

print("\nTotal Investment Value: $", total_investment)

# Save portfolio to text file
file = open("portfolio.txt", "w")

file.write("Stock Portfolio\n")

for stock, quantity in portfolio.items():
    file.write(f"{stock} - {quantity} shares\n")

file.write(f"\nTotal Investment Value: ${total_investment}")

file.close()

print("\nPortfolio saved to portfolio.txt")