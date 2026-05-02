# Stock Portfolio Tracker

class StockPortfolio:
    def __init__(self):
        # Hardcoded stock prices (requirement fulfilled)
        self.stock_prices = {
            "AAPL": 180,
            "TSLA": 250,
            "GOOG": 140,
            "MSFT": 320,
            "AMZN": 190
        }

        self.total_investment = 0
        self.user_portfolio = {}

    def add_stock(self):
        print(" Enter your stocks (type 'done' to finish)\n")

        # while loop (required concept)
        while True:
            stock = input("Enter stock name (AAPL/TSLA/GOOG/MSFT/AMZN): ").upper()

            if stock == "DONE":
                break

            if stock not in self.stock_prices:
                print(" Invalid stock name! Try again.")
                continue

            try:
                quantity = int(input("Enter quantity: "))
            except ValueError:
                print(" Please enter a valid number!")
                continue

            # dictionary update
            self.user_portfolio[stock] = self.user_portfolio.get(stock, 0) + quantity

        self.calculate_total()

    def calculate_total(self):
        print("\n Calculating total investment...\n")

        # basic arithmetic + dictionary usage
        for stock, qty in self.user_portfolio.items():
            price = self.stock_prices[stock]
            total = price * qty
            self.total_investment += total

            print(f"{stock} -> {qty} shares x {price} = {total}")

        print("\n Total Investment Value:", self.total_investment)

    def save_to_file(self):
        # file handling (optional requirement)
        with open("portfolio.txt", "w") as file:
            file.write("STOCK PORTFOLIO REPORT\n")
            file.write("----------------------\n")

            for stock, qty in self.user_portfolio.items():
                price = self.stock_prices[stock]
                file.write(f"{stock}: {qty} shares x {price} = {price * qty}\n")

            file.write(f"\nTOTAL INVESTMENT: {self.total_investment}\n")

        print("\n Data saved to portfolio.txt successfully!")


# run program
if __name__ == "__main__":
    tracker = StockPortfolio()
    tracker.add_stock()

    save = input("\nDo you want to save result? (yes/no): ").lower()
    if save == "yes":
        tracker.save_to_file()