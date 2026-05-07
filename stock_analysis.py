import yfinance as yf
import matplotlib.pyplot as plt

GBP_CONVERSION_RATE = 0.74


def get_stock_data(ticker, period="6mo"):
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)

    if data.empty:
        raise ValueError(f"No data found for {ticker}.")

    return data


def analyse_stock(data):
    start_price = data["Close"].iloc[0]
    latest_price = data["Close"].iloc[-1]

    price_change = latest_price - start_price
    percentage_change = (price_change / start_price) * 100
    average_price = data["Close"].mean()
    highest_price = data["High"].max()
    lowest_price = data["Low"].min()
    volatility = data["Close"].std()

    return {
        "latest_price": latest_price,
        "price_change": price_change,
        "percentage_change": percentage_change,
        "average_price": average_price,
        "highest_price": highest_price,
        "lowest_price": lowest_price,
        "volatility": volatility,
    }


def display_comparison(results):
    print("\n" + "=" * 85)
    print("STOCK COMPARISON SUMMARY")
    print("=" * 85)
    print(f"{'Ticker':<8}{'Latest (£)':<15}{'Change (£)':<15}{'% Change':<12}{'Average (£)':<15}{'Volatility':<12}")
    print("-" * 85)

    for ticker, metrics in results.items():
        print(
            f"{ticker:<8}"
            f"£{metrics['latest_price'] * GBP_CONVERSION_RATE:<14.2f}"
            f"£{metrics['price_change'] * GBP_CONVERSION_RATE:<14.2f}"
            f"{metrics['percentage_change']:<12.2f}"
            f"£{metrics['average_price'] * GBP_CONVERSION_RATE:<14.2f}"
            f"{metrics['volatility'] * GBP_CONVERSION_RATE:<12.2f}"
        )

    print("=" * 85)


def plot_stock_prices(stock_data):
    plt.figure(figsize=(10, 6))

    for ticker, data in stock_data.items():
        prices_in_gbp = data["Close"] * GBP_CONVERSION_RATE
        plt.plot(data.index, prices_in_gbp, label=ticker)

    plt.title("Stock Price Comparison Over the Last Month")
    plt.xlabel("Date")
    plt.ylabel("Closing Price (£)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def main():
    popular_stocks = ["AAPL", "NVDA", "TSLA", "MSFT", "AMZN", "RBLX"]

    print("Popular stocks:")
    print(", ".join(popular_stocks))

    user_input = input(
        "\nEnter stock tickers separated by commas, or press Enter to use popular stocks: "
    )

    if user_input.strip():
        tickers = [ticker.strip().upper() for ticker in user_input.split(",")]
    else:
        tickers = popular_stocks

    all_results = {}
    all_stock_data = {}

    for ticker in tickers:
        try:
            data = get_stock_data(ticker)
            results = analyse_stock(data)

            all_stock_data[ticker] = data
            all_results[ticker] = results

        except ValueError as error:
            print(error)

    if all_results:
        display_comparison(all_results)
        plot_stock_prices(all_stock_data)


if __name__ == "__main__":
    main()