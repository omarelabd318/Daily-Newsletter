# Desk brief, Saturday, December 12, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 23s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-11 (23.25); Treasury yields to 2026-12-11 (10-year 4.88%).
- **valuation**: ok in 22s (GitHub Actions). LLY: $1.29tn, P/E (last 12 months) 43.0, Forecast P/E (fiscal 2026) 38.5 (the four quarters to Sep 2026)
- **movers**: ok in 9s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-24 NVDA results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 46.6
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 16.7%, median P/E 10.1; cheapest AMOC +108%, MASR +99%, ORWE +83%; dearest BTFH -63%, ARAB -64%, LCSW -64%
- **views**: ok in 0s (GitHub Actions). 2026-12-05-nasdaq-lags-dow: on track -> open
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 138s (GitHub Actions). 
- **leads**: ok in 107s (GitHub Actions). 
- **sources**: english.mubasher.info: 6 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 12 needed a retry.

## Since the last desk (2026-12-10, closes as of 2026-12-09)
- EGX sessions to cover: 2026-12-10. Flows still missing for: 2026-12-10 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,725.20 (-0.44%); EGX70 EWI 17,062.70 (+0.27%); USD/EGP 54.24 (-0.16%); Gold 21K 5,940.00 (-0.75%); Brent 84.77 (-6.00%); S&P 500 7,066.17 (+0.28%); Nasdaq 23,587.96 (+1.09%); Bitcoin 47,700.00 (+2.39%)
- Since the last desk's closes (2026-12-09): USD/EGP +0.28%; Gold 21K +0.08%; Brent -6.47%; S&P 500 -2.63%; Nasdaq -1.82%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): AVGO +8.8%, META +5.9%, XOM -5.3%, NFLX +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - HRHO: No clear trend: 4.9% above its 50-day average and 0.3% below the 200-day; RSI 55, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 42, neither stretched nor washed out; the 50-day average crossed below the 200-day 5 sessions ago; momentum turned up today (MACD crossed its signal line).
    - AVGO: No clear trend: 4.8% above its 50-day average and 4.5% below the 200-day; RSI 57, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - JPM: Turning down: below both its 50-day average (8.2% under) and its 200-day (7.0% under), though the 50-day is still above the 200-day; RSI 30, neither stretched nor washed out.
    - V: In an uptrend: above its 50-day average, which is above the 200-day; RSI 55, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - XOM: Turning down: below both its 50-day average (9.6% under) and its 200-day (3.2% under), though the 50-day is still above the 200-day; RSI 30, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX GIHD (Gharbia Islamic Housing Development) +10.6%; EGX AMII (Arabian Metal Industries and Industrial Investments) +6.3%; EGX EPCO (Egypt for Poultry) +6.2%; EGX MTIE (MM Group for Industry & International Trade) +5.6%; EGX GOUR (Gourmet Egypt.Com Foods) +5.5%; EGX ELWA (Elwadi for International Investment & Development) -5.6%; US UAL (United Airlines Holdings) +10.8%; US SHOP (Shopify) +10.3%; US LSCC (Lattice Semiconductor) +9.0%; US RIVN (Rivian Automotive) +8.8%; US AVGO (Broadcom) +8.7%; US GME (GameStop) -17.6%; US DELL (Dell Technologies) -8.8%; US PFG (Principal Financial Group) -8.6%; US PR (Permian Resources) -8.3%; US APA (APA) -8.3%; US SKYD (Skydance) +7.4% on 2026-12-10 (missed: set us/missed/t=SKYD/why, source, url); US FRHC (Freedom Holding) +5.6% on 2026-12-10 (missed: set us/missed/t=FRHC/why, source, url); US TEM (Tempus AI) -12.4% on 2026-12-10 (missed: set us/missed/t=TEM/why, source, url); US CIEN (Ciena) -11.6% on 2026-12-10 (missed: set us/missed/t=CIEN/why, source, url); US URI (United Rentals) -10.2% on 2026-12-10 (missed: set us/missed/t=URI/why, source, url); US SYM (Symbotic) -10.2% on 2026-12-10 (missed: set us/missed/t=SYM/why, source, url); US NBIS (Nebius Group) -9.9% on 2026-12-10 (missed: set us/missed/t=NBIS/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-10 (TradingView's closes; Mubasher's list refused), 195 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (204)
US: 2026-12-11, 835 companies
US week and month: US companies worth $10bn or more (835)
EGX30 heatmap: 2026-12-10, 31 members
US heatmap: 2026-12-11, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-10
## GIHD +10.6%  Gharbia Islamic Housing Development
- no headlines found
## AMII +6.3%  Arabian Metal Industries and Industrial Investments
- no headlines found
## EPCO +6.2%  Egypt for Poultry
- no headlines found
## MTIE +5.6%  MM Group for Industry & International Trade
- no headlines found
## GOUR +5.5%  Gourmet Egypt.Com Foods
- no headlines found
## ELWA -5.6%  Elwadi for International Investment & Development
- no headlines found
## INFI -3.5%  Ismailia National Food Industries
- no headlines found
## ISPH -3.3%  Ibnsina Pharma
- no headlines found
## GTWL -3.2%  Golden Textiles & Clothes Wool
- Sat 12 Dec | TradingView | Book value per share of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/book-value-per-share/
- Fri 11 Dec | TradingView | Cash flow from operating activities of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-cash-flow/cash-f-operating-activities/
- Fri 11 Dec | TradingView | Diluted net income available to common stockholders of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-income-statement/diluted-net-income/
- Fri 11 Dec | TradingView | Taxes of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-income-statement/income-tax/
## UNIP -2.5%  Universal Co. for Paper & Packaging Materials-Unipack
- no headlines found

# US 2026-12-11
(then the movers of earlier sessions the desk did not cover: missed)
## UAL +10.8%  United Airlines Holdings
- Sat 12 Dec | Business Insider | United Airlines Holdings, Inc. Common Stock (UAL) Stock Price and Data
  https://www.businessinsider.com/markets/stocks/ual-stock
  (page: only 67 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 12 Dec | Yahoo Finance | United Airlines (UAL) Shares Are Flying High. Here’s Why
  https://finance.yahoo.com/markets/stocks/articles/united-airlines-ual-shares-flying-021415195.html
  > United Airlines Holdings Inc. (NASDAQ:UAL) is one of the 10 Stocks Showing Resilience in a Weak Market. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 11 Dec | GuruFocus | United Airlines Holdings Inc (UAL) Shares Surge 10.8% -- What GF Score of 84 Tells Investors
  https://www.gurufocus.com/news/9253492/united-airlines-holdings-inc-ual-shares-surge-108-what-gf-score-of-84-tells-investors
  (page: did not load (403))
- Fri 11 Dec | GuruFocus | United Airlines Holdings (UAL) Stock Valuation: Is the Airline Priced Right After a 10.81% Surge?
  https://www.gurufocus.com/news/9253364/united-airlines-holdings-ual-stock-valuation-is-the-airline-priced-right-after-a-1081-surge
  (page: did not load (403))
## SHOP +10.3%  Shopify
- Sat 12 Dec | ChartMill | Shopify (NASDAQ:SHOP): High-Growth Leadership and Momentum Fit CANSLIM Criteria
  https://www.chartmill.com/news/SHOP/Chartmill-59803-Shopify-NASDAQSHOP-High-Growth-Leadership-and-Momentum-Fit-CANSLIM-Criteria
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 12 Dec | Simply Wall St | Shopify (SHOP) Stock Looks Expensive As Its 110% Three Year Run Continues
  https://simplywall.st/stocks/us/software/nasdaq-shop/shopify/news/shopify-shop-stock-looks-expensive-as-its-110-three-year-run
  > Shopify has delivered a powerful share price run over the past few years, and a fresh wave of AI driven commerce headlines has pulled even more attention to the stock.
- Sat 12 Dec | Yahoo Finance | Shopify (SHOP) Just Scored a Major Win From These Twin Catalysts
  https://finance.yahoo.com/markets/stocks/articles/shopify-shop-just-scored-major-021909517.html
  > (NASDAQ:SHOP) is one of the 10 Stocks Showing Resilience in a Weak Market. Shopify grew its share price by 10.31 percent on Friday to close at $161.28 apiece after being named as one of JPMorgan's top picks for 2027, supported by Meta's ongoing global rollout of its AI agent Muse.
- Sat 12 Dec | Investing.com | Cathie Wood’s ARK buys X-Energy stock, sells Shopify
  https://www.investing.com/news/company-news/cathie-woods-ark-buys-xenergy-stock-sells-shopify-93CH-5083054
  (page: did not load (403))
## LSCC +9.0%  Lattice Semiconductor
- Sat 12 Dec | Kalkine Media | Esam Elashmawi Donates 2,700 Shares of Lattice Semiconductor Stock
  https://kalkinemedia.com/us/news/announcements/esam-elashmawi-donates-2700-shares-of-lattice-semiconductor-stock
  > Esam Elashmawi, Senior Vice President of Strategy and Marketing at Lattice Semiconductor Corp, submitted a Form 4 on December 11, 2026, reporting the gift transfer of 2,700 common shares on December 10, 2026. - Reporting individual: Esam Elashmawi, SVP of Strategy and Marketing at Lattice Semiconductor Corp NASDAQ:LSCC LSCC (NASDAQ:LSCC)
- Sat 12 Dec | Yahoo Finance | Lattice Semiconductor (LSCC) Is Leaving the Market Behind
  https://finance.yahoo.com/markets/stocks/articles/lattice-semiconductor-lscc-leaving-market-023022429.html
  > (NASDAQ:LSCC)is one of the 10 Stocks Showing Resilience in a Weak Market. Shares of Lattice Semiconductor grew by 8.98 percent on Friday to close as investors resumed buying positions after being identified as one of the key companies to benefit from the post-quantum cryptography (PQC) adoption.
- Sat 12 Dec | StockTitan | Lattice Semiconductor Elashmawi Gifts 2,700 Shares
  https://www.stocktitan.net/sec-filings/LSCC/form-4-lattice-semiconductor-corp-insider-trading-activity-9f4712af5116.html
  > Lattice Semiconductor Elashmawi Gifts 2,700 Shares Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale.
- Sat 12 Dec | Quantisnow | Lattice Wins 2026 Global Semiconductor Alliance Award
  https://www.quantisnow.com/insight/lattice-wins-2026-global-semiconductor-alliance-award-6826450
  (page: did not load (403))
## RIVN +8.8%  Rivian Automotive
- Sat 12 Dec | Yahoo Finance | Rivian Automotive (RIVN) Gets Double Win From Analysts, Investors
  https://finance.yahoo.com/markets/stocks/articles/rivian-automotive-rivn-gets-double-023248169.html
  > (NASDAQ:RIVN) is one of the 10 Stocks Showing Resilience in a Weak Market. Rivian Automotive grew its share price by 8.81 percent on Friday to close at $11.98 apiece, as investors followed Stifel's buy recommendation for its stock.
- Sat 12 Dec | Yahoo Finance | What Rivian Automotive Doubters Saw Before The Drop
  https://finance.yahoo.com/markets/stocks/articles/rivian-automotive-doubters-saw-drop-001338206.html
  > Volkswagen's decision to lift its Rivian Automotive stake to 15.9% with a fresh US$1b share purchase grabbed headlines and briefly reset expectations around the partnership. For Rivian Automotive shareholders, the loss from the start of the year was 38.3%, including dividends.
- Sat 12 Dec | GuruFocus | A Look at Rivian Automotive Inc (RIVN) After 8.8% Gain -- GF Value $15.21 vs Price $11.98
  https://www.gurufocus.com/news/9253550
  (page: did not load (403))
- Fri 11 Dec | MarketBeat | Rivian Automotive (NASDAQ:RIVN) Stock Price Up 8.8% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-rivian-automotive-nasdaq-rivn-stock-price-up-88-whats-next-2026-12-11/
  > Rivian Automotive (NASDAQ:RIVN) Stock Price Up 8.8% - What's Next? - Rivian shares rose 8.8% to $11.98 on Friday, with trading volume 39% above its daily average. - Uber’s planned $250 million investment will support Rivian’s D2 robotaxi development for Uber’s network.
## AVGO +8.7%  Broadcom
- Sat 12 Dec | Seeking Alpha | Broadcom: A Dividend Growth Machine Coming For Nvidia
  https://seekingalpha.com/article/4977343-broadcom-dividend-growth-machine-coming-for-nvidia
  > - Broadcom is a buy at 16.4 times forward non-GAAP earnings, offering AI infrastructure exposure without an exceptional valuation premium. - AVGO’s custom accelerators are gaining ground as major customers shift workloads from Nvidia GPUs; profitable infrastructure software diversifies semiconductor cyclicality.
- Sat 12 Dec | FourWeekMBA | Jane Street Ranks Nvidia 1st of 3,188 Stocks; Broadcom 7x
  https://fourweekmba.com/ai-jane-street-ranks-nvidia-1st-of-3188-stocks-broadcom-7x/
  (page: did not load (403))
- Sat 12 Dec | Yahoo Finance | Broadcom (AVGO) Shares Soar. Investors Cheer Over 3 Reasons
  https://finance.yahoo.com/markets/stocks/articles/broadcom-avgo-shares-soar-investors-023705008.html
  > (NASDAQ:AVGO) is one of the 10 Stocks Showing Resilience in a Weak Market.
- Fri 11 Dec | TIKR.com | Broadcom Soars 9% in Chip Rebound as Analyst Eyes Mystery Customer: “Perhaps the Fifth Is xAI”
  https://www.tikr.com/blog/broadcom-soars-9-in-chip-rebound-as-analyst-eyes-mystery-customer-perhaps-the-fifth-is-xai
  > - Broadcom rose 9% as chips rebounded, two days after reporting revenue up 97% to $35.4 billion. - Analysts at Susquehanna and JPMorgan think xAI may be the fifth AI lab buying Broadcom’s custom chips.
## GME -17.6%  GameStop
- Sat 12 Dec | Yahoo Finance | What Is GameStop (GME) Planning With 600 Million New Shares?
  https://finance.yahoo.com/markets/stocks/articles/gamestop-gme-planning-600-million-070830764.html
  > - GameStop (NYSE:GME) has filed to issue up to 600 million new shares to investors. - The retailer plans to use the proceeds to fund the cash portion of a proposed acquisition of eBay. - The prospective equity raise would significantly enlarge GameStop's share count and reshape its capital structure.
- Sat 12 Dec | The Business Times | Wall Street regulator rolls out changes to post-GameStop short-selling disclosure rules
  https://www.businesstimes.com.sg/companies-markets/wall-street-regulator-rolls-out-changes-post-gamestop-short-selling-disclosure-rules
  > Wall Street regulator rolls out changes to post-GameStop short-selling disclosure rules The changes would reduce the burdens associated with reporting securities loans
- Sat 12 Dec | Briefs Finance | GameStop Sells Entire Bitcoin Stake in Under 18 Months After Initial Purchase
  https://www.briefs.co/news/gamestop-sells-entire-bitcoin-stake-in-under-18-months-after/
  > Anthropic has gone public at a valuation of about $1.5 trillion, while Amazon went public in 1997 at around $440 million. Anthropic has about $33 billion in revenue this year and no profit, and investors are paying more than 40 times its sales, against about 3 times for Amazon.
- Fri 11 Dec | Briefs Finance | GameStop Sells All Bitcoin, Keeps Big Cash, eBay Stake
  https://www.briefs.co/news/gamestop-sells-329m-in-bitcoin-leaves-its-500m-treasury-behi/
  > Anthropic has gone public at a valuation of about $1.5 trillion, while Amazon went public in 1997 at around $440 million. Anthropic has about $33 billion in revenue this year and no profit, and investors are paying more than 40 times its sales, against about 3 times for Amazon.
## DELL -8.8%  Dell Technologies
- Fri 11 Dec | GuruFocus | Dell Technologies (DELL) Valuation: Is the Stock Fairly Priced After a 47% Decline?
  https://www.gurufocus.com/news/9253369/dell-technologies-dell-valuation-is-the-stock-fairly-priced-after-a-47-decline
  (page: did not load (403))
- Fri 11 Dec | GuruFocus | Dell Technologies Inc (DELL) Stock Down 8.8% but Still Overvalued -- GF Score: 84/100
  https://www.gurufocus.com/news/9253334/dell-technologies-inc-dell-stock-down-88-but-still-overvalued-gf-score-84100
  (page: did not load (403))
- Fri 11 Dec | Stocks Down Under | Dell (NYSE:DELL) Stock Plunges Nearly 9% as Nvidia’s New AI Chip Strategy Raises Server Demand Concerns
  https://stocksdownunder.com/dell-stock-plunges-nvidia-ai-chip-strategy/
  > Why Is Dell Stock Falling? Dell Technologies (NYSE:DELL) shares plunged 8.85% to close at US$300.80 on Friday, December 11, down US$29.19 from their previous closing price of US$329.99. The latest decline follows Thursday’s 6.79% sell-off, bringing the stock’s combined two-session loss to approximately 15%.
- Fri 11 Dec | MarketBeat | Dell Technologies (NYSE:DELL) Shares Down 8.9% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-dell-technologies-nyse-dell-shares-down-89-heres-why-2026-12-11/
  > Dell Technologies (NYSE:DELL) Shares Down 8.9% - Here's Why - Dell shares fell 8.9% to about $300.66 in heavy trading, with volume 73% above the average. - Investors were concerned after financing problems put an Nscale AI data-center project on hold, exposing Dell to potential delays and credit risk.
## PFG -8.6%  Principal Financial Group
- Sat 12 Dec | MarketBeat | Stock Traders Purchase Large Volume of Principal Financial Group Put Options (NASDAQ:PFG)
  https://www.marketbeat.com/instant-alerts/options-stock-traders-purchase-large-volume-of-principal-financial-group-put-options-nasdaq-pfg-2026-12-12/
  > Stock Traders Purchase Large Volume of Principal Financial Group Put Options (NASDAQ:PFG) - Bearish options activity surged: Traders bought 22,583 put options on Principal Financial Group, about 5,239% above typical volume, as the stock fell 8.6% to $89.64.
- Sat 12 Dec | Quantisnow | PFG: Principal Financial Group Inc filed SEC Form 8-K: Other Events, Financial Statements and Exhibits
  https://www.quantisnow.com/insight/principal-financial-group-inc-filed-sec-form-8-k-other-events-6826092
  (page: did not load (403))
- Sat 12 Dec | Simply Wall St | Principal Financial Group Stock And Retirement Providers Built For Recordkeeping Resilience
  https://simplywall.st/stocks/us/diversified-financials/nyse-voya/voya-financial/news/principal-financial-group-stock-and-retirement-providers-bui
  > A cyberattack that locks millions of Americans out of their retirement accounts hits more than Principal Financial Group. It exposes how dependent long term savings have become on a small group of recordkeepers and plan providers.
- Sat 12 Dec | Nasdaq | Principal Financial Group, Inc. Discloses Cybersecurity Incident and Response
  https://www.nasdaq.com/articles/principal-financial-group-inc-discloses-cybersecurity-incident-and-response
  (page: did not load (403))
## PR -8.3%  Permian Resources
- Sat 12 Dec | MarketBeat | Permian Resources (NYSE:PR) Raised to "Buy" at Wall Street Zen
  https://www.marketbeat.com/instant-alerts/analyst-permian-resources-nyse-pr-raised-to-buy-at-wall-street-zen-2026-12-12/
  > Permian Resources (NYSE:PR) Raised to "Buy" at Wall Street Zen - Wall Street Zen upgraded Permian Resources to “Buy” from “Hold.” Analyst sentiment is broadly positive, with a consensus “Buy” rating and an average price target of $27.11.
- Sat 12 Dec | GuruFocus | Permian Resources Corp (PR) Shares Fall 8.3% -- What GF Score of 81 Tells Investors
  https://www.gurufocus.com/news/9253566/permian-resources-corp-pr-shares-fall-83-what-gf-score-of-81-tells-investors
  (page: did not load (403))
- Fri 11 Dec | GuruFocus | Permian Resources (PR) Valuation: Is the Stock Modestly Overvalued?
  https://www.gurufocus.com/news/9253421/permian-resources-pr-valuation-is-the-stock-modestly-overvalued
  (page: did not load (403))
- Fri 11 Dec | Quiver Quantitative | Permian Resources slides as crude tumbles and energy stocks weaken
  https://www.quiverquant.com/news/Permian+Resources+slides+as+crude+tumbles+and+energy+stocks+weaken
  > Permian Resources Corporation (PR) is down 8.3% today. Here is some analysis on what might have caused this price movement. Permian Resources, AP News, Axios $PR insiders have traded $PR stock on the open market 3 times in the past 6 months.
## APA -8.3%  APA
- Sat 12 Dec | GuruFocus | APA Shares Drop 8% in Energy Selloff; Dividend and Guru Ownership in Focus
  https://www.gurufocus.com/news/9253704/apa-shares-drop-8-in-energy-selloff-dividend-and-guru-ownership-in-focus
  (page: did not load (403))
- Sat 12 Dec | GuruFocus | A Look at APA Corp (APA) After 8.3% Decline -- GF Value $29.66 vs Price $39.98
  https://www.gurufocus.com/news/9253601/a-look-at-apa-corp-apa-after-83-decline-gf-value-2966-vs-price-3998
  (page: did not load (403))
- Fri 11 Dec | MarketWatch | APA Corp. stock underperforms Friday when compared to competitors
  https://www.marketwatch.com/data-news/apa-corp-stock-underperforms-friday-when-compared-to-competitors-3a304914-e2006f2df86e
  (page: did not load (401))
- Fri 11 Dec | Quiver Quantitative | APA slides as oil prices tumble and energy stocks sell off
  https://www.quiverquant.com/news/APA+slides+as+oil+prices+tumble+and+energy+stocks+sell+off
  > APA Corporation (APA) is down 8.3% today. Here is some analysis on what might have caused this price movement. APA did not show an obvious company-specific negative announcement, so the move looks driven more by weaker commodity prices and sector sentiment than by a fresh corporate setback.
## SKYD +7.4%  Skydance  (missed session 2026-12-10)
- Sat 12 Dec | Investing.com | Skydance director Gerald Cardinale buys $11 million in stock
  https://www.investing.com/news/insider-trading-news/skydance-director-gerald-cardinale-buys-11-million-in-stock-93CH-5083339
  (page: did not load (403))
- Sat 12 Dec | MarketBeat | Insider Buying: Skydance (NYSE:SKYD) Director Purchases 1,702,189 Shares of Company Stock
  https://www.marketbeat.com/instant-alerts/insider-insider-buying-skydance-nyse-skyd-director-purchases-1702189-shares-of-company-stock-2026-12-11/
  > Insider Buying: Skydance (NYSE:SKYD) Director Purchases 1,702,189 Shares of Company Stock - Director Gerald Cardinale bought 1,702,189 Skydance shares at an average of $6.46, spending about $11.0 million. The purchase increased his direct ownership by 112.7% to 3,212,532 shares.
- Fri 11 Dec | MLQ.ai | Insider buys: Cardinale adds 1.7 million Skydance shares, Atlassian CEO buys
  https://mlq.ai/news/insider-buys-cardinale-adds-17-million-skydance-shares-atlassian-ceo-buys/
  (page: did not load (403))
- Fri 11 Dec | Pluang | Skydance rose 7.44% Thursday as director Gerry Cardinale disclosed a $9.84 million share purchase.
  https://pluang.com/en/news-feed/skydance-beli-saham-saat-harga-menguat
  (page: did not load (403))
## FRHC +5.6%  Freedom Holding  (missed session 2026-12-10)
- Sat 12 Dec | Benzinga | Freedom Finance Europe Operates as Usual, Freedom Holding Corp. CEO Says
  https://www.benzinga.com/content/64101633/freedom-finance-europe-operates-usual-freedom-holding-corp-ceo-says
  (page: did not load (403))
- Fri 11 Dec | Dailyhunt | Short Sellers Bet Against Freedom Holding Corp. Before SEC Lawsuit Became Public
  https://m.dailyhunt.in/news/india/english/analytics+insight-epaper-anycinst/short+sellers+bet+against+freedom+holding+corp+before+sec+lawsuit+became+public-newsid-n736523214?listname=topicsList&topic=for you&index=0&topicIndex=0
  > founder Timur Turlov is contesting the SEC's December 4 civil lawsuit. The company's shares fell 25.4% that day but recovered approximately 93% of their losses by December 8.
- Fri 11 Dec | Analytics Insight | Short Sellers Bet Against Freedom Holding Corp. Before SEC Lawsuit Became Public
  https://www.analyticsinsight.net/business/short-sellers-bet-against-freedom-holding-corp-before-sec-lawsuit-became-public
  > founder Timur Turlov is contesting the SEC’s December 4 civil lawsuit. The company’s shares fell 25.4% that day but recovered approximately 93% of their losses by December 8.
- Fri 11 Dec | FinanceFeeds | Freedom Holding and the SEC Lawsuit: Bearish Bets, Market Competition and Cyberattacks in Kazakhstan
  https://financefeeds.com/freedom-holding-sec-lawsuit-bearish-bets-kazakhstan-cyberattacks/
  > The civil lawsuit filed by the U.S. Securities and Exchange Commission (SEC) against Freedom Holding Corp. These developments come as Freedom Holding continues to expand its business in Kazakhstan, intensifying competition across several industries. On December 4, the U.S.
## TEM -12.4%  Tempus AI  (missed session 2026-12-10)
- Fri 11 Dec | Kalkine | Why Did Tempus AI (NASDAQ:TEM) Sink Without Any Corporate Trigger, and Did Rates Play the Main Part?
  https://kalkine.com.au/news/healthcare/why-did-tempus-ai-nasdaqtem-sink-without-any-corporate-trigger-and-did-rates-play-the-main-part
  (page: did not load (403))
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### COST
- COST: 8-K (results release) filed 2026-12-10: https://www.sec.gov/Archives/edgar/data/909832/000090983226000181/cost-20261210.htm
    Revenue, quarter to 2026-05-10 (10-Q filed 2026-06-03): $70.53bn; a year earlier $63.20bn (+11.6%)
    Net income, quarter to 2026-05-10 (10-Q filed 2026-06-03): $2.19bn; a year earlier $1.90bn (+15.2%)
    Diluted EPS, quarter to 2026-05-10 (10-Q filed 2026-06-03): $4.93; a year earlier $4.28 (+15.2%)
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: AVGO, NVDA, COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-14 META dividend
- 2026-12-14 ORCL results (expected)  <- write its preview

## Views
- due 2026-12-17: The one-year T-bill yield stays above 25% through the December 17 meeting (on track)
- due 2026-12-17: The dollar stays below EGP 56.50 through the central bank's December 17 meeting (on track)
    2026-12-05-nasdaq-lags-dow: on track -> open

## Fair value
- Changed since the last run: nothing by 10 points or more.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.2, +108%), MASR (P/E 4.4, +99%), ORWE (P/E 4.9, +83%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, QNBE, MHOT, MTIE, ZMID, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-12. Open each story before using it.
## COMI  (8 leads)
- Fri 11 Dec | بوابة المصرف | «التجاري الدولي» يتحدّى انكماش التداولات.. ويستحوذ على أكثر من نصف تعاملات قطاع البنوك | «قراءة تحليلية»
  https://www.almasraf.news/التجاري-الدولي-يتحدّى-انكماش-التدا/
  > رغم انكماش النشاط المالي للأسهم المصرفية بالبورصة المصرية، تكشف قراءة تحليلية لـ« بوابة المصرف » عن تعزيز سهم البنك التجاري الدولي – مصر CIB موقعه في قائمة الأسهم الأكثر تداولًا بالسوق الرئيسية، بعدما تقدم من المركز السابع إلى المركز الخامس خلال الأسبوع المنتهي الخميس 10 ديسمبر 2026، مسجلًا تداولات بقيمة 1.005 مليار جنيه، من خلال ... [Figures on the page: consolidated; unaudited or preliminary. Check which one each figure is.]
- Fri 11 Dec | اليوم السابع | عائد مقدم 40% وفائدة يومية 20.25%.. تفاصيل شهادات الادخار في CIB والأهلي ومصر
  https://www.youm7.com/story/2026/12/11/عائد-مقدم-40-وفائدة-يومية-20-25-تفاصيل-شهادات-الادخار/7651898
  > تتصدر شهادات الادخار ذات العوائد المرتفعة اهتمامات أصحاب المدخرات الباحثين عن أوعية مصرفية تضمن لهم عائدًا مناسبًا على أموالهم، خاصة مع طرح البنك التجاري الدولي مصر CIB مجموعة من الشهادات الجديدة لمدة 3 سنوات
- Fri 11 Dec | بوابة المصرف | صراع الـ40%.. CIB والمصرف المتحد يتنافسان على المدخرات و«بوابة المصرف» تكشف الفارق عند كسر الشهادة
  https://www.almasraf.news/صراع-الـ40-cib-والمصرف-المتحد-يتنافسان-على/
  > قبل ستة أيام من الاجتماع الأخير للبنك المركزي المصري في 2026، انتقلت المنافسة بين البنك التجاري الدولي CIB والمصرف المتحد على استقطاب المدخرات إلى جبهة العائد المقدم بنسبة 40% عن ثلاث سنوات. [Figures on the page: nine months; first half. Check which one each figure is.]
## TMGH  (7 leads)
- Sat 12 Dec | اكسبراس أف أم | حصلت شركة TMR (التابعة لمجموعة طلعت مصطفى المصرية) على حقوق الامتياز التجاري الحصري (Franchise) ل MarryBrown لتشغيل وتطوير العلامة في مصر فقط، مع خطة لافتتاح أكثر من 100 مطعم خلال 10 سنوات
  https://radioexpressfm.com/ar/podcast/حصلت-شركة-tmr-التابعة-لمجموعة-طلعت-مصطفى/
  > حصلت شركة TMR (التابعة لمجموعة طلعت مصطفى المصرية) على حقوق الامتياز التجاري الحصري (Franchise) ل MarryBrown لتشغيل وتطوير العلامة في مصر فقط، مع خطة لافتتاح أكثر من 100 مطعم خلال 10 سنوات
- Fri 11 Dec | مباشر | مجموعة طلعت مصطفى القابضة (TMGH) - الإدارة | مباشر
  https://www.mubasher.info/markets/EGX/stocks/TMGH/management
  (page: only 5 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | مباشر | مجموعة طلعت مصطفى القابضة (TMGH) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/EGX/stocks/TMGH/major-shareholders
  (page: only 5 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ETEL  (8 leads)
- Sat 12 Dec | شبكة تواصل الإخبارية | «المصرية للاتصالات» تعين كريم عيد ومحمد سامي نائبين للرئيس التنفيذي
  https://twaslnews1.twaslnews.com/9255069/
  (page: did not load (403))
- Fri 11 Dec | بالبلدي | عبد الواحد السيد: مسار تعرض لظلم تحكيمي أمام المصرية للاتصالات
  https://belbalady.net/7728362
  > أكد عبد الواحد السيد، مدير الكرة بنادي مسار، تعرض فريقه لظلم تحكيمي خلال مباراة اليوم أمام المصرية للاتصالات، مشيرًا إلى أن هذه ليست المرة الأولى، وسبق أن تكرر الأمر في مباراة كهرباء الإسماعيلية.
- Fri 11 Dec | بطولات | عبد الواحد السيد: مسار تعرض لظلم تحكيمي أمام المصرية للاتصالات.. ونرفض محاولات عرقلتنا
  https://www.btolat.com/news/417739
  (page: did not load (403))
- Fri 11 Dec | FilGoal | عبد الواحد السيد لـ في الجول: فريقي تعرض للظلم التحكيمي ضد المصرية للاتصالات
  https://www.filgoal.com/articles/543922/عبد-الواحد-السيد-لـ-في-الجول-فريقي-تعرض-للظلم-التحكيمي-ضد-المصرية-للاتصالات
  > هاجم عبد الواحد السيد مدير الكرة لمسار حكم مباراة فريقه ضد المصرية للاتصالات. وتعادل مسار ضد المصرية للاتصالات بهدف لكل فريق في المباراة التي جمعتهما في الجولة الـ 16 من دوري المحترفين.
- Fri 11 Dec | اليوم السابع | كيف انتقل كريم كامل من فودافون وأورنج إلى قيادة قطاع الأفراد بالمصرية للاتصالات؟
  https://www.youm7.com/story/2026/12/11/كيف-انتقل-كريم-كامل-من-فودافون-وأورنج-إلى-قيادة-قطاع/7651490
- Fri 11 Dec | Data Center Dynamics | Telecom Egypt launches new domestic subsea cable and cable landing station
  https://www.datacenterdynamics.com/en/news/telecom-egypt-launches-new-domestic-subsea-cable-and-cable-landing-station/
- Fri 11 Dec | شبكة تواصل الإخبارية | المصرية للاتصالات تعين نائبين للرئيس التنفيذي وتستبدل مراقب حساباتها لعام 2026
  https://twaslnews1.twaslnews.com/9251962/
- Thu 10 Dec | القاهرة 24 | المصرية للاتصالات تعين محمد سامي نائبًا للرئيس التنفيذي للموارد البشرية
  https://www.cairo24.com/2544713
## PHDC  (3 leads)
- Fri 11 Dec | كورة بلس | نشوى شرابي تتولى القيادة الفنية لـ بالم هيلز خلفًا للإسباني خوان فرنانديز
  https://koraplus.com/article/140679/نشوى-شرابي-تتولى-القيادة-الفنية-لـ-بالم-هيلز-خلفًا-للإسباني
  > نشوى شرابي تتولى القيادة الفنية لـ بالم هيلز خلفًا للإسباني خوان فرنانديز
- Thu 10 Dec | جريدة المال | بالم هيلز للتمور: 2500 طن إنتاج مستهدف في 2026.. وخطة لزيادته إلى 10 آلاف بحلول 2030
  https://almalnews.com/2153129/بالم-هيلز-للتمور-2500-طن-إنتاج-مستهدف/
  > تدرس شركة «بالم هيلز للتمور» دخول السوق البرازيلية، خلال الفترة المقبلة، مستفيدة من إعفاء التمور من الرسوم الجمركية هناك، بالتزامن مع تنفيذ خطة استثمارية لزيادة إنتاجها السنوي إلى 10 آلاف طن بحلول عام 2030، مقابل نحو 2500 طن مستهدفة خلال 2026.
- Wed 09 Dec | YouTube | شقتك استلام فوري بإطلالة مفتوحة على اللاندسكيب في (بالم هيلز الإسكندرية)
  https://youtu.be/7RdsS1qxB_4
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SWDY  (8 leads)
- Thu 10 Dec | جريدة كابيتال | «السويدي للتنمية الصناعية» استعرضت فرص الاستثمار في الأراضي الصناعية المرفَّقة ودور أكاديمية السويدي الفنية في تأهيل الكوادر الصناعية
  https://capitalnewseg.com/271361/
  (page: did not load (403))
- Thu 10 Dec | جريدة المال | السويدي تستقبل وفدًا تركيًا من 30 شركة لبحث إقامة مصانع جديدة بمصر
  https://almalnews.com/2153000/السويدي-تستقبل-وفدًا-تركيًا-من-30-شركة/
  > استضاف المهندس أحمد السويدي، الرئيس التنفيذي والعضو المنتدب لشركة السويدي إليكتريك، وفدًا يضم 30 ممثلًا عن شركات صناعية تركية، لبحث فرص إقامة مصانع جديدة في مصر، واستكشاف مجالات التعاون الصناعي وتوطين عدد من الصناعات، وذلك بحضور صالح موطلو شن، سفير تركيا لدى مصر، والمهندس محمد القماح، رئيس مجلس الإدارة والعضو المنتدب لشركة السويدي للتنمية الصناعية.
- Thu 10 Dec | شبكة تواصل الإخبارية | السويدي تستضيف وفدًا صناعيًا تركيًا لبحث إقامة مصانع جديدة في مصر بحضور السفير التركي
  https://twaslnews1.twaslnews.com/9270896/
  (page: did not load (403))
## ORAS  (8 leads)
- Thu 10 Dec | Smartkarma | Orascom Construction (ADX: ORAS). We set our Investibility Scoring at 6.6/10. Selective Accumulation
  https://www.smartkarma.com/insights/orascom-construction-adx-oras-we-set-our-investibility-scoring-at-6-6-10-selective-accumulation
  (page: did not load (403))
- Thu 10 Dec | ايكونومي بلس | خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. خاص: التضخم في مصر.. استقرار أم ارتفاع؟
  https://economyplusme.com/ar/news/34725
  > خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. مصر تخطط لطرح 10 شركات بالبورصة المصرية خلال 2027 "المالية" تسعى لجمع 44 مليار جنيه من إصلاحات تسعير المعاملات والضرائب الدولية "البترول" تسند 27 قطاعًا للتنقيب عن الذهب والفوسفات إلى 11 شركة [Figures on the page: unaudited or preliminary; first half; one quarter. Check which one each figure is.]
- Thu 10 Dec | Stibbe | Stibbe represented NNS on its public offer for OCI Global, facilitating the strategic combination between OCI and Orascom Construction
  https://www.stibbe.com/publications-and-insights/stibbe-represented-nns-on-its-public-offer-for-oci-global-facilitating
  (page read: it never names the company, so probably not about it: skip)
## FWRY  (8 leads)
- Fri 11 Dec | جريدة البلاد | قيمة تحويلات “فوري+” تقترب من المليار دينار في نوفمبر
  https://www.albiladpress.com/news/2026/6633/finance/1035930.html
  > قيمة تحويلات “فوري+” تقترب من المليار دينار في نوفمبر
- Fri 11 Dec | WEEX | ما هو Moonriver (MOVR)؟ سوق التداول الفوري على WEEX
  https://www.weex.com/ar/learn/articles/what-is-moonriver-movr-weex-spot-market-miq93fnv4uw99meyb5h6amfw
  > ما هو Moonriver (MOVR)؟ سوق التداول الفوري على WEEX أصبح Moonriver (MOVR) اليوم رمزًا من معيار ERC-20 على شبكة Base، وتذكر الصفحة الرسمية لـ Moonriver أن عنوان العقد هو 0x43fEB74608334DDa8c1a6500D185cFC3Ea962B83 (24 11/2026). أُدرج عقد دائم لـ MOVR/USDT على WEEX، كما يجري تداول MOVR/USDT في سوق التداول الفوري على WEEX؛
- Fri 11 Dec | WEEX | ما هي Onyxcoin (XCN)؟ الرمز الأصلي لشبكة Onyx والتداول الفوري على WEEX
  https://www.weex.com/ar/learn/articles/what-is-onyxcoin-xcn-the-native-token-of-the-onyx-network-and-weex-spot-id2ncrq905q4fvkkzfclkf96
  > ما هي Onyxcoin (XCN)؟ الرمز الأصلي لشبكة Onyx والتداول الفوري على WEEX Onyxcoin (XCN) هو الرمز الأصلي لشبكة Onyx: تذكر صفحة الرمز التابعة للمشروع بتاريخ 27 11/2026 أن كل معاملة على Onyx تُسدَّد باستخدام XCN، وأن حاملي الرمز يصوّتون على قرارات البروتوكول.
## ABUK  (3 leads)
- Thu 10 Dec | Egypt Oil & Gas | Abu Qir Fertilizers Boosts Abu Qir 2 Efficiency Amid Gas Supply Pressures
  https://egyptoil-gas.com/news/abu-qir-fertilizers-boosts-abu-qir-2-efficiency-amid-gas-supply-pressures/
  > Abu Qir Fertilizers and Chemical Industries Company has completed scheduled maintenance and upgrading of major equipment at its Abu Qir 2 plant, allowing the facility to resume production with higher operational efficiency, according to a disclosure submitted to the Egyptian Exchange (EGX).
- Wed 09 Dec | https://www.youlyou.com/ | أبو قير للأسمدة تنتهي من صيانة وتحديث معدات مصنع أبوقير 2 وتعيد تشغيله
  https://www.youlyou.com/113706
  > 1- أبو قير للأسمدة تنتهي من صيانة وتحديث المعدات الأساسية بمصنع أبوقير 2 وتعيد تشغيله بكفاءة أعلى 2- الشركة تستهدف رفع كفاءة التشغيل واستدامة الإنتاج وزيادة الاستفادة من أصولها الإنتاجية 3- صافي أرباح أبو قير للأسمدة المجمعة يرتفع 103% إلى 12.97 مليار جنيه خلال أول 9 شهور من 2026 [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
- Wed 09 Dec | شبكة تواصل الإخبارية | "أبوقير للأسمدة" تعلن عودة أحد مصنعها للعمل
  https://twaslnews1.twaslnews.com/9205118/
  (page: did not load (403))
## HRHO  (8 leads)
- Fri 11 Dec | عربي21 | التضخم يواصل صعوده بمصر.. "هيرميس" يتوقع بلوغه 16% خلال هذا الشهر
  https://arabi21.com/story/1808002/التضخم-يواصل-صعوده-بمصر-هيرميس-يتوقع-بلوغه-16-خلال-هذا-الشهر
  (page: did not load (403))
- Fri 11 Dec | EBC Financial Group | تقسيم إيصالات الإيداع الأمريكية لهيرميس 2026: نسبة 5 مقابل 1 وموعد التداول في 14 ديسمبر
  https://www.ebc.com/ar/forex/322491.html
  > يُتوقع أن تبدأ إيصالات الإيداع الأمريكية (ADR) لشركة هيرميس إنترناشونال (Hermès International) المتداولة في السوق الأمريكية (OTC: HESAY) التداول وفق التقسيم المعدل بنسبة 5 مقابل 1 يوم 14 ديسمبر 2026، ليبلغ سعرها النظري نحو 26.30 دولارًا استنادًا إلى إغلاق 10 ديسمبر عند 131.495 دولارًا. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Fri 11 Dec | أراجيك - Arageek | EFG Holding Taps Egypt’s Raid AI to Spot Deepfakes Across the Group
  https://www.arageek.com/en/efg-holding-taps-egypts-raid-ai-to-spot-deepfakes-across-the-group
  > - EFG Holding has partnered with Egyptian startup Raid AI on deepfake detection. - The system is scheduled to go live across the Group on 1 January 2027. - Raid AI is backed by Sanabil 500, Plug and Play, Maza Ventures and Mamba Ventures.
## CLHO  (1 leads)
- Thu 10 Dec | اليوم السابع | صفقات الكبار بالبورصة.. مبيعات في كليوباترا وCIB وشراء في أبوقير والنساجون
  https://www.youm7.com/story/2026/12/10/صفقات-الكبار-بالبورصة-مبيعات-في-كليوباترا-وCIB-وشراء-في-أبوقير/7649940
  > سجلت تعاملات الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم بالبورصة المصرية خلال جلسة تداول أمس الأربعاء، تنفيذ 26 عملية على أسهم 17 شركة، تضمنت 9 عمليات شراء بإجمالي 8.085 مليون سهم، مقابل 17 عملية بيع بإجمالي 1.225 مليون سهم، وفقًا لبيانات التعاملات المعلنة.
## JUFO  (5 leads)
- Fri 11 Dec | مباشر | جهينة للصناعات الغذائية ش م م (JUFO) - مقارنة الشركات | مباشر
  https://www.mubasher.info/markets/EGX/stocks/JUFO/companies-comparison
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | مباشر | جهينة للصناعات الغذائية ش م م (JUFO) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/JUFO/profile/reports
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | مباشر | جهينة للصناعات الغذائية ش م م (JUFO) - المساهمين | مباشر
  https://www.mubasher.info/markets/EGX/stocks/JUFO/stake-holders
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MFPC  (2 leads)
- Fri 11 Dec | مباشر | مصر لإنتاج الأسمدة ش م م (MFPC) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/EGX/stocks/MFPC/major-shareholders
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (4 leads)
- Sat 12 Dec | جريدة المال | الشرقية للدخان تتصدر الأسهم الأكثر تداولًا بالبورصة بقيمة 1.88 مليار جنيه خلال أسبوع
  https://almalnews.com/2153284/الشرقية-للدخان-تتصدر-الأسهم-الأكثر-تداولًا-بالبورصة/
  > تصدر سهم «الشرقية - إيسترن كومباني» قائمة الأسهم الأكثر نشاطًا من حيث قيمة التداول في السوق الرئيسي (بدون الصفقات) خلال تعاملات الأسبوع المنتهي، وسجل قيمة تداول بلغت 1.88 مليار جنيه بنسبة 6.1% من إجمالي التداول، بحجم تداول وصل إلى 55.96 مليون ورقة، وأغلق عند 33.81 جنيه مرتفعًا بنسبة 0.12%.
- Sat 12 Dec | مجلة البوصلة الاقتصادية | بـ 1.87 مليار جنيه.. سهم "الشرقية للدخان" الأكثر نشاطًا في البورصة خلال أسبوع
  https://www.alboslanews.com/أسواق-مال/بـ-187-مليار-جنيه-سهم-الشرقية-للدخان-الأكثر-نشاطًا-في-البورصة-خلال-أسبوع-432362
  > بـ 1.87 مليار جنيه.. سهم "الشرقية للدخان" الأكثر نشاطًا في البورصة خلال أسبوع السبت 12 ديسمبر 2026 -09:49
- Thu 10 Dec | موقع الصفحة الأولى | تسريب فاتورة بالشرقية للدخان تفيد استئجار سيارة بـ30 ألف دولار من أبوغالى تورز
  https://www.safha1.com/17389
  > لخدمة الرئيس التنفيذى والعضو المنتدب لايسترن كومبانى تسريب فاتورة بالشرقية للدخان تفيد استئجار سيارة بـ30 ألف دولار من أبوغالى تورز هزة قد تؤدى إلى تصديع مجلس غدارة الشركة الشرقية للدخان "إيسترن كومبانى" بعد تسريب مستندات تكشف تعامل الشركة بالعملة الاجنبية فى تأجير السيارات لقيادات الشركة.
## EFIH  (8 leads)
- Thu 10 Dec | مجلة البوصلة الاقتصادية | أرباح "إي فاينانس" تقفز إلى 2.6 مليار جنيه خلال 9 أشهر
  https://www.alboslanews.com/أسواق-مال/أرباح-إي-فاينانس-تقفز-إلى-26-مليار-جنيه-خلال-9-أشهر-430558
  > أرباح "إي فاينانس" تقفز إلى 2.6 مليار جنيه خلال 9 أشهر الخميس 12 نوفمبر 2026 -09:40 أظهرت القوائم المالية المجمعة لشركة إي فاينانس للاستثمارات المالية والرقمية، عن الـ 9 أشهر الأولى من عام 2026، صعودًا بالأرباح، مسجلة 2.62 مليار جنيه، مقابل أرباح بقيمة 1.87 مليار جنيه عن الـ 9 أشهر الأولى من عام 2025. [Figures on the page: standalone; consolidated; nine months; first half; attributable to shareholders. Check which one each figure is.]
- Thu 10 Dec | بوابة الأهرام | تنفيذًا لتكليفات منتدى مصر ..وزير التخطيط يبحث مع «إي فاينانس» دعم القطاعات ذات الأولوية وتوظيف الحلول الرقمية في تطوير الخدمات وتحسين كفاءتها
  https://gate.ahram.org.eg/Massai/News/6030769.aspx
  (page: did not load (403))
- Thu 10 Dec | اخبارك نت | وزير التخطيط يبحث مع «إي فاينانس» تطوير تطبيق «شارك» والخريطة التفاعلية للمشروعات التنموية | أموال الغد
  https://akhbarak.net/news/details/49599740/4/وزير-التخطيط-يبحث-مع-إي-فاينانس-تطوير-تطبيق-شارك-والخريطة-التفاعلية-للمشروعات-التنموية-أموال-الغد
  > بحث وزير التخطيط والتنمية الاقتصادية أحمد رستم مع شركة «إي فاينانس» للاستثمارات المالية والرقمية، آليات التعاون لتطوير وتحديث بيانات تطبيق «شارك»، وتحديث الخريطة المكانية والتفاعلية للمشروعات التنموية، بما يتيح للمواطنين متابعة الاستثمارات العامة المنفذة ومواقعها وتكاليفها في مختلف المحافظات.
## EMFD  (1 leads)
- Wed 09 Dec | آراب فاينانس | سعر سهم إعمار مصر للتنمية (EMFD) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/emfd
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Fri 11 Dec | مباشر | بنك القاهرة عمان - الأردن (CABK) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/ASE/stocks/CABK/major-shareholders
  (page: only 6 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | مباشر | بنك القاهرة (BQDC) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/EGX/stocks/BQDC/major-shareholders
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | فيتو | الخطوات والمستندات لفتح حساب وفر لذوي الهمم في بنك القاهرة
  https://www.vetogate.com/5788971
  > الخطوات والمستندات لفتح حساب وفر لذوي الهمم في بنك القاهرة تنتهي الثلاثاء المقبل فعاليات الشمول المالي بمناسبة اليوم العالمي لذوي الهمم تحت مظلة البنك المركزي المصري في بنك القاهرة. ويستفسر الكثير من عملاء بنك القاهرة عن خطوات فتح حساب وفر وكافة الحسابات خلال تلك الفترة والمستندات المطلوبة.
## EGAL  (2 leads)
- Thu 10 Dec | أقرأ 24 | أرباح مصر للألومنيوم 2026: 15.49 مليار جنيه وخطة توسعة 300 ألف طن
  https://iqraa24.com/106446/egyptalum-2026-profits-expansion-300k-tons/
  > الخلاصة في سطر: حققت شركة مصر للألومنيوم إيرادات 53.137 مليار جنيه وصافي أرباح 15.491 مليار جنيه في العام المالي 2025-2026، وتخطط لإضافة 300 ألف طن لطاقتها الإنتاجية بالتعاون مع شركة «ترافيجورا» في مجمع نجع حمادي، ورفع صادراتها من نحو 650 مليون دولار إلى مليار دولار. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Thu 10 Dec | اليوم السابع | مصر للألومنيوم تستهدف إضافة 300 ألف طن للإنتاج.. وخطة لرفع الصادرات إلى مليار دولار
  https://www.youm7.com/story/2026/12/10/مصر-للألومنيوم-تستهدف-إضافة-300-ألف-طن-للإنتاج-وخطة-لرفع/7648906
  > الشركة تحقق إيرادات 53.1 مليار جنيه وأرباحًا بقيمة 15.49 مليار جنيه.. وتخطط للتوسع في الفويل وأقراص الألومنيوم والطاقة المتجددة
## SKPC  (3 leads)
- Fri 11 Dec | Egypt Oil & Gas | Saudi Arabia Reportedly Resumes Oil Shipments from Egypt’s Sidi Kerir Port
  https://egyptoil-gas.com/news/saudi-arabia-reportedly-resumes-oil-shipments-from-egypts-sidi-kerir-port/
  > Saudi Arabia has resumed loading crude oil cargoes at Egypt’s Sidi Kerir terminal on the Mediterranean coast, a key export hub for shipments to Europe and the Americas, after operations were suspended in late November, Bloomberg reported.
- Fri 11 Dec | Wisevoter | Oil Tankers Resume Loading Crude at Egypt's Sidi Kerir Terminal
  https://wisevoter.com/world/2026/12/11/oil-tankers-resume-loading-sidi-kerir-egypt
  > Oil Tankers Resume Loading Crude at Egypt's Sidi Kerir Terminal Loading at the Mediterranean port, a key outlet for Saudi crude bound for Europe and the Americas, had been idle since late November. 11, 2026, 9:51 a.m. Oil tankers resumed loading crude at Egypt's Sidi Kerir oil terminal on the Mediterranean on Thursday, Dec.
- Wed 09 Dec | Oil & Gas Middle East | Sidi Kerir restart due in 2-3 days
  https://www.oilandgasmiddleeast.com/news/sidi-kerir-saudi-loadings-resume
  (page: did not load (405))
## EFID  (1 leads)
- Fri 11 Dec | آراب فاينانس | Edita mulls regional expansion plans, new investments
  https://www.arabfinance.com/en/news/21005
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AAPL  (8 leads)
- Sat 12 Dec | The Motley Fool | Apple Is Up 29% So Far This Year. Is It a Buy Heading Into 2027?
  https://www.fool.com/investing/2026/12/12/apple-is-up-29-this-year-is-it-a-buy-heading-into-2027/
  > By Chris Neiger – - Apple's capital expenditures declined in the first nine months of 2026, while its peers ramped up AI spending. - Apple's margins are declining as memory costs rise. - The company's stock is expensive right now, so investors should know they're paying a premium if they buy Apple.
- Fri 11 Dec | US News Money | Should You Buy Apple (AAPL) Stock?
  https://money.usnews.com/investing/articles/pros-and-cons-to-buying-apple-aapl-stock
  (page: did not load (TimeoutError))
- Fri 11 Dec | Yahoo Finance | Tim Cook and Seven Insiders Sold $167.5 Million in Apple Stock Amid Growing Industry Fears Cupertino Finally Lost Its Mojo in the AI Race
  https://finance.yahoo.com/markets/stocks/articles/tim-cook-seven-insiders-sold-175739583.html
  > - Tim Cook and seven Apple insiders dumped $168 million in stock since October without a single purchase, including over $70 million outside scheduled trading plans. - Apple's late-but-better playbook fails in AI, forcing it to license Google's Gemini for Siri while capital spending fell 29% and buybacks hit $86 billion.
## MSFT  (8 leads)
- Sat 12 Dec | TradingView | Key facts: IIS Patch; Tigress Lifts Target; Microsoft Shares Fall
  https://www.tradingview.com/news/tradingview:023428e98abe3:0-key-facts-iis-patch-tigress-lifts-target-microsoft-shares-fall/
  > Key facts: IIS Patch; Tigress Lifts Target; Microsoft Shares Fall Less than 1 min read - Microsoft (MSFT) issued an emergency patch for actively exploited IIS flaw CVE-2026-105519, which may expose data or enable server control. - Tigress Financial raised its Microsoft (MSFT) price target to $710 from $690, keeping a Buy rating.
- Sat 12 Dec | Seeking Alpha | Microsoft Is Under Attack From Alphabet And Anthropic (Rating Downgrade)
  https://seekingalpha.com/article/4977316-microsoft-is-under-attack-from-alphabet-and-anthropic
  (page: did not load (403))
- Sat 12 Dec | Investing.com Canada | Form 4 Microsoft Corporation: Hugh F. Johnston (Director) For: 10 December
  https://ca.investing.com/news/stock-market-news/form-4-microsoft-corporation-hugh-f-johnston-director-for-10-december-93CH-5010483
  (page: did not load (403))
## NVDA  (8 leads)
- Sat 12 Dec | Yahoo Finance | Nvidia Bull Says Huang’s Return Could Cement Company’s AI Lead Despite ‘Lapses In Judgment’ — ‘Jensen 2.0’
  https://finance.yahoo.com/markets/stocks/articles/nvidia-bull-says-huang-return-070937591.html
  > Nvidia Bull Says Huang’s Return Could Cement Company’s AI Lead Despite ‘Lapses In Judgment’ — ‘Jensen 2.0’ - Gerstner stressed that his earlier letter to Nvidia's board was not a demand to reinstate Huang but a call for the company to avoid rushing to judgment.
- Sat 12 Dec | Coinpedia | Nvidia Stock Volatility: Jensen Huang’s Company Loses $2.9 Trillion in 66 Days
  https://coinpedia.org/crypto-live-news/nvidia-stock-volatility-jensen-huangs-company-loses-2-9-trillion-in-66-days/
  > Qadir Ak is the founder of Coinpedia. He has over a decade of experience writing about technology and has been covering the blockchain and cryptocurrency space since 2010. Dec 12, 2026 06:49 UTC
- Sat 12 Dec | Yahoo Finance | Nvidia Is Still Down 42% From Its High After Jensen Huang's Testimony in Congress. Here's What I'm Doing Before 2027.
  https://finance.yahoo.com/markets/stocks/articles/nvidia-still-down-42-high-062002947.html
  > Nvidia Is Still Down 42% From Its High After Jensen Huang's Testimony in Congress. Here's What I'm Doing Before 2027. What a week it was for Nvidia (NASDAQ:NVDA) shareholders. Bad news after bad news kept piling on the stock, and it was not a great week to be an Nvidia investor.
## AMZN  (8 leads)
- Sat 12 Dec | The Times of India | Jeff Bezos’ ex-wife MacKenzie Scott who sold half of her Amazon shares donates $20 million to Heard Museu
  https://timesofindia.indiatimes.com/technology/tech-news/jeff-bezos-ex-wife-mackenzie-scott-who-sold-half-of-her-amazon-shares-donates-20-million-to-heard-museum-largest-private-nonprofit-in-the-world-dedicated-to-american-india
  > MacKenzie Scott, the former wife of , has donated $20 million to the Heard Museum, the largest private nonprofit in the world dedicated to American Indian art. The gift comes at an important time for the institution as it prepares to mark its 100th anniversary in 2029.
- Sat 12 Dec | Mashable | The Pokémon TCG 30th Celebration Ultra-Premium Collection is back in stock at Amazon: Shop for $454.99
  https://mashable.com/life/dec-9-pokemon-tcg-30th-celebration-ultra-premium-collection-deal
  > TL;DR: The Pokémon TCG 30th Celebration Ultra-Premium Collection is back in stock for $454.99 at Amazon. Black Friday really delivered this year. We were crying out for proper discounts on the 30th Celebration Collection and Delta Reign, but we were left empty-handed.
- Fri 11 Dec | Yahoo Finance | Should Same Day Grocery Expansion Require Action From Amazon (AMZN) Investors?
  https://finance.yahoo.com/markets/stocks/articles/same-day-grocery-expansion-require-231031023.html
  > - Amazon has rolled out fresh groceries with Same-Day Delivery to more than 3,000 U.S. cities and towns, added thousands of new grocery items, and layered in AI driven tools like Alexa for Shopping, richer search, and flexible delivery windows for Prime and non Prime customers.
## GOOGL  (8 leads)
- Sat 12 Dec | TIKR.com | Alphabet Will “Do Well if AI Decelerates” Too, per Gil Luria. Its Negative Free Cash Flow Explains Why
  https://www.tikr.com/blog/alphabet-will-do-well-if-ai-decelerates-too-per-gil-luria-its-negative-free-cash-flow-explains-why?
  > - Alphabet’s free cash flow turned negative in Q2 2026 for the first time as a public company. Davidson’s Gil Luria says an AI slowdown would turn that spending back into free cash flow. - Search and Cloud are still growing, and the stock trades at 19x.
- Sat 12 Dec | Investing.com UK | Form 4 Alphabet Inc Class C For: 12 December By Investing.com
  https://uk.investing.com/news/stock-market-news/form-4-alphabet-inc-class-c-for-12-december-93CH-5033650
  (page: did not load (403))
- Sat 12 Dec | Seeking Alpha | Microsoft Is Under Attack From Alphabet And Anthropic (Rating Downgrade)
  https://seekingalpha.com/article/4977316-microsoft-is-under-attack-from-alphabet-and-anthropic
  (page: did not load (403))
## META  (8 leads)
- Sat 12 Dec | BigGo Finance | Meta Shares Hover Near $691 as JPMorgan Reiterates $775 Target, Charts Signal Overbought
  https://finance.biggo.com/news/ec9bd00c-eeed-4059-be72-48bf9bfa8ef5
  > Meta Shares Hover Near $691 as JPMorgan Reiterates $775 Target, Charts Signal Overbought Meta Platforms (META) finished the latest session at $691.17, a gain of 7.62% over 24 hours that left the stock just below its high for the period of $692.71.
- Sat 12 Dec | Yahoo Finance UK | META Dec 2026 775.000 call (META261214C00775000) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/META261214C00775000/
  (page: did not load (404))
- Sat 12 Dec | Simply Wall St | Meta (META) Acquires Conductor To Target The Tools Behind AI Coding
  https://simplywall.st/stocks/us/media/nasdaq-meta/meta-platforms/news/meta-meta-acquires-conductor-to-target-the-tools-behind-ai-c
  > - Meta Platforms (NasdaqGS:META) has agreed to acquire Conductor, a software tooling startup focused on coordinating AI coding assistants for developers. - The deal centers on integrating Conductor's orchestration layer into Meta's internal engineering stack and external developer platforms.
- Fri 11 Dec | Nasdaq | Is Google's Pain Meta's Gain?
  https://www.nasdaq.com/articles/googles-pain-metas-gain
  (page: did not load (403))
- Fri 11 Dec | Around Prague | Meta Shares Climb After JPMorgan Pick, While Rival AI Agents Face WhatsApp Exit
  https://aroundprague.cz/en/news/us/meta-shares-climb-after-jpmorgan-pick-while-rival-ai-agents-face-whatsapp-exit
- Fri 11 Dec | Yahoo Finance UK | META Dec 2026 490.000 put (META261231P00490000) interactive stock chart
  https://uk.finance.yahoo.com/quote/META261231P00490000/chart/
- Fri 11 Dec | MarketBeat | Meta Platforms (NASDAQ:META) Shares Up 5.9% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-meta-platforms-nasdaq-meta-shares-up-59-heres-what-happened-2026-12-11/
- Fri 11 Dec | 재경일보 | Meta Platforms Shares Jump 5.9% as JPMorgan Names It Top 2027 Pick
  https://news.jkn.co.kr/editions/english/post/1159771
## TSLA  (8 leads)
- Sat 12 Dec | shattered.io | Wells Fargo Tesla Price Target: $345, Equal Weight
  https://shattered.io/wells-fargo-tesla-345-target-equal-weight-spacex-talks-end-miami-cybercab-dec-12/
  > Wells Fargo analyst Ken Gawrelski has started coverage of Tesla (NASDAQ: TSLA) with an Equal Weight rating and a $345.00 price target, according to Investing.com. The note arrived days after two other events that pull on the same stock.
- Sat 12 Dec | Ticker News | Nvidia and Tesla stocks lead Wall Street declines
  https://tickernews.co/nvidia-and-tesla-stocks-fall-as-wall-street-faces-turbulence/
  > Nvidia and Tesla have seen notable declines, leading Wall Street lower amid renewed turbulence. Data from CommBank shows Nvidia’s shares dropped 5.7% after the company deferred its quarterly report, making it the biggest single drag on the S&P 500 index.
- Sat 12 Dec | Nacionale | Why is Uber stock down? A Wells Fargo downgrade over Tesla and Waymo robotaxis, and a seventh straight loss
  https://www.nacionale.com/en/articles/why-is-uber-stock-down-wells-fargo-downgrade-tesla-waymo-robotaxi-december-11
  (page: did not load (403))
## JPM  (8 leads)
- Sat 12 Dec | MarketBeat | JPMorgan Chase & Co. (NYSE:JPM) Shares Purchased by Rep. David Taylor
  https://www.marketbeat.com/instant-alerts/congress-jpmorgan-chase-co-nyse-jpm-shares-purchased-by-rep-david-taylor-2026-12-12/
  > JPMorgan Chase & Co. (NYSE:JPM) Shares Purchased by Rep. David Taylor disclosed purchasing $1,001–$15,000 of JPMorgan Chase shares on December 9 through a joint brokerage account. - JPMorgan reported quarterly EPS of $5.75, below the $5.94 consensus estimate, and revenue of $50.17 billion, also below forecasts; revenue nevertheless rose 8.1% year over year.
- Sat 12 Dec | MarketBeat | JPMorgan Chase & Co. (NYSE:JPM) Downgraded by Wall Street Zen to "Sell"
  https://www.marketbeat.com/instant-alerts/analyst-jpmorgan-chase-co-nyse-jpm-downgraded-by-wall-street-zen-to-sell-2026-12-12/
  > JPMorgan Chase & Co. (NYSE:JPM) Downgraded by Wall Street Zen to "Sell" - Wall Street Zen downgraded JPMorgan Chase from “hold” to “sell.” - Analyst views are mixed: despite the downgrade, MarketBeat reports a consensus “Moderate Buy” rating and an average price target of $368.86.
- Sat 12 Dec | Investing.com South Africa | David Taylor sells AT&T, buys JPMorgan Chase shares By Investing.com
  https://za.investing.com/news/stock-market-news/david-taylor-sells-att-buys-jpmorgan-chase-shares-93CH-4625400
  (page: did not load (403))
## XOM  (8 leads)
- Fri 11 Dec | MarketBeat | ExxonMobil (NYSE:XOM) Shares Down 5.4% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-exxonmobil-nyse-xom-shares-down-54-should-you-sell-2026-12-11/
  > ExxonMobil (NYSE:XOM) Shares Down 5.4% - Should You Sell? - ExxonMobil shares fell 5.4% to about $152.39 in Friday’s midday trading, on volume 8% above its daily average. - Analyst views are mixed: MarketBeat reports a consensus “Hold” rating and a $175.39 average price target, with 12 Buy, 14 Hold, and one Sell rating.
- Fri 11 Dec | GuruFocus | ExxonMobil Holdings Corp (XOM) Shares Fall 5.3% -- GF Value Says Still Overvalued
  https://www.gurufocus.com/news/9253326/exxonmobil-holdings-corp-xom-shares-fall-53-gf-value-says-still-overvalued
  (page: did not load (403))
- Fri 11 Dec | Traders Union | What's behind Exxon Mobil's latest 5.2% stock pullback?
  https://tradersunion.com/news/stocks/show/4675269-exxon-mobil-slides-5-15percent-today/
  (page: did not load (403))
- Fri 11 Dec | Yahoo Finance | ExxonMobil (XOM) Stock Could Trade At A Discount To Fair Value
  https://finance.yahoo.com/markets/stocks/articles/exxonmobil-xom-stock-could-trade-201937258.html
  > ExxonMobil Holdings has delivered a powerful run over the past few years, which puts a sharp spotlight on whether today's share price lines up with the cash the business can generate.
- Fri 11 Dec | Upstream Online | Petrobras to go solo on Brazil block after ExxonMobil and QatarEnergy exit
  https://www.upstreamonline.com/exploration/petrobras-to-go-solo-on-brazil-block-after-exxonmobil-and-qatarenergy-exit/2-1-2087909
- Fri 11 Dec | TIKR.com | ExxonMobil Sinks 5% as Oil Falls to Four-Month Low After Israel Replaces Netanyahu
  https://www.tikr.com/blog/exxonmobil-sinks-5-as-oil-falls-to-four-month-low-after-israel-replaces-netanyahu?
- Fri 11 Dec | marketscreener.com | ConocoPhillips, Exxon Mobil Among Energy Stocks Favored as Oil Momentum Cools, Morgan Stanley Says
  https://www.marketscreener.com/news/conocophillips-exxon-mobil-among-energy-stocks-favored-as-oil-momentum-cools-morgan-stanley-says-ce7850d9d988f627
- Fri 11 Dec | Benzinga | ExxonMobil Stock Slides As Crude Oil Selloff Weighs On Energy Sector
  https://www.benzinga.com/trading-ideas/movers/26/12/64080086/exxonmobil-stock-slides-as-crude-oil-selloff-weighs-on-energy-sector
## AVGO  (8 leads)
- Sat 12 Dec | Seeking Alpha | Broadcom: A Dividend Growth Machine Coming For Nvidia
  https://seekingalpha.com/article/4977343-broadcom-dividend-growth-machine-coming-for-nvidia
  > - Broadcom is a buy at 16.4 times forward non-GAAP earnings, offering AI infrastructure exposure without an exceptional valuation premium. - AVGO’s custom accelerators are gaining ground as major customers shift workloads from Nvidia GPUs; profitable infrastructure software diversifies semiconductor cyclicality.
- Sat 12 Dec | TIKR.com | “Proprietary Equals Lock-In, Which Equals Super Expensive,” Says Broadcom. Warning for Nvidia’s NVLink
  https://www.tikr.com/blog/proprietary-equals-lock-in-which-equals-super-expensive-says-broadcom-warning-for-nvidias-nvlink?ref=yahoofinance&tlnk=yf-261212-g4wqrjw5
  > - At Barclays’ tech conference on Dec. 10, Broadcom’s Charlie Kawwas said proprietary networking “equals lock-in, which equals super expensive.” - Nvidia’s networking revenue reached $31.4 billion in fiscal 2026, up 142%. - Arista says Ethernet must prove itself inside the rack in 2027, so NVLink’s real test looks like 2028.
- Sat 12 Dec | FourWeekMBA | Jane Street Ranks Nvidia 1st of 3,188 Stocks; Broadcom 7x
  https://fourweekmba.com/ai-jane-street-ranks-nvidia-1st-of-3188-stocks-broadcom-7x/
  (page: did not load (403))
- Sat 12 Dec | Yahoo Finance | Broadcom (AVGO) Shares Soar. Investors Cheer Over 3 Reasons
  https://finance.yahoo.com/markets/stocks/articles/broadcom-avgo-shares-soar-investors-023705008.html
  > (NASDAQ:AVGO) is one of the 10 Stocks Showing Resilience in a Weak Market. Broadcom extended its winning streak to a 4th consecutive session on Friday, surging 8.72 percent to close at $350.80 apiece as investors resumed buying positions supported by a stellar earnings performance, a bullish outlook, and a looming dividend payment.
- Fri 11 Dec | TIKR.com | Broadcom Soars 9% in Chip Rebound as Analyst Eyes Mystery Customer: “Perhaps the Fifth Is xAI”
  https://www.tikr.com/blog/broadcom-soars-9-in-chip-rebound-as-analyst-eyes-mystery-customer-perhaps-the-fifth-is-xai
- Fri 11 Dec | PrimeXBT | Broadcom Jumps 8.7% After Fiscal Q4 Revenue Rises 97% and It Guides to $38.7 Billion
  https://primexbt.com/news/broadcom-jumps-8-7-after-fiscal-q4-revenue-rises-97-and-it-guides-to-38-7-billio/
- Fri 11 Dec | Yahoo Finance | Broadcom Stock Gains Attention After AI Revenue Jumps 245% And Outlook Rises
  https://finance.yahoo.com/markets/stocks/articles/broadcom-stock-gains-attention-ai-211430212.html
- Fri 11 Dec | BeInCrypto | Why Broadcom's Record Quarter Leaves Its $115 Billion AI Target in Question
  https://beincrypto.com/broadcom-record-quarter-ai-target-question/
## BRK.B  (8 leads)
- Sat 12 Dec | MoneyWeek | Three lessons from legendary investor Warren Buffett
  https://moneyweek.com/people/lessons-from-legendary-investor-warren-buffett
  > Warren Buffett, who died last week, was an optimist. Between 1965 and 2025, shares in his holding company, Berkshire Hathaway, compounded in value at 19.7% a year, against a total return of 10.5% per year for the S&P 500. Warren Buffett was also a brilliant communicator, capable of explaining complex investment concepts in simple language.
- Sat 12 Dec | The Free Press | Warren Buffett Knew Whom to Trust
  https://www.thefp.com/p/warren-buffett-knew-who-to-trust
  > In 1995, as the director of the Heyman Center on Corporate Governance at Yeshiva University’s Cardozo Law School, I found myself reading Warren Buffett’s annual letters to shareholders of Berkshire Hathaway. The letters spanned nearly two decades and were already well known in financial circles. In late 1995, I wrote to Warren with the proposal.
- Sat 12 Dec | Corporate Jet Investor | Buffett backed business aviation
  https://www.corporatejetinvestor.com/one-minute-week/buffett/
  > Buffett backed business aviation “I originally called my airplane ‘indefensible’ – today, I call it ‘indispensable!’” Business aviation could not have dreamed of a better ambassador than Warren Buffett, who died this week. He was a great figurehead for the GAMA and NBAA No Plane, No Gain campaign in 2011.
## WMT  (8 leads)
- Sat 12 Dec | cwibc.co.id | Walmart Faces Valuation Questions After Shares Gain 16.3 Percent
  https://cwibc.co.id/en/walmart-shares-valuation-growth
  > Walmart Faces Valuation Questions After Shares Gain 16.3 Percent Walmart is attracting renewed investor attention after a strong share price rally and several business expansion announcements, including automation, digital payments, and energy partnerships. Published December 11, 2026, financial analyses highlighted competing assessments of the retailer's valuation and future earnings potential.
- Sat 12 Dec | Kalkine Media | Walmart (NASDAQ:WMT) Builds New Growth Channels Beyond Its Retail Business
  https://kalkinemedia.com/us/stocks/retail/walmart-nasdaqwmt-builds-new-growth-channels-beyond-its-retail-business
  > - Walmart made a tax equity commitment to Base Power. - The funds help bring home batteries to more households. Walmart NASDAQ:WMT ( 124.23 USD -0.143 ↓0.11% ) Consumer Defensive Walmart Inc.
- Sat 12 Dec | Smartkarma | Walmart (WALM34 BR) — Stock Analysis, Research, Financials & Analyst Views
  https://www.smartkarma.com/entities/walmart-inc-shs-unsponsored-brazilian-depository-receipts-repr-0-0625-sh/qna
  (page: did not load (403))
## V  (8 leads)
- Sat 12 Dec | Yahoo Finance | Visa (V) Stock Sees Modest Fair Value Lift After Higher Analyst Targets
  https://finance.yahoo.com/markets/stocks/articles/visa-v-stock-sees-modest-020943987.html
  > Visa's updated analyst models now point to a slightly higher implied valuation range, with fair value moving from US$449.06 to US$458.29.
- Fri 11 Dec | TIKR.com | Bank of America Raises Its Visa Target to $500. Is It Still Too Low?
  https://www.tikr.com/blog/bank-of-america-raises-its-visa-target-to-500-is-it-still-too-low
  > - Bank of America raised its Visa price target to $500 from $450 on Dec. 11 and kept its Buy rating, putting the target 16% above today’s price. - Visa is up 32% in a year after a record fiscal 2026, with value-added services revenue up 30% in constant dollars.
- Fri 11 Dec | Smartkarma | Primer: Visa (VISA34 BR) - Dec 2026
  https://www.smartkarma.com/insights/primer-visa-visa34-br-dec-2026
  (page: did not load (403))
## ORCL  (8 leads)
- Sat 12 Dec | Investing.com UK | Form 4 Oracle Corporation For: 12 December By Investing.com
  https://uk.investing.com/news/stock-market-news/form-4-oracle-corporation-for-12-december-93CH-5033649
  (page: did not load (403))
- Sat 12 Dec | BigGo Finance | Oracle and Micron Earnings to Serve as Litmus Test as AI Stocks Remain Under Pressure
  https://finance.biggo.com/news/ee41e660-8300-4db0-a046-b2de7326a919
  > Oracle and Micron Earnings to Serve as Litmus Test as AI Stocks Remain Under Pressure In the US equity market, uncertainty surrounding artificial intelligence (AI)-related stocks continues to weigh on the market.
- Sat 12 Dec | Simply Wall St | Oracle (ORCL) Stock Could Be Overvalued On Its 50% YTD Slump
  https://simplywall.st/stocks/us/software/nyse-orcl/oracle/news/oracle-orcl-stock-could-be-overvalued-on-its-50-ytd-slump
  > Oracle shares have fallen sharply this year, and the stock’s slide has put a spotlight on a simple question for investors who care about fundamentals: how much of the current price is really backed by the cash the business is expected to generate.
## COST  (8 leads)
- Fri 11 Dec | Simply Wall St | Costco (COST) Stock Faces Q1 Earnings Reality Check On Margins
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/costco-cost-stock-faces-q1-earnings-reality-check-on-margins
  > The market handed Costco Wholesale a mild rebuke after its Q1 2027 release, with the stock slipping about 1.6% even as the retailer posted another quarter of solid warehouse performance.
- Fri 11 Dec | Yahoo Finance | Costco (COST) Stock Cools As Q1 Results Meet Tariff And Valuation Risks
  https://finance.yahoo.com/markets/stocks/articles/costco-cost-stock-cools-q1-231022861.html
  > Costco stock slipped 1.6% on Friday to about US$1,048, cooling after a powerful multi-month run just as fresh Q1 2027 results hit the tape. That reaction underplays what actually landed.
- Fri 11 Dec | Quartz | Costco CEO says tech-outage panic buying boosted sales — even of $1,300 massage chairs
  https://qz.com/costco-ceo-vachris-outage-panic-buying-sales-121026
  > Costco $COST CEO Ron Vachris said Thursday that a spate of technology outages set off a rush of stockpiling that sent extra customers through warehouse doors and pushed up purchases of items as different as toilet paper and massage chairs.
## NFLX  (8 leads)
- Sat 12 Dec | CryptoRank | Piper Sandler Cuts NFLX’s 12-month Price Target Despite Netflix Winning FIFA World Cup Rights
  https://cryptorank.io/news/feed/f1a6c-piper-sandler-cuts-nflxs-12-month-price-target-despite-netflix-winning-fifa-world-cup-rights
  (page: did not load (403))
- Fri 11 Dec | Seeking Alpha | Netflix: Wall Street Is Counting Views - I'm Counting Cash (NASDAQ:NFLX)
  https://seekingalpha.com/article/4977250-netflix-wall-street-is-counting-views-im-counting-cash
  (page: did not load (403))
- Fri 11 Dec | TIKR.com | Reed Hastings’ Netflix Shares Have Lost $1 Billion Since April. He Sold at $86 to $94 in May and June
  https://www.tikr.com/blog/reed-hastings-netflix-shares-have-lost-1-billion-since-april-he-sold-at-86-to-94-in-may-and-june
  > - Leaving out his options, Reed Hastings’ Netflix shares are worth $1.24 billion, down from $2.28 billion at the stock’s April 16 high. - He sold in May and June under a trading plan from 2023, so the sales say little about his view of the stock. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 11 Dec | MarketBeat | Netflix (NASDAQ:NFLX) Stock Jumps 3.2% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-stock-jumps-32-heres-what-happened-2026-12-11/
  > Netflix (NASDAQ:NFLX) Stock Jumps 3.2% - Here's What Happened - Netflix shares rose 3.2% to $61.89 on Friday, with trading volume 42% above the average. Piper Sandler downgraded the stock to Neutral and cut its target from $78 to $70.
- Fri 11 Dec | Nacionale | Netflix World Cup deal: what the reported 2030 and 2034 US rights mean for viewers, and why the stock rose
  https://www.nacionale.com/en/articles/why-is-netflix-stock-up-today-world-cup-rights-2030-2034-piper-sandler-downgrade
- Fri 11 Dec | Investor's Business Daily | Netflix Stock Downgraded As Viewer Engagement Wanes
  https://www.investors.com/news/technology/netflix-stock-downgraded-viewer-engagement-wanes/
- Fri 11 Dec | Simply Wall St | How Investors Are Reacting To Netflix (NFLX) Analyst Downgrade
  https://simplywall.st/stocks/us/media/nasdaq-nflx/netflix/news/how-investors-are-reacting-to-netflix-nflx-analyst-downgrade
- Fri 11 Dec | Barron's | Netflix Stock Rises After Winning 2030 and 2034 FIFA World Cup Streaming Rights
  https://www.barrons.com/articles/netflix-stock-price-world-cup-319ed53e
## INTC  (8 leads)
- Sat 12 Dec | Pluang | Intel had 40 daily moves of at least 7% in 2026, the most in any year since at least 1980.
  https://pluang.com/en/news-feed/volatilitas-saham-intel-rekor-pergerakan-harian-ukuran-posisi
  (page: did not load (403))
- Sat 12 Dec | The Motley Fool | Intel Stock Has Moved 7% or More in a Day 40 Times in 2026. Here's How Big a Position I Think Makes Sense.
  https://www.fool.com/investing/2026/12/12/intel-stock-has-moved-7-or-more-in-a-day-40-times-in-2026-here-s-how-big-a-position-i-think-makes-sense/
  > By Daniel Sparks – - Intel stock has moved 7% or more in a day more often in 2026 than in any other year since at least 1980. - Shares moved at least 7% the day after each of the company's four earnings reports this year. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sat 12 Dec | Yahoo Finance | Intel (INTC) Stock Gets Fair Value Trim As Analysts Split On AI And PC Risks
  https://finance.yahoo.com/markets/stocks/articles/intel-intc-stock-gets-fair-001546226.html
  > Intel's fair value estimate has been adjusted slightly lower, moving from US$90.65 to US$88.71, which may catch your eye if you track valuation targets closely.
- Fri 11 Dec | MarketBeat | Intel (NASDAQ:INTC) Shares Climb 2.7% - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-shares-climb-27-heres-what-happened-2026-12-11/
  > Intel (NASDAQ:INTC) Shares Climb 2.7% - Here's What Happened - Intel shares rose 2.7% to $54.72 Friday, on trading volume 33% below its daily average. - Recent results showed quarterly EPS of $0.52, beating estimates, and revenue rose 20.9% year over year to $16.51 billion, slightly below forecasts.
- Fri 11 Dec | FourWeekMBA | Dragoneer Ranks SK Hynix 1st of 14 Stocks; Intel New at 2nd
  https://fourweekmba.com/ai-dragoneer-ranks-sk-hynix-1st-of-14-stocks-intel-new-at-2nd/
- Fri 11 Dec | FourWeekMBA | Temasek Ranks BlackRock 1st of 170 Stocks; Intel New at 17th
  https://fourweekmba.com/ai-temasek-ranks-blackrock-1st-of-170-stocks-intel-new-at-17th/
- Fri 11 Dec | Pluang | Intel faces a shareholder class action alleging...
  https://pluang.com/en/news-feed/investor-intel-gugatan-kolektif-dugaan-proyeksi-pertumbuhan-menyesatkan
- Fri 11 Dec | TIKR.com | Intel Lost 16% in a Week. Citi Just Cut Its Target, but Still Sees 69% Upside
  https://www.tikr.com/blog/intel-lost-16-in-a-week-citi-just-cut-its-target-but-still-sees-69-upside
## LLY  (8 leads)
- Sat 12 Dec | JournalArta | FDA Approves Eli Lilly Foundayo Pill for Type 2 Diabetes
  https://journalarta.com/en/2026/12/12/fda-approves-eli-lilly-foundayo-pill-type-2/
  > FDA Approves Eli Lilly Foundayo Pill for Type 2 Diabetes The US Food and Drug Administration approved Eli Lilly's once-daily Foundayo pill for adults with type 2 diabetes on December 11, 2026. Already approved for obesity, the oral GLP-1 treatment enters a larger reimbursement market as Lilly competes with Novo Nordisk.
- Sat 12 Dec | Kalkine Media | What Did Eli Lilly (NYSE:LLY), an S&P 500 Stock, Report on Retatrutide?
  https://kalkinemedia.com/us/stocks/healthcare/what-did-eli-lilly-nyselly-an-sp-500-stock-report-on-retatrutide
  > - Innovation Day featured early data on the monthly obesity shot brenipatide and plans for registration-stage trials next year. - Lilly is the world's most valuable drugmaker, with a market capitalisation among the largest of any listed company, and the stock has delivered strong increases this year.
- Sat 12 Dec | BigGo Finance | FDA Clears Lilly's Foundayo Pill for Type 2 Diabetes, Opening New Market Beyond Weight Loss
  https://finance.biggo.com/news/8bb63aad-dedc-403c-9cf7-03fbafe6e36f
  > FDA Clears Lilly's Foundayo Pill for Type 2 Diabetes, Opening New Market Beyond Weight Loss
Read 84 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN, AMOC.
