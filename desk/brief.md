# Desk brief, Thursday, December 17, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 0s (GitHub Actions). Rates: VIX to 2026-12-16 (23.77); Treasury yields to 2026-12-16 (10-year 4.9%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 132s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-24 NVDA results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 44.3
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.6%, median P/E 9.0; cheapest AMOC +102%, MASR +90%, ORWE +76%; dearest MOIN -62%, BTFH -63%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 56s (GitHub Actions). 
- **news**: ok in 141s (GitHub Actions). 
- **leads**: ok in 230s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 13 needed a retry.

## Since the last desk (2026-12-13, closes as of 2026-12-11)
- EGX sessions to cover: 2026-12-13, 2026-12-14, 2026-12-15, 2026-12-16. Flows still missing for: 2026-12-13, 2026-12-14, 2026-12-15, 2026-12-16 (add each to desk/flows.json, with its links).
- News leads reach back 5 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,029.40 (+2.09%); EGX70 EWI 15,981.20 (-1.12%); USD/EGP 54.22 (-0.34%); Gold 21K 5,820.00 (-0.68%); Brent 86.18 (+1.65%); S&P 500 6,974.08 (+1.17%); Nasdaq 23,448.50 (+1.48%); Bitcoin 45,239.00 (+2.19%)
- Since the last desk's closes (2026-12-11): EGX30 -1.37%; EGX70 EWI -6.34%; USD/EGP -0.19%; Gold 21K -2.76%; Brent -4.44%; S&P 500 -1.03%; Nasdaq +0.49%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): FWRY +4.9%, INTC +4.5%, ETEL +4.0%, ORCL +3.8%, NVDA +3.4%, EFID +3.3%, TMGH +3.1%, COMI +3.1%, META +3.1%, AVGO +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - AMOC: No clear trend: 18.0% below its 50-day average and 5.7% above the 200-day; RSI 25, washed out: below 30.
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30.
    - EGAL: Turning down: below both its 50-day average (11.6% under) and its 200-day (11.1% under), though the 50-day is still above the 200-day; RSI 25, washed out: below 30.
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30; the 50-day average crossed below the 200-day 9 sessions ago; momentum turned down 2 sessions ago (MACD crossed its signal line).
    - JPM: Turning down: below both its 50-day average (10.9% under) and its 200-day (10.3% under), though the 50-day is still above the 200-day; RSI 26, washed out: below 30.
    - MSFT: Turning down: below both its 50-day average (16.4% under) and its 200-day (6.0% under), though the 50-day is still above the 200-day; RSI 28, washed out: below 30.
    - XOM: Turning down: below both its 50-day average (12.4% under) and its 200-day (6.7% under), though the 50-day is still above the 200-day; RSI 26, washed out: below 30; momentum turned down 3 sessions ago (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX TWSA (Tawasoa Factoring) +9.7%; EGX RUBX (Rubex International for Plastic & Acrylic Manufacturing) -35.0%; EGX EASB (Egyptian Arabian Company for Securities Brokerage EAC) -23.6%; EGX RREI (Arab Real Estate Investment) -6.5%; EGX LCSW (Lecico Egypt) -5.7%; EGX MPRC (Egyptian Media Production City) +19.3% on 2026-12-13 (missed: set egx/missed/t=MPRC/why, source, url); EGX VERT (Vertika for Industry & Trade) +8.5% on 2026-12-13 (missed: set egx/missed/t=VERT/why, source, url); EGX CCAP (QALA For Financial Investments) +8.5% on 2026-12-13 (missed: set egx/missed/t=CCAP/why, source, url); EGX CCRS (Gulf Canadian Real Estate Investment) +6.7% on 2026-12-13 (missed: set egx/missed/t=CCRS/why, source, url); EGX LCSW (Lecico Egypt) -7.6% on 2026-12-13 (missed: set egx/missed/t=LCSW/why, source, url); EGX SCFM (South Cairo & Giza Mills & Bakeries) -5.3% on 2026-12-13 (missed: set egx/missed/t=SCFM/why, source, url); EGX CPCI (Kahira Pharmaceuticals & Chemical Industries) -5.1% on 2026-12-13 (missed: set egx/missed/t=CPCI/why, source, url); EGX GTWL (Golden Textiles & Clothes Wool) -5.1% on 2026-12-13 (missed: set egx/missed/t=GTWL/why, source, url); EGX INFI (Ismailia National Food Industries) -5.0% on 2026-12-13 (missed: set egx/missed/t=INFI/why, source, url); EGX VERT (Vertika for Industry & Trade) +5.4% on 2026-12-14 (missed: set egx/missed/t=VERT/why, source, url); EGX MLIC (Misr Life Insurance) -8.6% on 2026-12-14 (missed: set egx/missed/t=MLIC/why, source, url); EGX OFH (O B Financial Holding) -7.8% on 2026-12-14 (missed: set egx/missed/t=OFH/why, source, url); EGX MBEG (MB for Engineering & Contracting) -7.6% on 2026-12-14 (missed: set egx/missed/t=MBEG/why, source, url); EGX MPCI (Memphis Pharmaceutical & Chemical Industries) -7.2% on 2026-12-14 (missed: set egx/missed/t=MPCI/why, source, url); EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) -7.2% on 2026-12-14 (missed: set egx/missed/t=LKGP/why, source, url); US SKYD (Skydance) +9.6%; US DDOG (Datadog) +6.4%; US PCG (PG&E) +6.2%; US INCY (Incyte) +5.9%; US UTHR (United Therapeutics) +5.5%; US TTWO (Take-Two Interactive Software) -9.4%; US BMY (Bristol-Myers Squibb) -8.4%; US STLA (Stellantis) -8.1%; US ENTG (Entegris) -6.2%; US QXO (QXO) -6.1%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-17 (TradingView's closes; Mubasher's list refused), 192 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (200)
US: the market is trading; kept the saved session
US week and month: US companies worth $10bn or more (829)
EGX30 heatmap: 2026-12-17, 31 members
US heatmap: 2026-12-14, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-17
(then the movers of earlier sessions the desk did not cover: missed)
## TWSA +9.7%  Tawasoa Factoring
- no headlines found
## FWRY +4.9%  Fawry For Banking Technology And Electronic Payment
- no headlines found
## PRMH +4.8%  Prime Holding
- no headlines found
## GIHD +4.5%  Gharbia Islamic Housing Development
- no headlines found
## ADIB +4.3%  Abu Dhabi Islamic Bank-Egypt
- no headlines found
## RUBX -35.0%  Rubex International for Plastic & Acrylic Manufacturing
- no headlines found
## EASB -23.6%  Egyptian Arabian Company for Securities Brokerage EAC
- no headlines found
## RREI -6.5%  Arab Real Estate Investment
- no headlines found
## LCSW -5.7%  Lecico Egypt
- no headlines found
## NHPS -5.0%  National Housing for Professional Syndicates
- no headlines found
## MPRC +19.3%  Egyptian Media Production City  (missed session 2026-12-13)
- Wed 16 Dec | Sada Elbalad English | Egyptian Stock Exchange Sheds 1.3% as EGX30 Closes at 49,005 Points
  https://see.news/egyptian-stock-exchange-sheds-13-as-egx30-closes-at-49005-points
  > The Egyptian Exchange (EGX) ended Wednesday's trading session in negative territory, with all major indices recording losses amid mixed performance across key sectors. The benchmark EGX30 declined by 1.30% to close at 49,005 points.
- Mon 14 Dec | ad-hoc-news.de | Egyptian Media Production City stock reaches bonus-share date
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egyptian-media-production-city-stock-reaches-bonus-share-date/70669628
  > Egyptian Media Production City reached the distribution date for a stock dividend on Sunday, December 13, according to a notice from The Egyptian Exchange. The notice specifies 0.1865211200 shares for each underlying share and identifies the company by ISIN EGS78021C010.
## VERT +8.5%  Vertika for Industry & Trade  (missed session 2026-12-13)
- no headlines found
## CCAP +8.5%  QALA For Financial Investments  (missed session 2026-12-13)
- Wed 16 Dec | TradingView | Free cash flow of QALA For Financial Investments Rights 2026 - 12.01.27 For Shares – EGX:CCAPR2
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-cash-flow/free-cash-flow/
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | TradingView | After tax other income/expense of QALA For Financial Investments Rights 2026 - 12.01.27 For Shares – EGX:CCAPR2
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-income-statement/after-tax-other-income/
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | TradingView | Cash flow from investing activities of QALA For Financial Investments Rights 2026 - 12.01.27 For
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-cash-flow/cash-f-investing-activities/
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | TradingView | EBITDA margin % of QALA For Financial Investments Rights 2026 - 12.01.27 For Shares – EGX:CCAPR2
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-statistics-and-ratios/ebitda-margin/
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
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
## INFI -5.0%  Ismailia National Food Industries  (missed session 2026-12-13)
- no headlines found
## VERT +5.4%  Vertika for Industry & Trade  (missed session 2026-12-14)
- no headlines found
## MLIC -8.6%  Misr Life Insurance  (missed session 2026-12-14)
- no headlines found
## OFH -7.8%  O B Financial Holding  (missed session 2026-12-14)
- no headlines found
## MBEG -7.6%  MB for Engineering & Contracting  (missed session 2026-12-14)
- no headlines found
## MPCI -7.2%  Memphis Pharmaceutical & Chemical Industries  (missed session 2026-12-14)
- no headlines found
## LKGP -7.2%  The Holding Company for Financial Investment - The Lakah Group  (missed session 2026-12-14)
- no headlines found

# US 2026-12-14
## SKYD +9.6%  Skydance
- Thu 17 Dec | AD HOC NEWS | Skydance stock: TV properties lead October viewing charts
  https://www.ad-hoc-news.de/boerse/news/corporate-news/skydance-stock-tv-properties-lead-october-viewing-charts/70683030
  > Skydance's television properties took the top position in Nielsen's October viewing ranking, according to a Los Angeles Times report carried by AV Press published on Thursday, December 17, 2026. Nielsen released the September and October tallies on Tuesday, December 15.
- Thu 17 Dec | Investing.com | A $25.5 Million Insider Buying Spree Puts Skydance Stock in the Spotlight
  https://www.investing.com/analysis/a-255-million-insider-buying-spree-puts-skydance-stock-in-the-spotlight-200693782
  (page: did not load (403))
- Thu 17 Dec | MarketBeat | Skydance (NYSE:SKYD) Shares Purchased by Rep. Gilbert Ray Cisneros, Jr.
  https://www.marketbeat.com/instant-alerts/congress-skydance-nyse-skyd-shares-purchased-by-rep-gilbert-ray-cisneros-jr-2026-12-17/
  > Skydance (NYSE:SKYD) Shares Purchased by Rep. Gilbert Ray Cisneros, Jr. disclosed buying $1,001–$15,000 of Skydance shares on November 20, through a Bank of America trust account.
- Thu 17 Dec | Seeking Alpha | Skydance: Artificial Intelligence Will Make IPs All The More Valuable
  https://seekingalpha.com/article/4978504-skydance-artificial-intelligence-will-make-ips-all-the-more-valuable
  (page: did not load (403))
## DDOG +6.4%  Datadog
- Thu 17 Dec | 재경일보 | Datadog Climbs Over Three Percent Amid Growing Market Attention
  https://news.jkn.co.kr/editions/english/post/1174666
  > Shares of Datadog rose sharply on December 17 (local time), closing at $193.11, up $6.80 or 3.65% from the previous session. The enterprise cloud monitoring specialist gained ground without a specific confirmed company-specific catalyst, riding broader market attention toward high-growth software platforms.
- Thu 17 Dec | Investing.com | Datadog general counsel sells $989,257 in company stock
  https://www.investing.com/news/insider-trading-news/datadog-general-counsel-sells-989257-in-company-stock-93CH-5092365
  (page: did not load (403))
- Thu 17 Dec | Investing.com | Datadog CTO Alexis Le-Quoc sells $9.86 million in company stock
  https://www.investing.com/news/insider-trading-news/datadog-cto-alexis-lequoc-sells-986-million-in-company-stock-93CH-5092362
  (page: did not load (403))
- Thu 17 Dec | GuruFocus | Datadog (DDOG) General Counsel and Secretary Kerry Acocella Sells 5,551 Shares
  https://www.gurufocus.com/news/9260739/datadog-ddog-general-counsel-and-secretary-kerry-acocella-sells-5551-shares
  > Kerry Acocella, General Counsel and Secretary of Datadog Inc DDOG, sold 5,551 shares of the company on 2026-12-14, according to a SEC Filing. Following the transaction, the insider owns 102,620 shares of the company. The sale is part of a broader pattern of insider selling at Datadog Inc DDOG.
## PCG +6.2%  PG&E
- Thu 17 Dec | Simply Wall St | Should Undergrounding Milestone Require Action From PG&E (PCG) Investors?
  https://simplywall.st/stocks/us/utilities/nyse-pcg/pge/news/should-undergrounding-milestone-require-action-from-pge-pcg
  > - PG&E has declared a regular fourth quarter 2026 cash dividend of $0.075 per share and reported completing 400 miles of underground power lines in high fire threat districts in 2026, along with progress on a US$73b grid modernization and resilience plan.
- Thu 17 Dec | Yahoo Finance | PG&E says each gigawatt of new data center demand could cut electricity bills by 1%
  https://finance.yahoo.com/energy/articles/pg-e-says-gigawatt-data-103800620.html
  > California households could see lower electricity bills if the state attracts more AI data centers, Pacific Gas and Electric claims. The utility is making that counterintuitive pitch amid frustration over power prices and despite the facilities' heavy electricity use, Business Insider reported.
- Thu 17 Dec | AD HOC NEWS | PG&E stock: Record 400 miles of power lines buried in 2026
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/pg-und-e-stock-record-400-miles-of-power-lines-buried-in-2026/70680628
  > PG&E Corporation's utility subsidiary completed 400 miles of underground power-line work in California's high fire-threat districts during 2026, the company said on December 15. Reuters reported that the annual total was a record for PG&E.
- Wed 16 Dec | Securities.io | PG&E Wildfire Cost Recovery Vote Delayed for Further Review
  https://www.securities.io/pg-and-e-wildfire-cost-recovery-vote-delayed-for-further-review/
  > Key PointsThe postponed vote leaves unresolved how much wildfire cost falls on customers versus… - The postponed vote leaves unresolved how much wildfire cost falls on customers versus the Wildfire Fund. - Baker's proposal would relieve PG&E of reimbursing the Wildfire Fund for claims tied to both fires.
## INCY +5.9%  Incyte
- Thu 17 Dec | Investing.com | Incyte stock Buy rating reiterated by H.C. Wainwright amid Rinvoq HS data
  https://www.investing.com/news/analyst-ratings/incyte-stock-buy-rating-reiterated-by-hc-wainwright-amid-rinvoq-hs-data-93CH-5092338
  (page: did not load (403))
- Thu 17 Dec | TechGraph | Incyte Corp (INCY) Share Price Today, Live Chart and News
  https://techgraph.co/stock-market/quote/incy/
  > Buy or sell Incyte With our partner brokers The Incyte Corporation is a global biotechnology company specializing in the research and development of drugs for the treatment of cancer and other serious diseases.
- Thu 17 Dec | AD HOC NEWS | Incyte stock: BofA raises target to 169 US dollars, keeps Buy
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/incyte-stock-bofa-raises-target-to-169-us-dollars-keeps-buy/70680456
  > BofA Securities raised its price target for Incyte from 168 to 169 US dollars and maintained a Buy rating, according to MarketScreener. The report was published on Wednesday, December 16, 2026, and identifies BofA Securities as the analyst house behind the unchanged rating and revised target.
- Wed 16 Dec | scanx.trade | Incyte grants 21,556 RSUs and 18,172 options to 24 new hires
  https://scanx.trade/stock-market-news/companies/incyte-grants-21-556-rsus-and-18-172-options-to-24-new-hires/47682775
  > Incyte grants 21,556 RSUs and 18,172 options to 24 new hires Incyte Corporation issued 21,556 RSUs and 18,172 stock options to 24 new employees on August 3, 2026. The awards were approved by the compensation committee under the 2024 Inducement Stock Incentive Plan.
## UTHR +5.5%  United Therapeutics
- Wed 16 Dec | scanx.trade | United Therapeutics to present at four healthcare investor conferences
  https://scanx.trade/stock-market-news/companies/united-therapeutics-present-four-healthcare-investor-conferences/49809651
  > United Therapeutics to present at four healthcare investor conferences - United Therapeutics executives will present at four investor conferences in September 2026 United Therapeutics Corporation (Nasdaq: UTHR) announced that its executives will participate in fireside chat sessions at four upcoming investor conferences in September 2026.
- Wed 16 Dec | Kalkine Media | United Therapeutics (NASDAQ:UTHR) Backs Its Conviction With A Massive Stock Plan
  https://kalkinemedia.com/us/stocks/healthcare/united-therapeutics-nasdaquthr-backs-its-conviction-with-a-massive-stock-plan
  > - United Therapeutics authorized a massive stock program. - It runs for a full year.
- Tue 15 Dec | Yahoo Finance | Why Is United Therapeutics Stock Going Up?
  https://finance.yahoo.com/markets/stocks/articles/why-united-therapeutics-stock-going-184726627.html
  > United Therapeutics stock rose 5.5% on Monday, December 14, after Bank of America upgraded the shares to Buy from Neutral and raised its price target to $676 on expectations for a 2027 Tyvaso launch in idiopathic pulmonary fibrosis.
- Tue 15 Dec | CryptoRank | Wrapped United Therapeutics Tokenized Stock (xStock): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/wrapped-united-therapeutics-tokenized-stock-xstock
  (page: did not load (403))
## TTWO -9.4%  Take-Two Interactive Software
- Thu 17 Dec | MarketBeat | Take-Two Interactive Software (NASDAQ:TTWO) Stock Purchased by Rep. Gilbert Ray Cisneros, Jr.
  https://www.marketbeat.com/instant-alerts/congress-take-two-interactive-software-nasdaq-ttwo-stock-purchased-by-rep-gilbert-ray-cisneros-jr-2026-12-17/
  > Take-Two Interactive Software (NASDAQ:TTWO) Stock Purchased by Rep. Gilbert Ray Cisneros, Jr. disclosed purchasing $1,001–$15,000 of Take-Two Interactive shares on November 20 in a Bank of America trust account; the filing was reported December 15.
- Wed 16 Dec | MarketWatch | Take-Two Interactive Software Inc. stock underperforms Wednesday when compared to competitors
  https://www.marketwatch.com/data-news/take-two-interactive-software-inc-stock-underperforms-wednesday-when-compared-to-competitors-b798fbb0-b4f9ba14f709?mod=goog_fin_scmw
  (page: did not load (401))
- Wed 16 Dec | StockTitan | Take-Two Director Siminoff Reports Trust Dispositions
  https://www.stocktitan.net/sec-filings/TTWO/form-4-take-two-interactive-software-inc-insider-trading-activity-0df7a941ed67.html
  > Take-Two Director Siminoff Reports Trust Dispositions Sentiment and the balance of points Rules score the transactions in this filing on a scale of 1 to 5. Insider Trade Summary 10b5-1 | Disposition | Common Stock F1, F2 | 167 | $209.95 | $35K |
- Wed 16 Dec | scanx.trade | Take-Two CEO flags AI reverse engineering as growing challenge for games
  https://scanx.trade/stock-market-news/companies/take-two-ceo-flags-ai-reverse-engineering-growing-challenge-games/55808102
  > Take-Two Interactive Software Inc. shares closed down 4.07% at $200.32 on Tuesday, reacting to social media commentary suggesting artificial intelligence threatens the traditional game studio business model.
## BMY -8.4%  Bristol-Myers Squibb
- Wed 16 Dec | Investing.com South Africa | Bristol-Myers Squibb stock price target raised to $80 by Jefferies on CELMoD opportunity
  https://za.investing.com/news/stock-market-news/bristolmyers-squibb-stock-price-target-raised-to-80-by-jefferies-on-celmod-opportunity-93CH-4630669
  (page: did not load (403))
- Wed 16 Dec | Yahoo Finance | Is Bristol-Myers Stock A Buy Right Now?
  https://finance.yahoo.com/markets/stocks/articles/bristol-myers-stock-buy-now-173719873.html
- Tue 15 Dec | GuruFocus | Why Is Bristol-Myers Squibb (BMY) Stock Down Today? Milvexian Stroke Trial Miss
  https://www.gurufocus.com/news/9257710/why-is-bristolmyers-squibb-bmy-stock-down-today-milvexian-stroke-trial-miss
  > Bristol-Myers Squibb (BMY) stock is down 2.7% today, as of 12:45 p.m. ET on Tuesday, Dec. 15, after milvexian missed its primary goal in a Phase III stroke study. Shares traded at $53.30, while the S&P 500 was down 0.4% at the same time.
- Tue 15 Dec | Trefis | Why Did Bristol-Myers Squibb Stock Fall?
  https://www.trefis.com/stock/bmy/articles/635111/why-did-bristol-myers-squibb-stock-fall/2026-12-15
  > Why Did Bristol-Myers Squibb Stock Fall? Bristol Myers Squibb (BMY) stock fell 8.4% on Monday, December 14, 2026, after an experimental blood thinner it is developing with Johnson & Johnson failed a late-stage trial. The S&P 500 fell 1.2% the same day.
## STLA -8.1%  Stellantis
- Thu 17 Dec | marketscreener.com | Jeep maker Stellantis cash burn fuels investor fears of capital raise
  https://www.marketscreener.com/news/jeep-maker-stellantis-cash-burn-fuels-investor-fears-of-capital-raise-ce7850ddda8df320
  (page: did not load (403))
- Thu 17 Dec | Quantisnow | Stellantis Comments on Market Rumors
  https://www.quantisnow.com/insight/stellantis-comments-on-market-rumors-6833041
  (page: did not load (403))
- Thu 17 Dec | International Business Times | Stellantis Keeps Struggling as Chinese Competition Threatens Its Recovery. Shares Have Plunged Over 70% This Year.
  https://www.ibtimes.com/stellantis-shares-plunge-chinese-competition-us-inventories-3811005
  > Stellantis, the automotive giant behind Jeep, Dodge, Chrysler and Fiat, has seen its shares plunge more than 72% this year, falling behind French rival Renault in market value as mounting competition from Chinese automakers and persistent problems in North America undermine investor confidence in its multibillion-dollar recovery plan. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Thu 17 Dec | GuruFocus | Stellantis (STLA) Slips Behind Renault in Market Value Amid Turnaround Doubts
  https://www.gurufocus.com/news/9261869/stellantis-stla-slips-behind-renault-in-market-value-amid-turnaround-doubts
  > On December 17, 2026, Stellantis (NYSE: STLA) lost its position as Europe's larger carmaker by market value after Renault (RNO) overtook it. Investors remain skeptical of the Jeep maker's plan to return to profitability, and the shares have fallen more than 72% so far this year.
## ENTG -6.2%  Entegris
- Thu 17 Dec | Yahoo Finance | Entegris, Inc. (ENTG) Stock Forecasts
  https://finance.yahoo.com/research/reports/ARGUS_6619_QuantitativeReport_1797379200000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | GuruFocus | Entegris (ENTG) Stock Is Up 12.0% Today: Chip Stocks Rally on China Cooperation Hopes
  https://www.gurufocus.com/news/9260177/entegris-entg-stock-is-up-120-today-chip-stocks-rally-on-china-cooperation-hopes
  > Entegris (ENTG) stock is up 12.0% today, as of 3:45 p.m. ET on Wednesday, Dec. 16, as chip equipment stocks rallied on hopes for US-China chip cooperation. The shares were at $151.12, while the S&P 500 rose 1.4%. Peers Teradyne and Lam Research rose 9.9% and 9.3%, respectively.
- Wed 16 Dec | MarketBeat | Entegris (NASDAQ:ENTG) Stock Price Up 7.2% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-entegris-nasdaq-entg-stock-price-up-72-should-you-buy-2026-12-16/
  > Entegris (NASDAQ:ENTG) Stock Price Up 7.2% - Should You Buy? - Entegris shares rose 7.2% to $144.45, though trading volume was 95% below its average. - Analysts’ consensus rating is “Moderate Buy”, with an average price target of $183.92; recent ratings included upgrades to Strong Buy.
- Wed 16 Dec | Seeking Alpha | Entegris climbs 8% alongside semiconductor peers, rebounding from monthly slide (ENTG)
  https://seekingalpha.com/news/4683374-entegris-climbs-8-percent-alongside-semiconductor-peers-rebounding-from-monthly-slide
  (page: did not load (403))
## QXO -6.1%  QXO
- Thu 17 Dec | Yahoo! Finance Canada | QXO Dec 2026 11.500 call (QXO261218C00011500) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/QXO261218C00011500/
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### ORCL
- ORCL: 10-Q filed 2026-12-15: https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm
- ORCL: 8-K (results release) filed 2026-12-14: https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-20261214.htm
    Revenue, quarter to 2026-11-30 (10-Q filed 2026-12-15): $22.09bn; a year earlier $16.06bn (+37.6%)
    Net income, quarter to 2026-11-30 (10-Q filed 2026-12-15): $4.96bn; a year earlier $6.13bn (-19.2%)
    Diluted EPS, quarter to 2026-11-30 (10-Q filed 2026-12-15): $1.58; a year earlier $2.10 (-24.8%)
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: AVGO, COST, COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-21 AVGO dividend

## Views
- due 2026-12-17: The one-year T-bill yield stays above 25% through the December 17 meeting (on track)
- due 2026-12-17: The dollar stays below EGP 56.50 through the central bank's December 17 meeting (on track)
    Views: nothing to change.

## Fair value
- Changed since the last run: ENGC new at +64%; ETEL +46% -> +36% (low -> low); BQDC new at +26%; FWRY -4% -> +8% (low -> low); MPRC +22% -> +1% (medium -> medium); ARAB -66% -> -76% (medium -> medium). Dropped out: BINV, LCSW.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 3.9, +102%), MASR (P/E 4.4, +90%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ORWE, ENGC, EMFD, MCQE, MTIE, MHOT, ZMID, AMIA, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 5 days, 2026-12-17. Open each story before using it.
## COMI  (8 leads)
- Thu 17 Dec | شبكة تواصل الإخبارية | البنك التجاري الدولي CIB يتيح تقسيط المشتريات ببطاقاته الائتمانية حتى 60 شهرًا
  https://twaslnews1.twaslnews.com/9788316/
  (page: did not load (403))
- Thu 17 Dec | شبكة تواصل الإخبارية | البنك التجاري الدولي CIB يتيح تقسيط المشتريات حتى 60 شهرًا عبر تطبيق الموبايل البنكي
  https://twaslnews1.twaslnews.com/9784875/
  (page: did not load (403))
- Thu 17 Dec | Pioneers Misr | تنفيذ تحويلات على أسهم «التجاري الدولي» مقابل شهادات الإيداع الأجنبية بقيمة 622.68 ألف سهم
  https://pioneersmisr.com/125957/
  > أعلنت البورصة المصرية تنفيذ عمليات تحويل على أسهم البنك التجاري الدولي – مصر (CIB)، مقابل شهادات الإيداع الأجنبية (GDR)، خلال الفترة من 13 إلى 17 ديسمبر 2026، وذلك بتحويل 622.681 ألف سهم محلي إلى العدد نفسه من شهادات الإيداع الدولية من قِبل أحد المالكين المستفيدين من الداخليين بالبنك.
- Thu 17 Dec | اخبارك نت | «التجاري الدولي» يشهد تحويل 622.7 ألف سهم إلى شهادات إيداع دولية خلال أسبوع | أموال الغد
  https://akhbarak.net/news/details/49613006/4/التجاري-الدولي-يشهد-تحويل-622-7-ألف-سهم-إلى-شهادات-إيداع-دولية-خلال-أسبوع-أموال-الغد
  > أعلنت البورصة المصرية تنفيذ تحويلات على أسهم البنك التجاري الدولي – مصر (CIB)، مقابل شهادات الإيداع الأجنبية، خلال الفترة من 13 إلى 17 ديسمبر 2026، تضمنت قيام أحد المالكين المستفيدين من الداخليين بالبنك بتحويل 622.681 ألف سهم إلى العدد نفسه من شهادات الإيداع الدولية.
- Thu 17 Dec | شبكة تواصل الإخبارية | أسعار الدولار اليوم في البنوك المصرية.. البنك التجاري الدولي يسجل أعلى سعر شراء
  https://twaslnews1.twaslnews.com/9771814/
- Thu 17 Dec | شبكة تواصل الإخبارية | شهادات ادخار بعوائد تصل إلى 19.5% في البنوك المصرية.. تفاصيل شهادات الأهلي وCIB والإمارات دبي
  https://twaslnews1.twaslnews.com/9758533/
- Thu 17 Dec | بنكي | 150 ألف نقطة مكافآت .. مزايا بطاقة Platinum من CIB
  https://www.bankygate.com/204179
- Thu 17 Dec | بنكي | بطاقة وورلد إيليت (World Elite) الائتمانية — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/cards/411
## TMGH  (8 leads)
- Thu 17 Dec | أصول مصر | طلعت مصطفى تقود ارتفاع الأسهم العقارية بالبورصة المصرية الخميس
  https://www.osoulmisrmagazine.com/455066
  > طلعت مصطفى تقود ارتفاع الأسهم العقارية بالبورصة المصرية الخميس غلب الارتفاع على أداء أسهم الشركات العقارية المدرجة بالبورصة المصرية في ختام تعاملات جلسة اليوم الخميس، إذ صعدت أسهم 5 شركات، مقابل تراجع 4 أسهم، فيما استقر سهم واحد دون تغيير.
- Thu 17 Dec | جريدة المال | مشروعات هشام طلعت مصطفى
  https://almalnews.com/tag/مشروعات-هشام-طلعت-مصطفى/1/
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | https://www.youlyou.com/ | البورصة المصرية تدرج اليوم عقودا مستقبلية جديدة على CIB وطلعت مصطفى و EGX30
  https://www.youlyou.com/120536
  > التقرير ف ي نقاط: 1- بدء تداول عقود مستقبلية جديدة على EGX30 والتجاري الدولي وطلعت مصطفى الخميس 17 ديسمبر 2- سعر فتح عقد EGX30 يبلغ 54,631 نقطة بهامش مبدئي 5,200 جنيه 3- تحديد سعر فتح عقد التجاري الدولي عند 139 جنيها وطلعت مصطفى عند 92 جنيها
- Wed 16 Dec | AD HOC NEWS | Talaat Moustafa Group stock: TMG signs 10.73m Omani rial contract
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/talaat-moustafa-group-stock-tmg-signs-10-73m-omani-rial-contract/70680189
  > Talaat Moustafa Group's Oman subsidiary signed a construction contract worth 10.73 million Omani rials on Monday, December 14, for work on the Jood residential project in Sultan Haitham City. The agreement covers construction, completion and handover of 160 villas, according to Economy Plus.
- Wed 16 Dec | Masrawy | طلعت مصطفى: مدارس التكنولوجيا التطبيقية نموذج متطور لدمج التكنولوجيا بالخبرات الصناعية والمناهج الت
  https://www.masrawy.com/news/news_egypt/details/2026/12/16/3095152/طلعت-مصطفى-مدارس-التكنولوجيا-التطبيقية-نموذج-متطور-لدمج-التكنولوجيا-بالخبرات
- Wed 16 Dec | بوابة مولانا | طلعت مصطفى: مدارس التكنولوجيا التطبيقية تفتح مساراً جديداً للتعليم الفني
  https://mwlana.com/details/509729/
- Wed 16 Dec | almotawwer.com | هشام طلعت مصطفى: نتوسع في مدارس التكنولوجيا التطبيقية لإعداد كوادر فنية مؤهلة وفق المعايير الدولية
  https://almotawwer.com/slider/337880/
- Wed 16 Dec | Billionaires.Africa | Egyptian property tycoon Hisham Talaat Moustafa to open three hotel training schools
  https://www.billionaires.africa/2026/12/16/egyptian-property-tycoon-hisham-talaat-moustafa-to-open-three-hotel-training-schools/
## ETEL  (8 leads)
- Thu 17 Dec | اليوم السابع | المصرية للاتصالات تنتهى من تحويل الشبكات النحاسية للألياف الضوئية بالوادى الجديد
  https://www.youm7.com/story/2026/12/17/المصرية-للاتصالات-تنتهى-من-تحويل-الشبكات-النحاسية-للألياف-الضوئية-بالوادى/7659262
  > انتهت الشركة المصرية للاتصالات من تنفيذ أعمال تحويل الشبكات النحاسية إلى شبكات الألياف الضوئية بمحافظة الوادي الجديد، لتصبح أول محافظة تستكمل هذه الأعمال ضمن المرحلة الأولى من المبادرة الرئاسية "حياة كريمة".
- Thu 17 Dec | Submarine Networks | Telecom Egypt Expands Sinai Subsea Mesh with Sharm El Sheikh–Ras Ghareb Cable Landings
  https://www.submarinenetworks.com/en/systems/asia-europe-africa/sharm-el-sheikh–ras-ghareb/telecom-egypt-expands-sinai-subsea-mesh-with-sharm-el-sheikh–ras-ghareb-cable-landings
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | DNE Africa | Egypt mobile networks: WE fastest at 82Mbps in Q3
  https://africa.dailynewsegypt.com/egypt-mobile-networks-quality/
  > Egypt mobile networks all posted faster average download speeds in the third quarter, with Telecom Egypt’s WE in front at 82Mbps, the telecom regulator said on Tuesday 15 December. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Wed 16 Dec | آراب فاينانس | كولت والمصرية للاتصالات تنشآن نقطتين لنقل الإنترنت فائق السرعة
  https://www.arabfinance.com/ar/news/19317
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | اليوم السابع | الشهر العقاري يُطلق خدمات رقمية جديدة.. وزير العدل: مستمرون فى تطوير المنظومة.. لأول مرة الاستعلام عن العقود بتطبيق عقاراتى..وربط التوكيلات بـ 38 بنكا لمكافحة التزوير.. واستخدام 1500 منفذ من المصرية ل
  https://www.youm7.com/story/2026/12/15/الشهر-العقاري-يُطلق-خدمات-رقمية-جديدة-وزير-العدل-مستمرون-فى/7656839
- Tue 15 Dec | جريدة الدستور | أسعار باقات الإنترنت WE اليوم 15 ديسمبر 2026.. هل توجد زيادات جديدة؟
  https://www.dostor.org/5814593
- Mon 14 Dec | www.mltzm.com | نواب الاتصالات يطالبون المصرية للاتصالات بخطة زمنية لتحديث الإنترنت في 15 قرية بالمنيا
  https://www.mltzm.com/23893
- Mon 14 Dec | https://www.youlyou.com/ | سهم CIB والمصرية للاتصالات ضمن الأسهم القيادية الرابحة اليوم رغم خسائر البورصة
  https://www.youlyou.com/117585
## PHDC  (6 leads)
- Wed 16 Dec | آراب فاينانس | رئيس بالم هيلز: ندرس مشروعات عقارية جديدة بالشراكة مع جهاز مستقبل مصر
  https://www.arabfinance.com/ar/news/newdetails/ندرس-مشروعات-عقارية-جديدة
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | https://www.youlyou.com/ | بالم هيلز مستقر.. أسعار الأسهم القيادية بالبورصة المصرية اليوم 15 ديسمبر 2026
  https://www.youlyou.com/119008
  > 1- إي إف جي القابضة تتصدر الأسهم القيادية المرتفعة بالبورصة بنسبة 3.40% 2- الإسكندرية لتداول الحاويات تصعد 2.46% وابن سينا فارما ترتفع 2.73% 3- جهينة تتصدر الأسهم المتراجعة بنسبة 3.56% 4- جي بي كوربوريشن تهبط 2.90% وموبكو تتراجع 2.63% 5- سهم بالم هيلز يستقر عند 11 جنيها دون تغيير
- Mon 14 Dec | اليوم السابع | صفقات الكبار: 3.3 مليون سهم شراء في العربية للأسمنت.. وبيع 400 ألف في بالم هيلز
  https://www.youm7.com/story/2026/12/14/صفقات-الكبار-3-3-مليون-سهم-شراء-في-العربية-للأسمنت/7654564
  > شهدت تعاملات الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم بالبورصة المصرية، خلال جلسة تداول أمس الأحد، تنفيذ 27 عملية شراء وبيع على أسهم 21 شركة مقيدة، تضمنت 18 عملية شراء و9 عمليات بيع، وسط تحركات لافتة على أسهم العربية للأسمنت والجيزة العامة للمقاولات والاستثمار العقاري ومستشفى النزهة الدولي والعربية للصناعات المعدنية والاستثمارات الصناعية.
## SWDY  (8 leads)
- Thu 17 Dec | Social News XYZ | Afreximbank Academy and ElSewedy University Deepen Partnership to Build Africa’s Next Generation of Skilled Talent
  https://www.socialnews.xyz/2026/12/17/afreximbank-academy-and-elsewedy-university-deepen-partnership-to-build-africas-next-generation-of-skilled-talent/?utm_source=rss&utm_medium=rss&utm_campaign=afreximbank-academy-and-elsewedy
  > Afreximbank Academy (AFRACAD), the learning and capacity development arm of the African Export-Import Bank (Afreximbank) (www.Afreximbank.com), ELSewedy University - Polytechnic of Egypt, and Elsewedy Electric have announced new milestones in their partnership to equip young Africans with practical skills and industry experience.
- Thu 17 Dec | الخلاصة نت | ساجاس تبيع حصة 2.5% في السويدي بـ5.76 مليار جنيه
  https://www.khlaasa.net/1555661
  > الخميس 17 ديسمبر 2026 18:50:59 أعلنت شركة "ساجاس للاستثمار"، المدرجة في سوق النمو التابع لسوق أبوظبي للأوراق المالية، إتمام شركتها التابعة المملوكة لها بالكامل، "إلكترا إنفستمنت هولدينج"، عملية بيع حصة تعادل 2.5% من رأس مال شركة "السويدي إليكتريك"، بقيمة إجمالية وصلت إلى نحو 5.76 مليار جنيه مصري، أي ما يعادل 390 مليون درهم.
- Thu 17 Dec | elghad.news | 125 خريجاً جديداً.. البنك الأهلي المصري ومؤسسة السويدي إليكتريك يحتفلان بدفعة التعليم الفني 2025/2026
  https://elghad.news/316473/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ORAS  (8 leads)
- Wed 16 Dec | شبكة تواصل الإخبارية | “أوراسكوم كونستراكشون” تسلم مركز مجدي يعقوب العالمي للقلب بمدينة 6 أكتوبر
  https://twaslnews1.twaslnews.com/9677655/
  (page: did not load (403))
- Wed 16 Dec | آراب فاينانس | Orascom Construction completes works at Magdi Yacoub Global Heart Centre
  https://www.arabfinance.com/en/news/newdetails/orascom-construction-completes-works-at-magdi-yacoub-centre
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | بوابة التكنولوجيا المالية | «أوراسكوم للإنشاءات» تعلن افتتاح وتسليم مركز «مجدي يعقوب العالمي» للقلب بمدينة أكتوبر
  https://www.fintechgate.net/260290
  > 304 أسرة و12 ألف تدخل طبي سنويًا «أوراسكوم للإنشاءات» تعلن افتتاح وتسليم مركز «مجدي يعقوب العالمي» للقلب بمدينة أكتوبر أعلنت شركة أوراسكوم للإنشاءات، افتتاح وتسليم مركز مجدي يعقوب العالمي للقلب، وهو صرح متطور للرعاية الصحية وأبحاث القلب، يقع بمدينة السادس من أكتوبر في جمهورية مصر العربية. [Figures on the page: consolidated; nine months. Check which one each figure is.]
## FWRY  (4 leads)
- Thu 17 Dec | ar.mqalat.nl | تراجع 38 سهما من أسهم الشورت سيلينج في أول يوم وفوري تتصدر الرابحين بـ 4.92%
  https://ar.mqalat.nl/92763/
  > 1- تراجعت 38 سهما من الأسهم الـ80 المتاح عليها الشورت سيلينج في أول يوم لتطبيق الآلية بالبورصة المصرية مقابل ارتفاع 37 سهما واستقرار 5 أسهم 2- تصدر سهم فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية قائمة الأسهم الرابحة بنسبة ارتفاع 4.92% ليغلق عند 17.90 جنيه.
- Wed 16 Dec | آراب فاينانس | Fawry launches enhanced financial services on MyFawry Yellowcard
  https://www.arabfinance.com/en/news/16034
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | شبكة تواصل الإخبارية | "رايتس ووتش" تطالب حكومة آيزنكوت بالسماح الفوري بدخول مساعدات غزة
  https://twaslnews1.twaslnews.com/9598174/
  (page: did not load (403))
- Mon 14 Dec | AD HOC NEWS | Fawry stock capital plan doubles paid-in capital to EGP 3.4bn
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/fawry-stock-capital-plan-doubles-paid-in-capital-to-egp-3-4bn/70669647
  > Fawry plans to double its issued and paid-in capital to about EGP 3.41 billion after the Financial Regulatory Authority approved the proposal on Wednesday, December 9, 2026.
## ABUK  (3 leads)
- Tue 15 Dec | بوابة أخبار اليوم الإلكترونية | الجونة يتقدم على أبو قير للأسمدة في الشوط الأول
  https://akhbarelyom.com/news/newdetails/4923857/1/الجونة-يتقدم-على-أبو-قير-للأسمدة-في-الشو
  > انتهى الشوط الأول من مباراة الجونة وأبو قير للأسمدة، على ملعب خالد بشارة بمدينة الغردقة، ضمن منافسات الجولة الحادية عشرة من مسابقة الدوري المصري. تقدم الجونة على أبو قير للأسمدة، بهدف دون رد، أحرزه نور السيد عند الدقيقة 14 من زمن المباراة عن طريق ركلة جزاء نفذها بنجاح.
- Sun 13 Dec | عالم الطاقة | أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية
  https://www.alamaltaqa.com/52433
  > أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية حصولها على شهادة التحقق الدولية للبصمة الكربونية للشركة الصادرة عن جهة التحقق الدولية المستقلة (TUV HELLAS (TÜV NORD باليونان، وفقاً لمتطلبات المواصفة الدولية 1:2018-14064 ISO، حيث تمت أعمال المراجعة والتحقق وفقاً للمواصفة الدولية .ISO 14064-3:2019
- Sun 13 Dec | اخبارك نت | «أبوقير للأسمدة» تحصل على شهادة البصمة الكربونية وتصدر إعلانات بيئية لمنتجاتها الرئيسية | أموال الغد
  https://akhbarak.net/news/details/49605291/4/أبوقير-للأسمدة-تحصل-على-شهادة-البصمة-الكربونية-وتصدر-إعلانات-بيئية-لمنتجاتها-الرئيسية-أموال-الغد
  > أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية نجاحها في الحصول على شهادة التحقق الدولية للبصمة الكربونية للشركة، إلى جانب إصدار ونشر الإعلانات البيئية لعدد من منتجاتها الرئيسية على منصة دولية متخصصة، في خطوة تستهدف تعزيز الاستدامة البيئية ورفع القدرة التنافسية لمنتجاتها بالأسواق العالمية.
## HRHO  (8 leads)
- Thu 17 Dec | بوابة بلوم | هيرميس تتوقع استقرار الدولار بين 52 و55 جنيهاً خلال 2027
  https://bloom-gate.com/أسواق/هيرميس-تتوقع-استقرار-الدولار-بين-52-و55-جن/
  (page: did not load (URLError))
- Thu 17 Dec | ايكونومي بلس | "إي إف جي" تتوقع تحرك الدولار بين 52 و55 جنيها خلال 2027
  https://economyplusme.com/ar/news/34929
  > "إي إف جي" تتوقع تحرك الدولار بين 52 و55 جنيها خلال 2027 توقعت مجموعة إي إف جي القابضة أن يتحرك سعر صرف الدولار مقابل الجنيه داخل نطاق يتراوح بين 52 و55 جنيهاً للدولار خلال 2027.
- Thu 17 Dec | الاقتصادي نيوز | EFG Finance SMEs Changes Name to Esbaq to Strengthen Support for Egypt’s Businesses
  https://eleqtisadenews.com/en/efg-finance-smes-changes-name-to-esbaq-to-strengthen-support-for-egypts-businesses/
  (page: did not load (403))
## CLHO  (2 leads)
- Wed 16 Dec | آراب فاينانس | مستشفى كليوباترا تتعاون مع الذراع الطبية لفواز الحكير لإطلاق مستشفى في الرياض
  https://www.arabfinance.com/ar/news/13917
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | ad-hoc-news.de | Cleopatra Hospitals stock: Q3 net profit falls 6.3%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-q3-net-profit-falls-6-3-prozent/70669575
  > Cleopatra Hospitals Group's consolidated net profit fell 6.3 percent year over year to EGP 252.02 million in the third quarter of 2026, according to IntelliNews. The company released the results on December 7 for the quarter ended September 30. Quarterly revenue increased 38.79 percent year over year to EGP 2.69 billion. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
## JUFO  (8 leads)
- Wed 16 Dec | آراب فاينانس | جهينة تقرر توزيع أرباح على المساهمين وزيادة رأس المال
  https://www.arabfinance.com/ar/news/27764
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | اوان مصر | تموين جهينة يشن حملات رقابية على المخابز ومستودعات البوتاجاز.. وتحرير 16 مخالفة تموينية
  https://www.awanmasr.com/تموين-جهينة-يشن-حملات-رقابية-على-المخا/
  > شنت إدارة التموين بمركز جهينة بمحافظة سوهاج حملات رقابية مكثفة على المخابز البلدية ومستودعات البوتاجاز، لمتابعة انتظام العمل والتأكد من الالتزام بالقرارات التموينية، وضبط أي مخالفات من شأنها الإضرار بحقوق المواطنين أو التلاعب بالدعم، وذلك بتوجيهات الدكتور سامح التوني، وكيل وزارة التموين بسوهاج.
- Wed 16 Dec | Food Business Middle East & Africa | Juhayna Food Industries invests US$32.2M to expand Enmaa dairy farm
  https://www.foodbusinessmea.com/juhayna-food-industries-invests-us32-2m-to-expand-enmaa-dairy-farm/
  > Juhayna Food Industries invests US$32.2M to expand Enmaa dairy farm The company has not said how many cows it plans to add or how much extra milk the farm will produce. [Figures on the page: standalone; consolidated; attributable to shareholders. Check which one each figure is.]
- Wed 16 Dec | برس بي | الكبار اشتروا في جهينة 3 مرات وباعوا في التجاري الدولي مرتين في نفس الجلسة
  https://arabic.pressbee.net/show11179210.html?title=الكبار-اشتروا-في-جهينة-3-مرات-وباعوا-في-التجاري-الدولي-مرتين-في-ن
  (page: did not load (403))
- Tue 15 Dec | أموال الغد | جهينة تضخ 1.3 مليار جنيه استثمارات جديدة في الآلات والمعدات
  https://amwalalghad.com/2026/12/15/جهينة-تضخ-1-3-مليار-جنيه-استثمارات-جديدة/
- Tue 15 Dec | Billionaires.Africa | Egyptian tycoon Safwan Thabet's Juhayna expands dairy farm with $32 million bank loan
  https://www.billionaires.africa/2026/12/15/egyptian-tycoon-safwan-thabets-juhayna-expands-dairy-farm-with-32-million-bank-loan/
- Mon 14 Dec | https://www.youlyou.com/ | حملة رقابية بجهينة تسفر عن تحرير 19 محضر مخالفة للمحال والمطاعم والمخابز
  https://www.youlyou.com/117244
- Mon 14 Dec | جريدة البورصة | "جهينة" تنفي إصدار توقعات بشأن إيرادات وأرباح 2026 و2027
  https://alborsaanews.com/2026/12/14/2013341
## MFPC  (8 leads)
- Wed 16 Dec | بترونيوز | رئيس "موبكو" ممثلاً لشركات الأسمدة المصرية بمجلس إدارة الاتحاد العربي للأسمدة لدورة 2027-2028
  https://petro-news.com/185786
  (page: did not load (403))
- Wed 16 Dec | المستقبل اليوم | رئيس موبكو ممثلاً لشركات الأسمدة بالاتحاد العربي لعامين
  https://www.elmostqpalelyuom.com/39431
  > رئيس موبكو ممثلاً لشركات الأسمدة بالاتحاد العربي لعامين اختار الاتحاد العربي للأسمدة المهندس أسامة عبد الرحمن، رئيس مجلس الإدارة والعضو المنتدب لشركة مصر لإنتاج الأسمدة «موبكو»، ليمثل شركات الأسمدة المصرية في عضوية مجلس إدارة الاتحاد لدورة 2027–2028، وذلك في خطوة تعكس الثقة في الكفاءات والخبرات المصرية بقطاع الأسمدة.
- Wed 16 Dec | جريدة المال | الأهلي فاروس: أبو قير للأسمدة تتفوق استثماريا على موبكو في سيناريوهات 2027 حال توحيد أسعار الغاز
  https://almalnews.com/2154234/الأهلي-فاروس-أبو-قير-للأسمدة-تتفوق-استثماريا/
  (page: only 22 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (2 leads)
- Wed 16 Dec | آراب فاينانس | Eastern Company sets new cigarette prices
  https://www.arabfinance.com/en/news/16443
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | آراب فاينانس | الشرقية للدخان تبدأ صرف التوزيعات النقدية للمساهمين اعتبارًا من 25 مايو
  https://www.arabfinance.com/ar/news/newdetails/الشرقية-للدخان-تبدأ-صرف-التوزيعات-النقدية-للمساهمين-اعتبارًا-من-25-مايو
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFIH  (8 leads)
- Wed 16 Dec | جريدة البورصة | "إي فاينانس" ترشح "عبد الجواد" مراقبًا لحسابات المجموعة خلفًا لـ"القوصي"
  https://alborsaanews.com/2026/12/16/2013892
  > رشحت شركة “إي فاينانس للاستثمارات المالية والرقمي”، ياسر عبد الجواد، الشريك بمؤسسة «KPMG حازم حسن»، لتولي مهام مراقب حسابات المجموعة عن السنة المالية المنتهية في 31 ديسمبر الجاري، خلفًا لحسام القوصي. [Figures on the page: consolidated; unaudited or preliminary; nine months; first half; attributable to shareholders. Check which one each figure is.]
- Wed 16 Dec | أموال الغد | «إي فاينانس» ترشح ياسر عبد الجواد مراقبًا لحسابات المجموعة خلفًا لحسام القوصي
  https://amwalalghad.com/2026/12/16/إي-فاينانس-ترشح-ياسر-عبد-الجواد-مراق/
  (same wording as the جريدة البورصة story above: one source, not two)
- Tue 15 Dec | آراب فاينانس | إي فاينانس تقرر توزيع كوبون نقدي بقيمة 0.11365 جنيه للسهم
  https://www.arabfinance.com/ar/news/newdetails/إي-فاينانس-تقرر-توزيع-كوبون-نقدي-بقيمة-0و11365-جنيه-للسهم
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Thu 17 Dec | جريدة المال | بنك القاهرة يطرح شهادتي «بريمو» الثلاثيتين بعائد متغير يصل إلى 20.50%
  https://almalnews.com/2154695/بنك-القاهرة-يطرح-شهادتي-«بريمو»-الثلاثيتين-بعائد/
  > طرح بنك القاهرة شهادتي الادخار الثلاثيتين «بريمو» ذات العائد المتغير بالجنيه المصري، بعائد سنوي يصل إلى 20.50% يُصرف شهرياً، وعائد 20.25% يُصرف يومياً، بحد أدنى للإصدار يبدأ من 1,000 جنيه ومضاعفاتها، دون حد أقصى لقيمة الشهادة.
- Thu 17 Dec | شبكة تواصل الإخبارية | بنك القاهرة يطرح شهادتي «بريمو» الثلاثية بعائد يصل إلى 20.50% سنويًا
  https://twaslnews1.twaslnews.com/9790021/
  (page: did not load (403))
- Thu 17 Dec | بوابة المصرف | من ألف جنيه ودون حد أقصى.. بنك القاهرة يطرح شهادتي «بريمو» بعائد متغير يصل إلى 20.50% وصرف يومي أو شهري
  https://www.almasraf.news/من-ألف-جنيه-ودون-حد-أقصى-بنك-القاهرة-يط/
  > أعلن بنك القاهرة طرح شهادتي الادخار الثلاثية «بريمو» متغيرتي العائد بالجنيه المصري، وفق بيان صحفي ورد إلى «بوابة المصرف». وتبلغ نسبة العائد السنوي 20.50% للشهادة ذات الصرف الشهري، مقابل 20.25% للشهادة ذات الصرف اليومي. وأوضح محمد ثروت، رئيس مجموعة التجزئة المصرفية والقروض متناهية الصغر ببنك القاهرة، أن الطرح يأتي ضمن جهود تطوير المنتجات الادخارية.
## EGAL  (2 leads)
- Wed 16 Dec | AL Circle | Egypt Aluminum plans to nearly double annual capacity to 600kt with Trafigura partnership
  https://www.alcircle.com/news/egypt-aluminum-plans-to-nearly-double-annual-capacity-to-600-000-tonnes-with-trafigura-partnership-122370
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 14 Dec | ad-hoc-news.de | Egypt Aluminum stock plans 300,000 tonnes of new capacity
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egypt-aluminum-stock-plans-300-000-tonnes-of-new-capacity/70669627
  > Egypt Aluminum plans to expand production and exports through a partnership with Trafigura, according to a report published by WNW on December 10, 2026. The expansion would add about 300,000 tonnes of annual capacity at the company's Nag Hammadi complex and bring total output close to 600,000 tonnes.
## AMOC  (1 leads)
- Sun 13 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - بيانات الشركة | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/profile
  (page read: it never names the company, so probably not about it: skip)
## SKPC  (2 leads)
- Tue 15 Dec | Pioneers Misr | زيادة الغاز.. ضغوط محتملة على «سيدبك» دون «أبو قير» بالبورصة
  https://pioneersmisr.com/125810/
  > كشفت بحوث شركة «نعيم للوساطة في الأوراق المالية» أن قرار الحكومة رفع أسعار الغاز الطبيعي المورد لعدد من الأنشطة الصناعية إلى 8.75 دولار لكل مليون وحدة حرارية بريطانية، اعتبارًا من 16 ديسمبر الجاري، لن يضيف ضغوطًا جديدة على ربحية شركات الأسمدة النيتروجينية المدرجة بالبورصة المصرية، بينما تظل شركة سيدي كرير للبتروكيماويات الأكثر عرضة للتأثيرات المحتملة ...
- Sun 13 Dec | https://www.youlyou.com/ | القلعة وسيدبك وبالم هيلز تقود ارتفاعات الأسهم القيادية بالبورصة.. وإي إف جي تتراجع 4.7%
  https://www.youlyou.com/116384
  > 1- القلعة للاستثمارات المالية تتصدر ارتفاعات الأسهم القيادية بنسبة 8.47% إلى 5.76 جنيه 2- مجموعة إي إف جي القابضة تتصدر التراجعات بنسبة 4.7% إلى 25.16 جنيه 3- إي فاينانس تتراجع 4.07% وراية القابضة تهبط 3.10% 4- سهم القلعة يتصدر كميات التداول بنحو 168.8 مليون سهم 5- البنك التجاري الدولي يتراجع 0.56% وطلعت مصطفى تنخفض 1.83%
## EFID  (8 leads)
- Wed 16 Dec | آراب فاينانس | إيديتا تقرر بيع معدات مستعملة لوحدتها في المغرب بـ 2.4 مليون جنيه
  https://www.arabfinance.com/ar/news/newdetails/مصر-لتأمينات-الحياة-تطرح-15-من-أسهمها-في-البورصة-المصرية?id=401
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | اخبارك نت | إيديتا تحصل على تمويلات بأكثر من 2.75 مليار جنيه من 5 جهات | أموال الغد
  https://akhbarak.net/news/details/49611193/4/إيديتا-تحصل-على-تمويلات-بأكثر-من-2-75-مليار-جنيه-من-5-جهات-أموال-الغد
  > حصلت شركة إيديتا للصناعات الغذائية على تمويلات وقروض بإجمالي 2.75 مليار جنيه، بالإضافة إلى 25 مليون دولار من مؤسسة التمويل الدولية، خلال الفترة من بداية يناير وحتى نهاية سبتمبر 2026، وذلك عبر اتفاقيات تمويل مع 6 جهات مصرفية وتمويلية، بهدف دعم خطط التوسع وزيادة الطاقة الإنتاجية وتحديث خطوط الإنتاج، إلى جانب تمويل رأس المال العامل ...
- Wed 16 Dec | Pioneers Misr | تخفيض رأس مال إيديتا الأرشيف
  https://pioneersmisr.com/tag/تخفيض-رأس-مال-إيديتا/
  (page: only 36 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | آراب فاينانس | إيديتا تفصح عن نيتها نحو زيادة أسعار منتجاتها بعد ارتفاع سعر الوقود
  https://www.arabfinance.com/ar/news/newdetails/إيديتا-تفصح-عن-نيتها-نحو-زيادة-أسعار-منتجاتها
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | الاقتصادي نيوز | إيديتا تدعو عموميتها لبحث تخفيض رأس المال إلى 416.7 مليون جنيه
  https://eleqtisadenews.com/إيديتا-تدعو-عموميتها-لبحث-تخفيض-رأس-ال/
- Tue 15 Dec | آراب فاينانس | إيديتا تدعو جمعيتها غير العادية لمناقشة خفض رأس المال إلى 416.7 مليون جنيه
  https://www.arabfinance.com/ar/news/newdetails/إيديتا-تدعو-جمعيتها-غير-العادية-لمناقشة-خفض-رأس-المال-إلى-416و7-مليون-جنيه
- Tue 15 Dec | ايكونومي بلس | "إيديتا": لا نية لرفع الأسعار حاليا رغم ارتفاع تكاليف الوقود
  https://economyplusme.com/ar/news/34849
- Tue 15 Dec | اخبارك نت | «إيديتا» تستعد لبدء تشغيل مصنعها الجديد بأكتوبر نهاية الربع الأول 2027 | أموال الغد
  https://akhbarak.net/news/details/49608820/4/إيديتا-تستعد-لبدء-تشغيل-مصنعها-الجديد-بأكتوبر-نهاية-الربع-الأول-2027-أموال-الغد
## AAPL  (8 leads)
- Thu 17 Dec | 24/7 Wall St. | Apple's Lead Over Alphabet Just Hit a Record $1.7 Trillion. Is It the Safest Big Tech Stock for 2027?
  https://247wallst.com/investing/2026/12/17/apples-lead-over-alphabet-just-hit-a-record-1-7-trillion-is-it-the-safest-big-tech-stock-for-2027/
  > Apple’s Lead Over Alphabet Just Hit a Record $1.7 Trillion. Is It the Safest Big Tech Stock for 2027? Investors leaving AI infrastructure names are paying up for durable cash flow, and Apple (NASDAQ:AAPL | AAPL Price Prediction) has benefited from that shift.
- Thu 17 Dec | 24/7 Wall St. | Apple Stock Sinks to Its Lowest Since September
  https://247wallst.com/investing/2026/12/17/apple-stock-sinks-to-its-lowest-since-september/
  > Apple Stock Sinks to Its Lowest Since September This post may contain links from our sponsors and affiliates, and Flywheel Publishing may receive compensation for actions taken through them. Apple (NASDAQ:AAPL | AAPL Price Prediction) slipped 0.34% to $326.57 while the Nasdaq Composite rose 1.48% to 23,448.50 and the S&P 500 gained 1.17%.
- Thu 17 Dec | GuruFocus | Apple (AAPL) Stock: Analysts Warn Safe-Haven Bet Faces Hidden Risks
  https://www.gurufocus.com/news/9261537/apple-aapl-stock-analysts-warn-safehaven-bet-faces-hidden-risks
  > On December 17, 2026, analysts warned that investor enthusiasm for Apple Inc. AAPL may be running ahead of the fundamentals.
## MSFT  (8 leads)
- Thu 17 Dec | TIKR.com | Being AI’s No. 1 Lab Is “Extremely Expensive,” Says Microsoft’s AI CEO. Its No. 4 Model Is 10x Cheaper
  https://www.tikr.com/blog/being-ais-no-1-lab-is-extremely-expensive-says-microsofts-ai-ceo-its-no-4-model-is-10x-cheaper?
  > - Microsoft AI CEO Mustafa Suleyman said being the top AI lab is “extremely expensive,” and that Microsoft’s new model makes it the No. 4 lab in coding at a tenth of the cost per token. - Cheaper in-house models protect Microsoft’s margins and cut its reliance on OpenAI, while Azure still sells frontier models.
- Thu 17 Dec | Benzinga | Beyond Nvidia: JPMorgan's 10 Technology Stock Picks for 2027 - Microsoft (NASDAQ:MSFT), Palantir Technolo
  https://www.benzinga.com/trading-ideas/long-ideas/26/12/64252287/jpmorgan-technology-stock-picks-2027
  (page: did not load (403))
- Thu 17 Dec | Barron's | Microsoft Stock Is Morgan Stanley’s Top Software Pick for 2027 and It’s a Bold Choice
  https://www.barrons.com/articles/microsoft-stock-morgan-stanley-top-software-pick-52a2337a
  (page: did not load (401))
## NVDA  (8 leads)
- Thu 17 Dec | Barchart.com | Nvidia Stock Is Roaring Back, But a Legal Bombshell Just Dropped That Could Stop It Cold
  https://www.barchart.com/story/news/9332835/nvidia-stock-is-roaring-back-but-a-legal-bombshell-just-dropped-that-could-stop-it-cold
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | Barron's | Nvidia Stock Gets a Boost From Lutnick’s Senate Grilling
  https://www.barrons.com/articles/nvidia-stock-price-lutnick-hearing-64bcc9f1
  (page: did not load (401))
- Thu 17 Dec | The Motley Fool | Nvidia Stock Could Be Worth This Much If It Hits Wall Street's $725 Billion Revenue Forecast
  https://www.fool.com/investing/2026/12/17/nvidia-stock-could-be-worth-this-much-if-it-hits-wall-street-s-usd725-billion-revenue-forecast/
  > By Ryan Vanzo – - Analysts expect Nvidia's revenue to more than triple between fiscal 2026 and fiscal 2028. - At a realistic profit margin, that comes to about $16.50 in earnings per share. - Trading at about $125 now, the stock is valued at less than 8 times that expected earnings figure.
- Thu 17 Dec | Investor's Business Daily | Nvidia Stock Rises As Commerce Secretary Decries 'Fake News'
  https://www.investors.com/news/technology/nvidia-stock-commerce-secretary-decries-fake-news/
  > Commerce Secretary Howard Lutnick testified Thursday on Capitol Hill that his agency is committed to preventing the diversion of Nvidia (NVDA) AI chips into China. He claimed reports that he ignored warnings about smuggling as "fake news." Nvidia stock rose. Copyright ©2026 Investor's Business Daily, LLC.
- Thu 17 Dec | marketscreener.com | Lutnick Denies Son's Firm Sold Nvidia Stock After Smuggling Briefing
  https://www.marketscreener.com/news/lutnick-denies-son-s-firm-sold-nvidia-stock-after-smuggling-briefing-ce7850ddda8bff2d
- Thu 17 Dec | Quartz | Nvidia stock heads for biggest gain since Jensen Huang's return on Anthropic chip deal talks
  https://qz.com/nvidia-stock-anthropic-chip-talks-huang-gain-121726
- Thu 17 Dec | The Globe and Mail | Why Nvidia Stock Just Popped
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA-Q/pressreleases/9332388/why-nvidia-stock-just-popped/
- Thu 17 Dec | C-SPAN | Commerce Secy. Lutnick Denies Knowledge of President Trump Trading in NVIDIA Stock
  https://www.c-span.org/clip/senate-committee/commerce-secy-lutnick-denies-knowledge-of-president-trump-trading-in-nvidia-stock/5212820
## AMZN  (8 leads)
- Thu 17 Dec | FourWeekMBA | Gabelli Ranks Nvidia 1st of 1,184 Stocks; Amazon Cut 12%
  https://fourweekmba.com/ai-gabelli-ranks-nvidia-1st-of-1184-stocks-amazon-cut-12/
  (page: did not load (403))
- Thu 17 Dec | GuruFocus | Amazon (AMZN) Stock Rises as CEO Sees AWS Reaching $1 Trillion in Revenue
  https://www.gurufocus.com/news/9261875/amazon-amzn-stock-rises-as-ceo-sees-aws-reaching-1-trillion-in-revenue
  > On December 17, 2026, Amazon.com Inc. AMZN shares climbed nearly 3% to about $257.45 in early trading after CEO Andy Jassy outlined an optimistic long-term view for Amazon Web Services. Based on the latest GuruFocus data, AMZN last traded at $258.47, which is 1.6% below its GF Value™ of $262.58.
- Thu 17 Dec | FourWeekMBA | Thiel’s Fund Ranks Amazon 1st of 4 Stocks, Drops 4 Utilities
  https://fourweekmba.com/ai-thiels-fund-ranks-amazon-1st-of-4-stocks-drops-4-utilities/
  (page: did not load (403))
## GOOGL  (8 leads)
- Thu 17 Dec | Seeking Alpha | Alphabet: Negative Free Cash Flow Is A Gift (NASDAQ:GOOGL)
  https://seekingalpha.com/article/4978696-alphabet-negative-free-cash-flow-is-a-gift
  > If you could borrow money at a 5% - 6% interest rate and deploy it at 20%+ (with a 5-year track record of 30%), how much would you invest per year? There is only one answer: assuming a reasonable risk, as much as
- Thu 17 Dec | TradingKey | Alphabet Inc Stock (GOOGL) Moved Up by 4.43% on Dec 17: What Signal Does It Send?
  https://www.tradingkey.com/news/market-movers/262353204-market-movers-googl-20261217
  > Alphabet Inc Stock (GOOGL) Moved Up by 4.43% on Dec 17: What Signal Does It Send? Alphabet Inc (GOOGL) moved up by 4.43%. The Software & IT Services sector is up by 3.18%.
- Thu 17 Dec | TradingKey | Alphabet Inc Stock (GOOG) Moved Up by 4.54% on Dec 17: Key Drivers Unveiled
  https://www.tradingkey.com/news/market-movers/262353200-market-movers-goog-20261217
  > Alphabet Inc Stock (GOOG) Moved Up by 4.54% on Dec 17: Key Drivers Unveiled Alphabet Inc (GOOG) moved up by 4.54%. The Software & IT Services sector is up by 3.18%. Top 3 stocks by turnover in the sector: Meta Platforms Inc (META) up 3.42%; Oracle Corp (ORCL) up 5.60%; Alphabet Inc (GOOGL) up 4.43%.
## META  (8 leads)
- Thu 17 Dec | Kalkine | Why Did Meta Platforms (NASDAQ:META) Gain 3.07% in One Session While Staying Below Its High?
  https://kalkine.com.au/news/technology/why-did-meta-platforms-nasdaqmeta-gain-307-in-one-session-while-staying-below-its-high
  (page: did not load (403))
- Thu 17 Dec | 재경일보 | Meta Platforms Shares Rise 4.62 Percent in New York Trading
  https://news.jkn.co.kr/editions/english/post/1174649
  > closed at $709.20 on December 17, 2026, marking a 4.62% increase of $31.29. The gain follows recent industry discussions regarding the company's strategic financial management and regulatory developments in the United Kingdom. (META) shares experienced a notable upward movement during the trading session on December 17, 2026, closing at $709.20.
- Thu 17 Dec | TIKR.com | UK Orders WhatsApp to Let Rival AI Agents In. That’s a Dent in Meta’s Muse Strategy
  https://www.tikr.com/blog/uk-orders-whatsapp-to-let-rival-ai-agents-in-thats-a-dent-in-metas-muse-strategy?ref=yahoofinance&tlnk=yf-261217-r25wv2g4
  > - The UK’s Competition and Markets Authority told Meta Platforms to let rival AI agents onto WhatsApp while it investigates. - The order cuts into Muse’s biggest advantage, distribution through Meta’s apps, but covers only the UK and WhatsApp’s business channel.
- Thu 17 Dec | Investing.com | Why is Meta Platforms stock surging today?
  https://www.investing.com/news/stock-market-news/why-is-meta-platforms-stock-surging-today-93CH-5092999
  (page: did not load (403))
- Thu 17 Dec | TIKR.com | About $60 Billion of Meta’s Business Is “Commercialized Regret,” per Derek Thompson. That’s a Big Risk for Meta
  https://www.tikr.com/blog/about-60-billion-of-metas-business-is-commercialized-regret-per-derek-thompson-thats-a-big-risk-for-meta?ref=yahoofinance&tlnk=yf-261217-8f78j4vx
- Thu 17 Dec | Traders Union | Meta Platforms shares weekly forecast: Consolidates tightly below resistance as traders seek direction
  https://tradersunion.com/news/stocks/show/4751035-meta-platforms-drops-1-32percent-over/
- Thu 17 Dec | TradingView | Meta Stock Rises as New Muse AI Agent Targets India's 500 Million WhatsApp Users
  https://www.tradingview.com/news/gurufocus:0fdf6c7da094b:0-meta-stock-rises-as-new-muse-ai-agent-targets-india-s-500-million-whatsapp-users/
- Thu 17 Dec | Yahoo Finance | Meta’s $50 Billion Hyperion Data Center Gets 7 More Gas Plants
  https://finance.yahoo.com/energy/articles/meta-50-billion-hyperion-data-133318682.html
## TSLA  (8 leads)
- Thu 17 Dec | Yahoo Finance | Tesla’s Energy Business Could Become a Much Bigger Part of Its Valuation
  https://finance.yahoo.com/energy/articles/tesla-energy-business-could-become-154742541.html
  > - Tesla (TSLA) earns a BUY and a $407 price target, about 12% upside, as Megapacks sell out nearly through 2027. - Tesla trades at 18x book versus Ford's 1x, while GE Vernova (GEV) grew revenue 27% and holds a $197 billion backlog.
- Thu 17 Dec | Yahoo Finance | Tesla faces Robotaxi setback with crash in Round Rock, Texas
  https://finance.yahoo.com/markets/stocks/article/tesla-faces-robotaxi-setback-with-crash-in-round-rock-texas-151419262.html
  > Tesla's burgeoning robotaxi network hit a setback in Texas this week. Per EV blog Electrek, Tesla suspended robotaxi service in Round Rock, Texas, a city about 30 minutes north of Austin, where Tesla recently began service.
- Thu 17 Dec | Traders Union | Will Tesla stock extend its rally amid buyer dominance and bullish momentum?
  https://tradersunion.com/news/stocks/show/4753157-tesla-jumps-4-36percent-to-usd378-82/
  (page: did not load (403))
## JPM  (8 leads)
- Thu 17 Dec | The Tech Buzz | JPMorgan Arms 11,000 Wealth Advisors With 25+ AI Agents
  https://www.techbuzz.ai/articles/jpmorgan-arms-11-000-wealth-advisors-with-25-ai-agents
  > JPMorgan Chase is rolling out more than 25 AI agents to each of its nearly 11,000 wealth advisors in what marks one of the largest enterprise AI deployments in financial services.
- Thu 17 Dec | Benzinga | Beyond Nvidia: JPMorgan's 10 Technology Stock Picks for 2027 - Microsoft (NASDAQ:MSFT), Palantir Technolo
  https://www.benzinga.com/trading-ideas/long-ideas/26/12/64252287/jpmorgan-technology-stock-picks-2027
  (page: did not load (403))
- Thu 17 Dec | Investing.com | Why is JPMorgan Chase stock climbing today?
  https://www.investing.com/news/stock-market-news/why-is-jpmorgan-chase-stock-climbing-today-93CH-5093041
  (page: did not load (403))
## XOM  (8 leads)
- Thu 17 Dec | Yahoo Finance | What Is Drawing Fresh Attention To ExxonMobil Holdings (XOM)?
  https://finance.yahoo.com/energy/articles/drawing-fresh-attention-exxonmobil-holdings-160857202.html
  > ExxonMobil Holdings (XOM) just locked in a final investment decision for the Papua LNG project in Papua New Guinea, committing to a long lead liquefied natural gas development that targets a 2031 startup.
- Thu 17 Dec | Seeking Alpha | ExxonMobil: The War Premium Is Dissipating (NYSE:XOM)
  https://seekingalpha.com/article/4978691-exxonmobil-the-war-premium-is-dissipating
  (page: did not load (403))
- Thu 17 Dec | 24/7 Wall St. | This Schwab ETF Ignores Stock Prices When It Sets Weights. Nvidia Is Not in Its Top Five, and ExxonMobil Is No. 3
  https://247wallst.com/investing/etf/2026/12/17/this-schwab-etf-ignores-stock-prices-when-it-sets-weights-nvidia-is-not-in-its-top-five-and-exxonmobil-is-no-3/
  > This Schwab ETF Ignores Stock Prices When It Sets Weights. Nvidia Is Not in Its Top Five, and ExxonMobil Is No. An S&P 500 index fund weights its holdings by stock market value.
## AVGO  (8 leads)
- Thu 17 Dec | MarketWatch | Why AMD and Broadcom are among Wells Fargo’s top chip stocks for next year — but Micron isn’t
  https://www.marketwatch.com/story/why-amd-and-broadcom-are-among-wells-fargos-top-chip-stocks-for-next-year-but-micron-isnt-d9cadfe7
  (page: did not load (401))
- Thu 17 Dec | RealMoney Pro | I’m Raising My Broadcom Price Target Even as Elon Musk Says ‘Not True’
  https://realmoney.thestreet.com/trade-ideas/im-raising-my-broadcom-price-target-even-as-elon-musk-says-not-true
  (page: did not load (403))
- Thu 17 Dec | Coinpaper | Broadcom Stock Forecast 2027: Could Google and Anthropic Drive the Next Rally?
  https://coinpaper.com/40641/broadcom-stock-forecast-2027-could-google-and-anthropic-drive-the-next-rally
  > - Broadcom raises its fiscal 2027 AI revenue forecast to $125 billion - Anthropic plans to access 5 gigawatts of Google and Broadcom computing capacity - Broadcom authorizes up to $20 billion in share repurchases through 2027
- Thu 17 Dec | AOL.com | Battered Broadcom Stock Looks Like a Buy on Custom Chip Boom
  https://www.aol.com/articles/battered-broadcom-stock-looks-buy-155001000.html
  > - Broadcom is seeing rapid custom AI chip growth, which is expected to continue. - Meanwhile, the stock looks cheap.
- Thu 17 Dec | Investor's Business Daily | Musk Denies SpaceX, Broadcom Chip Report; Pledges Shares To Trump Accounts
  https://www.investors.com/news/spacex-broadcom-elon-musk-nvidia-ai-chips-tesla-trump-accounts/
- Thu 17 Dec | StreetInsider | Broadcom stock rises on SpaceX AI chip report
  https://www.streetinsider.com/Investing/Broadcom+stock+rises+on+SpaceX+AI+chip+report/27488887.html
- Thu 17 Dec | Investing.com | Why is Broadcom stock surging today?
  https://www.investing.com/news/stock-market-news/why-is-broadcom-stock-surging-today-93CH-5093010
- Thu 17 Dec | The Motley Fool | Great News for Broadcom Stock Investors
  https://www.fool.com/investing/2026/12/17/great-news-for-broadcom-stock-investors/
## BRK.B  (8 leads)
- Thu 17 Dec | AOL.com | Warren Buffett Revealed Who Actually Wins (and Loses) in the Stock Market
  https://www.aol.com/articles/warren-buffett-revealed-actually-wins-163009000.html
  > Warren Buffett, former CEO of Berkshire Hathaway, passed away on Dec. 1, 2026 after 60 years manning the helm of what is widely considered the most successful investment firm ever.
- Thu 17 Dec | Yahoo | Warren Buffett’s Will Sparks Tension at CNBC: Staffers ‘Rolling Their Eyes’
  https://www.yahoo.com/entertainment/celebrity/deaths-obituaries/articles/warren-buffett-sparks-tension-cnbc-162105573.html
  > Some CNBC staffers are reportedly less than thrilled that two of their colleagues were named in Warren Buffett's will. The billionaire investor's will was filed in Nebraska on Monday, December 14, and according to Page Six, CNBC anchor Becky Quick and managing editor Lacy O'Toole were among those named in it.
- Thu 17 Dec | TheStreet | Berkshire CEO Greg Abel faces an $8.5 billion housing test
  https://www.thestreet.com/economy/warren-buffetts-successor-has-a-bold-105-billion-ai-bet
  (page: did not load (403))
## WMT  (8 leads)
- Thu 17 Dec | Yahoo Finance | Walmart Closes Measurement Loop
  https://finance.yahoo.com/media-advertising/articles/walmart-closes-measurement-loop-155010927.html
  > Walmart has moved to capture a larger share of brand advertising budgets by turning creator marketing into a measurable performance channel. The company on Thursday explained how it hasextended closed-loop measurement beyond traditional digital advertising and into creator marketing by connecting influencer with creator content to product sales.
- Thu 17 Dec | Yahoo Finance | $1,000 Invested in Walmart at Its IPO Is Worth This Much Today
  https://finance.yahoo.com/markets/stocks/articles/1-000-invested-walmart-ipo-114001124.html
  > It's rarely regarded as a growth stock. Nevertheless, shares of mega-retailer Walmart (NASDAQ:WMT) have certainly rewarded patient shareholders like one. Walmart's been publicly traded since Oct. After 12 stock splits, its effective IPO price has been pared back from its original $16.50 to only $0.002686, versus its current price near $124.
- Thu 17 Dec | AD HOC NEWS | Walmart stock at EUR 111.47, down 1.14% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-at-eur-111-47-down-1-14-prozent-before-xetra/70681481
  > Walmart operates retail, wholesale and e-commerce businesses through Walmart U.S., Walmart International and Sam's Club. On Xetra, the stock closed at EUR 112.76 on Wednesday, December 16, 2026. Walmart stock before Xetra
## V  (8 leads)
- Thu 17 Dec | Kalkine India | Visa Shares: Volume, Valuation and Momentum Explained
  https://www.kalkine.co.in/article/financial/visa-inc-nyse-v-advances-046-to-usd-41896-reading-the-3427-pe-and-127-relative-volume
  > (NYSE: V) closed 0.46 per cent higher at USD 418.96 on Wednesday, 16 December, with 7.55M shares traded. - Relative trading volume stood at 1.27, compared with a normalised reference level of 1.00; this measures activity against its usual pace. [Figures on the page: unaudited or preliminary; attributable to shareholders. Check which one each figure is.]
- Wed 16 Dec | TIKR.com | Visa Is Up 20% in a Year. Bank of America’s $500 Target Needs Its Premium Multiple to Hold
  https://www.tikr.com/blog/visa-is-up-20-in-a-year-bank-of-americas-500-target-needs-its-premium-multiple-to-hold?ref=tikrblog
  > 10, Bank of America kept its Buy rating on Visa and raised its price target to $500 from $450, about 20% above today’s price. - Visa had a record fiscal 2026, and its payments and cross-border volumes grew faster than Mastercard’s last quarter.
- Wed 16 Dec | TIKR.com | Visa Is Up 20% in a Year. Wells Fargo Sees Another 16%
  https://www.tikr.com/blog/visa-is-up-20-in-a-year-wells-fargo-sees-another-16?ref=tikrblog
  > - Wells Fargo kept its Buy rating on Visa on Dec. 16 and raised its price target to $483, 16% above the stock’s last close. - Visa’s revenue grew 15% in fiscal 2026. - On analysts’ fiscal 2028 EPS estimate, $483 is about 28x earnings, close to where Visa trades today.
## ORCL  (8 leads)
- Thu 17 Dec | The Globe and Mail | Why I'm Still Short Oracle After the Rally
  https://www.theglobeandmail.com/investing/markets/markets-news/Motley Fool/9332345/why-i-m-still-short-oracle-after-the-rally/
  > - Remaining performance obligations fell by $26 billion in the quarter to $638 billion after new U.S. rules forced Oracle to remove certain contracts. - Customer prepayments supplied about 40% of cash from operations over the first six months of the fiscal year, and that boost may not repeat. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Thu 17 Dec | Seeking Alpha | Oracle: From Boring Software Company To Dangerous Neocloud
  https://seekingalpha.com/article/4978673-oracle-from-boring-software-company-to-dangerous-neocloud
  (page: did not load (403))
- Thu 17 Dec | Investing.com | Why is Oracle stock rallying today?
  https://www.investing.com/news/stock-market-news/why-is-oracle-stock-rallying-today-93CH-5093016
  (page: did not load (403))
- Thu 17 Dec | The Motley Fool | Prediction: This Will Be Oracle’s Stock Price at the End of 2027
  https://www.fool.com/investing/2026/12/17/prediction-this-will-be-oracle-s-stock-price-at-the-end-of-2027/
  > By Matt Frankel, CFP® – - Oracle’s cloud infrastructure revenue rose 146% last quarter, and its backlog stands at $638 billion. - Management says the AI build-out is fully funded through fiscal 2030 and expects free cash flow to turn positive in the second half of fiscal 2028.
- Thu 17 Dec | Simply Wall St | Does Earnings Beat Change The Bull Case For Oracle Stock (ORCL)?
  https://simplywall.st/stocks/us/software/nyse-orcl/oracle/news/does-earnings-beat-change-the-bull-case-for-oracle-stock-orc
- Thu 17 Dec | The Motley Fool | This Utility Is Raising Its Dividend 7% in 2027, Nearly Double the Pace of Others. The Reason Is Oracle and Google.
  https://www.fool.com/investing/2026/12/17/this-utility-is-raising-its-dividend-7-in-2027-nearly-double-the-pace-of-others-the-reason-is-oracle-and-google/
- Thu 17 Dec | Trefis | Can Oracle Stock Jump 40%?
  https://www.trefis.com/stock/orcl/articles/635974/can-oracle-stock-jump-40/2026-12-17
- Thu 17 Dec | Barchart.com | Oracle’s Cloud Services Revenue Rose 80% Year-Over-Year in Q2. Now ORCL Stock Investors Need the Company to Turn Its Backlog into Cash.
  https://www.barchart.com/story/news/9327357/oracles-cloud-services-revenue-rose-80-year-over-year-in-q2-now-orcl-stock-investors-need-the-company-to-turn-its-backlog-into-cash
## COST  (8 leads)
- Thu 17 Dec | Yahoo Finance | Costco has a bold strategy to force vendors to lower prices
  https://finance.yahoo.com/economy/policy/articles/costco-bold-strategy-force-vendors-161700344.html
  > Costco members trust its Kirkland Signature brand to an extent that far outpaces rivals' house brands. "Own-brand attachment runs from 79% of Costco shoppers to 18% of Kroger shoppers, with Target at 44% and Walmart at 31%, measured August 2025 to July 2026," according to a Tastewise study of 79,580 Costco food and beverage consumers.
- Thu 17 Dec | BigGo Finance | Cramer's 'Goldilocks' Market: No Room for Costco, Apple, Nvidia or Micron as Investors Demand Fair-Priced Stories
  https://finance.biggo.com/news/c6f3c799-e395-439d-a59b-d44827bdc1e3
  > Cramer's 'Goldilocks' Market: No Room for Costco, Apple, Nvidia or Micron as Investors Demand Fair-Priced Stories Wall Street's stock pickers have adopted a Goldilocks mindset, according to Jim Cramer, and the list of companies that meet the test is shrinking fast.
- Thu 17 Dec | Trefis | Why Costco Stock Beat McDonald’s, 289% To 69%
  https://www.trefis.com/stock/cost/articles/635454/why-costco-stock-beat-mcdonald-s-289-to-69/2026-12-17
  > Why Costco Stock Beat McDonald’s, 289% To 69% Today’s big story: Is Google’s $1.2 Trillion Off-Balance-Sheet Bill Alarming? - Of the seven household names here, four keep clearly more of each sale than in 2019: Netflix, Chipotle, McDonald’s and Kimberly-Clark. All four trailed the S&P 500.
## NFLX  (8 leads)
- Thu 17 Dec | Zacks Investment Research | Will Netflix's Disciplined Capex Plans Keep Lifting the Stock in 2027?
  https://www.zacks.com/stock/news/3047098/will-netflixs-disciplined-capex-plans-keep-lifting-the-stock-in-2027
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | GuruFocus | Netflix (NFLX) Revenue Growth Slows to 11.8% as Shares Fall 55% From Record High
  https://www.gurufocus.com/news/9261698/netflix-nflx-revenue-growth-slows-to-118-as-shares-fall-55-from-record-high
  > On December 17, 2026, Netflix Inc. NFLX drew investor attention after its latest third-quarter revenue growth slowed to 11.8%, down from 17.2% a year earlier. Shares have fallen about 55% from their record level near $133 set in mid-2025, and the stock now trades at $59.70.
- Thu 17 Dec | Yahoo Finance | Netflix Could Be “Next Year’s Disney,” per Josh Brown. Here’s What a Disney-Style Rebound Would Take
  https://finance.yahoo.com/markets/stocks/articles/netflix-could-next-disney-per-135137584.html
  > - Netflix stock is down 36.4% in 2026, and Josh Brown, who just bought more, thinks it could be next year's Disney. - Netflix trades at 16.7x forward earnings, near its five-year low and about level with Disney's 16.6x, while analysts expect its EPS to climb from $2.53 in 2025 to $4.48 in 2028.
## INTC  (8 leads)
- Thu 17 Dec | Invezz | Intel stock surged 6% today: here's why
  https://invezz.com/ie/news/2026/12/17/intel-stock-surged-6percent-today-heres-why/
  (page: did not load (403))
- Thu 17 Dec | 24/7 Wall St. | Intel Climbs 6% on a Nikkei Report of a Toray Chip Packaging Deal, Despite Wells Fargo Cutting Its Price Target to $50
  https://247wallst.com/investing/2026/12/17/intel-climbs-6-on-a-nikkei-report-of-a-toray-chip-packaging-deal-despite-wells-fargo-cutting-its-price-target-to-50/
  > Intel Climbs 6% on a Nikkei Report of a Toray Chip Packaging Deal, Despite Wells Fargo Cutting Its Price Target to $50 A report on a Japanese packaging partnership is lifting Intel (NASDAQ:INTC | INTC Price Prediction) stock despite a fresh Wall Street price target cut.
- Thu 17 Dec | MarketBeat | Intel (NASDAQ:INTC) Price Target Cut to $50.00 by Analysts at Wells Fargo & Company
  https://www.marketbeat.com/instant-alerts/analyst-intel-nasdaq-intc-price-target-cut-to-5000-by-analysts-at-wells-fargo-company-2026-12-17/
  > Intel (NASDAQ:INTC) Price Target Cut to $50.00 by Analysts at Wells Fargo & Company - Wells Fargo cut its Intel price target to $50 from $80 and maintained an “equal weight” rating, implying 12.38% downside from the previous close.
- Thu 17 Dec | 재경일보 | Intel Advances 7.5% in Morning Trading Following Wells Fargo Target Cut
  https://news.jkn.co.kr/editions/english/post/1174625
  > shares advanced sharply on Thursday morning, drawing active investor interest as the semiconductor manufacturer outpaced broader market benchmarks during early trading. Shares of the Santa Clara, California-based company traded at $57.68 as of 10:15 am ET on December 17, 2026, marking a gain of 7.50%, or $4.02, from the prior session's close of $53.65.
- Thu 17 Dec | 재경일보 | Intel Shares Rally on Broad Chip Sector Momentum in New York Trading
  https://news.jkn.co.kr/editions/english/post/1174617
- Thu 17 Dec | TradingKey | Intel Corp Stock (INTC) Moved Up by 7.43% on Dec 17: Key Drivers Unveiled
  https://www.tradingkey.com/news/market-movers/262353104-market-movers-intc-20261217
- Thu 17 Dec | StreetInsider | Intel stock climbs amid trade hopes
  https://www.streetinsider.com/Investing/Intel+stock+climbs+amid+trade+hopes/27488917.html
- Thu 17 Dec | Investing.com | Why is Intel stock surging today?
  https://www.investing.com/news/stock-market-news/why-is-intel-stock-surging-today-93CH-5093019
## LLY  (8 leads)
- Thu 17 Dec | Yahoo Finance Australia | Edison Scientific Announces Collaboration with Lilly to Accelerate Discovery and Development of New Medicines
  https://au.finance.yahoo.com/news/edison-scientific-announces-collaboration-lilly-155000129.html
  > SAN FRANCISCO, December 17, 2026--(BUSINESS WIRE)--Edison Scientific announced a collaboration to develop and deploy scientific agents across Eli Lilly and Company's ("Lilly") drug discovery research.
- Thu 17 Dec | Contract Pharma | PeptiDream Expands Eli Lilly Partnership in $65M Deal
  https://www.contractpharma.com/breaking-news/peptidream-expands-eli-lilly-partnership-in-65m-deal/
  > PeptiDream Inc., a Japan-based biopharmaceutical company focused on peptide-based therapeutics, has expanded its long-standing technology transfer partnership with Eli Lilly and Company.
- Thu 17 Dec | Yahoo Finance | Eli Lilly and Company (LLY) Stock Forecasts
  https://finance.yahoo.com/research/reports/ARGUS_49204_MarketOutlook_1797509587000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
Read 82 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN, EMFD.
