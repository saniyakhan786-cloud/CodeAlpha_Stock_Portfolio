
# CodeAlpha Internship - Task 2
# Stock Portfolio Tracker

stocks = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "WIPRO": 500,
    "RELIANCE": 2800,
    "HDFC": 1700
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stocks:
        print("Stock not found!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be positive!")
        continue

    investment = stocks[stock] * quantity

    portfolio[stock] = portfolio.get(stock, 0) + quantity
    total_investment += investment

    print("Added successfully!")
    print("Investment:", investment)

print("\n===== YOUR PORTFOLIO =====")

for stock, quantity in portfolio.items():
    print(stock, "| Quantity:", quantity,
          "| Value:", stocks[stock] * quantity)

print("\nTotal Investment: ₹", total_investment)
print("Thank you!")
