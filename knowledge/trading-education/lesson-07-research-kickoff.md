# Lesson 07 — Support and Resistance: research kickoff
Date: 2026-11-29. Status: research draft, not publication-ready.
## Sources consulted
- Carol Osler (2000), Support for Resistance: Technical Analysis and Intraday Exchange Rates, New York Fed Economic Policy Review 6(2), pp. 53–68, abstract and conclusion: https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html . Six FX firms, three currency pairs, 1996–98; published levels predicted intraday interruptions relative to arbitrary levels, with heterogeneous results. Published strength ratings were not useful in this sample (Table 12, p. 64). Not evidence of daily equity profitability.
- Carol Osler (2001), Currency Orders and Exchange-Rate Dynamics, Staff Report 125, abstract: https://www.newyorkfed.org/research/staff_reports/sr125 . Order clustering at round numbers at a large FX bank provides a possible microstructure explanation. Do not infer actual buyer intent from equity OHLC alone.
- Fidelity Trading Strategy Desk, Support and resistance: https://www.fidelity.com/learning-center/trading-investing/technical-analysis/support-and-resistance . Conventional supply/demand and role reversal explanations; role reversal is a hypothesis to test, not a guaranteed outcome.
## Original knowledge card
A price level can be useful without telling you how strong the next reaction will be. Separate the formation of a swing, its confirmation, a later encounter with its price area, and the outcome of that encounter. A retest adds observations; it does not insure the level against failure.
Discussion: Would you trust a level after one successful retest? What evidence would change your mind?
## Proposed validation plan (not executed)
Define candidate levels from completed five-bar swings, available only at confirmation close. Compare exact levels and preregistered volatility-scaled zones separately. Define first subsequent retest after departure, bounce, closing failure, unresolved and gap-through; freeze boundaries before observing outcomes. Compare matched arbitrary levels conditional on trend, volatility, distance and instrument; prevent look-ahead and overlapping event duplication. Examine 20/60/120/250-session outcomes separately. Maintain project target of 20,000 distinct eligible signals, no quota relaxation. Repeated touches versus exhaustion and role reversal remain open hypotheses.
## Course sequence
Support and resistance definitions; swing-derived candidate levels; zones; retests; repeated touches; failures; role reversal; closing vs intraday breaks; volume; multi-timeframe context; anchoring; examples and counterexamples; checklist and exercise. Full Article first, then V2.0 short posts.
## Inherited case
NVDA Nov 12 low 148.80, Nov 20 low 124.50, Nov 27 close 150.49; arithmetic decline 16.33%, recovery 20.88%. Course data inherited from owner-provided screenshots/prior lesson, not newly independently checked. No new chart, market download or completed backtest in this checkpoint. Do not call Nov 20 retest verified without evidence. Preserve historical lessons.


## 2026-11-29 — first screenshot and literature review
Owner supplied five TradingView daily screenshots, visually accepted for study, indicative feed. Latest close visible: NVDA 150.49, AAPL 358.54, KO 97.40, SPY 728.32, QQQ 650.99. Screenshot IDs respectively file_000000007b908211b3f5c340c3e344d2, file_0000000069808211b000119ea4ca5755, file_000000009a348211a0361d4f9728b238, file_00000000e5088207af013011f1f60970, file_00000000bae4820787ab38ec3dda3f02. No screenshot bytes committed. Historical exact NVDA lows inherited from earlier owner data; not visible as exact values in latest screenshot. Calculations: (124.50/148.80-1)*100 = -16.33%; (150.49/124.50-1)*100 = 20.88%. Visual candidate areas only: AAPL 330–340, KO 86–90, SPY 725–735, QQQ 740–750. Not preregistered historical tests or proven role reversals.
### Actual web literature retrieval
- Scientific Reports (2014), Memory effects in stock price dynamics: evidences of technical trading, discussion and supports/resistances sections, https://www.nature.com/articles/srep04487 ; London stock sample, conditional bounce frequency increased with previous bounces versus shuffled/random comparisons.
- Chung and Bellotti (2021), abstract, https://arxiv.org/abs/2101.07410 ; intraday prior bounce count association and temporal decay. Do not generalize to daily US equity returns.
- Osler (2000), results/Table 8, https://support-and-resistance.technicalanalysis.org.uk/Osler2000.pdf ; published FX levels 60.8% bounce vs artificial levels 56.2%, difference 4.6 percentage points, not profitability.
- Automatic identification and evaluation of Fibonacci retracements, abstract, https://doi.org/10.1016/j.eswa.2021.115893 ; wider zones associated with more detected bounces, not necessarily profitable. Freeze zone widths before outcome; compare matched random zones of same width.
### Original teaching insight
A bounce is not proof that your line mattered. A wider zone can make a chart look more convincing without making a forecast more useful. Test against an equally wide control and keep failed levels visible.
### Next test design
Compare touch count conditional on age, trend and volatility; separate bounce count from mere touch count and distinguish repeated sessions in one encounter from independent encounters. Classify support break, reclaim, underside retest and rejection separately; absent retest is unresolved, not successful role reversal. Use predeclared horizons and boundaries; no completed backtest, independent data download or annotated charts in this checkpoint.


## Second research checkpoint — conditional support states and comparative chart observations
Sources retrieved: Fidelity Trading Strategy Desk, https://www.fidelity.com/learning-center/trading-investing/technical-analysis/support-and-resistance (role reversal and psychology sections); Chung and Bellotti, 2021 preprint abstract, https://arxiv.org/abs/2101.07410 (past bounce count association and temporal decay in intraday series). Neither establishes a universal daily-equity rule.
Owner chart visual observations (retrospective approximate regions, not precise OHLC validation): KO March–April near 74–76 repeated recovery; AAPL September–October near 330 recovery in rising context; NVDA earlier 148.80 low subsequently breached, inherited 124.50 low; SPY 725–735 break and approach, role reversal unresolved; QQQ October exceeded June high region around 740–750 then returned below, failed-break candidate only. Do not infer order flow or actual investor intentions from candles.
### Original teaching state framework V1.0 (proposed, not statistically validated)
Candidate -> encounter/retest -> observed hold, failure, or unresolved. A hold may subsequently fail on a distinct encounter. Gap-through is a separate failure pathway. A broken support is only candidate resistance; subsequent underside encounter and rejection can provide evidence, reclaim is an alternative, no encounter remains unresolved. Retain earlier classifications with timestamps; do not redraw zones retrospectively. Distinguish touches from independent encounters and completed bounces.
### Proposed reproducible pilot
Use completed five-bar low/high at confirmation close as anchor. Compare exact reference, 0.5 ATR(14) and 1 ATR(14) symmetric half-widths, frozen using confirmation-date ATR; these are experimental choices, not optimal parameters. Require departure before counting a distinct re-entry. For daily close-based outcome use first close outside entry zone: expected side = observed hold, opposite side = failure, neither within 20 sessions = unresolved. Handle gap-through separately and do not infer intrabar order from daily OHLC. Report 20/60/120/250-session returns and structural outcomes separately; compare matched levels with same width, volatility, trend, distance and age; use chronological holdout and deduplicate overlapping events. No empirical test executed in this checkpoint; retain 20,000 distinct eligible signals project target.
### Original bilingual teaching card
A support level is not a permanent label. It is an observation that needs updating. A level can hold today and fail tomorrow. The first observation was not necessarily wrong; the mistake is treating it as a promise about the next encounter.
支撑不是永久有效的标签，而是需要随市场行为更新的观察。今天守住，明天可能失守。之前的观察未必错误，错误在于把它当成下一次必然守住的承诺。


## Third checkpoint — role reversal, breakout and relative volume
SPY owner screenshot: close 728.32 within retrospectively estimated 725–735 former support candidate. Prior break and current approach do not establish resistance; subsequent rejection, reclaim or unresolved are alternatives. QQQ October return below prior high region remains a failed-break candidate, not a preregistered event. NVDA/SPY/QQQ November screenshots show visually elevated volume on some declining sessions; exact historical volume ratios not established.
### Proposed event definitions
Freeze zone [L,U] at confirmation. Resistance intraday excursion H>U with C<=U is not a closing breakout; C>U is a closing breakout, not proof of continuation. Subsequent C<L is a full-zone failure; return inside alone is re-entry. Support is symmetric. Track role reversal only after a break, departure and distinct encounter from the opposite side; distinguish rejection, reclaim and unresolved. Record event time and later outcome separately. Use only completed bars. Do not infer intraday order from OHLC.
### Relative volume pilot
RVOL = current completed daily volume / mean of preceding 20 completed daily volumes, excluding current bar. Experimental disjoint bins: <=1, >1 and <1.5, >=1.5. Missing/zero denominator or incompatible volume series excluded with reason. Match trend, volatility, liquidity and breakout direction; examine incremental information relative to price-only baseline. No threshold is validated or optimal. Preserve 20/60/120/250-session outcomes and 20,000 distinct eligible signal target.
### Executed synthetic logic checks (not market backtest)
Illustrative zone 98–100: H102 C99 => intraday excursion; H103 C102 => closing breakout; subsequent C97 => full-zone failure; C99 => re-entry, not automatically failure. Relative-volume boundary cases 1, 1.25, 1.5 and 2 assigned to disjoint bins. See checkpoint execution results. No new external source retrieval, historical data download, empirical volume test or chart annotation this round.
### Original bilingual knowledge card
A breakout tells you where price closed. It does not tell you where price will close next. Volume adds context, not certainty. What matters is whether the evidence still supports your interpretation after the market returns to the level.
突破告诉你价格收在哪里，却不能告诉你下一次会收在哪里。成交量提供背景，而不是确定性。真正重要的是，当价格重新回到该区域时，证据是否仍然支持你的判断。

Synthetic fixture checks executed in session: 8/8 passed; not production integration or empirical evidence.
