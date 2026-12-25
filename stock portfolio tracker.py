
# STEP 1: Hardcoded stock prices (a dictionary)
# key = stock symbol, value = price of ONE share in dollars
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def show_available_stocks():
    """Print the list of stocks the user can choose from."""
    print("\nAvailable stocks:")
    print("-" * 22)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} ${price}")
    print("-" * 22)


def get_quantity():
    """Keep asking until the user types a valid whole number (1 or more)."""
    while True:
        text = input("  How many shares? ")
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("  Please enter a whole number greater than 0.")


def collect_portfolio():
    """
    Ask the user for stock names and quantities.
    Returns a dictionary like: {"AAPL": 10, "TSLA": 5}
    """
    portfolio = {}

    while True:
        name = input("\nEnter a stock symbol (or type 'done' to finish): ")
        name = name.strip().upper()  # " aapl " -> "AAPL"

        if name == "DONE":
            break

        if name not in STOCK_PRICES:
            print(f"  '{name}' is not in our price list. Try again.")
            continue

        quantity = get_quantity()

        # If the user enters the same stock twice, add to the old amount
        portfolio[name] = portfolio.get(name, 0) + quantity
        print(f"  Added {quantity} share(s) of {name}.")

    return portfolio


def calculate_total(portfolio):
    """
    Work out the value of each holding and the grand total.
    Returns (list_of_lines, total_value).
    """
    lines = []
    total = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity  # value = price x quantity
        total += value
        lines.append(f"{symbol:<6} {quantity:>4} x ${price:<5} = ${value}")

    return lines, total


def build_report(lines, total):
    """Turn the results into a printable / saveable text report."""
    report = ["", "===== PORTFOLIO SUMMARY ====="]
    report.extend(lines)
    report.append("-" * 29)
    report.append(f"TOTAL INVESTMENT: ${total}")
    return "\n".join(report)


def save_report(report, filename="portfolio.txt"):
    """Write the report to a text file."""
    with open(filename, "w") as file:
        file.write(report)
    print(f"\nSaved to {filename}")


def main():
    print("=== Stock Portfolio Tracker ===")
    show_available_stocks()

    portfolio = collect_portfolio()

    if not portfolio:
        print("\nYou did not add any stocks. Goodbye!")
        return

    lines, total = calculate_total(portfolio)
    report = build_report(lines, total)
    print(report)

    choice = input("\nSave this to a file? (y/n): ").strip().lower()
    if choice == "y":
        save_report(report)


# This line makes the program start when you run the file
if __name__ == "__main__":
    main()