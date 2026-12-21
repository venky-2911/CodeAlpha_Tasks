#____CODE ALPHA INTERNSHIP_____
#____TASK- 2_______
#_____STOCK PORTFOLIO TRACKER_____
import csv


Stock_Prices = {
    "AAPL" : 180,
    "TSLA" : 250,
    "GOOGL" : 140,
    "MSFT" : 420,
    "AMZN" : 180
}

stock = input("ENTER STOCK NAME: ").upper()
quantity = int(input("ENTER QUANTITY: "))

if stock in Stock_Prices:
    price = Stock_Prices[stock]
    total = price * quantity

    print("\n--- STOCK PORTFOLIO ----")
    print("STOCK:", stock)
    print("PRICE PER SHARE:",price)
    print("QUANTITY:",quantity)
    print("TOTAL INVESTMENT:",total)
    with open('stock_portfolio_tracker.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Field", "Value"])
        writer.writerow(["STOCK", stock])
        writer.writerow(["PRICE PER SHARE", price])
        writer.writerow(["QUANTITY", quantity])
        writer.writerow(["TOTAL INVESTMENT", total])
    print("Result saved to stock_portfolio_tracker.csv")
else:
    print("STOCK NOT AVAILABLE")