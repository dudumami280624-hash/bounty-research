# Lesson 08 — verified research checkpoint

Source: Lee & Swaminathan (2000), https://www.lsvasset.com/pdf/research-papers/Price-Momentum-Trad-Vol-2000.pdf, PDF pages 1–9, journal pp. 2017–2025, Sections II–III and Table I. Inspected text, not full 53-page visual audit.

The study uses daily share turnover (shares traded / outstanding shares), averaged over formation periods, not our prior-20-session RVOL. NYSE/AMEX sample 1965–1995; ten return groups intersect three turnover groups. Forward portfolio horizons 3/6/9/12 months and five years. Table I uses autocorrelation correction for annual event-time returns. These findings cannot establish a daily RVOL rule.

Original teaching point: Before borrowing a conclusion, make sure you're measuring the same thing. A volume spike and a high-turnover stock are not the same thing.

Fixed research bins (nonoverlapping): RVOL <=1; >1 and <1.5; >=1.5 and <2; >=2. Baseline excludes event session. Preserve 20/60/120/250-session horizons, matched controls, chronological holdout and dependence-aware inference. Distinct ticker-date events do not imply independent observations. No fixed sample quota; owner decision supersedes earlier target. No empirical performance claimed.

Pending: remaining paper sections and tables, independent OHLCV reconciliation, real historical sample run, final image corrections and bilingual article integration. No published or LOCKED material changed.


## Three-source reconciliation — NVDA
2026-11-20 close 125.53, volume approximately 633.42M; 2026-11-23 close 165.05, volume approximately 782.59M; 2026-11-27 close 150.49 across all three sources. Nov 27 Stock Analysis 185290234 versus Yahoo 185759600 versus Investing.com 185.76M (rounded). Difference 469366 shares, about 0.2533% of Stock Analysis volume; cause unknown. Investing.com also displays one-cent open differences on selected dates; do not silently harmonize. Use Stock Analysis as calculation baseline. Sources: https://stockanalysis.com/stocks/nvda/history/ ; https://finance.yahoo.com/quote/NVDA/history/ ; https://www.investing.com/equities/nvidia-corp-historical-data?symbol=NVDA .
Publisher abstract independently checked: Lee and Swaminathan (2000), DOI 10.1111/0022-1082.00280, reports turnover-related differences in momentum persistence and five-year reversals. This does not validate a daily RVOL trading rule. Full remaining tables not yet audited.
Original observation: NVDA retained about 63.16% of its Nov20-to-Nov23 close-to-close gain by Nov27: (150.49-125.53)/(165.05-125.53). This is a retrospective descriptive metric, not a forecasting signal.

## 2026-12-01 — exploratory artifact reuse (not three-source validated)
Actual local calculation on previously downloaded artifact 15329260100, 2500 daily rows, five tickers, Twelve Data. Prior 20 sessions excluding event day define RVOL; forward close/close returns exclude dividends and costs. Counts and arithmetic mean percentages by horizon 20/60/120/250:
- RVOL <=1: 1387/1274/1068/677; 1.6752/5.7180/13.6163/27.6153.
- >1 and <1.5: 743/668/595/370; 1.2661/5.2854/11.7762/24.0827.
- >=1.5 and <2: 122/111/98/73; 1.0235/7.0330/17.9902/28.1276.
- >=2: 48/47/39/30; 4.2377/10.6680/21.0716/32.7609.
Unmatched descriptive sample, overlapping horizons, selected tickers, no holdout, no inference or trading performance claim. Horizon-specific right censoring. Not a replacement for Stock Analysis primary data. NVDA Nov 27 artifact RVOL 0.52926, so earlier hypothetical 1.5 cutoff example is not representative of this actual session. AAPL Nov20 RVOL 1.691621; Nov27 0.440088 (shortened session). 
Original teaching card: A bigger average return is not proof of a better signal. Before comparing volume groups, ask whether the stocks, dates, prior trends and available follow-up are comparable. Exercise: Why do 48 high-volume observations at 20 sessions become 30 at 250 sessions? Answer: the dataset ends before some outcomes can be observed; missing outcomes are not losses or zero returns. 中文：较高的平均收益不等于更有效的信号。先检查标的、日期、前期趋势和可观察期限是否可比。练习：为何高量组20日有48个样本而250日仅30个？因为数据截止导致部分结果不可观察，不能当作亏损或零收益。
International extension candidate: https://sites.uwasa.fi/mfjuva/wp-content/blogs.dir/4/files/sites/231/2025/02/MJ0p1a4fk7lfg1h65i61du41mm5lt14.pdf page 277, methods excerpt inspected: monthly share turnover averaged over six months, independent volume and return sorts, one-month gap and overlapping portfolios. Not daily RVOL; full results not audited. Next: matched controls, calendar and corporate-action checks, three-source reconciliation, formal screenshots.
