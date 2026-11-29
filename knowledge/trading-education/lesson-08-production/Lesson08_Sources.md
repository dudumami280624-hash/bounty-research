# 第 8 课｜来源与计算口径

| 来源 | 支撑的内容 | 核验范围 |
| --- | --- | --- |
| [Stock Analysis / S&P Global Market Intelligence](https://stockanalysis.com/stocks/nvda/history/) | NVDA 日、周、月 OHLCV，图 02、04、05 | 通过历史表核对并保留三个周期原始截图，保留实际用于计算的 TSV。价格使用 Close，非 Adj. Close。美元、成交股数。数据截点为美国交易日 2026-11-27 收盘。 |
| [Yahoo Finance](https://finance.yahoo.com/quote/NVDA/history/) | NVDA 日线独立交叉核验 | 11 月 19、20、23、24、25、27 日收盘对上。本课使用 Stock Analysis 作为唯一计算口径。两来源成交量存在小幅差异，例如 11 月 27 日 185,290,234 对 185,759,600。 |
| [NYSE 交易日历](https://www.nyse.com/trade/hours-calendars) | 11 月 26 日休市，27 日美东 13:00 提前收盘 | 与历史行情表的交易日和收盘时间相符。 |
| [Karpoff, 1987](https://doi.org/10.2307/2330874) | 成交量与价格变化幅度关系的研究综述 | 核对出版记录及摘要。关联不能替代本课日线策略检验。 |
| [Lee & Swaminathan, 2000](https://doi.org/10.1111/0022-1082.00280) | 换手率与横截面动量的研究 | 核对期刊摘要。用的是不同研究口径，无法给本例相对成交量设交易门槛。 |
| [TradingView 相对成交量说明](https://www.tradingview.com/support/solutions/43000705489-relative-volume-at-time/) | 盘中可按同一时点比较累计量 | 核对官方说明。日线 20 日窗口为本课约定。 |
| [仓库量价知识卡](https://github.com/dudumami280624-hash/bounty-research/blob/memory/the-market-mind-daily/knowledge/trading-education/concepts/volume-001-price-volume-readings.md) | 候选教学命题及原教材定位 | 知识卡记录的机构吸筹归因、固定量能阈值和模式盈利能力保持待验证。 |

## 计算检查

| 观察 | 核对值 |
| --- | --- |
| 11 月 20 日 | 633,418,432 股 ÷ 259,982,126.10 股 = 2.43639×；125.53 ÷ 145.98 − 1 = −14.01% |
| 11 月 23 日 | 782,593,289 股 ÷ 287,643,559.45 股 = 2.72071×；165.05 ÷ 125.53 − 1 = +31.48% |
| 11 月 27 日相对两天 | 150.49 ÷ 165.05 − 1 = −8.82%；150.49 ÷ 125.53 − 1 = +19.88% |
| 11 月 16 日与 23 日当周 | 2,046,957,071 ÷ 5 ≈ 409.39M；1,720,679,052 ÷ 4 ≈ 430.17M。后一周含半日市。 |
| 9 月到 10 月月收盘 | 204.64 ÷ 228.38 − 1 = −10.39%；10 月完整量 2,255,136,201 股；11 月截至 27 日为 6,958,936,606 股。 |
