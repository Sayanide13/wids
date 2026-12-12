# Week 1

This week you will build the data pipeline for the whole project: clean prices, returns, volatility, drawdowns, and the feature table the models will learn from.

## Task

- Read `problem_statement.md`.
- Complete the functions in `week1.py`.
- Test them with `python autograder.py` until it prints `OK`.
- Run `python week1.py` on real market data.

## Questions

Answer these in a short `answers.md` in your fork, using your own plots and numbers:

1. Which asset grew the most since 2010? Which one had the worst drawdown, and when?
2. Is stocks' volatility roughly constant, or does it come in bursts? Point to two periods.
3. How closely does India VIX follow the 1-month volatility you computed?
4. Are daily returns normally distributed? What does the histogram say about the tails?
5. Look at the feature table. Which features do you think will matter most for telling a calm market from a stressed one?

## Reading

- [Returns and log returns](https://gregorygundersen.com/blog/2022/02/06/log-returns/)
- [pandas: 10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [pandas: windowing operations](https://pandas.pydata.org/docs/user_guide/window.html)
- [India VIX (NSE)](https://www.nseindia.com/products-services/indices-india-vix)

## Submission

Push `week1.py`, `answers.md` and your plots to your fork, and share the link on the group.
