# Week 1: Problem Statement

## Instructions

- Write your code only inside the `TODO` blocks of `week1.py`. Do not change function names or arguments.
- Do not add print statements inside the functions. The autograder calls them directly.
- Each function receives a pandas `DataFrame` or `Series` indexed by date, and must return one.
- Run `python autograder.py`. It prints `OK` when all 10 tests pass.

There are 252 trading days in a year. Use this number wherever you annualise something.

---

## Tasks

| # | Function | What it must return |
|---|---|---|
| 1 | `fill_missing(prices)` | Prices with gaps carried forward from the last known price. Rows that are still incomplete (before an asset started trading) are removed. |
| 2 | `growth_of_one(prices)` | The value of 1 rupee invested in each asset on the first day. |
| 3 | `simple_returns(prices)` | $r_t = \dfrac{P_t}{P_{t-1}} - 1$, without the first row. |
| 4 | `log_returns(prices)` | $\ell_t = \ln P_t - \ln P_{t-1}$, without the first row. |
| 5 | `rolling_volatility(log_ret, window)` | Standard deviation of the last `window` log returns, annualised by $\sqrt{252}$. Days without a full window stay `NaN`. |
| 6 | `annual_volatility(log_ret)` | Standard deviation of all log returns of each column, annualised. |
| 7 | `cagr(prices)` | $\left(\dfrac{P_{\text{last}}}{P_{\text{first}}}\right)^{252/N} - 1$, where $N$ is the number of rows. |
| 8 | `drawdowns(prices)` | $\dfrac{P_t}{\max_{s \le t} P_s} - 1$ on every day (0 at a new high, negative below it). |
| 9 | `max_drawdown(prices)` | The most negative drawdown of each column. |
| 10 | `build_features(stock, vix)` | The feature table below, with every row that has a missing value removed. |

### Feature table (task 10)

| Column | Definition |
|---|---|
| `ret` | daily log return of `stock` |
| `momentum_1w` | log return over the last 5 days |
| `momentum_1m` | log return over the last 21 days |
| `momentum_1q` | log return over the last 63 days |
| `vol_1w` | rolling volatility of `ret`, window 5 |
| `vol_1m` | rolling volatility of `ret`, window 21 |
| `vol_1q` | rolling volatility of `ret`, window 63 |
| `india_vix` | `vix` as it is |

Keep the columns in this order. This table is the input to every model from Week 2 onwards.

---

## Part 2: Real data

Once the autograder passes, run `python week1.py`. It downloads Nifty 50, gold, long-term gilts and India VIX from 2010, runs your functions, shows the plots and saves `features.csv`. Use the output to answer the questions in `README.md`.
