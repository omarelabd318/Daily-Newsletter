# Desk brief, Thursday, December 10, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 283s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-09 (20.73); Treasury yields to 2026-12-09 (10-year 4.92%).
- **valuation**: ok in 22s (GitHub Actions). LLY: $1.32tn, P/E (last 12 months) 44.1, Forecast P/E (fiscal 2026) 39.4 (the four quarters to Sep 2026)
- **movers**: ok in 11s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-23 PHDC results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 48.7
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 16.3%, median P/E 9.9; cheapest AMOC +112%, MASR +82%, ORWE +66%; dearest BTFH -62%, LCSW -63%, ARAB -64%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 54s (GitHub Actions). 
- **news**: ok in 125s (GitHub Actions). 
- **leads**: ok in 150s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 4 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 16 needed a retry.

## Since the last desk (2026-12-08, closes as of 2026-12-07)
- EGX sessions to cover: 2026-12-08, 2026-12-09. Flows still missing for: 2026-12-08, 2026-12-09 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,947.50 (-0.55%); EGX70 EWI 17,017.60 (-1.13%); USD/EGP 54.19 (+0.20%); Gold 21K 5,980.00 (+0.76%); Brent 90.63 (+0.82%); S&P 500 7,258.07 (+0.01%); Nasdaq 24,063.38 (+0.16%); Bitcoin 48,450.00 (+0.56%)
- Since the last desk's closes (2026-12-07): EGX30 +0.27%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): TSLA -4.3%, INTC +4.0%, MSFT -4.0%.

## Movers that still need a reason (top five each way, 5% or more)
- EGX ADRI (Arab Development & Real Estate Investment) +28.5%; EGX INFI (Ismailia National Food Industries) +8.4%; EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) +7.3%; EGX HBCO (Heibco for Commercial Investments & Real Estate Development) +7.2%; EGX CRST (Creast mark For Contracting) -7.1%; EGX BIOC (Glaxo Smith Kline) -5.7%; EGX MBEG (MB for Engineering & Contracting) -5.1%; EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) +7.3% on 2026-12-08 (missed: set egx/missed/t=LKGP/why, source, url); EGX CCRS (Gulf Canadian Real Estate Investment) +7.3% on 2026-12-08 (missed: set egx/missed/t=CCRS/why, source, url); EGX ATLC (Al Tawfeek Leasing Company-A.T.LEASE) +6.7% on 2026-12-08 (missed: set egx/missed/t=ATLC/why, source, url); EGX EBSC (Osool ESB Securities Brokerage) +6.5% on 2026-12-08 (missed: set egx/missed/t=EBSC/why, source, url); EGX NCCW (Nasr Co. for Civil Works) +5.8% on 2026-12-08 (missed: set egx/missed/t=NCCW/why, source, url); EGX GTWL (Golden Textiles & Clothes Wool) -10.0% on 2026-12-08 (missed: set egx/missed/t=GTWL/why, source, url); EGX COPR (Cooper for Commercial Investment & Real Estate Development) -6.0% on 2026-12-08 (missed: set egx/missed/t=COPR/why, source, url); US CHWY (Chewy) +28.2%; US MOD (Modexus Solutions) +22.7%; US MU (Micron Technology) +11.1%; US CBRS (Cerebras Systems) +10.2%; US QXO (QXO) +9.5%; US FROG (JFrog) -9.2%; US RIVN (Rivian Automotive) -8.7%; US SAIL (SailPoint) -8.6%; US RBRK (Rubrik) -8.5%; US NTSK (Netskope) -7.7%; US FRHC (Freedom Holding) +20.7% on 2026-12-08 (missed: set us/missed/t=FRHC/why, source, url); US CHTR (Charter Communications) +11.5% on 2026-12-08 (missed: set us/missed/t=CHTR/why, source, url); US APP (AppLovin) +11.4% on 2026-12-08 (missed: set us/missed/t=APP/why, source, url); US SAIL (SailPoint) +11.1% on 2026-12-08 (missed: set us/missed/t=SAIL/why, source, url); US FTNT (Fortinet) +9.6% on 2026-12-08 (missed: set us/missed/t=FTNT/why, source, url); US SMMT (Summit Therapeutics) -10.4% on 2026-12-08 (missed: set us/missed/t=SMMT/why, source, url); US AZO (AutoZone) -6.7% on 2026-12-08 (missed: set us/missed/t=AZO/why, source, url); US JKHY (Jack Henry & Associates) -6.5% on 2026-12-08 (missed: set us/missed/t=JKHY/why, source, url); US PRAX (Praxis Precision Medicines) -5.6% on 2026-12-08 (missed: set us/missed/t=PRAX/why, source, url); US TOL (Toll Brothers) -5.5% on 2026-12-08 (missed: set us/missed/t=TOL/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-09 (TradingView's previous closes, read during the next session; Mubasher's list refused), 190 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (200)
US: 2026-12-09, 838 companies
US week and month: US companies worth $10bn or more (837)
EGX30 heatmap: 2026-12-09, 31 members
US heatmap: 2026-12-09, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-09
(then the movers of earlier sessions the desk did not cover: missed)
## ADRI +28.5%  Arab Development & Real Estate Investment
- no headlines found
## INFI +8.4%  Ismailia National Food Industries
- no headlines found
## LKGP +7.3%  The Holding Company for Financial Investment - The Lakah Group
- no headlines found
## HBCO +7.2%  Heibco for Commercial Investments & Real Estate Development
- no headlines found
## EBSC +4.8%  Osool ESB Securities Brokerage
- no headlines found
## CRST -7.1%  Creast mark For Contracting
- no headlines found
## BIOC -5.7%  Glaxo Smith Kline
- no headlines found
## MBEG -5.1%  MB for Engineering & Contracting
- no headlines found
## UBEE -4.7%  United Bank
- Wed 09 Dec | www.marketscreener.com | Pakistan's United Bank Secures Majority Stake in Khushhali Microfinance Bank
  https://www.marketscreener.com/news/pakistan-s-united-bank-secures-majority-stake-in-khushhali-microfinance-bank-ce7850dad089f227
- Wed 09 Dec | Investify | UBL Financial Results & Fundamentals - United Bank Ltd
  https://www.investify.pk/company/UBL/fundamentals
- Wed 09 Dec | TradingView | REG - United Bank Limited - DISCLOSURE OF MATERIAL INFORMATION
  https://www.tradingview.com/news/reuters.com,2026-12-09:newsml_RSI5339Ga:0-reg-united-bank-limited-disclosure-of-material-information/
- Wed 09 Dec | Investify | UBL Stock Discussion and Investor Sentiment - United Bank Ltd
  https://www.investify.pk/company/UBL/discussion
## LUTS -4.3%  Lotus For Agricultural Investments And Development
- no headlines found
## LKGP +7.3%  The Holding Company for Financial Investment - The Lakah Group  (missed session 2026-12-08)
- no headlines found
## CCRS +7.3%  Gulf Canadian Real Estate Investment  (missed session 2026-12-08)
- no headlines found
## ATLC +6.7%  Al Tawfeek Leasing Company-A.T.LEASE  (missed session 2026-12-08)
- no headlines found
## EBSC +6.5%  Osool ESB Securities Brokerage  (missed session 2026-12-08)
- no headlines found
## NCCW +5.8%  Nasr Co. for Civil Works  (missed session 2026-12-08)
- no headlines found
## GTWL -10.0%  Golden Textiles & Clothes Wool  (missed session 2026-12-08)
- no headlines found
## COPR -6.0%  Cooper for Commercial Investment & Real Estate Development  (missed session 2026-12-08)
- no headlines found

# US 2026-12-09
(then the movers of earlier sessions the desk did not cover: missed)
## CHWY +28.2%  Chewy
- Thu 10 Dec | TradingView | CHWY, WOOF: Chewy Stock Soars 28% as Petco Crashes 21% in Tale of Two Pet Retailers
  https://www.tradingview.com/news/tradingview:46dcd7d18094b:0-chwy-woof-chewy-stock-soars-28-as-petco-crashes-21-in-tale-of-two-pet-retailers/
  > CHWY, WOOF: Chewy Stock Soars 28% as Petco Crashes 21% in Tale of Two Pet Retailers - Chewy shares surge 28% on earnings - Petco plunges 21% on weak outlook 🐶 Chewy gets a treat from Wall Street
- Thu 10 Dec | Yahoo Finance | Chewy, Inc. (CHWY) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P0001HPRJ_AnalystReport_1796865556000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | MarketBeat | Chewy Sees Unusually High Options Volume (NYSE:CHWY)
  https://www.marketbeat.com/instant-alerts/options-chewy-sees-unusually-high-options-volume-nyse-chwy-2026-12-09/
  > Chewy Sees Unusually High Options Volume (NYSE:CHWY) - Chewy call-option trading surged: Investors bought 73,480 call options, about 1,156% above the typical volume. - Shares rose 27.9% to $26.32. Fiscal Q3 sales increased 8.3% year over year to $3.38 billion, while EPS of $0.39 topped analysts’ $0.19 estimate.
- Thu 10 Dec | HDFC Sky | US Stocks Today: AeroVironment, Nu Skin, Chewy Rally
  https://hdfcsky.com/news/earnings-lift-aerovironment-30percent-chewy-29percent-nu-skin-surges-42percent-on-buyout-buyback-boosts-micron-9percent-dec-10-2026
  > Earnings Lift AeroVironment 30%, Chewy 29%; Nu Skin Surges 42% on Buyout; Buyback Boosts Micron 9% Open Free Demat Account [Figures on the page: first half; one quarter; attributable to shareholders. Check which one each figure is.]
## MOD +22.7%  Modexus Solutions
- Thu 10 Dec | BBN Times | Why Is Modexus Stock Soaring? Samsung Nears a Record $15 Billion Deal for the AI Data-Centre Cooling Firm
  https://www.bbntimes.com/companies/modexus-stock-samsung-15-billion-deal
  > Why Is Modexus Stock Soaring? Samsung Nears a Record $15 Billion Deal for the AI Data-Centre Cooling Firm
- Thu 10 Dec | The Globe and Mail | Why Modexus Stock Soared Today
  https://www.theglobeandmail.com/investing/markets/stocks/NFLX-Q/pressreleases/9217505/why-modexus-stock-soared-today/
  > - Modexus has built heating, cooling, and ventilation systems for more than a century. - Samsung wants to buy the venerable HVAC technology supplier to help it win a larger share of the rapidly expanding data center cooling market.
- Thu 10 Dec | The Motley Fool | Why Modexus Stock Soared Today
  https://www.fool.com/investing/2026/12/09/why-modexus-stock-soared-today/
  > By Joe Tenebruso – - Modexus has built heating, cooling, and ventilation systems for more than a century. Shares of Modexus Solutions (MOD +22.70%) surged more than 23% on Wednesday after the thermal management specialist struck a deal to be acquired by technology titan Samsung Electronics.
- Thu 10 Dec | Yahoo Finance | Modexus Solutions (MOD) Soars 23%. This Tech Giant May Hold The reason
  https://finance.yahoo.com/markets/stocks/articles/modexus-solutions-mod-soars-23-003820907.html
  > (NYSE:MOD) is one of the 10 Stocks Shining in a Lackluster Market. Modexus Solutions extended its winning streak to a third straight session on Wednesday, jumping 22.7 percent to finish at $251 apiece after confirming reports that it would merge with Samsung Electronics for $14.5 billion. [Figures on the page: standalone; one quarter. Check which one each figure is.]
## MU +11.1%  Micron Technology
- Thu 10 Dec | TradingView | Wall Street Analysts Cut Micron Stock Price Target for 2027 by Over 33%
  https://www.tradingview.com/news/coinpedia:13051f5f4094b:0-wall-street-analysts-cut-micron-stock-price-target-for-2027-by-over-33/
  > Wall Street Analysts Cut Micron Stock Price Target for 2027 by Over 33% Even though Micron Technology, Inc. (Nasdaq: MU) stock surged by more than 192% over the past year, Wall Street analysts have signaled a less bullish sentiment for the company in 2027.
- Thu 10 Dec | TradingKey | Micron's 11% Surge Lifts Japan, South Korea Stocks; Kospi Jumps Over 3%, SK Hynix and Kioxia Rise Over 5%, SoftBank Gains Nearly 7%
  https://www.tradingkey.com/analysis/stocks/more/262342737-japan-south-korea-stocks-kospi-nikkei-softbank-sk-hynix-samsung-kioxia-tradingkey
  > Micron's 11% Surge Lifts Japan, South Korea Stocks; Kospi Jumps Over 3%, SK Hynix and Kioxia Rise Over 5%, SoftBank Gains Nearly 7% On December 10, Japanese and South Korean equities advanced, driven by rallies in memory chips and technology stocks, with the KOSPI and Nikkei 225 posting strong gains.
- Thu 10 Dec | Yahoo Finance | Micron Technology (MU) Soars Ahead of This Multi-Billion-Dollar Move
  https://finance.yahoo.com/markets/stocks/articles/micron-technology-mu-soars-ahead-003331084.html
  > (NASDAQ:MU) is one of the 10 Stocks Shining in a Lackluster Market. Micron Technology snapped a three-day losing streak on Wednesday, jumping 11.13 percent to end at $739.08 apiece, as investors began positioning portfolios ahead of an expected hundred-billion-dollar buyback program.
- Wed 09 Dec | The Globe and Mail | Why Micron Stock Just Jumped
  https://www.theglobeandmail.com/investing/markets/markets-news/Motley Fool/9215605/why-micron-stock-just-jumped/
  > - A two-year restriction on large share buybacks tied to Micron's CHIPS Act funding ended. - Micron has a $35.16 billion buyback authorization and roughly $73 billion in cash and investments, but it bought back just $650 million of stock in fiscal 2026. Micron Technology(NASDAQ:MU) jumped 11.1% on Wednesday, Dec.
## CBRS +10.2%  Cerebras Systems
- Wed 09 Dec | MarketBeat | Cerebras Systems (NASDAQ:CBRS) Stock Jumps 10.2% - Time to Buy?
  https://www.marketbeat.com/instant-alerts/price-cerebras-systems-nasdaq-cbrs-stock-jumps-102-time-to-buy-2026-12-09/
  > Cerebras Systems (NASDAQ:CBRS) Stock Jumps 10.2% - Time to Buy? - Cerebras shares jumped 10.2% to $106.02 in Wednesday’s mid-day trading, up from a previous close of $96.19; trading volume was 5% below its average.
- Wed 09 Dec | Benzinga | Cerebras Stock Soars After Canaccord's $105 Price Target
  https://www.benzinga.com/trading-ideas/movers/26/12/64011866/cerebras-stock-soars-after-canaccords-105-price-target
  (page: did not load (403))
- Wed 09 Dec | MarketBeat | Cerebras Systems (NASDAQ:CBRS) Stock Jumps 8.1% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-cerebras-systems-nasdaq-cbrs-stock-jumps-81-whats-next-2026-12-09/
  > Cerebras Systems (NASDAQ:CBRS) Stock Jumps 8.1% - What's Next? - Cerebras shares rose 8.1% to about $104, though trading volume was 57% below the average session volume.
- Wed 09 Dec | TradingKey | Cerebras Systems Ord Shs Class A (Proposed) Stock (CBRS) Moved Up by 7.08% on Dec 9: Facts Behind the Movement
  https://www.tradingkey.com/news/market-movers/262342261-market-movers-cbrs-20261209
  > Cerebras Systems Ord Shs Class A (Proposed) Stock (CBRS) Moved Up by 7.08% on Dec 9: Facts Behind the Movement Cerebras Systems Ord Shs Class A (Proposed) (CBRS) moved up by 7.08%. The Technology Equipment sector is up by 0.79%.
## QXO +9.5%  QXO
- Wed 09 Dec | Quiver Quantitative | QXO jumps as investors appear to revisit its post-earnings outlook
  https://www.quiverquant.com/news/QXO+jumps+as+investors+appear+to+revisit+its+post-earnings+outlook
  > (QXO) is up 9.5% today. Here is some analysis on what might have caused this price movement. Analysis: A clear same-day catalyst is not obvious, so this could be because investors are refocusing on QXO’s stronger third-quarter update, its large share repurchase authorization, and still-bullish Wall Street targets.
- Wed 09 Dec | Yahoo! Finance Canada | QXO Dec 2026 12.500 put (QXO261211P00012500) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/QXO261211P00012500/
  (page: did not load (404))
- Wed 09 Dec | Yahoo Finance | QXO Mar 2027 10.000 call (QXO270319C00010000) Interactive Stock Chart
  https://finance.yahoo.com/quote/QXO270319C00010000/chart/
  (page: did not load (404))
- Wed 09 Dec | Yahoo Finance UK | QXO Dec 2026 11.500 call (QXO261204C00011500) interactive stock chart
  https://uk.finance.yahoo.com/quote/QXO261204C00011500/chart/
  (page: did not load (404))
## FROG -9.2%  JFrog
- Thu 10 Dec | GuruFocus | Director Yossi Sela Sells 50,000 Shares of JFrog Ltd (FROG)
  https://www.gurufocus.com/news/9249061/director-yossi-sela-sells-50000-shares-of-jfrog-ltd-frog
  (page: did not load (403))
- Thu 10 Dec | GuruFocus | JFrog (FROG) CEO Ben Shlomi Sells 55,683 Shares as Stock Trades Well Above GF Value
  https://www.gurufocus.com/news/9249063/jfrog-frog-ceo-ben-shlomi-sells-55683-shares-as-stock-trades-well-above-gf-value
  (page: did not load (403))
- Thu 10 Dec | GuruFocus | JFrog (FROG) Chief Revenue Officer Tali Notman Sells 18,784 Shares
  https://www.gurufocus.com/news/9249062/jfrog-frog-chief-revenue-officer-tali-notman-sells-18784-shares
  (page: did not load (403))
- Thu 10 Dec | GuruFocus | JFrog Ltd (FROG) Director Barry Zwarenstein Sells 1,250 Shares
  https://www.gurufocus.com/news/9249064/jfrog-ltd-frog-director-barry-zwarenstein-sells-1250-shares
  (page: did not load (403))
## RIVN -8.7%  Rivian Automotive
- Thu 10 Dec | Quantisnow | RIVN: Rivian Automotive Inc. filed SEC Form 8-K: Unregistered Sales...
  https://www.quantisnow.com/insight/rivian-automotive-inc-filed-sec-form-8-k-unregistered-sales-of-6822633
  (page: did not load (403))
- Thu 10 Dec | TipRanks | Rivian Issues Shares Following $250 Million SMB Investment
  https://www.tipranks.com/news/company-announcements/rivian-issues-shares-following-250-million-smb-investment
  (page: did not load (403))
- Thu 10 Dec | GuruFocus | Rivian Automotive (RIVN) Stock: Modestly Undervalued Despite Recent Slide
  https://www.gurufocus.com/news/9248813/rivian-automotive-rivn-stock-modestly-undervalued-despite-recent-slide
  (page: did not load (403))
- Thu 10 Dec | Nasdaq | Rivian Automotive, Inc. Issued 20,005,282 Shares of Class A Common Stock for $250 Million Following Milestone Achievement
  https://www.nasdaq.com/articles/rivian-automotive-inc-issued-20005282-shares-class-common-stock-250-million-following
  (page: did not load (403))
## SAIL -8.6%  SailPoint
- Wed 09 Dec | StockTitan | Subscription revenue rose 18% at SailPoint (SAIL), but its quarterly net loss widened.
  https://www.stocktitan.net/sec-filings/SAIL/10-q-sail-point-inc-quarterly-earnings-report-b4364dbfbdfb.html
  > SailPoint Q3 net loss widens to $50M as revenue rises 17% Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale. [Figures on the page: consolidated; unaudited or preliminary; nine months; one quarter; attributable to shareholders. Check which one each figure is.]
- Wed 09 Dec | Benzinga | What's Going On With SailPoint Stock Wednesday? - SailPoint (NASDAQ:SAIL)
  https://www.benzinga.com/analyst-stock-ratings/analyst-color/26/12/64007391/sailpoint-is-cashing-in-on-the-race-to-secure-ai-agents-analyst-says
  (page: did not load (403))
- Wed 09 Dec | TradingView | SailPoint Is Cashing In on the Race to Secure AI Agents, Analyst Says
  https://www.tradingview.com/news/benzinga:33557144a094b:0-sailpoint-is-cashing-in-on-the-race-to-secure-ai-agents-analyst-says/
  (page: only 57 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | Yahoo Finance | SailPoint stock slides as investors sell after earnings
  https://finance.yahoo.com/markets/stocks/article/sailpoint-stock-slides-as-investors-sell-after-earnings-153724002.html
  > SailPoint (SAIL) stock fell 9% on Wednesday while investors continued to assess the company's earnings. The stock has surged more than 17% over the past month as investors pile into cybersecurity names on fears about AI-powered attacks.
## RBRK -8.5%  Rubrik
- Thu 10 Dec | Kalkine India | Rubrik Stock: Assets, Liabilities and Net Debt Reviewed
  https://www.kalkine.co.in/article/technology/rubrik-inc-nyse-rbrk-liabilities-of-usd-342b-exceed-assets-of-usd-292b-leaving-negative-equity-of-usd-5066m
  > (NYSE: RBRK) reported total assets of USD 2.92B and total liabilities of USD 3.42B for fiscal 2026-Q3, the period ended 31 October 2026. - Cash on hand was USD 1.78B, ranking 19th of 70 by cash within this group of stocks, against total debt of USD 1.15B.
- Thu 10 Dec | MarketBeat | Rubrik (NYSE:RBRK) CTO Sells 12,820 Shares of Company Stock
  https://www.marketbeat.com/instant-alerts/insider-rubrik-nyse-rbrk-cto-sells-12820-shares-of-company-stock-2026-12-09/
  > Rubrik (NYSE:RBRK) CTO Sells 12,820 Shares of Company Stock - Rubrik CTO Arvind Nithrakashyap sold 12,820 shares for about $1.45 million at an average price of $113.02. The sale was made under a pre-arranged Rule 10b5-1 plan; he retained 272,538 shares afterward.
- Thu 10 Dec | MarketBeat | Insider Selling: Rubrik (NYSE:RBRK) CTO Sells $1,518,785.40 in Stock
  https://www.marketbeat.com/instant-alerts/insider-insider-selling-rubrik-nyse-rbrk-cto-sells-151878540-in-stock-2026-12-09/
  > Insider Selling: Rubrik (NYSE:RBRK) CTO Sells $1,518,785.40 in Stock - Rubrik CTO Arvind Nithrakashyap sold 12,820 shares for about $1.52 million at an average price of $118.47, reducing his position by 4.49% to 272,538 shares. The sale was made under a pre-arranged Rule 10b5-1 trading plan.
- Thu 10 Dec | MarketBeat | Insider Selling: Rubrik (NYSE:RBRK) CTO Sells 12,820 Shares of Stock
  https://www.marketbeat.com/instant-alerts/insider-insider-selling-rubrik-nyse-rbrk-cto-sells-12820-shares-of-stock-2026-12-09/
  > Insider Selling: Rubrik (NYSE:RBRK) CTO Sells 12,820 Shares of Stock - Rubrik CTO Arvind Nithrakashyap sold 12,820 shares for about $1.44 million, reducing his direct stake by 4.49% to 272,538 shares. The sale was made under a pre-arranged Rule 10b5-1 plan. - The stock fell 8.3% on Wednesday to $109.82.
## NTSK -7.7%  Netskope
- Wed 09 Dec | StockTitan | The stock award for Netskope (NTSK) CFO Kitchener vests in 16 equal quarterly installments.
  https://www.stocktitan.net/sec-filings/NTSK/form-4-netskope-inc-insider-trading-activity-d8b47bf0709e.html
  > Netskope CFO Kitchener gets 450K restricted stock units Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale.
- Wed 09 Dec | Yahoo Finance Australia | Netskope, Inc. (NTSK) stock price, news, quote and history
  https://au.finance.yahoo.com/quote/NTSK/
  (page: did not load (404))
- Wed 09 Dec | MarketBeat | Netskope (NASDAQ:NTSK) Shares Gap Down on Insider Selling
  https://www.marketbeat.com/instant-alerts/price-netskope-nasdaq-ntsk-shares-gap-down-on-insider-selling-2026-12-09/
  > Netskope (NASDAQ:NTSK) Shares Gap Down on Insider Selling - Netskope shares fell about 5.2%, opening at $35.22 versus the prior close of $37.21, after major shareholder Lightspeed Venture Partners sold 4,525 shares for about $158,556.
- Wed 09 Dec | Investing.com | Lightspeed sells $158,556 in Netskope stock
  https://www.investing.com/news/insider-trading-news/lightspeed-sells-158556-in-netskope-stock-93CH-5075460
  (page: did not load (403))
## FRHC +20.7%  Freedom Holding  (missed session 2026-12-08)
- Wed 09 Dec | Kursiv Media | Freedom executive buys $1.65 million in company shares after SEC lawsuit
  https://kz.kursiv.media/en/2026-12-09/engk-tank-freedom-executive-buys-1-65-million-in-company-shares-after-sec-lawsuit/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | IntelliNews | COMMENT: Was the sell-off in Kazakhstan’s Freedom Holding a short-seller attack?
  https://www.intellinews.com/comment-was-the-sell-off-in-kazakhstans-freedom-holding-a-short-seller-attack/
  > - The SEC alleges Freedom owes brokerage customers almost $4bn in US shares that it never recorded as a liability. - Hindenburg raised the same IPO-allocation question in 2023; an external review found its claims unsupported.
- Wed 09 Dec | GuruFocus | Insider Sergey Lukyanov Buys 12,000 Shares of Freedom Holding Corp (FRHC)
  https://www.gurufocus.com/news/9247735/insider-sergey-lukyanov-buys-12000-shares-of-freedom-holding-corp-frhc
  (page: did not load (403))
- Wed 09 Dec | MLQ.ai | Freedom Finance chairman buys Freedom Holding stock after SEC fraud suit
  https://mlq.ai/news/freedom-finance-chairman-buys-freedom-holding-stock-after-sec-fraud-suit/
  (page: did not load (403))
## CHTR +11.5%  Charter Communications  (missed session 2026-12-08)
- Thu 10 Dec | Kalkine Media | When Is Charter (NASDAQ:CHTR) Presenting at the UBS Media Conference?
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### AVGO
- AVGO: 8-K (results release) filed 2026-12-09: https://www.sec.gov/Archives/edgar/data/1730168/000173016826000089/avgo-20261209.htm
    Revenue, quarter to 2026-08-02 (10-Q filed 2026-09-10): $29.59bn; a year earlier $15.95bn (+85.5%)
    Net income, quarter to 2019-08-04 (10-Q filed 2019-09-13): $0.71bn; a year earlier $1.20bn (-40.2%)
    Diluted EPS, quarter to 2026-08-02 (10-Q filed 2026-09-10): $2.68; a year earlier $0.85 (+215.3%)
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: NVDA, COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-10 COST results (expected)
- 2026-12-11 WMT dividend
- 2026-12-14 META dividend
- 2026-12-14 ORCL results (expected)

## Views
- due 2026-12-17: The one-year T-bill yield stays above 25% through the December 17 meeting (on track)
- due 2026-12-17: The dollar stays below EGP 56.50 through the central bank's December 17 meeting (on track)
- judged wrong with no lesson yet: Egypt Aluminium returns to EGP 335–345 by end of December  <- write its `lesson`
    Views: nothing to change.

## Fair value
- Changed since the last run: ORWE +77% -> +66% (medium -> medium); CSAG +30% -> +24% (low -> medium); GBCO +9% -> +21% (medium -> medium); PHAR -3% -> -1% (low -> medium); EGCH -18% -> -13% (medium -> low); TMGH -8% -> -19% (low -> medium); CCAP new at -59%; BTFH -72% -> -62% (low -> low); ARAB -66% -> -64% (medium -> low).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.3, +112%), MASR (P/E 4.4, +82%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, QNBE, MTIE, MHOT, ZMID, AMIA, BINV.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-10. Open each story before using it.
## COMI  (8 leads)
- Wed 09 Dec | الجريدة العقارية | قرض السيارة من البنك التجاري الدولي CIB.. تمويل 100% وتقسيط حتى 96 شهرًا
  https://www.aleqaria.com.eg/post/details/361451/قرض-السيارة-من-البنك-التجاري-الدولي-cib..-تمويل-100-وتقسيط-حتى-96-شهرًا
  > يبحث الراغبون في شراء السيارات الجديدة عن برامج التمويل المصرفي التي تتيح امتلاك سيارة دون الحاجة إلى دفع مقدم، مع إمكانية سداد قيمتها على أقساط شهرية مريحة.
- Wed 09 Dec | شبكة تواصل الإخبارية | بقيمة 366.06 مليون جنيه.. البنك التجاري الدولي CIB يهيمن على تداولات القطاع بنسبة 67% بنهاية جلسة الأربعاء
  https://twaslnews1.twaslnews.com/9205950/
  (page: did not load (403))
- Wed 09 Dec | مباشر | العنوان : البنك التجاري الدولي ? مصر (سي اي بي CIB) (COMI.CA) توزيع نقدىاسم الشركة : البنك التجاري الدولي ? مصر (سي اي بي CIB)كود الترقيم ا | مباشر
  https://www.mubasher.info/news/eg/now/announcements/4120337/العنوان-البنك-التجاري-الدولي-مصر-سي-اي-بي-CIB-COMI-CA-توزيع-نقدىاسم-الشركة-البنك-التجاري-الدولي-مصر-سي-اي-بي-CIB-كود-الترقيم-ا
  > العنوان : البنك التجاري الدولي ? مصر (سي اي بي CIB) (COMI.CA) توزيع نقدى اسم الشركة : البنك التجاري الدولي ? مصر (سي اي بي CIB) كود الترقيم الدولي : EGS60121C018 كود رويترز : COMI.CA مضمون الاعلان : إيماء إلى الخطاب الوارد بتاريخ 17/03/2026 من شركة البنك التجاري الدولي ? مصر (سي اي بي CIB)
## TMGH  (8 leads)
- Wed 09 Dec | نيوز رووم | «طلعت مصطفى» تراهن على 3 ملايين سائح سنويًا.. توسع فندقي إلى 5 آلاف غرفة
  https://www.newsroom.info/493730
  > «طلعت مصطفى» تراهن على 3 ملايين سائح سنويًا.. توسع فندقي إلى 5 آلاف غرفة
- Wed 09 Dec | جريدة المال | عمر طلعت مصطفى: «سباين» مشروع متعدد الاستخدامات بمدينتي يستهدف جذب الاستثمارات والسياح
  https://almalnews.com/2152632/عمر-طلعت-مصطفى-«سباين»-مشروع-متعدد-الاستخدامات/
  > قال عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، إن مشروع «سباين» (Spine) بمدينة مدينتي في شرق القاهرة يستهدف تطوير منطقة استثمارية متكاملة متعددة الاستخدامات، تجمع بين الأنشطة السكنية والتجارية والإدارية والترفيهية، مستفيدًا من الموقع الاستراتيجي للمشروع وامتداده عبر المدينة.
- Wed 09 Dec | جريدة المال | عمر هشام طلعت مصطفى: والدي يتمتع بطموح بلا سقف ويهتم بأدق تفاصيل المشروعات مهما بلغت قيمتها
  https://almalnews.com/2152633/عمر-هشام-طلعت-مصطفى-والدي-يتمتع-بطموح/
  > أكد عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، أن أبرز ما يميز والده هشام طلعت مصطفى هو امتلاكه طموحًا بلا سقف، إلى جانب اهتمامه الشديد بأدق تفاصيل المشروعات، مهما بلغت أحجام استثماراتها.
- Wed 09 Dec | جريدة المال | عمر هشام طلعت مصطفى: الانتماء لعائلة كبيرة يفرض مسؤولية وضغوطًا نفسية لإثبات الذات
  https://almalnews.com/2152626/عمر-هشام-طلعت-مصطفى-الانتماء-لعائلة-كبيرة/
  > أكد عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، أن الانتماء إلى عائلة تحمل اسمًا بارزًا في قطاع الأعمال، يمثل سلاحًا ذا حدين، إذ يفرض على الفرد مسؤولية مضاعفة وضغوطًا نفسية كبيرة لإثبات قدراته وتحقيق إضافة حقيقية، بعيدًا عن الاعتماد على اسم العائلة.
- Tue 08 Dec | جريدة المال | «طلعت مصطفى»: دراسات الجدوى والأبحاث تحدد مواقع وأنشطة المراكز التجارية بمدينتي
  https://almalnews.com/2152628/«طلعت-مصطفى»-دراسات-الجدوى-والأبحاث-تحدد-مواقع/
- Tue 08 Dec | جريدة المال | عمر هشام طلعت مصطفى: الإيرادات المتكررة تمثل 40% من إجمالي إيرادات المجموعة
  https://almalnews.com/2152629/عمر-هشام-طلعت-مصطفى-الإيرادات-المتكررة-تمثل/
- Tue 08 Dec | مباشر | طلعت مصطفى (TMGH) - التحليل الأساسي | مباشر
  https://www.mubasher.info/markets/EGX/stocks/TMGH/fundamental-analysis
- Tue 08 Dec | مباشر | طلعت مصطفى (TMGH) - حركة السعر | مباشر
  https://www.mubasher.info/markets/EGX/stocks/TMGH/price-movement
## ETEL  (8 leads)
- Thu 10 Dec | اليوم السابع | المصرية للاتصالات تعين كريم عيد نائبًا للرئيس التنفيذى للشئون التجارية ومحمد سامي للموارد البشرية
  https://www.youm7.com/story/2026/12/10/المصرية-للاتصالات-تعين-كريم-عيد-نائبًا-للرئيس-التنفيذى-للشئون-التجارية/7649918
  > وافق مجلس إدارة الشركة المصرية للاتصالات على تعيين كريم عيد يوسف كامل نائبًا للرئيس التنفيذي للشئون التجارية للأفراد، ومحمد أحمد سامي نائبًا للرئيس التنفيذي للموارد البشرية، اعتبارًا من 17 يناير 2027، وذلك خلال اجتماعه المنعقد في 9 ديسمبر الجاري.
- Thu 10 Dec | القاهرة 24 | المصرية للاتصالات تعين نائبين للرئيس التنفيذي وتستبدل مراقب حساباتها لعام 2026
  https://www.cairo24.com/2544323
  > المصرية للاتصالات تعين نائبين للرئيس التنفيذي وتستبدل مراقب حساباتها لعام 2026
- Thu 10 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات» تعين نائبين جديدين للرئيس التنفيذي للشؤون التجارية للأفراد والموارد البشرية
  https://fintechgate.net/259741
  > تغييرات جديدة بالإدارة التنفيذية للشركة «المصرية للاتصالات» تعين «كريم يوسف» و«محمد سامي» نائبين للرئيس التنفيذي للشؤون التجارية للأفراد والموارد البشرية وافق مجلس إدارة الشركة المصرية للاتصالات على تعيين قيادتين جديدتين بالإدارة التنفيذية للشركة، لتولي مهام الشؤون التجارية للأفراد والموارد البشرية، اعتبارًا من 17 يناير 2027. [Figures on the page: consolidated; nine months. Check which one each figure is.]
- Thu 10 Dec | شبكة تواصل الإخبارية | المصرية للاتصالات تعين نائبين للرئيس التنفيذي.. كريم عيد للشئون التجارية للأفراد ومحمد سامي للموارد البشرية
  https://twaslnews1.twaslnews.com/9251126/
  (page: did not load (403))
- Thu 10 Dec | https://www.youlyou.com/ | المصرية للاتصالات تعين نائبين للرئيس التنفيذي وتغيير مراقب الحسابات
  https://www.youlyou.com/114078
- Thu 10 Dec | مباشر | المصرية للاتصالات تعين نائبين للرئيس التنفيذي وتعتمد مراقب حسابات جديداً
  https://www.mubasher.info/news/21592167/المصرية-للاتصالات-تعين-نائبين-للرئيس-التنفيذي-وتعتمد-مراقب-حسابات-جديدا
- Wed 09 Dec | شبكة تواصل الإخبارية | «المصرية للاتصالات» تراهن على الكابلات البحرية لتعزيز موقع مصر كممر عالمي للبيانات
  https://twaslnews1.twaslnews.com/9220227/
- Wed 09 Dec | مقالات نيوز - | الكابلات البحرية.. رهان المصرية للاتصالات على نمو الإيرادات وتعزيز قيمة السهم
  https://ar.mqalat.nl/58728/
## PHDC  (8 leads)
- Thu 10 Dec | أموال الغد | «بالم هيلز للتمور» تستهدف رفع إنتاجها إلى 10 آلاف طن بحلول 2030 والتوسع في السوق البرازيلي
  https://amwalalghad.com/2026/12/10/بالم-هيلز-للتمور-تستهدف-رفع-إنتاجها/
  > قال المهندس إيهاب طاهر أحمد هلال، رئيس مجلس إدارة شركة «تمور بالم هيلز»، إن الشركة تستهدف زيادة إنتاجها من التمور إلى 10 آلاف طن سنويًا بحلول عام 2030، مقابل 2500 طن خلال 2026، في إطار استكمال التوسعات الزراعية بمزرعتها في الواحات البحرية.
- Tue 08 Dec | آراب فاينانس | بالم هيلز للتعليم ترفع نسبتها في تعليم لخدمات الإدارة إلى 32.61%
  https://www.arabfinance.com/ar/news/21096
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | https://www.youlyou.com/ | بالم هيلز للتعمير تعتزم تخفيض رأس المال المصدر لنحو 5.68 مليار جنيه
  https://www.youlyou.com/112824
  > 1- بالم هيلز تقترح تخفيض رأس المال المصدر من 5.719 مليار إلى 5.686 مليار جنيه. 2- التخفيض يستهدف إعدام 16.934 مليون سهم خزينة. 3- القيمة الاسمية للأسهم المقرر إعدامها تبلغ 33.868 مليون جنيه. 4- مجلس الإدارة وافق على تعديل المادتين 6 و7 من النظام الأساسي. [Figures on the page: nine months; attributable to shareholders. Check which one each figure is.]
## SWDY  (6 leads)
- Wed 09 Dec | IndexBox | ElSewedy Electric Launches First Locally Made 220 kV Cable Accessories in MEA - News and Statistics
  https://www.indexbox.io/blog/elsewedy-electric-becomes-first-in-middle-east-and-africa-to-develop-locally-manufactured-220-kv-high-voltage-cable-accessories/
  > ElSewedy Electric Becomes First in Middle East and Africa to Develop Locally Manufactured 220 kV High-Voltage Cable Accessories ElSewedy Electric has become the first company in the Middle East and Africa to develop locally manufactured high-voltage cable accessory systems rated up to 220 kV, according to TradeArabia News Service.
- Wed 09 Dec | TradeArabia | ElSewedy Electric expands Saudi footprint with 220 kV cable systems
  https://www.tradearabia.com/News/491056/ElSewedy-Electric-expands-Saudi-footprint-with-220-kV-cable-systems
  > ElSewedy Electric has become the first company in the Middle East and Africa to develop ocally high-voltage cable accessory systems rated up to 220 kV, marking a step forward in its manufacturing capabilities as it expands its energy and infrastructure solutions portfolio in Saudi Arabia.
- Wed 09 Dec | Billionaires.Africa | Egyptian tycoon Ahmed ElSewedy's group signs phosphate deal for $500 million fertilizer plant
  https://www.billionaires.africa/2026/12/09/egyptian-tycoon-ahmed-elsewedys-group-signs-phosphate-deal-for-500-million-fertilizer-plant/
  > Elsewedy Capital Investment Group, the investment arm of Egyptian tycoon Ahmed El-Sewedy's family, signed an agreement with two state mining bodies and the International Finance Corp. to supply phosphate rock to a planned $500 million fertilizer plant in the Suez Canal Economic Zone.
## ORAS  (8 leads)
- Wed 09 Dec | نيوز رووم | «أوراسكوم كونستراكشون» تفاوض عملاءها بالخليج للحصول على تعويضات استثنائية.. ومصر تستهدف طرح 10 شركات بالبورصة في 2027
  https://newsroom.info/493728
  > «أوراسكوم كونستراكشون» تفاوض عملاءها بالخليج للحصول على تعويضات استثنائية.. ومصر تستهدف طرح 10 شركات بالبورصة في 2027
- Wed 09 Dec | ايكونومي بلس | خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. خاص: التضخم في مصر.. استقرار أم ارتفاع؟
  https://www.economyplusme.com/ar/news/34725
  > خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. مصر تخطط لطرح 10 شركات بالبورصة المصرية خلال 2027 "المالية" تسعى لجمع 44 مليار جنيه من إصلاحات تسعير المعاملات والضرائب الدولية "البترول" تسند 27 قطاعًا للتنقيب عن الذهب والفوسفات إلى 11 شركة [Figures on the page: unaudited or preliminary; first half; one quarter. Check which one each figure is.]
- Wed 09 Dec | Wisevoter | Orascom Construction Distributes 97.2 Million New Shares to OCI Shareholders After Abu Dhabi Listing
  https://wisevoter.com/world/2026/12/09/orascom-construction-distributes-new-shares-oci
  > Orascom Construction Distributes 97.2 Million New Shares to OCI Shareholders After Abu Dhabi Listing Shares for investors who have not completed the required documentation remain with the Abu Dhabi Central Securities Depository until those procedures are finished. 8, 2026, 7:35 p.m.
- Tue 08 Dec | مباشر | أوراسكوم كونستراكشون (ORAS) - التحليل الأساسي | مباشر
  https://www.mubasher.info/markets/EGX/stocks/ORAS/fundamental-analysis
  (page: only 6 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | شبكة تواصل الإخبارية | مباشر | "أوراسكوم كونستراكشون" تبدأ توزيع أسهم اندماج "OCI" اليوم
  https://twaslnews1.twaslnews.com/9126944/
- Tue 08 Dec | ايكونومي بلس | خاص - "أوراسكوم كونستراكشون" تتفاوض مع عملائها في الخليج لتعويض زيادة تكاليف الشحن والتأمين
  https://economyplusme.com/ar/news/34715
- Tue 08 Dec | Forbes Middle East | Orascom Construction Distributes 97.2M Shares To OCI Investors
  https://www.forbesmiddleeast.com/money/markets/orascom-construction-distributes-972m-shares-to-oci-investors
- Tue 08 Dec | آراب فاينانس | Orascom Construction lists 97.2M new shares on ADX, EGX following OCI combination
  https://www.arabfinance.com/en/news/newdetails/orascom-construction-lists-97-2m-new-shares-on-adx-egx-following-oci-combination
## FWRY  (8 leads)
- Wed 09 Dec | المصري اليوم | فوري تعتزم مضاعفة رأسمالها المصدر والمدفوع.. والرقابة المالية تقر الإجراءات
  https://www.almasryalyoum.com/news/details/4433520
  > فوري تعتزم مضاعفة رأسمالها المصدر والمدفوع.. والرقابة المالية تقر الإجراءات
- Wed 09 Dec | آراب فاينانس | سعر سهم فوري لتكنولوجيا البنوك والمدفوعات الالكترونية (FWRY) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/fwry
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | مجلة البوصلة الاقتصادية | الرقابة المالية توافق على زيادة رأس مال "فوري" عبر توزيع أسهم مجانية
  https://alboslanews.com/أسواق-مال/الرقابة-المالية-توافق-على-زيادة-رأس-مال-فوري-عبر-توزيع-أسهم-مجانية-432244
  > الرقابة المالية توافق على زيادة رأس مال "فوري" عبر توزيع أسهم مجانية الأربعاء 09 ديسمبر 2026 -10:14 [Figures on the page: standalone; consolidated; nine months. Check which one each figure is.]
## ABUK  (6 leads)
- Wed 09 Dec | https://www.youlyou.com/ | أبو قير للأسمدة تنتهي من صيانة وتحديث معدات مصنع أبوقير 2 وتعيد تشغيله
  https://www.youlyou.com/113706
  > 1- أبو قير للأسمدة تنتهي من صيانة وتحديث المعدات الأساسية بمصنع أبوقير 2 وتعيد تشغيله بكفاءة أعلى 2- الشركة تستهدف رفع كفاءة التشغيل واستدامة الإنتاج وزيادة الاستفادة من أصولها الإنتاجية 3- صافي أرباح أبو قير للأسمدة المجمعة يرتفع 103% إلى 12.97 مليار جنيه خلال أول 9 شهور من 2026 [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
- Wed 09 Dec | شبكة تواصل الإخبارية | "أبوقير للأسمدة" تعلن عودة أحد مصنعها للعمل
  https://twaslnews1.twaslnews.com/9205118/
  (page: did not load (403))
- Wed 09 Dec | مصر تايمز | أبوقير للأسمدة تعلن الانتهاء من صيانة وتحديث معدات مصنع «أبوقير 2»
  https://www.masrtimes.com/787022
  > أبوقير للأسمدة تعلن الانتهاء من صيانة وتحديث معدات مصنع «أبوقير 2» أعلنت شركة أبو قير للأسمدة والصناعات الكيماوية الانتهاء بنجاح من أعمال الصيانة الدورية واستبدال وتحديث بعض المعدات الأساسية بمصنع أبو قير 2، وإعادة تشغيله وعودته إلى الإنتاج بكفاءة تشغيلية أعلى. صيانة وتحديث معدات مصنع «أبوقير 2»
## HRHO  (8 leads)
- Wed 09 Dec | بوابة الفجر | إي إف چي هيرميس تنجح في إتمام طرح «مصر لتأمينات الحياة» بقيمة 9.6 مليار جنيه.. الأكبر في تاريخ قطاع التأمين بالبورصة المصرية
  https://www.elfagr.org/5331271
  (page: did not load (403))
- Wed 09 Dec | آراب فاينانس | EFG Holding teams up with Raid AI to combat deepfake threats
  https://www.arabfinance.com/en/news/newdetails/efg-holding-team-up-with-raid-ai-to-combat-deepfake-threats
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | جريدة المال | شركة «Dsquares» تستهدف طرح 30% من أسهمها بالبورصة المصرية خلال 2027.. وتكليف «إي إف جي هيرميس» مستشارًا
  https://almalnews.com/2152835/شركة-«Dsquares»-تستهدف-طرح-30-من-أسهمها/
  > تستهدف شركة «Dsquares»، المتخصصة في حلول وبرامج الولاء، طرح نحو 30% من أسهمها في البورصة المصرية، خلال النصف الثاني من عام 2027، مع تكليف شركة «إي إف جي هيرميس» مستشارًا للعملية، وبدء استكمال التجهيزات اللازمة للقيد والطرح.
## CLHO  (5 leads)
- Thu 10 Dec | اليوم السابع | صفقات الكبار بالبورصة.. مبيعات في كليوباترا وCIB وشراء في أبوقير والنساجون
  https://www.youm7.com/story/2026/12/10/صفقات-الكبار-بالبورصة-مبيعات-في-كليوباترا-وCIB-وشراء-في-أبوقير/7649940
  > سجلت تعاملات الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم بالبورصة المصرية خلال جلسة تداول أمس الأربعاء، تنفيذ 26 عملية على أسهم 17 شركة، تضمنت 9 عمليات شراء بإجمالي 8.085 مليون سهم، مقابل 17 عملية بيع بإجمالي 1.225 مليون سهم، وفقًا لبيانات التعاملات المعلنة.
- Tue 08 Dec | شبكة تواصل الإخبارية | أرباح "مستشفى كليوباترا" تتراجع 23% خلال 9 أشهر رغم نمو الإيرادات | مباشر
  https://twaslnews1.twaslnews.com/9141465/
  (page: did not load (403))
- Mon 07 Dec | شبكة تواصل الإخبارية | أرباح “كليوباترا” تتراجع 22% إلى 647.7 مليون جنيه خلال 9 أشهر
  https://twaslnews1.twaslnews.com/9024402/
  (page: did not load (403))
## JUFO  (7 leads)
- Wed 09 Dec | موقع في الجامعة | من قاعات الدراسة لخطوط الإنتاج.. طلاب جامعة القاهرة الجديدة التكنولوجية في ضيافة جهينة
  https://filgamaa.com/من-قاعات-الدراسة-لخطوط-الإنتاج-طلاب-جا/
  > نظمت جامعة القاهرة الجديدة التكنولوجية زيارة تدريبية لطلاب الفرقتين الأولى والثالثة إلى مصنع جهينة بمدينة السادس من أكتوبر، في إطار حرص الجامعة على تعزيز الجانب العملي والتطبيقي لدى الطلاب، وتنمية مهاراتهم، وربط الدراسة الأكاديمية بمتطلبات سوق العمل. وجاءت الزيارة تحت رعاية الدكتور طارق عبد الملاك، رئيس الجامعة، والدكتور وليد الختام، عميد كلية تكنولوجيا الصناعة والطاقة.
- Wed 09 Dec | آراب فاينانس | سعر سهم جهينة للصناعات الغذائية (JUFO) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/jufo
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | اليوم السابع | وادى دجلة يتقدم على طلائع الجيش بهدف «جهينة» في الشوط الأول
  https://www.youm7.com/story/2026/12/8/وادى-دجلة-يتقدم-على-طلائع-الجيش-بهدف-«جهينة»-في-الشوط/7648101
  > أنتهى الشوط الأول بين وادي دجلة و طلائع الجيش، بالتعادل الإيجابي 1-1، في المباراة التي تجمع الفريقين، اليوم، الثلاثاء، ضمن منافسات الجولة العاشرة من بطولة الدوري الممتاز. وجاء هدف دجلة في الدقيقة 11عن طريق محمد سعيد جهينة، بينما جاء تعادل الطلائع عن طريق إسلام محارب فى الدقيقة الثانية من الوقت المحتسب بدل الضائع.
## MFPC  (8 leads)
- Wed 09 Dec | آراب فاينانس | موبكو: خطة صيانة للمصانع لحين تحسين ظروف التشغيل
  https://www.arabfinance.com/ar/news/25837
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | مقالات نيوز - | نعيم والأهلي فاروس: دمج أبو قير وموبكو يجمع أكبر منتجي الأسمدة.. وتسعير الغاز والتنفيذ يحسمان المشهد
  https://ar.mqalat.nl/55818/
  (page: only 51 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | ad-hoc-news.de | Abu Qir Fertilizers stock faces preliminary MOPCO merger study
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-faces-preliminary-mopco-merger-study/70658787
  > Egypt is studying a possible combination of Abu Qir Fertilizers and Misr Fertilizers Production Company, known as MOPCO, after comments by Assistant Prime Minister Hashem El-Sayed on December 1. Ahram Online reported the development on December 2.
- Tue 08 Dec | مباشر | موبكو (MFPC) - التحليل الأساسي | مباشر
  https://www.mubasher.info/markets/EGX/stocks/MFPC/fundamental-analysis
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | شبكة تواصل الإخبارية | مباشر | هاني جنينة: دمج "موبكو" و"أبوقير للأسمدة" قد يخفض تكلفة دعم الصناعة
  https://twaslnews1.twaslnews.com/9131597/
- Tue 08 Dec | عالم المال | استثمارات سعودية وإماراتية تقترب من 44% في موبكو وأبو قير.. من يرسم خريطة الكيان الجديد؟
  https://alamalmal.net/article/945278/استثمارات-سعودية-وإماراتية-تقترب-من-44-في
- Tue 08 Dec | مباشر | العنوان : مصر لإنتاج الأسمدة - موبكو (MFPC.CA) - مرفق القوائم المالية عن الفترة المالية المنتهية في 30/09/2026 - باللغة الانجليزيةاسم الشركة: مص
  https://www.mubasher.info/news/eg/now/announcements/4197024/العنوان-مصر-لإنتاج-الأسمدة-موبكو-MFPC-CA-مرفق-القوائم-المالية-عن-الفترة-المالية-المنتهية-في-30-09-2026-باللغة-الانجليزيةاسم-الشركة-مص
- Mon 07 Dec | مباشر | هاني جنينة: دمج "موبكو" و"أبوقير للأسمدة" قد يخفض تكلفة دعم الصناعة
  https://www.mubasher.info/news/21591578/هاني-جنينة-دمج-موبكو-و-أبوقير-للأسمدة-قد-يخفض-تكلفة-دعم-الصناعة
## EAST  (3 leads)
- Thu 10 Dec | شبكة تواصل الإخبارية | عرض إماراتي لتطوير أرض الشرقية للدخان بالجيزة.. صفقة مرتقبة لاستغلال مقر الشركة القديم
  https://twaslnews1.twaslnews.com/9244163/
  (page: did not load (403))
- Tue 08 Dec | بوابة بلوم | الشرقية إيسترن تتلقى عرضًا إماراتيًا لتطوير أرض المقر القديم بالجيزة
  https://bloom-gate.com/النشرة-العقارية/الشرقية-للدخان-تتلقى-عرضًا-إماراتيًا/
  > الشرقية للدخان تدرس العروض المقدمة على أصول الشركة تدرس الشركة الشرقية إيسترن كومباني «الشرقية للدخان» العروض المقدمة للاستفادة من أصولها العقارية غير المستغلة، في إطار خطتها لتعظيم العائد من ممتلكاتها وتحسين كفاءة استخدام مواردها، بحسب مصدر مطلع على الملف تحدث لـ«بلوم».
- Tue 08 Dec | آراب فاينانس | الشرقية للدخان تعلن تعليق خطط إنتاج التبغ المسخن
  https://www.arabfinance.com/ar/news/5188
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFIH  (8 leads)
- Thu 10 Dec | بوابة مولانا | التخطيط تبحث مع «إي فاينانس» تطوير «شارك» والخريطة التفاعلية للمشروعات
  https://mwlana.com/details/480505/
  > بحث الدكتور أحمد رستم وزير التخطيط والتنمية الاقتصادية مع شركة «إي فاينانس» سبل توظيف الحلول الرقمية في متابعة الاستثمارات العامة وتطوير الخدمات. وحضر الاجتماع إبراهيم سرحان رئيس مجلس الإدارة والعضو المنتدب للشركة وداليا مصطفى القائم بأعمال نائب رئيس مجلس الإدارة والعضو المنتدب لبنك الاستثمار القومي، وذلك في إطار متابعة تكليفات منتدى مصر 2026.
- Thu 10 Dec | جريدة البورصة | «التخطيط» تستهدف توظيف «إي فاينانس» في تطوير خريطة المشروعات القومية
  https://alborsaanews.com/2026/12/10/2012624
  > بحث أحمد رستم، وزير التخطيط والتنمية الاقتصادية، مع مسؤولي شركة «إي فاينانس» للاستثمارات المالية والرقمية، سبل توظيف الحلول الرقمية في تطوير الخدمات الحكومية ورفع كفاءتها، ودعم القطاعات الاقتصادية ذات الأولوية، وذلك في إطار متابعة تكليفات منتدى مصر 2026.
- Thu 10 Dec | www.mltzm.com | وزير التخطيط يلتقي إي فاينانس لدعم 4 قطاعات اقتصادية وتعزيز الشركات الناشئة
  https://www.mltzm.com/23197
  > وزير التخطيط يلتقي إي فاينانس لدعم 4 قطاعات اقتصادية وتعزيز الشركات الناشئة أكد الدكتور أحمد رستم، وزير التخطيط والتنمية الاقتصادية، ضرورة التركيز على أربعة قطاعات رئيسية لدعم النمو الاقتصادي، وهي: الزراعة، الصناعة، السياحة، والاتصالات وتكنولوجيا المعلومات.
## EMFD  (4 leads)
- Wed 09 Dec | آراب فاينانس | سعر سهم إعمار مصر للتنمية (EMFD) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/emfd
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | مباشر | إعمار مصر (EMFD) - حركة السعر | مباشر
  https://www.mubasher.info/markets/EGX/stocks/EMFD/price-movement
  (page: only 5 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | مباشر | إعمار مصر (EMFD) - التحليل الأساسي | مباشر
  https://www.mubasher.info/markets/EGX/stocks/EMFD/fundamental-analysis
  (page: only 5 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | مباشر | إعمار مصر (EMFD) - التحليل الفني | مباشر
  https://www.mubasher.info/markets/EGX/stocks/EMFD/technical-analysis
  (page: only 5 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Wed 09 Dec | شبكة تواصل الإخبارية | بنك القاهرة يرفع العائد على حساب «ميجا توفير» إلى 18.75% سنويًا
  https://twaslnews1.twaslnews.com/9218021/
  (page: did not load (403))
- Wed 09 Dec | مباشر | تغيرات إدارية بشركة بنك القاهرة عمان - الأردن | مباشر
  https://www.mubasher.info/news/jo/now/announcements/1137199/تغيرات-إدارية-بشركة-بنك-القاهرة-عمان-الأردن
  (page: only 20 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | مباشر | بنك القاهرة عمان - الأردن (CABK) - التحليل الأساسي | مباشر
  https://www.mubasher.info/markets/ASE/stocks/CABK/fundamental-analysis
  (page: only 6 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EGAL  (2 leads)
- Thu 10 Dec | أقرأ 24 | أرباح مصر للألومنيوم 2026: 15.49 مليار جنيه وخطة توسعة 300 ألف طن
  https://iqraa24.com/106446/egyptalum-2026-profits-expansion-300k-tons/
  > الخلاصة في سطر: حققت شركة مصر للألومنيوم إيرادات 53.137 مليار جنيه وصافي أرباح 15.491 مليار جنيه في العام المالي 2025-2026، وتخطط لإضافة 300 ألف طن لطاقتها الإنتاجية بالتعاون مع شركة «ترافيجورا» في مجمع نجع حمادي، ورفع صادراتها من نحو 650 مليون دولار إلى مليار دولار. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Thu 10 Dec | اليوم السابع | مصر للألومنيوم تستهدف إضافة 300 ألف طن للإنتاج.. وخطة لرفع الصادرات إلى مليار دولار
  https://www.youm7.com/story/2026/12/10/مصر-للألومنيوم-تستهدف-إضافة-300-ألف-طن-للإنتاج-وخطة-لرفع/7648906
  > الشركة تحقق إيرادات 53.1 مليار جنيه وأرباحًا بقيمة 15.49 مليار جنيه.. وتخطط للتوسع في الفويل وأقراص الألومنيوم والطاقة المتجددة
## AMOC  (4 leads)
- Wed 09 Dec | مباشر | أموك (AMOC) - حركة السعر | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/price-movement
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | آراب فاينانس | أموك تضاعف أرباحها وتحقق 3.474 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/أموك-تضاعف-أرباحها-وتحقق-3و474-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 07 Dec | عالم الطاقة | أموك تشارك مؤتمر المواد ببحث علمي حول استرجاع المعادن وخفض البصمة الكربونية بالصناعات البترولية
  https://www.alamaltaqa.com/52401
  > أموك تشارك مؤتمر المواد ببحث علمي حول استرجاع المعادن وخفض البصمة الكربونية بالصناعات البترولية في إطار حرصها على دعم البحث العلمي وتطبيق مفاهيم الاستدامة في الصناعة البترولية شاركت شركة الإسكندرية للزيوت المعدنية «أموك» في فعاليات المؤتمر العربي الدولي السادس والعشرين لعلوم المواد والذي استضافته جامعة الإسكندرية خلال الفترة من 6 إلى 8 ديسمبر 2026.
## SKPC  (2 leads)
- Wed 09 Dec | Oil & Gas Middle East | Sidi Kerir restart due in 2-3 days
  https://www.oilandgasmiddleeast.com/news/sidi-kerir-saudi-loadings-resume
  (page: did not load (405))
- Tue 08 Dec | Yakın Doğu Haber | The Saudi regime returns to oil loadings from Sidi Kerir Port · Near East News
  https://ydh.com.tr/en/d/48385/the-saudi-regime-returns-to-oil-loadings-from-sidi-kerir-port
  > The Saudi regime returns to oil loadings from Sidi Kerir Port The Saudi regime's resumption of crude oil loadings from Sidi Kerir Port in Egypt, a key hub for oil shipments to Europe, may ease the supply shortage faced by European refineries.
## EFID  (8 leads)
- Tue 08 Dec | آراب فاينانس | إيديتا تقرر تعديل موعد صرف القسط الثاني من توزيع الكوبون المجاني
  https://www.arabfinance.com/ar/news/27679
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 08 Dec | مقالات نيوز - | أسعار الأسهم القيادية بالبورصة اليوم.. صعود إيديتا وإيسترن كومباني وطلعت مصطفى
  https://ar.mqalat.nl/53126/
  > 1- إيديتا تتصدر الأسهم القيادية الصاعدة بارتفاع 2.93% إلى 21.41 جنيه 2- أموك تسجل أكبر تراجع بين الأسهم القيادية بنسبة 4.01% إلى 11.50 جنيه 3- طلعت مصطفى تتصدر قيم التداول بنحو 615.1 مليون جنيه 4- القلعة للاستثمارات المالية تتصدر كميات التداول بنحو 57.99 مليون سهم 5- أبوقير للأسمدة تتراجع 3.64% لتغلق عند 68.25 جنيه
- Tue 08 Dec | أصول مصر | بعد 9 سنوات من الشراكة.. «إيديتا» ترفع حصتها بالمغرب إلى 99%
  https://www.osoulmisrmagazine.com/454368
  > بعد 9 سنوات من الشراكة.. «إيديتا» ترفع حصتها بالمغرب إلى 99% عززت شركة إيديتا للصناعات الغذائية استثماراتها في السوق المغربية، بعدما استحوذت من خلال إحدى شركاتها التابعة على حصة مجموعة «ديسلوج» المغربية في شركة إيديتا للصناعات الغذائية المغرب، والبالغة 20.35%، لترتفع ملكية المجموعة في الشركة التابعة إلى 99.02%. شراكة بدأت في 2017
## AAPL  (8 leads)
- Thu 10 Dec | Phemex | Apple Stock After the Fed Hike: Earnings, Rates and Options Context
  https://phemex.com/blogs/apple-stock-after-fed-hike-options-volume-2026
  > Market and development context as of December 10, 2026. Apple’s latest earnings and the December 9 Fed hike affect different sides of its valuation. The Fed raised the federal funds target range by 25 basis points to 4.00%–4.25%. There is no fixed AAPL price response to a 25-basis-point hike.
- Wed 09 Dec | TradingView | A $2 Billion Reason Why Apple Stock In Focus Today
  https://www.tradingview.com/news/gurufocus:71922a831094b:0-a-2-billion-reason-why-apple-stock-in-focus-today/
  > A $2 Billion Reason Why Apple Stock In Focus Today Apple AAPL is fighting one of the largest antitrust penalties Brussels has handed out, and its lawyers made the case in a Luxembourg courtroom on Wednesday, according to a court hearing before the European Union's General Court.
- Wed 09 Dec | The Globe and Mail | Apple Rose Nearly 30% in 2026. Can It Repeat in 2027?
  https://www.theglobeandmail.com/investing/markets/stocks/AAPL/pressreleases/9212207/apple-rose-nearly-30-in-2026-can-it-repeat-in-2027/
  > - Apple's stock price has uncoupled from its business performance. - Wall Street analysts expect poor revenue growth from Apple next year.
## MSFT  (8 leads)
- Thu 10 Dec | Investing.com Canada | Micron Tech, Microsoft among market cap stock movers on Wednesday By Investing.com
  https://ca.investing.com/news/stock-market-news/micron-tech-microsoft-among-market-cap-stock-movers-on-wednesday-93CH-5004986
  (page: did not load (403))
- Thu 10 Dec | Yahoo Finance | Microsoft Says Large Copilot Deployments Rose Eightfold as Companies Embrace AI
  https://finance.yahoo.com/technology/ai/articles/microsoft-says-large-copilot-deployments-001339261.html
  > - Interested in Microsoft Corporation? Here are five stocks we like better. - Large Copilot rollouts grew eightfold in the past 12 months, measured by deployments with at least 50,000 seats. Microsoft says usage intensity and customer satisfaction also increased, though enterprise AI adoption remains in its early stages.
- Wed 09 Dec | Yahoo Finance | Microsoft Security Shock Puts Check Point Stock In Focus
  https://finance.yahoo.com/markets/stocks/articles/microsoft-security-shock-puts-check-221100798.html
  > A single flaw in Microsoft's .NET Framework has just turned abstract cyber risk into front-page reality, with regulators urging "immediate action" and attackers already probing real systems. That kind of stress test can reshape how boards think about budgets, priorities, and which cybersecurity partners they trust.
- Wed 09 Dec | Quantisnow | MSFT: Microsoft Corporation filed SEC Form 8-K: Submission of Matters to a Vote of Security Holders
  https://www.quantisnow.com/insight/microsoft-corporation-filed-sec-form-8-k-submission-of-matters-to-6822569
  (page: did not load (403))
- Wed 09 Dec | Yahoo Finance | Microsoft (MSFT) Stock Dips While Market Gains: Key Facts
  https://finance.yahoo.com/markets/stocks/articles/microsoft-msft-stock-dips-while-214505207.html
- Wed 09 Dec | StockTitan | Microsoft (MSFT) shareholders voted on splitting the chair and CEO roles. Satya Nadella drew 95.46% support.
  https://www.stocktitan.net/sec-filings/MSFT/8-k-microsoft-corp-reports-material-event-f0f60bc145ac.html
- Wed 09 Dec | Crypto Briefing | Microsoft shares fall 4% in worst daily drop since June
  https://cryptobriefing.com/microsoft-shares-fall-worst-drop-since-june/
- Wed 09 Dec | PrimeXBT | Microsoft Shares Drop More Than 4% on Cybersecurity Fears and EU Cloud Ruling
  https://primexbt.com/news/microsoft-shares-drop-more-than-4-on-cybersecurity-fears-and-eu-cloud-ruling/
## NVDA  (8 leads)
- Thu 10 Dec | Investing.com | NVIDIA stock rating reiterated by Wells Fargo after 10-Q filing reveals export control review
  https://www.investing.com/news/analyst-ratings/nvidia-stock-rating-reiterated-by-wells-fargo-after-10q-filing-reveals-export-control-review-93CH-5078271
  (page: did not load (403))
- Thu 10 Dec | Al Jazeera | Nvidia cuts Jensen Huang’s pay to $1, warns of ‘material’ penalties risk
  https://www.aljazeera.com/economy/2026/12/10/nvidia-cuts-jensen-huangs-pay-to-1-warns-of-material-penalties-risk
  > Nvidia has revealed that it slashed CEO Jensen Huang’s salary to $1 after his reinstatement and acknowledged that it is “reasonably possible” it will face penalties for violating United States export controls.
- Thu 10 Dec | The Motley Fool | Billionaire Ray Dalio Trimmed Nvidia During the Sell-Off. Here's the AI Stock His Firm Bought Instead.
  https://www.fool.com/investing/2026/12/10/billionaire-ray-dalio-trimmed-nvidia-during-the-sell-off-here-s-the-ai-stock-his-firm-bought-instead/
  > By Micah Zimmerman – - Bridgewater's Q3 2026 13F, filed Nov. 16, shows the firm cut its Nvidia stake by about 30%. - The same filing shows Bridgewater increased its AppLovin stake by more than 360% to 683,040 shares worth about $198.4 million, alongside smaller increases in Qualcomm and Micron.
- Thu 10 Dec | Reuters | Takeaways from Nvidia's delayed quarterly filing and CEO pay cut
  https://www.reuters.com/legal/litigation/takeaways-nvidias-delayed-quarterly-filing-ceo-pay-cut-2026-12-10/
  (page: did not load (401))
- Thu 10 Dec | Reuters | Nvidia slashes Huang's salary to $1 as chipmaker details mounting legal woes
  https://www.reuters.com/world/china/nvidia-files-delayed-quarterly-report-governance-china-chip-scrutiny-mounts-2026-12-09/
- Thu 10 Dec | Investor's Business Daily | Dow Jones Futures Fall; Nvidia Files 10-Q, Broadcom Earnings Strong After Stocks Erase Fed Losses
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-nvidia-10-q-filing-broadcom-earnings-fed-rate-hikes/
- Thu 10 Dec | Benzinga | Nvidia Stock Will Slide Below Post-Jensen Huang Exit Lows? Crypto Bettors Are Wagering This Outcome
  https://www.benzinga.com/markets/prediction-markets/26/12/64021427/nvidia-stock-will-slide-below-post-jensen-huang-exit-lows-crypto-bettors-are-wagering-this-outcome
- Thu 10 Dec | BBC | Nvidia cuts Jensen Huang's pay to $1 and warns of potential fines after alleged China spy scandal
  https://www.bbc.com/news/articles/cw62pd2vdv0go
## AMZN  (8 leads)
- Thu 10 Dec | The Motley Fool | Is Buying Amazon Stock Now a Brilliant Move or a Disaster Waiting to Happen?
  https://www.fool.com/investing/2026/12/10/is-buying-amazon-stock-now-a-brilliant-move-or-a-disaster-waiting-to-happen/
  > By Will Healy – - Mass spending on its business has reversed its positive free cash flows and dramatically increased its debt. - Continued growth and a falling valuation could still make Amazon stock attractive to investors. Investing in Amazon (AMZN -0.72%) has become a more difficult decision in the current environment. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Thu 10 Dec | Yahoo Finance | Is Amazon Stock a Buy After AWS re:Invent?
  https://finance.yahoo.com/markets/stocks/articles/amazon-stock-buy-aws-invent-010202402.html
  > Amazon (NASDAQ:AMZN) had plenty to show off last week. Its cloud computing unit, Amazon Web Services (AWS), hosted its yearly re:Invent conference in Las Vegas, which ran Nov. 4, the conference's last day, at $254.52, compared with $254.12 the Friday before it began.
- Wed 09 Dec | TIKR.com | $1,000 in Amazon 10 Years Ago Is Worth $6,984 Today. $1,000 in the S&P 500? Just $3,324
  https://www.tikr.com/blog/1000-in-amazon-10-years-ago-is-worth-6859-today-1000-in-the-sp-500-just-3324?ref=tikrblog
  > - $1,000 put into Amazon at the Dec. 2, 2016 close is worth $6,984 today, against $3,324 in the S&P 500, both before dividends. - AWS and advertising built most of that run, lifting Amazon’s operating margin from 2.6% in 2022 to 11.2% in 2025.
## GOOGL  (8 leads)
- Thu 10 Dec | blockchain.news | Alphabet (GOOGL) Stock Price Prediction: $281 tests support as analysts still see upside to $392.67
  https://blockchain.news/news/20261210-price-prediction-googl-281-tests-support-as-analysts-still
  > Price action: a soft pullback, not a trend break yet Alphabet (Google) (GOOGL) finished at $281.04 after trading between $278.50 and $286.17, with the session volume coming in at $214.1 million on the Binance futures feed. That leaves the stock just under the $281.90 pivot and only slightly above immediate support at $277.64.
- Thu 10 Dec | Gotrade | Google Stock (GOOGL) Falls 0.7% to $282.54 (Dec 9)
  https://www.heygotrade.com/en/news/google-googl-stock-news-december-10-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Alphabet (GOOGL) fell 0.71% to $282.54 on December 9, 2026, while QQQ (Nasdaq-100 ETF) rose 0.61%. - FX Leaders tied the pressure to renewed tech selling and worries about AI spending, and no report reviewed named Alphabet news behind the drop.
- Thu 10 Dec | TIKR.com | Musk Jealous? He Calls YouTube “the Best Dataset” for AI Training. That’s Alphabet’s Edge as Grok Imagine Gains Traction
  https://www.tikr.com/blog/musk-jealous-he-calls-youtube-the-best-dataset-for-ai-training-thats-alphabets-edge-as-grok-imagine-gains-traction
  > - SpaceX’s Grok Imagine passed Google’s Veo 3.1 and Alibaba’s Wan v3.0 in videos generated on Vercel’s AI Gateway. - Days earlier, Elon Musk called YouTube “the best dataset” for AI. - YouTube’s video library gives Alphabet an edge in AI video that a single developer leaderboard doesn’t measure.
## META  (8 leads)
- Thu 10 Dec | MarketBeat | Rep. Maria Elvira Salazar Purchases Shares of Meta Platforms, Inc. (NASDAQ:META)
  https://www.marketbeat.com/instant-alerts/congress-rep-maria-elvira-salazar-purchases-shares-of-meta-platforms-inc-nasdaq-meta-2026-12-10/
  > Maria Elvira Salazar Purchases Shares of Meta Platforms, Inc. Maria Elvira Salazar purchased $1,001–$15,000 of Meta shares on November 5 in her UBS IRA account, according to a filing disclosed December 8. - Meta reported quarterly EPS of $7.40, beating the $6.54 analyst consensus, while revenue rose 26.1% year over year to $64.60 billion.
- Thu 10 Dec | Yahoo Finance | Agoda becomes first travel platform to seamlessly connect with Meta's Muse in Korea
  https://finance.yahoo.com/technology/ai/articles/agoda-becomes-first-travel-platform-020000384.html
  > SEOUL, South Korea, Dec. 10, 2026 /PRNewswire/ -- Digital travel platform Agoda is now available as a connector in Muse, Meta's personal AI agent that was launched in Korea today. Six in ten Korean travelers already use AI to plan their trips, according to Agoda's 2027 Asia Travel Pulse survey.
- Thu 10 Dec | BigGo Finance | BofA Backs Alphabet With $380 Target as Meta's Muse Downloads Accelerate
  https://finance.biggo.com/news/fde097d5-7f2f-453f-8557-6fd2ec5c1d0b
  > BofA Backs Alphabet With $380 Target as Meta's Muse Downloads Accelerate Bank of America Securities reiterated a buy rating on Alphabet Inc. (GOOGL) with a $380 price target in a Dec.
## TSLA  (8 leads)
- Thu 10 Dec | Yahoo Finance | Morgan Stanley Says SpaceX May Need $1T Lead For Tesla Merger Talks — Gary Black Sees ‘No Chance’ Musk Gives Up Shares
  https://finance.yahoo.com/markets/stocks/articles/morgan-stanley-says-spacex-may-074236427.html
  > Morgan Stanley Says SpaceX May Need $1T Lead For Tesla Merger Talks — Gary Black Sees ‘No Chance’ Musk Gives Up Shares - SpaceX's $490 billion lead over Tesla may need to reach $1 trillion before merger talks resume, Morgan Stanley's Adam Jonas said.
- Thu 10 Dec | Yahoo Finance | Deutsche Bank sees a SpaceX stock win in the dead Tesla deal
  https://finance.yahoo.com/markets/stocks/articles/deutsche-bank-sees-spacex-stock-050300623.html
  > The biggest deal in corporate history died over price. One of Wall Street's SpaceX bulls thinks that's good news for SpaceX shareholders. SpaceX (SPCX) and Tesla (TSLA) said Monday they had ended talks on a potential merger. Tesla said in its own filing that its special committee had been dissolved and its advisers' engagements ended.
- Thu 10 Dec | Gotrade | Tesla Stock (TSLA) Falls 4.3% After SpaceX Merger Talks End (Dec 9)
  https://www.heygotrade.com/en/news/tesla-tsla-stock-news-december-10-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Tesla (TSLA) fell 4.30% to $349.02 on December 9, 2026, its fourth straight losing session.
- Thu 10 Dec | TIKR.com | Tesla Falls 4% as Morgan Stanley Says SpaceX Merger Revival May Need a “$1T Market Cap Gap”
  https://www.tikr.com/blog/tesla-falls-4-as-morgan-stanley-says-spacex-merger-revival-may-need-a-1t-market-cap-gap
  > - Tesla fell 4% today after Morgan Stanley’s Adam Jonas wrote that SpaceX may need to be worth as much as $1 trillion more than Tesla before merger talks restart. - That gap was about $400 billion at the Dec. 8 close, so Tesla’s stock has to stand on its own.
- Thu 10 Dec | TIKR.com | Tesla Promised “More Parking Improvements Coming.” FSD 15.0.3 Is Raising the Bar
  https://www.tikr.com/blog/tesla-promised-more-parking-improvements-coming-fsd-15-0-3-is-raising-the-bar
- Thu 10 Dec | The Motley Fool | Here's What $5,000 in SpaceX and $5,000 in Tesla Could Be Worth by 2035
  https://www.fool.com/investing/2026/12/09/heres-what-5000-in-spacex-and-5000-in-tesla-could-be-worth-by-2035/
- Wed 09 Dec | Yahoo Finance | Prediction: Tesla Stock Will Do This in 2027 (Hint: It's Not About Cars)
  https://finance.yahoo.com/markets/stocks/articles/prediction-tesla-stock-2027-hint-224301357.html
- Wed 09 Dec | CEO Economy | SpaceX share lock-up expires, freeing Tesla's $2.9 billion stake as Starlink rattles rivals
  https://ceoeconomy.com/article/spacex-share-lock-up-expires-freeing-teslas-2-9-billion-stake-as-starl
## JPM  (8 leads)
- Thu 10 Dec | Investing.com UK | JPMorgan initiates Neogenomics stock with Overweight rating, $25 target By Investing.com
  https://uk.investing.com/news/stock-market-news/jpmorgan-initiates-neogenomics-stock-with-overweight-rating-25-target-93CH-5029005
  (page: did not load (403))
- Thu 10 Dec | KuCoin | JPMorgan Outlines AI-Related Utility Stock Selection Framework
  https://www.kucoin.com/news/flash/jpmorgan-outlines-ai-related-utility-stock-selection-framework
  > According to Zhitong Finance APP, volatility in AI and data centers continues, but power stocks have not moved in unison. Morgan’s North American Utilities Research team on December 9 [Figures on the page: consolidated; unaudited or preliminary; one quarter. Check which one each figure is.]
- Thu 10 Dec | Investing.com UK | JPMorgan downgrades Auna stock rating to Underweight on weak outlook By Investing.com
  https://uk.investing.com/news/stock-market-news/jpmorgan-downgrades-auna-stock-rating-to-underweight-on-weak-outlook-93CH-5028966
  (page: did not load (403))
## XOM  (8 leads)
- Thu 10 Dec | The Peninsula Qatar | Liwan, QTF announce winner of Qatar ExxonMobil Open poster design competition
  https://thepeninsulaqatar.com/article/10/12/2026/liwan-qtf-announce-winner-of-qatar-exxonmobil-open-poster-design-competition
  > Doha, Qatar: Liwan Design Studios and Labs, in partnership with the Qatar Tennis Federation (QTF), has announced Qatari architect and artist Maryam Al Mulla as the winner of the second edition of the Qatar ExxonMobil Open Poster Design Competition.
- Thu 10 Dec | teleSUR English | Venezuela Condemns ExxonMobil Expansion in Esequibo Waters
  https://www.telesurenglish.net/venezuela-exxonmobil-expansion-esequibo/
  (page: did not load (413))
- Thu 10 Dec | Demócrata | Venezuela denounces Guyana and ExxonMobil’s oil plans in waters "pending delimitation"
  https://www.democrata.es/en/international/venezuela-denounces-guyana-and-exxonmobil-s-oil-plans-in-waters-pending-delimitation/amp/
  (page: did not load (403))
## AVGO  (8 leads)
- Thu 10 Dec | AktienCheck.de | Broadcom Stock Analysis After Q4 Earnings: AI Now Drives 63% of Revenue – What the Numbers Say About Growth, Margins and Valuation
  https://aktiencheck.de/artikel/broadcom-stock-analysis-q4-2026-earnings-ai-revenue-margins-valuation
  > Broadcom is no longer a chipmaker with an AI business. It is an AI company with a software and chip business attached. That is the real message of its fiscal fourth-quarter results: of $35.4 billion in revenue, $22.3 billion came from AI semiconductors.
- Thu 10 Dec | Benzinga | Broadcom Applies Haircut to 2028 AI Data Center Outlook - Broadcom (NASDAQ:AVGO)
  https://www.benzinga.com/markets/earnings/26/12/64022811/broadcom-hock-tan-haircut-ai-demand-data-center-sites-come-online
  (page: did not load (403))
- Thu 10 Dec | marketscreener.com | Broadcom rides AI wave despite Wall Street blues
  https://www.marketscreener.com/news/broadcom-rides-ai-wave-despite-wall-street-blues-ce7850dbde88f32c
  (page: did not load (403))
## BRK.B  (8 leads)
- Thu 10 Dec | Fortune | Warren Buffett built a $1 trillion empire, but his career advice for young workers came down to 7 words
  https://fortune.com/2026/12/10/warren-buffett-career-advice-young-workers-heroes/
  > Warren Buffett spent six decades building Berkshire Hathaway into a conglomerate worth roughly $1 trillion, but some of his most durable advice had nothing to do with picking stocks.
- Thu 10 Dec | Imperial Valley Press Online | ONE CYR'S VIEW: Railroads and Warren Buffett
  https://www.ivpressonline.com/opinion/one-cyrs-view-railroads-and-warren-buffett/article_6bd74bf3-c7d6-4501-b5f0-737631c34db2.html
  > The passing of legendary investor Warren Buffett of Berkshire Hathaway is generating enormous tributes. They tend to summarize his career, with some mentioning partner Charlie Munger. A complementary approach is to focus on their largest purchase, Burlington Northern Santa Fe Railroad, valued at $44 billion, concluded in February 2010.
- Thu 10 Dec | VC Reporter | Purple is the New Party: A Buffett of wisdom
  https://www.vcreporter.com/opinion/purple-is-the-new-party-a-buffett-of-wisdom/article_fa3ba13c-07a8-4dfb-b984-2a2c011cbb46.html
  > The king is dead. The eighth richest man in the world, Warren Buffett, known as the “Oracle of Omaha,” passed away at the age of 96. He turned Berkshire Hathaway into a monster investment company, building brands like Coca-Cola into the cultural zeitgeist.
## WMT  (8 leads)
- Thu 10 Dec | Kalkine Media | How Did Walmart (NASDAQ:WMT) Grow Revenue and eCommerce Last Quarter?
  https://kalkinemedia.com/us/stocks/bluechip/how-did-walmart-nasdaqwmt-grow-revenue-and-ecommerce-last-quarter
  > - Total revenue reached a stated amount, up a stated percentage, or a percentage given in the release in constant currency. - Global eCommerce grew a stated percentage, global advertising rose a percentage given in the release and global membership fee revenue climbed a stated percentage.
- Thu 10 Dec | Barron's | Revisiting Former Stock Picks Walmart, Armstrong World Industries, and Atlanta Braves Holdings
  https://www.barrons.com/articles/revisiting-stock-picks-armstrong-atlanta-braves-walmart-a827e699
  (page: did not load (401))
- Thu 10 Dec | Quantisnow | Does the Walmart order show up in Symbotic's backlog before my patience runs out?
  https://www.quantisnow.com/desk/sarah-mcallister/sarah-does-the-walmart-order-show-up-in-symbotic-s-2026-12-10
  (page: did not load (403))
## V  (8 leads)
- Thu 10 Dec | ad-hoc-news.de | Visa stock slips 0.34% to EUR 403.03 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/visa-stock-slips-0-34-prozent-to-eur-403-03-before-xetra/70662299
  > Visa connects consumers, merchants and financial institutions through a global payments network. On Xetra, the stock closed at EUR 404.40 on Wednesday, December 9, 2026. Visa payments network in focus
- Thu 10 Dec | www.marketscreener.com | Visa Inc. Receives Shareholder Proposal from The Heritage Foundation
  https://www.marketscreener.com/news/visa-inc-receives-shareholder-proposal-from-the-heritage-foundation-ce7850dbdf80fe25
  (page: did not load (403))
- Wed 09 Dec | Yahoo Finance | Here’s Why Visa is Among the Stocks Billionaire Seth Klarman Trusts With Nearly His Entire 13F Portfolio
  https://finance.yahoo.com/markets/stocks/articles/why-visa-among-stocks-billionaire-230123255.html
  > We just published the list of the 77% Conviction: The 10 Stocks Billionaire Seth Klarman Trusts With Nearly His Entire 13F Portfolio and Visa Inc. (NYSE:V) ranked 8th on this list. The billionaire co-founded Baupost Group in 1982 and is best known for his value-investing philosophy, which he outlines in his book Margin of Safety. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
## ORCL  (8 leads)
- Thu 10 Dec | The Globe and Mail | Analysts Have Conflicting Sentiments on These Technology Companies: Accenture (ACN) and Oracle (ORCL)
  https://www.theglobeandmail.com/investing/markets/stocks/ORCL-N/pressreleases/9217887/analysts-have-conflicting-sentiments-on-these-technology-companies-accenture-acn-and-oracle-orcl/
  > Analysts Have Conflicting Sentiments on These Technology Companies: Accenture (ACN) and Oracle (ORCL) Analysts have been eager to weigh in on the Technology sector with new ratings on Accenture (ACN) and Oracle (ORCL). In a report released today, Bryan Bergin from TD Cowen maintained a Hold rating on Accenture, with a price target of $230.00.
- Thu 10 Dec | Yahoo Finance | Oracle (ORCL) Stock Sees Modest Fair Value Cut As Analysts Weigh AI Demand And Costs
  https://finance.yahoo.com/technology/ai/articles/oracle-orcl-stock-sees-modest-031237997.html
  > Oracle's updated analyst model now assigns a fair value estimate of US$233.06, slightly below the prior estimate of US$237.97. This change aligns with recent research that balances optimism about AI infrastructure demand, funding progress and data center expansion with concerns about valuation pressure, higher financing costs and a sizable capital program.
- Thu 10 Dec | TIKR.com | Oracle’s Forward P/E Is 11x, 47% Below Its 5-Year Average of 21x. Is the Discount Earned?
  https://www.tikr.com/blog/oracles-forward-p-e-is-11x-46-below-its-5-year-average-of-21x-is-the-discount-earned
  > - Oracle trades at 11x forward earnings, 47% below its 5-year average of 21x. - Analysts expect normalized EPS of $11.06 in fiscal 2028, as revenue nearly doubles from fiscal 2026 to $131.8 billion. - The discount looks largely earned, with OpenAI about half of Oracle’s backlog and $169.1 billion of debt including leases.
- Wed 09 Dec | Barchart.com | Why This Analyst Says Oracle Stock Is ‘Too Cheap to Ignore’ in December 2026
  https://www.barchart.com/story/news/9215268/why-this-analyst-says-oracle-stock-is-too-cheap-to-ignore-in-december-2026
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | Yahoo Finance | Oracle (ORCL) Rises Higher Than Market: Key Facts
  https://finance.yahoo.com/markets/stocks/articles/oracle-orcl-rises-higher-market-214503641.html
- Wed 09 Dec | Al Jazeera | Trump’s cyber chief pick bought Oracle shares before announcing $7bn deal
  https://www.aljazeera.com/video/newsfeed/2026/12/9/trumps-cyber-chief-pick-bought-oracle-shares-before-announcing-7bn-deal-2
- Wed 09 Dec | Yahoo Finance | Should Tyler Technologies Stock Holders Look At Oracle Instead?
  https://finance.yahoo.com/markets/stocks/articles/tyler-technologies-stock-holders-look-212253001.html
- Wed 09 Dec | TradingView | Oracle Gets a $150 Target the Market Isn't Buying
  https://www.tradingview.com/news/gurufocus:aca74525c094b:0-oracle-gets-a-150-target-the-market-isn-t-buying/
## COST  (8 leads)
- Thu 10 Dec | Howl.Link | Is Costco Stock A Buy Ahead Of Q1 Earnings? - TalkMarkets
  https://t.co/5aBO5TBVSj
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | Yahoo Finance | Costco (COST) Stock Sees Modest Fair Value Lift After Strong Q3 Sales Update
  https://finance.yahoo.com/markets/stocks/articles/costco-cost-stock-sees-modest-021016083.html
  > The updated valuation work on Costco Wholesale lifts the fair value estimate from about US$1,080.76 to roughly US$1,104.19, which matters if you are tracking the stock against fresh price targets.
- Thu 10 Dec | JournalArta | Costco (COST): Trading Scenario & Company Context
  https://journalarta.com/en/markets/research/us/2026-12-09-cost/
  > - Reward : risk - Costco (COST) is new on Today’s Idea, in Consumer Staples. The pivot is the next session’s open, near $1,081. - Invalidation at $1,049 is 3.0% below the pivot. Objective 1 at $1,130 is 4.5% above it, a 1.5 : 1 reward-to-risk reference. - Risk is rated 2/5 (Low).
## NFLX  (8 leads)
- Thu 10 Dec | SuaraGarut.ID | Ackman Adds Netflix Shares as Stock Falls 37 Percent
  https://suaragarut.id/en/ackman-buys-netflix-shares
  > Ackman Adds Netflix Shares as Stock Falls 37 Percent Netflix has attracted a new investment from billionaire investor Bill Ackman, whose hedge fund Pershing Square purchased shares in the streaming company in late September 2026.
- Thu 10 Dec | Yahoo Finance | Bill Ackman Recently Bought Netflix (NFLX) Stock. Should You?
  https://finance.yahoo.com/markets/stocks/articles/bill-ackman-recently-bought-netflix-055002168.html
  > In late September, Bill Ackman's hedge fund, Pershing Square, reported selling shares of a handful of companies, such as Microsoft and Amazon -- and buying shares of just three companies -- one of which was Netflix (NASDAQ:NFLX).
- Thu 10 Dec | TheStreet | Netflix CEO sees massive opportunity for growth, profits
  https://www.thestreet.com/investing/stocks/nflx-netflix-ceo-sarandos-sees-long-runway-for-double-digit-growth-margin-expansion
  (page: did not load (403))
## INTC  (8 leads)
- Thu 10 Dec | Investing.com Canada | Form 4 Intel Corporation For: 10 December By Investing.com
  https://ca.investing.com/news/stock-market-news/form-4-intel-corporation-for-10-december-93CH-5005879
  (page: did not load (403))
- Thu 10 Dec | FourWeekMBA | D.E. Shaw Ranks Alphabet 1st of 3,027; Intel Stake Up 120%
  https://fourweekmba.com/ai-de-shaw-ranks-alphabet-1st-of-3027-stocks-intel-stake-up-120/
  (page: did not load (403))
- Thu 10 Dec | Nasdaq | Intel Stock Has Been Cut in Half From a Record High for the 5th Time Since 1980. History Says How Long the Other 4 Comebacks Took.
  https://www.nasdaq.com/articles/intel-stock-has-been-cut-half-record-high-5th-time-1980-history-says-how-long-other-4
  (page: did not load (403))
- Thu 10 Dec | Pluang | Intel forecasts Q4 adjusted EPS at less than ha...
  https://pluang.com/en/news-feed/saham-intel-kembali-turun-separuh-dan-prospek-laba
  (page: did not load (403))
- Thu 10 Dec | FinanceFeeds | Intel Stock $55: INTC Eyes a 4th Straight Drop Before Fed
  https://financefeeds.com/intel-intc-stock-55-wednesday-fourth-straight-drop-before-fed-bull-60-bear-51/
- Thu 10 Dec | StockTitan | Intel's new AI card is designed for existing data centers, without special racks or cooling.
  https://www.stocktitan.net/news/INTC/intel-accelerates-open-infrastructure-for-the-agentic-ai-04kx5ns3ty5k.html
- Wed 09 Dec | MarketBeat | Intel (NASDAQ:INTC) Stock Jumps 4% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-stock-jumps-4-whats-next-2026-12-09/
- Wed 09 Dec | Investing.com India | Intel at Barclays tech conference: supply, AI demand drive outlook By Investing.com
  https://in.investing.com/news/stock-market-news/intel-at-barclays-tech-conference-supply-ai-demand-drive-outlook-93CH-5749627
## LLY  (8 leads)
- Thu 10 Dec | Yahoo Finance Australia | Eli Lilly and Company (LLY) Stock forecasts
  https://au.finance.yahoo.com/research/reports/MS_0P000001WJ_AnalystReport_1796745990000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | TIKR.com | Eli Lilly Is Up 43% in a Year. JPMorgan Sees Another 23%
  https://www.tikr.com/blog/eli-lilly-is-up-43-in-a-year-jpmorgan-sees-another-23?ref=yahoofinance&tlnk=yf-261209-rmqc98w5
  > - JPMorgan raised its Eli Lilly price target to $1,750 from $1,650, 23% above the current price, a day after Lilly’s Innovation Day. - Retatrutide, Lilly’s next obesity shot, beat Zepbound in a head-to-head Phase 3 trial, setting a new bar for Novo Nordisk’s next-generation drug.
- Wed 09 Dec | MarketWatch | Eli Lilly & Co. stock underperforms Wednesday when compared to competitors
  https://www.marketwatch.com/data-news/eli-lilly-co-stock-underperforms-wednesday-when-compared-to-competitors-76fcd948-a9a2042ec611
  (page: did not load (401))
Read 91 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN.
