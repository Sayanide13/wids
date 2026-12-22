# Week 1 Answers


## 1. Growth and worst drawdown

Gold grew the most, about 3.6x. Stocks grew about 2.4x and bonds about 1.75x.

The worst real drawdown was stocks, about **-38%**, in March 2020 (Covid).

The script shows -99% for gold, but that comes from one bad price around end-2019.

![Growth of 1 rupee](growth.png)

![Drawdowns](drawdowns.png)

## 2. Is volatility constant or comes in bursts?

No, it comes in bursts. Two examples:

- March 2020 (Covid), when 1-month volatility reached nearly 90%
- Early 2022 (Russia-Ukraine) comparatively a smaller burst

Volatility clusters: large moves tend to be followed by more large moves, so it jumps quickly in a shock and then takes time to settle back down.

## 3. India VIX vs 1-month volatility

The two follow each other closely, and their major peaks line up, especially in March 2020. VIX has more small spikes than my 1-month volatility.

This is because VIX is the market's forecast of volatility over the next 30 days, so it reacts immediately to news. My measure averages the past 
month of returns, so it is smoother and lags.

![Volatility vs VIX](vol_vs_vix.png)

## 4. Are daily returns normal?

No. The histogram has a tall, narrow peak and fat tails. Days like -14% and +8% would almost never occur under a normal distribution, so assuming normality understates the risk of loss.

Returns over longer periods, such as monthly or quarterly, would look closer to normal. 

![Histogram of returns](returns_hist.png)

## 5. Which features matter most?

I think the volatility features and India VIX will matter most, because they jump in a crisis and stay low in calm markets.

Using them in pairs gives more information than using one alone. For example, when 1-week volatility rises well above 1-quarter volatility, it suggests that stress is just starting.

Momentum comes second. Comparing 1-week and 1-quarter momentum shows the direction of the trend, and momentum turns sharply negative in a crash. But direction alone does not separate calm from stressed, since a market can fall slowly and calmly. A single day's return is mostly noise.
