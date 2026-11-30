# Lesson 10 | Does a Tighter Range Tell You Where Price Will Go?

Lesson 09 separated observed price moves from their possible explanations. Here we apply the same discipline to a chart pattern.

In October 2026, three successive SPY ranges narrowed from **2.29%** to **1.43%** to just **0.55%**. Average daily volume fell each time. What happened after the third range ended?

The next session closed below it.

If your first thought was “setting up for a breakout,” stop at that moment. Did you see a market getting quieter, or had you already picked the direction of the next candle?

## 1. Make the measurement reproducible

Mark Minervini’s Volatility Contraction Pattern, or VCP, looks at progressively shallower pullbacks within a base and at volume in different parts of that structure. The lesson starts with a simpler exercise that two readers can reproduce. Take three consecutive, completed sessions per block and keep the blocks separate. Subtract the lowest low from the highest high, then divide by the highest high. Record average daily volume separately.

This measures the width of a three-session range. It works regardless of whether the high or low came first. Measuring a pullback from a particular peak requires that ordering. This exercise covers one observable feature of a chart. A full VCP assessment calls for the broader base structure. [Minervini’s original discussion](https://fliphtml5.com/llsnj/gtup/Mark_Minervini_-_Trade_Like_a_Stock_Market_Wizard__How_to_Achieve_Super_Performance_in_Stocks_in_Any_Market-McGraw-Hill_Education_%282013%29/)

| SPY, 2026 U.S. sessions | Highest high | Lowest low | Width | Avg. daily volume |
|---|---:|---:|---:|---:|
| Oct 1–5 | $776.61 | $758.79 | 2.29% | 44.757M shares |
| Oct 6–8 | $781.62 | $770.44 | 1.43% | 34.497M shares |
| Oct 9–13 | $779.42 | $775.14 | 0.55% | 21.623M shares |

For the last block, **($779.42 − $775.14) ÷ $779.42 ≈ 0.55%**. That block was knowable at the October 13 close. The windows were chosen retrospectively for teaching. In a prospective test, write down the start, block length, and evaluation deadline before you see the outcome. Moving the starting date can change the reading. [SPY historical prices](https://stockanalysis.com/etf/spy/history/)

## 2. Track width and volume separately

Coca-Cola shows how the two can come apart. Using the same calculation, KO’s ranges on October 22–26, October 27–29, and October 30–November 3 measured **3.60%, 2.77%, and 2.40%**. Average daily volumes were **18.849M, 15.571M, and 19.063M shares**. The tightest block had the highest average volume of the three.

KO passes a three-block price contraction rule. Add a requirement for average volume to fall at every step, and it fails. Keep both results. These observations tell us how much traded and how wide the range was. Daily prices and total volume cannot identify institutional position changes or establish that sellers have stepped aside. [KO historical prices](https://stockanalysis.com/stocks/ko/history/)

## 3. Freeze the range before the reveal

![KO daily candlesticks and share volume. The final block narrows further as average volume rises.](Lesson_10_KO_Market_Chart.png)

Stop at the October 13 SPY close. The final block’s high was **$779.42** and its low was **$775.14**. Write down a one-session test.

- A close strictly above the high counts as an upside exit.
- A close strictly below the low counts as a downside exit.
- A close inside the range or exactly at either boundary leaves the range intact for this test.

**The reveal.** SPY closed October 14 at **$769.60**, **$5.54** below the lower boundary. The prior ranges really did narrow. The upside test failed. If you now redraw the floor at $769.60, that level might help you study the next window. Keep the original verdict in your log. This is Lesson 07’s fixed invalidation level and Lesson 08’s prewritten rule applied to chart patterns. [SPY historical prices](https://stockanalysis.com/etf/spy/history/)

## 4. Ask a question the next study can answer

![SPY daily candlesticks and share volume. The October 14 close falls below the final block.](Lesson_10_SPY_Market_Chart.png)

Move the starting point forward one session and run the same calculation. The SPY blocks now cover October 2–6, 7–9, and 12–14. Their widths are **1.85%, 1.15%, and 1.63%**. The last block expands. October 14 was the outcome in the first exercise. It belongs to the measuring window in the second one, which needs its own later outcome date. Save both calculations and use the window you wrote down first to score the original call.

Give your process and your result separate lines in your journal. For the process, ask whether the start date was written down before the reveal. For the result, record whether the original test passed. Getting the direction right earns no credit for moving the window after the fact.

“Does contraction lead to a rally?” is too broad to test as written. Start here. With similar prior trends, final widths, and trading hours, does **a sequence of narrower ranges** tell you more than **a final range that is just as narrow**? Record upside exits, downside exits, and cases that stay inside using the same rules and deadline. Then check whether adding a volume condition changes the comparison.

I tried the comparison on SPY's actual daily data from October 15 through November 25. There were 21 possible windows with nine measuring sessions and one outcome session. Nineteen lacked a strictly narrowing sequence. The original case ended with a range width of 0.55%. A tolerance of **0.25** or **0.50 percentage point** yielded no controls. Widen it to **1.00 percentage point** and one appears, with a final width of **1.52%**. The following close stayed inside that range. That range is nearly a full point wider than the original, and the surrounding conditions were not matched. **Without a comparable control in this search, the question stays open.** These tolerances are a retrospective classroom sensitivity check. Overlapping windows do not count as independent observations. [Screen results](Lesson10_SPY_Control_Result.csv) · [Daily inputs](Lesson10_SPY_Control_Inputs.csv)

This lesson shows how to measure narrowing and how real cases can pass one condition and fail another. It leaves predictive value open. The next time you draw a third contraction, ask yourself one question. **If the later candles were hidden, would I start on the same date and stop at the same point?**

Lesson 11 brings the same question to company filings. Does industry scarcity translate into shipments, cash, and earnings per share? Each step needs its own evidence.

[Practice sheet and answer key](Lesson10_Practice.md)

**The Market Mind | Evidence first.**  
Educational material only. It does not constitute investment advice.
