# What Can Volume Really Tell You?

**The Market Mind · Lesson 08**

![Lesson 08 cover](figures/Cover.png)

Hide the price column for a moment. NVIDIA traded 2.44 times its recent volume on Friday, November 20, 2026. The next session it traded 2.72 times that day’s baseline. Which session would you call bullish?

Now uncover the prices. NVIDIA fell 14.01% on Friday and rose 31.48% on Monday. If the second bar feels more convincing, ask what you know now that you didn’t know when the price column was hidden. You’ve seen the direction of the move. Its durability is still an open question.

We’ll build an answer in three steps. First see what the tape records. Then make the volume comparison fair. Finally give price a test it can fail.

## 1. Volume measures activity, not agreement.

A 100-share execution and a 200-share execution add 300 shares to volume across two trades. Every execution has a buyer and a seller, and participants can trade repeatedly. To identify the initiating side, you need execution or quote information beyond total volume. To count people, you’d need participant-level data.

KO traded about 30.11 million shares on November 23, just 1.56 times its own baseline, and closed lower. AAPL traded more shares the next day but was below its own baseline. Neither number establishes how many people agreed. A trade-level imbalance measure may reveal more about who initiated transactions, so the limit here applies to aggregate share volume.

![Figure 01](figures/Figure-01.png)

Once you know what the tape counts, you can ask the right question about the next two sessions. Did the same kind of activity produce the same price outcome?

## 2. A volume spike tells you the market got busy. It doesn't tell you where it's going.

Read the price change from the prior close. Candle color usually compares close with open. A green candle can finish below yesterday’s close.

| Combination | Example | What the example rules out |
|---|---|---|
| Up, above-average volume | NVDA +31.48% at 2.72× on Nov 23 | A spike does not require a selloff. |
| Down, above-average volume | NVDA −14.01% at 2.44× on Nov 20. SPY and QQQ also fell on elevated volume. | A spike does not establish bullish demand. |
| Up, below-average volume | AAPL +1.43% at 0.82× on Nov 24 | An advance can continue as trading quiets. |
| Down, below-average volume | QQQ −1.99% at 0.97× on Nov 24 | A full-session decline can occur on below-average volume. |

High volume may still carry information alongside price, news, and a specified horizon. Karpoff’s survey found historical associations between volume and the size of price moves, with a signed relation in equities among the studies reviewed. Karpoff’s Table 1 summarizes evidence across studies and market settings. It helps explain why a big move and heavy volume can arrive together. It does not tell us the sign or persistence of the next move. For that, keep volume, direction and follow-through in separate columns. [Karpoff (1987)](https://doi.org/10.2307/2330874)

![Figure 02](figures/Figure-02.png)

For the fourth cell, QQQ’s preceding close was $651.03 and its Nov 24 OHLC was $640.04 / $648.00 / $631.15 / $638.10. Stock Analysis prints 57,682,101 shares. Divide that by the prior 20-session mean of 59,742,675.30 and you get 0.9655×. The same below-average label would be much less persuasive if the session were shortened.

## 3. Today's volume spike changes tomorrow's rolling benchmark.

Divide today’s share volume by the mean of the preceding 20 completed sessions. On Nov 20, NVDA traded 633.42 million shares against a 259.98 million baseline. When that session entered the next window and the oldest observation dropped out, the baseline rose to 287.64 million. A subsequent day can print more shares and still have a lower RVOL. The benchmark can also fall if the outgoing observation is larger than the incoming one. If you try a median or a longer window, write down the change before testing it.

Share turnover uses shares outstanding as the denominator. Lee and Swaminathan sorted historical stock portfolios using formation-period turnover and prior returns, then measured outcomes over months and years. Their findings give volume context a role in studying momentum. In their six-month formation and holding comparison, the winner-minus-loser spread was larger in the high-turnover group, even though high-turnover winners did not generally outperform low-turnover winners in the first year. That contrast is why we ask what is being compared before thinking of volume as confirmation. Their portfolio result does not test this lesson’s 20-session RVOL. [Lee and Swaminathan (2000)](https://doi.org/10.1111/0022-1082.00280)

![Figure 03](figures/Figure-03.png)

## 4. Before comparing volume, make sure you're comparing equivalent trading periods.

NVDA’s total fell from 2.05 billion shares in the week ended Nov 20 to 1.72 billion in Thanksgiving week. Yet the average rose from 409.4 million to 430.2 million per session. Per scheduled trading hour, the estimate rose from 63.0 million to 74.8 million. SPY is a counterexample to any automatic upward adjustment story. Its total and estimated hourly rate both fell.

The weeks had 32.5 and 23 scheduled regular-session hours. Daily totals divided by those hours approximate intensity. They do not reconstruct intraday trading or establish the vendor’s exact session coverage. For a live 10:30 a.m. reading, compare cumulative volume at 10:30 a.m. on comparable prior sessions. Use matched early-close histories when evaluating a shortened day. [NYSE calendar](https://www.nyse.com/trade/hours-calendars) · [Nasdaq notice](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-69)

![Figure 04](figures/Figure-04.png)

## 5. A rally doesn't need continuously rising volume to keep rising.

AAPL closed at $342.56 on Nov 20, $349.08 on Nov 23, and $354.07 on Nov 24. Volume fell from about 58.59 million on Nov 23 to 41.27 million on Nov 24 as price gained again. The opposite combination also exists. NVDA’s Nov 23 rally took place on rising volume. Both patterns can occur. Stretch the same question across several comparable weeks. KO closed at $92.71, $94.08, $95.67 and $99.25 in the weeks ended Oct 23 through Nov 13. All four were five-session weeks. Volume went 84.13M, 85.59M, 115.38M and 80.65M. The final upward step came on roughly 30% less volume than the prior week. Then KO closed at $96.99 on 103.87M the following week. The first four closes show what an advance can look like. The fifth keeps us from treating that path as a forecast.

Choose the horizon before interpreting continuation. At the Nov 27 close, NVDA was up 0.80% on the day and 19.88% from the previous Friday, while sitting 26.46% below its October close. SPY and QQQ also rose on the day and the week while remaining down for November. AAPL rose across all three comparisons. The November reading stops at the 1 p.m. ET close on Nov 27.

![Figure 05](figures/Figure-05.png)

## 6. Don't just measure the size of the move. Measure how much of it survives.

NVDA moved from $125.53 to $165.05. Three sessions after the initial rebound, it closed at $150.49. The fraction preserved by Nov 27 was **($150.49 − $125.53) ÷ ($165.05 − $125.53) = 63.16%**. The denominator is the original dollar gain. QQQ closed Nov 27 at $650.99 versus $651.03 at the first rebound close and $608.45 at the starting close, retaining 99.91%.

Use a declared start, impulse end and evaluation date. The fraction can exceed 100% or fall below zero. An impulse of zero makes the calculation undefined, and a tiny impulse makes it unstable. A useful check is to write down price at the initial close and at the evaluation close, then ask whether both tell the same story. This describes the completed path. It does not choose your holding period or predict the next step.

## 7. The market can change direction before your belief does.

A trader anchored to the Nov 23 NVDA close might dismiss Nov 24 and Nov 25 as noise. The observed evidence is two lower closes, $155.38 and $149.30. In contrast, AAPL continued to close higher after Nov 23 through the observed window. A belief can persist because the evidence continues to support it. State which observation would change your mind.

Three explanations are worth separating. Anchoring can make $165.05 feel like the natural reference even after two lower closes. In Tversky and Kahneman’s 1974 estimation example, groups given arbitrary starting numbers of 10 and 65 gave median estimates of 25 and 45. The 1979 prospect-theory paper addresses a different question. In Table I, flipping the sign of possible outcomes changed common choices under risk. Nickerson’s review, including work on Wason’s selection task, helps explain why we may look for evidence that fits the story already in our head. None of these studies lets us diagnose a trader from the price tape. Our test is simple. Hide the spike-day close, write down what the next two closes show, then uncover it and record what the anchor changed. [Tversky and Kahneman (1974)](https://doi.org/10.1126/science.185.4157.1124) [Kahneman and Tversky (1979)](https://doi.org/10.2307/1914185) · [Nickerson (1998)](https://doi.org/10.1037/1089-2680.2.2.175)

## 8. If your confirmation rule changes whenever the market disagrees with you, you're protecting a belief, not testing an idea.

Before evaluating a breakout, record price context, close-to-close move, RVOL, session comparability, price follow-through and the failure condition. Two possible price rules are two consecutive closes strictly above the level starting on breakout day, or a next-session retest at or below the level followed by a close strictly above. Give each a deadline. A legitimate revision can improve the next test if you record it prospectively and retain the result from the original rule.

NVDA illustrates why it matters. An illustrative level of $160 would have passed at the Nov 23 close and failed the second-close test on Nov 24. This threshold was chosen retrospectively to explain the procedure. It has no out-of-sample result.

![Figure 06](figures/Figure-06.png)

### Try it

![Figure 07](figures/Figure-07.png)

Case A fails both rules even though its RVOL is the highest. B satisfies both. C passes the two-close rule and remains unconfirmed by the retest rule at the deadline because Day 2 never trades down to $100. If you had declared the retest rule, would you be willing to keep C unconfirmed after seeing the higher close?

**Evidence first.** Educational material only. It does not constitute investment advice.

See the [data verification](Data_Verification.md), [calculation trace](Calculation_Trace.md), and [research notes](Research_and_Sources.md).
