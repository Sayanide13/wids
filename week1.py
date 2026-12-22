"""
Week 1: Market Data, Returns and Volatility

Write your code inside the TODO blocks, then run:  python week1.py
"""
import numpy as np
import pandas as pd


def fill_missing(prices: pd.DataFrame) -> pd.DataFrame:
    """Fill missing days with the last known price, then drop rows that are still incomplete."""
    return prices.ffill().dropna()
    pass


def growth_of_one(prices: pd.DataFrame) -> pd.DataFrame:
    """Value on each day of 1 rupee invested in each asset on the first day."""
    return prices / prices.iloc[0]
    pass


def simple_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Daily simple returns. The first row (which has no return) is dropped."""
    return (prices/prices.shift(1) -1).iloc[1:]
    pass


def log_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Daily log returns. The first row is dropped."""
    return np.log(prices/prices.shift(1)).iloc[1:]
    pass


def rolling_volatility(log_ret: pd.Series, window: int) -> pd.Series:
    """Annualised rolling volatility over `window` days (see problem_statement.md)."""
    return log_ret.rolling(window).std()*np.sqrt(252)
    pass


def annual_volatility(log_ret: pd.DataFrame) -> pd.Series:
    """Annualised volatility of each column."""
    return log_ret.std()*np.sqrt(252)
    pass


def cagr(prices: pd.DataFrame) -> pd.Series:
    """Compound annual growth rate of each column (see problem_statement.md)."""
    return (prices.iloc[-1]/prices.iloc[0])**(252/len(prices)) - 1
    pass


def drawdowns(prices: pd.DataFrame) -> pd.DataFrame:
    """Fractional distance below the running peak, on every day."""
    return prices/prices.cummax() -1
    pass


def max_drawdown(prices: pd.DataFrame) -> pd.Series:
    """Worst drawdown of each column."""
    return drawdowns(prices).min()
    pass


def build_features(stock: pd.Series, vix: pd.Series) -> pd.DataFrame:
    """The feature table used from Week 2 onwards (columns listed in problem_statement.md)."""
    ret = np.log(stock/stock.shift(1))
    df = pd.DataFrame({
        "ret": ret,
        "momentum_1w": np.log(stock/stock.shift(5)),
        "momentum_1m": np.log(stock/stock.shift(21)),
        "momentum_1q": np.log(stock/stock.shift(63)),
        "vol_1w": rolling_volatility(ret,5),
        "vol_1m": rolling_volatility(ret, 21),
        "vol_1q": rolling_volatility(ret, 63),
        "india_vix": vix,
    })
    return df.dropna()
    pass


# ---------------------------------------------------------------------------------
# Runs your functions on real data.
# ---------------------------------------------------------------------------------
if __name__ == "__main__":
    import matplotlib.pyplot as plt
    import yfinance as yf

    tickers = {"stocks": "^NSEI", "gold": "GOLDBEES.NS", "bonds": "LTGILTBEES.NS", "india_vix": "^INDIAVIX"}
    raw = yf.download(list(tickers.values()), start="2010-01-01", auto_adjust=True, progress=False)["Close"]
    raw = raw.rename(columns={v: k for k, v in tickers.items()})[list(tickers)]

    data = fill_missing(raw)
    assets = ["stocks", "gold", "bonds"]
    print("Data from", data.index[0].date(), "to", data.index[-1].date(), "-", len(data), "trading days")

    growth_of_one(data[assets]).plot(title="Growth of 1 rupee")
    plt.show()

    ret, lret = simple_returns(data[assets]), log_returns(data[assets])
    print("\nCorrelation of daily returns:\n", ret.corr().round(2))

    plt.hist(lret["stocks"], bins=150, density=True)
    plt.title("Nifty daily log returns")
    plt.show()

    fig, ax = plt.subplots(2, 1, figsize=(11, 6), sharex=True)
    (rolling_volatility(lret["stocks"], 21) * 100).plot(ax=ax[0], title="Nifty 1-month volatility (%)")
    data["india_vix"].plot(ax=ax[1], title="India VIX")
    plt.tight_layout()
    plt.show()

    summary = pd.DataFrame({"CAGR": cagr(data[assets]),
                            "Annual volatility": annual_volatility(lret),
                            "Max drawdown": max_drawdown(data[assets])})
    print("\nSummary:\n", summary)

    drawdowns(data[assets]).plot(title="Drawdown from previous peak")
    plt.show()

    features = build_features(data["stocks"], data["india_vix"])
    features.to_csv("features.csv")
    print("\nSaved features.csv with", len(features), "rows")
