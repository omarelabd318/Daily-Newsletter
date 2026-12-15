# Desk brief, Tuesday, December 15, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 281s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-14 (24.61); Treasury yields to 2026-12-14 (10-year 4.86%).
- **valuation**: ok in 25s (GitHub Actions). LLY: $1.30tn, P/E (last 12 months) 42.6, Forecast P/E (fiscal 2026) 38.2 (the four quarters to Sep 2026)
- **movers**: ok in 15s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 235s (GitHub Actions). 2027-02-24 NVDA results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 37.9
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.1%, median P/E 9.4; cheapest AMOC +105%, MASR +99%, ORWE +84%; dearest MOIN -63%, BTFH -64%, ARAB -66%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 122s (GitHub Actions). 
- **leads**: ok in 87s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 4 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 12 needed a retry.

## Since the last desk (2026-12-13, closes as of 2026-12-11)
- EGX sessions to cover: 2026-12-13, 2026-12-14. Flows still missing for: 2026-12-13, 2026-12-14 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 49,667.10 (-0.90%); EGX70 EWI 16,162.40 (-3.68%); USD/EGP 54.40 (+0.60%); Gold 21K 5,860.00 (-0.68%); Brent 84.78 (+0.01%); S&P 500 6,984.58 (-1.15%); Nasdaq 23,308.75 (-1.18%); Bitcoin 44,271.00 (-6.47%)
- Since the last desk's closes (2026-12-11): EGX30 -2.09%; EGX70 EWI -5.28%; USD/EGP +0.14%; Gold 21K -2.09%; Brent -5.99%; S&P 500 -0.88%; Nasdaq -0.11%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): INTC -5.2%, CLHO -4.8%, META -4.2%, ALCN -4.1%, NFLX -4.0%, TSLA +3.8%, SWDY -3.5%, JUFO -3.2%, EGAL -3.1%, NVDA -3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ABUK: In a downtrend: below its 50-day average, which is below the 200-day; RSI 33, neither stretched nor washed out; the 50-day average crossed below the 200-day 1 sessions ago; momentum turned up today (MACD crossed its signal line).
    - AMOC: No clear trend: 16.8% below its 50-day average and 8.8% above the 200-day; RSI 27, washed out: below 30.
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30.
    - EGAL: Turning down: below both its 50-day average (10.1% under) and its 200-day (8.6% under), though the 50-day is still above the 200-day; RSI 28, washed out: below 30.
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 34, neither stretched nor washed out; the 50-day average crossed below the 200-day 7 sessions ago; momentum turned down today (MACD crossed its signal line).
    - GOOGL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 36, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - JPM: Turning down: below both its 50-day average (10.7% under) and its 200-day (9.7% under), though the 50-day is still above the 200-day; RSI 25, washed out: below 30.
    - MSFT: Turning down: below both its 50-day average (15.9% under) and its 200-day (4.6% under), though the 50-day is still above the 200-day; RSI 29, washed out: below 30.
    - XOM: Turning down: below both its 50-day average (10.2% under) and its 200-day (4.0% under), though the 50-day is still above the 200-day; RSI 29, washed out: below 30; momentum turned down 1 sessions ago (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX VERT (Vertika for Industry & Trade) +5.4%; EGX MLIC (Misr Life Insurance) -8.6%; EGX OFH (O B Financial Holding) -7.8%; EGX MBEG (MB for Engineering & Contracting) -7.6%; EGX MPCI (Memphis Pharmaceutical & Chemical Industries) -7.2%; EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) -7.2%; EGX MPRC (Egyptian Media Production City) +19.3% on 2026-12-13 (missed: set egx/missed/t=MPRC/why, source, url); EGX VERT (Vertika for Industry & Trade) +8.5% on 2026-12-13 (missed: set egx/missed/t=VERT/why, source, url); EGX CCAP (QALA For Financial Investments) +8.5% on 2026-12-13 (missed: set egx/missed/t=CCAP/why, source, url); EGX CCRS (Gulf Canadian Real Estate Investment) +6.7% on 2026-12-13 (missed: set egx/missed/t=CCRS/why, source, url); EGX LCSW (Lecico Egypt) -7.6% on 2026-12-13 (missed: set egx/missed/t=LCSW/why, source, url); EGX SCFM (South Cairo & Giza Mills & Bakeries) -5.3% on 2026-12-13 (missed: set egx/missed/t=SCFM/why, source, url); EGX CPCI (Kahira Pharmaceuticals & Chemical Industries) -5.1% on 2026-12-13 (missed: set egx/missed/t=CPCI/why, source, url); EGX GTWL (Golden Textiles & Clothes Wool) -5.1% on 2026-12-13 (missed: set egx/missed/t=GTWL/why, source, url); EGX INFI (Ismailia National Food Industries) -5.0% on 2026-12-13 (missed: set egx/missed/t=INFI/why, source, url); US SKYD (Skydance) +9.6%; US DDOG (Datadog) +6.4%; US PCG (PG&E) +6.2%; US INCY (Incyte) +5.9%; US UTHR (United Therapeutics) +5.5%; US TTWO (Take-Two Interactive Software) -9.4%; US BMY (Bristol-Myers Squibb) -8.4%; US STLA (Stellantis) -8.1%; US ENTG (Entegris) -6.2%; US QXO (QXO) -6.1%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-14 (TradingView's closes; Mubasher's list refused), 202 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (199)
US: 2026-12-14, 832 companies
US week and month: US companies worth $10bn or more (832)
EGX30 heatmap: 2026-12-14, 31 members
US heatmap: 2026-12-14, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-14
(then the movers of earlier sessions the desk did not cover: missed)
## VERT +5.4%  Vertika for Industry & Trade
- no headlines found
## TWSA +3.2%  Tawasoa Factoring
- no headlines found
## ETEL +2.5%  Telecom Egypt
- no headlines found
## MMAT +2.4%  Marsa Marsa Alam for Tourism Development
- no headlines found
## CPME +2.4%  Catalyst Partners Middle East
- no headlines found
## MLIC -8.6%  Misr Life Insurance
- no headlines found
## OFH -7.8%  O B Financial Holding
- no headlines found
## MBEG -7.6%  MB for Engineering & Contracting
- no headlines found
## MPCI -7.2%  Memphis Pharmaceutical & Chemical Industries
- no headlines found
## LKGP -7.2%  The Holding Company for Financial Investment - The Lakah Group
- no headlines found
## MPRC +19.3%  Egyptian Media Production City  (missed session 2026-12-13)
- Mon 14 Dec | ad-hoc-news.de | Egyptian Media Production City stock reaches bonus-share date
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egyptian-media-production-city-stock-reaches-bonus-share-date/70669628
  > Egyptian Media Production City reached the distribution date for a stock dividend on Sunday, December 13, according to a notice from The Egyptian Exchange. The notice specifies 0.1865211200 shares for each underlying share and identifies the company by ISIN EGS78021C010.
## VERT +8.5%  Vertika for Industry & Trade  (missed session 2026-12-13)
- no headlines found
## CCAP +8.5%  QALA For Financial Investments  (missed session 2026-12-13)
- no headlines found
## CCRS +6.7%  Gulf Canadian Real Estate Investment  (missed session 2026-12-13)
- no headlines found
## LCSW -7.6%  Lecico Egypt  (missed session 2026-12-13)
- no headlines found
## SCFM -5.3%  South Cairo & Giza Mills & Bakeries  (missed session 2026-12-13)
- no headlines found
## CPCI -5.1%  Kahira Pharmaceuticals & Chemical Industries  (missed session 2026-12-13)
- no headlines found
## GTWL -5.1%  Golden Textiles & Clothes Wool  (missed session 2026-12-13)
- Fri 11 Dec | TradingView | Working capital per share of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/working-capital-per-share/
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Enterprise value to EBIT forward of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/enterprise-value-ebit-fwd/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Debt to equity ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/debt-to-equity/
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Enterprise value to EBITDA ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/enterprise-value-ebitda/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## INFI -5.0%  Ismailia National Food Industries  (missed session 2026-12-13)
- no headlines found

# US 2026-12-14
## SKYD +9.6%  Skydance
- Tue 15 Dec | Investing.com Nigeria | Form 4 Skydance Corporation: Gerald J. Cardinale (Director) For: 10 December
  https://ng.investing.com/news/stock-market-news/form-4-skydance-corporation-gerald-j-cardinale-director-for-10-december-93CH-2860649
  (page: did not load (403))
- Tue 15 Dec | Investing.com | Skydance director Gerald Cardinale buys $4.16M in stock
  https://www.investing.com/news/insider-trading-news/skydance-director-gerald-cardinale-buys-416m-in-stock-93CH-5086311
  (page: did not load (403))
- Tue 15 Dec | Traders Union | Skydance debt prompts caution on Mad Money
  https://tradersunion.com/news/stocks/show/4704371-skydance-debt-mad-money-stock-picks/
  (page: did not load (403))
- Mon 14 Dec | CNBC | Cramer's lightning round: Skydance 'is not right for me right now'
  https://www.cnbc.com/2026/12/14/cramers-lightning-round-skydance-is-not-right-for-me-right-now.html
  > Skydance Corp: "I'm not a believer in buying heavily indebted companies while the Fed is raising rates. Even if a company has incredible qualities about it, this one has got a nice specular atmosphere to it, but it's not right for me right now."
## DDOG +6.4%  Datadog
- Mon 14 Dec | GuruFocus | Is It Too Late to Buy Datadog Inc (DDOG) After 6.4% Rally? GF Value Says Undervalued
  https://www.gurufocus.com/news/9255724/is-it-too-late-to-buy-datadog-inc-ddog-after-64-rally-gf-value-says-undervalued
  (page: did not load (403))
- Mon 14 Dec | kalkine.com | Kerry Acocella Plans to Sell 5,551 Datadog Class A Shares
  https://kalkine.com/news/announcements/kerry-acocella-plans-to-sell-5551-datadog-class-a-shares
  > officer Kerry Acocella filed a Form 144 notice of proposed sale of 5,551 shares of Class A Common Stock, with an approximate sale date of December 14, 2026, according to a filing submitted to the SEC on December 14, 2026.
- Mon 14 Dec | ChartMill | S&P 500 Top Movers for December 14, 2026: Datadog, Incyte Gain; Bristol-Myers, Take-Two Fall
  https://www.chartmill.com/news/DAL/Chartmill-59859-SP-500-Top-Movers-for-December-14-2026-Datadog-Incyte-Gain-Bristol-Myers-Take-Two-Fall
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 14 Dec | Yahoo Finance | Datadog Soars 8%, Snowflake Up 5% as Software Stocks Rebound Without Company News
  https://finance.yahoo.com/markets/stocks/articles/datadog-soars-8-snowflake-5-182423230.html
  > - Datadog shares jumped 8% today with no company news, as Snowflake and other software stocks bounced back from Friday's sell-off. - Datadog guides to about 25% revenue growth this quarter, and analysts expect about 22% a year in 2027 and 2028.
## PCG +6.2%  PG&E
- Mon 14 Dec | GuruFocus | PG&E Corp (PCG) Shares Surge 6.2% -- What GF Score of 75 Tells Investors
  https://www.gurufocus.com/news/9255798/pge-corp-pcg-shares-surge-62-what-gf-score-of-75-tells-investors
  (page: did not load (403))
- Mon 14 Dec | GuruFocus | PG&E (PCG)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9255703/pge-pcgs-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Mon 14 Dec | MarketWatch | PG&E Corp. stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/pg-e-corp-stock-outperforms-competitors-on-strong-trading-day-afc8ac14-2090d3bcf1e4
  (page: did not load (401))
- Mon 14 Dec | Quiver Quantitative | PG&E rises as investors appear to buy the dip after a recent utility selloff
  https://www.quiverquant.com/news/PG&E+rises+as+investors+appear+to+buy+the+dip+after+a+recent+utility+selloff
  > PG&E Corporation (PCG) is up 6.2% today. Here is some analysis on what might have caused this price movement. This could be because investors are revisiting PG&E’s longer-term restructuring story, steady earnings guidance, and recent regulatory actions that may modestly improve cash-flow visibility. PG&E Corporation, California Public Utilities Commission, Finviz
## INCY +5.9%  Incyte
- Tue 15 Dec | Seeking Alpha | Incyte Corporation (INCY) Shareholder/Analyst Call - Slideshow (INCY) 2026-12-14
  https://seekingalpha.com/article/4977842-incyte-corporation-incy-shareholder-analyst-call-slideshow
  (page: did not load (403))
- Mon 14 Dec | GuruFocus | Incyte (INCY)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9255705/incyte-incys-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Mon 14 Dec | StockTitan | Incyte Reports Durable Responses in INCA033989 Phase 1 Trials
  https://www.stocktitan.net/news/INCY/incyte-presents-compelling-new-inca033989-data-demonstrating-deep-qihnfi5esdkc.html
  > Incyte Presents Compelling New INCA033989 Data Demonstrating Deep and Durable Responses in ET and MF; and Latarcibart Data Showing Durable Bleed Reduction at ASH 2026
- Mon 14 Dec | MarketWatch | Incyte Corp. stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/incyte-corp-stock-outperforms-competitors-on-strong-trading-day-f850b1f5-3a3a86243d91
  (page: did not load (401))
## UTHR +5.5%  United Therapeutics
- Tue 15 Dec | GuruFocus | A Look at United Therapeutics Corp (UTHR) After 5.5% Gain -- GF Value $464.54 vs Price $569.93
  https://www.gurufocus.com/news/9255831/a-look-at-united-therapeutics-corp-uthr-after-55-gain-gf-value-46454-vs-price-56993
  (page: did not load (403))
- Mon 14 Dec | GuruFocus | United Therapeutics (UTHR)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9255728/united-therapeutics-uthrs-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Mon 14 Dec | Quiver Quantitative | United Therapeutics gains as analyst upgrade spotlights Tyvaso and 2027 pipeline catalysts
  https://www.quiverquant.com/news/United+Therapeutics+gains+as+analyst+upgrade+spotlights+Tyvaso+and+2027+pipeline+catalysts
  > United Therapeutics (UTHR) is up 5.5% today. Here is some analysis on what might have caused this price movement.
- Mon 14 Dec | CNBC | BofA's Jason Gerberry: Eli Lilly, Teva, United Therapeutics are top 2027 biopharma picks
  https://www.cnbc.com/video/2026/12/14/bank-of-americas-jason-gerberry-were-seeing-a-lot-of-momentum-with-eli-lilly.html
  (page: only 52 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## TTWO -9.4%  Take-Two Interactive Software
- Tue 15 Dec | Yahoo Finance | Take-Two Interactive (TTWO) Gets Hammered on Wall Street. This AI Model Has Investors Worried
  https://finance.yahoo.com/markets/stocks/articles/two-interactive-ttwo-gets-hammered-020338879.html
  > Take-Two Interactive Software Inc. (NASDAQ:TTWO) is one of the 10 Stocks Investors Are Dumping Across Wall Street Right Now.
- Mon 14 Dec | GuruFocus | Take-Two Interactive Software (TTWO)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9255706/taketwo-interactive-software-ttwos-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Mon 14 Dec | GuruFocus | Is Take-Two Interactive Software Inc (TTWO) a Bargain After 9.4% Drop? GF Value Says Undervalued
  https://www.gurufocus.com/news/9255775/is-taketwo-interactive-software-inc-ttwo-a-bargain-after-94-drop-gf-value-says-undervalued
  (page: did not load (403))
- Mon 14 Dec | Seeking Alpha | Take-Two Interactive Software loses 9% amid mixed views on GTA VI monetization (TTWO)
  https://seekingalpha.com/news/4682323-take-two-interactive-software-loses-9-percent-amid-mixed-views-on-gta-vi-monetization
  (page: did not load (403))
## BMY -8.4%  Bristol-Myers Squibb
- Tue 15 Dec | Yahoo Finance | Bristol-Myers (BMY) Takes a Nasty Hit After Trial Setback
  https://finance.yahoo.com/markets/stocks/articles/bristol-myers-bmy-takes-nasty-015956744.html
  > Bristol-Myers Squibb Company (NYSE:BMY) is one of the 10 Stocks Investors Are Dumping Across Wall Street Right Now.
- Mon 14 Dec | BigGo Finance | Bristol-Myers Squibb's New Anticoagulant Fails Stroke Study; Shares Plunge 8.5%, Price Target Cut to $66
  https://finance.biggo.com/news/deb6ba69-616c-49a4-9f1b-d2e5d5ff0353
  > Bristol-Myers Squibb's New Anticoagulant Fails Stroke Study; Shares Plunge 8.5%, Price Target Cut to $66 Milvexian, an anticoagulant developed jointly by Bristol-Myers Squibb (BMY) and Johnson & Johnson (JNJ), failed to meet its primary endpoint in a Phase 3 clinical trial for preventing recurrent strokes.
- Mon 14 Dec | PR Newswire | Bristol-Myers Squibb Company Investigation Notice: SueWallSt Notifies Investors of Pending Investigation Into Bristol-Myers Squibb Company (BMY)
  https://www.prnewswire.com/news-releases/bristol-myers-squibb-company-investigation-notice-suewallst-notifies-investors-of-pending-investigation-into-bristol-myers-squibb-company-bmy-302966857.html
  > Milvexian's Phase 3 LIBREXIA Stroke study did not meet its primary endpoint, and BMY shares faltered. The investigation concerns whether the clinical and regulatory risk tied to the program was adequately disclosed to investors.
- Mon 14 Dec | TradingKey | Bristol-Myers Squibb Co Stock (BMY) Moved Down by 8.88% on Dec 14: Drivers Behind the Movement
  https://www.tradingkey.com/news/market-movers/262348378-market-movers-bmy-20261214
  > Bristol-Myers Squibb Co Stock (BMY) Moved Down by 8.88% on Dec 14: Drivers Behind the Movement Bristol-Myers Squibb Co (BMY) moved down by 8.88%. The Pharmaceuticals & Medical Research sector is down by 0.71%.
## STLA -8.1%  Stellantis
- Tue 15 Dec | marketscreener.com | Stellantis cuts production in North America, stock plunges
  https://www.marketscreener.com/news/stellantis-cuts-production-in-north-america-stock-plunges-ce7850dedf8df222
  (page: did not load (403))
- Tue 15 Dec | www.marketscreener.com | Stellantis to compensate French drivers in Takata recall case
  https://www.marketscreener.com/news/stellantis-to-compensate-french-drivers-in-takata-recall-case-ce7850dedf8ef327
  (page: did not load (403))
- Tue 15 Dec | News9live | Stellantis to pause production at nine North American plants to cut inventory
  https://www.news9live.com/auto/stellantis-production-halt-nine-north-american-plants-inventory-cuts-3033167
  > Stellantis to pause production at nine North American plants to cut inventory Stellantis will temporarily suspend operations at nine North American manufacturing sites for up to eight weeks to reduce excess inventory and control costs. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Tue 15 Dec | World Socialist Web Site | As stock slide deepens, Stellantis announces temporary idling of all 9 North American assembly plants
  https://www.wsws.org/en/articles/2026/12/15/aqht-d15.html
  > Are you a Stellantis worker being hit by temporary layoffs? Fill out the form at the end of this article for information on building a rank-and-file committee to fight the job cuts.
## ENTG -6.2%  Entegris
- Mon 14 Dec | GuruFocus | Entegris Inc (ENTG) Stock Down 6.2% but Still Overvalued -- GF Score: 91/100
  https://www.gurufocus.com/news/9255843/entegris-inc-entg-stock-down-62-but-still-overvalued-gf-score-91100
  (page: did not load (403))
- Sun 13 Dec | Yahoo Finance | Entegris (ENTG) Stock Sees Fair Value Edges Lower As Analysts Weigh Growth And Cycle Risk
  https://finance.yahoo.com/markets/stocks/articles/entegris-entg-stock-sees-fair-051343181.html
  > For Entegris, the modeled fair value has shifted from US$189.07 per share to about US$184.13 per share, which gives you an updated reference point against the current market price.
- Sat 12 Dec | Yahoo Finance | Why Entegris Stock Is Caught In Semiconductor Trade And Fab Spending Volatility
  https://finance.yahoo.com/markets/stocks/articles/why-entegris-stock-caught-semiconductor-211236198.html
  > - Entegris plans to more than double global CMP pad manufacturing capacity by expanding its Hillsboro, Oregon, site and adding a new production line in Kaohsiung, Taiwan, with initial output targeted for the second half of 2027 and a full ramp in the first half of 2028.
- Sat 12 Dec | Yahoo Finance | Entegris (ENTG) Stock Looks Fully Priced Following Its 58% Run
  https://finance.yahoo.com/markets/stocks/articles/entegris-entg-stock-looks-fully-181013854.html
  > Entegris has had a strong year in the market, and the stock now asks investors to judge whether that share price is in line with the cash the business can realistically generate over time.
## QXO -6.1%  QXO
- Tue 15 Dec | GuruFocus | QXO Inc (QXO) Shares Fall 6.1% -- What GF Score of 69 Tells Investors
  https://www.gurufocus.com/news/9255881/qxo-inc-qxo-shares-fall-61-what-gf-score-of-69-tells-investors
  (page: did not load (403))
- Sun 13 Dec | Yahoo Finance UK | QXO Dec 2026 13.500 put (QXO261231P00013500) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/QXO261231P00013500/
  (page: did not load (404))
- Sun 13 Dec | Yahoo Finance Australia | QXO Mar 2027 23.000 call (QXO270319C00023000) interactive stock chart
  https://au.finance.yahoo.com/quote/QXO270319C00023000/chart/
  (page: did not load (404))
- Sun 13 Dec | Yahoo Finance UK | QXO Mar 2027 16.000 call (QXO270319C00016000) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/QXO270319C00016000/
  (page: did not load (404))
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### ORCL
- ORCL: 8-K (results release) filed 2026-12-14: https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-20261214.htm
    Revenue, quarter to 2026-08-31 (10-Q filed 2026-09-11): $19.34bn; a year earlier $14.93bn (+29.6%)
    Net income, quarter to 2026-08-31 (10-Q filed 2026-09-11): $4.76bn; a year earlier $2.93bn (+62.6%)
    Diluted EPS, quarter to 2026-08-31 (10-Q filed 2026-09-11): $1.56; a year earlier $1.01 (+54.5%)
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COST, COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-21 AVGO dividend

## Views
- due 2026-12-17: The one-year T-bill yield stays above 25% through the December 17 meeting (on track)
- due 2026-12-17: The dollar stays below EGP 56.50 through the central bank's December 17 meeting (on track)
    Views: nothing to change.

## Fair value
- Changed since the last run: MCQE +34% -> +37% (medium -> high); CSAG +16% -> +18% (low -> medium); FWRY +9% -> -4% (low -> low).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.0, +105%), MASR (P/E 4.2, +99%), ORWE (P/E 4.7, +84%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, QNBE, ADIB, MHOT, ZMID, MTIE, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-15. Open each story before using it.
## COMI  (8 leads)
- Mon 14 Dec | بوابة المصرف | التجاري الدولي ينجو وحيدًا من موجة هبوط البنوك.. والبركة يتصدر تداولات البورصة بـ714.7 مليون جنيه
  https://www.almasraf.news/التجاري-الدولي-ينجو-وحيدًا-من-موجة-هبو/
  > انفرد سهم البنك التجاري الدولي CIB بالمكاسب بين الأسهم المصرفية التي شملها الرصد الختامي للبورصة المصرية اليوم الاثنين 14 ديسمبر 2026، بينما تراجعت 12 ورقة مالية مصرفية، في مقدمتها بنك قناة السويس والتعمير والإسكان.
- Mon 14 Dec | TradingView | Discontinued operations of Commercial International Bank - Egypt (CIB) S.A.E. Sponsored GDR RegS – DUS:CIN
  https://www.tradingview.com/symbols/DUS-CIN/financials-income-statement/discontinued-operations/
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 14 Dec | شبكة تواصل الإخبارية | اليورو يتحرك في البنوك.. ويسجل 58.75 جنيه للبيع في التجاري الدولي
  https://twaslnews1.twaslnews.com/9542062/
  (page: did not load (403))
## TMGH  (8 leads)
- Tue 15 Dec | جريدة المال | عمر طلعت مصطفى يحكي كواليس قصة تأسيس أوبن إير مول
  https://almalnews.com/2153935/عمر-طلعت-مصطفى-يحكي-كواليس-قصة-تأسيس/
  > كشف عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، عن كواليس تأسيس مشروع «أوبن إير مول» بمدينة مدينتي، موضحًا أن الفكرة بدأت برصد فرصة استثمارية في قطاع المراكز التجارية، رغم التحديات المرتبطة بتشغيل مساحة تجارية ضخمة واستقطاب العلامات التجارية الكبرى.
- Tue 15 Dec | جريدة المال | عمر طلعت مصطفى: التعلم الحقيقي في الإدارة اكتسبته داخل المجموعة وليس في الجامعات
  https://almalnews.com/2153934/عمر-طلعت-مصطفى-التعلم-الحقيقي-في-الإدارة/
  > أكد عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، أن الخبرة العملية والاحتكاك المباشر بالقيادات والكوادر داخل المجموعة شكّلا المصدر الأهم للمعرفة التي يعتمد عليها حاليًا في الإدارة، رغم دراسته في جامعات كبرى وتخصصه في مجالات الاقتصاد والأعمال.
- Tue 15 Dec | بوابة أخبار اليوم الإلكترونية | تفاصيل اجتماع سياحة النواب برئاسة سحر طلعت مصطفى
  https://m.akhbarelyom.com/news/newdetails/4923209/1/سياحة-النواب
  > تفاصيل اجتماع سياحة النواب برئاسة سحر طلعت مصطفى عقدت لجنة السياحة والطيران المدني بمجلس النواب، اجتماعا، برئاسة النائبة سحر طلعت مصطفى، لمناقشة إطار تنفيذ خطة عمل اللجنة فيما يتعلق بقطاع السياحة. وأعلنت سحر طلعت مصطفى، أن اللجنة تسير وفق خطة العمل التي تم اعتمادها في دور الانعقاد الثاني في كافة الملفات.
- Mon 14 Dec | elmaser.com | هشام طلعت مصطفى: مصر تحتاج مليون وحدة سكنية سنويًا
  https://elmaser.com/article/205635
  > أكد هشام طلعت مصطفى، الرئيس التنفيذي لمجموعة طلعت مصطفى القابضة، أن السوق العقارية المصرية تشهد طلبًا حقيقيًا ومتزايدًا على الوحدات السكنية، يقدر بنحو مليون وحدة سنويًا، معتبرًا أن وصف هذا الطلب بأنه فقاعة عقارية لا يستند إلى أسس علمية، في ظل ارتفاع معدلات بيع الوحدات لدى الشركات العاملة في القطاع خلال السنوات الخمس الماضية.
- Mon 14 Dec | https://www.youlyou.com/ | هشام طلعت مصطفى: التقليد الأعمى أكبر خطأ يقع فيه المطورون خلال الطفرات العقارية
  https://www.youlyou.com/117848
- Mon 14 Dec | https://www.youlyou.com/ | هشام طلعت مصطفى: لو كنت مستشارًا للحكومة لأوصيت بتوفير تمويل عقاري طويل الأجل يصل لـ30 عامًا
  https://www.youlyou.com/117806
- Mon 14 Dec | بوابة أخبار اليوم الإلكترونية | سحر طلعت مصطفى: «سياحة النواب» تتابع تنفيذ خطة عملها وتناقش طلبات الإحاطة والملفات الرقابية
  https://akhbarelyom.com/news/newdetails/4923365/1/سحر-طلعت-مصطفى--سياحة-النواب-تتابع-تنفيذ
- Mon 14 Dec | https://www.youlyou.com/ | ليس البيع فقط.. هشام طلعت مصطفى يكشف معادلة النجاح في السوق العقارية
  https://www.youlyou.com/117642
## ETEL  (8 leads)
- Mon 14 Dec | شبابيك | هل زادت أسعار باقات WE للإنترنت المنزلي؟
  https://shbabbek.com/show/291115
  > هل زادت أسعار باقات WE للإنترنت المنزلي؟ نفى المركز الإعلامي لمجلس الوزراء، اليوم الاثنين الموافق 14 ديسمبر 2026، صحة الأنباء المتداولة بشأن تساؤل المواطنين حول هل زادت أسعار باقات WE للإنترنت المنزلي، مؤكدا استقرار وثبات الأسعار الحالية دون أي تغيير. قائمة أسعار باقات WE للإنترنت المنزلي الحالية بعد نفي الزيادة
- Mon 14 Dec | www.mltzm.com | نواب الاتصالات يطالبون المصرية للاتصالات بخطة زمنية لتحديث الإنترنت في 15 قرية بالمنيا
  https://www.mltzm.com/23893
  > نواب الاتصالات يطالبون المصرية للاتصالات بخطة زمنية لتحديث الإنترنت في 15 قرية بالمنيا طالب النائب أحمد بدوي، رئيس لجنة الاتصالات وتكنولوجيا المعلومات بمجلس النواب، الشركة المصرية للاتصالات بتقديم رد رسمي يتضمن جدولًا زمنيًا واضحًا لتنفيذ أعمال رفع كفاءة الشبكات والتوسعات في القرى والمناطق المحرومة من خدمات الاتصالات والإنترنت بمحافظة المنيا.
- Mon 14 Dec | المصري اليوم | «النواب» يطالب برد رسمي من «المصرية للاتصالات» يتضمن الجدول الزمني لرفع كفاءة بعض الشبكات بالمنيا
  https://www.almasryalyoum.com/news/details/4438099
  > «النواب» يطالب برد رسمي من «المصرية للاتصالات» يتضمن الجدول الزمني لرفع كفاءة بعض الشبكات بالمنيا
- Mon 14 Dec | https://www.youlyou.com/ | سهم CIB والمصرية للاتصالات ضمن الأسهم القيادية الرابحة اليوم رغم خسائر البورصة
  https://www.youlyou.com/117585
  > 1- ارتفع سهم المصرية للاتصالات بنسبة 2.53% ليغلق عند 136 جنيها 2- صعد سهم البنك التجاري الدولي CIB بنسبة 0.14% مسجلا 124.98 جنيه 3- سجل سهم إي فاينانس ارتفاعا بنسبة 2.12% ليصل إلى 23.59 جنيه 4- ارتفع سهم إيديتا بنسبة 0.81% وأوراسكوم كونستراكشون بنسبة 0.70%
- Mon 14 Dec | إقرأ نيوز | مصر تضاعف سعات ترددات المحمول.. 5 مكاسب منتظرة لمستخدمي WE وفودافون وأورنج وe&
  https://www.iqraa.news/424374/مصر-تضاعف-سعات-ترددات-المحمول-5-مكاسب-م/
- Sun 13 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات»: نستحوذ على 92% من سوق خدمات الاتصالات بالمجتمعات العمرانية المغلقة
  https://fintechgate.net/260048
- Sun 13 Dec | أقرأ 24 | تامر المهدي: مين رئيس المصرية للاتصالات التنفيذي؟ مسيرته من جيزي إلى WE
  https://iqraa24.com/109330/tamer-el-mahdi-telecom-egypt-ceo-profile/
- Sat 12 Dec | جريدة النهار المصرية | 59% من أرباح «المصرية للاتصالات» من «فودافون» و53.5% من القروض تستحق خلال عام
  https://www.alnaharegypt.com/1208566
## PHDC  (6 leads)
- Mon 14 Dec | المصدر | ماكدونالدز مصر تفتتح فرعًا جديدًا بمشروع بالم هيلز أكتوبر
  https://www.almasdar.com/177032
  > ماكدونالدز مصر تفتتح فرعًا جديدًا بمشروع بالم هيلز أكتوبر
- Mon 14 Dec | اليوم السابع | صفقات الكبار.. 3.3 مليون سهم شراء في العربية للأسمنت.. وبيع 400 ألف في بالم هيلز
  https://www.youm7.com/story/2026/12/14/صفقات-الكبار-3-3-مليون-سهم-شراء-في-العربية-للأسمنت/7654564
  > شهدت تعاملات الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم بالبورصة المصرية، خلال جلسة تداول أمس الأحد، تنفيذ 27 عملية شراء وبيع على أسهم 21 شركة مقيدة، تضمنت 18 عملية شراء و9 عمليات بيع، وسط تحركات لافتة على أسهم العربية للأسمنت والجيزة العامة للمقاولات والاستثمار العقاري ومستشفى النزهة الدولي والعربية للصناعات المعدنية والاستثمارات الصناعية.
- Mon 14 Dec | https://www.youlyou.com/ | بالم هيلز تسجل بيع 400 ألف سهم.. تفاصيل تعاملات كبار المساهمين بالبورصة
  https://www.youlyou.com/117121
  > 1- باع أحد الداخليين بشركة بالم هيلز للتعمير 400 ألف سهم خلال جلسة 13 ديسمبر 2026 2- سجل مساهم رئيسي في مستشفى النزهة الدولي أكبر عملية بيع بكمية 502 ألف سهم 3- اشترى أحد الداخليين بالجيزة العامة للمقاولات والاستثمار العقاري 3,198,498 سهما 4- اشترت مجموعة مرتبطة بأحد الداخليين في العربية للأسمنت 3 ملايين سهم
- Sun 13 Dec | أصول مصر | الأسهم العقارية بالبورصة المصرية.. المطورون العرب وبالم هيلز تتصدران الارتفاعات الأحد
  https://www.osoulmisrmagazine.com/454807
  > الأسهم العقارية بالبورصة المصرية.. المطورون العرب وبالم هيلز تتصدران الارتفاعات الأحد تراجعت غالبية أسهم الشركات العقارية المدرجة بالبورصة المصرية في ختام تعاملات جلسة اليوم الأحد، إذ انخفضت أسهم 8 شركات، مقابل ارتفاع سهمين. تصدر سهم عامر جروب قائمة الأسهم العقارية الأكثر تراجعاً، بنسبة 2.90%، ليغلق عند مستوى 3.68 جنيه، مقابل 3.79 جنيه بنهاية الجلسة السابقة.
- Sun 13 Dec | https://www.youlyou.com/ | القلعة وسيدبك وبالم هيلز تقود ارتفاعات الأسهم القيادية بالبورصة.. وإي إف جي تتراجع 4.7%
  https://www.youlyou.com/116384
- Sun 13 Dec | بوابة التكنولوجيا المالية | «بالم هيلز» تدرس تنفيذ مشروعين عقاريين جديدين بالشراكة مع «جهاز مستقبل مصر»
  https://www.fintechgate.net/260022
## SWDY  (3 leads)
- Tue 15 Dec | https://www.youlyou.com/ | أحمد السويدي يضمن التزامات 4 شركات تابعة للسويدي إليكتريك أمام بنك الأردن.. تفاصيل
  https://www.youlyou.com/118457
  > 1- وافق مجلس إدارة السويدي إليكتريك بالإجماع على تقديم ضمان مصرفي بقيمة 170 مليون دولار لصالح بنك الأردن وبنك الأردن فرع البحرين 2- يغطي الضمان التزامات 4 شركات تابعة للمجموعة في مصر والسعودية والبحرين بموجب تسهيلات ائتمانية مزمع إبرامها مع البنك
- Tue 15 Dec | مباشر | السويدي إليكتريك" تقر تعديل تسهيل بـ300 مليون دولار وكفالة لصالح بنك الأردن
  https://www.mubasher.info/news/21593003/السويدي-إليكتريك-تقر-تعديل-تسهيل-بـ300-مليون-دولار-وكفالة-لصالح-بنك-الأردن
  > القاهرة - مباشر: قررت شركة السويدي إليكتريك؛ تعديل تسهيل ائتماني وإقرار كفالة مؤسسية لصالح بنك الأردن. تقرر تعديل اتفاقية التسهيل الدوار المبرمة مع البنك الأفريقي للتصدير والاستيراد (أفريكسيم بنك) بمبلغ لا يتجاوز 300 مليون دولار.
- Sun 13 Dec | بوابة التكنولوجيا المالية | «السويدي» تصنع معدات الري المحوري محليًا بنسبة 100% لمشروعات «جهاز مستقبل مصر» بالداخل والخارج
  https://fintechgate.net/260025
  > شراكة تستهدف زيادة الصادرات المصرية «السويدي» تصنع معدات الري المحوري محليًا بنسبة 100% لمشروعات «جهاز مستقبل مصر» بالداخل والخارج
## ORAS  (8 leads)
- Tue 15 Dec | المصري اليوم | تحالف أوراسكوم للإنشاءات يبدأ إنتاج المياه المعالجة المستدامة فى أبوظبي
  https://www.almasryalyoum.com/news/details/4438543
  > تحالف أوراسكوم للإنشاءات يبدأ إنتاج المياه المعالجة المستدامة فى أبوظبي أعلنت شركة أوراسكوم كونستراكشون بى.
- Mon 14 Dec | EnterpriseAM | أسهم أوراسكوم كونستراكشون تصعد عقب إنجاز جديد في مشروع لتحلية المياه + أبوظبي للاستثمار والتطوير تبدأ تشغيل مصنع لحديد التسليح في مصفح
  https://enterpriseam.com/uae-ar/2026/12/15/أسهم-أوراسكوم-كونستراكشون-تصعد-عقب-إن/
  > أسهم أوراسكوم كونستراكشون تصعد عقب إنجاز جديد في مشروع لتحلية المياه
- Mon 14 Dec | آراب فاينانس | أوراسكوم كونستراكشون تبدأ إنتاج المياه المعالجة بمشروع ويف في الإمارات
  https://www.arabfinance.com/ar/news/newdetails/أوراسكوم-كونستراكشون-تبدأ-إنتاج-المياه-المعالجة-بمشروع-ويف-في-الإمارات
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (1 leads)
- Mon 14 Dec | ad-hoc-news.de | Fawry stock capital plan doubles paid-in capital to EGP 3.4bn
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/fawry-stock-capital-plan-doubles-paid-in-capital-to-egp-3-4bn/70669647
  > Fawry plans to double its issued and paid-in capital to about EGP 3.41 billion after the Financial Regulatory Authority approved the proposal on Wednesday, December 9, 2026.
## ABUK  (3 leads)
- Sun 13 Dec | عالم الطاقة | أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية
  https://www.alamaltaqa.com/52433
  > أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية حصولها على شهادة التحقق الدولية للبصمة الكربونية للشركة الصادرة عن جهة التحقق الدولية المستقلة (TUV HELLAS (TÜV NORD باليونان، وفقاً لمتطلبات المواصفة الدولية 1:2018-14064 ISO، حيث تمت أعمال المراجعة والتحقق وفقاً للمواصفة الدولية .ISO 14064-3:2019
- Sun 13 Dec | اخبارك نت | «أبوقير للأسمدة» تحصل على شهادة البصمة الكربونية وتصدر إعلانات بيئية لمنتجاتها الرئيسية | أموال الغد
  https://akhbarak.net/news/details/49605291/4/أبوقير-للأسمدة-تحصل-على-شهادة-البصمة-الكربونية-وتصدر-إعلانات-بيئية-لمنتجاتها-الرئيسية-أموال-الغد
  > أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية نجاحها في الحصول على شهادة التحقق الدولية للبصمة الكربونية للشركة، إلى جانب إصدار ونشر الإعلانات البيئية لعدد من منتجاتها الرئيسية على منصة دولية متخصصة، في خطوة تستهدف تعزيز الاستدامة البيئية ورفع القدرة التنافسية لمنتجاتها بالأسواق العالمية.
- Sun 13 Dec | جريدة البورصة | "أبو قير للأسمدة" تحصل على شهادة دولية للبصمة الكربونية لمنتجاتها
  https://alborsaanews.com/2026/12/13/2013104
  > كشفت شركة أبو قير للأسمدة والصناعات الكيماوية، عن نجاحها في الحصول على شهادة التحقق الدولية للبصمة الكربونية للشركة. بالإضافة إلى إصدار الإعلانات البيئية لعدد من منتجاتها الرئيسية ونشرها على منصة دولية متخصصة، لتصبح أول شركة في قطاع الأسمدة المصري تجمع بين الإنجازين.
## HRHO  (8 leads)
- Mon 14 Dec | صحيفة صدى الالكترونية | الدكتورة يومي تستعرض خاتمًا ألماسيًا وحقيبة هيرميس نادرة بمئات الآلاف من الدولارات.. فيديو وصور
  https://slaati.com/2026/12/14/p2886404.html
  > لفتت المؤثرة اللبنانية يمنى خوري، المعروفة باسم “الدكتورة يومي”، الأنظار خلال أحدث ظهور لها عبر حسابها على “إنستغرام”، بعدما استعرضت خاتمًا مرصعًا بالألماس وحقيبة فاخرة من علامة هيرميس.
- Mon 14 Dec | الراي | «هيرميس»: الإنفاق الرأسمالي والإصلاحات مفتاح بنوك الكويت لتسريع نمو قروضها 2027
  https://www.alraimedia.com/article/10885910/اقتصاد/هيرميس-الإنفاق-الرأسمالي-والإصلاحات-مفتاح-بنوك-الكويت-لتسريع-نمو-قروضها-2027
  > توقعت زيادة الأرباح المجمعة مصرفياً 10 في المئة وارتفاع الائتمان إلى 11 في المئة «هيرميس»: الإنفاق الرأسمالي والإصلاحات مفتاح بنوك الكويت لتسريع نمو قروضها 2027 - 15 في المئة قفزة سنوية بدخل الرسوم والعمولات - نمو الودائع تفوّق على القروض منذ مارس 2026 - 28 في المئة من إجمالي الودائع لصالح المؤسسات الحكومية [Figures on the page: consolidated; one quarter. Check which one each figure is.]
- Mon 14 Dec | بوابة التكنولوجيا المالية | «أحمد شمس» رئيس قطاع البحوث في «إي إف جي القابضة»: صدمة الطاقة وطفرة الذكاء الاصطناعي تختبران صمود الاقتصاد العالمي في 2027
  https://www.fintechgate.net/260138
  > ارتفاع الديون وتكلفة التمويل ومخاطر تكرار فقاعة «الدوت كوم» تهدد استدامة النمو «أحمد شمس» رئيس قطاع البحوث في «إي إف جي القابضة»: صدمة الطاقة وطفرة الذكاء الاصطناعي تختبران صمود الاقتصاد العالمي في 2027
- Mon 14 Dec | Daily News Egypt | EFG Holding signs AWS enterprise agreement to move to cloud and AI
  https://dailynewsegypt.com/2026/12/14/efg-holding-signs-aws-enterprise-agreement-to-move-to-cloud-and-ai/
  > EFG Holding has signed an enterprise agreement with Amazon Web Services (AWS) to advance its cloud-first, AI-powered technology strategy, the Egyptian financial group said on Monday.
- Mon 14 Dec | International Financing Review | Middle East Equity House: EFG Hermes
  https://www.ifre.com/ifr-awards/2502709/middle-east-equity-house-efg-hermes
- Mon 14 Dec | الدليل المصري | “إي إف جي هيرميس”: التضخم وأسعار الوقود يزيدان من احتمالات رفع الفائدة في مصر>
  https://nile.egypt140.com/98415/إي-إف-جي-هيرميس-التضخم-وأسعار-الوقود-ي/
- Mon 14 Dec | الرئيس نيوز | بعد صعود التضخم لـ14.3%.. «جولدمان ساكس» و«هيرميس» تتوقعان رفع الفائدة في مصر 1%| عاجل
  https://www.alraeesnews.com/352057
- Mon 14 Dec | مباشر | العنوان :سندات أي اف جي هيرميس للتوريق اصدار ثاني برنامج تاسع شريحة ج ديسمبر 2030 (EGBFGSC2P9CCV) يعلن عن توزيع كوبون السند رقم (27)المصدر : سندا
  https://www.mubasher.info/news/eg/now/announcements/4198069/العنوان-سندات-أي-اف-جي-هيرميس-للتوريق-اصدار-ثاني-برنامج-تاسع-شريحة-ج-ديسمبر-2030-EGBFGSC2P9CCV-يعلن-عن-توزيع-كوبون-السند-رقم-27-المصدر-سندا
## CLHO  (1 leads)
- Sun 13 Dec | ad-hoc-news.de | Cleopatra Hospitals stock: Q3 net profit falls 6.3%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-q3-net-profit-falls-6-3-prozent/70669575
  > Cleopatra Hospitals Group's consolidated net profit fell 6.3 percent year over year to EGP 252.02 million in the third quarter of 2026, according to IntelliNews. The company released the results on December 7 for the quarter ended September 30. Quarterly revenue increased 38.79 percent year over year to EGP 2.69 billion. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
## JUFO  (7 leads)
- Mon 14 Dec | بوابة الوفد الإلكترونية | "جهينة" تنفي توقعها تحقيق إيرادات تتجاوز 44 مليار جنيه عام 2027
  https://www.alwafd.news/6023493
  (page: did not load (403))
- Mon 14 Dec | https://www.youlyou.com/ | حملة رقابية بجهينة تسفر عن تحرير 19 محضر مخالفة للمحال والمطاعم والمخابز
  https://www.youlyou.com/117244
  > شنت الوحدة المحلية لمركز ومدينة جهينة حملة رقابية مكبرة، بالتعاون مع إدارتي التموين والطب البيطري، للتفتيش على المحال العامة ومحال الجزارة والمطاعم والمخابز السياحية بنطاق المدينة، وأسفرت الحملة عن تحرير 19 محضر مخالفة متنوعة.
- Mon 14 Dec | جريدة البورصة | "جهينة" تنفي إصدار توقعات بشأن إيرادات وأرباح 2026 و2027
  https://alborsaanews.com/2026/12/14/2013341
  > نفت شركة جهينة للصناعات الغذائية، إصدار أي مؤشرات مالية عن العام المالي الحالي 2026 أو توقعات بشأن نتائج أعمالها خلال عام 2027. جاء ذلك ردًا على ما تم تداوله بشأن استهداف الشركة تحقيق إيرادات تتجاوز 44 مليار جنيه وصافي أرباح بقيمة 3.2 مليار جنيه. [Figures on the page: consolidated; unaudited or preliminary; nine months; first half. Check which one each figure is.]
- Mon 14 Dec | مباشر | ​"جهينة" تنفي توقعها تحقيق 44 مليار جنيه إيرادات في 2027
  https://www.mubasher.info/news/21592768/جهينة-تنفي-توقعها-تحقيق-44-مليار-جنيه-إيرادات-في-2027
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 14 Dec | ad-hoc-news.de | Juhayna stock: EGP 1.73 billion Enmaa farm expansion under way
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/juhayna-stock-egp-1-73-billion-enmaa-farm-expansion-under-way/70669678
- Sun 13 Dec | مباشر | جهينة للصناعات الغذائية ش م م (JUFO) - التقديرات | مباشر
  https://www.mubasher.info/markets/EGX/stocks/JUFO/estimates
- Sat 12 Dec | https://www.youlyou.com/ | جهينة تستضيف 40 خبيرًا ومستثمرًا دوليًا وتوسّع مزرعة «إنماء» باستثمارات 1.73 مليار جنيه
  https://www.youlyou.com/115645
## MFPC  (8 leads)
- Mon 14 Dec | https://www.youlyou.com/ | لأول مرة في مصر.. موبكو تبدأ مشروع التقاط وتخزين الكربون في بئر بترولي ناضب
  https://www.youlyou.com/117870
  > 1- مصر تنفذ لأول مرة مشروعا تجريبيا لالتقاط وتخزين ثاني أكسيد الكربون من مصانع موبكو بدمياط. 2- المشروع يستهدف نقل الانبعاثات عبر خطوط جاسكو لتخزينها في بئر «بسنت 2» التابع لشركة الوسطاني للبترول. 3- تكنولوجيا التقاط وتخزين الكربون تستهدف خفض البصمة الكربونية للمنتجات المصرية وتعزيز تنافسيتها التصديرية.
- Mon 14 Dec | جريدة باور نيوز الاخبارية | بالشراكة بين شركة مصر لإنتاج الأسمدة «موبكو» ومؤسسة ساعد للتنمية والتطوير، .. محافظ دمياط يشهد افتتاح المعمل الرقمي بمدرسة النور للمكفوفين
  https://powernews.cc/?p=296529
  > شهد الأستاذ الدكتور حسام الدين فوزي، محافظ دمياط، اليوم الأحد، افتتاح المعمل الرقمي بمدرسة النور للمكفوفين، والذي تم تنفيذه بالشراكة بين شركة مصر لإنتاج الأسمدة «موبكو» ومؤسسة ساعد للتنمية والتطوير، في إطار جهود دعم وتمكين الطلاب المكفوفين، وإتاحة فرص تعليمية متطورة تسهم في تعزيز استفادتهم من التكنولوجيا الحديثة ودمجهم في المجتمع.
- Mon 14 Dec | بترونيوز | موبكو تفتتح معملًا رقميًا بمدرسة النور للمكفوفين بدمياط
  https://petro-news.com/185507
  (page: did not load (403))
- Mon 14 Dec | شبكة تواصل الإخبارية | موبكو تفتتح معملًا رقميًا بمدرسة النور للمكفوفين في دمياط
  https://twaslnews1.twaslnews.com/9538989/
  (page: did not load (403))
- Sun 13 Dec | جريدة حابي | ملف.. أصداء إيجابية لصفقة استحواذ موبكو وأبو قير للأسمدة
  https://hapijournal.com/2026/12/13/ملف-أصداء-إيجابية-لصفقة-استحواذ-موبكو/
- Sun 13 Dec | شبكة تواصل الإخبارية | أحمد سالم: صفقة استحواذ موبكو وأبو قير خطوة إيجابية لتعظيم القيمة الاستثمارية
  https://twaslnews1.twaslnews.com/9459899/
- Sun 13 Dec | شبكة تواصل الإخبارية | محمد عياد: تبادل الأسهم الأنسب لتنفيذ صفقة موبكو وأبو قير مع الحفاظ على حقوق صغار المساهمين
  https://twaslnews1.twaslnews.com/9459577/
- Sun 13 Dec | شبكة تواصل الإخبارية | مصطفى فوزي: صفقة استحواذ موبكو وأبو قير تؤدي لتكوين أكبر منتج لليوريا في مصر
  https://twaslnews1.twaslnews.com/9457749/
## EAST  (2 leads)
- Sat 12 Dec | Pioneers Misr | «الشرقية للدخان» تتصدر الأسهم الأكثر تداولًا بالبورصة المصرية بقيمة 1.87 مليار جنيه خلال أسبوع
  https://pioneersmisr.com/125538/
  > تصدرت شركة الشرقية للدخان «إيسترن كومباني» قائمة الأسهم الأكثر تداولًا من حيث قيمة التعاملات بالبورصة المصرية خلال الأسبوع الممتد من 6 إلى 10 ديسمبر 2026، بقيمة تداول بلغت 1.87 مليار جنيه، وفقًا للتقرير الأسبوعي للبورصة المصرية.
- Sat 12 Dec | جريدة المال | الشرقية للدخان تتصدر الأسهم الأكثر تداولًا بالبورصة بقيمة 1.88 مليار جنيه خلال أسبوع
  https://almalnews.com/2153284/الشرقية-للدخان-تتصدر-الأسهم-الأكثر-تداولًا-بالبورصة/
  > تصدر سهم «الشرقية - إيسترن كومباني» قائمة الأسهم الأكثر نشاطًا من حيث قيمة التداول في السوق الرئيسي (بدون الصفقات) خلال تعاملات الأسبوع المنتهي، وسجل قيمة تداول بلغت 1.88 مليار جنيه بنسبة 6.1% من إجمالي التداول، بحجم تداول وصل إلى 55.96 مليون ورقة، وأغلق عند 33.81 جنيه مرتفعًا بنسبة 0.12%.
## EFIH  (8 leads)
- Tue 15 Dec | شبكة تواصل الإخبارية | «إي فاينانس» تقرر توزيع 410 ملايين جنيه نقدًا على المساهمين عن النصف الأول من 2026
  https://twaslnews1.twaslnews.com/9590915/
  (page: did not load (403))
- Tue 15 Dec | جريدة المال | البورصة تعلن نهاية حق وموعد توزيع كوبون إي فاينانس للاستثمارات
  https://almalnews.com/2153952/البورصة-تعلن-نهاية-حق-وموعد-توزيع-كوبون/
  > نهاية حق وموعد توزيع كوبون شركة إي فاينانس للاستثمارات المالية والرقمية. وبحسب إفصاح الشركة المرسل إلى البورصة المصرية اليوم، ينتهي الحق في التوزيع النقدي لحامل ومشتري السهم حتى نهاية جلسة تداول يوم الأحد 27 ديسمبر 2026. ومن المقرر توزيع الكوبون رقم (20) بواقع 0.1136524318 جنيه للسهم الواحد اعتباراً من الأربعاء 30 ديسمبر 2026. [Figures on the page: standalone; consolidated; nine months. Check which one each figure is.]
- Tue 15 Dec | شبكة تواصل الإخبارية | بورصة مصر تعلن نهاية حق وموعد توزيع كوبون "إي فاينانس للاستثمارات" | مباشر
  https://twaslnews1.twaslnews.com/9588042/
  (page: did not load (403))
- Tue 15 Dec | https://www.youlyou.com/ | إي فاينانس تقرر توزيع 11.36 قرش نقدا لكل سهم.. اعرف موعد الصرف
  https://www.youlyou.com/118416
  > 1- قررت شركة إي فاينانس للاستثمارات المالية والرقمية توزيع الكوبون رقم 20 بواقع 11.365 قرش للسهم الواحد 2- يبدأ صرف التوزيعات النقدية للمساهمين اعتبارا من 30 ديسمبر 2026 3- حددت الشركة يوم الأحد 27 ديسمبر 2026 آخر موعد لشراء السهم لاستحقاق التوزيعات [Figures on the page: consolidated; first half; attributable to shareholders. Check which one each figure is.]
- Tue 15 Dec | أموال الغد | «إي فاينانس» تقرر توزيع كوبون نقدي بقيمة 0.1136 جنيه للسهم اعتبارًا من 30 ديسمبر
  https://amwalalghad.com/2026/12/15/إي-فاينانس-تقرر-توزيع-كوبون-نقدي-بقي/
- Tue 15 Dec | مباشر | بورصة مصر تعلن نهاية حق وموعد توزيع كوبون "إي فاينانس للاستثمارات"
  https://www.mubasher.info/news/21592990/بورصة-مصر-تعلن-نهاية-حق-وموعد-توزيع-كوبون-إي-فاينانس-للاستثمارات
- Sun 13 Dec | مجلة البوصلة الاقتصادية | البورصة توافق على قيد أسهم زيادة رأسمال "إي فاينانس" تمهيداً للاستحواذ على "تمويلي"
  https://www.alboslanews.com/أسواق-مال/البورصة-توافق-على-قيد-أسهم-زيادة-رأسمال-إي-فاينانس-تمهيداً-للاستحواذ-على-تمويلي-432406
- Sun 13 Dec | شبكة تواصل الإخبارية | البورصة توافق على زيادة رأسمال إي فاينانس إلى 1.8 مليار جنيه عبر مبادلة أسهم تمويلي
  https://twaslnews1.twaslnews.com/9456256/
## BQDC  (6 leads)
- Tue 15 Dec | شبكة تواصل الإخبارية | الريال السعودي في البنوك اليوم الثلاثاء.. أبوظبي الإسلامي الأعلى شراءً وبنك القاهرة الأقل بيعاً
  https://twaslnews1.twaslnews.com/9591017/
  (page: did not load (403))
- Mon 14 Dec | بنكي | تطور صافي أرباح بنك القاهرة خلال 3 سنوات
  https://www.bankygate.com/204026
  > واصل بنك القاهرة تحقيق نمو في صافي أرباحه خلال السنوات الثلاث الماضية، ليسجل 12.669 مليار جنيه بنهاية سبتمبر 2026، مقابل 12.571 مليار جنيه خلال الفترة نفسها من 2025، و8.639 مليار جنيه بنهاية سبتمبر 2024، و4.543 مليار جنيه بنهاية سبتمبر 2023، بما يعكس تطورًا ملحوظًا في قدرة البنك على تحقيق الأرباح وتعزيز نتائجه المالية.
- Mon 14 Dec | شبكة تواصل الإخبارية | 178.8 % نموًا بصافي أرباح بنك القاهرة خلال 3 سنوات
  https://twaslnews1.twaslnews.com/9567833/
  (page: did not load (403))
## EGAL  (1 leads)
- Mon 14 Dec | ad-hoc-news.de | Egypt Aluminum stock plans 300,000 tonnes of new capacity
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egypt-aluminum-stock-plans-300-000-tonnes-of-new-capacity/70669627
  > Egypt Aluminum plans to expand production and exports through a partnership with Trafigura, according to a report published by WNW on December 10, 2026. The expansion would add about 300,000 tonnes of annual capacity at the company's Nag Hammadi complex and bring total output close to 600,000 tonnes.
## AMOC  (3 leads)
- Sat 12 Dec | جريدة البورصة | "أموك".. زيادة أسعار المنتجات تدعم الربحية
  https://alborsaanews.com/2026/12/12/2012976
  > تتجه الأنظار إلى سهم الإسكندرية للزيوت المعدنية “أموك”، في ظل تحريك أسعار المنتجات البترولية محليًا الأسبوع الماضي، وما قد يتيحه ذلك من فرص لتحسين القيمة البيعية لمنتجات الشركة، التي تشمل السولار والجازولين والمازوت والنافتا والزيوت المعدنية.
- Sat 12 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - آراء المحللين | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/analyst-opinion
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 12 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - التقسيم | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/segmentation
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (2 leads)
- Sun 13 Dec | https://www.youlyou.com/ | القلعة وسيدبك وبالم هيلز تقود ارتفاعات الأسهم القيادية بالبورصة.. وإي إف جي تتراجع 4.7%
  https://www.youlyou.com/116384
  > 1- القلعة للاستثمارات المالية تتصدر ارتفاعات الأسهم القيادية بنسبة 8.47% إلى 5.76 جنيه 2- مجموعة إي إف جي القابضة تتصدر التراجعات بنسبة 4.7% إلى 25.16 جنيه 3- إي فاينانس تتراجع 4.07% وراية القابضة تهبط 3.10% 4- سهم القلعة يتصدر كميات التداول بنحو 168.8 مليون سهم 5- البنك التجاري الدولي يتراجع 0.56% وطلعت مصطفى تنخفض 1.83%
- Sat 12 Dec | EnterpriseAM | Saudi crude is loading again at Sidi Kerir terminal after ten days without a cargo
  https://enterpriseam.com/egypt/2026/12/13/saudi-crude-is-loading-again-at-sidi-kerir-terminal-after-ten-days-without-a-cargo/
  > IN TODAY’S ISSUE: The IMF has signed our last check. The Fund cleared the final reviews of our program on Friday, releasing about USD 2.3 bn four days before the program expires on 15 December and bringing total disbursements to about USD 9.5 bn.
## EFID  (5 leads)
- Tue 15 Dec | اخبارك نت | «إيديتا» تستعد لبدء تشغيل مصنعها الجديد بأكتوبر نهاية الربع الأول 2027 | أموال الغد
  https://www.akhbarak.net/news/details/49608820/4/إيديتا-تستعد-لبدء-تشغيل-مصنعها-الجديد-بأكتوبر-نهاية-الربع-الأول-2027-أموال-الغد
  > تستعد شركة إيديتا للصناعات الغذائية لبدء التشغيل الفعلي لمصنعها الجديد بمدينة السادس من أكتوبر بنهاية الربع الأول من عام 2027، ضمن خطة توسعية تستهدف تعزيز قدراتها الإنتاجية ومواكبة نمو الطلب على منتجاتها في السوقين المحلية والإقليمية.
- Tue 15 Dec | أموال الغد | «إيديتا» تدعو لجمعية غير عادية لمناقشة تخفيض رأس المال إلى 416.7 مليون جنيه
  https://amwalalghad.com/2026/12/15/إيديتا-تدعو-لجمعية-غير-عادية-لمناقش/
  > دعت شركة « الغذائية» مساهميها لحضور اجتماع الجمعية العامة غير العادية المقرر انعقاده يوم الأحد 27 ديسمبر 2026، لمناقشة تخفيض رأس المال المصدر من 418.9 مليون جنيه إلى 416.7 مليون جنيه، من خلال إعدام أسهم الخزينة.
- Mon 14 Dec | جريدة المال | إيديتا: نمو شركات الصناعات الغذائية المدرجة بالبورصة بنسبة تصل إلى 20%
  https://almalnews.com/2153881/إيديتا-نمو-شركات-الصناعات-الغذائية-المدرجة-بالبورصة/
  > قال المهندس أحمد سامي، الرئيس التنفيذي لشركة «إيديتا» للصناعات الغذائية، إن شركات قطاع الصناعات الغذائية المُدرجة في البورصة المصرية سجلت معدلات نمو تصل إلى 20%، بما يعكس قدرة السوق المحلية على استيعاب طاقات إنتاجية جديدة.
## AAPL  (8 leads)
- Tue 15 Dec | AAstocks | Citi Raises Apple Inc. (AAPL.US) TP to USD400, Maintains Buy Rating
  https://www.aastocks.com/en/mobile/news.aspx?newsid=NOW.1559661&newssource=AAFN
  > | Back Zoom + Zoom - |  | | <Research> Citi Raises Apple Inc. (AAPL.US) TP to USD400, Maintains Buy Rating Recommend 0 Positive 0 Negative 3 |  |
- Mon 14 Dec | Investing.com | Apple stock outlook for 2027: overvalued at current price, analysts see limited upside
  https://www.investing.com/news/stock-market-news/apple-stock-outlook-for-2027-overvalued-at-current-price-analysts-see-limited-upside-93CH-5085822
  (page: did not load (403))
- Mon 14 Dec | Investor's Business Daily | Apple Inks First Offshore Wind Deal, Trailing Microsoft, Alphabet and Amazon
  https://www.investors.com/news/apple-stock-iphone-german-north-sea-offshore-wind-100mw/
  > Better late than never? Apple (AAPL) inked its first offshore wind deal, a 100MW power purchase agreement with German energy giant EnBW, trailing similar moves by tech peers Microsoft (MSFT), Alphabet (GOOGL) and Amazon (AMZN) by several years.
## MSFT  (8 leads)
- Tue 15 Dec | The Motley Fool | Nvidia's Fastest-Growing Customers Aren't Microsoft or Meta. But They're Growing by 195%.
  https://www.fool.com/investing/2026/12/15/nvidia-s-fastest-growing-customers-aren-t-microsoft-or-meta-but-they-re-growing-by-195/
  > By Ryan Vanzo – - Hyperscalers now account for about 56% of Nvidia's data center sales, down from about 69% a year ago. When you picture Nvidia's (NVDA -3.07%) biggest buyers, you probably think of Microsoft, Meta Platforms, and the other cloud giants. But in Nvidia's fiscal third quarter, which ended Oct.
- Tue 15 Dec | AD HOC NEWS | Microsoft stock at EUR 402.00, down 1.03% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/microsoft-stock-at-eur-402-00-down-1-03-prozent-before-xetra/70673563
  > Microsoft operates across software, digital services, cloud computing and gaming. On Xetra, the stock closed at EUR 406.20 on Monday, December 14, 2026. Microsoft's Business and Market Position
- Tue 15 Dec | Pluang | Microsoft’s latest 20% drop follows mixed histo...
  https://pluang.com/en/news-feed/saham-microsoft-turun-20-persen-dan-kinerja-historis
  (page: did not load (403))
- Tue 15 Dec | Nasdaq | Microsoft Stock Just Fell 20% From Its Record High for the 15th Time Since 1986. History Says What Came Next.
  https://www.nasdaq.com/articles/microsoft-stock-just-fell-20-its-record-high-15th-time-1986-history-says-what-came-next
  (page: did not load (403))
- Tue 15 Dec | TradingKey | Can Microsoft Stock Reach $1,000 by 2030?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262348915-can-microsoft-reach-1000-by-2030-tradingkey
- Tue 15 Dec | Gotrade | Microsoft Stock (MSFT) Falls 2.7% After Azure Outages (Dec 14)
  https://www.heygotrade.com/en/news/microsoft-msft-stock-news-december-15-2026/
- Tue 15 Dec | TheStreet | Satya Nadella’s Microsoft outage hit 51,000 IndiGo flyers
  https://www.thestreet.com/travel/satya-nadellas-microsoft-outage-hit-51000-indigo-flyers
- Tue 15 Dec | Yahoo Finance | Microsoft (MSFT) Said An Internal Glitch Caused Its Azure Storage Outage
  https://finance.yahoo.com/technology/articles/microsoft-msft-said-internal-glitch-001306188.html
## NVDA  (8 leads)
- Tue 15 Dec | The Motley Fool | Nvidia's Fastest-Growing Customers Aren't Microsoft or Meta. But They're Growing by 195%.
  https://www.fool.com/investing/2026/12/15/nvidia-s-fastest-growing-customers-aren-t-microsoft-or-meta-but-they-re-growing-by-195/
  > By Ryan Vanzo – - Hyperscalers now account for about 56% of Nvidia's data center sales, down from about 69% a year ago. - Over the past year, neoclouds, AI labs, governments, and other businesses increased their purchases of Nvidia chips faster than the cloud giants did.
- Tue 15 Dec | Yahoo Finance | Nvidia Reportedly Extends AI Chip Payment Terms For Top Customers – Stops Sale Of Approved Chips To Chinese Customers
  https://finance.yahoo.com/technology/ai/articles/nvidia-reportedly-extends-ai-chip-074200619.html
  > Nvidia Reportedly Extends AI Chip Payment Terms For Top Customers – Stops Sale Of Approved Chips To Chinese Customers - Nvidia has told Chinese customers it is suspending shipments of several AI chips that comply with U.S.
- Tue 15 Dec | Reuters | Asia stocks hit three-week low as Nvidia, Oracle add to AI worries
  https://www.reuters.com/world/china/global-markets-global-markets-2026-12-15/
  (page: did not load (401))
- Tue 15 Dec | TradingView | NVDA: Nvidia Stock Sinks to 18-Month Low as AI Financing Fears Deepen $2.8 Trillion Selloff
  https://www.tradingview.com/news/tradingview:637a9c2fc094b:0-nvda-nvidia-stock-sinks-to-18-month-low-as-ai-financing-fears-deepen-2-8-trillion-selloff/
  > NVDA: Nvidia Stock Sinks to 18-Month Low as AI Financing Fears Deepen $2.8 Trillion Selloff - Nvidia hits fresh 18-month low 📉 Nvidia's fall from grace continues - Nvidia stock NVDA dropped another 3.1% on Monday to close at $123.62, extending its decline from October's record of $243.37 to 49.2%.
- Tue 15 Dec | Business Insider | How to Pronounce Nvidia, According to Nvidia
  https://www.businessinsider.com/how-to-pronounce-nvidia-jensen-huang-2026-12
- Tue 15 Dec | Seeking Alpha | Nvidia gives Amazon up to a year to pay for AI chips - report (NVDA:NASDAQ)
  https://seekingalpha.com/news/4682410-nvidia-gives-amazon-up-to-a-year-to-pay-for-ai-chips---report
- Tue 15 Dec | TipRanks | Cathie Wood Keeps Trimming Nvidia Stock (NVDA). What’s Driving the Selling Spree?
  https://www.tipranks.com/news/cathie-wood-keeps-trimming-nvidia-stock-nvda-whats-driving-the-selling-spree
- Tue 15 Dec | Yahoo Finance | Nvidia halts China shipments of AI chips that comply with U.S. rules- Reuters
  https://finance.yahoo.com/technology/ai/articles/nvidia-halts-china-shipments-ai-055304261.html
## AMZN  (8 leads)
- Tue 15 Dec | AD HOC NEWS | Amazon.com Inc. stock gains 0.69% to EUR 238.23
  https://www.ad-hoc-news.de/boerse/news/vorboerse/amazon-com-inc-stock-gains-0-69-prozent-to-eur-238-23/70673715
  > Amazon operates online retail, advertising, digital services and scalable cloud computing businesses. On Xetra, the stock closed at EUR 236.60 on Monday, December 14, 2026. - Amazon Web Services remains a central part of the company's cloud offering.
- Tue 15 Dec | Seeking Alpha | Nvidia gives Amazon up to a year to pay for AI chips - report (NVDA:NASDAQ)
  https://seekingalpha.com/news/4682410-nvidia-gives-amazon-up-to-a-year-to-pay-for-ai-chips---report
  (page: did not load (403))
- Tue 15 Dec | Simply Wall St | Amazon (AMZN) Stock Looks Reasonable After A 64% Three Year Gain
  https://simplywall.st/stocks/us/retail/nasdaq-amzn/amazoncom/news/amazon-amzn-stock-looks-reasonable-after-a-64-three-year-gai
  > Amazon.com has delivered a 64.4% gain over the past three years, even as the stock has recently eased back. That move puts a spotlight on a simple question for investors: Is the current US$253.28 share price still in line with the cash the business is expected to generate over time?
## GOOGL  (8 leads)
- Tue 15 Dec | AD HOC NEWS | Alphabet stock at EUR 250.53, down 0.80% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/alphabet-stock-at-eur-250-53-down-0-80-prozent-before-xetra/70673698
  > Alphabet is the parent company of Google, with businesses spanning online advertising, search and cloud services. On Xetra, the stock closed at EUR 252.55 on Monday, December 14, 2026. Alphabet heads toward Xetra - The stock remains part of the US large-cap market represented by the S&P 500. Alphabet stock before Xetra
- Tue 15 Dec | marketscreener.com | Alphabet Inc. : JP Morgan reaffirms its Buy rating
  https://www.marketscreener.com/news/alphabet-inc-jp-morgan-reaffirms-its-buy-rating-ce7850dede8bf62d
  (page: did not load (403))
- Tue 15 Dec | Benzinga | Oracle Shares Gain 1.74% Overnight - Meta Platforms (NASDAQ:META), Alphabet (NASDAQ:GOOGL)
  https://www.benzinga.com/markets/equities/26/12/64148887/oracle-shares-gain-overnight-q2-earnings-ai-cloud-demand
  (page: did not load (403))
## META  (8 leads)
- Tue 15 Dec | Investing.com UK | Form 144 Meta Platforms For: 15 December By Investing.com
  https://uk.investing.com/news/stock-market-news/form-144-meta-platforms-for-15-december-93CH-5036551
  (page: did not load (403))
- Tue 15 Dec | Benzinga | Oracle Shares Gain 1.74% Overnight - Meta Platforms (NASDAQ:META), Alphabet (NASDAQ:GOOGL)
  https://www.benzinga.com/markets/equities/26/12/64148887/oracle-shares-gain-overnight-q2-earnings-ai-cloud-demand
  (page: did not load (403))
- Tue 15 Dec | www.theconnectmoney.com | [Stocks in Focus] Meta Names Madup ‘Agency of the Year’; Shares Touch Limit-Up Intraday
  https://www.theconnectmoney.com/en-us/articles/4812
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | TIKR.com | Opinion: “Ads Based Companies Might Do Very Well” as AI Floods the Market, per Andon Labs. Time to Buy Meta?
  https://www.tikr.com/blog/opinion-ads-based-companies-might-do-very-well-as-ai-floods-the-market-per-andon-labs-time-to-buy-meta?ref=yahoofinance&tlnk=yf-261214-v33m99mf
  > - Meta Platforms (META) could benefit from AI-run businesses competing for advertising space. Its third-quarter revenue rose 26% to $64.6 billion. - At around 20x forward earnings, I think Meta is a Buy, with its established advertising business supporting the investment thesis.
- Tue 15 Dec | kalkine.ca | Which AI Stock Looks Stronger Heading Into 2027: Alphabet on 17.5x or Meta on 19.9x?
  https://kalkine.ca/news/technology/which-ai-stock-looks-stronger-heading-into-2027-alphabet-on-175x-or-meta-on-199x
- Mon 14 Dec | GuruFocus | Is Meta Platforms Inc (META) a Bargain After 4.1% Drop? GF Value Says Undervalued
  https://www.gurufocus.com/news/9255648
- Mon 14 Dec | MarketBeat | Meta Platforms (NASDAQ:META) Stock Falls 4.1% on Analyst Downgrade
  https://www.marketbeat.com/instant-alerts/price-meta-platforms-nasdaq-meta-stock-falls-41-on-analyst-downgrade-2026-12-14/
- Mon 14 Dec | Invezz | Evening digest: Microsoft, Meta report outages, AJ Bell struck with cyberattack
  https://invezz.com/au/news/2026/12/14/evening-digest-microsoft-meta-report-outages-aj-bell-struck-with-cyberattack/
## TSLA  (8 leads)
- Tue 15 Dec | shattered.io | Tesla FSD Supervised: Stock Up 5% on China, AI4 Claim
  https://shattered.io/tesla-fsd-supervised-china-subscription-5-percent-ai4-robotaxi-dec-15/
  > Tesla shares rose about 5% in morning trading on Monday, December 14, 2026, after China appeared on the company’s list of markets eligible for monthly Full Self-Driving (FSD) Supervised subscriptions. On the same day, Elon Musk posted on X that every car built with AI4 hardware can work as a Robotaxi.
- Tue 15 Dec | Trefis | After Tesla’s 31 Big Drops, The S&P 500 Decided The Next Year
  https://www.trefis.com/stock/tsla/articles/634754/after-tesla-s-31-big-drops-the-s-p-500-decided-the-next-year/2026-12-15
  > After Tesla’s 31 Big Drops, The S&P 500 Decided The Next Year - So what: Tesla fell 10.4% on Dec 7, the day merger talks with SpaceX ended, its third 10% day in five months. - Of 28 such drops with a full year after, Tesla was higher 12 months later 24 times, median +98.6%.
- Tue 15 Dec | BeInCrypto | A Small China Update Sends Tesla Stock 5% Higher After SpaceX Merger Collapse
  https://beincrypto.com/why-tesla-stock-rising-spacex-merger/
  (page: did not load (403))
- Tue 15 Dec | Yahoo Finance | ‘All These Things Are Up for Review’: Texas Democrats Reportedly Take Aim at Elon Musk’s Tesla Tax Breaks, SpaceX Privileges
  https://finance.yahoo.com/economy/policy/articles/things-review-texas-democrats-reportedly-040504038.html
  > Elon Musk's companies Tesla Inc. (NASDAQ:TSLA) and Space Exploration Technologies Corp. According to a Reuters review of state records, Musk's companies have received nearly $1.9 billion in tax breaks and grants from Texas over the past decade. However, the incoming Democratic administration plans to examine financial incentives for Tesla and the regulatory privileges SpaceX enjoys.
- Tue 15 Dec | Investor's Business Daily | Dow Jones Futures: S&P 500, Nasdaq, Nvidia Sell Off But Anthropic, SpaceX, Tesla Rally; Oracle Climbs On Earnings
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-sp500-nasdaq/
- Tue 15 Dec | shattered.io | Tesla Erases 10% Merger Gain as SpaceX Recovers Losses
  https://shattered.io/tesla-erases-10-percent-merger-gain-spacex-recovers-losses-dec-15/
- Tue 15 Dec | Gotrade | Tesla Stock (TSLA) Rises 3.8% on Reports of FSD in China (Dec 14)
  https://www.heygotrade.com/en/news/tesla-tsla-stock-news-december-15-2026/
- Tue 15 Dec | shattered.io | Cramer: SpaceX Holders Dodged a Tesla Deal at $1.5T
  https://shattered.io/cramer-spacex-shareholders-tesla-deal-170-billion-gap-1-trillion-hurdle-dec-15/
## JPM  (8 leads)
- Tue 15 Dec | Investing.com India | Comcast stock rating upgraded by JPMorgan on planned NBCU separation
  https://in.investing.com/news/stock-market-news/comcast-stock-rating-upgraded-by-jpmorgan-on-planned-nbcu-separation-93CH-5757634
  (page: did not load (403))
- Tue 15 Dec | Livemint | GAIL (India) shares crash 7% as JPMorgan questions valuation upside: What should investors watch? Can the stock recover?
  https://www.livemint.com/market/stock-market-news/gail-india-shares-crash-7-as-jpmorgan-questions-valuation-upside-what-should-investors-watch-can-the-stock-recover-11797310063578.html
  > Shares of GAIL (India) Ltd slumped around 7% on Tuesday, 15 December, after global investment firm JPMorgan downgraded the state-run gas utility to ‘neutral’ from ‘overweight’, citing pressure on earnings from softer crude oil prices and limited upside following the stock’s recent rally, according to news reports. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Tue 15 Dec | BeInCrypto | JPMorgan Stock Nears a Bear Market After Plunging 19% From Its August High
  https://beincrypto.com/jpmorgan-stock-nears-bear-market/
  (page: did not load (403))
- Tue 15 Dec | Business Today | GAIL stock downgrade: JPMorgan cites four factors but sees no reason to 'Sell'
  https://www.businesstoday.in/markets/stocks/story/gail-stock-downgrade-jpmorgan-cites-four-factors-but-sees-no-reason-to-sell-573285-2026-12-15
  > Shares of GAIL (India) Ltd slipped over 6% on Tuesday after global brokerage JPMorgan downgraded the state-owned natural gas company's rating to 'Neutral' from 'Overweight'. The brokerage cited the potential impact of a fall in crude oil prices on its gas trading, petrochemical and liquefied petroleum gas (LPG) businesses.
- Tue 15 Dec | Pluang | JPMorgan Equity Premium Income ETF (JEPI) Stock Price Today: $55.17
  https://pluang.com/en/asset/usstock/JEPI/11097
- Tue 15 Dec | Cryptopolitan | AI infrastructure spending could hit a ceiling in 2027, JPMorgan executive says
  https://www.cryptopolitan.com/ai-infrastructure-spending-could-hit-a-ceiling-in-2027-jpmorgan-executive-says/
- Tue 15 Dec | 24/7 Wall St. | 'Someone's Gonna Get Hurt,' Jamie Dimon Just Warned About AI Data Center Debt. Here's What His 2006 Subprime Call Did to a 62-Year-Old With $100,000 in Bank Stocks
  https://247wallst.com/investing/2026/12/14/someones-gonna-get-hurt-jamie-dimon-just-warned-about-ai-data-center-debt-heres-what-his-2006-subprime-call-did-to-a-62-year-old-with-100000-in-bank-stocks/
- Tue 15 Dec | Yahoo Finance | JPMorgan Chase (JPM) Faces New Defamation Claim Over Trump Account Closures
  https://finance.yahoo.com/markets/stocks/articles/jpmorgan-chase-jpm-faces-defamation-031302373.html
## XOM  (8 leads)
- Tue 15 Dec | Guyana Chronicle | ExxonMobil Guyana returns as Title Sponsor for 2027 Guyana Energy Conference and Supply Chain Expo
  https://guyanachronicle.com/2026/12/15/exxonmobil-guyana-returns-as-title-sponsor-for-2027-guyana-energy-conference-and-supply-chain-expo/
  (page: did not load (307))
- Tue 15 Dec | Club of Mozambique | Mozambique: ExxonMobil FID expected in January, TotalEnergies LNG project now employs 10,000 — Chapo
  https://clubofmozambique.com/news/mozambique-exxonmobil-fid-expected-in-january-totalenergies-lng-project-now-employs-10000-chapo/
  > “In January, at the latest, we will sign Exxon’s final investment decision and, if all goes well, we will also have another Eni project in the coming years, in addition to the Total project, which currently employs more than 10,000 workers,” said Daniel Chapo, speaking at the 12th National Entrepreneurship Conference in Maputo.
- Tue 15 Dec | Yahoo Finance | Is ExxonMobil’s (XOM) 2030 Plan Reason Enough to Hold It for 5 Years?
  https://finance.yahoo.com/markets/stocks/articles/exxonmobil-xom-2030-plan-reason-012000669.html
  > ExxonMobil Holdings Corporation (NYSE:XOM) earned the seventh spot on our list of the 10 Best Blue Chip Stocks to Buy for Next 5 Years. Five years is long enough for a good business to grow through a full economic cycle, and short enough that the price you pay still matters.
## AVGO  (8 leads)
- Tue 15 Dec | Quantisnow | AVGO: Samueli Foundation proposes to sell 75,313 Broadcom shares
  https://quantisnow.com/insight/amendment-sec-form-144a-filed-by-broadcom-inc-6828483
  (page: did not load (403))
- Tue 15 Dec | TipRanks | Chip Stocks Micron, Broadcom, and AMD Are Rebounding in After-Hours Trading on Monday, December 14. Here’s Why
  https://www.tipranks.com/news/chip-stocks-micron-broadcom-and-amd-stocks-are-rising-in-after-hours-trading-on-monday-december-14-heres-why
  (page: did not load (403))
- Mon 14 Dec | kalkine.com | Samueli Foundation Files to Sell 75,313 Broadcom Shares
  https://kalkine.com/news/announcements/samueli-foundation-files-to-sell-75313-broadcom-shares
  > The Samueli Foundation filed a Form 144 notice on December 14, 2026, disclosing a proposed sale of 75,313 shares of Broadcom Inc. common stock on NASDAQ, with an aggregate market value of $26,702,826.65. - Proposed sale size: 75,313 shares of Broadcom Inc. common stock, valued at $26,702,826.65 in aggregate.
## BRK.B  (8 leads)
- Tue 15 Dec | Anadolu Ajansı | Warren Buffett leaves at least $100,000 to each longtime Berkshire headquarters employee
  https://www.aa.com.tr/en/americas/warren-buffett-leaves-at-least-100-000-to-each-longtime-berkshire-headquarters-employee/4159431
  > Warren Buffett leaves at least $100,000 to each longtime Berkshire headquarters employee Will gives $100M to wife, $20M to each of 3 children while preserving plan to donate vast majority of fortune 15 December 2026•Update: 15 December 2026
- Tue 15 Dec | 1News | What happens to Warren Buffett's massive fortune? And who gets what?
  https://www.1news.co.nz/2026/12/15/what-happens-to-warren-buffetts-massive-fortune-and-who-gets-what/
  > Warren Buffett's will spells out that his wife will receive US$100 million and his three kids will each get US$20 million, but the billionaire also set aside money for all the longtime employees at Berkshire Hathaway headquarters.
- Tue 15 Dec | The Economic Times | Warren Buffett's wife, three children, and longtime employees at Berkshire Hathaway named in his will, but
  https://m.economictimes.com/world/business/warren-buffetts-wife-three-children-and-longtime-employees-at-berkshire-hathaway-named-in-his-will-but-who-will-execute-it-heres-what-we-know/articleshow/136750153.cms
  > Legendary investor Warren Buffett, who passed away on December 1, 2026 (Tuesday), has left behind a huge amount of wealth, which, according to his will, will be distributed among his family members, including his wife, three children, and the employees of longtime employees at Berkshire Hathaway headquarters.
## WMT  (8 leads)
- Tue 15 Dec | AD HOC NEWS | Walmart stock trades at EUR 115.00, up 0.74% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-trades-at-eur-115-00-up-0-74-prozent-before-xetra/70673719
  > Walmart operates an omnichannel retail business spanning stores, websites and mobile devices. On Xetra, the stock closed at EUR 114.16 on Monday, December 14, 2026. - Walmart operates an omnichannel retail business through stores, websites and mobile devices.
- Tue 15 Dec | CNBC TV18 | Walmart-owned Myntra faces India action over alleged FDI violations, shares at risk
  https://www.cnbctv18.com/business/companies/walmart-owned-myntra-faces-india-action-over-alleged-fdi-violations-shares-at-risk-20054681.htm
  > Walmart-owned Myntra faces India action over alleged FDI violations, shares at risk Financial crime investigators are targeting the fashion portal over allegations it routed consumer sales through a dummy company to bypass strict foreign investment bans.
- Tue 15 Dec | Simply Wall St | Walmart (WMT) Faces $535 Million India Penalty Claim And $3 Billion US Lawsuit
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-wmt/walmart/news/walmart-wmt-faces-535-million-india-penalty-claim-and-3-bill
  > - Walmart (NasdaqGS:WMT) is linked to two legal disputes, one in India and one in the US, involving its retail operations. - Indian authorities have reportedly proposed penalties of up to US$535 million against Walmart owned Myntra over alleged breaches of foreign investment e commerce rules.
## V  (8 leads)
- Tue 15 Dec | CryptoRank | Visa drops invite requirement for its Tempo-based AI agent wallet
  https://cryptorank.io/news/feed/134d4-visa-drops-invite-requirement-for-its-tempo-based-ai-agent-wallet
  (page: did not load (403))
- Mon 14 Dec | StockTitan | Visa to Sponsor Rawayana’s 3 Comeback Shows in Venezuela
  https://www.stocktitan.net/news/V/visa-and-rawayana-join-forces-to-celebrate-the-band-s-highly-qe6s2cjtng5q.html
  > Visa and Rawayana Join Forces to Celebrate the Band’s Highly Anticipated Return to Venezuela The band will return to Caracas on April 2, 3 and 4, 2027, as part of its «¿Dónde es el after?Venezuela 2027».
- Mon 14 Dec | kalkine.com | Visa CEO McInerney Gifts 16,820 Shares on Dec. 10
  https://kalkine.com/news/announcements/visa-ceo-mcinerney-gifts-16820-shares-on-dec-10
  > Ryan McInerney, Chief Executive Officer and Director of Visa Inc., filed a Form 4 on December 14, 2026, disclosing a disposition of 16,820 shares of Visa Class A Common Stock on December 10, 2026. - Reporting person: Ryan McInerney, identified in the filing as Chief Executive Officer and Director of Visa Inc.
## ORCL  (8 leads)
- Tue 15 Dec | Investing.com | Oracle stock price target reiterated at $207 by Cantor Fitzgerald on strong IaaS growth
  https://www.investing.com/news/analyst-ratings/oracle-stock-price-target-reiterated-at-207-by-cantor-fitzgerald-on-strong-iaas-growth-93CH-5086566
  (page: did not load (403))
- Tue 15 Dec | Investing.com | Asia stocks hit three-week low as Nvidia, Oracle add to AI worries By Reuters
  https://www.investing.com/news/economy-news/asia-stocks-near-3week-low-as-oracle-offers-little-relief-to-ai-worries-5086102
  (page: did not load (403))
- Tue 15 Dec | Yahoo Finance | Oracle Corporation (ORCL) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P0000043L_AnalystReport_1797315630000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## COST  (8 leads)
- Tue 15 Dec | AndNowUKnow | Costco Wholesale Corporation Reports First Quarter Fiscal Year 2027 Operating Results
  https://www.andnowuknow.com/shop-talk/costco-wholesale-corporation-reports-first-quarter-fiscal-year-2027/anuk-staff/108622
  (page: did not load (403))
- Tue 15 Dec | Yahoo Finance | Costco’s CFO just warned which big-ticket items are getting pricier
  https://finance.yahoo.com/economy/articles/costco-cfo-just-warned-big-020300739.html
  > Costco has a reputation for being the place to go for affordable groceries, household essentials, and just about everything. But now, shoppers looking to replace a mattress, upgrade their living room furniture, or buy a new television may want to pay attention to the retailer's latest inflation warning.
- Tue 15 Dec | Yahoo Finance | Costco (COST) Members Keep Renewing. Is the Stock Worth Its Premium Price?
  https://finance.yahoo.com/markets/stocks/articles/costco-cost-members-keep-renewing-012215864.html
  > Costco Wholesale Corporation (NASDAQ:COST) holds ninth place on our ranking of the 10 Best Blue Chip Stocks to Buy for Next 5 Years. Five years is long enough for a good business to grow through a full economic cycle, and short enough that the price you pay still matters.
## NFLX  (8 leads)
- Tue 15 Dec | AD HOC NEWS | Netflix stock at EUR 55.58, up 0.36% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/netflix-stock-at-eur-55-58-up-0-36-prozent-before-xetra/70673629
  > Netflix runs a global streaming platform spanning films, series, games and live programming. On Xetra, the stock closed at EUR 55.38 on Monday, December 14, 2026. - The indication places Netflix stock above Monday's Xetra close. - Netflix operates across streaming films, series, games and live programming.
- Tue 15 Dec | Gotrade | Netflix Stock (NFLX) Falls 4.0% as Jefferies Revises View (Dec 14)
  https://www.heygotrade.com/en/news/netflix-nflx-stock-news-december-15-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Netflix (NFLX) closed at $59.41 on December 14, 2026, down 4.01%, a steeper fall than SPY, QQQ and DIA.
- Tue 15 Dec | Howl.Link | Netflix Stock Falls 4% As Jefferies Cuts Target Amid Streaming Concerns - TalkMarkets
  https://t.co/JnpjJktcFN
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | NAI500 | Netflix Bucked Market Slump Last Week — Is 2027 Worth Looking Forward To?
  https://nai500.com/blog/2026/12/netflix-bucked-market-slump-last-week-is-2027-worth-looking-forward-to/
  > (NFLX) delivered a standout weekly performance against a broad market pullback last week, as the streaming giant’s shares climbed 6.7% while the S&P 500 shed 3.2% over the five trading days. Roughly half of the weekly gain came during Friday’s session, following media reports that Netflix had outbid rivals to secure U.S.
- Mon 14 Dec | Pluang | Netflix rose 6.7% last week as the S&P 500 fell 3.2%, but earlier rebounds came when the company was much smaller.
  https://pluang.com/en/news-feed/saham-netflix-mengungguli-sp-500-pola-historis
- Mon 14 Dec | Pluang | Netflix shares fell over 4% Monday after reports it secured U.S. rights to the 2030 and 2034 men's World Cups.
  https://pluang.com/en/news-feed/saham-netflix-turun-usai-analis-pangkas-target-harga
- Mon 14 Dec | Yahoo Finance | Why Netflix Stock Got Rocked Today
  https://finance.yahoo.com/markets/stocks/articles/why-netflix-stock-got-rocked-224444286.html
- Mon 14 Dec | The Motley Fool | Netflix Stock Jumped in a Week When the S&P 500 Sank. History Says What Came Next the Other 6 Times It Happened.
  https://www.fool.com/investing/2026/12/14/netflix-stock-jumped-in-a-week-when-the-s-and-p-500-sank-history-says-what-came-next-the-other-6-times-it-happened/
## INTC  (8 leads)
- Tue 15 Dec | Pluang | Intel Corp (INTC) Stock Price Today: $52.01
  https://pluang.com/en/asset/usstock/INTC/10014
  (page: did not load (403))
- Tue 15 Dec | GuruFocus | Intel (INTC)'s True Worth: Is It Overpriced? An In-Depth Valuation Exploration
  https://www.gurufocus.com/news/9255712/intel-intcs-true-worth-is-it-overpriced-an-indepth-valuation-exploration
  (page: did not load (403))
- Mon 14 Dec | FourWeekMBA | Barclays Ranks Nvidia 1st of 4,078 Stocks; Intel Up 90%
  https://fourweekmba.com/ai-barclays-ranks-nvidia-1st-of-4078-stocks-intel-up-90/
  (page: did not load (403))
- Mon 14 Dec | GuruFocus | Intel Corp (INTC) Shares Fall 5.1% -- GF Value Says Still Overvalued
  https://www.gurufocus.com/news/9255662/intel-corp-intc-shares-fall-51-gf-value-says-still-overvalued
  (page: did not load (403))
- Mon 14 Dec | MarketBeat | Intel (NASDAQ:INTC) Stock Price Down 5.1% After Analyst Downgrade
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-stock-price-down-51-after-analyst-downgrade-2026-12-14/
- Mon 14 Dec | TheStreet | Jim Cramer sends a strong signal to Intel stock investors
  https://www.thestreet.com/investing/stocks/jim-cramer-sends-a-strong-signal-to-intel-stock-investors
- Mon 14 Dec | MarketWatch | Intel Corp. stock underperforms Monday when compared to competitors
  https://www.marketwatch.com/data-news/intel-corp-stock-underperforms-monday-when-compared-to-competitors-7577e7a5-252681a6a238
- Mon 14 Dec | Traders Union | What's behind Intel's latest 3.7% stock pullback?
  https://tradersunion.com/news/stocks/show/4702793-intel-slides-3-69percent-to-usd52-62/
## LLY  (8 leads)
- Tue 15 Dec | GuruFocus | Eli Lilly (LLY) Foundayo Diabetes Approval Boosts Growth Outlook
  https://www.gurufocus.com/news/9256586/eli-lilly-lly-foundayo-diabetes-approval-boosts-growth-outlook
  (page: did not load (403))
- Tue 15 Dec | Fierce Healthcare | Tampa General Hospital reignites court fight with Eli Lilly over 340B discounts in new suit
  https://www.fiercehealthcare.com/providers/tampa-general-hospital-sues-eli-lilly-over-pulled-340b-discounts
  > 14 at 5:15 p.m. Last month, a federal court rejected Tampa General Hospital's legal challenge against Eli Lilly, and now the provider is filing a new lawsuit.
- Tue 15 Dec | WUFT | Tampa General files amended complaint against Eli Lilly over 340B drug discounts
  https://www.wuft.org/news-from-our-partners/2026-12-14/tampa-general-files-amended-complaint-against-eli-lilly-over-340b-drug-discounts
  (page: only 34 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
Read 83 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN, EMFD.
