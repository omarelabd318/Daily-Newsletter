# Desk brief, Saturday, December 26, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-24 (14.82); Treasury yields to 2026-12-24 (10-year 5.04%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-11 AVGO results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 51.0
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 55 stocks, k 16.9%, median P/E 9.5; cheapest ENGC +116%, AMOC +100%, MASR +89%; dearest BTFH -61%, MOIN -62%, ARAB -75%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 190s (GitHub Actions). 
- **leads**: ok in 251s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 12 needed a retry.

## Since the last desk (2026-12-24, closes as of 2026-12-23)
- EGX sessions to cover: 2026-12-24. Flows still missing for: 2026-12-24 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,760.76 (-0.09%); EGX70 EWI 16,673.30 (+0.71%); USD/EGP 53.98 (-0.01%); Gold 21K 5,640.00 (+0.09%); Brent 88.22 (-2.68%); S&P 500 7,430.93 (+0.71%); Nasdaq 25,187.15 (+0.63%); Bitcoin 49,074.00 (-2.25%)
- Since the last desk's closes (2026-12-23): USD/EGP +0.17%; Gold 21K +0.09%; Brent -6.05%; S&P 500 +1.54%; Nasdaq +1.78%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): MFPC +3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - MFPC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 43, neither stretched nor washed out; the 50-day average crossed below the 200-day 2 sessions ago; momentum turned up today (MACD crossed its signal line).
    - ORAS: No clear trend: 6.9% below its 50-day average and 2.1% above the 200-day; RSI 44, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - AAPL: No clear trend: 0.0% above its 50-day average and 10.7% above the 200-day; RSI 53, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX SAIB (Societe Arabe Internationale de Banque) +19.8%; EGX MOIN (Mohandes Insurance) +7.4%; EGX INEG (Integrated Engineering Group) +7.1%; EGX AMER (Amer Group Holding) +6.8%; US MAAS (Maase) +18.9%; US MSTR (Strategy) +7.3%; US GNRC (Generac Holdings) +6.4%; US TPR (Tapestry) +5.8%; US MAAS (Maase) +18.9% on 2026-12-24 (missed: set us/missed/t=MAAS/why, source, url); US MSTR (Strategy) +7.3% on 2026-12-24 (missed: set us/missed/t=MSTR/why, source, url); US GNRC (Generac Holdings) +6.4% on 2026-12-24 (missed: set us/missed/t=GNRC/why, source, url); US TPR (Tapestry) +5.8% on 2026-12-24 (missed: set us/missed/t=TPR/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-24 (TradingView's closes; Mubasher's list refused), 186 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-25, 847 companies
US week and month: US companies worth $10bn or more (846)
EGX30 heatmap: 2026-12-24, 31 members
US heatmap: 2026-12-25, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-24
## SAIB +19.8%  Societe Arabe Internationale de Banque
- Wed 23 Dec | TradingView | Societe Arabe Internationale de Banque Market Cap – EGX:SAIB
  https://www.tradingview.com/symbols/EGX-SAIB/financials-market-cap/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MOIN +7.4%  Mohandes Insurance
- Fri 25 Dec | Yahoo! Finance Canada | Mohandes Insurance Company (MOIN.CA) Seasonal Returns Chart - Yahoo Finance
  https://ca.finance.yahoo.com/quote/MOIN.CA/seasonality/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | Yahoo Finance Australia | Mohandes Insurance Company (MOIN.CA) stock price, news, quote and history
  https://au.finance.yahoo.com/quote/MOIN.CA/sec-filing/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | Yahoo! Finance Canada | Mohandes Insurance Company (MOIN.CA) Latest Press Releases & Corporate News - Yahoo Finance
  https://ca.finance.yahoo.com/quote/MOIN.CA/press-releases/
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | Yahoo! Finance Canada | Mohandes Insurance Company (MOIN.CA) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/MOIN.CA/sec-filing/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## INEG +7.1%  Integrated Engineering Group
- no headlines found
## AMER +6.8%  Amer Group Holding
- Thu 24 Dec | آراب فاينانس | Amer Group approves ANC restructuring ahead of EGX listing
  https://www.arabfinance.com/en/news/newdetails/amer-group-approves-anc-restructuring-ahead-of-egx-listing
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | TradingView | Amer Group Holding Market Cap – EGX:AMER
  https://www.tradingview.com/symbols/EGX-AMER/financials-market-cap/
  > Current and historical market cap As of Dec 26, 2026, Amer Group Holding market cap is 3.40 B EGP. It moves with the AMER stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Amer Group Holding valuation.
## ICFC +3.6%  International Co. for Fertilizers & Chemicals
- Thu 24 Dec | TradingView | International Co. for Fertilizers & Chemicals Market Cap – EGX:ICFC
  https://www.tradingview.com/symbols/EGX-ICFC/financials-market-cap/
## CRST -3.5%  Creast mark For Contracting
- no headlines found
## ZEOT -2.8%  Extracted Oils & Derivatives
- Fri 25 Dec | TradingView | Extracted Oils & Derivatives Co. Market Cap – EGX:ZEOT
  https://www.tradingview.com/symbols/EGX-ZEOT/financials-market-cap/
## AREH -2.6%  Egyptian Real Estate Group
- no headlines found
## SPIN -2.4%  Alexandria Spinning & Weaving
- no headlines found
## HBCO -2.2%  Heibco for Commercial Investments & Real Estate Development
- no headlines found

# US 2026-12-25
(then the movers of earlier sessions the desk did not cover: missed)
## MAAS +18.9%  Maase
- Thu 24 Dec | kalkine.ca | Maase (NASDAQ:MAAS) Surges 19% to $24.30, Lifting Its Market Value to $9.03 Billion
  https://kalkine.ca/news/technology/maase-nasdaqmaas-surges-19-to-2430-lifting-its-market-value-to-903-billion
  (page: did not load (403))
- Thu 24 Dec | kalkine.com | What Maase (NASDAQ:MAAS) Investors Should Know as Stock Gains 19% and Market Value Reaches $9.03 Billion
  https://kalkine.com/news/technology/what-maase-nasdaqmaas-investors-should-know-as-stock-gains-19-and-market-value-reaches-903-billion
  > - MAAS closed up 18.94% at $24.30 on Dec. - Market Capitalization is $9.03 billion. - A three-year Supply framework expects RMB 60 million in annual procurement. - The annual filing showed Revenue of RMB 183.4 million. Maase (NASDAQ:MAAS) closed up 18.94% at $24.30 on Thursday, Dec.
- Thu 24 Dec | Seeking Alpha | Maase gains 26%, extending strong monthly gains (MAAS)
  https://seekingalpha.com/news/4686652-maase-gains-26-exnteding-strong-monthly-gains
  (page: did not load (403))
- Thu 24 Dec | GuruFocus | Maase (MAAS) Stock Jumps 14.5% Today
  https://www.gurufocus.com/news/9270758/maase-maas-stock-jumps-145-today
  (page: did not load (403))
## MSTR +7.3%  Strategy
- Sat 26 Dec | Stock Traders Daily | (BNK) Trading Strategy and Analysis (BNK:CA)
  https://news.stocktradersdaily.com/canada/bnk-trading-strategy-and-analysis_20261226_c033f2
  > Proprietary Signals for BNK:CA Chart for Big Banc Split Corp. | Risk Hedging Strategy Tactical / Swing | SHORT / HEDGE | $17.02 | N/A | $17.11 (+0.53%) | Enter short near the entry level; cover at the target; stop loss if resistance breaks.
- Sat 26 Dec | Crypto News | Bitcoin per share falls 8.7% at Strategy despite 182,500 BTC buying spree
  https://crypto.news/bitcoin-per-share-strategy-drops-8-7/
  > Bitcoin per share at Michael Saylor’s Strategy has fallen 8.7% so far in 2026 despite the company adding a net 182,500 BTC to its corporate treasury over the same period. - Strategy spent nearly $14.73 billion purchasing Bitcoin this year.
- Sat 26 Dec | Bitcoin News | Strategy Hits 855K BTC After $14.7B Buying Spree, Yet Shares Carry Less Bitcoin
  https://news.bitcoin.com/featured/strategy-hits-855k-btc-after-14-7b-buying-spree-yet-shares-carry-less-bitcoin/
  > Strategy's latest filing puts its bitcoin holdings at 855,000 after about $14.7 billion in purchases this year, while its bitcoin per share fell 8.7%. Preferred stock sales funded most of its biggest bitcoin buy before the company spent billions repurchasing those shares.
- Sat 26 Dec | Vietnam.vn | 2027 Investment Strategy: Which Stock Groups Should You Invest In?
  https://www.vietnam.vn/en/chien-luoc-dau-tu-2027-chon-mat-gui-vang-vao-nhom-co-phieu-nao
  > | Industrial real estate, energy, and digital infrastructure are among the sectors that will directly benefit from the wave of expanding investment in artificial intelligence ( AI ) and the new cycle - Photo: BM | It's no longer easy to profit from market fluctuations.
## GNRC +6.4%  Generac Holdings
- Fri 25 Dec | Simply Wall St | Generac (GNRC) Stock May Trade At A Discount Following Its 83% Run
  https://simplywall.st/stocks/us/capital-goods/nyse-gnrc/generac-holdings/news/generac-gnrc-stock-may-trade-at-a-discount-following-its-83
  > Generac Holdings has ridden a surge of interest in backup power for AI data centers, and the share price has moved sharply over recent years, so the obvious question is whether the business is now priced in line with the cash it can realistically generate.
- Fri 25 Dec | 24/7 Wall St. | "The Bulk Power Overhang Is Over": Why Generac Stock Keeps Surging
  https://247wallst.com/investing/2026/12/25/the-bulk-power-overhang-is-over-why-generac-stock-keeps-surging/
  > “The Bulk Power Overhang Is Over”: Why Generac Stock Keeps Surging Generac (NYSE:GNRC | GNRC Price Prediction) closed at $239.55 on Thursday, Dec. 24, 2026, up 6.41%. It was the biggest gain in the S&P 500 in a holiday-shortened session and the stock’s highest close since July 6, 2026.
- Fri 25 Dec | MEXC | Why Is Generac (GNRC) Stock Up 6%? What the DOE Grid Proposal Means for Data Centers
  https://www.mexc.com/crypto-pulse/article/why-is-generac-gnrc-stock-up-6-what-the-doe-grid-proposal-means-for-data-centers-205113
  (page: did not load (403))
- Fri 25 Dec | Investing.com South Africa | Dell, Generac among market cap stock movers on Thursday By Investing.com
  https://za.investing.com/news/stock-market-news/dell-generac-among-market-cap-stock-movers-on-thursday-93CH-4643795
  (page: did not load (403))
## TPR +5.8%  Tapestry
- Fri 25 Dec | 재경일보 | Tapestry Shares Advance as Retail Sector Gains Momentum in New York
  https://news.jkn.co.kr/editions/english/post/1196646
  > closed at $129.87 on December 25, 2026, marking a 5.79% increase of $7.11 per share. The move follows broader investor attention toward brand-driven retail equities heading into the new year. (TPR) experienced a notable upward trajectory during the trading session on December 25, 2026.
- Fri 25 Dec | Nasdaq | Wall Street Analysts Believe Tapestry (TPR) Could Rally 26.06%: Here's is How to Trade
  https://www.nasdaq.com/articles/wall-street-analysts-believe-tapestry-tpr-could-rally-2606-heres-how-trade
  (page: did not load (TimeoutError))
- Thu 24 Dec | GuruFocus | Tapestry (TPR)'s True Value: Is It Overpriced? An In-Depth Exploration
  https://www.gurufocus.com/news/9270921/tapestry-tprs-true-value-is-it-overpriced-an-indepth-exploration
  (page: did not load (403))
- Thu 24 Dec | GuruFocus | Tapestry (TPR) Jumps 5.8%, GF Score 85/100
  https://www.gurufocus.com/news/9270892/tapestry-tpr-jumps-58-gf-score-85100
  (page: did not load (403))
## U +4.1%  Unity Software
- Thu 24 Dec | GuruFocus | Unity Software (U) Up 4.1%, GF Value Says Overvalued
  https://www.gurufocus.com/news/9270893/unity-software-u-up-41-gf-value-says-overvalued?utm_source=marketwatch&utm_medium=syndication&utm_campaign=headlines&utm_term=U&r=4bf001661e6fdd88d0cd7a5659ff9748&mod=mw_quote_news
- Thu 24 Dec | Yahoo Finance | Up 15% Over the Past Month, Here’s How to Play Unity Software Stock Now
  https://finance.yahoo.com/markets/stocks/articles/15-over-past-month-play-120603634.html
- Thu 24 Dec | Simply Wall St | Analyst Upgrades Might Change The Case For Investing In Unity Stock (U)
  https://simplywall.st/stocks/us/software/nyse-u/unity-software/news/analyst-upgrades-might-change-the-case-for-investing-in-unit
- Wed 23 Dec | Investing.com UK | Form 8K Unity Software Inc For: 23 December By Investing.com
  https://uk.investing.com/news/stock-market-news/form-8k-unity-software-inc-for-23-december-93CH-5051188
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
- Sat 26 Dec | Simply Wall St | Tower Semiconductor (TSEM) Shares Dropped, What Is Behind The Fresh Attention?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-tsem/tower-semiconductor/news/tower-semiconductor-tsem-shares-dropped-what-is-behind-the-f
- Thu 24 Dec | kalkine.ca | Tower Semiconductor (NASDAQ:TSEM) Slips 4% to $133.07 as Fourth-Quarter Revenue Target Sits at $600 Million
  https://kalkine.ca/news/technology/tower-semiconductor-nasdaqtsem-slips-4-to-13307-as-fourth-quarter-revenue-target-sits-at-600-million
- Thu 24 Dec | kalkine.ca | Semtech (NASDAQ:SMTC) and Tower Semiconductor (NASDAQ:TSEM) Lead Chip Supplier Pullback in Christmas Eve Close
  https://kalkine.ca/news/general-news/semtech-nasdaqsmtc-and-tower-semiconductor-nasdaqtsem-lead-chip-supplier-pullback-in-christmas-eve-close
- Thu 24 Dec | Yahoo! Finance Canada | Tower Semiconductor Ltd. (TSEM) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/TSEM/
## BEP -3.6%  Brookfield Renewable Partners
- Fri 25 Dec | Simply Wall St | Brookfield Renewable Partners (TSX:BEP) - Stock Analysis
  https://simplywall.st/stocks/ca/utilities/tsx-bep/brookfield-renewable-partners-shares
- Fri 25 Dec | AD HOC NEWS | Brookfield Renewable stock retains 10% after hydro portfolio deal
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/brookfield-renewable-stock-retains-10-prozent-after-hydro-portfolio-deal/70700681
- Thu 24 Dec | TradingView | Brookfield Renewable Partners LP 5.5 % Cum Red Perp Pfd Partnership Units A -Series 18- Reg S
  https://www.tradingview.com/symbols/TSX-BEPF.PR.R/etfs/
- Thu 24 Dec | GuruFocus | Brookfield Renewable Partners LP (BEP)'s True Worth: Is the Stock Modestly Overvalued?
  https://www.gurufocus.com/news/9270978/brookfield-renewable-partners-lp-beps-true-worth-is-the-stock-modestly-overvalued
## CRDO -2.9%  Credo Technology Group Holding
- Sat 26 Dec | Simply Wall St | Credo Technology Group Holding (CRDO) Dropped, So What Is Driving Attention Now?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-crdo/credo-technology-group-holding/news/credo-technology-group-holding-crdo-dropped-so-what-is-drivi
- Thu 24 Dec | The Globe and Mail | Credo Technology Appoints Richardson Director as Lam Resigns
  https://www.theglobeandmail.com/investing/markets/stocks/CRDO-Q/pressreleases/9432326/credo-technology-appoints-richardson-director-as-lam-resigns/
- Thu 24 Dec | Yahoo Finance | Credo Technology Group Holding (CRDO) Stock Looks Cheap Relative To Fair Value
  https://finance.yahoo.com/markets/stocks/articles/credo-technology-group-holding-crdo-170900562.html
- Thu 24 Dec | Yahoo Finance | What Makes Credo Technology (CRDO) a Compelling Opportunity?
  https://finance.yahoo.com/markets/stocks/articles/makes-credo-technology-crdo-compelling-164312911.html
## TER -2.7%  Teradyne
- Sat 26 Dec | Simply Wall St | How Investors Are Reacting To Teradyne Stock As Robotics Turns Profitable
  https://simplywall.st/stocks/us/semiconductors/nasdaq-ter/teradyne/news/how-investors-are-reacting-to-teradyne-stock-as-robotics-tur
- Fri 25 Dec | Yahoo Finance | Teradyne (TER) Stock May Trade At A Premium On Robotics Profit News
  https://finance.yahoo.com/markets/stocks/articles/teradyne-ter-stock-may-trade-070906477.html
- Thu 24 Dec | MarketWatch | Teradyne Inc. stock underperforms Thursday when compared to competitors
  https://www.marketwatch.com/data-news/teradyne-inc-stock-underperforms-thursday-when-compared-to-competitors-903f35a3-58069281819f
- Thu 24 Dec | Simply Wall St | Teradyne (TER) Stock May Be Fully Priced As Robotics Growth Gains Attention
  https://simplywall.st/stocks/us/semiconductors/nasdaq-ter/teradyne/news/teradyne-ter-stock-may-be-fully-priced-as-robotics-growth-ga
## MAAS +18.9%  Maase  (missed session 2026-12-24)
- Fri 25 Dec | TradingView | Maase Inc. Class A Market Cap – FWB:T79
  https://www.tradingview.com/symbols/FWB-T79/financials-market-cap/
  > Current and historical market cap As of Dec 26, 2026, Maase Inc. Class A market cap is 10.04 B EUR. It moves with the T79 stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Maase Inc.
- Thu 24 Dec | kalkine.ca | Maase (NASDAQ:MAAS) Surges 19% to $24.30, Lifting Its Market Value to $9.03 Billion
  https://kalkine.ca/news/technology/maase-nasdaqmaas-surges-19-to-2430-lifting-its-market-value-to-903-billion
  (page: did not load (403))
- Thu 24 Dec | kalkine.com | What Maase (NASDAQ:MAAS) Investors Should Know as Stock Gains 19% and Market Value Reaches $9.03 Billion
  https://kalkine.com/news/technology/what-maase-nasdaqmaas-investors-should-know-as-stock-gains-19-and-market-value-reaches-903-billion
  > - MAAS closed up 18.94% at $24.30 on Dec. - Market Capitalization is $9.03 billion. - A three-year Supply framework expects RMB 60 million in annual procurement. - The annual filing showed Revenue of RMB 183.4 million. Maase (NASDAQ:MAAS) closed up 18.94% at $24.30 on Thursday, Dec.
- Thu 24 Dec | Seeking Alpha | Maase gains 26%, extending strong monthly gains (MAAS)
  https://seekingalpha.com/news/4686652-maase-gains-26-exnteding-strong-monthly-gains
  (page: did not load (403))
## MSTR +7.3%  Strategy  (missed session 2026-12-24)
- Sat 26 Dec | Stock Traders Daily | (BNK) Trading Strategy and Analysis (BNK:CA)
  https://news.stocktradersdaily.com/canada/bnk-trading-strategy-and-analysis_20261226_c033f2
  > Proprietary Signals for BNK:CA Chart for Big Banc Split Corp. | Risk Hedging Strategy Tactical / Swing | SHORT / HEDGE | $17.02 | N/A | $17.11 (+0.53%) | Enter short near the entry level; cover at the target; stop loss if resistance breaks.
- Sat 26 Dec | Crypto News | Bitcoin per share falls 8.7% at Strategy despite 182,500 BTC buying spree
  https://crypto.news/bitcoin-per-share-strategy-drops-8-7/
  > Bitcoin per share at Michael Saylor’s Strategy has fallen 8.7% so far in 2026 despite the company adding a net 182,500 BTC to its corporate treasury over the same period. - Strategy spent nearly $14.73 billion purchasing Bitcoin this year.
- Sat 26 Dec | Bitcoin News | Strategy Hits 855K BTC After $14.7B Buying Spree, Yet Shares Carry Less Bitcoin
  https://news.bitcoin.com/featured/strategy-hits-855k-btc-after-14-7b-buying-spree-yet-shares-carry-less-bitcoin/
  > Strategy's latest filing puts its bitcoin holdings at 855,000 after about $14.7 billion in purchases this year, while its bitcoin per share fell 8.7%. Preferred stock sales funded most of its biggest bitcoin buy before the company spent billions repurchasing those shares.
- Sat 26 Dec | Vietnam.vn | 2027 Investment Strategy: Which Stock Groups Should You Invest In?
  https://www.vietnam.vn/en/chien-luoc-dau-tu-2027-chon-mat-gui-vang-vao-nhom-co-phieu-nao
  > | Industrial real estate, energy, and digital infrastructure are among the sectors that will directly benefit from the wave of expanding investment in artificial intelligence ( AI ) and the new cycle - Photo: BM | It's no longer easy to profit from market fluctuations.
## GNRC +6.4%  Generac Holdings  (missed session 2026-12-24)
- Fri 25 Dec | Simply Wall St | Generac (GNRC) Stock May Trade At A Discount Following Its 83% Run
  https://simplywall.st/stocks/us/capital-goods/nyse-gnrc/generac-holdings/news/generac-gnrc-stock-may-trade-at-a-discount-following-its-83
  > Generac Holdings has ridden a surge of interest in backup power for AI data centers, and the share price has moved sharply over recent years, so the obvious question is whether the business is now priced in line with the cash it can realistically generate.
- Fri 25 Dec | 24/7 Wall St. | "The Bulk Power Overhang Is Over": Why Generac Stock Keeps Surging
  https://247wallst.com/investing/2026/12/25/the-bulk-power-overhang-is-over-why-generac-stock-keeps-surging/
  > “The Bulk Power Overhang Is Over”: Why Generac Stock Keeps Surging Generac (NYSE:GNRC | GNRC Price Prediction) closed at $239.55 on Thursday, Dec. 24, 2026, up 6.41%. It was the biggest gain in the S&P 500 in a holiday-shortened session and the stock’s highest close since July 6, 2026.
- Fri 25 Dec | MEXC | Why Is Generac (GNRC) Stock Up 6%? What the DOE Grid Proposal Means for Data Centers
  https://www.mexc.com/crypto-pulse/article/why-is-generac-gnrc-stock-up-6-what-the-doe-grid-proposal-means-for-data-centers-205113
  (page: did not load (403))
- Fri 25 Dec | Investing.com South Africa | Dell, Generac among market cap stock movers on Thursday By Investing.com
  https://za.investing.com/news/stock-market-news/dell-generac-among-market-cap-stock-movers-on-thursday-93CH-4643795
  (page: did not load (403))
## TPR +5.8%  Tapestry  (missed session 2026-12-24)
- Fri 25 Dec | 재경일보 | Tapestry Shares Advance as Retail Sector Gains Momentum in New York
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
- Changed since the last run: nothing by 10 points or more.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.1, +116%), AMOC (P/E 4.1, +100%), MASR (P/E 4.6, +89%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, MCQE, PRDC, MTIE, ZMID, AMIA, VALU, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-26. Open each story before using it.
## COMI  (8 leads)
- Sat 26 Dec | بوابة المصرف | بطاقة ISIC من CIB .. وسيلة دفع للطلاب وخصومات تصل إلى 50% في 130 دولة
  https://www.almasraf.news/بطاقة-isic-من-cib-وسيلة-دفع-للطلاب-وخصومات-تص/
  > تقدم بطاقة ISIC المدفوعة مقدمًا من البنك التجاري الدولي – مصر (CIB) تجربة مصرفية تستهدف الطلاب، من خلال الجمع بين سهولة إدارة المصروفات اليومية وإمكانية التسوق محليًا ودوليًا، والاستفادة من شبكة واسعة من الخصومات والعروض الطلابية.
- Fri 25 Dec | بنكي | بطاقة الخصم المباشر — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/debit-cards/1608
  > بطاقة خصم مباشر بالجنيه المصري، تناسب المعاملات من رصيد الحساب، مع مراعاة رسوم السحب والإصدار وحدود الاستخدام الدولي. - حد السحب اليومي 4% بحد أدنى 20 ج.م - سهلة التحكم: اتحكم في مصروفاتك بسهولة من خلال اكثر من 1000 ماكينة صراف الي
- Fri 25 Dec | بنكي | للطلاب من عمر 12 عامًا.. مزايا وشروط الحصول على بطاقة ISIC المدفوعة مقدمًا من CIB
  https://www.bankygate.com/204539
  > يقدم البنك التجاري الدولي – مصر CIB بطاقة ISIC المدفوعة مقدمًا، المصممة خصيصًا للطلاب، لتوفير وسيلة سهلة وآمنة لإدارة المصروفات اليومية، إلى جانب الاستفادة من مجموعة متنوعة من الخصومات والعروض الحصرية داخل مصر وخارجها.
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
## ETEL  (4 leads)
- Fri 25 Dec | خبر صح | الحق في الأجر التأميني لمعاشات «المصرية للاتصالات» لا يسقط بالتقادم
  https://watan.khabars7.com/357966/الحق-في-الأجر-التأميني-لمعاشات-المصرية-للاتصالات-لا-يسقط-بالتقادم
  > الحق في الأجر التأميني لمعاشات «المصرية للاتصالات» لا يسقط بالتقادم في أروقة المحاكم العمالية، لا تكون المعركة القانونية حول أرقام أو مواد جامدة فحسب، بل حول حق إنساني بسيط:
- Thu 24 Dec | TradingView | Telecom Egypt Market Cap – EGX:ETEL
  https://www.tradingview.com/symbols/EGX-ETEL/financials-market-cap/
  > Current and historical market cap As of Dec 26, 2026, Telecom Egypt market cap is 247.27 B EGP. It moves with the ETEL stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Telecom Egypt valuation.
- Thu 24 Dec | اليوم السابع | المصرية للاتصالات تسجل 82 ميجابت في الثانية لسرعة تنزيل الإنترنت خلال الربع الثالث
  https://m.youm7.com/amp/2026/12/24/المصرية-للاتصالات-تسجل-82-ميجابت-في-الثانية-لسرعة-تنزيل-الإنترنت/7667311
  > المصرية للاتصالات تسجل 82 ميجابت في الثانية لسرعة تنزيل الإنترنت خلال الربع الثالث [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
## SWDY  (3 leads)
- Fri 25 Dec | جامعة سوهاج | Sohag University signs a cooperation protocol with Elsewedy Electric Company to train and qualify students and graduates and provide job opportunities
  https://www.sohag-univ.edu.eg/ar/sohag-university-signs-a-cooperation-protocol-with-elsewedy-electric-company-to-train-and-qualify-students-and-graduates-and-provide-job-opportunities/
  > Hassan Al-Noamani, President of Sohag University, stated that the university signed a joint cooperation protocol with Elsewedy Electric Company, with the aim of implementing joint programs to qualify and train university students and graduates, and prepare qualified cadres to meet the needs of various companies and institutions.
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
## FWRY  (3 leads)
- Thu 24 Dec | CNBC عربية | فوري المصرية تحصل على موافقة مبدئية بإضافة "التخصيم" لنشاطها
  https://www.cnbcarabia.com/158689
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | جريدة المال | بحوث نعيم توصي بشراء سهم فوري بسعر مستهدف 22.50 جنيه
  https://almalnews.com/2155982/بحوث-نعيم-توصي-بشراء-سهم-فوري-بسعر/
  (page: only 37 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | Alayam.com | «بنفت» ترفع سقف تحويلات «فوري» عبر تطبيقها لـ 45 ألف دينار
  https://www.alayam.com/alayam/economic/1156051/News.html
  (page: did not load (403))
## ABUK  (8 leads)
- Fri 25 Dec | بوابة الأهرام | تغييرات هجومية في المقاولون العرب قبل لقاء أبوقير للأسمدة
  https://gate.ahram.org.eg/News/6039582.aspx
  (page: did not load (403))
- Thu 24 Dec | https://www.youlyou.com/ | موبكو وأبوقير للأسمدة يقودان ارتفاعات الأسهم الكبيرة بالبورصة اليوم
  https://www.youlyou.com/127980
  > 1- تصدر سهم مصر لإنتاج الأسمدة «موبكو» ارتفاعات الأسهم القيادية بالبورصة المصرية بنسبة 3.04% ليغلق عند 36.29 جنيه. 2- ارتفع سهم أبوقير للأسمدة والصناعات الكيماوية بنسبة 2.72% إلى 71.01 جنيه، تلاه سهم راية القابضة بارتفاع 2.41% إلى 5.94 جنيه. 3- سجل سهم إيديتا للصناعات الغذائية صعودا بنسبة 2.07% ليغلق عند 22.14 جنيه.
- Thu 24 Dec | بوابة أخبار اليوم الإلكترونية | أبوقير للأسمدة تستهدف 6.65 مليار جنيه أرباحًا قبل الضرائب في موازنة 2027
  https://akhbarelyom.com/news/newdetails/4928062/1/أبوقير-للأسمدة-تستهدف-665-مليار-جنيه-أرب
  > أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية، في إفصاح للبورصة المصرية اليوم، عن أبرز القرارات التي أقرها مجلس إدارتها خلال اجتماعه المنعقد أمس الأربعاء، وتصدّرها الاعتماد الإجماعي للإطار العام لمشروع الموازنة التخطيطية للعام المالي 2027، إلى جانب تغييرات في ملف مراجعة الحسابات.
- Thu 24 Dec | مصر تايمز | أبوقير للأسمدة تستهدف تحقيق إيرادات بقيمة 33.24 مليار جنيه خلال العام المالي 2027
  https://www.masrtimes.com/794284
  > أبوقير للأسمدة تستهدف تحقيق إيرادات بقيمة 33.24 مليار جنيه خلال العام المالي 2027 يوافق مجلس إدارة شركة أبو قير للأسمدة والصناعات الكيماوية، على اعتماد الإطار العام لمشروع الموازنة التخطيطية للشركة عن العام المالي 2027، وذلك خلال اجتماعه المنعقد يوم الأربعاء 23 ديسمبر 2026. أبو قير للأسمدة تعتمد الموازنة التخطيطية للعام المالي 2027
- Thu 24 Dec | آراب فاينانس | Abu Qir Fertilizers targets EGP 6.65B in 2027 pre-tax profits
  https://www.arabfinance.com/en/news/newdetails/abu-qir-fertilizers-targets-pre-tax-profits-in-2027
- Thu 24 Dec | خبري نيوز | أكثر من 33.2 مليار جنيه إيرادات متوقعة في موازنة أبو قير للأسمدة للعام المالي 2027
  https://khabrynews.com/219674/
- Thu 24 Dec | مجلة البوصلة الاقتصادية | "أبوقير للأسمدة" تستهدف تسجيل أرباح بقيمة 6.6 مليار جنيه خلال 2027
  https://alboslanews.com/أسواق-مال/أبوقير-للأسمدة-تستهدف-تسجيل-أرباح-بقيمة-66-مليار-جنيه-خلال-2027-432909
- Thu 24 Dec | اليوم السابع | 33 مليار إيرادات و6.65 مليار أرباح.. اعرف خطة أبوقير للأسمدة للسنة الجاية
  https://www.youm7.com/story/2026/12/24/33-مليار-إيرادات-و6-65-مليار-أرباح-اعرف-خطة-أبوقير/7666851
## HRHO  (8 leads)
- Fri 25 Dec | TradingView | EFG Holding S.A.E. Market Cap – EGX:HRHO
  https://www.tradingview.com/symbols/EGX-HRHO/financials-market-cap/
  > Current and historical market cap As of Dec 26, 2026, EFG Holding S.A.E. market cap is 36.63 B EGP. It moves with the HRHO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives EFG Holding S.A.E.
- Fri 25 Dec | followict | هل تتحقق توقعات «هيرميس» بشأن ارتفاع أسعار خدمات الاتصالات في عام 2027؟
  https://followict.news/هل-تتحقق-توقعات-هيرميس-بشأن-ارتفاع-أ/
  > تتوقع قراءة بحثية حديثة لشركة «إي إف جي هيرميس» إمكانية إقرار زيادات جديدة في أسعار خدمات الاتصالات بالسوق المصرية خلال عام 2027، استناداً إلى تبعات تحركات سعر الصرف في 2026 واستمرار ما وصفته بـ«النهج التنظيمي المرن» تجاه ضوابط التسعير. [Figures on the page: unaudited or preliminary; first half. Check which one each figure is.]
- Fri 25 Dec | المشهد اليمني | "أرتيكس" و"هيرميس" في الواجهة.. كيف حوّل الذكاء الاصطناعي الاختراقات إلى "جرائم مؤتمتة" بأوامر بسيطة؟
  https://www.almashhad.news/news/514577
  > "أرتيكس" و"هيرميس" في الواجهة.. كيف حوّل الذكاء الاصطناعي الاختراقات إلى "جرائم مؤتمتة" بأوامر بسيطة؟ سجلات "هيرميس" تكشف سباق السرعة لا التخفي أظهرت سجلات استعادها فريق سيمينيلي حول أداة "هيرميس" - وهي عميل ذكاء اصطناعي مفتوح المصدر أُطلق في أبريل لتنفيذ المهام بشكل مستقل - أن المهاجمين يفضلون السرعة على السرية.
## CLHO  (1 leads)
- Thu 24 Dec | TradingView | Cleopatra Hospital Company Market Cap – EGX:CLHO
  https://www.tradingview.com/symbols/EGX-CLHO/financials-market-cap/
  > Current and historical market cap As of Dec 26, 2026, Cleopatra Hospital Company market cap is 18.92 B EGP. It moves with the CLHO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Cleopatra Hospital Company valuation.
## JUFO  (7 leads)
- Sat 26 Dec | https://jeeltoday.com/ | لولوه الدوسري.. «جهينة الشعر» وقصيدة لا تختصرها الأصوات
  https://jeeltoday.com/لولوه-الدوسري-جهينة-الشعر-وقصيدة-لا/
  > كان أول جمهور للشاعرة لولوه الدوسري أمها ومعلماتها. في حفل التخرج، أرادت أن ترد لوالدتها بعض الجميل، فألقت قصيدة شكر. ألقت قصيدة «وطن عمري»، فأطلق عليها الشاعر حمد السعيد لقب «جهينة الشعر». حصلت على 44 درجة من لجنة التحكيم، وبقي التأهل معلقًا بأصوات الجمهور. (شاعر المليون) ولقب (جهينة الشعر)
- Fri 25 Dec | جهينة نيوز | جهينة نيوز تهنئ بعيد الميلاد المجيد
  https://johinanews.com/article/298478
  (page: only 45 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | جريدة المستقبل | زيادة 2 جنيه في أسعار عصائر جهينة وبيتي
  https://www.elmostaqbal.com/886353/زيادة-2-جنيه-في-أسعار-عصائر-جهينة-وبيتي/
  > أعلن حازم المنوفي، عضو شعبة المواد الغذائية بالاتحاد العام للغرف التجارية، عن ارتفاع أسعار عصائر جهينة وبيتي بواقع 2 جنيه في العبوة حجم 235 مل. وقال “المنوفي”، في تصريحات إعلامية، إن نسبة الزيادة في أسعار العصائر وصلت إلى 20%، ومشيرًا إلى أنه بدأ تطبيق الزيادة في الأسواق المحلية اعتبارًا من أمس الأربعاء.
## ALCN  (3 leads)
- Wed 23 Dec | موقع الموقع | صناع الخير والإسكندرية لتداول الحاويات تسلمان مراكب صيد حديثة وتوزعان البطاطين على الأسر الأولى بالرعاية
  https://almawq3.com/صناع-الخير-والإسكندرية-لتداول-الحاوي/
  > كتبت – ماري نادي
- Wed 23 Dec | بوابة دار المعارف | نتائج البحث عن : شركة الإسكندرية لتداول الحاويات والبضائع
  https://daralmaref.com/Search/شركة-الإسكندرية-لتداول-الحاويات-والبضائع-.aspx?from=body
  (page: did not load (403))
- Wed 23 Dec | اليوم السابع | صناع الخير وشركة الإسكندرية لتداول الحاويات تسلمان مراكب صيد وتوزعان عددا من البطاطين
  https://m.youm7.com/amp/2026/12/23/صناع-الخير-وشركة-الإسكندرية-لتداول-الحاويات-تسلمان-مراكب-صيد-وتوزعان/7665970
  > صناع الخير وشركة الإسكندرية لتداول الحاويات تسلمان مراكب صيد وتوزعان عددا من البطاطين
## MFPC  (3 leads)
- Fri 25 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | https://www.youlyou.com/ | موبكو وأبوقير للأسمدة يقودان ارتفاعات الأسهم الكبيرة بالبورصة اليوم
  https://www.youlyou.com/127980
  > 1- تصدر سهم مصر لإنتاج الأسمدة «موبكو» ارتفاعات الأسهم القيادية بالبورصة المصرية بنسبة 3.04% ليغلق عند 36.29 جنيه. 2- ارتفع سهم أبوقير للأسمدة والصناعات الكيماوية بنسبة 2.72% إلى 71.01 جنيه، تلاه سهم راية القابضة بارتفاع 2.41% إلى 5.94 جنيه. 3- سجل سهم إيديتا للصناعات الغذائية صعودا بنسبة 2.07% ليغلق عند 22.14 جنيه.
- Thu 24 Dec | مباشر | سعر سهم مصر لإنتاج الأسمدة ش م م (موبكو) - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/MFPC
  (page: only 42 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (1 leads)
- Wed 23 Dec | فيتو | الزمالك يتمسك بحقه في الحصول على نصف سعة المدرجات أمام الشرقية للدخان
  https://www.vetogate.com/5797353
  > الزمالك يتمسك بحقه في الحصول على نصف سعة المدرجات أمام الشرقية للدخان أكد مصدر مسؤول بنادي الزمالك أن إدارة القلعة البيضاء أبلغت اتحاد الكرة بتمسكها بالحصة المخصصة لجماهير الفريق خلال مواجهة الشرقية للدخان، المقرر إقامتها يوم 31 ديسمبر الجاري، على ستاد هيئة قناة السويس، ضمن منافسات بطولة كأس مصر.
## BQDC  (8 leads)
- Sat 26 Dec | الجريدة العقارية | بنك القاهرة يطرح قرضًا لتمويل عضوية الأندية يصل إلى 500 ألف جنيه.. تعرف على الشروط والأوراق المطلوبة
  https://www.aleqaria.com.eg/post/details/363410/بنك-القاهرة-يطرح-قرضًا-لتمويل-عضوية-الأندية-يصل-إلى-500-ألف-جنيه..-تعرف-على-الشروط-والأوراق-المطلوبة
  > أعلن بنك القاهرة إتاحة برنامج تمويلي مخصص لسداد قيمة عضويات الأندية الرياضية، بقروض تبدأ من 30 ألف جنيه وتصل إلى 500 ألف جنيه، مع فترات سداد تصل إلى 7 سنوات، بما يمنح العملاء فرصة الحصول على عضويات الأندية والاستفادة من خدماتها دون سداد كامل قيمتها دفعة واحدة.
- Fri 25 Dec | إقرأ نيوز | بنك القاهرة يوضح إمكان الشراء بالبطاقة الافتراضية عبر القاهرة كاش
  https://www.iqraa.news/article/503935/
  > أوضح بنك القاهرة أن عملاءه يمكنهم الشراء عبر رقم البطاقة الافتراضية للمدفوعات الإلكترونية VCN من خلال محفظة «القاهرة كاش». وجاء التوضيح بعدما بحث كثير من العملاء عن مدى إتاحة هذه الخدمة داخل التطبيق بينما أكد البنك أن المحفظة بالفعل تدعم عمليات الشراء بهذا الرقم الافتراضي، إلى جانب مجموعة أخرى من الخدمات اليومية.
- Fri 25 Dec | فيتو | بنك القاهرة يوضح حقيقة الشراء باستخدام البطاقة الافتراضية عبر محفظة "القاهرة كاش"
  https://www.vetogate.com/5798516
  > بنك القاهرة يوضح حقيقة الشراء باستخدام البطاقة الافتراضية عبر محفظة "القاهرة كاش" يبحث عملاء بنك القاهرة عن إجابة حول إمكانية الشراء من رقم البطاقة الافتراضية للمدفوعات عبر الإنترنت عبر خدمات المحفظة كاش. وأوضح مسؤولون بنك القاهرة أن يمكن بالفعل في خدمات المحفظة إجراء عمليات شراء من خلال VCN (رقم البطاقة الافتراضية للمدفوعات عبر الإنترنت).
## EGAL  (1 leads)
- Fri 25 Dec | اليوم السابع | سبقت الزمن.. مصر للألومنيوم سجلت في سبتمبر مبيعات أكتوبر بـ503 ملايين جنيه
  https://www.youm7.com/story/2026/12/26/سبقت-الزمن-مصر-للألومنيوم-سجلت-في-سبتمبر-مبيعات-أكتوبر-بـ503/7668545
  > أبدى الجهاز المركزي للمحاسبات استنتاجًا متحفظًا على القوائم المالية الدورية لشركة مصر للألومنيوم عن الفترة المنتهية في 30 سبتمبر 2026، بعد رصد عدد من الملاحظات المحاسبية، شملت إثبات إيرادات مبيعات بقيمة 503 ملايين جنيه عن شحنات تمت بعد انتهاء الفترة المالية، وعدم تقييم استثمارات في أسهم شركتين بالقيمة العادلة، فضلًا عن ملاحظات تتعلق بتكاليف الإنتاج ...
## AMOC  (3 leads)
- Thu 24 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - حركة السعر | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/price-movement
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | آراب فاينانس | أموك تضاعف أرباحها وتحقق 3.474 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/أموك-تضاعف-أرباحها-وتحقق-3و474-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | جريدة المال | تعليم الإسكندرية يوقع شراكة لتطوير مدرسة أموك التطبيقية
  https://almalnews.com/2155929/تعليم-الإسكندرية-يوقع-شراكة-لتطوير-مدرسة-أموك/
  > وقّعت مديرية التربية والتعليم بالإسكندرية بروتوكول تعاون لتطوير وتشغيل مدرسة «أموك» للتكنولوجيا التطبيقية، بالشراكة مع شركة الإسكندرية للزيوت المعدنية «أموك» ومؤسسة مصر الخير، في إطار التوسع في مسارات التعليم الفني والتكنولوجي وربط مخرجات التعليم باحتياجات القطاعات الإنتاجية والصناعية.
## SKPC  (2 leads)
- Thu 24 Dec | مباشر | سيدى كرير للبتروكيماويات - سيدبك (SKPC) - الإدارة | مباشر
  https://www.mubasher.info/markets/EGX/stocks/SKPC/management
  (page: only 6 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | TradingView | Sidi Kerir Petrochemicals Market Cap – EGX:SKPC
  https://www.tradingview.com/symbols/EGX-SKPC/financials-market-cap/
  > Current and historical market cap As of Dec 26, 2026, Sidi Kerir Petrochemicals market cap is 16.44 B EGP. It moves with the SKPC stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Sidi Kerir Petrochemicals valuation.
## EFID  (7 leads)
- Fri 25 Dec | TradingView | Edita Food Industries SAE Market Cap – EGX:EFID
  https://www.tradingview.com/symbols/EGX-EFID/financials-market-cap/
  > Current and historical market cap As of Dec 26, 2026, Edita Food Industries SAE market cap is 46.37 B EGP. It moves with the EFID stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Edita Food Industries SAE valuation.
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
- Wed 23 Dec | ايكونومي بلس | "إيديتا" توقع اتفاقية تصنيع لدى الغير لتوسيع إنتاج المقرمشات
  https://economyplusme.com/ar/news/35039
- Wed 23 Dec | جريدة المال | إيديتا توقع اتفاقية تصنيع مع فيوتشر فودز لتعزيز قدراتها الإنتاجية بقطاع المقرمشات
  https://almalnews.com/2155811/إيديتا-توقع-اتفاقية-تصنيع-مع-فيوتشر-فودز/
## AAPL  (8 leads)
- Sat 26 Dec | Aju Press | Apple's Stock Rises 27% This Year Despite Reduced AI Investment, Outpacing Big Tech Rivals
  https://www.ajupress.com/view/20261226112470857
  > As global big tech companies pour massive funds into securing dominance in the artificial intelligence (AI) market, Apple has recorded a relatively high stock price increase by focusing on restrained investments and shareholder returns.
- Fri 25 Dec | FourWeekMBA | Apple Stock (AAPL) Is Up 27.2% in 2026, With 4 Days Left
  https://fourweekmba.com/ai-apple-stock-aapl-2026-scorecard-up-27-percent-4-trading-days-left/
  (page: did not load (403))
- Fri 25 Dec | TradingView | How big is a normal day for Apple stock for NASDAQ:AAPL by chanceuponatrade
  https://www.tradingview.com/chart/AAPL/6JQfowsw-How-big-is-a-normal-day-for-Apple-stock/
  > "Apple is down 1 percent today." Is that news, or just a Tuesday? You can only answer that if you know what a normal day looks like for this stock. I counted the last 251 trading days, up to 24 December, from one close to the next:
## MSFT  (8 leads)
- Sat 26 Dec | Blockchain News | Microsoft (MSFT) Stock Price Prediction: Citi trims target to $650 as MSFT holds $464 support
  https://blockchain.news/news/20261226-price-prediction-target-msft-citi-trims-to-650-as-msft
  > Price action is still pinned under the key resistance band Microsoft (MSFT) was last quoted at $464.21, down 0.23% on the day, with the market sitting between immediate support at $463.46 and immediate resistance at $465.72. Strong resistance is marked at $467.22. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Fri 25 Dec | TIKR.com | Opinion: Cyber Names “Like Okta Are Going to Be on the Table.” Microsoft and Alphabet Have the Cash to Buy
  https://www.tikr.com/blog/okta-stock-takeover-microsoft-alphabet
  > - Investor Rick Heitzman expects hyperscalers to start buying smaller public security companies like Okta (OKTA) in 2027. CrowdStrike has already agreed to buy a security company for about $43.9 billion.
- Fri 25 Dec | TIKR.com | Satya Nadella: Cyber Defense Will Be “a Permanent Tax on the World.” Who Collects: Microsoft or Palo Alto?
  https://www.tikr.com/blog/satya-nadella-cyber-tax-microsoft-vs-palo-alto
  > - Microsoft (MSFT) CEO Satya Nadella warned that AI is making cyber defense “a permanent tax on the world,” and cybersecurity stocks hit a record this week. - Specialists like Palo Alto Networks (PANW) and CrowdStrike (CRWD) collect that tax as their whole business.
## NVDA  (8 leads)
- Sat 26 Dec | Yahoo Finance UK | 3 reasons why Nvidia stock could rise 63.7% and beat the S&P 500 in 2027
  https://uk.finance.yahoo.com/news/3-reasons-why-nvidia-stock-094500975.html
  > Nvidia (NASDAQ:NVDA) stock has endured a nightmare run since hitting October's record highs. Several emerging threats mean it's now 25.2% cheaper than at the start of the year. By comparison, the broader S&P 500 has risen 6.5%. Like many AI-linked stocks, Nvidia's shares have sunk as worries over a sector bubble have grown.
- Sat 26 Dec | Yahoo Finance UK | I asked ChatGPT to find me the next ‘Nvidia stock’ and it gave me this…
  https://uk.finance.yahoo.com/news/asked-chatgpt-next-nvidia-stock-083658293.html
  > Nvidia stock may have come off the boil in 2026, but it's still been a monster winner long term. Anyone who invested £5k in the chipmaker a decade ago and held on through all the ups and downs would have made a small fortune.
- Sat 26 Dec | The Motley Fool | SpaceX Could Be Worth This Much if Its Nvidia-Powered Space Data Centers Take Off
  https://www.fool.com/investing/2026/12/26/spacex-could-be-worth-this-much-if-its-nvidia-powered-space-data-centers-take-off/
  > By Ryan Vanzo – - Estimates for orbital computing range from a niche market to hundreds of billions of dollars a year. Space Exploration Technologies (SPCX +0.15%) is already one of the largest artificial intelligence infrastructure companies on Earth. Its AI segment generated $7.56 billion of its $14.6 billion in third-quarter revenue. [Figures on the page: nine months; one quarter. Check which one each figure is.]
## AMZN  (8 leads)
- Sat 26 Dec | Yahoo Finance | Amazon Stock Is Rewriting Digital Advertising Around The Buy Button
  https://finance.yahoo.com/media-advertising/articles/amazon-stock-rewriting-digital-advertising-051035525.html
  > Amazon's sudden push into online car shopping is not just about selling vehicles. It turns its massive traffic into a magnet for ad dollars and shopper data. This article breaks down three stocks exposed to that Amazon Autos story, and why that matters for your watchlist today.
- Sat 26 Dec | Investor's Business Daily | Dow Jones Futures: Will Market Extend Santa Claus Rally? Amazon, SpaceX, Visa Lead 10 Stocks Near Buy Points
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-bullish-move-into-christmas-amazon-spacex-visa-near-buy-points/
  (page read: it never names the company, so probably not about it: skip)
- Fri 25 Dec | Pluang | U.S. online holiday sales rose 13.7%, but the article says a strong season alone may not make Amazon stock a buy.
  https://pluang.com/en/news-feed/saham-amazon-pertumbuhan-penjualan-liburan-dan-prospek-aws
  (page: did not load (403))
## GOOGL  (8 leads)
- Sat 26 Dec | Nasdaq | Alphabet Stock Is Down About 27% From Its Record. Here's Where I Think It Will Be in 3 Years.
  https://www.nasdaq.com/articles/alphabet-stock-down-about-27-its-record-heres-where-i-think-it-will-be-3-years
  (page: did not load (TimeoutError))
- Fri 25 Dec | The Motley Fool | Forget Alphabet: Berkshire Hathaway's Biggest AI Opportunity Might Be Hiding in Plain Sight
  https://www.fool.com/investing/2026/12/25/forget-alphabet-berkshire-hathaway-s-biggest-ai-opportunity-might-be-hiding-in-plain-sight/
  > - Berkshire’s Alphabet stake grants the conglomerate exposure to the AI revolution. - Its energy business may be an even more important asset in the AI race. Last year, Berkshire Hathaway (BRKA +0.33%) (BRKB +0.41%) initiated a position in Alphabet (GOOG +1.30%) (GOOGL +1.21%), a leader in cloud computing and artificial intelligence (AI).
- Fri 25 Dec | FourWeekMBA | Alphabet Stock (GOOGL) Down 6.4% in 2026, 27% Off Its High
  https://fourweekmba.com/ai-alphabet-stock-googl-down-6-4-percent-in-2026/
  (page: did not load (403))
## META  (8 leads)
- Sat 26 Dec | TIKR.com | Anthropic “Has Never Made a Profit (With Some Asterisks Around Q2)” and Is Worth More Than Meta. Buy Meta?
  https://www.tikr.com/blog/anthropic-has-never-made-a-profit-with-some-asterisks-around-q2-and-is-worth-more-than-meta-buy-meta?
  > - Anthropic (ANT) reached a market capitalization of approximately $2.15 trillion on Dec. 24 despite generating just 15% of the trailing revenue of Meta Platforms (META). - Arista Networks (ANET), a beneficiary of Meta’s AI infrastructure investments, grew its third-quarter revenue by 58.5%.
- Sat 26 Dec | Seeking Alpha | The Long-Term Strong Buy Bull Case For Meta (NASDAQ:META)
  https://seekingalpha.com/article/4980362-meta-long-term-strong-buy-bull-case
  (page: did not load (403))
- Sat 26 Dec | Yahoo Finance | What Does Meta Platforms (META) Dutch Smart Glasses Ban Mean For AI?
  https://finance.yahoo.com/technology/ai/articles/does-meta-platforms-meta-dutch-040954869.html
  > - Meta Platforms (NasdaqGS:META) has been ordered by a Dutch court to halt sales of its Ray-Ban and Oakley smart glasses in the Netherlands. - The ruling cites serious privacy concerns and alleged breaches of the EU's GDPR linked to audio and video capture by the devices.
## TSLA  (8 leads)
- Sat 26 Dec | FXLeaders | SpaceX Stock Eyes $250 as Tesla Merger Talk Returns, TSLA Targets $500 on Analysts Upgrades
  https://www.fxleaders.com/news/2026/12/25/spacex-stock-eyes-250-as-tesla-merger-talk-returns-tsla-targets-500-on-analysts-upgrades/
  > SpaceX Stock Eyes $250 as Tesla Merger Talk Returns, TSLA Targets $500 on Analysts Upgrades Tesla and SpaceX SPCX stock is recovering as stronger European vehicle sales, expanding space infrastructure and bullish analyst forecasts improve sentiment, with Wedbush's Dan Ives predicting a potential merger between the companies in 2027.
- Sat 26 Dec | Yahoo Finance | Elon Musk's Net Worth Nears $1 Trillion Again as Investors Move Past the Tesla and SpaceX Merger
  https://finance.yahoo.com/markets/stocks/articles/elon-musks-net-worth-nears-023007112.html
  > Benzinga and Yahoo Finance LLC may earn commission or revenue on some items through the links below. - Elon Musk's net worth is approaching $1 trillion again as investors look past uncertainty surrounding a potential Tesla-SpaceX merger and refocus on the value of his business empire.
- Fri 25 Dec | Foreign Policy Journal | GM (NYSE: GM) Earns More Than Tesla (NASDAQ: TSLA) Yet Trades At A Fraction Of Its Value As Detroit Quietly Wins 2026
  https://www.foreignpolicyjournal.com/2026/12/25/gm-nyse-gm-earns-more-than-tesla-nasdaq-tsla-yet-trades-at-a-fraction-of-its-value-as-detroit-quietly-wins-2026/
  > General Motors (NYSE: GM) generated $3.88 billion in trailing earnings over the past year, edging out Tesla’s (NASDAQ: TSLA) $3.22 billion, yet commands a market value of just $77.3 billion against Tesla’s $1.55 trillion.
## JPM  (8 leads)
- Sat 26 Dec | FourWeekMBA | JPMorgan Stock (JPM) Down 3.3% in 2026, 14.7% Off Its High
  https://fourweekmba.com/ai-jpmorgan-stock-jpm-down-3-3-percent-in-2026/
  (page: did not load (403))
- Sat 26 Dec | Livemint | US Markets: Michael Burry dumps Nvidia for Broadcom in 2027; Why JPMorgan, Bernstein and Jefferies see upside
  https://www.livemint.com/market/stock-market-news/us-markets-michael-burry-dumps-nvidia-for-broadcom-in-2027-why-jpmorgan-bernstein-and-jefferies-see-upside-11798248141171.html
  > Broadcom (AVGO) is emerging as a key contender in the artificial intelligence (AI) chip race, attracting bullish calls from Wall Street and investors who are increasingly looking beyond Nvidia's (NVDA) dominance.
- Fri 25 Dec | Yahoo Finance UK | JPMorgan Chase & Co. (JPMPRE) balance sheet
  https://uk.finance.yahoo.com/quote/JPMPRE/balance-sheet/
  (page: did not load (404))
## XOM  (8 leads)
- Sat 26 Dec | Kalkine Media | Exxon Mobil (NYSE:XOM) Stands Tall Over Every Energy Rival In The Value Ranking
  https://kalkinemedia.com/us/stocks/energy/exxon-mobil-nysexom-stands-tall-over-every-energy-rival-in-the-value-ranking
  > - Exxon Mobil leads energy stocks by a wide margin over Chevron. - Shell and TotalEnergies stand out with liquefied gas and power businesses.
- Sat 26 Dec | JPT Homepage | ExxonMobil Reaches FID on $13.85 Billion Papua LNG Project
  https://jpt.spe.org/exxonmobil-reaches-fid-on-13-85-billion-papua-lng-project
  > ExxonMobil and its partners have sanctioned the $13.85 billion Papua LNG project in Papua New Guinea, with first gas expected by year-end 2031.
- Sat 26 Dec | Blueprint Newspapers | ExxonMobil honours Sahara group for 30 years of energy, infrastructure devt
  https://blueprint.ng/exxonmobil-honours-sahara-group-for-30-years-of-energy-infrastructure-devt/
  > ExxonMobil affiliates in Nigeria have commended Sahara Group for its contributions to energy access, infrastructure development, and community empowerment over the past three decades, describing the company’s growth as “evidence of the capacity of African enterprises” to compete and thrive on the global stage.
## AVGO  (8 leads)
- Sat 26 Dec | Yahoo Finance | Michael Burry Warns Netflix Could Make A 'Big Dumb Deal' After Warner Bros Discovery Setback — Turns Bullish On Broadcom
  https://finance.yahoo.com/markets/stocks/articles/michael-burry-warns-netflix-could-071953599.html
  > - Burry said he believes Netflix's growth story is entering a more mature phase, with subscriber additions becoming less important and advertising and price increases taking on a bigger role.
- Sat 26 Dec | bloomingbit | ‘Nvidia’s Reign Is Ending’: ‘Big Short’ Investor Michael Burry Picks Broadcom as the Next Winner
  https://en.bloomingbit.io/feed/news/127394
  > ‘Nvidia’s Reign Is Ending’: ‘Big Short’ Investor Michael Burry Picks Broadcom as the Next Winner - Michael Burry said he bought Broadcom shares, arguing that the era of Nvidia dominance is fading and that Broadcom will emerge as the winner as AI becomes more localized and compact.
- Sat 26 Dec | Seeking Alpha | Broadcom's Earnings Growth Is Spectacular, But How Much Is Already Priced In?
  https://seekingalpha.com/article/4980350-broadcoms-earnings-growth-is-spectacular-but-how-much-is-already-priced-in
  (page: did not load (403))
## BRK.B  (8 leads)
- Sat 26 Dec | Yahoo Finance | Warren Buffett Left His Wife $100 Million in Trust. Nebraska Law Could Let Her Claim Up to Half His Estate
  https://finance.yahoo.com/real-estate/articles/warren-buffett-left-wife-100-094058236.html
  > - Nebraska's elective share lets Astrid Menks Buffett claim up to half the augmented estate, and only a written waiver she signed could erase that right. - Her window to file runs at least nine months after death, and the clock keeps ticking regardless of who approved the will.
- Sat 26 Dec | TIKR.com | A $9.4 Billion Fund Has 18% of Its Stock Portfolio in Berkshire Hathaway, Which Is Up 18% Since Sept. 30
  https://www.tikr.com/blog/a-9-4-billion-fund-has-18-of-its-stock-portfolio-in-berkshire-hathaway-which-is-up-16-since-sept-30?ref=yahoofinance&tlnk=yf-261226-gc5x793m
  > - On its Sept. 30 13F, a $9.45 billion firm had 18% of its US stocks in Berkshire Hathaway, worth $1.6 billion, ahead of Alphabet at 12% and Philip Morris International at 10%. - Berkshire stock has gained 18% since Sept. 30 and is 2% below its 52-week high.
- Sat 26 Dec | Nacionale | Is Berkshire Hathaway buying Delta stock? Yes, its stake is now past 10% under Greg Abel
  https://www.nacionale.com/en/articles/is-berkshire-hathaway-buying-delta-stock-greg-abel-10-percent-stake-airline
  (page: did not load (403))
## WMT  (8 leads)
- Sat 26 Dec | Pluang | Motley Fool’s Daniel Sparks says Walmart shares...
  https://pluang.com/en/news-feed/valuasi-saham-walmart-premium-dan-nilai-wajar
  (page: did not load (403))
- Sat 26 Dec | Nasdaq | Walmart Stock Costs About 3 Times as Much as Nvidia's for Every Dollar of Profit. Here's What I Think It's Worth.
  https://www.nasdaq.com/articles/walmart-stock-costs-about-3-times-much-nvidias-every-dollar-profit-heres-what-i-think-its
  (page: did not load (TimeoutError))
- Fri 25 Dec | Yahoo Finance | Walmart’s pricing controversy is now under federal scrutiny
  https://finance.yahoo.com/economy/policy/articles/walmart-pricing-controversy-now-under-231700763.html
  > Grocery prices have climbed nearly 22% over the five years ending in October 2026, Bureau of Labor Statistics data show. That pressure has left many shoppers wondering whether prices reflect a product's value or what retailers believe individual customers are willing to pay.
## V  (8 leads)
- Sat 26 Dec | FourWeekMBA | Visa Stock (V) Is Up 27.6% in 2026 and at a Record Close
  https://fourweekmba.com/ai-visa-stock-v-up-27-6-percent-in-2026/
  (page: did not load (403))
- Sat 26 Dec | Investor's Business Daily | Dow Jones Futures: Will Market Extend Santa Claus Rally? Amazon, SpaceX, Visa Lead 10 Stocks Near Buy Points
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-bullish-move-into-christmas-amazon-spacex-visa-near-buy-points/
  (page read: it never names the company, so probably not about it: skip)
- Sat 26 Dec | Business Standard | Visa exec sues hotel over losing $100K in jewellery during Fifa World Cup
  https://www.business-standard.com/world-news/visa-exec-sues-hotel-over-losing-100k-in-jewellery-during-fifa-world-cup-126122600026_1.html
  > Visa exec sues hotel over losing $100K in jewellery during Fifa World Cup Visa executive Emily McCall alleged that Manhattan's JW Marriott Essex House failed to return heirlooms she left in a room safe during a work assignment linked to the 2026 World Cup final A top Fifa executive's wife who works for Visa Inc.
## ORCL  (8 leads)
- Sat 26 Dec | FXLeaders | Oracle Faces $95 Billion AI Costs but Strong Cloud Earnings Help ORCL Stock Recuperate
  https://www.fxleaders.com/news/2026/12/25/oracle-faces-95-billion-ai-costs-but-strong-cloud-earnings-help-orcl-stock-recuperate/
  > Oracle Faces $95 Billion AI Costs but Strong Cloud Earnings Help ORCL Stock Recuperate Oracle stock ORCL is recovering after a difficult year, supported by strong cloud growth and record $638 billion contract backlog, although Michael Burry's warning, massive infrastructure spending and negative free cash flow continue to raise questions about the company's financial exposure.
- Fri 25 Dec | Rolling Out | Why Oracle’s $638 billion backlog has investors worried about OpenAI
  https://rollingout.com/2026/12/25/oracle-638-billion-backlog-openai/
  > Oracle’s cloud business is growing faster than almost anyone on Wall Street expected, but the company’s increasingly tight relationship with one customer, OpenAI, has investors nervous about just how much of that growth is riding on a single bet. How strong Oracle’s latest earnings actually were
- Fri 25 Dec | Pluang | Oracle shares rebounded 7% in a week but remain down 38% YTD as Michael Burry says the company could fail.
  https://pluang.com/en/news-feed/pemulihan-saham-oracle-target-150-utang-dan-peringatan-burry
  (page: did not load (403))
## COST  (8 leads)
- Fri 25 Dec | FourWeekMBA | Costco Stock (COST) Is Up 22% in 2026, 5.6% Below Its High
  https://fourweekmba.com/ai-costco-stock-cost-up-22-percent-in-2026/
  (page: did not load (403))
- Fri 25 Dec | Simply Wall St | Costco (COST) Just Put $489 Million Into Price Cuts And Wellness Aisles
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/costco-cost-just-put-489-million-into-price-cuts-and-wellnes
  > - Costco Wholesale (NasdaqGS:COST) is using a US$489 million tariff refund to fund broad price reductions on member staples. - The refund stems from a U.S. - Costco has expanded its wellness and sports nutrition lineup with brands such as Sports Research, BB LAB and TRUBAR protein bars.
- Fri 25 Dec | Yahoo Finance | Michael Burry Is Now Short Costco and Apple. Wall Street’s Safest Stocks Have a Valuation Problem
  https://finance.yahoo.com/markets/stocks/articles/michael-burry-now-short-costco-100250748.html
  > - Michael Burry has disclosed short positions in Costco, Apple and Coca-Cola, three of the widely owned stocks he calls the market's "Generals." - Costco trades at 46x forward earnings, about 22% above its 10-year average, while analysts expect revenue growth of about 9% in fiscal 2027.
## NFLX  (8 leads)
- Sat 26 Dec | Mena FN | Michael Burry Warns Netflix Could Make A 'Big Dumb Deal' After Warner Bros Discovery Setback - Turns Bullish On Broadcom
  https://menafn.com/1112165833/Michael-Burry-Warns-Netflix-Could-Make-A-Big-Dumb-Deal-After-Warner-Bros-Discovery-Setback-Turns-Bullish-On-Broadcom
  (page: did not load (TimeoutError))
- Sat 26 Dec | FourWeekMBA | Spotify Stock Is Up 7.0% in 2026; Netflix Is Down 30.0%
  https://fourweekmba.com/ai-spotify-stock-spot-up-7-percent-in-2026-netflix-down-30-percent/
  (page: did not load (403))
- Sat 26 Dec | Foreign Policy Journal | Netflix (NASDAQ: NFLX) P/E Ratio Halves As Stock Craters 33% — But Cheap Doesn't Mean It's A Buy
  https://www.foreignpolicyjournal.com/2026/12/26/netflix-nasdaq-nflx-p-e-ratio-halves-as-stock-craters-33-but-cheap-doesnt-mean-its-a-buy/
  > A valuation that has been sliced in half might look like an open invitation for bargain hunters, yet the story behind Netflix’s (NASDAQ: NFLX) dramatic 2026 collapse is more complicated than the numbers suggest. [Figures on the page: first half; one quarter. Check which one each figure is.]
## INTC  (8 leads)
- Sat 26 Dec | AD HOC NEWS | Alibaba stock linked to Intel's China AI-chip push
  https://www.ad-hoc-news.de/boerse/news/corporate-news/alibaba-stock-linked-to-intel-s-china-ai-chip-push/70701668
  > Alibaba was named on Tuesday, December 22, among Chinese technology companies linked to purchase commitments for Intel's Crescent Island artificial intelligence chips. Reuters reported that Alibaba, ByteDance and Tencent were among customers committed to buying more than 2 million chips combined.
- Sat 26 Dec | TradingView | Intel Corporation Stock 12‑Month Price Target Cut to $84.69, Implies 48% Upside
  https://www.tradingview.com/news/tradingview:29737b5e2eef6:0-intel-corporation-stock-12-month-price-target-cut-to-84-69-implies-48-upside/
  > Intel Corporation Stock 12‑Month Price Target Cut to $84.69, Implies 48% Upside Less than 1 min read - According to estimates from 39 analysts, Intel Corporation stock's average price target has fallen from $85.47 to $84.69, with forecasts ranging from $50 to $160 per share
- Fri 25 Dec | FourWeekMBA | Intel Stock (INTC) Is Up 54.7% in 2026, 60% Below Its High
  https://fourweekmba.com/ai-intel-stock-intc-up-54-7-percent-in-2026/
  (page: did not load (403))
## LLY  (8 leads)
- Sat 26 Dec | Simply Wall St | What Eli Lilly (LLY) Doubters Got Wrong
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/what-eli-lilly-lly-doubters-got-wrong
  > If you had bought Eli Lilly on 24 December 2025, you were choosing between a bullish story built on aging populations and GLP-1 scale and a cautious one focused on pricing pressure and dependence on a few blockbuster drugs. Holding Eli Lilly over the past year would have returned 26.0%, including dividends.
- Fri 25 Dec | AOL.co.uk | Not Eli Lilly. Not Novo Nordisk. This Could Be the Biggest Winner of the Next Wave of Obesity Drugs
  https://www.aol.co.uk/articles/not-eli-lilly-not-novo-230501000.html
  > - Viking Therapeutics’ leading obesity candidate posted impressive weight loss in mid-stage trials. - The company is testing both injectable and oral versions of the same candidate. patient in 10 who could benefit from GLP-1 weight loss drugs is currently taking them.
- Fri 25 Dec | Yahoo Finance | What Eli Lilly (LLY) Bulls Got Right
  https://finance.yahoo.com/markets/stocks/articles/eli-lilly-lly-bulls-got-210746027.html
  > Foundayo approvals, blockbuster GLP-1 sales and a string of high profile trials kept Eli Lilly in headlines this year, yet the shareholder payoff looks more modest at first glance. Holding Eli Lilly over the past year would have returned 26.1%, including dividends.
Read 90 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, EFIH, EMFD.
