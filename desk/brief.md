# Desk brief, Thursday, December 31, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-30 (16.82); Treasury yields to 2026-12-30 (10-year 5.06%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-16 EFID results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 54.4
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 56 stocks, k 17.0%, median P/E 9.7; cheapest ENGC +120%, AMOC +94%, MASR +88%; dearest BTFH -61%, MOIN -61%, ARAB -75%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 54s (GitHub Actions). 
- **news**: ok in 168s (GitHub Actions). 
- **leads**: ok in 229s (GitHub Actions). 
- **sources**: english.mubasher.info: 46 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 9 needed a retry.

## Since the last desk (2026-12-29, closes as of 2026-12-28)
- EGX sessions to cover: 2026-12-29, 2026-12-30. Flows still missing for: 2026-12-29, 2026-12-30 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 51,034.90 (+0.43%); EGX70 EWI 16,970.00 (+1.04%); USD/EGP 53.55 (-0.60%); Gold 21K 5,550.00 (-0.80%); Brent 84.32 (-3.28%); S&P 500 7,331.44 (-0.84%); Nasdaq 24,729.82 (-0.83%); Bitcoin 51,100.00 (+5.27%)
- Since the last desk's closes (2026-12-28): EGX30 +0.63%; EGX70 EWI +1.51%; USD/EGP -0.75%; Gold 21K -1.42%; Brent -4.42%; S&P 500 -1.34%; Nasdaq -1.82%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): none.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - TMGH: No clear trend: 3.1% above its 50-day average and 4.3% below the 200-day; RSI 55, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX ELEC (Electro Cable Egypt) +17.3%; EGX ODIN (ODIN Investments) +9.9%; EGX NAPR (National Printing) +7.8%; EGX GSSC (General Silos & Storage) +6.4%; EGX HALN (MNT-Halan) +6.4%; EGX LUTS (Lotus For Agricultural Investments And Development) +14.2% on 2026-12-29 (missed: set egx/missed/t=LUTS/why, source, url); EGX AREH (Egyptian Real Estate Group) +7.9% on 2026-12-29 (missed: set egx/missed/t=AREH/why, source, url); EGX KORA (KORRA) +6.1% on 2026-12-29 (missed: set egx/missed/t=KORA/why, source, url); EGX GGRN (Gogreen for Agricultural Investment and Development Company) +5.8% on 2026-12-29 (missed: set egx/missed/t=GGRN/why, source, url); EGX KABO (El Nasr Clothing & Textiles) +5.7% on 2026-12-29 (missed: set egx/missed/t=KABO/why, source, url); US RBRK (Rubrik) +10.2%; US NTSK (Netskope) +8.2%; US S (SentinelOne) +7.7%; US IONQ (IonQ) +5.8%; US SKYD (Skydance) -6.3%; US QXO (QXO) -5.0%; US IONQ (IonQ) +8.4% on 2026-12-29 (missed: set us/missed/t=IONQ/why, source, url); US BEP (Brookfield Renewable Partners) +6.9% on 2026-12-29 (missed: set us/missed/t=BEP/why, source, url); US MRNA (Moderna) +6.9% on 2026-12-29 (missed: set us/missed/t=MRNA/why, source, url); US S (SentinelOne) +5.0% on 2026-12-29 (missed: set us/missed/t=S/why, source, url); US ALAB (Astera Labs) -5.3% on 2026-12-29 (missed: set us/missed/t=ALAB/why, source, url); US SITM (SiTime) -5.2% on 2026-12-29 (missed: set us/missed/t=SITM/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-30 (TradingView's previous closes, read during the next session; Mubasher's list refused), 197 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (202)
US: 2026-12-30, 843 companies
US week and month: US companies worth $10bn or more (842)
EGX30 heatmap: 2026-12-30, 31 members
US heatmap: 2026-12-30, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-30
(then the movers of earlier sessions the desk did not cover: missed)
## ELEC +17.3%  Electro Cable Egypt
- no headlines found
## ODIN +9.9%  ODIN Investments
- no headlines found
## NAPR +7.8%  National Printing
- no headlines found
## GSSC +6.4%  General Silos & Storage
- no headlines found
## HALN +6.4%  MNT-Halan
- Wed 30 Dec | Arageek | From MNT-Halan’s IPO to Breadfast’s $50M: Egypt’s Defining Deals of 2026
  https://www.arageek.com/en/from-mnt-halans-ipo-to-breadfasts-50m-egypts-defining-deals-of-2026
  > - Egyptian companies raised money through equity, debt, securitisation and partnerships in 2026. - MNT-Halan listed on the Egyptian Exchange in October after a multibillion-pound IPO. - Breadfast's $50 million Pre-Series C was the largest equity round on the list.
## LUTS -3.9%  Lotus For Agricultural Investments And Development
- no headlines found
## MICH -2.5%  Misr Chemical Industries Ltd
- no headlines found
## AREH -2.4%  Egyptian Real Estate Group
- no headlines found
## NINH -2.4%  Nozha International Hospital
- no headlines found
## KORA -2.3%  KORRA
- no headlines found
## LUTS +14.2%  Lotus For Agricultural Investments And Development  (missed session 2026-12-29)
- no headlines found
## AREH +7.9%  Egyptian Real Estate Group  (missed session 2026-12-29)
- no headlines found
## KORA +6.1%  KORRA  (missed session 2026-12-29)
- no headlines found
## GGRN +5.8%  Gogreen for Agricultural Investment and Development Company  (missed session 2026-12-29)
- no headlines found
## KABO +5.7%  El Nasr Clothing & Textiles  (missed session 2026-12-29)
- no headlines found

# US 2026-12-30
(then the movers of earlier sessions the desk did not cover: missed)
## RBRK +10.2%  Rubrik
- Thu 31 Dec | Yahoo Finance | Why Are Investors Rushing Into Rubrik (RBRK) Ahead of 2027?
  https://finance.yahoo.com/markets/stocks/articles/why-investors-rushing-rubrik-rbrk-035124856.html
  > (NYSE:RBRK) is one of the 10 Stocks Wall Street Is Betting on Ahead of 2027. Rubrik surged to a fresh all-time high on Wednesday, over optimism for cybersecurity names following a breach involving Anthropic and Google Gemini.
- Thu 31 Dec | Moomoo | Frequent AI security incidents drive Rubrik (RBRK.US) shares to record highs, but high valuation concerns persist.
  https://www.moomoo.com/news/post/1008910231/frequent-ai-security-incidents-drive-rubrik-rbrkus-shares-to-record
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | Investing.com Nigeria | Cisco, Rubrik among market cap stock movers on Wednesday By Investing.com
  https://ng.investing.com/news/stock-market-news/cisco-rubrik-among-market-cap-stock-movers-on-wednesday-93CH-2879400
  (page: did not load (403))
- Thu 31 Dec | BigGo Finance | Rubrik Stock Hits Record High, Outrunning Wall Street's Price Targets
  https://finance.biggo.com/news/fa6b01fd-f530-4ba8-b69d-2111f9806901
  > Rubrik Shares Notch Record High as AI Breaches Fuel Demand, Outstripping Analyst Targets
## NTSK +8.2%  Netskope
- Wed 30 Dec | StockTitan | Netskope Director Salem Gifts 15,000 Class A Shares
  https://www.stocktitan.net/sec-filings/NTSK/form-4-netskope-inc-insider-trading-activity-46644550c2e3.html
  > Netskope Director Salem Gifts 15,000 Class A Shares How this Sentiment score works Rules score the purchases and sales in this filing on a scale of 1 to 5, by which side is larger and by how much.
- Wed 30 Dec | StockTitan | Netskope Director Wolford Reports 9,480-Share Trust Gift
  https://www.stocktitan.net/sec-filings/NTSK/form-4-netskope-inc-insider-trading-activity-06dd5c807f65.html
  > Netskope Director Wolford Reports 9,480-Share Trust Gift How this Sentiment score works Rules score the purchases and sales in this filing on a scale of 1 to 5, by which side is larger and by how much.
- Wed 30 Dec | scanx.trade | Netskope stock rises as Rosenblatt hikes price target to $48 on ARR growth
  https://scanx.trade/stock-market-news/companies/netskope-stock-rises-rosenblatt-hikes-price-target-48-arr-growth/60203381
  > Netskope stock rises as Rosenblatt hikes price target to $48 on ARR growth - Rosenblatt raised Netskope's price target to $48 from $38, maintaining a Buy rating - Net new ARR grew 30% YoY in Q3FY27, driving revised fiscal 2028 estimates
- Wed 30 Dec | TradingKey | Netskope Inc Stock (NTSK) Moved Up by 8.00% on Dec 30: Facts Behind the Movement
  https://www.tradingkey.com/news/market-movers/262365717-market-movers-ntsk-20261230
  > Netskope Inc Stock (NTSK) Moved Up by 8.00% on Dec 30: Facts Behind the Movement Netskope Inc (NTSK) moved up by 8.00%. The Software & IT Services sector is down by 1.01%. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
## S +7.7%  SentinelOne
- Thu 31 Dec | Yahoo Finance | SentinelOne (S) Smashes Record Ahead of 2027
  https://finance.yahoo.com/markets/stocks/articles/sentinelone-smashes-record-ahead-2027-035551782.html
  > (NYSE:S) is one of the 10 Stocks Wall Street Is Betting on Ahead of 2027. SentinelOne rallied for a 4th consecutive day on Wednesday to hit a new four-year high, as investors turned more optimistic about its stock following recent hacking incidents involving two artificial intelligence operators.
- Thu 31 Dec | Yahoo Finance | Bank of America sees $412 billion cybersecurity market as SentinelOne rallies
  https://finance.yahoo.com/technology/ai/articles/bank-america-sees-412-billion-021700128.html
  > SentinelOne is wrapping up an impressive year on Wall Street as investors turn their attention to the growing cybersecurity challenges associated with artificial intelligence. Shares of SentinelOne (S) climbed to a fresh 52-week high of $41.23 on Wednesday, Dec. 30, before closing 7.7% higher at $39.41.
- Wed 30 Dec | Trefis | What Moved SentinelOne Stock On Tuesday?
  https://www.trefis.com/stock/s/articles/640304/what-moved-sentinelone-stock-on-tuesday/2026-12-30
  > What Moved SentinelOne Stock On Tuesday? SentinelOne stock climbed 5% to close at a 52-week high of $36.58 on Tuesday, December 29, far outpacing the S&P 500’s 0.3% dip and a modest 0.6% median gain across software peers.
- Wed 30 Dec | TradingView | SentinelOne Stock Jumps 11.7% to a One-Year High as Its Losses Shrink
  https://www.tradingview.com/news/gurufocus:d9949a5bb094b:0-sentinelone-stock-jumps-11-7-to-a-one-year-high-as-its-losses-shrink/
  > SentinelOne Stock Jumps 11.7% to a One-Year High as Its Losses Shrink SentinelOne S shares climbed 11.70% to $40.86 at 10:52 a.m.
## IONQ +5.8%  IonQ
- Thu 31 Dec | Simply Wall St | IonQ Stock Gains Attention Ahead Of S&P MidCap 400 Inclusion
  https://simplywall.st/stocks/us/semiconductors/nyse-ionq/ionq/news/ionq-stock-gains-attention-ahead-of-sp-midcap-400-inclusion
  > - IonQ filed a US$124.999985 million shelf registration covering 3,450,179 common shares after announcing fresh quantum system demand, new client agreements, and index inclusion. - The new filing gives IonQ extra financial flexibility as it ramps manufacturing, Tempo deployments, and international Centres of Excellence alongside existing capital resources.
- Wed 30 Dec | Yahoo Finance | Rigetti Computing vs. IonQ: Which Is the Better Quantum Computing Stock to Own for the Next 5 Years?
  https://finance.yahoo.com/markets/stocks/articles/rigetti-computing-vs-ionq-better-225702545.html
  > Let me start with the bluntest comparison I can think of. In the third quarter, IonQ (NYSE:IONQ) booked about $1.9 million of revenue per day. Rigetti Computing (NASDAQ:RGTI) collected $1.4 million of top-line sales for the entire quarter.
- Wed 30 Dec | The Motley Fool | Rigetti Computing vs. IonQ: Which Is the Better Quantum Computing Stock to Own for the Next 5 Years?
  https://www.fool.com/investing/2026/12/30/rigetti-computing-vs-ionq-which-is-the-better-quantum-computing-stock-to-own-for-the-next-5-years/
  > By Anders Bylund – - IonQ's SkyWater foundry lets it profit even if a rival's qubit design wins. - Both quantum computing stocks are speculative, but IonQ has more ways to gain value by 2031. In the third quarter, IonQ (IONQ +5.83%) booked about $1.9 million of revenue per day. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Wed 30 Dec | The Motley Fool | Stock Market Today, Dec. 30: IonQ Rises, Defying the Broader Market's Decline
  https://www.fool.com/coverage/stock-market-today/2026/12/30/stock-market-today-dec-30-ionq-rises-defying-the-broader-market-s-decline/
  > IonQ (IONQ +5.83%), a pure-play quantum computing systems and services provider, closed at $33.92, up 5.83%. The stock rose ahead of its Jan. 4 addition to the S&P MidCap 400, and investors are awaiting next quarter's Q4 and full-year update.
## NET +4.9%  Cloudflare
- Thu 31 Dec | Benzinga | Cloudflare, Caris Life Sciences And 3 Stocks To Watch Heading Into Thursday
  https://www.benzinga.com/trading-ideas/long-ideas/26/12/64523541/cloudflare-caris-life-sciences-and-3-stocks-to-watch-heading-into-thursday
- Thu 31 Dec | Benzinga | Cloudflare Shares Rise Overnight - Alphabet (NASDAQ:GOOGL), Alphabet (NASDAQ:GOOG)
  https://www.benzinga.com/markets/equities/26/12/64522530/cloudflare-shares-overnight-rise-insider-sale-cybersecurity-rally
- Thu 31 Dec | TradingView | Cloudflare (NET) Stock Is Trending Overnight: Here's Why
  https://www.tradingview.com/news/benzinga:a21e7bbde094b:0-cloudflare-net-stock-is-trending-overnight-here-s-why/
- Thu 31 Dec | Simply Wall St | AI Infrastructure Deal Could Be A Game Changer For Cloudflare (NET)
  https://simplywall.st/stocks/us/software/nyse-net/cloudflare/news/ai-infrastructure-deal-could-be-a-game-changer-for-cloudflar
## SKYD -6.3%  Skydance
- Thu 31 Dec | FourWeekMBA | Why Did Skydance (SKYD) Stock Fall 6% Today? CNN’s Owner
  https://fourweekmba.com/why-did-skydance-skyd-stock-fall-explained/
  (page: did not load (403))
- Wed 30 Dec | TipRanks | Skydance Stock (NYSE:SKYD) Down Over 6% amid Calls for Merger Documents
  https://www.tipranks.com/news/skydance-stock-nyseskyd-down-over-6-amid-calls-for-merger-documents
  (page: did not load (403))
- Wed 30 Dec | kalkine.ca | Skydance (NYSE:SKYD) Stock Actively Traded Today: Third Quarter 2026 Results and Warner Bros. Discovery Acquisition
  https://kalkine.ca/news/consumer/skydance-nyseskyd-stock-actively-traded-today-third-quarter-2026-results-and-warner-bros-discovery-acquisition
  (page: did not load (403))
- Wed 30 Dec | GuruFocus | Skydance (SKYD) Shares Fall 7% Amid Broad Market Selloff
  https://www.gurufocus.com/news/9275859/skydance-skyd-shares-fall-7-amid-broad-market-selloff
  (page: did not load (403))
## QXO -5.0%  QXO
- Wed 30 Dec | GuruFocus | QXO (QXO): Value Trap or Bargain?
  https://www.gurufocus.com/news/9276064/qxo-qxo-value-trap-or-bargain
  (page: did not load (403))
- Wed 30 Dec | GuruFocus | QXO (QXO) Falls 5.0%, GF Score 69/100
  https://www.gurufocus.com/news/9275977/qxo-qxo-falls-50-gf-score-69100
  (page: did not load (403))
- Wed 30 Dec | Quiver Quantitative | QXO slides as market weakness and balance-sheet concerns weigh on shares
  https://www.quiverquant.com/news/QXO+slides+as+market+weakness+and+balance-sheet+concerns+weigh+on+shares
  > (QXO) is down 5.1% today. Here is some analysis on what might have caused this price movement. This could be because investors are still digesting QXO’s heavy acquisition-related debt load, soft construction end-market conditions, and the company’s recent loss-making quarter while higher Treasury yields pressure rate-sensitive building-products names.
- Wed 30 Dec | kalkine.ca | Third Quarter Results, Net Sales and Adjusted EBITDA: QXO (NYSE:QXO) Stock Sees Heavy Trading Activity
  https://kalkine.ca/news/industrials/third-quarter-results-net-sales-and-adjusted-ebitda-qxo-nyseqxo-stock-sees-heavy-trading-activity
  (page: did not load (403))
## ASTS -4.8%  AST SpaceMobile
- Thu 31 Dec | FourWeekMBA | AST SpaceMobile Stock 2027: Jan 20, Accounting Chief Leaves
  https://fourweekmba.com/ast-spacemobile-stock-2027-dates/
- Wed 30 Dec | MarketBeat | AST SpaceMobile (NASDAQ:ASTS) Shares Down 4.8% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-ast-spacemobile-nasdaq-asts-shares-down-48-should-you-sell-2026-12-30/
- Wed 30 Dec | GuruFocus | AST SpaceMobile (ASTS) Down 4.8%, Now Undervalued?
  https://www.gurufocus.com/news/9275989/ast-spacemobile-asts-down-48-now-undervalued
- Wed 30 Dec | FourWeekMBA | Why Is AST SpaceMobile Stock Down Today? 6.6% to $24.72
  https://fourweekmba.com/why-is-ast-spacemobile-stock-down-today-december-30-2026/
## CRWV -4.7%  CoreWeave
- Thu 31 Dec | FourWeekMBA | CoreWeave Stock 2027: Feb 5, Ban on New Shares Ends
  https://fourweekmba.com/coreweave-stock-2027-dates/
- Thu 31 Dec | TradingView | CRWV Stock Heads For December Win — CoreWeave Credit Spread Sinks Into Year-End After $7.3B Liquidity Push
  https://www.tradingview.com/news/stocktwits:984979eb2094b:0-crwv-stock-heads-for-december-win-coreweave-credit-spread-sinks-into-year-end-after-7-3b-liquidity-push/
- Wed 30 Dec | MarketBeat | CoreWeave (NASDAQ:CRWV) Shares Down 4.7% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-coreweave-nasdaq-crwv-shares-down-47-heres-what-happened-2026-12-30/
- Wed 30 Dec | StreetInsider | CoreWeave shares fall on OpenAI miss and debt concerns
  https://www.streetinsider.com/Investing/CoreWeave+shares+fall+on+OpenAI+miss+and+debt+concerns/27526076.html
## FLUT -4.3%  Flutter Entertainment Plc
- Wed 30 Dec | GuruFocus | Flutter Entertainment (FLUT) Down 4.3%, Now Undervalued?
  https://www.gurufocus.com/news/9275975/flutter-entertainment-flut-down-43-now-undervalued
- Tue 29 Dec | MarketBeat | Flutter Entertainment Sees Unusually Large Options Volume (NYSE:FLUT)
  https://www.marketbeat.com/instant-alerts/options-flutter-entertainment-sees-unusually-large-options-volume-nyse-flut-2026-12-29/
## IONQ +8.4%  IonQ  (missed session 2026-12-29)
- Thu 31 Dec | Simply Wall St | IonQ Stock Gains Attention Ahead Of S&P MidCap 400 Inclusion
  https://simplywall.st/stocks/us/semiconductors/nyse-ionq/ionq/news/ionq-stock-gains-attention-ahead-of-sp-midcap-400-inclusion
  > - IonQ filed a US$124.999985 million shelf registration covering 3,450,179 common shares after announcing fresh quantum system demand, new client agreements, and index inclusion. - The new filing gives IonQ extra financial flexibility as it ramps manufacturing, Tempo deployments, and international Centres of Excellence alongside existing capital resources.
- Wed 30 Dec | Yahoo Finance | Rigetti Computing vs. IonQ: Which Is the Better Quantum Computing Stock to Own for the Next 5 Years?
  https://finance.yahoo.com/markets/stocks/articles/rigetti-computing-vs-ionq-better-225702545.html
  > Let me start with the bluntest comparison I can think of. In the third quarter, IonQ (NYSE:IONQ) booked about $1.9 million of revenue per day. Rigetti Computing (NASDAQ:RGTI) collected $1.4 million of top-line sales for the entire quarter.
- Wed 30 Dec | The Motley Fool | Rigetti Computing vs. IonQ: Which Is the Better Quantum Computing Stock to Own for the Next 5 Years?
  https://www.fool.com/investing/2026/12/30/rigetti-computing-vs-ionq-which-is-the-better-quantum-computing-stock-to-own-for-the-next-5-years/
  > By Anders Bylund – - IonQ's SkyWater foundry lets it profit even if a rival's qubit design wins. - Both quantum computing stocks are speculative, but IonQ has more ways to gain value by 2031. In the third quarter, IonQ (IONQ +5.83%) booked about $1.9 million of revenue per day. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Wed 30 Dec | The Motley Fool | Stock Market Today, Dec. 30: IonQ Rises, Defying the Broader Market's Decline
  https://www.fool.com/coverage/stock-market-today/2026/12/30/stock-market-today-dec-30-ionq-rises-defying-the-broader-market-s-decline/
  > IonQ (IONQ +5.83%), a pure-play quantum computing systems and services provider, closed at $33.92, up 5.83%. The stock rose ahead of its Jan. 4 addition to the S&P MidCap 400, and investors are awaiting next quarter's Q4 and full-year update.
## BEP +6.9%  Brookfield Renewable Partners  (missed session 2026-12-29)
- Wed 30 Dec | Yahoo! Finance Canada | Brookfield Renewable Partners Inc. (BEP.TO) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/BEP.TO/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 30 Dec | Yahoo! Finance Canada | Brookfield Renewable Partners Inc. (BEPF-PA) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/BEPF-PA/
  > Skip to navigation   Skip to main content   Skip to right column                               NYSE - Delayed Quote • USD       Brookfield Renewable Partners Inc.
- Tue 29 Dec | GuruFocus | Brookfield Renewable Partners (BEP) Jumps 6.9%, GF Score 82/100
  https://www.gurufocus.com/news/9274623/brookfield-renewable-partners-bep-jumps-69-gf-score-82100
  (page: did not load (403))
- Tue 29 Dec | Yahoo Finance | BEPF-PA Interactive Stock Chart | Brookfield Renewable Partners L Stock
  https://finance.yahoo.com/chart/BEPF-PA
  (page: did not load (404))
## MRNA +6.9%  Moderna  (missed session 2026-12-29)
- Thu 31 Dec | The Motley Fool | Boom or Bubble? Moderna Stock Has Soared 747% in 2026. Here's What Its Valuation Says Now.
  https://www.fool.com/investing/2026/12/31/boom-or-bubble-moderna-stock-has-soared-747-in-2026-here-s-what-its-valuation-says-now/
  > By Alex Carchidi – - Valuations price in the growth that a company is expected to experience. - Moderna's valuation is pricing in a lot of growth from its personalized cancer vaccine program. - If that happens, it'll dent Moderna's stock price, punishing those who buy it now.
- Wed 30 Dec | Yahoo Finance | Moderna Stock (MRNA): Here’s Why BofA and UBS Remain Cautious
  https://finance.yahoo.com/healthcare/articles/moderna-stock-mrna-why-bofa-201914240.html
  > Banking giants Bank of America (BAC) and UBS (UBS) have continued to stay on the sidelines on U.S. biotech and pharma company Moderna (MRNA) in their latest research notes. BofA analyst Alec Stranahan notes that Moderna's recent legal victory helps the company.
- Wed 30 Dec | Kalkine | Where Does Arbutus Biopharma (NASDAQ:ABUS) Stand Now That Moderna's Court Victory Has Knocked 18% Off the Shares?
  https://kalkine.com.au/news/healthcare/where-does-arbutus-biopharma-nasdaqabus-stand-now-that-modernas-court-victory-has-knocked-18-off-the-shares
  (page: did not load (403))
- Wed 30 Dec | BigGo Finance | Moderna Surges 751% This Year to Top S&P 500 as Melanoma mRNA Therapy Wins FDA Priority Review
  https://finance.biggo.com/news/cd8d3ad8-dec2-4645-911a-be2ac7212612
  > Moderna Surges 751% This Year to Top S&P 500 as Melanoma mRNA Therapy Wins FDA Priority Review
## S +5.0%  SentinelOne  (missed session 2026-12-29)
- Thu 31 Dec | Yahoo Finance | SentinelOne (S) Smashes Record Ahead of 2027
  https://finance.yahoo.com/markets/stocks/articles/sentinelone-smashes-record-ahead-2027-035551782.html
  > (NYSE:S) is one of the 10 Stocks Wall Street Is Betting on Ahead of 2027. SentinelOne rallied for a 4th consecutive day on Wednesday to hit a new four-year high, as investors turned more optimistic about its stock following recent hacking incidents involving two artificial intelligence operators.
- Thu 31 Dec | Yahoo Finance | Bank of America sees $412 billion cybersecurity market as SentinelOne rallies
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2027-01-06 JPM dividend

## Views
- due 2026-12-31: Brent stays below $100 through December 31 (open)
- due 2026-12-31: The Nasdaq trails the Dow through December 31 (open)
- due 2026-12-31: Palm Hills eases to EGP 10.20–10.80 by end of December (open)
    Views: nothing to change.

## Fair value
- Changed since the last run: SCEM +36% -> +35% (low -> medium); ADIB +32% -> +32% (high -> medium); FWRY -3% -> +12% (low -> low); TALM new at -42%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.0, +120%), AMOC (P/E 4.2, +94%), MASR (P/E 4.6, +88%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN, AMOC.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, SCEM, ARCC, PRDC, MTIE, ZMID, MHOT, AMIA, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-31. Open each story before using it.
## COMI  (8 leads)
- Thu 31 Dec | بوابة بلوم | أورنج تتيح خدمة التجوال مجانا لتطبيقات الأهلي ومصر وCIB
  https://bloom-gate.com/بنوك-وتمويل/أورنج-تتيح-خدمة-التجوال-مجانا-لتطبيقا/
  > أورنج تتيح خدمة التجوال مجانا لتطبيقات الأهلي ومصر وCIB أعلنت أورنج مصر تعاونها مع البنك الأهلي المصري وبنك مصر والبنك التجاري الدولي (CIB)، لإتاحة استخدام التطبيقات المصرفية التابعة للبنوك الثلاثة لعملائها المتواجدين خارج البلاد، دون تحمل رسوم إضافية مقابل استهلاك الإنترنت عبر خدمة التجوال الدولي، وذلك خلال فترة الأعياد وعطلات بداية العام الجديد.
- Thu 31 Dec | اخبارك نت | البنك التجاري الدولي يتيح خدماته المصرفية الرقمية للمصريين بالخارج عبر شبكات المحمول الأربع مجاناً | أموال الغد
  https://www.akhbarak.net/news/details/49639510/4/البنك-التجاري-الدولي-يتيح-خدماته-المصرفية-الرقمية-للمصريين-بالخارج-عبر-شبكات-المحمول-الأربع-مجانا-أموال-الغد
  > اتاح البنك التجاري الدولي – مصر (CIB) لعملائه استخدام خدماته المصرفية الرقمية أثناء وجودهم بالخارج، بالتعاون مع شركات الاتصالات الأربع العاملة في مصر، دون تحميل العملاء أي رسوم إضافية مقابل الاستخدام.
- Thu 31 Dec | almotawwer.com | «اتصالات مصر» تتيح تطبيقات البنك التجاري الدولي والأهلي المصري وبنك مصر مجانًا بالخارج خلال عطلة رأس السنة
  https://almotawwer.com/slider/339515/
  > «اتصالات مصر» تتيح تطبيقات البنك التجاري الدولي والأهلي المصري وبنك مصر مجانًا بالخارج خلال عطلة رأس السنة
## TMGH  (4 leads)
- Wed 30 Dec | ايكونومي بلس | "مودرن جاس" تبدأ تنفيذ شبكات الغاز بمشروع "طلعت مصطفى" في السعودية
  https://economyplusme.com/ar/news/35194
  > "مودرن جاس" تبدأ تنفيذ شبكات الغاز بمشروع "طلعت مصطفى" في السعودية شرعت الشركة الحديثة للغاز الطبيعي "مودرن جاس" في تنفيذ مشروع توصيل الغاز الطبيعي إلى مدينة "بنان" في مدينة الرياض بالمملكة العربية السعودية، وذلك بالتعاون مع مجموعة طلعت مصطفى.
- Wed 30 Dec | جريدة المال | طلعت مصطفى للتجزئة
  https://almalnews.com/tag/طلعت-مصطفى-للتجزئة/1/
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 29 Dec | مجلة البوصلة الاقتصادية | صعود العقود المستقبلية لـ EGX30 والبنك التجاري الدولي.. وانخفاض "طلعت مصطفى" ببورصة المشتقات اليوم
  https://alboslanews.com/أسواق-مال/صعود-العقود-المستقبلية-لـ-egx30-والبنك-التجاري-الدولي-وانخفاض-طلعت-مصطفى-ببورصة-المشتقات-اليوم-433178
  > صعود العقود المستقبلية لـ EGX30 والبنك التجاري الدولي.. وانخفاض "طلعت مصطفى" ببورصة المشتقات اليوم الثلاثاء 29 ديسمبر 2026 -03:16 أظهرت بيانات البورصة المصرية الخاصة بسوق المشتقات المالية اليوم الثلاثاء 29 ديسمبر 2026، ارتفاع العقود الآجلة لمؤشر EGX30.
## ETEL  (8 leads)
- Thu 31 Dec | جريدة البورصة | "المصرية للاتصالات" تتيح استخدام تطبيق بنك مصر من الخارج دون رسومٍ
  https://alborsaanews.com/2026/12/31/2017244
  > أعلنت الشركة المصرية إتاحة استخدام تطبيق BM Online التابع لبنك مصر لعملائها، والاستفادة من خدماته المصرفية الرقمية أثناء وجودهم خارج مصر، دون تحمل رسومٍ مقابل استهلاك بيانات الإنترنت الخاصة بالتطبيق، وذلك اعتبارًا من الخميس 31 ديسمبر 2026 ولمدةٍ محدودةٍ.
- Thu 31 Dec | اخبارك نت | المصرية للاتصالات تتيح استخدام تطبيق BM Online دون رسوم أثناء السفر بالخارج | أموال الغد
  https://akhbarak.net/news/details/49639260/4/المصرية-للاتصالات-تتيح-استخدام-تطبيق-bm-online-دون-رسوم-أثناء-السفر-بالخارج-أموال-الغد
  (same wording as the جريدة البورصة story above: one source, not two)
- Wed 30 Dec | بالبلدي | بالتعاون مع بنك مصر.. المصرية للاتصالات تتيح لعملاء WE استخدام تطبيق BM Online
  https://belbalady.net/7746307
  (same wording as the جريدة البورصة story above: one source, not two)
- Wed 30 Dec | أموال الغد | المصرية للاتصالات وCIB يتيحان الدخول إلى تطبيق الموبايل البنكي مجانًا أثناء السفر
  https://amwalalghad.com/2026/12/31/المصرية-للاتصالات-وcib-يتيحان-الدخول-إلى/
  > في خطوة تستهدف تسهيل حصول العملاء على الخدمات المصرفية الرقمية خلال سفرهم خارج مصر، أتاحت الشركة المصرية للاتصالات WE، بالتعاون مع البنك التجاري الدولي CIB، استخدام تطبيق الموبايل البنكي CIB دون رسوم استهلاك بيانات الإنترنت لعملاء WE من الأفراد، وذلك اعتبارًا من الخميس 31 ديسمبر 2026، ولمدة محدودة.
- Wed 30 Dec | https://www.youlyou.com/ | بنك مصر وWE يتيحان خدمات BM Online مجانًا أثناء السفر خارج البلاد
  https://www.youlyou.com/134495
- Wed 30 Dec | مقالات نيوز - | المصرية للاتصالات وCIB يتيحان استخدام تطبيق الموبايل البنكي مجانًا لعملاء WE بالخارج
  https://ar.mqalat.nl/149652/
- Wed 30 Dec | فيتو | WE وCIB يتيحان لعملائهما الدخول على تطبيق الموبايل البنكي مجانًا أثناء السفر بالخارج
  https://www.vetogate.com/5802337
- Wed 30 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات» و«بنك مصر» يتيحان استخدام تطبيق «BM Online» دون رسوم إنترنت بالخارج
  https://www.fintechgate.net/261464
## SWDY  (4 leads)
- Tue 29 Dec | جريدة المال | الكهرباء تفاوض السويدي والنصر وXD Egmac لتوريد 62 محولًا جديدًا
  https://almalnews.com/2157093/الكهرباء-تفاوض-السويدي-والنصر-وXD-Egmac-لتوريد/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | المصري اليوم | «قناة السويس» و«السويدي إليكتريك» توقعان مذكرة تفاهم لتطوير منظومة التدريب الفني والتأهيل المهني
  https://www.almasryalyoum.com/news/details/4450583
  > «قناة السويس» و«السويدي إليكتريك» توقعان مذكرة تفاهم لتطوير منظومة التدريب الفني والتأهيل المهني
- Mon 28 Dec | بوابة أخبار اليوم الإلكترونية | شراكة بين قناة السويس والسويدي إليكتريك لتأهيل كوادر الصناعات البحرية
  https://akhbarelyom.com/news/newdetails/4929791/1/شراكة-بين-قناة-السويس-والسويدي-إليكتريك-
  > وقّعت هيئة قناة السويس ومؤسسة السويدي إليكتريك مذكرة تفاهم للتعاون في تطوير منظومة التدريب الفني والتأهيل المهني، وإعداد كوادر بشرية مؤهلة لمواكبة التطور التكنولوجي واحتياجات سوق العمل، بما يدعم خطط الهيئة لتحديث مراكز التدريب المهني وتعزيز قدراتها في مجالات الصناعة البحرية والخدمات اللوجستية.
## ORAS  (1 leads)
- Wed 30 Dec | آراب فاينانس | أوراسكوم كونستراكشون تعلن أخر حق لمشتري السهم في التوزيع النقدي
  https://www.arabfinance.com/en/news/16908
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (2 leads)
- Tue 29 Dec | أسواق للمعلومات | دفع فاتورة المياه بالموبايل.. خطوات السداد إلكترونيًا عبر فوري
  https://www.aswaqinformation.com/262045
  > دفع فاتورة المياه بالموبايل.. خطوات السداد إلكترونيًا عبر فوري وتشمل وسائل السداد المتاحة لفاتورة المياه، التطبيقات الإلكترونية المعتمدة، ومحافظ شركات الاتصالات، وخدمات فوري، ما يتيح للمشتركين خيارات متعددة لسداد الفواتير الشهرية بسهولة. 1- فتح تطبيق المحفظة الإلكترونية على الهاتف المحمول. 2- اختيار خدمات دفع الفواتير أو المرافق العامة.
- Mon 28 Dec | بوابة التكنولوجيا المالية | «فوري» تتعاون مع «يونيون إير» لتقديم حلول التحصيل النقدي وقبول المدفوعات والاستثمار
  https://www.fintechgate.net/261316
  > الشراكة تستهدف تحسين إدارة السيولة «فوري» تتعاون مع «يونيون إير» لتقديم حلول التحصيل النقدي وقبول المدفوعات والاستثمار أعلنت شركة «فوري» عن توقيع اتفاقية شراكة مع مجموعة «يونيون إير»، إحدى المجموعات الرائدة في صناعة الأجهزة المنزلية، لدعم عملياتها المالية من خلال تقديم مجموعة من الحلول المالية والرقمية المتكاملة، تشمل خدمات التحصيل النقدي وقبول المدفوعات وحلول الاستثمار.
## ABUK  (2 leads)
- Wed 30 Dec | AD HOC NEWS | Abu Qir Fertilizers stock: 2027 budget approved on December 23
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-2027-budget-approved-on-december-23/70710293
  > Abu Qir Fertilizers approved its planned budget for the 2027 financial year at a board meeting held on December 23, 2026.
- Mon 28 Dec | كورة بلس | أحمد مجدي كهربا يتقدم بالهدف الأول للمقاولون العرب في شباك أبوقير للأسمدة
  https://koraplus.com/video/142250/أحمد-مجدي-كهربا-يتقدم-بالهدف-الأول-للمقاولون-العرب-في-شباك
  (page: only 53 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## HRHO  (7 leads)
- Thu 31 Dec | جريدة المال | إي إف جي هيرميس: نمو مبيعات سوق الدواء يتباطأ إلى %3 بنهاية 2026
  https://almalnews.com/2157543/إي-إف-جي-هيرميس-نمو-مبيعات-سوق/
  (page: only 67 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 30 Dec | Forbes Middle East | وريث هيرميس ينهي نزاع أسهم بقيمة 10 مليارات دولار مع LVMH
  https://www.forbesmiddleeast.com/ar/industry/business/lvmh-hermes-heir-nicolas-puech-reach-settlement-on-lost-hermes-shares-1
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 30 Dec | CNN الاقتصادية | «إل في إم إتش» ووريث «هيرميس» يتوصلان إلى تسوية بشأن أسهم
  https://cnnbusinessarabic.com/finance-markets/1155241/إل-في-إم-إتش-ووريث-هيرميس-يتوصلان-إلى-تسوية-بشأن-أسهم
  (page: only 64 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## CLHO  (1 leads)
- Tue 29 Dec | آراب فاينانس | مستشفي كليوباترا تسجل 270.7 مليون جنيه أرباحا بنهاية يونيو 2026
  https://www.arabfinance.com/ar/news/newdetails/مستشفي-كليوباترا-تسجل-270و7-مليون-جنيه-أرباحا-بنهاية-يونيو-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (1 leads)
- Wed 30 Dec | مقالات نيوز - | تحرير 34 محضرا خلال حملات رقابية بدار السلام وجهينة
  https://ar.mqalat.nl/146598/
  (page: did not load (403))
## ALCN  (8 leads)
- Wed 30 Dec | جريدة البشاير | الإسكندرية لتداول الحاويات تستهدف استثمارات 2.49 مليار جنيه في 2027
  https://elbashayer.com/الإسكندرية-لتداول-الحاويات-تستهدف-اس/
  > اعتمد مجلس إدارة شركة الإسكندرية لتداول الحاويات والبضائع خطة استثمارات بقيمة 2.49 مليار جنيه خلال 2027 لرفع كفاءة القطاعات التشغيلية والهندسية، مع استهداف تداول 1.12 مليون حاوية وصافي ربح 7.82 مليار جنيه، وإيرادات نشاط 9.65 مليار جنيه، بحسب إفصاح الشركة للبورصة المصرية عن موازنة العام المقبل. الإسكندرية لتداول الحاويات: أرقام خطة 2027
- Wed 30 Dec | AD HOC NEWS | Alexandria Container stock targets EGP 7.821 billion profit
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/alexandria-container-stock-targets-egp-7-821-billion-profit/70710289
  > Alexandria Container and Cargo Handling approved its 2027 budget on December 27, 2026, setting targets for container throughput, operating revenue and net profit. The resolution was filed with the Egyptian Exchange. The company is targeting throughput of 1,120,220 TEUs in 2027, including 1,068,198 TEUs of foreign-trade containers and 52,022 TEUs of transshipment containers.
- Tue 29 Dec | آراب فاينانس | الإسكندرية لتداول الحاويات تقرر زيادة رأس المال
  https://www.arabfinance.com/ar/news/9130
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MFPC  (2 leads)
- Wed 30 Dec | أموال الغد | النعيم: عدالة تقييم المساهمين واختلاف تسعير الغاز يحسمان شروط اندماج «أبوقير» و«موبكو»
  https://amwalalghad.com/2026/12/30/النعيم-عدالة-تقييم-المساهمين-واختلاف/
  > رأت نوران أحمد، محلل قطاعي السلع الاستهلاكية والأسمدة بشركة النعيم، أن مقترح الحكومة دمج شركتي أبوقير للأسمدة (ABUK) ومصر لإنتاج الأسمدة – موبكو (MFPC) قد يفضي إلى إنشاء منصة متكاملة أكبر حجمًا، تجمع أكبر شركتين مدرجتين لإنتاج الأسمدة النيتروجينية في مصر، وتتمتع بطاقة إنتاجية مرتفعة وقدرات تصديرية أوسع وأهمية استراتيجية للقطاعين الصناعي والتصديري. [Figures on the page: consolidated; nine months. Check which one each figure is.]
- Wed 30 Dec | بترونيوز | موبكو تفتتح معملًا رقميًا بمدرسة النور للمكفوفين بدمياط
  https://petro-news.com/185507
  > افتتحت شركة «موبكو» المعمل الرقمي بمدرسة النور للمكفوفين بمحافظة دمياط، بهدف تعزيز دمج التكنولوجيا الحديثة في العملية التعليمية، وتوفير فرص تعليمية أكثر تطورًا للطلاب من ذوي الإعاقة البصرية.
## EAST  (4 leads)
- Thu 31 Dec | بوابة الزهراء الإخبارية | الزمالك يواجه فريق الشرقية للدخان في كأس مصر سعياً لخطف بطاقة ربع النهائي
  https://www.zahraa.mr/114724/الزمالك-يواجه-فريق-الشرقية-للدخان-في-ك/
  (page read: it never names the company, so probably not about it: skip)
- Wed 30 Dec | بوابة الزهراء الإخبارية | الزمالك يقيم معسكراً مغلقاً في الإسماعيلية تأهباً لمواجهة فريق الشرقية للدخان بكأس مصر
  https://www.zahraa.mr/113901/الزمالك-يقيم-معسكراً-مغلقاً-في-الإسما/
  (page read: it never names the company, so probably not about it: skip)
- Tue 29 Dec | AfricaSoccer.com | Zamalek’s Chico Banza ruled out of Eastern Company Enppi clash with injury
  https://africasoccer.com/zamaleks-chico-banza-ruled-out-of-eastern-company-enppi-clash-with-injury/
  > Chico Banza will miss Zamalek’s Egyptian Cup last-16 tie against Eastern Company Enppi because of an injury. Zamalek are due to face Eastern Company Enppi on Thursday 31 December at the Suez Canal Authority Stadium. The player has made 20 appearances since the start of the current season, scoring six goals and providing three assists.
## BQDC  (8 leads)
- Thu 31 Dec | مبتدا | اليورو في آخر أيام 2026.. بنك القاهرة يتصدر أسعار الشراء والبنوك تتنافس على البيع الخميس
  https://www.mobtada.com/economy/1683638/اليورو-في-آخر-أيام-2026-بنك-القاهرة-يتصدر-أسعار-الشراء-والبنوك-تتنافس-على-البيع-الخميس
  (page: did not load (403))
- Thu 31 Dec | مباشر بنوك مصر | بنك القاهرة يرفع الفائدة على حساب "ثروة" لحد أقصى 18.5%
  https://egyptbanks.info/13709/article/بنك-القاهرة-يرفع-الفائدة-على-حساب-ثروة-لحد-أقصى-18-5-
  > رفع بنك القاهرة، الفائدة على حساب التوفير "ثروة" ليكون الحد الأقصى للعائد السنوي 18.5% بدلًا من 16.75% يصرف شهريًا بحسب الرصيد. ويفتح البنك الحساب للأفراد فقط، وبالجنيه المصري، بحد أدنى لفتح الحساب 50 ألف جنيه وحد أدنى لاحتساب العائد 100 ألف جنيه، وبدورية صرف شهرية، فيما أضاف البنك شرائح جديد للعائد.
- Wed 30 Dec | بوابة التكنولوجيا المالية | «بنك القاهرة» يتيح استخدام تطبيقه البنكي بالخارج مجانًا عبر شركات المحمول الأربع
  https://fintechgate.net/261460
  > الخدمة تتيح إجراء المعاملات المصرفية دون استهلاك باقة البيانات أو رسوم تجوال إضافية لفترة محدودة «بنك القاهرة» يتيح استخدام تطبيقه البنكي بالخارج مجانًا عبر شركات المحمول الأربع
## AMOC  (8 leads)
- Wed 30 Dec | المصري اليوم | «أموك» تستهدف 2.554 مليار جنيه أرباحًا خلال 2027
  https://www.almasryalyoum.com/news/details/4453267
  > «أموك» تستهدف 2.554 مليار جنيه أرباحًا خلال 2027 وافق مجلس إدارة شركة الإسكندرية للزيوت المعدنية «أموك»، على الموازنة التخطيطية الجارية المقترحة للعام المالى 2027، والتى تستهدف تحقيق صافى ربح بعد الضريبة بقيمة 2.554 مليار جنيه، بزيادة نسبتها 22٪ مقارنةً بمستهدف العام المالى 2026 البالغ 2.099 مليار جنيه، وذلك بعد عرضها على لجنة المراجعة والحوكمة.
- Wed 30 Dec | Howl.Link | بأرباح مستهدفة 2.55 مليار جنيه.. "أموك" تكشف عن خطتها المالية لعام 2027 - إيجي إن
  https://t.co/2A9VVfguXn
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 30 Dec | جريدة الاستثمار العربى | «أموك» تستهدف نمو أرباحها 22% إلى 2.55 مليار جنيه خلال 2027
  https://estsmararabe.com/أموك-تستهدف-نمو-أرباحها-22-إلى-2-55-مليار-ج/
  > وافق مجلس إدارة شركة الإسكندرية للزيوت المعدنية «أموك» على الموازنة التخطيطية المقترحة للعام المالي 2027، مستهدفة تحقيق صافي ربح بعد الضريبة بقيمة 2.554 مليار جنيه، مقابل 2.099 مليار جنيه مستهدفًا خلال العام المالي 2026، بمعدل نمو 22%. وأوضحت الشركة أن الموازنة عُرضت على لجنة المراجعة والحوكمة قبل اعتمادها من المجلس.
## SKPC  (2 leads)
- Mon 28 Dec | اخبارك نت | «سيدي كرير للبتروكيماويات» تصرف 50 قرشًا للسهم كوبونًا نقديًا اعتبارًا من 31 ديسمبر | أموال الغد
  http://akhbarak.net/news/details/49633740/4/سيدي-كرير-للبتروكيماويات-تصرف-50-قرش-ا-للسهم-كوبون-ا-نقدي-ا-اعتبار-ا-من-31-ديسمبر-أموال-الغد
  > حددت شركة «سيدي كرير للبتروكيماويات – سيدبك» يوم 31 ديسمبر 2026 موعدًا لبدء صرف الكوبون النقدي رقم 22 للمساهمين، بقيمة صافية تبلغ 50 قرشًا للسهم، عن السنة المالية المنتهية في 31 ديسمبر 2025.
- Mon 28 Dec | Pioneers Misr | «سيدي كرير للبتروكيماويات» تحدد 31 ديسمبر لصرف كوبون نقدي بواقع 50 قرشاً للسهم
  https://pioneersmisr.com/126601/
  > حددت شركة «سيدي كرير للبتروكيماويات – سيدبك» يوم الخميس الموافق 31 ديسمبر 2026 موعداً لبدء صرف الكوبون النقدي رقم 22 للمساهمين، بقيمة صافية تبلغ 50 قرشاً للسهم الواحد، وذلك عن السنة المالية المنتهية في 31 ديسمبر 2025.
## EFID  (7 leads)
- Wed 30 Dec | آراب فاينانس | إيديتا تقرر إضافة نشاط جديد وتخفيض رأس المال
  https://www.arabfinance.com/ar/news/8256
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 30 Dec | آراب فاينانس | إيديتا تفصح عن نيتها نحو زيادة أسعار منتجاتها بعد ارتفاع سعر الوقود
  https://www.arabfinance.com/ar/news/newdetails/إيديتا-تفصح-عن-نيتها-نحو-زيادة-أسعار-منتجاتها
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | الجريدة العقارية | إيديتا تعدم 11 مليون سهم وتخفض رأس مالها لـ416.7 مليون جنيه.. تفاصيل
  https://www.aleqaria.com.eg/post/details/363731/إيديتا-65302
  > عبر إعدام 11.006 مليون سهم خزينة بقيمة اسمية 20 قرشًا للسهم، وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية، على تخفيض رأس المال المصدر والمدفوع من 418.9 مليون جنيه إلى 416.7 مليون جنيه. إيديتا تعدم 11 مليون سهم
## AAPL  (8 leads)
- Thu 31 Dec | Benzinga | Dan Ives Top Stock Picks for 2027: Microsoft, Amazon and Apple Lead His AI Bets, Palantir and CrowdStrike
  https://www.benzinga.com/markets/equities/26/12/64523257/dan-ives-top-stock-picks-for-2027-microsoft-amazon-and-apple-lead-his-ai-bets-palantir-and-crowdstrike-also-make-the-list
  (page: did not load (403))
- Thu 31 Dec | Investing.com South Africa | Apple general counsel sells $853,715 in company stock By Investing.com
  https://za.investing.com/news/stock-market-news/apple-general-counsel-sells-853715-in-company-stock-93CH-4647406
  (page: did not load (403))
- Wed 30 Dec | GuruFocus | Apple (AAPL) Stock Slips Near 50-Day Average at $340
  https://www.gurufocus.com/news/9275825/apple-aapl-stock-slips-near-50day-average-at-340
  (page: did not load (403))
## MSFT  (8 leads)
- Thu 31 Dec | Seeking Alpha | Microsoft Is A Fortress Worth Owning (NASDAQ:MSFT)
  https://seekingalpha.com/article/4981243-microsoft-fortress-worth-owning
  (page: did not load (403))
- Thu 31 Dec | Benzinga | Dan Ives Top Stock Picks for 2027: Microsoft, Amazon and Apple Lead His AI Bets, Palantir and CrowdStrike
  https://www.benzinga.com/markets/equities/26/12/64523257/dan-ives-top-stock-picks-for-2027-microsoft-amazon-and-apple-lead-his-ai-bets-palantir-and-crowdstrike-also-make-the-list
  (page: did not load (403))
- Thu 31 Dec | FourWeekMBA | Commerzbank Ranks Microsoft 1st of 342; Chevron Cut 45%
  https://fourweekmba.com/commerzbank-ranks-microsoft-1st-342-explained/
  (page: did not load (403))
## NVDA  (8 leads)
- Thu 31 Dec | Invezz | Nvidia stock faces an uncomfortable reality buried in the Fed minutes
  https://invezz.com/news/2026/12/31/nvidia-stock-faces-an-uncomfortable-reality-buried-in-the-fed-minutes/
  > - Nvidia stock fell nearly 2.5% as Fed minutes signalled more rate hikes. - The Fed identifies data centre spending as a source of price pressures. - Five tech giants could spend $1.2 trillion on capital projects in 2027.
- Thu 31 Dec | Stocktwits | Nvidia's Business Strength, Trump Support And Mounting Probes — Wall Street's 2027 Price Targets Show A 167% Chasm
  https://stocktwits.com/news-articles/markets/equity/nvidia-s-business-strength-trump-support-and-mounting-probes-wall-street-s-2027-price-targets-show-a-167-chasm/cN3bGEgRaXu
  > (NVDA) is turning the page on a brutal 2026, but a host of risks still loom, leaving Wall Street analysts scrambling to find consensus. Although business growth is expected to remain strong, several probes into CEO Jensen Huang’s illicit affairs are ongoing, and new U.S.
- Thu 31 Dec | Yahoo Finance | Nvidia Stock Is Down About 25% This Year, but Vanguard's Tech ETF Is Up About 15%. Here's My Pick.
  https://finance.yahoo.com/markets/stocks/articles/nvidia-stock-down-25-vanguards-062301550.html
  > The Vanguard Information Technology ETF (NYSEMKT:VGT) started the year with nearly 17.5% of its assets invested in Nvidia (NASDAQ:NVDA) stock, making the leading artificial intelligence (AI) chipmaker the largest holding in the exchange-traded fund (ETF).
- Thu 31 Dec | Nasdaq | Is Nvidia the Best "Magnificent Seven" Stock to Buy Heading Into 2027?
  https://www.nasdaq.com/articles/nvidia-best-magnificent-seven-stock-buy-heading-2027
  (page: did not load (TimeoutError))
- Thu 31 Dec | TheStreet | Michael Burry sends a strong signal to Nvidia stock investors
  https://www.thestreet.com/investing/stocks/michael-burry-nvidia-stock-investors-message
- Thu 31 Dec | Gotrade | Nvidia Stock (NVDA) Falls 2.5% as Chip Stocks Retreat (Dec 30)
  https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-31-2026/
- Thu 31 Dec | The Globe and Mail | SpaceX or Nvidia? Here's Which Stock Analysts Expect to Perform Better in 2027.
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA/pressreleases/9487585/spacex-or-nvidia-heres-which-stock-analysts-expect-to-perform-better-in-2027/
- Thu 31 Dec | CryptoRank | Nvidia Stock Forecast: What Would Happen If AI Data Center Spending Fell 20%?
  https://cryptorank.io/news/feed/1f596-nvidia-stock-forecast-what-would-happen-if-ai-data-center-spending-fell-20
## AMZN  (8 leads)
- Thu 31 Dec | TradingView | How often is Amazon stock in a clear trend for NASDAQ:AMZN by chanceuponatrade
  https://www.tradingview.com/chart/AMZN/iiqFpbOB-How-often-is-Amazon-stock-in-a-clear-trend/
  > Charts in books always seem to be trending. Real ones spend a lot of time doing nothing clear. This tool turns green when three checks all point up: price against a rising 50-day average, position in the 40-day range, and directional strength. Amazon in 2026, up to 24 December, 247 trading days:
- Thu 31 Dec | Benzinga | Dan Ives Top Stock Picks for 2027: Microsoft, Amazon and Apple Lead His AI Bets, Palantir and CrowdStrike
  https://www.benzinga.com/markets/equities/26/12/64523257/dan-ives-top-stock-picks-for-2027-microsoft-amazon-and-apple-lead-his-ai-bets-palantir-and-crowdstrike-also-make-the-list
  (page: did not load (403))
- Thu 31 Dec | Seeking Alpha | Amazon: What I Got Wrong About AI Capex (Rating Upgrade)
  https://seekingalpha.com/article/4981209-amazon-what-i-got-wrong-about-ai-capex-rating-upgrade
  > - I upgrade Amazon to Buy, raising fair value to $280 and targeting $315 by year-end 2027, or 15% upside. - AWS growth above 40% in 2027 and 2028, rising profits despite depreciation, and contract visibility support higher returns on data center investment.
## GOOGL  (8 leads)
- Thu 31 Dec | Benzinga | Cloudflare Shares Rise Overnight - Alphabet (NASDAQ:GOOGL), Alphabet (NASDAQ:GOOG)
  https://www.benzinga.com/markets/equities/26/12/64522530/cloudflare-shares-overnight-rise-insider-sale-cybersecurity-rally
  (page: did not load (403))
- Thu 31 Dec | Nasdaq | Should You Sell Alphabet Stock After an Attacker Copied Code From 2 Gemini Models?
  https://www.nasdaq.com/articles/should-you-sell-alphabet-stock-after-attacker-copied-code-2-gemini-models
  (page: did not load (TimeoutError))
- Thu 31 Dec | Benzinga | Google, Meta and TikTok Lose Bid on California Children's Law: Report - Alphabet (NASDAQ:GOOGL)
  https://www.benzinga.com/markets/tech/26/12/64522480/google-meta-tiktok-lose-bid-to-block-california-social-media-law-report
  (page: did not load (403))
## META  (8 leads)
- Thu 31 Dec | Seeking Alpha | Google, Meta and TikTok lose bid to block California's youth social media law (GOOG)
  https://seekingalpha.com/news/4687766-google-meta-and-tiktok-lose-bid-to-block-californias-youth-social-media-law?utm_source=feed_news_all&utm_medium=referral&feed_item_type=news
  (page: did not load (403))
- Thu 31 Dec | The Economic Times | Meta stock outlook: What should investors watch next?
  https://m.economictimes.com/markets/us-stocks/wall-street-guide/meta-stock-outlook-what-should-investors-watch-next/meta-shares-fall-after-ai-chiefs-controversial-remarks/slideshow/137190917.cms
  > Meta stock outlook: What should investors watch next? Meta shares fall after AI chief's controversial remarks Meta Platforms shares decline on Wednesday after Chief AI Officer Alexandr Wang apologises for controversial remarks about human intelligence and artificial intelligence.
- Thu 31 Dec | Livemint | US markets today: Nvidia, Apple to Meta - How Magnificent Seven stocks reacted to Wall Street's latest sell-off?
  https://www.livemint.com/market/stock-market-news/us-markets-today-nvidia-apple-to-meta-how-magnificent-seven-stocks-reacted-to-wall-streets-latest-selloff-11798683364943.html
  > US markets today: The Magnificent Seven stocks mostly fell on Wednesday, December 30, as investors continued to reduce exposure to US technology shares amid growing concerns over artificial intelligence (AI) investments and their potential returns. Nvidia shares fell 2.5%, while Meta Platforms declined 2.2%. Alphabet dropped 1.2%, and Apple lost 0.9%.
- Thu 31 Dec | Investing.com UK | U.S. judge rejects Google, Meta, TikTok challenge to California youth law
  https://uk.investing.com/news/stock-market-news/us-judge-rejects-google-meta-tiktok-challenge-to-california-youth-law-5056001
  (page: did not load (403))
- Thu 31 Dec | TIKR.com | Meta Canceled 6,000 Open Roles on Top of 8,000 Layoffs as AI Replaces Hiring. That’s Great News for Meta’s Margins
  https://www.tikr.com/blog/meta-canceled-6000-open-roles-on-top-of-8000-layoffs-as-ai-replaces-hiring-thats-great-news-for-metas-margins
- Thu 31 Dec | Investing.com Canada | Form 4 Meta Platforms Inc: Javier Olivan (COO) For: 28 December
  https://ca.investing.com/news/stock-market-news/form-4-meta-platforms-inc-javier-olivan-coo-for-28-december-93CH-5032831
- Thu 31 Dec | Investing.com UK | Meta COO Javier Olivan sells $1.06 million in company stock By Investing.com
  https://uk.investing.com/news/stock-market-news/meta-coo-javier-olivan-sells-106-million-in-company-stock-93CH-5055962
- Wed 30 Dec | kalkine.com | Javier Olivan Sells 1,466 Meta Shares at $725.77
  https://kalkine.com/news/announcements/javier-olivan-sells-1466-meta-shares-at-72577
## TSLA  (8 leads)
- Thu 31 Dec | Invezz | Tesla, Ford and GM stocks: who wins from Trump’s 2042 Chinese car ban?
  https://invezz.com/in/news/2026/12/31/tesla-ford-and-gm-stocks-who-wins-from-trumps-2042-chinese-car-ban/
  > - Trump's new law blocks Chinese cars from the US until at least 2042. - Ford and GM gain time to compete, while Tesla faces risks in China. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Thu 31 Dec | Stocktwits | Longtime Tesla Skeptic Says Years Of Underperformance Are Fueling His Newfound Bull Case
  https://stocktwits.com/news-articles/markets/equity/longtime-tesla-skeptic-says-years-of-underperformance-are-fueling-his-newfound-bull-case/cNdzikoRaX2
  > Investor Whitney Tilson on Wednesday said that Tesla’s slip in recent years has aided his newfound bullishness on the EV giant.
- Thu 31 Dec | Gotrade | Tesla Stock (TSLA) Rises 0.9% to $387.54 (Dec 30)
  https://www.heygotrade.com/en/news/tesla-tsla-stock-news-december-31-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Tesla (TSLA) closed at $387.54 on December 30, 2026, up 0.86%, while QQQ (Nasdaq-100 ETF) fell 0.75%. - Analysts expect about 479,000 fourth-quarter deliveries, which would give Tesla its first annual increase in three years, according to Reuters.
## JPM  (8 leads)
- Thu 31 Dec | Trefis | Visa Or JPMorgan Stock: Which Should You Buy?
  https://www.trefis.com/stock/v/articles/631684/visa-or-jpmorgan-stock-visa-turns-51-cents-of-each-1-in-sales-into-profit-jpmorgan-31/2026-12-31
  > Visa Or JPMorgan Stock: Which Should You Buy? Every time you pay by card, the store pays a small fee. Yet Visa turns far more of its sales into profit than a bank like JPMorgan does. JPMorgan kept 40 cents of each $1 in 2021, but only 17 cents in 2010.
- Thu 31 Dec | Investing.com India | Iochpe-Maxion stock rated Overweight by JPMorgan after India acquisition
  https://in.investing.com/news/stock-market-news/iochpemaxion-stock-rated-overweight-by-jpmorgan-after-india-acquisition-93CH-5776919
  (page: did not load (403))
- Thu 31 Dec | Stocktwits | Tesla’s FSD v15 An ‘Illustration’ Of Head Start In Consumer Autonomy, Says JPMorgan – TSLA Stock Eyes Best Day In Over 19 Months
  https://stocktwits.com/news-articles/markets/equity/tesla-fsd-v15-an-illustration-of-head-start-in-consumer-autonomy-says-jp-morgan-tsla-stock-eyes-best-day-in-over-19-months/cNbpew3R9jk
  > Tesla’s (TSLA) latest version of Full Self-Driving (FSD) is “another illustration” of the electric vehicle maker’s head start in consumer autonomy, according to JPMorgan.
## XOM  (8 leads)
- Thu 31 Dec | JournalArta | Iraq deals sharpen ExxonMobil stock valuation debate
  https://journalarta.com/en/2026/12/31/iraq-oilfield-agreements-sharpen-exxonmobils-162-84-valuation-question/
  > Iraq oilfield agreements sharpen ExxonMobil’s $162.84 valuation question ExxonMobil’s Iraq agreements could add production over the next decade, but the effect on fair value depends on project spending, timing and cash generation. ExxonMobil’s Iraq oilfield agreements sharpened the question of whether its shares reflect the cash those projects could eventually generate.
- Thu 31 Dec | Borsatek | Exxon Mobil hisseleri 9 günlük yükselişe ara verdi
  https://www.borsatek.com/en/exxon-mobil-hisseleri-yukselis-serisi/
  > Exxon Mobil shares fell 0.63% in the December 30 session to close at $161.81, ending a nine-session winning streak. Throughout the streak, the stock gained approximately 11%. Oil prices, meanwhile, rose 2.4% on the morning of December 31 following a security alert in Riyadh. The stock had closed up 0.89% at $162.84 on December 29.
- Thu 31 Dec | UA.NEWS | Iraq signs oil field development deals with ExxonMobil and Chevron
  https://ua.news/en/dovkolo-svitu/irak-uklav-ugodi-z-naftovimi-kompaniiami-exxonmobil-i-chevron-oilprice
  > Iraq signs agreements with ExxonMobil and Chevron — OilPrice Iraq has signed agreements with the U.S. companies ExxonMobil and Chevron to develop the major Majnoon and West Qurna-2 oil fields.
## AVGO  (8 leads)
- Thu 31 Dec | Gotrade | Why Is Broadcom Stock Down? AVGO Falls 1.1% to $393.69 (Dec 30)
  https://www.heygotrade.com/en/news/broadcom-avgo-stock-news-december-31-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Broadcom (AVGO) closed at $393.69 on December 30, 2026, down 1.08%. - Oracle has arranged to borrow up to $15.7 billion from Broadcom to buy OpenAI's custom chip, The Information reported, though neither company has named the other in its filings.
- Thu 31 Dec | Seoul Economic Daily | Seven Wall Street Banks Back Broadcom for 2027, Eyeing Up to 48% Upside
  https://en.sedaily.com/market/2026/12/31/seven-wall-street-banks-back-broadcom-for-2027-eyeing-up-to
  > Wall Street's attention is shifting from Nvidia, the artificial intelligence chip bellwether, to Broadcom, a leader in custom silicon. Major investment banks see as much as 48.5% upside in Broadcom shares next year, drawing attention to the reasons behind the calls. Seven Wall Street Banks Pick Broadcom; JPMorgan Sees 48.5% Upside
- Thu 31 Dec | Nasdaq | Should You Buy Broadcom Stock After It Reportedly Agreed to Lend Oracle Up to $15.7 Billion?
  https://www.nasdaq.com/articles/should-you-buy-broadcom-stock-after-it-reportedly-agreed-lend-oracle-157-billion
  (page: did not load (TimeoutError))
## BRK.B  (8 leads)
- Thu 31 Dec | FinanceBuzz | Warren Buffett Believed Pre-Retirees Should Never Do These 9 Things With Money
  https://financebuzz.com/buffett-pre-retiree-wrong-money-moves-2
  > Warren Buffett stepped down as Berkshire Hathaway's CEO on January 1, 2026, and died on December 1, 2026, after 60 years of running the company. After his death, his timeless financial advice continues to circulate. Here are nine things Buffett always said to avoid if you want to stay on track for retirement.
- Thu 31 Dec | TIKR.com | 43% of a $7.1 Billion Fund’s Stock Portfolio Is in 3 Stocks. Berkshire Hathaway Has Gained 18% Since Sept. 30
  https://www.tikr.com/blog/43-of-a-7-1-billion-funds-stock-portfolio-is-in-3-stocks-berkshire-hathaway-has-gained-18-since-sept-30
  > - Tweedy, Browne manages $7.1 billion, and 43% of the US stocks in its Sept. 30 13F sit in three names: CNH Industrial, Berkshire Hathaway and Coca-Cola FEMSA. - Berkshire Hathaway is up 18% since Sept. 30 and now trades above analysts’ average price target.
- Wed 30 Dec | FourWeekMBA | 16 Stocks: Berkshire Holds $166 Cash a Share, and Owes $62
  https://fourweekmba.com/cash-per-share-debt-per-share-2026-16-stocks-berkshire-meta-google-apple/?utm_source=rss&utm_medium=rss&utm_campaign=cash-per-share-debt-per-share-2026-16-stocks-berkshire-meta-google-apple
  (page: did not load (403))
## WMT  (8 leads)
- Wed 30 Dec | MarketBeat | Walmart (NASDAQ:WMT) Stock Price Down 1.1% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-walmart-nasdaq-wmt-stock-price-down-11-heres-what-happened-2026-12-30/
  (page: did not load (403))
- Wed 30 Dec | Yahoo Finance | Why Walmart (WMT) Dipped More Than Broader Market Today
  https://finance.yahoo.com/markets/stocks/articles/why-walmart-wmt-dipped-more-214504696.html
  > Walmart (WMT) ended the recent trading session at $123.30, demonstrating a -1.05% change from the preceding day's closing price. This change lagged the S&P 500's 0.84% loss on the day. Elsewhere, the Dow lost 0.98%, while the tech-heavy Nasdaq lost 0.83%.
- Wed 30 Dec | Trefis | Is Walmart Stock Really That Expensive?
  https://www.trefis.com/stock/wmt/articles/640272/is-walmart-stock-really-that-expensive/2026-12-30
  > Is Walmart Stock Really That Expensive? At Tuesday’s close, Walmart shares cost about 46 times the company’s adjusted profit over the past twelve months, counting net income before unusual items. So is Walmart stock really as expensive as it looks? Walmart stock is still expensive on the profit expected ahead
## V  (8 leads)
- Thu 31 Dec | Trefis | Visa Or JPMorgan Stock: Which Should You Buy?
  https://www.trefis.com/stock/v/articles/631684/visa-or-jpmorgan-stock-visa-turns-51-cents-of-each-1-in-sales-into-profit-jpmorgan-31/2026-12-31
  > Visa Or JPMorgan Stock: Which Should You Buy? Every time you pay by card, the store pays a small fee. Your bank takes most of it, and Visa takes a thin slice. Yet Visa turns far more of its sales into profit than a bank like JPMorgan does.
- Thu 31 Dec | Borsatek | Visa hisseleri rekor sonrası yüzde 0,85 geriledi
  https://www.borsatek.com/en/visa-hisseleri-rekor-sonrasi-geriledi/
  > Visa shares touched an all-time high of $448.63 during the December 30, 2026 session. TSMC shares decline in Taiwan on the last day of the year Closing the day down 0.85% at $443.11, the stock’s previous close was $446.89. The global payment network company gained approximately 28% in value in 2026.
- Thu 31 Dec | Simply Wall St | Why Is Visa (V) Paying Into A $167.5 Million ATM Fee Settlement?
  https://simplywall.st/stocks/us/diversified-financials/nyse-v/visa/news/why-is-visa-v-paying-into-a-1675-million-atm-fee-settlement
  > Consider widening your research to other payment and financial infrastructure stocks that screen as more resilient and lower risk through 31 resilient stocks with low risk scores.
## ORCL  (8 leads)
- Thu 31 Dec | The Motley Fool | Should You Buy Broadcom Stock After It Reportedly Agreed to Lend Oracle Up to $15.7 Billion?
  https://www.fool.com/investing/2026/12/30/should-you-buy-broadcom-stock-after-it-reportedly-agreed-to-lend-oracle-up-to-usd15-7-billion/
  > By Daniel Sparks – - Broadcom has agreed to lend a single customer up to the equivalent of about four months of the chipmaker's free cash flow. - Oracle lined up financing from a supplier at a significantly lower interest rate than it agreed to pay bond investors in November.
- Thu 31 Dec | TIKR.com | Oracle Is “Done With the Capital Raising” for Four Years, per Jim Lebenthal. That Takes Away the Bears’ Favorite Argument
  https://www.tikr.com/blog/oracle-is-done-with-the-capital-raising-for-four-years-per-jim-lebenthal-that-takes-away-the-bears-favorite-argument
  > - Oracle Corporation (ORCL) says its $20 billion capital raise completes funding for its planned investment cycle through fiscal 2030, excluding debt refinancing. - Broadcom (AVGO) reportedly agreed to lend Oracle up to $15.7 billion to purchase OpenAI-designed chips. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Wed 30 Dec | MarketBeat | Oracle (NYSE:ORCL) Stock Price Down 1.6% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-oracle-nyse-orcl-stock-price-down-16-heres-what-happened-2026-12-30/
  (page: did not load (403))
## COST  (8 leads)
- Thu 31 Dec | MarketBeat | Sen. John Boozman Sells Off Shares of Costco Wholesale Corporation (NASDAQ:COST)
  https://www.marketbeat.com/instant-alerts/congress-sen-john-boozman-sells-off-shares-of-costco-wholesale-corporation-nasdaq-cost-2026-12-31/
  (page: did not load (403))
- Wed 30 Dec | Yahoo Finance | Costco (COST) Stock May Look Fully Priced Following Tariff Refund Price Cuts
  https://finance.yahoo.com/markets/stocks/articles/costco-cost-stock-may-look-220641552.html
  > Costco Wholesale has delivered strong multi year gains for shareholders, even as its warehouses keep leaning into low prices and membership value. With the stock now trading around US$1,056.83, the question is how well that climb lines up with the earnings power backing it.
- Wed 30 Dec | StockTitan | Costco Director Denman Gifts 150 Shares to Charity
  https://www.stocktitan.net/sec-filings/COST/form-4-costco-wholesale-corp-insider-trading-activity-b567cfb2e7af.html
  > Costco Director Denman Gifts 150 Shares to Charity How this Sentiment score works Rules score the purchases and sales in this filing on a scale of 1 to 5, by which side is larger and by how much.
## NFLX  (8 leads)
- Thu 31 Dec | FXEmpire | Netflix Bulls Eye Recovery After 58% Plunge From Peak
  https://www.fxempire.com/forecasts/article/netflix-bulls-eye-recovery-after-58-plunge-from-peak-1656675
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | Yahoo Finance | Netflix (NFLX) Could Chase A Risky Acquisition As Growth Slows
  https://finance.yahoo.com/markets/stocks/articles/netflix-nflx-could-chase-risky-001018106.html
  > - Michael Burry has warned that Netflix (NasdaqGS:NFLX) could pursue a large acquisition as subscriber growth stalls. - Burry flagged NBCUniversal as a potential Netflix target, highlighting the size and complexity such a transaction could involve. - He argued that a major deal could pressure Netflix profit margins and offset recent gains in financial efficiency.
- Wed 30 Dec | MarketBeat | Netflix (NASDAQ:NFLX) Shares Down 1.2% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-shares-down-12-time-to-sell-2026-12-30/
  (page: did not load (403))
## INTC  (8 leads)
- Thu 31 Dec | Yahoo Finance | AMD Could Steal The Spotlight From Nvidia And Intel In 2027, Says SemiAnalysis — Sees AI’s ‘Most Underappreciated’ Trade Taking Off
  https://finance.yahoo.com/technology/ai/articles/amd-could-steal-spotlight-nvidia-044331662.html
  > AMD Could Steal The Spotlight From Nvidia And Intel In 2027, Says SemiAnalysis — Sees AI’s ‘Most Underappreciated’ Trade Taking Off - SemiAnalysis analyst Sagar Kumathe expects AMD's Venice processors to outperform Nvidia's Vera and Intel's Diamond Rapids in 2027.
- Thu 31 Dec | Crypto Briefing | Intel CEO Lip-Bu Tan wants an outside team to speed up CPU development
  https://cryptobriefing.com/intel-lip-bu-tan-startup-cpu-team/
  > The plan could lead Intel to acquire a startup run by one of Tan's longtime co-investors as it tries to win back ground from AMD. Intel CEO Lip-Bu Tan wants help from outside the building. The approach could end with Intel acquiring a startup run by one of Tan’s longtime co-investors, DigiTimes reported.
- Thu 31 Dec | Yahoo Finance | US Intel, Cyber Agencies Issue Urgent Encryption Warning After Frontier AI Lab Discoveries
  https://finance.yahoo.com/video/us-intel-cyber-agencies-issue-012052826.html
  (page: only 58 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## LLY  (8 leads)
- Thu 31 Dec | Kalkine | Loftus Peak Global Disruption Active ETF Discloses 30 November 2026 Portfolio with Eli Lilly at 9.04%
  https://kalkine.com.au/news/announcements/loftus-peak-global-disruption-active-etf-discloses-30-november-2026-portfolio-with-eli-lilly-at-904
  (page: did not load (403))
- Thu 31 Dec | Kalkine | Loftus Peak Global Disruption Hedged Active ETF Discloses November 2026 Portfolio with Eli Lilly at 9.05%
  https://kalkine.com.au/news/announcements/loftus-peak-global-disruption-hedged-active-etf-discloses-november-2026-portfolio-with-eli-lilly-at-905
  (page: did not load (403))
- Thu 31 Dec | Kalkine Media | Loftus Peak Global Disruption Active ETF Reveals Portfolio as of 30 November 2026, Featuring Eli Lilly at 9.04%
  https://kalkinemedia.com/au/news/announcements/loftus-peak-global-disruption-active-etf-reveals-portfolio-as-of-30-november-2026-featuring-eli-lilly-at-904
  > The Loftus Peak Global Disruption Active ETF ASX:LPG LPG (ASX:LPG) has unveiled its monthly portfolio disclosure for the period ending 30 November 2026. The portfolio, consisting of 28 holdings, is led by Eli Lilly & Company at 9.04% and Amazon.com Inc at 6.96%, with cash making up 1.50% of the fund, primarily in USD.
Read 76 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, EFIH, EMFD, EGAL.
