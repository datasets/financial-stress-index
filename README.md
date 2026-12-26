In 2026 [Brent oil](https://datahub.io/core/oil-prices) hit $138 a barrel and [US diesel](https://datahub.io/core/us-diesel-prices) hit a record price, not counting inflation, yet financial markets stayed calm. Stress was above average on one day, 30 March, up to 23 December. This dataset has the US Treasury's daily measure of stress in world financial markets since 2000.

The index comes from the Treasury's Office of Financial Research. It boils down 33 market measures, such as the extra interest risky firms pay and how much share prices swing, into one number. Zero is the average. Above zero, markets are more strained than usual.

## What stands out

- **Nothing comes close to 2008.** The index peaked at 29 on 10 October 2008. In the pandemic panic of March 2020 it reached 10.
- **In 2008 the strain was in borrowing.** Short-term funding made up a third of the peak, about as much as price swings.
- **The scare of March 2026 was small and short.** The index touched 0.2 on 30 March and was back to minus 1.3 two days later.
- **Calm is common.** Stress was below average on 63% of days since 2000, and seven years had no day above it.
- **Calm is not safety.** The lowest reading of all, minus 5.3, came on 22 February 2007, months before the financial crisis began.

## Data

- `data/daily.csv`: one row per business day, with the index and its parts: five causes (credit, share prices, safe assets, funding, volatility) and three regions. The causes add up to the index, and so do the regions.

## Caveats

- **It shows stress as it happens, not what comes next.**
- **Zero is the average of the history up to that day.** Past values are not worked out again as days are added. They change only when the source corrects an error, as it did for four days of May 2026, or changes its method.
- **The mix of prices has changed.** Some indicators were replaced when bank lending rates such as LIBOR ended.
- **One small mismatch:** on 1 November 2018 the three regions add up to 0.1 less than the index.
- **For share price swings alone**, see [VIX](https://datahub.io/core/finance-vix).

## Source and licence

Office of Financial Research, [OFR Financial Stress Index](https://www.financialresearch.gov/financial-stress-index/), retrieved 26 December 2026. US government work, in the [public domain](https://www.financialresearch.gov/legal-notices/) in the United States. We renamed the columns.

## Upkeep

Updated daily, Monday to Friday, by a job that fetches and checks the new values. The source runs two business days behind. Figures quoted here and in the chart text are as of 23 December 2026.
