# Lesson 08｜第 6 节配图与来源复核

复核日期 2026-11-30，交易日期按美东时间。图 06 使用历史表的 Close，按交易日等距绘制。所有图值用未四舍五入的中间结果，从 [逐日计算记录](evidence/Retention_Path.csv) 复算。11 月 23 日为两个序列共同的 100% 起点，11 月 26 日休市，11 月 27 日在 13:00 ET 提前收市。该图只描述已发生的价格路径。[NYSE 交易日历](https://www.nyse.com/trade/hours-calendars) · [Nasdaq 通知](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-69)

| 标的 | 11/20 起点 | 11/23 反弹收盘 | 11/24 收盘 · 保留率 | 11/25 收盘 · 保留率 | 11/27 收盘 · 保留率 |
|---|---:|---:|---:|---:|---:|
| NVDA | $125.53 | $165.05 | $155.38 · 75.53% | $149.30 · 60.15% | $150.49 · 63.16% |
| QQQ | $608.45 | $651.03 | $638.10 · 69.63% | $633.93 · 59.84% | $650.99 · 99.91% |

三源历史表显示一致的十个收盘价。Stock Analysis 与 Investing.com 使用直接打开的历史表，Yahoo Finance 使用可读取的搜索索引历史表。第 6 条中英文独立帖并列 NVDA、QQQ 行情，配图改为图 06。第 7 条两种语言同时附 NVDA 行情与锚定研究。[Stock Analysis NVDA](https://stockanalysis.com/stocks/nvda/history/) · [Stock Analysis QQQ](https://stockanalysis.com/etf/qqq/history/) · [Yahoo NVDA](https://finance.yahoo.com/quote/NVDA/history/) · [Yahoo QQQ](https://finance.yahoo.com/quote/QQQ/history/) · [Investing.com NVDA](https://www.investing.com/equities/nvidia-corp-historical-data) · [Investing.com QQQ](https://www.investing.com/etfs/powershares-qqqq-historical-data)

- QQQ 11 月 24 日三源均为开 $640.04、高 $648.00、低 $631.15、收 $638.10，较前收 $651.03 跌 1.9861%。三源成交量分别为 57,682,101 股、57,682,100 股及 57.68M。以主源前 20 个已收盘交易日总量 1,194,853,506 ÷ 20 为分母，RVOL 为 0.965509×。保留一股显示差。详见 [计算核验](Calculation_Trace.md)。
- NVDA 11 月 27 日三源收盘同为 $150.49。Stock Analysis 为 185,290,234 股，Yahoo 为 185,759,600 股，Investing.com 显示 185.76M。前两源相差 469,366 股，以主源为基准差 0.2533%。差异成因未确认。三源显示一致无法证明底层数据商相互独立。全样本覆盖边界见 [数据核验](Data_Verification.md)。
- 直接回读 EDGAR 文件索引与 Item 5.02。董事会 11 月 22 日批准黄仁勋恢复职务，立即生效。索引的 Accepted 字段为 2026-11-23 08:57:54，早于 09:30 ET 常规开盘。NVDA 由 $125.53 高开至 $167.04，随后收 $165.05，跳空 +$41.51，盘中 −$1.99。另核对 NVIDIA 经 GlobeNewswire 发布的原始新闻稿，页面标注 11 月 23 日美东 08:55。它早于 EDGAR 接收，是本课已核实的最早公开发布记录。是否更早发布仍缺证据。开盘跳空用于描述价格时序。缺少公告前后可比的盘前分钟行情、同期消息时序及独立对照，现有记录无法估计复任消息的独立价格贡献。[NVIDIA 原始新闻稿](https://www.globenewswire.com/news-release/2026/11/23/3408381/0/en/NVIDIA-Board-Reinstates-Jensen-Huang-as-President-CEO-and-Board-Director.html)[EDGAR 索引](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/0001045810-26-000090-index.htm) · [8-K 正文](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm)

## 五篇正式论文与正文的对应

| 正文 | 原文定位与核验结果 | 支持范围 |
|---|---|---|
| §2 Karpoff（1987） | Table 1 汇总成交量与无符号价格变化幅度的研究。有关股票有符号量价关系的证据另列。 | 记录同期关联。两天 NVDA 对照说明成交量无法单独确定后续方向。[期刊正文](https://www.researchgate.net/publication/227406040_The_Relation_Between_Price_Changes_and_Trading_Volume_A_Survey) |
| §3 Lee 与 Swaminathan（2000） | Table II，形成期与持有期均为六个月时，高、低换手组的赢家减输家月均差分别为 1.46% 和 0.54%，论文报告未舍入差为 0.91 个百分点。作者指出首年高换手赢家通常落后于低换手赢家。 | 两种比较对象不同。形成期平均日换手率与本课前 20 日 RVOL 的分母和研究窗口不同。[期刊 PDF](https://www.lsvasset.com/pdf/research-papers/Price-Momentum-Trad-Vol-2000.pdf) |
| §7 Tversky 与 Kahneman（1974） | Adjustment and Anchoring 中，任意起始数为 10 和 65，两组中位估计为 25 和 45。 | 实验测量数值估计。课堂遮挡起始价格的读图练习用于自查判断。[Science 正文扫描](https://web.stanford.edu/~jlmcc/Presentations/tversky_kahneman_1974.pdf) |
| §7 Kahneman 与 Tversky（1979） | Table I，Problem 3 与 3′ 的多数选择随收益与损失符号翻转。 | 涉及假设情景下的风险选择，无法据此识别某根量柱背后的参与者动机。[Econometrica 正文](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf) |
| §7–8 Nickerson（1998） | 综述 Wason 选牌任务，核对了为何需要检查能构成反例的牌，以及现实语境与任务解释对选择的影响。 | 本课把寻找反证转化为事前规则。综述没有测试本课框架的预测效力。[期刊正文](https://pages.ucsd.edu/~mckenzie/nickersonConfirmationBias.pdf) |

本轮核对了引用所依赖的原文段落及表格。六事件回放的六个结果同为上涨，样本无法判断 50% 条件有无额外预测价值。课件保留该结果及五步框架的教学定位。
