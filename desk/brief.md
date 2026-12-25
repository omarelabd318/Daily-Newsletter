# Desk brief, Friday, December 25, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-24 (14.82); Treasury yields to 2026-12-24 (10-year 5.04%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 133s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-10 EFIH results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 51.0
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 55 stocks, k 16.9%, median P/E 9.5; cheapest ENGC +116%, AMOC +100%, MASR +89%; dearest BTFH -61%, MOIN -62%, ARAB -75%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 55s (GitHub Actions). 
- **news**: ok in 126s (GitHub Actions). 
- **leads**: ok in 205s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 10 needed a retry.

## Since the last desk (2026-12-24, closes as of 2026-12-23)
- EGX sessions to cover: 2026-12-24. Flows still missing for: 2026-12-24 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,760.76 (-0.09%); EGX70 EWI 16,673.30 (+0.71%); USD/EGP 53.98 (-0.01%); Gold 21K 5,635.00 (+0.09%); Brent 88.22 (-2.68%); S&P 500 7,430.93 (+0.71%); Nasdaq 25,187.15 (+0.63%); Bitcoin 50,205.00 (+5.07%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): MFPC +3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - MFPC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 43, neither stretched nor washed out; the 50-day average crossed below the 200-day 2 sessions ago; momentum turned up today (MACD crossed its signal line).
    - ORAS: No clear trend: 6.9% below its 50-day average and 2.1% above the 200-day; RSI 44, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - AAPL: No clear trend: 0.0% above its 50-day average and 10.7% above the 200-day; RSI 53, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX SAIB (Societe Arabe Internationale de Banque) +19.8%; EGX MOIN (Mohandes Insurance) +7.4%; EGX INEG (Integrated Engineering Group) +7.1%; EGX AMER (Amer Group Holding) +6.8%; US MAAS (Maase) +18.9%; US MSTR (Strategy) +7.3%; US GNRC (Generac Holdings) +6.4%; US TPR (Tapestry) +5.8%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-24 (TradingView's closes; Mubasher's list refused), 186 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-24, 847 companies
US week and month: US companies worth $10bn or more (846)
EGX30 heatmap: 2026-12-24, 31 members
US heatmap: 2026-12-24, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-24
## SAIB +19.8%  Societe Arabe Internationale de Banque
- Wed 23 Dec | TradingView | Societe Arabe Internationale de Banque Market Cap – EGX:SAIB
  https://www.tradingview.com/symbols/EGX-SAIB/financials-market-cap/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MOIN +7.4%  Mohandes Insurance
- Thu 24 Dec | Yahoo Finance Australia | Mohandes Insurance Company (MOIN.CA) stock price, news, quote and history
  https://au.finance.yahoo.com/quote/MOIN.CA/sec-filing/
  (page: did not load (404))
- Thu 24 Dec | Yahoo! Finance Canada | Mohandes Insurance Company (MOIN.CA) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/MOIN.CA/sec-filing/
  (page: did not load (404))
- Wed 23 Dec | TradingView | Mohandes Insurance Co. Market Cap – EGX:MOIN
  https://www.tradingview.com/symbols/EGX-MOIN/financials-market-cap/
  > Current and historical market cap As of Dec 25, 2026, Mohandes Insurance Co. market cap is 6.52 B EGP. It moves with the MOIN stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Mohandes Insurance Co.
## INEG +7.1%  Integrated Engineering Group
- Thu 24 Dec | آراب فاينانس | Integrated Engineering’s 2nd capital increase tranche draws nearly 344-fold subscription
  https://www.arabfinance.com/en/news/newdetails/integrated-engineering-second-capital-increase-tranche-draws-nearly-344-fold-subscription
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMER +6.8%  Amer Group Holding
- Thu 24 Dec | آراب فاينانس | Amer Group approves ANC restructuring ahead of EGX listing
  https://www.arabfinance.com/en/news/newdetails/amer-group-approves-anc-restructuring-ahead-of-egx-listing
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | TradingView | Amer Group Holding Market Cap – EGX:AMER
  https://www.tradingview.com/symbols/EGX-AMER/financials-market-cap/
  > Current and historical market cap As of Dec 25, 2026, Amer Group Holding market cap is 3.19 B EGP. It moves with the AMER stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Amer Group Holding valuation.
## ICFC +3.6%  International Co. for Fertilizers & Chemicals
- Thu 24 Dec | TradingView | International Co. for Fertilizers & Chemicals Market Cap – EGX:ICFC
  https://www.tradingview.com/symbols/EGX-ICFC/financials-market-cap/
## CRST -3.5%  Creast mark For Contracting
- Wed 23 Dec | TradingView | Creast Mark For Contracting And Real Estate Development Market Cap – EGX:CRST
  https://www.tradingview.com/symbols/EGX-CRST/financials-market-cap/
## ZEOT -2.8%  Extracted Oils & Derivatives
- no headlines found
## AREH -2.6%  Egyptian Real Estate Group
- no headlines found
## SPIN -2.4%  Alexandria Spinning & Weaving
- Tue 22 Dec | TradingView | Alexandria Spinning & Weaving Market Cap – EGX:SPIN
  https://www.tradingview.com/symbols/EGX-SPIN/financials-market-cap/
## HBCO -2.2%  Heibco for Commercial Investments & Real Estate Development
- no headlines found

# US 2026-12-24
## MAAS +18.9%  Maase
- Thu 24 Dec | kalkine.ca | Maase (NASDAQ:MAAS) Surges 19% to $24.30, Lifting Its Market Value to $9.03 Billion
  https://kalkine.ca/news/technology/maase-nasdaqmaas-surges-19-to-2430-lifting-its-market-value-to-903-billion
  (page: did not load (403))
- Thu 24 Dec | Seeking Alpha | Maase gains 26%, extending strong monthly gains (MAAS)
  https://seekingalpha.com/news/4686652-maase-gains-26-exnteding-strong-monthly-gains
  (page: did not load (403))
- Thu 24 Dec | GuruFocus | Maase (MAAS) Stock Jumps 14.5% Today
  https://www.gurufocus.com/news/9270758/maase-maas-stock-jumps-145-today
  (page: did not load (403))
- Wed 23 Dec | GuruFocus | Maase (MAAS) Jumps 5.3%, GF Score 45/100
  https://www.gurufocus.com/news/9269594/maase-maas-jumps-53-gf-score-45100
  (page: did not load (403))
## MSTR +7.3%  Strategy
- Fri 25 Dec | TradingView | Key facts: Strategy sold shares; JPMorgan stake fell; 855,000 bitcoin about $22B below cost
  https://www.tradingview.com/news/tradingview:445278f2caaf8:0-key-facts-strategy-sold-shares-jpmorgan-stake-fell-855-000-bitcoin-about-22b-below-cost/
  > Key facts: Strategy sold shares; JPMorgan stake fell; 855,000 bitcoin about $22B below cost Less than 1 min read - Sold 10.9 million shares for $629.5 million, spent $68.3 million on bitcoin and repurchased preferred shares over one week.
- Fri 25 Dec | Stock Traders Daily | Price-Driven Insight from (YUMC) for Rule-Based Strategy
  https://news.stocktradersdaily.com/news_release/8/Price-Driven_Insight_from_YUMC_for_Rule-Based_Strategy_122426092602_1798165562.html
  > Long Term Observation for Yum China Holdings Inc. (YUMC) as of December 24, 2026 Support at 51.05 was not tested, the low stayed 1.42 points above it, and no resistance is currently defined in the Long Term array, a condition first seen on December 11.
- Fri 25 Dec | TOKENPOST | Strategy Shares Close Up 7.31% but Remain Below Daily Averages
  https://www.tokenpost.com/news/investing/82112
  > (MSTR) shares rose 7.31% to close at $65.90 on Thursday, although the gain left the stock below its 20-, 50- and 200-session exponential moving averages. The shares opened at $63.84 and moved between $62.51 and $66.33 during the Dec.
- Fri 25 Dec | The Cryptonomist | Strategy stock closes 7.31% higher at $65.90, still below all three daily EMAs
  https://en.cryptonomist.ch/2026/12/25/mstr-strategy-stock-gains-7-31-percent/
  > Strategy stock gained 7.31% vs the previous close, with reports published during the session linking the advance to Bitcoin’s rebound. The daily chart favors a bearish bias: MSTR sits below all three daily exponential averages despite positive signals on shorter timeframes.
## GNRC +6.4%  Generac Holdings
- Fri 25 Dec | MEXC | Why Is Generac (GNRC) Stock Up 6%? What the DOE Grid Proposal Means for Data Centers
  https://www.mexc.com/crypto-pulse/article/why-is-generac-gnrc-stock-up-6-what-the-doe-grid-proposal-means-for-data-centers-205113
  (page: did not load (403))
- Fri 25 Dec | Investing.com Nigeria | Dell, Generac among market cap stock movers on Thursday By Investing.com
  https://ng.investing.com/news/stock-market-news/dell-generac-among-market-cap-stock-movers-on-thursday-93CH-2876347
  (page: did not load (403))
- Thu 24 Dec | GuruFocus | Generac Holdings (GNRC) Up 6.4%, GF Value Says Overvalued
  https://www.gurufocus.com/news/9270897/generac-holdings-gnrc-up-64-gf-value-says-overvalued
  (page: did not load (403))
- Thu 24 Dec | Investing.com | Dell, Generac among market cap stock movers on Thursday
  https://www.investing.com/news/stock-market-news/dell-generac-among-market-cap-stock-movers-on-thursday-93CH-5104023
  (page: did not load (403))
## TPR +5.8%  Tapestry
- Thu 24 Dec | GuruFocus | Tapestry (TPR)'s True Value: Is It Overpriced? An In-Depth Exploration
  https://www.gurufocus.com/news/9270921/tapestry-tprs-true-value-is-it-overpriced-an-indepth-exploration
  (page: did not load (403))
- Thu 24 Dec | GuruFocus | Tapestry (TPR) Jumps 5.8%, GF Score 85/100
  https://www.gurufocus.com/news/9270892/tapestry-tpr-jumps-58-gf-score-85100
  (page: did not load (403))
- Thu 24 Dec | MarketWatch | Tapestry Inc. stock outperforms market on strong trading day
  https://www.marketwatch.com/data-news/tapestry-inc-stock-outperforms-market-on-strong-trading-day-e7da1467-58b630dd2103
  (page: did not load (401))
- Thu 24 Dec | kalkine.ca | Tapestry (NYSE:TPR) Climbs 6% to $129.87 Among S&P 500 Leaders in Christmas Eve Trade
  https://kalkine.ca/news/retail/tapestry-nysetpr-climbs-6-to-12987-among-sp-500-leaders-in-christmas-eve-trade
  (page: did not load (403))
## U +4.1%  Unity Software
- Thu 24 Dec | GuruFocus | Unity Software (U) Up 4.1%, GF Value Says Overvalued
  https://www.gurufocus.com/news/9270893/unity-software-u-up-41-gf-value-says-overvalued
- Thu 24 Dec | Yahoo Finance | Up 15% Over the Past Month, Here’s How to Play Unity Software Stock Now
  https://finance.yahoo.com/markets/stocks/articles/15-over-past-month-play-120603634.html
- Thu 24 Dec | Simply Wall St | Analyst Upgrades Might Change The Case For Investing In Unity Stock (U)
  https://simplywall.st/stocks/us/software/nyse-u/unity-software/news/analyst-upgrades-might-change-the-case-for-investing-in-unit
- Wed 23 Dec | Nasdaq | Is It Worth Investing in Unity Software (U) Based on Wall Street's Bullish Views?
  https://www.nasdaq.com/articles/it-worth-investing-unity-software-u-based-wall-streets-bullish-views-0
## SMTC -3.8%  Semtech
- Fri 25 Dec | Yahoo Finance | Can Semtech (SMTC) Sustain A Discount After Export Control Pressure?
  https://finance.yahoo.com/markets/stocks/articles/semtech-smtc-sustain-discount-export-081044778.html
- Thu 24 Dec | GuruFocus | Semtech (SMTC)'s True Worth: Is the Stock Really Overpriced? A Comprehensive Valuation Analysis
  https://www.gurufocus.com/news/9270976/semtech-smtcs-true-worth-is-the-stock-really-overpriced-a-comprehensive-valuation-analysis
- Thu 24 Dec | kalkine.com | Semtech (NASDAQ:SMTC) Stock Falls 4% After a Record $145 Million Data Center Quarter
  https://kalkine.com/news/technology/semtech-nasdaqsmtc-stock-falls-4-after-a-record-145-million-data-center-quarter
- Thu 24 Dec | Yahoo Finance | Semtech (SMTC) CES Showcase Puts Its Valuation Question Back In Focus
  https://finance.yahoo.com/markets/stocks/articles/semtech-smtc-ces-showcase-puts-160648970.html
## TSEM -3.7%  Tower Semiconductor
- Thu 24 Dec | kalkine.ca | Tower Semiconductor (NASDAQ:TSEM) Slips 4% to $133.07 as Fourth-Quarter Revenue Target Sits at $600 Million
  https://kalkine.ca/news/technology/tower-semiconductor-nasdaqtsem-slips-4-to-13307-as-fourth-quarter-revenue-target-sits-at-600-million
- Thu 24 Dec | kalkine.ca | Semtech (NASDAQ:SMTC) and Tower Semiconductor (NASDAQ:TSEM) Lead Chip Supplier Pullback in Christmas Eve Close
  https://kalkine.ca/news/general-news/semtech-nasdaqsmtc-and-tower-semiconductor-nasdaqtsem-lead-chip-supplier-pullback-in-christmas-eve-close
- Thu 24 Dec | kalkine.com | What Tower Semiconductor (NASDAQ:TSEM) Investors Should Know as Stock Falls 4% With $600 Million Q4 Outlook
  https://kalkine.com/news/technology/what-tower-semiconductor-nasdaqtsem-investors-should-know-as-stock-falls-4-with-600-million-q4-outlook
- Thu 24 Dec | MarketBeat | Tower Semiconductor (NASDAQ:TSEM) Stock Falls 2.3% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-tower-semiconductor-nasdaq-tsem-stock-falls-23-time-to-sell-2026-12-24/
## BEP -3.6%  Brookfield Renewable Partners
- Fri 25 Dec | AD HOC NEWS | Brookfield Renewable stock retains 10% after hydro portfolio deal
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/brookfield-renewable-stock-retains-10-prozent-after-hydro-portfolio-deal/70700681
- Thu 24 Dec | TradingView | Brookfield Renewable Partners LP 5.5 % Cum Red Perp Pfd Partnership Units A -Series 18- Reg S
  https://www.tradingview.com/symbols/TSX-BEPF.PR.R/etfs/
- Thu 24 Dec | GuruFocus | Brookfield Renewable Partners LP (BEP)'s True Worth: Is the Stock Modestly Overvalued?
  https://www.gurufocus.com/news/9270978/brookfield-renewable-partners-lp-beps-true-worth-is-the-stock-modestly-overvalued
- Thu 24 Dec | GuruFocus | Brookfield Renewable Partners (BEP) Falls 3.6%, GF Score 80/100
  https://www.gurufocus.com/news/9270901/brookfield-renewable-partners-bep-falls-36-gf-score-80100
## CRDO -2.9%  Credo Technology Group Holding
- Thu 24 Dec | The Globe and Mail | Credo Technology Appoints Richardson Director as Lam Resigns
  https://www.theglobeandmail.com/investing/markets/stocks/CRDO-Q/pressreleases/9432326/credo-technology-appoints-richardson-director-as-lam-resigns/
- Thu 24 Dec | TradingView | Credo Technology Group Holding Ltd Market Cap – NASDAQ:CRDO
  https://www.tradingview.com/symbols/NASDAQ-CRDO/financials-market-cap/
- Thu 24 Dec | Yahoo Finance | Credo Technology Group Holding (CRDO) Stock Looks Cheap Relative To Fair Value
  https://finance.yahoo.com/markets/stocks/articles/credo-technology-group-holding-crdo-170900562.html
- Thu 24 Dec | Yahoo Finance | What Makes Credo Technology (CRDO) a Compelling Opportunity?
  https://finance.yahoo.com/markets/stocks/articles/makes-credo-technology-crdo-compelling-164312911.html
## TER -2.7%  Teradyne
- Fri 25 Dec | Yahoo Finance | Teradyne (TER) Stock May Trade At A Premium On Robotics Profit News
  https://finance.yahoo.com/markets/stocks/articles/teradyne-ter-stock-may-trade-070906477.html
- Thu 24 Dec | MarketWatch | Teradyne Inc. stock underperforms Thursday when compared to competitors
  https://www.marketwatch.com/data-news/teradyne-inc-stock-underperforms-thursday-when-compared-to-competitors-903f35a3-58069281819f
- Thu 24 Dec | Simply Wall St | Teradyne (TER) Stock May Be Fully Priced As Robotics Growth Gains Attention
  https://simplywall.st/stocks/us/semiconductors/nasdaq-ter/teradyne/news/teradyne-ter-stock-may-be-fully-priced-as-robotics-growth-ga
- Thu 24 Dec | Yahoo Finance | Teradyne Expands Memory Test Portfolio: Can it Beat KLAC & COHU?
  https://finance.yahoo.com/technology/articles/teradyne-expands-memory-test-portfolio-135300051.html
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- Nothing dated in the calendar.

## Views
- due 2026-12-31: Brent stays below $100 through December 31 (open)
- due 2026-12-31: The Nasdaq trails the Dow through December 31 (open)
- due 2026-12-31: Palm Hills eases to EGP 10.20–10.80 by end of December (open)
    Views: nothing to change.

## Fair value
- Changed since the last run: FWRY -3% -> +10% (low -> low); MOIN new at -62%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.1, +116%), AMOC (P/E 4.1, +100%), MASR (P/E 4.6, +89%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, MCQE, PRDC, MTIE, ZMID, AMIA, VALU, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-25. Open each story before using it.
## COMI  (8 leads)
- Fri 25 Dec | موقع بصراحة الإخباري | «لمصر» تصل إلى 6 محافظات.. البنك التجاري الدولي وصناع الخير يطلقان المرحلة الخامسة لدعم صحة أطفال المدارس
  https://besraha.com/295890
  > «لمصر» تصل إلى 6 محافظات.. البنك التجاري الدولي وصناع الخير يطلقان المرحلة الخامسة لدعم صحة أطفال المدارس
- Fri 25 Dec | بنكي | حساب ويل سيفرز — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/savings/184
  > حساب توفير بالجنيه المصري، يناسب إدارة المدخرات مع مراعاة شريحة الرصيد المؤهلة وصافي العائد بعد الرسوم. - أقل مبلغ لفتح الحساب - 500,000 ج.م – 999,999 ج.م8% - 500,000 ج.م – 999,999 ج.م9.75% - 500,000 ج.م – 999,999 ج.م10.5% - 1,000,000 ج.م – 9,999,999 ج.م13% - 1,000,000 ج.م – 9,999,999 ج.م14%
- Thu 24 Dec | بوابة المصرف | بنك التعمير والإسكان يتصدّر ارتفاعات أسهم البنوك بالبورصة.. وCIB يتراجع
  https://www.almasraf.news/بنك-التعمير-والإسكان-يتصدّر-ارتفاعات-7/
  > تصدّر سهم بنك التعمير والإسكان ارتفاعات أسهم البنوك المدرجة بالبورصة المصرية، خلال مستهل تعاملات اليوم الاثنين، بعدما صعد بنسبة 0.63%. وسجل السهم مستوى 95.69 جنيه، عبر تداولات بلغت قيمتها 1.102 مليون جنيه، وبكمية تداول وصلت إلى 11.604 ألف سهم.
## TMGH  (3 leads)
- Fri 25 Dec | آراب فاينانس | طلعت مصطفى تحقق 86 مليار جنيه مبيعات عقارية وحجوزات
  https://www.arabfinance.com/ar/news/14768
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | مجلة البوصلة الاقتصادية | ارتفاع العقود المستقبلية لـ EGX30 و"طلعت مصطفى".. وانخفاض البنك التجاري الدولي اليوم
  https://alboslanews.com/أسواق-مال/ارتفاع-العقود-المستقبلية-لـ-egx30-وطلعت-مصطفى-وانخفاض-البنك-التجاري-الدولي-اليوم-432951
  > ارتفاع العقود المستقبلية لـ EGX30 و"طلعت مصطفى".. وانخفاض البنك التجاري الدولي اليوم الخميس 24 ديسمبر 2026 -03:30 أظهرت بيانات البورصة المصرية الخاصة بسوق المشتقات المالية اليوم الخميس 24 ديسمبر 2026، صعود العقود الآجلة لمؤشر EGX30.
- Wed 23 Dec | AD HOC NEWS | Talaat Moustafa Group stock: Noor City opens after 4.42bn US dollars
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/talaat-moustafa-group-stock-noor-city-opens-after-4-42bn-us-dollars/70698341
  > Talaat Moustafa Group's Noor City opened east of Cairo on December 20 after the developer invested 4.42 billion US dollars over four years, according to Forbes Middle East. Prime Minister Mostafa Madbouly inaugurated the project in Capital Gardens, east of Cairo.
## ETEL  (6 leads)
- Fri 25 Dec | مباشر | المصرية للاتصالات (ETEL) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/ETEL/profile/reports
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | TradingView | Telecom Egypt Market Cap – EGX:ETEL
  https://www.tradingview.com/symbols/EGX-ETEL/financials-market-cap/
  > Current and historical market cap As of Dec 25, 2026, Telecom Egypt market cap is 248.38 B EGP. It moves with the ETEL stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Telecom Egypt valuation.
- Thu 24 Dec | اليوم السابع | المصرية للاتصالات تسجل 82 ميجابت في الثانية لسرعة تنزيل الإنترنت خلال الربع الثالث
  https://m.youm7.com/amp/2026/12/24/المصرية-للاتصالات-تسجل-82-ميجابت-في-الثانية-لسرعة-تنزيل-الإنترنت/7667311
  > المصرية للاتصالات تسجل 82 ميجابت في الثانية لسرعة تنزيل الإنترنت خلال الربع الثالث [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
## SWDY  (2 leads)
- Thu 24 Dec | بوابة التكنولوجيا المالية | «السويدي إليكتريك» و«موفيون» الإيطالية تتفاوضان لتنفيذ منظومة مرورية ذكية في مصر تشمل التوسيع استخدام المدفوعات الإلكترونية وتقنيات النقل الذكي
  https://www.fintechgate.net/261069
  > المشروع يستهدف تطوير 4 طرق رئيسية باستثمارات 10 مليارات جنيه «السويدي إليكتريك» و«موفيون» الإيطالية تتفاوضان لتنفيذ منظومة مرورية ذكية في مصر تشمل التوسع في استخدام المدفوعات الإلكترونية وتقنيات النقل الذكي
- Wed 23 Dec | جريدة المال | السفير التركي بالقاهرة يرحب بتأسيس «السويدي إليكتريك» شركة في تركيا
  https://almalnews.com/2155872/السفير-التركي-بالقاهرة-يرحب-بتأسيس-«السويدي-إليكتريك»/
  > رحب صالح موطلو شن، السفير التركي لدى مصر، بقرار شركة السويدي إليكتريك تأسيس شركة في تركيا، معتبرًا الخطوة فرصة لتعزيز التعاون الاقتصادي والاستثماري بين القاهرة وأنقرة، وتوسيع مجالات الشراكة الصناعية بين الشركات المصرية والتركية.
## ORAS  (1 leads)
- Wed 23 Dec | آراب فاينانس | EFG Hermes concludes advisory on Orascom Construction’s combination with OCI
  https://www.arabfinance.com/en/news/newdetails/efg-hermes-concludes-advisory-on-orascom-construction-combination-with-oci
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (4 leads)
- Thu 24 Dec | CNBC عربية | فوري المصرية تحصل على موافقة مبدئية بإضافة "التخصيم" لنشاطها
  https://www.cnbcarabia.com/158689
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | جريدة المال | بحوث نعيم توصي بشراء سهم فوري بسعر مستهدف 22.50 جنيه
  https://almalnews.com/2155982/بحوث-نعيم-توصي-بشراء-سهم-فوري-بسعر/
  (page: only 37 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | Cryptonews.net | الرئيس التنفيذي لـ«كوينبيز»: لا تهديد فوري من التكنولوجيا الكمومية رغم «الإنذار الأحمر» داخليا
  https://cryptonews.net/ar/news/finance/33942852/
  > قبل يوم واحد، بدأت محفظة Coinbase في التحقق من وجود عملات بيتكوين متبقية في العناوين التي أجريت منها معاملات صادرة في الماضي. قد يؤدي الإنفاق من أحد العناوين إلى الكشف عن مفتاحه العام على سلسلة الكتل، لذا تطالب التطبيق المستخدمين بتحويل تلك العملات إلى عنوان جديد.
## ABUK  (8 leads)
- Fri 25 Dec | بوابة الأهرام | تغييرات هجومية في المقاولون العرب قبل لقاء أبوقير للأسمدة
  https://gate.ahram.org.eg/News/6039582.aspx
  (page: did not load (403))
- Thu 24 Dec | www.mltzm.com | موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم
  https://www.mltzm.com/29289
  > موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم شهدت الأسهم القيادية في البورصة المصرية تباينًا في أدائها خلال ختام تعاملات يوم الخميس، 24 ديسمبر 2026. تصدرت أسهم مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة وراية القابضة قائمة الارتفاعات.
- Thu 24 Dec | https://www.youlyou.com/ | موبكو وأبوقير للأسمدة يقودان ارتفاعات الأسهم الكبيرة بالبورصة اليوم
  https://www.youlyou.com/127980
  > 1- تصدر سهم مصر لإنتاج الأسمدة «موبكو» ارتفاعات الأسهم القيادية بالبورصة المصرية بنسبة 3.04% ليغلق عند 36.29 جنيه. 2- ارتفع سهم أبوقير للأسمدة والصناعات الكيماوية بنسبة 2.72% إلى 71.01 جنيه، تلاه سهم راية القابضة بارتفاع 2.41% إلى 5.94 جنيه. 3- سجل سهم إيديتا للصناعات الغذائية صعودا بنسبة 2.07% ليغلق عند 22.14 جنيه.
- Thu 24 Dec | بوابة أخبار اليوم الإلكترونية | أبوقير للأسمدة تستهدف 6.65 مليار جنيه أرباحًا قبل الضرائب في موازنة 2027
  https://akhbarelyom.com/news/newdetails/4928062/1/أبوقير-للأسمدة-تستهدف-665-مليار-جنيه-أرب
  > أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية، في إفصاح للبورصة المصرية اليوم، عن أبرز القرارات التي أقرها مجلس إدارتها خلال اجتماعه المنعقد أمس الأربعاء، وتصدّرها الاعتماد الإجماعي للإطار العام لمشروع الموازنة التخطيطية للعام المالي 2027، إلى جانب تغييرات في ملف مراجعة الحسابات.
- Thu 24 Dec | مصر تايمز | أبوقير للأسمدة تستهدف تحقيق إيرادات بقيمة 33.24 مليار جنيه خلال العام المالي 2027
  https://www.masrtimes.com/794284
- Thu 24 Dec | آراب فاينانس | Abu Qir Fertilizers targets EGP 6.65B in 2027 pre-tax profits
  https://www.arabfinance.com/en/news/newdetails/abu-qir-fertilizers-targets-pre-tax-profits-in-2027
- Thu 24 Dec | خبري نيوز | أكثر من 33.2 مليار جنيه إيرادات متوقعة في موازنة أبو قير للأسمدة للعام المالي 2027
  https://khabrynews.com/219674/
- Thu 24 Dec | مجلة البوصلة الاقتصادية | "أبوقير للأسمدة" تستهدف تسجيل أرباح بقيمة 6.6 مليار جنيه خلال 2027
  https://alboslanews.com/أسواق-مال/أبوقير-للأسمدة-تستهدف-تسجيل-أرباح-بقيمة-66-مليار-جنيه-خلال-2027-432909
## HRHO  (8 leads)
- Fri 25 Dec | followict | هل تتحقق توقعات «هيرميس» بشأن ارتفاع أسعار خدمات الاتصالات في عام 2027؟
  https://followict.news/هل-تتحقق-توقعات-هيرميس-بشأن-ارتفاع-أ/
  > تتوقع قراءة بحثية حديثة لشركة «إي إف جي هيرميس» إمكانية إقرار زيادات جديدة في أسعار خدمات الاتصالات بالسوق المصرية خلال عام 2027، استناداً إلى تبعات تحركات سعر الصرف في 2026 واستمرار ما وصفته بـ«النهج التنظيمي المرن» تجاه ضوابط التسعير. [Figures on the page: unaudited or preliminary; first half. Check which one each figure is.]
- Fri 25 Dec | المشهد اليمني | "أرتيكس" و"هيرميس" في الواجهة.. كيف حوّل الذكاء الاصطناعي الاختراقات إلى "جرائم مؤتمتة" بأوامر بسيطة؟
  https://www.almashhad.news/news/514577
  > "أرتيكس" و"هيرميس" في الواجهة.. كيف حوّل الذكاء الاصطناعي الاختراقات إلى "جرائم مؤتمتة" بأوامر بسيطة؟ سجلات "هيرميس" تكشف سباق السرعة لا التخفي أظهرت سجلات استعادها فريق سيمينيلي حول أداة "هيرميس" - وهي عميل ذكاء اصطناعي مفتوح المصدر أُطلق في أبريل لتنفيذ المهام بشكل مستقل - أن المهاجمين يفضلون السرعة على السرية.
- Fri 25 Dec | زاد الاردن الاخباري | هيرميس تتوقع موافقة تنظيمية على رفع أسعار الاتصالات في مصر خلال 2027
  https://www.jordanzad.com/index.php?page=article&id=784803
  > زاد الاردن الاخباري - رجّحت وحدة البحوث في شركة «إي إف جي هيرميس» أن يسمح الجهاز القومي لتنظيم الاتصالات في مصر بتعديل أسعار الخدمات بالزيادة خلال 2027، في ضوء تراجع قيمة الجنيه خلال العام الجاري وتزايد احتياجات الشركات لتمويل تطوير الشبكات. واستندت الشركة إلى تغير في سياسة التسعير منذ عام 2023.
## CLHO  (1 leads)
- Thu 24 Dec | TradingView | Cleopatra Hospital Company Market Cap – EGX:CLHO
  https://www.tradingview.com/symbols/EGX-CLHO/financials-market-cap/
  > Current and historical market cap As of Dec 25, 2026, Cleopatra Hospital Company market cap is 18.92 B EGP. It moves with the CLHO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Cleopatra Hospital Company valuation.
## JUFO  (7 leads)
- Fri 25 Dec | جهينة نيوز | جهينة نيوز تهنئ بعيد الميلاد المجيد
  https://johinanews.com/article/298478
  (page: only 45 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | جريدة المستقبل | زيادة 2 جنيه في أسعار عصائر جهينة وبيتي
  https://www.elmostaqbal.com/886353/زيادة-2-جنيه-في-أسعار-عصائر-جهينة-وبيتي/
  > أعلن حازم المنوفي، عضو شعبة المواد الغذائية بالاتحاد العام للغرف التجارية، عن ارتفاع أسعار عصائر جهينة وبيتي بواقع 2 جنيه في العبوة حجم 235 مل. وقال “المنوفي”، في تصريحات إعلامية، إن نسبة الزيادة في أسعار العصائر وصلت إلى 20%، ومشيرًا إلى أنه بدأ تطبيق الزيادة في الأسواق المحلية اعتبارًا من أمس الأربعاء.
- Wed 23 Dec | جريدة المال | زيادة جديدة في أسعار العصائر.. جهينة وبيتي ترفعان سعر عبوة 235 مل جنيهين
  https://almalnews.com/2155880/زيادة-جديدة-في-أسعار-العصائر-جهينة-وبيتي/
  > قال حازم المنوفي، عضو شعبة المواد الغذائية بالاتحاد العام للغرف التجارية، إن أسعار عبوات العصائر من علامتي «جهينة» و«بيتي» شهدت زيادة جديدة بنسبة 20%، اعتبارًا من اليوم الأربعاء، بواقع جنيهين للعبوة الواحدة سعة 235 مل.
## ALCN  (2 leads)
- Wed 23 Dec | بوابة دار المعارف | نتائج البحث عن : شركة الإسكندرية لتداول الحاويات والبضائع
  https://daralmaref.com/Search/شركة-الإسكندرية-لتداول-الحاويات-والبضائع-.aspx?from=body
  (page: did not load (403))
- Wed 23 Dec | اليوم السابع | صناع الخير وشركة الإسكندرية لتداول الحاويات تسلمان مراكب صيد وتوزعان عددا من البطاطين
  https://m.youm7.com/amp/2026/12/23/صناع-الخير-وشركة-الإسكندرية-لتداول-الحاويات-تسلمان-مراكب-صيد-وتوزعان/7665970
  > صناع الخير وشركة الإسكندرية لتداول الحاويات تسلمان مراكب صيد وتوزعان عددا من البطاطين
## MFPC  (2 leads)
- Thu 24 Dec | www.mltzm.com | موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم
  https://www.mltzm.com/29289
  > موبكو وأبوقير للأسمدة يحققان ارتفاعات قوية في الأسهم بالبورصة اليوم شهدت الأسهم القيادية في البورصة المصرية تباينًا في أدائها خلال ختام تعاملات يوم الخميس، 24 ديسمبر 2026. تصدرت أسهم مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة وراية القابضة قائمة الارتفاعات.
- Thu 24 Dec | https://www.youlyou.com/ | موبكو وأبوقير للأسمدة يقودان ارتفاعات الأسهم الكبيرة بالبورصة اليوم
  https://www.youlyou.com/127980
  > 1- تصدر سهم مصر لإنتاج الأسمدة «موبكو» ارتفاعات الأسهم القيادية بالبورصة المصرية بنسبة 3.04% ليغلق عند 36.29 جنيه. 2- ارتفع سهم أبوقير للأسمدة والصناعات الكيماوية بنسبة 2.72% إلى 71.01 جنيه، تلاه سهم راية القابضة بارتفاع 2.41% إلى 5.94 جنيه. 3- سجل سهم إيديتا للصناعات الغذائية صعودا بنسبة 2.07% ليغلق عند 22.14 جنيه.
## EAST  (1 leads)
- Wed 23 Dec | فيتو | الزمالك يتمسك بحقه في الحصول على نصف سعة المدرجات أمام الشرقية للدخان
  https://www.vetogate.com/5797353
  > الزمالك يتمسك بحقه في الحصول على نصف سعة المدرجات أمام الشرقية للدخان أكد مصدر مسؤول بنادي الزمالك أن إدارة القلعة البيضاء أبلغت اتحاد الكرة بتمسكها بالحصة المخصصة لجماهير الفريق خلال مواجهة الشرقية للدخان، المقرر إقامتها يوم 31 ديسمبر الجاري، على ستاد هيئة قناة السويس، ضمن منافسات بطولة كأس مصر.
## BQDC  (8 leads)
- Fri 25 Dec | إقرأ نيوز | بنك القاهرة يوضح إمكان الشراء بالبطاقة الافتراضية عبر القاهرة كاش
  https://www.iqraa.news/article/503935/
  > أوضح بنك القاهرة أن عملاءه يمكنهم الشراء عبر رقم البطاقة الافتراضية للمدفوعات الإلكترونية VCN من خلال محفظة «القاهرة كاش». وجاء التوضيح بعدما بحث كثير من العملاء عن مدى إتاحة هذه الخدمة داخل التطبيق بينما أكد البنك أن المحفظة بالفعل تدعم عمليات الشراء بهذا الرقم الافتراضي، إلى جانب مجموعة أخرى من الخدمات اليومية.
- Fri 25 Dec | فيتو | بنك القاهرة يوضح حقيقة الشراء باستخدام البطاقة الافتراضية عبر محفظة "القاهرة كاش"
  https://www.vetogate.com/5798516
  > بنك القاهرة يوضح حقيقة الشراء باستخدام البطاقة الافتراضية عبر محفظة "القاهرة كاش" يبحث عملاء بنك القاهرة عن إجابة حول إمكانية الشراء من رقم البطاقة الافتراضية للمدفوعات عبر الإنترنت عبر خدمات المحفظة كاش. وأوضح مسؤولون بنك القاهرة أن يمكن بالفعل في خدمات المحفظة إجراء عمليات شراء من خلال VCN (رقم البطاقة الافتراضية للمدفوعات عبر الإنترنت).
- Thu 24 Dec | بانكير | بنك القاهرة يقدم تمويل عضويات الأندية حتى 500 ألف جنيه بسداد يصل إلى 84 شهرًا
  https://www.banker.news/170390
  > بنك القاهرة يقدم تمويل عضويات الأندية حتى 500 ألف جنيه بسداد يصل إلى 84 شهرًا
## AMOC  (2 leads)
- Thu 24 Dec | آراب فاينانس | أموك تضاعف أرباحها وتحقق 3.474 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/أموك-تضاعف-أرباحها-وتحقق-3و474-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | جريدة المال | تعليم الإسكندرية يوقع شراكة لتطوير مدرسة أموك التطبيقية
  https://almalnews.com/2155929/تعليم-الإسكندرية-يوقع-شراكة-لتطوير-مدرسة-أموك/
  > وقّعت مديرية التربية والتعليم بالإسكندرية بروتوكول تعاون لتطوير وتشغيل مدرسة «أموك» للتكنولوجيا التطبيقية، بالشراكة مع شركة الإسكندرية للزيوت المعدنية «أموك» ومؤسسة مصر الخير، في إطار التوسع في مسارات التعليم الفني والتكنولوجي وربط مخرجات التعليم باحتياجات القطاعات الإنتاجية والصناعية.
## SKPC  (1 leads)
- Thu 24 Dec | TradingView | Sidi Kerir Petrochemicals Market Cap – EGX:SKPC
  https://www.tradingview.com/symbols/EGX-SKPC/financials-market-cap/
  > Current and historical market cap As of Dec 25, 2026, Sidi Kerir Petrochemicals market cap is 16.44 B EGP. It moves with the SKPC stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Sidi Kerir Petrochemicals valuation.
## EFID  (6 leads)
- Wed 23 Dec | Daily News Egypt | Edita, Future Foods sign toll manufacturing deal for rusks
  https://dailynewsegypt.com/2026/12/23/edita-future-foods-sign-toll-manufacturing-deal-for-rusks/
  > Edita Food Industries has signed a toll manufacturing agreement with Future Foods for Food Industries to produce salty snacks under its rusks segment, the company said on Tuesday. Future Foods is an Egyptian manufacturer of pretzels and baked salty snacks.
- Wed 23 Dec | القاهرة 24 | إيديتا للصناعات الغذائية توقع اتفاقية تصنيع لدى الغير مع فيوتشر فودز للصناعات الغذائية
  https://www.cairo24.com/2552673
  > إيديتا للصناعات الغذائية توقع اتفاقية تصنيع لدى الغير مع فيوتشر فودز للصناعات الغذائية أعلنت شركة إيديتا للصناعات الغذائية (EFID.CA)، وفقًا لإفصاح مرسل إلى البورصة المصرية، عن إبرام اتفاقية تصنيع لدى الغير مع شركة «فيوتشر فودز للصناعات الغذائية»، لإنتاج المقرمشات المالحة ضمن قطاع المقرمشات التابع لها.
- Wed 23 Dec | almotawwer.com | إيديتا تتوسع في سوق المقرمشات المالحة بشراكة تصنيع جديدة مع «فيوتشر فودز»
  https://almotawwer.com/companies-and-investments/338697/
  > تتجه شركات الصناعات الغذائية في مصر إلى تبني نماذج تشغيل أكثر مرونة لزيادة الطاقة الإنتاجية ومواكبة تغيرات الطلب الاستهلاكي، دون تحمل أعباء استثمارية ضخمة لإنشاء خطوط إنتاج جديدة، وهو ما يدفع نحو التوسع في اتفاقيات التصنيع لدى الغير والشراكات التشغيلية.
- Wed 23 Dec | almotawwer.com | «إيديتا» تتوسع في سوق المقرمشات باتفاقية تصنيع مع فيوتشر فودز لتعزيز الإنتاج والربحية
  https://almotawwer.com/makers-and-dealers/338677/
  > تتجه شركة إيديتا للصناعات الغذائية إلى تعزيز قدراتها الإنتاجية وتوسيع حضورها في سوق الوجبات الخفيفة، من خلال استراتيجية تقوم على تعظيم الاستفادة من الشراكات الصناعية وتلبية الطلب المتزايد على منتجاتها دون الحاجة إلى ضخ استثمارات رأسمالية إضافية كبيرة. [Figures on the page: consolidated; nine months. Check which one each figure is.]
- Wed 23 Dec | ايكونومي بلس | "إيديتا" توقع اتفاقية تصنيع لدى الغير لتوسيع إنتاج المقرمشات
  https://economyplusme.com/ar/news/35039
- Wed 23 Dec | جريدة المال | إيديتا توقع اتفاقية تصنيع مع فيوتشر فودز لتعزيز قدراتها الإنتاجية بقطاع المقرمشات
  https://almalnews.com/2155811/إيديتا-توقع-اتفاقية-تصنيع-مع-فيوتشر-فودز/
## AAPL  (8 leads)
- Thu 24 Dec | Yahoo Finance | Prediction: A $12,000 Investment in Apple Now Will Be Worth This Much by the End of 2027
  https://finance.yahoo.com/markets/stocks/articles/prediction-12-000-investment-apple-215702795.html
  > The consumer tech giant Apple (NASDAQ:AAPL) has had a fantastic year, up nearly 26% (as of Dec. 22), soundly beating the broader market and reclaiming its spot as the world's largest company by market cap. Apple has had an interesting past couple of years.
- Thu 24 Dec | GuruFocus | Yorkville Ives Keeps $400 Apple Stock Target, Sees $75 a Share in AI
  https://www.gurufocus.com/news/9270775/yorkville-ives-keeps-400-apple-stock-target-sees-75-a-share-in-ai?utm_source=yahoo_finance&utm_medium=syndication&utm_campaign=headlines&r=caf6fe0e0db70d936033da5461e60141
  (page: did not load (403))
- Thu 24 Dec | Yahoo Finance | Nvidia's Jensen Huang lost the crown as Apple's boring business keeps printing money
  https://finance.yahoo.com/markets/stocks/article/nvidias-jensen-huang-lost-the-crown-as-apples-boring-business-keeps-printing-money-144500356.html
  > Apple (AAPL) made boring sexy again this year. The company will finish as the world's most valuable business in 13 of the past 15 years, according to Wolf Financial. Apple sells iPhones, Macs, and services. Nvidia briefly knocked Apple off the most valuable throne in 2025.
## MSFT  (8 leads)
- Fri 25 Dec | The Globe and Mail | 3 Ways a 78-Year-Old Can Cut the Risk in $800,000 of Microsoft Bought in 1996 Without Selling It and Handing the Kids a Tax Bill the Step-Up Would Have Erased
  https://www.theglobeandmail.com/investing/markets/stocks/MSFT/pressreleases/9435916/3-ways-a-78-year-old-can-cut-the-risk-in-800000-of-microsoft-bought-in-1996-without-selling-it-and-handing-the-kids-a-tax-bill-the-step-up-would
  > 3 Ways a 78-Year-Old Can Cut the Risk in $800,000 of Microsoft Bought in 1996 Without Selling It and Handing the Kids a Tax Bill the Step-Up Would Have Erased - Selling $800,000 of Microsoft today would cost a 78-year-old about $143,000 in federal tax, while heirs who sell after her death owe almost nothing.
- Fri 25 Dec | Trefis | 7 Green Days In A Row: Microsoft Stock Is Up 11%
  https://www.trefis.com/stock/msft/articles/638608/7-green-days-in-a-row-microsoft-stock-is-up-11/2026-12-25
  > 7 Green Days In A Row: Microsoft Stock Is Up 11% Shares of Microsoft (MSFT) have closed higher in each of the last 7 sessions, a cumulative gain of 10.5%. That added about $329.3 billion to the company’s market value, which now stands at about $3.47 trillion.
- Fri 25 Dec | CEOWORLD magazine | Satya Nadella: Microsoft CEO Pay Fell to $90.63 Million as Cash Incentives Rose.
  https://ceoworld.biz/2026/12/25/satya-nadella-microsoft-ceo-pay-fell-to-90-63-million-as-cash-incentives-rose/
  > A $6.67 million decline in reported stock awards outweighed a larger annual cash incentive, exposing a difference between the figures shareholders use to evaluate pay. Microsoft CEO pay fell 6.1 percent to $90.63 million in the fiscal year ended June 30, 2026.
## NVDA  (8 leads)
- Fri 25 Dec | The Motley Fool | Nvidia and Micron Can't Make AI Chips Without These 2 Growth Stocks. Here's Why They Could Soar in 2027.
  https://www.fool.com/investing/2026/12/25/nvidia-and-micron-can-t-make-ai-chips-without-these-2-growth-stocks-here-s-why-they-could-soar-in-2027/
  > An artificial intelligence (AI) chip that leaves the factory with a tiny flaw is an expensive paperweight. Before a graphics processor from Nvidia (NVDA +0.72%) or a stack of high-bandwidth memory (HBM) from Micron Technology (MU -1.41%) can ship, it has to be checked repeatedly for defects.
- Fri 25 Dec | Yahoo Finance | Nvidia Stock Cut Puts AI Data Center Financing In Focus
  https://finance.yahoo.com/technology/ai/articles/nvidia-stock-cut-puts-ai-100701480.html
  > Nvidia's credit rating cut has thrown a spotlight on something investors rarely read about in earnings slides, the quiet web of guarantees and vendor financing that helps power AI data centers and neocloud infrastructure. Those contingent promises can become very real risks or support levers.
- Fri 25 Dec | Yahoo Finance | NVIDIA Stock And 2 AI Infrastructure Picks For Data Center Growth
  https://finance.yahoo.com/technology/ai/articles/nvidia-stock-2-ai-infrastructure-091130534.html
  > Fresh limits on China's access to elite U.S. AI chips have jolted the market's view of where future computing power gets built and who supplies it.
## AMZN  (8 leads)
- Fri 25 Dec | InsuranceNewsNet | Amazon.com, Inc. $AMZN Stock Purchased by Avanda Investment Management Pte. Ltd.
  https://insurancenewsnet.com/oarticle/amazon-com-inc-amzn-stock-purchased-by-avanda-investment-management-pte-ltd
  (page: did not load (403))
- Fri 25 Dec | Blockchain News | Amazon (AMZN) Stock Price Prediction: Pullback stays orderly as support holds
  https://blockchain.news/news/20261225-price-prediction-amzn-pullback-stays-orderly-as-support-holds
  > What changed in AMZN Amazon closed at $273.82, down 0.29% on the day, after trading in a narrow 24-hour range of $275.94 to $273.52. The price remains above the 7-day, 20-day, 50-day, and 200-day moving averages, so the broader trend is still intact.
- Fri 25 Dec | The Times of India | Jeff Bezos’ ex-wife MacKenzie Scott received $38.3 billion in Amazon shares after divorcing Jeff Bezos in
  https://timesofindia.indiatimes.com/technology/tech-news/jeff-bezos-ex-wife-mackenzie-scott-received-38-3-billion-in-amazon-shares-after-divorcing-jeff-bezos-in-2019-she-has-donated-more-than-26-billion-since-then-with-her-daily
  > MacKenzie Scott’s fortune has become a remarkable measure of how wealth can change hands after a high-profile divorce. When she separated from Amazon founder Jeff Bezos in 2019, she received shares worth approximately $38.3 billion after their 26-year marriage. That worked out to around $5.3 million for every day they were together.
## GOOGL  (8 leads)
- Fri 25 Dec | Blockchain News | Alphabet (GOOGL) Stock Price Prediction: Holding above $289 as cloud and Gemini catalysts meet mixed tape signals
  https://blockchain.news/news/20261225-price-prediction-googl-holding-above-289-as-cloud-and
  > What is driving GOOGL shares right now Alphabet (Google) (GOOGL) is holding near $290.48, up 0.14% over the last 24 hours and trading just above the day’s low of $289.72.
- Fri 25 Dec | TipRanks | Baird Names Alphabet a ‘Best Idea’ for 2027, Says Microsoft Concerns Are ‘Likely Overdone’
  https://www.tipranks.com/news/baird-names-alphabet-a-best-idea-for-2027-says-microsoft-concerns-are-overdone
  (page: did not load (403))
- Fri 25 Dec | TIKR.com | Alphabet and Meta Reportedly Suspended Buybacks Last Quarter to Pour Cash Into AI. Shareholders Now Fund the Build
  https://www.tikr.com/blog/alphabet-and-meta-reportedly-suspended-buybacks-last-quarter-to-pour-cash-into-ai-shareholders-now-fund-the-build
  > - Alphabet (GOOG) and Meta Platforms (META) repurchased no shares in the first nine months of 2026, compared with approximately $66 billion combined a year earlier. - Alphabet’s long-term debt reached $125.1 billion, while Meta’s quarterly capital expenditures exceeded its operating cash flow. [Figures on the page: nine months; one quarter. Check which one each figure is.]
## META  (8 leads)
- Fri 25 Dec | Simply Wall St | Meta (META) Hit By Dutch Smart Glasses Ban As India Opens WhatsApp AI Probe
  https://simplywall.st/stocks/us/media/nasdaq-meta/meta-platforms/news/meta-meta-hit-by-dutch-smart-glasses-ban-as-india-opens-what
  > For a broader view on how regulation and product rollouts are reshaping the sector, it is worth exploring leading AI-focused stocks too. 43 AI small caps.
- Fri 25 Dec | TradingView | Is Meta stock overbought - what RSI can and cannot tell you for NASDAQ:META by chanceuponatrade
  https://www.tradingview.com/chart/META/hMeMoa51-Is-Meta-stock-overbought-what-RSI-can-and-cannot-tell-you/
  > Meta's 14-day RSI is about 69 after Thursday's close, just under the line at 70 that many people call overbought. Does that mean the stock has gone too far? On 9 September, Meta's RSI closed above 70 with the stock near 654 US dollars.
- Fri 25 Dec | Yahoo Finance | Alphabet and Meta Reportedly Suspended Buybacks Last Quarter to Pour Cash Into AI. Shareholders Now Fund the Build
  https://finance.yahoo.com/markets/stocks/articles/alphabet-meta-reportedly-suspended-buybacks-002340780.html
  > - Alphabet (GOOG) and Meta Platforms (META) repurchased no shares in the first nine months of 2026, compared with approximately $66 billion combined a year earlier. - Alphabet's long-term debt reached $125.1 billion, while Meta's quarterly capital expenditures exceeded its operating cash flow. [Figures on the page: nine months; one quarter. Check which one each figure is.]
## TSLA  (8 leads)
- Fri 25 Dec | BigGo Finance | Piper Sandler Lifts Tesla Target to $490 as Shares Hold $392.76 Support
  https://finance.biggo.com/news/704295ca-611e-4f93-9ac3-174639c782fe
  > Piper Sandler Lifts Tesla Target to $490 as Shares Hold $392.76 Support Piper Sandler raised its price target on Tesla (TSLA) to $490 from $475 on Dec. 22 while maintaining an Overweight rating, a call that puts the firm's view of the automaker's 2027 profit mix ahead of its near-term delivery volume.
- Fri 25 Dec | Yahoo Finance | Wall Street Expects Tesla to Deliver About 479,600 Vehicles in Q4. This Is the Number That Would Make 2026 a Record Year.
  https://finance.yahoo.com/markets/stocks/articles/wall-street-expects-tesla-deliver-030501512.html
  > Wall Street Expects Tesla to Deliver About 479,600 Vehicles in Q4. This Is the Number That Would Make 2026 a Record Year. The Wall Street analyst consensus calls for Tesla(NASDAQ:TSLA) to deliver 479,600 electric vehicles in the fourth quarter, resulting in just over 1,804,000 for the full year, per the latest Visible Alpha consensus. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Thu 24 Dec | TIKR.com | Musk Thinks Cybercab Could Hit “200 Miles per Gallon Equivalent.” That Widens Tesla’s Robotaxi Cost Edge
  https://www.tikr.com/blog/musk-thinks-cybercab-could-hit-200-miles-per-gallon-equivalent-that-widens-teslas-robotaxi-cost-edge
  > - Tesla’s Cybercab has an EPA rating of 176 MPGe, about 20% better than the Lucid Air Pure, and Elon Musk says 200 MPGe might be possible. - At 200 MPGe, Cybercab’s electricity cost would drop by about a third of a cent a mile, to about 2.4 cents at the average US commercial rate. [Figures on the page: standalone; one quarter. Check which one each figure is.]
## JPM  (8 leads)
- Fri 25 Dec | Yahoo Finance Australia | JPMorgan Chase Financial Company LLC Point to Point Worst Of Buffer Note ABCEAXX (ABCEAXX)
  https://au.finance.yahoo.com/quote/ABCEAXX/seasonality/
  (page: did not load (404))
- Fri 25 Dec | Investing.com Nigeria | Form 4 Aberdeen Municipal Income Closed End Fund: JPMorgan Chase Bank, N.A. (10% Owner) For: 23 December
  https://ng.investing.com/news/stock-market-news/form-4-aberdeen-municipal-income-closed-end-fund-jpmorgan-chase-bank-na-10-owner-for-23-december-93CH-2875907
  (page: did not load (403))
- Fri 25 Dec | FXLeaders | Palantir's Poland Deal and JPMorgan Send PLTR Stock Near Records, Despite Michael Burry's Short
  https://www.fxleaders.com/news/2026/12/24/palantirs-poland-deal-and-jpmorgan-send-pltr-stock-near-record-despite-michael-burrys-short/
  > Palantir’s Poland Deal and JPMorgan Send PLTR Stock Near Records, Despite Michael Burry’s Short Palantir shares are extended the recovery above $210 as accelerating commercial revenue, major international defence agreements and bullish analyst targets strengthen investor sentiment, although Michael Burry's renewed short position highlights growing concerns over the company's elevated valuation.
## XOM  (8 leads)
- Fri 25 Dec | The Nation Newspaper | ExxonMobil lauds Sahara Group’s 30-year impact
  https://thenationonlineng.net/exxonmobil-lauds-sahara-groups-30-year-impact/
  (page: did not load (403))
- Fri 25 Dec | THISDAYLIVE | ExxonMobil: Nigeria Must Compete Globally to Become Deepwater Hub
  https://www.thisdaylive.com/2026/12/03/exxonmobil-nigeria-must-compete-globally-to-become-deepwater-hub/
  > ExxonMobil: Nigeria Must Compete Globally to Become Deepwater Hub Esso Exploration and Production Nigeria Deepwater Limited (Esso E&P), an affiliate of ExxonMobil Corporation, has said Nigeria must strengthen its industrial capacity and global competitiveness to realise its ambition of becoming a regional hub for deepwater offshore development.
- Fri 25 Dec | Daily Trust | ExxonMobil lauds Sahara Group’s role in Nigeria’s energy development
  https://dailytrust.com/exxonmobil-lauds-sahara-groups-role-in-nigerias-energy-development/
  > ExxonMobil affiliates in Nigeria have recognised Sahara Group for its contributions to energy access, infrastructure development and community empowerment over the past 30 years, describing the company’s growth as an example of the capacity of African businesses to compete internationally.
## AVGO  (8 leads)
- Fri 25 Dec | bloomingbit | Michael Burry Buys Broadcom, Says Nvidia’s Era of Dominance Is Fading
  https://en.bloomingbit.io/feed/news/127351
  > - Michael Burry said he bought Broadcom shares and that Nvidia’s era of dominance is fading and Broadcom will be the natural winner. - Burry said Broadcom is entering a period of hypergrowth in revenue through its work with AI-focused Big Tech firms, and the market is underestimating its growth potential.
- Fri 25 Dec | theoptimist.news | Michael Burry Buys Broadcom (AVGO) After Exiting Nvidia: The $42B and $63B Anthropic Contradiction
  https://theoptimist.news/michael-burry-broadcom-avgo/
  > Michael Burry disclosed on Wednesday, December 23, that he owns Broadcom (NASDAQ: AVGO) common stock and long-dated call options, calling it the “natural winner as Nvidia’s reign fades” just two days after selling out of his short-lived Nvidia (NASDAQ: NVDA) calls.
- Fri 25 Dec | TradingView | Key facts: Broadcom revenue up 97%; Erste upgrades it to Buy; Burry buys shares
  https://www.tradingview.com/news/tradingview:0260f02a66977:0-key-facts-broadcom-revenue-up-97-erste-upgrades-it-to-buy-burry-buys-shares/
  > Key facts: Broadcom revenue up 97%; Erste upgrades it to Buy; Burry buys shares Less than 1 min read - Fiscal Q4 revenue rose 97% to $35.4B, adjusted EPS doubled to $3.91, and AI chip revenue climbed 245% to $22.3B; forecast current-quarter revenue of $38.7B, including $26B in AI chips.
## BRK.B  (8 leads)
- Fri 25 Dec | 24/7 Wall St. | Warren Buffett Paid $25 Million for See's Candies and Raised Its Prices Every Year on Dec. 26. A 74-Year-Old Retired Engineer's $2,500 Pension Hasn't Had a Raise in 10 Years
  https://247wallst.com/investing/2026/12/25/warren-buffett-paid-25-million-for-sees-candies-and-raised-its-prices-every-year-on-dec-26-a-74-year-old-retired-engineers-2500-pension-hasnt-had-a-raise-in-10-years/
  > Warren Buffett Paid $25 Million for See’s Candies and Raised Its Prices Every Year on Dec. A 74-Year-Old Retired Engineer’s $2,500 Pension Hasn’t Had a Raise in 10 Years Warren Buffett bought See’s Candies for $25 million in 1972 and, by his own account, raised its prices every year on the day after Christmas.
- Fri 25 Dec | TIKR.com | Data Center Load Could “Grow by 50% or More” at Berkshire’s Iowa Utility. Berkshire Has an AI Play After All
  https://www.tikr.com/blog/data-center-load-could-grow-by-50-or-more-at-berkshires-iowa-utility-berkshire-has-an-ai-play-after-all?ref=yahoofinance&tlnk=yf-261225-9qmj2p3x
  > - Data centers are about 8% of the load at Berkshire’s Iowa utility and could grow 50% or more in five years, Shawn O’Malley said on We Study Billionaires. - Company filings suggest their share is already bigger. - The Iowa business still earned only about 2% of Berkshire’s operating earnings through September.
- Fri 25 Dec | The Globe and Mail | Warren Buffett Left His Omaha Staff $100,000 Each. Nebraska Would Normally Tax Those Gifts at 15%, but One Line in His Will Covers the Bill
  https://www.theglobeandmail.com/investing/markets/stocks/BRK-B-N/pressreleases/9435913/warren-buffett-left-his-omaha-staff-100000-each-nebraska-would-normally-tax-those-gifts-at-15-but-one-line-in-his-will-covers-the-bill/
  > Warren Buffett Left His Omaha Staff $100,000 Each. Nebraska Would Normally Tax Those Gifts at 15%, but One Line in His Will Covers the Bill - Buffett's will tells executors to pay estate taxes, so Berkshire Hathaway (BRK-B) headquarters staff keep the full $100,000 instead of losing about $11,000 to Nebraska.
## WMT  (8 leads)
- Fri 25 Dec | CEOWORLD magazine | The Walton Voting Stake in Walmart Fell to 44.11 Percent.
  https://ceoworld.biz/2026/12/25/the-walton-voting-stake-in-walmart-fell-to-44-11-percent/
  > The retail chain’s filings show that the voting block contracted through the family trust, even as the number of shares held directly by Walton Enterprises stayed fixed. The Walton voting stake disclosed by Walmart declined to 44.11 percent on April 10, 2026, from 44.80 percent a year earlier.
- Fri 25 Dec | Foreign Policy Journal | A Four-Day Gap In Walmart (NASDAQ: WMT) Stock Sales Saves A Retiree $5,600 In Federal Taxes
  https://www.foreignpolicyjournal.com/2026/12/24/a-four-day-gap-in-walmart-nasdaq-wmt-stock-sales-saves-a-retiree-5600-in-federal-taxes/
  > A single trade split across a New Year’s weekend is proving worth roughly $5,600 in federal tax savings for one 71-year-old widow holding Walmart (NASDAQ: WMT) shares.
- Thu 24 Dec | kalkine.ca | Walmart (NASDAQ:WMT) Ticks Up as Walmart+ Membership Expands at a Double-Digit Rate
  https://kalkine.ca/news/retail/walmart-nasdaqwmt-ticks-up-as-walmart-membership-expands-at-a-double-digit-rate
  (page: did not load (403))
## V  (8 leads)
- Fri 25 Dec | HK MoneyClub | Visa and Mastercard Shares Both Hit Record Highs as Payment Giants Become Safe Havens
  https://www.hkmoneyclub.com/en/2026/12/25/visa-and-mastercard-shares-both-hit-record-highs-as-payment-giants-become-safe-havens/
  > TradingKey – Amid escalating volatility in U.S. tech stocks, shares of the world’s two major payment giants, Visa (V) and Mastercard (MA), both hit all-time highs. As of the close on December 24, shares of Visa and Mastercard stood at $447.41 and $685.49, respectively.
- Fri 25 Dec | Simply Wall St | Visa (V) Stock Could Be 8% Below Fair Value As Data Centre And BioCatch Deal Land
  https://simplywall.st/stocks/us/diversified-financials/nyse-v/visa/news/visa-v-stock-could-be-8-below-fair-value-as-data-centre-and
  > Visa has delivered strong share returns in recent years, which puts fresh attention on whether the current price is still grounded in the returns it earns on its capital.
- Thu 24 Dec | MarketBeat | Visa (NYSE:V) Stock Jumps 1.7% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-stock-jumps-17-should-you-buy-2026-12-24/
  > Visa (NYSE:V) Stock Jumps 1.7% - Should You Buy? - Visa shares rose 1.7% to about $448.34 in mid-day trading, though trading volume was 73% below the average session volume.
## ORCL  (8 leads)
- Fri 25 Dec | TIKR.com | Michael Burry: Oracle Did Something That “Could Be Catastrophically Stupid.” Its OpenAI-Heavy Backlog Is the Problem
  https://www.tikr.com/blog/michael-burry-oracle-did-something-that-could-be-catastrophically-stupid-its-openai-heavy-backlog-is-the-problem?ref=yahoofinance&tlnk=yf-261225-jwxf93c3
  > - Michael Burry said Oracle could fail if OpenAI collapses, and that what Oracle has done could be catastrophically stupid. - The risk is mostly Oracle’s. Oracle borrowed to build data centers for OpenAI, while Microsoft and Broadcom can cover their OpenAI exposure with the cash their businesses already make.
- Fri 25 Dec | 深潮TechFlow | Morgan Stanley Research: Oracle Japan's November quarter earnings met expectations, cloud revenue surged 30.4%, maintai…
  https://www.techflowpost.com/en-US/article/36413/morgan-stanley-oracle-japan-november-quarter-cloud-equal-weight-11000
  > Morgan Stanley Research: Oracle Japan's November quarter earnings met expectations, cloud revenue surged 30.4%, maintains 11,000 yen price target On December 22, 2026, Morgan Stanley MUFG Securities released an earnings commentary on Oracle Japan (4716.T). As of the close on December 22, 2026, Oracle Japan shares traded at 11,095 JPY. [Figures on the page: consolidated; one quarter. Check which one each figure is.]
- Fri 25 Dec | Blockchain News | Oracle (ORCL) Stock Price Prediction: $118.92 holds above key support after a record Q2 and mixed tape
  https://blockchain.news/news/20261225-price-prediction-orcl-11892-holds-above-key-support-after
  > What moved Oracle today Oracle (ORCL) is trading at $118.92 after a 0.47% decline, with the 24-hour range stretching from $121.54 to $118.61. [Figures on the page: standalone; one quarter. Check which one each figure is.]
## COST  (8 leads)
- Fri 25 Dec | scanx.trade | Costco Insider Sells $2.58M Shares After Strong Q1 Revenue Growth
  https://scanx.trade/stock-market-news/companies/costco-wholesale-q1fy27-results-revenue-up-12-7-yoy-74-36-billion/59505010
  > Costco Wholesale Corporation  reported fiscal first-quarter 2027 results on Dec. 10, delivering earnings per share of $5.66, surpassing the analyst consensus of $4.94. Net sales for the quarter increased 12.57% to $75.767 billion from $67.307 billion in the year-ago period, beating the analyst consensus estimate of $74.983 billion by 1.05%.
- Thu 24 Dec | kalkine.ca | Costco (NASDAQ:COST) Nudges Higher on Christmas Eve After 11% Comparable Sales Growth and a $30 Special Payout
  https://kalkine.ca/news/retail/costco-nasdaqcost-nudges-higher-on-christmas-eve-after-11-comparable-sales-growth-and-a-30-special-payout
  (page: did not load (403))
- Thu 24 Dec | Howl.link | Costco, Nordstrom jewelry supplier files for bankruptcy - Puget Sound Business Journal
  https://t.co/FQ9x2mcPWI
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## NFLX  (8 leads)
- Fri 25 Dec | Trefis | Netflix Stock Rides A 7-Day Winning Streak To A 12% Gain
  https://www.trefis.com/stock/nflx/articles/638609/netflix-stock-rides-a-7-day-winning-streak-to-a-12-gain/2026-12-25
  > Netflix Stock Rides A 7-Day Winning Streak To A 12% Gain Netflix (NFLX) stock has risen for 7 consecutive trading days, gaining 12.0% over that stretch. That added about $29.0 billion to the company’s market value, which now stands at about $271.2 billion.
- Fri 25 Dec | Pluang | Netflix shares have fallen 32.7% this year as g...
  https://pluang.com/en/news-feed/saham-netflix-turun-33-persen-peluang-beli
  (page: did not load (403))
- Fri 25 Dec | Nasdaq | Netflix Stock Fell 33% in 2026. Is It Finally a Buy?
  https://www.nasdaq.com/articles/netflix-stock-fell-33-2026-it-finally-buy
  (page: did not load (TimeoutError))
## INTC  (8 leads)
- Fri 25 Dec | Blockchain News | Intel (INTC) Stock Price Prediction: $56.74 holds above support as analysts keep a Hold consensus and targets cluster well above spot
  https://blockchain.news/news/20261225-price-prediction-intc-5674-holds-above-support-as-analysts
  > Price action: a soft pullback, not a broken setup Intel (INTC) finished at $56.74, down 1.90%, after trading between $58.27 and $56.61 over the last 24 hours. That leaves the stock just above immediate support at $56.14 and still within reach of the pivot at $57.21.
- Fri 25 Dec | Techi | UBS notes pay up to 28% a year on Intel, triple Microsoft’s rate
  https://www.techi.com/ubs-structured-notes-ai-stocks-intel-microsoft-rates/
  > UBS priced two investment notes this month with the same rules and the same fee. One, tied to Intel’s stock, pays up to 28.32% a year. The other, tied to Microsoft’s, pays up to 9.30%. TECHi read 115 of them in UBS filings dated Dec.
- Fri 25 Dec | Simply Wall St | How Could Intel (INTC) Handle New China AI Chip Export Limits?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-intc/intel/news/how-could-intel-intc-handle-new-china-ai-chip-export-limits
  > - Intel (NasdaqGS:INTC) faces new export limits after the US House passed the MATCH Act, restricting advanced AI chip sales to China for at least 18 months. - The legislation pressures US allies to adopt similar AI hardware controls, increasing regulatory scrutiny on cross border chip supply chains.
## LLY  (8 leads)
- Fri 25 Dec | TradingView | Key facts: Eli Lilly raises outlook; invests nearly $34B; Mounjaro, Zepbound top $16B Q3
  https://www.tradingview.com/news/tradingview:4590e2742b1aa:0-key-facts-eli-lilly-raises-outlook-invests-nearly-34b-mounjaro-zepbound-top-16b-q3/
  > Key facts: Eli Lilly raises outlook; invests nearly $34B; Mounjaro, Zepbound top $16B Q3 Less than 1 min read - Raised its full-year 2026 revenue forecast to $91 billion–$92 billion from $85 billion–$87 billion. - Invested nearly $34 billion in 2026 acquisitions to expand its pipeline across oncology, neuroscience, immunology and infectious diseases.
- Fri 25 Dec | Foreign Policy Journal | Anti-Obesity Drug Market Eyes $108 Billion By 2030 As Eli Lilly (NYSE: LLY) And Novo Nordisk (NYSE: NVO) Fuel GLP-1 Race
  https://www.foreignpolicyjournal.com/2026/12/24/anti-obesity-drug-market-eyes-108-billion-by-2030-as-eli-lilly-nyse-lly-and-novo-nordisk-nyse-nvo-fuel-glp-1-race/
  > A market that barely registered a decade ago is now on course to surpass $108.53 billion by 2030, reshaping pharmaceutical priorities at the world’s largest drug companies.
- Thu 24 Dec | Simply Wall St | Will Oral GLP 1 Approval Change Eli Lilly (LLY) Narrative
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/will-oral-glp-1-approval-change-eli-lilly-lly-narrative
  > - Eli Lilly secured US FDA and European Commission approvals in December 2026 for Foundayo (orforglipron), a once daily oral GLP-1 pill for adults with obesity and type 2 diabetes, supported by Phase 3 ATTAIN and ACHIEVE programs covering over 10,000 participants.
Read 93 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, EFIH, EMFD, EGAL.
