import yfinance as yf

GBP_CONVERSION_RATE = 0.74


def get_stock_data(ticker, period="1mo"):
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)

    if data.empty:
        raise ValueError("No data found.")

    return data


def analyse_stock(data):
    start_price = data["Close"].iloc[0]
    latest_price = data["Close"].iloc[-1]

    price_change = latest_price - start_price
    percentage_change = (price_change / start_price) * 100

    average_price = data["Close"].mean()
    highest_price = data["High"].max()
    lowest_price = data["Low"].min()

    return {
        "latest_price": latest_price,
        "price_change": price_change,
        "percentage_change": percentage_change,
        "average_price": average_price,
        "highest_price": highest_price,
        "lowest_price": lowest_price
    }


def display_summary(ticker, results):
    print("\n" + "=" * 40)
    print(f"STOCK DATA ANALYSIS: {ticker}")
    print("=" * 40)

    print(f"Latest Price: £{results['latest_price'] * GBP_CONVERSION_RATE:.2f}")
    print(f"Price Change: £{results['price_change'] * GBP_CONVERSION_RATE:.2f}")
    print(f"Percentage Change: {results['percentage_change']:.2f}%")
    print(f"Average Price: £{results['average_price'] * GBP_CONVERSION_RATE:.2f}")
    print(f"Highest Price: £{results['highest_price'] * GBP_CONVERSION_RATE:.2f}")
    print(f"Lowest Price: £{results['lowest_price'] * GBP_CONVERSION_RATE:.2f}")

    print("=" * 40)


def main():
    ticker = input("Enter stock ticker (e.g. AAPL, TSLA, MSFT, NVDA, RBLX): ").upper()

    try:
        data = get_stock_data(ticker)
        results = analyse_stock(data)
        display_summary(ticker, results)

    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()