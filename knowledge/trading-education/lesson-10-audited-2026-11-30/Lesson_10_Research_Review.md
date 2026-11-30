# The Market Mind｜第 10 课研究复盘

## 课程定位

历史课程规划第 10 课将 VCP 的问题列为如何避免用事后信息定义收缩。本课沿用该提问。第 06 课的已完成 K 线与确认时点进入第 1 节，第 07 课的固定边界进入 SPY 揭晓练习，第 08 课的相对成交量与证据分离进入 KO 反例。第 09 课提醒重叠窗口共享观测，本课用不重叠区间测量，并把可比、同样窄但没有连续收缩的区间作为后续对照构想。

核对 Minervini（2013）原著的 VCP 段落关于整理结构、各段回撤幅度与量能的描述。三交易日区间宽度是本课自定的测量练习。它可以在不判断摆动先后顺序的情况下复算，所以不能作为对原著整套形态的验证。 [原著扫描定位](https://fliphtml5.com/llsnj/gtup/Mark_Minervini_-_Trade_Like_a_Stock_Market_Wizard__How_to_Achieve_Super_Performance_in_Stocks_in_Any_Market-McGraw-Hill_Education_%282013%29/) · [McGraw Hill 书目](https://www.mheducation.com/highered/mhp/product/trade-like-stock-market-wizard-how-achieve-super-performance-stocks-any-market.html)

## 计算与来源

[逐日案例输入](Lesson_10_Case_Inputs.csv) 保留 19 条公开日线的高、低、收和成交量。前 18 条为两标的各三段、每段三交易日，第 19 条所属的 SPY 结果日不参与识别。段宽取 (段高 − 段低) ÷ 段高，日均量为段内三日成交股数之和 ÷ 3。表中顺序按交易日，周末不计入。 [Stock Analysis SPY](https://stockanalysis.com/etf/spy/history/) · [Stock Analysis KO](https://stockanalysis.com/stocks/ko/history/)

Yahoo Finance 搜索索引显示 SPY 10 月 9 日高低价 $779.42/$775.14，10 月 14 日收 $769.60，与主源相同。10 月 9 日两个来源显示的股数为 21,435,185 和 22,624,500，10 月 14 日则为 54,448,672 和 55,715,400。差异成因未知，本文日均量采用 Stock Analysis 同一快照，不能把两源成交量混算。KO 的 10 月 22 日高点与 10 月 26 日低点也在 Yahoo 索引中对上。Investing.com 可见的默认历史窗未返回所查的 10 月关键行，本轮只完成所列关键价格的两源对照。 [Yahoo SPY](https://finance.yahoo.com/quote/SPY/history/) · [Yahoo KO](https://finance.yahoo.com/quote/KO/history/) · [Investing.com SPY](https://www.investing.com/etfs/spdr-s-p-500-historical-data) · [Investing.com KO](https://www.investing.com/equities/coca-cola-co-historical-data)

## 判断及边界

两张原绘图使用上述输入的开高低收与逐日成交股数。成交量柱颜色沿用对应 K 线的开收方向。SPY 图额外标出结果日与冻结下沿，放在正文揭晓处之后。 [KO 实盘图](Lesson_10_KO_Market_Chart.png) · [SPY 实盘图](Lesson_10_SPY_Market_Chart.png)

SPY 显示即使区间宽度和日均量同步递减，下一交易日仍可向下离开。KO 显示区间收窄与成交量下降可以分开出现。两例均为事后选例，支持现象的存在和规则的复算，无法说明发生频率、预测贡献或交易收益。后续检验需按事先记录的窗口和期限登记全部合格例，匹配相近最终宽度、趋势与交易时段的对照，并给同一标的窗口重叠留出处理规则。
