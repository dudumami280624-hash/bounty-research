# 第十课练习 | Lesson 10 Practice

## 先冻结观察窗口 | Freeze the window

先遮住 [输入表](Lesson_10_Case_Inputs.csv) 中 SPY 10 月 14 日一行。按 10 月 1 日起的三个不重叠三交易日窗口计算宽度和均量。把最后一段的上下沿写下来，先约定次日收盘越过哪个边界才算离开，再揭开结果。

Hide the October 14 SPY row in the [inputs](Lesson_10_Case_Inputs.csv). Starting October 1, calculate width and average volume for three nonoverlapping blocks of three sessions. Write down the last block’s bounds and how you will score the next close before you reveal it.

## 对照答案 | Check your reasoning

| 任务 / Task | 答案 / Result |
|---|---|
| 原窗口 / Original windows | 2.29% → 1.43% → 0.55%；平均量 / average volume 44.757M → 34.497M → 21.623M。 |
| 结果日 / Outcome | $769.60 < $775.14。按原规则向下离开。 / Downside exit under the original rule. |
| 起点后移一天 / Move the start one session later | 1.85% → 1.15% → 1.63%。10 月 14 日被纳入第三段，不能再当这一版的结果。 / October 14 now belongs to the third measuring window. |
| 用 KO 检查量价是否绑在一起 / Check price and volume separately with KO | 3.60% → 2.77% → 2.40%；第三段日均量最高。 / The final block had the highest average volume. |
| 最接近就是可比吗？ / Is nearest close enough? | 21 个候选中 19 个没有严格收窄。最后一段宽度差 0.25 或 0.50 个百分点内没有对照，放宽到 1.00 才出现一个。原问题保留未决。 / Of 21 candidate windows, 19 did not strictly narrow. A control only appears after widening the tolerance to 1.00 point. Predictive value remains unresolved. [筛选表 / Screen](Lesson10_SPY_Control_Result.csv) |

过程栏给自己记一次：你是否在揭晓前写下窗口和规则？结果栏再记原规则的判定。即使猜对方向，过程栏也要如实记录。

Score the process and the outcome separately. Did you lock the windows and the rule before the reveal? What was the verdict under that rule? A correct directional guess does not change your process score.

[SPY 历史行情](https://stockanalysis.com/etf/spy/history/) · [KO 历史行情](https://stockanalysis.com/stocks/ko/history/)
