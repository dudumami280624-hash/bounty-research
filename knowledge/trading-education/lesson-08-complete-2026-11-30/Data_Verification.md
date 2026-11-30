# Lesson 08｜数据核验

核验于 2026-11-30（曼谷）。行情交易日采用美东时间，截面为 2026-11-27 13:00 ET 收盘。主计算源为 Stock Analysis，Yahoo Finance 用于独立对照，Investing.com 用于第三源核对。后者成交量以百万股小数显示，无法作为逐股比较。各站可能使用不同供应商或交易覆盖范围，三站一致也不能证明底层数据源相互独立。

## 实际读取和计算

- [运行 46308454900](https://github.com/dudumami280624-hash/bounty-research/actions/runs/46308454900) 的 collect 任务返回 success。实际下载 [artifact 15329260100](https://github.com/dudumami280624-hash/bounty-research/actions/runs/46308454900/artifacts/15329260100)，ZIP 的 SHA-256 与 GitHub 一致，为 `1d699f1101ee7a5f7aec59513c27fc9e979d7d893907a55f5e0fd1f59e367348`。
- 读取 Twelve Data 五份日线 JSON，每个标的 500 根，共 2,500 根，日期为 2024-11-29 至 2026-11-27。验证唯一且递增的可解析日期、美元日线元数据、正低价、开收盘落在高低价内、正整数成交量。各项异常均为 0，采集状态报告错误 0。连续性未与全样本交易所日历逐日对账。Finnhub 报价与新闻没有用于日线计算。
- 另读 Stock Analysis 每个标的 41 根，共 205 根公开交易日记录。对案例基准及周、月计算优先使用这批记录。API 与公开主源分别在本地计算 RVOL，未调用新行情 API。包内仅保留选例、汇总与公开页面定位。
- 日涨跌 = 当日收盘 ÷ 前收盘 − 1。使用历史表标记的 Close，而非 Adj Close。Yahoo 的 Close 已考虑拆股，Adj Close 还会调整分红等分派。示例窗内核对了相关字段与关键收盘，跨两年未验证所有企业行动或 Twelve Data 的全历史复权政策。月变化以 10 月 30 日收盘为锚，属于价格变化。RVOL = 当日成交量 ÷ 前 20 个已结束交易日平均成交量，当日不进入基准。11 月 27 日为半日市，原始 RVOL 仍可复算但不可直接解读为单位时间强度。

## 五个核心事件的三源 OHLCV

OHLC 以美元计。三站的开、高、低、收在以下五行均一致。API 与 Stock Analysis 在选定五个交易日窗口内的收盘取两位小数后均一致，共 25 个标的日。

|标的与日期|开 / 高 / 低 / 收|Stock Analysis 股|Yahoo Finance 股|Investing.com 显示|日变化|主源 RVOL|API RVOL|
|---|---|---:|---:|---:|---:|---:|---:|
|NVDA 2026-11-20|143.52 / 143.73 / 124.50 / 125.53|633,418,432|633,418,400|633.42M|-14.01%|2.4364|2.4364|
|AAPL 2026-11-24|348.06 / 354.40 / 345.88 / 354.07|41,270,446|41,270,400|41.27M|+1.43%|0.8164|0.8164|
|KO 2026-11-23|94.60 / 96.53 / 94.60 / 95.88|30,114,390|30,114,400|30.11M|-1.14%|1.5624|1.5625|
|SPY 2026-11-20|713.56 / 718.29 / 686.75 / 689.81|151,413,318|151,413,300|151.41M|-3.64%|2.8888|2.8888|
|QQQ 2026-11-20|638.84 / 643.28 / 606.23 / 608.45|134,753,507|134,753,500|134.75M|-5.67%|2.5961|2.5961|

NVDA 11 月 23 日与 27 日也核对三站 OHLC。三个底表均显示 11 月 27 日收 150.49。当天 Stock Analysis 显示 185,290,234 股，Yahoo 为 185,759,600 股，Investing.com 为 185.76M。前两站相差 469,366 股，相对主源 0.2533%。差异原因未确认。个别扩展案例同样存在开盘价一分差异与成交量差异。AAPL 11 月 20 日 Stock Analysis 为 352.87，Investing.com 为 352.86。扩展窗逐行三站完整对账未覆盖所有字段及基准日。

## 支持案例与反例

|标的|支持案例|反例或限制|
|---|---|---|
|NVDA|11/20 −14.01% / 2.44×，11/23 +31.48% / 2.72×，相似的异常量可伴随相反方向。|11/27 +0.80% / 0.53×（半日），日线上涨与当月截至观察日下跌同时存在。|
|AAPL|11/24 +1.43% / 0.82×，收盘继续抬高而成交量较前一日下降。|11/23 +1.90% / 1.18×，前一天的上行伴随高于基准的量。|
|KO|11/23 −1.14% / 1.56×，股数低于 AAPL 11/24，RVOL 反而更高。|11/20 +0.94% / 1.38×，较高 RVOL 也可伴随上涨。|
|SPY|11/20 −3.64% / 2.89×，放量可伴随下跌。|11/23 +4.71% / 1.51×，相反方向。感恩节周总量与估算小时量皆下降。|
|QQQ|11/20 −5.67% / 2.60×，同一日股指 ETF 和个股放量下跌。|11/27 +2.69% / 0.56×（半日），基本收复 11/23 反弹高位。|

同一交易日的 NVDA、SPY、QQQ 可受共同驱动，不能作为三个独立统计观察。选例为回顾性教学目的，未计算市场总体胜率、收益或因果效应。

## 可复算中间量

- NVDA 前 20 日均量从 259,982,126.10（11/20）变为 287,643,559.45（11/23）。差额 27,661,433.35 股，正好是新旧窗口总量差除以 20。11/27 主源 RVOL 约 0.528，API 为 0.529。
- NVDA 保留率 = (150.49 − 125.53) / (165.05 − 125.53) = 63.1579%。QQQ 用相同日期，(650.99 − 608.45) / (651.03 − 608.45) = 99.9061%。使用收盘与美元分子、分母。
- 前一周为 11/16–20，5 × 6.5 = 32.5 小时。感恩节周有 11/23、24、25 三个整日及 11/27 半日，3 × 6.5 + 3.5 = 23 小时。日量汇总再除以计划时长是估算，未获取逐小时数据或确认供应商精确覆盖范围。[NYSE](https://www.nyse.com/trade/hours-calendars) · [Nasdaq](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-69)

|标的|两周总量（百万股）|两周日均（百万股）|两周估计每小时（百万股）|11/27 日涨跌|截至 11/27 月变化|
|---|---:|---:|---:|---:|---:|
|NVDA|2046.96 / 1720.68|409.39 / 430.17|62.98 / 74.81|+0.80%|-26.46%|
|AAPL|243.51 / 176.83|48.70 / 44.21|7.49 / 7.69|+0.83%|+4.04%|
|KO|103.87 / 85.94|20.77 / 21.49|3.20 / 3.74|-0.19%|+3.53%|
|SPY|420.76 / 266.18|84.15 / 66.55|12.95 / 11.57|+1.62%|-3.63%|
|QQQ|350.64 / 260.51|70.13 / 65.13|10.79 / 11.33|+2.69%|-5.72%|

## 公开来源定位

以核心事件日期查表，对应日频 OHLCV。11 月 30 日核验时 Yahoo 个别直接打开返回 429，以下案例使用可读取的搜索索引历史表行复核。Investing.com 的显示精度不能用于验证逐股相等。

|标的|Stock Analysis|Yahoo Finance|Investing.com|
|---|---|---|---|
|NVDA|[日行情](https://stockanalysis.com/stocks/nvda/history/)|[Historical Prices](https://finance.yahoo.com/quote/NVDA/history/)|[Historical Data](https://www.investing.com/equities/nvidia-corp-historical-data)|
|AAPL|[日行情](https://stockanalysis.com/stocks/aapl/history/)|[Historical Prices](https://finance.yahoo.com/quote/AAPL/history/)|[Historical Data](https://www.investing.com/equities/apple-computer-inc-historical-data)|
|KO|[日行情](https://stockanalysis.com/stocks/ko/history/)|[Historical Prices](https://finance.yahoo.com/quote/KO/history/)|[Historical Data](https://www.investing.com/equities/coca-cola-co-historical-data)|
|SPY|[日行情](https://stockanalysis.com/etf/spy/history/)|[Historical Prices](https://finance.yahoo.com/quote/SPY/history/)|[Historical Data](https://www.investing.com/etfs/spdr-s-p-500-historical-data)|
|QQQ|[日行情](https://stockanalysis.com/etf/qqq/history/)|[Historical Prices](https://finance.yahoo.com/quote/QQQ/history/)|[Historical Data](https://www.investing.com/etfs/powershares-qqqq-historical-data)|

长期研究可检验 20、60、120、250 个交易日后的变化。届时需要事先定义事件、匹配对照、按时间留出验证集，处理重叠窗口和跨标的相关性，并记录实际可用的事件数。当前课件使用真实市场的回顾性对照，不包含长期策略回测。
