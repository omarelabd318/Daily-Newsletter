# Desk brief, Tuesday, December 22, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-21 (17.0); Treasury yields to 2026-12-21 (10-year 5.02%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 235s (GitHub Actions). 2027-03-04 ETEL results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 47.8
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 17.5%, median P/E 9.1; cheapest ENGC +106%, AMOC +102%, MASR +83%; dearest VALU -55%, BTFH -62%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 140s (GitHub Actions). 
- **leads**: ok in 204s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 20 needed a retry.

## Since the last desk (2026-12-20, closes as of 2026-12-18)
- EGX sessions to cover: 2026-12-20, 2026-12-21. Flows still missing for: 2026-12-20, 2026-12-21 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,414.01 (+0.22%); EGX70 EWI 16,302.42 (+2.01%); USD/EGP 54.00 (-0.40%); Gold 21K 5,735.00 (-0.95%); Brent 90.61 (+0.66%); S&P 500 7,349.16 (+0.66%); Nasdaq 25,017.28 (+0.52%); Bitcoin 45,000.00 (-3.35%)
- Since the last desk's closes (2026-12-18): EGX30 +0.77%; EGX70 EWI +2.01%; USD/EGP -0.29%; Gold 21K -1.71%; Brent +1.06%; S&P 500 +2.12%; Nasdaq +2.45%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): none.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - AMOC: No clear trend: 18.0% below its 50-day average and 5.7% above the 200-day; RSI 25, washed out: below 30.
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 28, washed out: below 30.
    - COMI: No clear trend: 1.0% above its 50-day average and 3.8% below the 200-day; RSI 52, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - EGAL: Turning down: below both its 50-day average (11.6% under) and its 200-day (11.1% under), though the 50-day is still above the 200-day; RSI 25, washed out: below 30.
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 27, washed out: below 30; momentum turned down 4 sessions ago (MACD crossed its signal line).
    - MSFT: No clear trend: 8.3% below its 50-day average and 2.0% above the 200-day; RSI 46, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - TSLA: In an uptrend: above its 50-day average, which is above the 200-day; RSI 55, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX EASB (Egyptian Arabian Company for Securities Brokerage EAC) +10.4%; EGX FNAR (Al Fanar Contracting Construction Trade Import & Export) +8.6%; EGX RKAZ (REKAZ Financial Holding) +6.4%; EGX ARAB (Arab Developers Holding) +5.4%; EGX TWSA (Tawasoa Factoring) +5.1%; EGX EGREF (Egyptians Real Estate Fund) -7.7%; EGX RUBX (Rubex International for Plastic & Acrylic Manufacturing) -7.1%; EGX AMII (Arabian Metal Industries and Industrial Investments) -7.0%; EGX UEFM (Upper Egypt Flour Mills) -6.7%; EGX ARCC (Arabian Cement Company) -6.2%; US ASTS (AST SpaceMobile) +16.8%; US RIVN (Rivian Automotive) +10.3%; US CSGP (CoStar Group) +8.8%; US RBLX (Roblox) +8.7%; US U (Unity Software) +8.4%; US ALAB (Astera Labs) -6.7%; US HAS (Hasbro) -6.5%; US NBIS (Nebius Group) -6.4%; US BSP (Bending Spoons S.p.A) -5.7%; US GME (GameStop) -5.2%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-21 (TradingView's previous closes, read during the next session; Mubasher's list refused), 189 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (199)
US: 2026-12-21, 843 companies
US week and month: US companies worth $10bn or more (842)
EGX30 heatmap: 2026-12-21, 31 members
US heatmap: 2026-12-21, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-21
## EASB +10.4%  Egyptian Arabian Company for Securities Brokerage EAC
- no headlines found
## FNAR +8.6%  Al Fanar Contracting Construction Trade Import & Export
- no headlines found
## RKAZ +6.4%  REKAZ Financial Holding
- Mon 21 Dec | Yahoo Finance UK | REKAZ Financial Holding (RKAZ.CA) holdings
  https://uk.finance.yahoo.com/quote/RKAZ.CA/holdings/
  (page: did not load (404))
- Mon 21 Dec | Yahoo Finance Australia | REKAZ Financial Holding (RKAZ.CA) stock price, news, quote and history
  https://au.finance.yahoo.com/quote/RKAZ.CA/
  (page: did not load (404))
## ARAB +5.4%  Arab Developers Holding
- Sun 20 Dec | AD HOC NEWS | Arab Developers Holding stock files capital proceeds disclosure
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/arab-developers-holding-stock-files-capital-proceeds-disclosure/70691456
  > Arab Developers Holding filed a disclosure on December 17, 2026, concerning the use of proceeds from its capital increase subscription. The announcement was published by Mubasher and identifies the issuer as Arab Developers Holding, ISIN EGS694A1C018, with Reuters code ARAB.CA. [Figures on the page: consolidated; first half. Check which one each figure is.]
## TWSA +5.1%  Tawasoa Factoring
- no headlines found
## EGREF -7.7%  Egyptians Real Estate Fund
- no headlines found
## RUBX -7.1%  Rubex International for Plastic & Acrylic Manufacturing
- no headlines found
## AMII -7.0%  Arabian Metal Industries and Industrial Investments
- no headlines found
## UEFM -6.7%  Upper Egypt Flour Mills
- no headlines found
## ARCC -6.2%  Arabian Cement Company
- Sun 20 Dec | AD HOC NEWS | Arabian Cement stock sets EGP 4.25 dividend for December payment
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/arabian-cement-stock-sets-egp-4-25-dividend-for-december-payment/70691415
  > Arabian Cement will distribute EGP 4.25 per share after its ordinary general meeting approved a payout for the 2025 financial year. The Egyptian Exchange cash coupon form, signed on December 6, records the decision and the payment timetable. The ordinary general meeting took place on December 2, 2026.

# US 2026-12-21
## ASTS +16.8%  AST SpaceMobile
- Tue 22 Dec | Money Morning | AT&T, Verizon, and T-Mobile Just Put AST SpaceMobile on the Same Team
  https://moneymorning.com/2026/12/22/ast-spacemobile-att-verizon-tmobile-jv-partner-december-2026
  > AT&T, Verizon, and T-Mobile Just Put AST SpaceMobile on the Same Team Three big wireless brands spent years arguing about coverage maps. A joint venture owned by AT&T, Verizon, and T-Mobile named AST SpaceMobile as its first strategic partner for direct-to-device service.
- Tue 22 Dec | Yahoo Finance | ASTS Stock Gets Another Boost After Big Three Carrier Win As Nokia Pushes FCC To Approve 96-Satellite Broadband Plan
  https://finance.yahoo.com/markets/stocks/articles/asts-stock-gets-another-boost-072525097.html
  > - AST SpaceMobile is pursuing additional spectrum access through carrier partnerships and Ligado's satellite agreement. - Ligado is seeking FCC approval to add its SkyTerra Next L-band payload to AST's satellite network.
- Tue 22 Dec | Kalkine | AST SpaceMobile (NASDAQ:ASTS) Shares Advance as Satellite Broadband Rollout Moves Into Focus
  https://kalkine.com.au/news/growth-stocks/ast-spacemobile-nasdaqasts-shares-advance-as-satellite-broadband-rollout-moves-into-focus
  (page: did not load (403))
- Tue 22 Dec | MarketBeat | AST SpaceMobile Sees Unusually High Options Volume (NASDAQ:ASTS)
  https://www.marketbeat.com/instant-alerts/options-ast-spacemobile-sees-unusually-high-options-volume-nasdaq-asts-2026-12-22/
  > AST SpaceMobile Sees Unusually High Options Volume (NASDAQ:ASTS) - Call-option trading surged: Investors bought 170,502 AST SpaceMobile call options on Monday, 227% above the typical volume of 52,124; the stock was reported up 16.7%. - AST SpaceMobile was selected as the first satellite partner for a U.S.
## RIVN +10.3%  Rivian Automotive
- Mon 21 Dec | GuruFocus | Rivian Automotive (RIVN)'s True Worth: A Complete Analysis of Its Intrinsic Value
  https://www.gurufocus.com/news/9266484/rivian-automotive-rivns-true-worth-a-complete-analysis-of-its-intrinsic-value
  (page: did not load (403))
- Mon 21 Dec | GuruFocus | Rivian Automotive (RIVN) Up 10.3% and Still Undervalued
  https://www.gurufocus.com/news/9266454/rivian-automotive-rivn-up-103-and-still-undervalued
  (page: did not load (403))
- Mon 21 Dec | The Motley Fool | Stock Market Today, Dec. 21: Rivian Jumps Amid Autonomy and Santa Claus Rally Optimism
  https://www.fool.com/coverage/stock-market-today/2026/12/21/stock-market-today-dec-21-rivian-jumps-amid-autonomy-and-santa-claus-rally-optimism/
  > Rivian Automotive (RIVN +10.26%), an electric vehicle maker, closed at $13.86, up 10.26%, in a sign Wall Street remains optimistic about the company's autonomy push. A broader market upswing also lifted the stock as investors eye a potential Santa Claus rally ahead.
- Mon 21 Dec | MarketBeat | Rivian Automotive (NASDAQ:RIVN) Shares Up 10.3% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-rivian-automotive-nasdaq-rivn-shares-up-103-heres-why-2026-12-21/
  > Rivian Automotive (NASDAQ:RIVN) Shares Up 10.3% - Here's Why - Rivian shares rose 10.3% to $13.86 in Monday trading, with volume 53% above its daily average. - Analysts’ consensus rating is “Moderate Buy”, with an average price target of $19.26; ratings include 14 Buys, six Holds, and two Sells.
## CSGP +8.8%  CoStar Group
- Tue 22 Dec | Yahoo Finance | CoStar Group (CSGP) Gets a Major Boost From AI Boom. Here’s What You Need to Know
  https://finance.yahoo.com/real-estate/articles/costar-group-csgp-gets-major-043057378.html
  > (NASDAQ:CSGP) is one of the 10 Stocks Delivering Huge Christmas Treats to Investors. CoStar Group saw its share price jump by 8.77 percent on Monday to close at $33.13 apiece amid broader optimism for the real estate sector, thanks to the robust demand from artificial intelligence.
- Mon 21 Dec | GuruFocus | CoStar Group (CSGP)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9266453/costar-group-csgps-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Mon 21 Dec | GuruFocus | CoStar Group (CSGP) Up 8.8% and Still Undervalued
  https://www.gurufocus.com/news/9266498
  (page: did not load (403))
- Mon 21 Dec | MarketWatch | CoStar Group Inc. stock rises Monday, outperforms market
  https://www.marketwatch.com/data-news/costar-group-inc-stock-rises-monday-outperforms-market-71f1c425-6c5b2b913a81
  (page: did not load (401))
## RBLX +8.7%  Roblox
- Tue 22 Dec | PPC Land | Roblox directors face Delaware suit over $800m in insider stock sales
  https://ppc.land/roblox-directors-face-delaware-suit-over-800m-in-insider-stock-sales/
  > Delaware's Court of Chancery on December 16, 2026 threw out a stockholder claim that Roblox Corporation's board ignored warning signs about child safety on its platform, while allowing claims that directors and senior officers sold more than $800 million of stock on inside information about how much the company depended ... [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
- Tue 22 Dec | EBC Financial Group | Roblox Stock Rebounds 130% From 2026 Low Amid Holiday Engagement Optimism
  https://www.ebc.com/forex/roblox-stock-rebounds-2026
  > Roblox Corporation shares closed 8.7% higher at $78.08 on 21 December 2026, extending their recovery to approximately 130% from July's intraday low, following reports of stronger holiday engagement on the gaming platform.
- Tue 22 Dec | Yahoo Finance | Roblox (RBLX) Gets Massive Boost From Bullish Analyst Call
  https://finance.yahoo.com/markets/stocks/articles/roblox-rblx-gets-massive-boost-043326696.html
  > (NYSE:RBLX) is one of the 10 Stocks Delivering Huge Christmas Treats to Investors. Roblox grew its share price for a third consecutive day on Monday, jumping 8.67 percent to end at $78.08 after earning an upbeat outlook and a more than 50 percent upgrade for its stock price.
- Tue 22 Dec | FXLeaders | Roblox Stock RBLX Approaches $100 as Engagement Accelerates, Oppenheimer Raises Target
  https://www.fxleaders.com/news/2026/12/21/roblox-stock-rblx-approaches-100-as-engagement-accelerates-oppenheimer-raises-target/
  > Roblox Stock RBLX Approaches $100 as Engagement Accelerates, Oppenheimer Raises Target Roblox stock extends the recovery with a 10% rally towards $80, breaking above the 100-week moving average as accelerating user engagement and stronger analyst expectations support the bullish outlook.
## U +8.4%  Unity Software
- Tue 22 Dec | Yahoo Finance | Unity Software (U) Keeps Climbing as This AI Firm Draws Attention
  https://finance.yahoo.com/markets/stocks/articles/unity-software-u-keeps-climbing-043611455.html
  > (NYSE:U) is one of the 10 Stocks Delivering Huge Christmas Treats to Investors. Unity Software extended its winning streak to a third consecutive day on Monday, jumping 8.39 percent to close at $54.13 apiece amid investor optimism for the broader gaming sector, helped by advancements in AI models.
- Mon 21 Dec | GuruFocus | Unity Software (U)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9266495/unity-software-us-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Mon 21 Dec | GuruFocus | Unity Software (U) Up 8.4%, GF Value Says Overvalued
  https://www.gurufocus.com/news/9266449/unity-software-u-up-84-gf-value-says-overvalued
  (page: did not load (403))
- Mon 21 Dec | MarketBeat | Unity Software (NYSE:U) Shares Up 8.8% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-unity-software-nyse-u-shares-up-88-whats-next-2026-12-21/
  > Unity Software (NYSE:U) Shares Up 8.8% - What's Next? - Unity shares rose 8.8% in mid-day trading to about $54.34, though trading volume was 61% below its average.
## ALAB -6.7%  Astera Labs
- Mon 21 Dec | GuruFocus | Astera Labs (ALAB) Down 6.7%, Now Undervalued?
  https://www.gurufocus.com/news/9266432
  (page: did not load (403))
- Mon 21 Dec | MarketBeat | Astera Labs (NASDAQ:ALAB) Shares Down 6.7% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-astera-labs-nasdaq-alab-shares-down-67-should-you-sell-2026-12-21/
  > Astera Labs (NASDAQ:ALAB) Shares Down 6.7% - Should You Sell? - Astera Labs shares fell 6.7% to $224.49, below both their 50-day and 200-day moving averages.
- Mon 21 Dec | kalkine.com | Astera Labs (NASDAQ:ALAB) Stock Trading Down 9% Today Despite Record Revenue as Chip Export Bill Hits AI Names
  https://kalkine.com/news/technology/astera-labs-nasdaqalab-stock-trading-down-9-today-despite-record-revenue-as-chip-export-bill-hits-ai-names
  > - Shares are giving back part of a roughly 29% rally over five sessions. - Third-quarter Revenue rose 154% to a record $584.9 million. - One customer accounted for 53% of third-quarter revenue. - Fourth-quarter revenue is guided to between $730 million and $750 million.
- Mon 21 Dec | Benzinga | Astera Labs Stock Slides Monday: Here's Why
  https://www.benzinga.com/trading-ideas/movers/26/12/64354514/astera-labs-stock-slides-monday-heres-why
  (page: did not load (403))
## HAS -6.5%  Hasbro
- Mon 21 Dec | GuruFocus | Hasbro (HAS) Down 6.5%: GF Value $80.07 vs $105.07
  https://www.gurufocus.com/news/9266481
  (page: did not load (403))
- Mon 21 Dec | AktienCheck.de | Hasbro Stock: Two Trading Days Cost Almost Nine Percent
  https://aktiencheck.de/en/artikel/warum-faellt-hasbro-aktie-heute-21-dezember-2026
  (page: did not load (429))
- Mon 21 Dec | MarketWatch | Hasbro Inc. stock underperforms Monday when compared to competitors
  https://www.marketwatch.com/data-news/hasbro-inc-stock-underperforms-monday-when-compared-to-competitors-b623a86f-cc9121eb6af6
  (page: did not load (401))
- Mon 21 Dec | GuruFocus | Why Jakks Pacific (JAKK) Stock Is Falling Today: Toy Rival Hasbro Slides
  https://www.gurufocus.com/news/9266231/why-jakks-pacific-jakk-stock-is-falling-today-toy-rival-hasbro-slides
  (page: did not load (403))
## NBIS -6.4%  Nebius Group
- Tue 22 Dec | Coinpedia | Nebius (NBIS) Stock Price Prediction for the Next 12 Months
  https://coinpedia.org/news/nebius-nbis-stock-price-prediction-for-the-next-12-months/
  > Steve is a crypto news writer with a passion for decoding market moves. He blends breaking blockchain news with sharp technical analysis and bold price predictions. - Dec 21, 2026 22:29 UTC Despite Nebius Group N.V.
- Mon 21 Dec | MarketBeat | Nebius Group (NASDAQ:NBIS) Shares Down 6.3% After Analyst Downgrade
  https://www.marketbeat.com/instant-alerts/price-nebius-group-nasdaq-nbis-shares-down-63-after-analyst-downgrade-2026-12-21/
  > Nebius Group (NASDAQ:NBIS) Shares Down 6.3% After Analyst Downgrade - Cantor Fitzgerald downgraded Nebius to Neutral from Overweight and cut its price target to $125 from $182, citing execution risks as data-center delays could threaten the company’s 2027 revenue target.
- Mon 21 Dec | TIKR.com | Nebius Sinks 6% on Cantor Downgrade Over Capacity Delays: Analyst Calls 2027 “A Stock-Picking Year”
  https://www.tikr.com/blog/nebius-sinks-6-on-cantor-downgrade-over-capacity-delays-analyst-calls-2027-a-stock-picking-year
  > - Nebius fell 6% after Cantor Fitzgerald cut it to Neutral from Overweight, with a $125 price target, down from $182. - Cantor expects capacity delays to push fourth-quarter revenue below guidance and put Nebius’s 2027 revenue target at risk.
- Mon 21 Dec | kalkine.com | Nebius Group (NASDAQ:NBIS) Stock Trading Down 5% Today as AI Funding Worries Cool Last Week’s Rally
  https://kalkine.com/news/technology/nebius-group-nasdaqnbis-stock-trading-down-5-today-as-ai-funding-worries-cool-last-weeks-rally
  > - Third-quarter Revenue rose 571% to $980.8 million, including about $325 million of one-time revenue. - Management guides 2027 Capital spending of $40 billion to $45 billion. - Cash and equivalents were $7.4 billion at the end of September. - Pretax breakeven is targeted for the fourth quarter of 2027.
## BSP -5.7%  Bending Spoons S.p.A
- Mon 21 Dec | MarketBeat | Bending Spoons (NASDAQ:BSP) Shares Gap Down - Here's What Happened
  https://www.marketbeat.com/instant-alerts/price-bending-spoons-nasdaq-bsp-shares-gap-down-heres-what-happened-2026-12-21/
  > Bending Spoons (NASDAQ:BSP) Shares Gap Down - Here's What Happened - Bending Spoons shares fell: The stock opened at $42.79 after closing at $43.99 and was last trading at $41.52.
- Mon 21 Dec | MarketBeat | Bending Spoons S.p.A.'s Lock-Up Period Will End on December 28th (NASDAQ:BSP)
  https://www.marketbeat.com/instant-alerts/lockup-bending-spoons-spas-lock-up-period-will-end-on-december-28th-nasdaq-bsp-2026-12-21/
  > Bending Spoons S.p.A.'s Lock-Up Period Will End on December 28th (NASDAQ:BSP) - Bending Spoons’ lock-up expires December 28, lifting restrictions on insiders and major shareholders selling shares. The company issued nearly 58 million shares in its July 1 public offering at $29 per share.
- Sun 20 Dec | BigGo Finance | Bending Spoons at $45: Berkshire's Newest Bet Is Worth $50 on Paper and Very Little in a Bear Case
  https://finance.biggo.com/news/41dab197a650e5e0
  > Bending Spoons at $45: Berkshire's Newest Bet Is Worth $50 on Paper and Very Little in a Bear Case [Figures on the page: nine months; first half; one quarter; attributable to shareholders. Check which one each figure is.]
- Sat 19 Dec | Seeking Alpha | Bending Spoons: Berkshire Hathaway Bought In, But I Prefer These 3 Software Compounders
  https://seekingalpha.com/article/4979169-bending-spoons-berkshire-hathaway-bought-in-i-prefer-3-software-compounders
  (page: did not load (403))
## GME -5.2%  GameStop
- Tue 22 Dec | TIKR.com | eBay’s Board Saw GameStop’s Offer as “Neither Credible Nor Attractive,” Says Its CEO. Now eBay Must Prove It Alone
  https://www.tikr.com/blog/ebays-board-saw-gamestops-offer-as-neither-credible-nor-attractive-says-its-ceo-now-ebay-must-prove-it-alone?
  > - eBay (EBAY) CEO Jamie Iannone reaffirmed the board’s rejection of GameStop’s $55.5 billion takeover proposal. - GameStop (GME) held approximately 9.9% of eBay’s outstanding shares as of Oct. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Tue 22 Dec | Spherical Insights | GameStop Retail Transformation: Gaming Market Trends in the US
  https://www.sphericalinsights.com/news/gamestops-retail-business-transformation-declining-video-game-sales-growing-collectibles-demand-and-changing-consumer-preferences-in-the-united-states-gaming-market-expert-view-by-spherical
  > GameStop video game sales declined 42.5% year over year in the third quarter of fiscal 2026, while collectibles revenue increased 47%, reflecting a substantial change in the company's product mix. [Figures on the page: consolidated; one quarter. Check which one each figure is.]
- Tue 22 Dec | TIKR.com | “That’s the AMC Playbook”: GameStop Is Down 23% in a Month on a 600 Million Share Plan. Time to Buy?
  https://www.tikr.com/blog/thats-the-amc-playbook-gamestop-is-down-16-in-a-month-on-a-600-million-share-plan-time-to-buy
  > - GameStop stock is down 23% in the past month after it filed to sell up to 600 million new shares, more than the 504.9 million it has outstanding. - GameStop said the money could help fund a takeover of eBay, whose board rejected its $125-a-share offer in May.
- Mon 21 Dec | GuruFocus | GameStop (GME)'s True Value: Is It Overpriced? An In-Depth Exploration
  https://www.gurufocus.com/news/9266610/gamestop-gmes-true-value-is-it-overpriced-an-indepth-exploration
  (page: did not load (403))
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- Nothing dated in the calendar.

## Views
    Views: nothing to change.

## Fair value
- Changed since the last run: ENGC +33% -> +106% (medium -> medium). Dropped out: MOIN.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.2, +106%), AMOC (P/E 3.9, +102%), MASR (P/E 4.6, +83%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, ADIB, PRDC, MTIE, ZMID, AMIA, VALU, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-22. Open each story before using it.
## COMI  (8 leads)
- Mon 21 Dec | بنكي | CIB يهيمن على تداولات القطاع بنسبة 79.4% بنهاية الجلسة
  https://www.bankygate.com/204347
  > واصل سهم البنك التجاري الدولي – مصر CIB تصدره لقائمة الأسهم الأكثر نشاطًا بقطاع البنوك المقيدة بالبورصة المصرية بنهاية تعاملات جلسة الاثنين 21 ديسمبر 2026، بعدما استحوذ على 79.4% من إجمالي قيمة تداولات القطاع، في تأكيد جديد على مكانته كأكبر الأسهم المصرفية جذبًا للسيولة داخل السوق.
- Mon 21 Dec | بوابة المصرف | «التجاري الدولي» يُسجّل تداولات بـ547 مليون جنيه رغم تباين أسهم البنوك بختام تعاملات البورصة اليوم
  https://www.almasraf.news/التجاري-الدولي-يُسجّل-تداولات-بـ547-مل/
  > تصدّر سهم البنك المصري الخليجي ارتفاعات أسهم البنوك المدرجة بالبورصة المصرية، بختام تعاملات اليوم الإثنين، بعدما صعد بنسبة 3.52%، ليغلق عند 0.500 دولار. وبلغت قيمة التداول على السهم 10.136 مليون دولار، من خلال تداول 375.2 ألف سهم، وفقًا لبيانات جلسة التداول.
- Mon 21 Dec | بوابة المصرف | «بوابة المصرف» تكشف بالوثائق.. 57.74 مليار جنيه زيادة في تسهيلات وضمانات CIB خارج الميزانية
  https://www.almasraf.news/بوابة-المصرف-تكشف-بالوثائق-57-74-مليار-ج/
  > كشفت قراءة مالية خاصة أجرتها «بوابة المصرف» عن ارتفاع التسهيلات والضمانات خارج الميزانية المعرضة لمخاطر الائتمان لدى البنك التجاري الدولي CIB بنحو 57.74 مليار جنيه. وسجلت هذه الأرصدة 354.81 مليار جنيه بنهاية سبتمبر 2026، بالتزامن مع تغير توزيعها بين مراحل المخاطر الائتمانية الثلاث. 19.44 %نموًا في تسهيلات وضمانات البنك التجاري الدولي خارج الميزانية
## TMGH  (8 leads)
- Tue 22 Dec | إرم بزنس | سحر طلعت مصطفى لـ«إرم بزنس»: مصر تستهدف 30 مليون سائح في 2030
  https://www.erembusiness.com/special-interviews/mr83h56
  (page: did not load (403))
- Tue 22 Dec | المصري اليوم | 400 مليار جنيه عوائد الشراكة بين الحكومة وطلعت مصطفى في «مدينتي ونور»
  https://www.almasryalyoum.com/news/details/4445051
  > 400 مليار جنيه عوائد الشراكة بين الحكومة وطلعت مصطفى في «مدينتي ونور»
- Mon 21 Dec | جريدة المال | بحوث نعيم توصي بشراء سهم طلعت مصطفى بعد الأداء القياسي لنتائج الأعمال
  https://almalnews.com/2155336/بحوث-نعيم-توصي-بشراء-سهم-طلعت-مصطفى/
  (page: only 42 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ETEL  (4 leads)
- Mon 21 Dec | بوابة الجمهورية | الزمالك يفوز على المصرية للاتصالات في دورى السلة
  https://www.gomhuriaonline.com/5072986
  > الزمالك يفوز على المصرية للاتصالات في دورى السلة فاز الفريق الأول لكرة السلة بنادي الزمالك على نظيره المصرية للاتصالات بنتيجة 79-63، في المباراة التي جمعتهما مساء اليوم الاثنين، على الصالة المغطاة بالمركز الأولمبي بالمعادي، ضمن مباريات الجولة الثانية للمجموعة الثانية بالدور التمهيدي لبطولة الدوري.
- Mon 21 Dec | Machine Maker | Tejas Networks Deploys Optical Solution on Telecom Egypt’s Network
  https://themachinemaker.com/news/tejas-networks-deploys-optical-solution-on-telecom-egypts-network/
  > Tejas Networks (BSE: 540595, NSE: TEJASNET) has successfully deployed its high-capacity optical transport solution on the live network of Telecom Egypt following extensive validation of its 400 Gbps transmission performance and reliability against the Egyptian operator’s technical requirements.
- Sun 20 Dec | جريدة المال | بنى شبكات المحمول في إيطاليا وكوريا وعاد ليقود المصرية للاتصالات.. مع م. تامر المهدي الرئيس التنفيذي
  https://almalnews.com/video/details/391
  > بنى شبكات المحمول في إيطاليا وكوريا وعاد ليقود المصرية للاتصالات.. تامر المهدي الرئيس التنفيذي 📌 في حوار يكشف للمرة الأولى تفاصيل رحلة مهنية امتدت عبر أسواق وشركات اتصالات كبرى حول العالم، من دراسة هندسة الاتصالات بجامعة القاهرة، مرورًا بنحو 10 سنوات في واحدة من كبرى شركات الاتصالات الأمريكية، وصولًا إلى قيادة المصرية للاتصالات.
## PHDC  (8 leads)
- Tue 22 Dec | اليوم السابع | بالم هيلز تعدم 17مليون سهم من أسهمها.. وتخفض رأسمالها 33.8 مليون جنيه
  https://www.youm7.com/story/2026/12/22/بالم-هيلز-تعدم-17مليون-سهم-من-أسهمها-وتخفض-رأسمالها-33/7664323
  > تسير شركة بالم هيلز للتعمير في إجراءات تخفيض رأس المال المصدر والمدفوع من 5.720 مليار جنيه إلى 5.686 مليار جنيه، من خلال إعدام 16.934 مليون سهم خزينة، بقيمة اسمية إجمالية تبلغ 33.868 مليون جنيه، وذلك بعد موافقة مجلس إدارة الشركة على تقديم مقترح التخفيض إلى الجمعية العامة غير العادية، وإخطار الهيئة العامة للرقابة المالية بعدم ...
- Tue 22 Dec | أموال الغد | «الرقابة المالية» لا تمانع في نشر إفصاح «بالم هيلز» لتخفيض رأس المال بإعدام أسهم خزينة
  https://amwalalghad.com/2026/12/22/الرقابة-المالية-لا-تمانع-في-نشر-إفصا-2/
  > أعلنت شركة بالم هيلز للتعمير عدم ممانعة الهيئة العامة للرقابة المالية على نشر تقرير الإفصاح الخاص بتخفيض رأس المال المصدر والمدفوع عن طريق إعدام أسهم خزينة، تمهيدًا لدعوة الجمعية العامة غير العادية للنظر في التخفيض. [Figures on the page: standalone; consolidated. Check which one each figure is.]
- Tue 22 Dec | جريدة المال | الرقابة المالية تقر إجراءات تخفيض رأسمال بالم هيلز للتعمير عبر إعدام أسهم
  https://almalnews.com/2155548/الرقابة-المالية-تقر-إجراءات-تخفيض-رأسمال-بالم/
  > وافقت الهيئة العامة للرقابة المالية، اليوم الثلاثاء، على نشر تقرير إفصاح شركة «بالم هيلز للتعمير» بشأن السير في إجراءات دعوة الجمعية العامة غير العادية، للنظر في تخفيض رأس المال المصدر والمدفوع عبر إعدام أسهم خزينة.
## SWDY  (8 leads)
- Mon 21 Dec | Utilities Middle East | Electra sells 2.5% stake in Elsewedy Electric for EGP 5.76 billion (about AED 390 million)
  https://www.utilities-me.com/news/elsewedy-electric-electra-stake-sale
  (page: did not load (405))
- Mon 21 Dec | Argaam | ساجاس: شركة تابعة تخفض ملكيتها في السويدي إليكتريك بصفقة قيمتها 5.76 مليار جنيه
  https://www.argaam.com/ar/article/articledetail/id/1961562
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 21 Dec | AD HOC NEWS | Elsewedy Electric stock in focus after Electra stake sale
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/elsewedy-electric-stock-in-focus-after-electra-stake-sale/70691541
  > Elsewedy Electric stock is in focus after Abu Dhabi-based Electra Investment Holding sold 53.48 million shares in the Cairo-listed company. The transaction was executed on December 16, 2026, and disclosed through a bourse filing released on December 20, according to Forbes Middle East.
- Mon 21 Dec | Billionaires.Africa | Abu Dhabi investor sells $107 million stake in Egyptian billionaire Elsewedy family's company
  https://www.billionaires.africa/2026/12/21/abu-dhabi-investor-sells-107-million-stake-in-egyptian-billionaire-elsewedy-familys-company/
  > Abu Dhabi's Sagasse Investment Company has sold 2.5% of Elsewedy Electric S.A.E., the Cairo-listed cable and power-equipment maker controlled by Egypt's billionaire Elsewedy family, for about EGP5.76 billion ($107 million). Electra Investment Holding, a wholly owned unit of Abu Dhabi Securities Exchange-listed Sagasse, sold 53,483,893 shares at an average price of EGP107.71 on Dec.
- Sun 20 Dec | EnterpriseAM | Our first SPAC moves to open its shares to all investors. Plus: Electra sells 2.5% of Elsewedy Electric for EGP 5.76 bn
  https://enterpriseam.com/egypt/2026/12/21/our-first-spac-moves-to-open-its-shares-to-all-investors-plus-electra-sells-2-5-of-elsewedy-electric-for-egp-5-76-bn/
- Sun 20 Dec | أقرأ 24 | تخارج جزئي في السويدي إليكتريك بصفقة كبرى أُعلنت اليوم
  https://www.iqraa24.com/117546/elsewedy-electra-block-sale-2026-12-20/
- Sun 20 Dec | Forbes Middle East | Electra Cuts Elsewedy Electric Stake To 16.37% In $106.1M Share Sale
  https://www.forbesmiddleeast.com/industry/business/electra-sells-25-stake-in-elsewedy-electric-for-$1061m
- Sun 20 Dec | Forbes Middle East | إلكترا الإماراتية تخفض حصتها في السويدي إليكتريك مقابل 106 ملايين دولار
  https://www.forbesmiddleeast.com/ar/industry/business/el-sewedy-electric-announces-stake-changes
## ORAS  (5 leads)
- Sun 20 Dec | آراب فاينانس | HC projects Orascom Construction's MEA backlog at $6.84B through 2031
  https://www.arabfinance.com/en/news/newdetails/hc-sees-egypt-energy-infrastructure-projects-supporting-orascom-construction-growth
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 20 Dec | أصول مصر | Orascom Construction Geared to Capture Evolving Opportunities Across Regional and Global Markets
  https://www.osoulmisrmagazine.com/455307
  > Governments across selected markets are increasingly relying on public–private partnerships Orascom Construction Geared to Capture Evolving Opportunities Across Regional and Global Markets
- Sun 20 Dec | بوابة الغد | «إتش سي»: 3.07 مليار دولار متوسط الترسيات الجديدة لـ«أوراسكوم كونستراكشون» بالشرق الأوسط وأفريقيا حتى 2031
  https://elghad.news/317309/
  > سلطت شركة «إتش سي» لتداول الأوراق المالية والسندات، بأحدث تقاريرها البحثية الصادرة اليوم 20 ديسمبر 2026، الضوء على تطورات قطاع التشييد بمصر والأسواق الإقليمية والعالمية، مؤكدة أن شركة «أوراسكوم كونستراكشون» تمتلك وضعًا قويًا لاقتناص فرص النمو المتنامية بأسواق البنية التحتية والطاقة ومراكز البيانات.
## FWRY  (3 leads)
- Mon 21 Dec | مباشر | فوري لتكنولوجيا البنوك والمدفوعات الالكترونية ش.م.م (FWRY) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/EGX/stocks/FWRY/major-shareholders
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 21 Dec | AD HOC NEWS | Fawry stock: FRA approves EGP 3.41bn bonus-share plan
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/fawry-stock-fra-approves-egp-3-41bn-bonus-share-plan/70691491
  > Fawry's planned capital increase received approval from Egypt's Financial Regulatory Authority on Wednesday, December 9, 2026. The Africa Banking Brief reported on Tuesday, December 15, that the plan would double issued and paid-in capital to about EGP 3.41 billion.
- Sat 19 Dec | مباشر | فوري لتكنولوجيا البنوك والمدفوعات الالكترونية ش.م.م (FWRY) - الصفقات | مباشر
  https://www.mubasher.info/markets/EGX/stocks/FWRY/time-and-sales
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## HRHO  (8 leads)
- Mon 21 Dec | لحظات نيوز | صُنع في الصين.. علامات فاخرة محلية تزاحم هيرميس ولويس فويتون في مولات شنغهاي
  https://nl7za.com/economy/صنع-في-الصين-علامات-فاخرة-محلية-تزاحم-هيرميس-ولويس-فويتون-في-مولات-شنغهاي
  (page: did not load (URLError))
- Mon 21 Dec | العربية | "هيرميس": النفط قرب 80 دولاراً و5 عوامل ترسم اقتصاد الشرق الأوسط في 2027
  https://www.alarabiya.net/aswaq/economy/2026/12/21/هيرميس-النفط-قرب-80-دولارا-و5-عوامل-ترسم-اقتصاد-الشرق-الاوسط-في-2027
  (page: did not load (403))
- Sun 20 Dec | Daily News Egypt | Saib Bank completes inaugural EGP 5bn bond issuance in collaboration with EFG Hermes
  https://dailynewsegypt.com/2026/12/20/saib-bank-completes-inaugural-egp-5bn-bond-issuance-in-collaboration-with-efg-hermes/
  > Saib Bank has successfully completed its inaugural bond issuance, raising EGP 5bn under its EGP 20bn bond issuance programme, in collaboration with EFG Hermes. The transaction marks a further development in financing instruments within Egypt’s banking sector and supports the bank’s efforts to diversify its funding sources and advance its growth plans.
## CLHO  (2 leads)
- Mon 21 Dec | اليوم السابع | كبار المستثمرين يبيعون أسهم في CIB وكليوباترا.. ويشترون في النساجون الشرقيون
  https://www.youm7.com/story/2026/12/21/كبار-المستثمرين-يبيعون-أسهم-في-CIB-وكليوباترا-ويشترون-في-النساجون/7663046
  > شهدت جلسة تداول أمس الأحد تنفيذ 21 عملية شراء وبيع على أسهم الشركات المقيدة بالبورصة المصرية، من جانب الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم، وتنوعت التعاملات بين عمليات شراء وبيع شملت عددًا من الشركات العاملة في قطاعات الاستثمار والصناعة والعقارات والخدمات المالية والرعاية الصحية والتعليم والسياحة.
- Sun 20 Dec | AD HOC NEWS | Cleopatra Hospitals stock: 9M revenue rises 32%, profit falls 23%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-9m-revenue-rises-32-prozent-profit-falls-23-prozent/70691457
  > Cleopatra Hospitals Group reported strong revenue growth but lower earnings for the nine months ended September 30, 2026, in an earnings release dated December 7. Revenue rose 31.6 percent year over year to EGP 6.999 billion, while net profit fell 22.8 percent to EGP 647.8 million. [Figures on the page: consolidated; nine months; one quarter; attributable to shareholders. Check which one each figure is.]
## JUFO  (2 leads)
- Mon 21 Dec | أهل مصر | حادث سيارة في جهينة
  https://ahlmasrnews.com/tags/1458512/حادث-سيارة-في-جهينة
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 21 Dec | AD HOC NEWS | Juhayna stock: EGP 1.73 billion Enmaa farm expansion advances
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/juhayna-stock-egp-1-73-billion-enmaa-farm-expansion-advances/70691480
  > Juhayna Food Industries is expanding its Enmaa dairy farm in Egypt's Bahariya Oasis with an EGP 1.73 billion loan, according to WBI in a report published on December 20, 2026. The eight-year financing from Commercial International Bank Egypt was arranged for Enmaa for Agriculture & Livestock Development, Juhayna's agricultural subsidiary.
## MFPC  (1 leads)
- Sat 19 Dec | جريدة البورصة | 55 مليون دولار تمويلات «المصرى لتنمية الصادرات» لصالح مشروع «موبكو»
  https://alborsaanews.com/2026/12/19/2014616
  > 4.8 مليار جنيه صافى أرباح مجمعة خلال الأشهر التسعة الأولى بنمو 12% يضخ البنك المصرى لتنمية الصادرات، تمويلاته إلى الاستثمارات الصناعية التى تضيف طاقات إنتاجية جديدة أو تسهم فى رفع كفاءة المصانع القائمة، ضمن توجهه لدعم القطاعات الإنتاجية وزيادة القدرة التصديرية، حسبما قال الدكتور أحمد جلال، الرئيس التنفيذى، العضو المنتدب للبنك. [Figures on the page: consolidated; nine months. Check which one each figure is.]
## EAST  (4 leads)
- Mon 21 Dec | عالم المال | تعيين براندون لويس عضواً بمجلس إدارة الشرقية «إيسترن كومباني» ممثلاً عن جلوبال للاستثمارات
  https://alamalmal.net/article/946230/تعيين-براندون-لويس-عضواً-بمجلس-إدارة-الشرقية
  > أعلنت الشركة الشرقية «إيسترن كومباني» تعيين براندون لويس عضوًا بمجلس إدارة الشركة، ممثلًا عن شركة غلوبل للاستثمارات القابضة المحدودة، خلفًا لأحمد سعد الليثي ناصف، الذي تقدم باستقالته من عضوية مجلس الإدارة في 21 سبتمبر 2026.
- Mon 21 Dec | جريدة الاستثمار العربى | تعيين براندون لويس عضواً بمجلس إدارة الشرقية للدخان ممثلاً عن جلوبال للاستثمارات
  https://estsmararabe.com/تعيين-براندون-لويس-عضواً-بمجلس-إدارة-ا/
  > أعلنت شركة إيسترن كومباني تعيين السيد براندون لويس عضواً بمجلس إدارة الشركة، ممثلاً عن شركة جلوبال للاستثمارات القابضة المحدودة، خلفاً للسيد أحمد سعد الليثي ناصف.
- Mon 21 Dec | القاهرة 24 | الشرقية «إيسترن كومباني» تعين براندون لويس عضوًا بمجلس الإدارة ممثلًا عن «غلوبل للاستثمارات»
  https://www.cairo24.com/2551407
  (same wording as the عالم المال story above: one source, not two)
## EFIH  (8 leads)
- Mon 21 Dec | belbalady | إسلام الجمل يتسلم جائزة الريادة في التكامل والمنظومات الرقمية لـ«إي فاينانس» من تكنو تايم | بالبلدي
  https://belbalady.net/7735502
  > تسلم إسلام الجمل، مدير التسويق بمجموعة إي فاينانس للاستثمارات المالية والرقمية، جائزة «الريادة في التكامل والمنظومات الرقمية»، التي حصدتها المجموعة ضمن جوائز «تكنو تايم للتميز 2026»، تقديرًا لدورها في تطوير منظومة الخدمات الرقمية وتعزيز التكامل بين الأنظمة.
- Mon 21 Dec | AD HOC NEWS | e-finance stock: Capital increase proposed at EGP 4.43 billion
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/e-finance-stock-capital-increase-proposed-at-egp-4-43-billion/70691505
  > e-finance is seeking approval for a proposed two-stage capital increase that would lift its issued and paid-up capital to about EGP 4.43 billion. The Financial Regulatory Authority approved publication of the disclosure report, according to Al Borsa on December 20, 2026.
- Sun 20 Dec | آراب فاينانس | الرقابة المالية توافق على نشر إفصاح إي فاينانس لزيادة رأس المال
  https://www.arabfinance.com/ar/news/newdetails/الرقابة-توافق-على-نشر-إفصاح-إي-فاينانس-لزيادة-رأس-المال
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Tue 22 Dec | آراب فاينانس | بنك القاهرة وتيلدا يطلقان خدمة تيلدا باي للدفع عبر هواتف أندرويد
  https://www.arabfinance.com/ar/news/newdetails/بنك-القاهرة-وتيلدا-يطلقان-خدمة-تيلدا-باي-للدفع-عبر-هواتف-أندرويد
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | آراب فاينانس | Banque du Caire, Telda launch contactless payment service for Android users
  https://www.arabfinance.com/en/news/newdetails/banque-du-caire-telda-launch-contactless-payment-service-for-android-users
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | الوطن | كل ما تريد معرفته عن خدمة الدفع بالموبايل دون إنترنت أو بطاقة من بنك القاهرة
  https://www.elwatannews.com/news/details/8421867
  (page: did not load (403))
## EGAL  (3 leads)
- Tue 22 Dec | Aluminium International Today | Egyptalum achieves 104% YoY profit increase
  https://aluminiumtoday.com/news/egyptalum-achieves-104-yoy-profit-increase
  > Egypt Aluminium Company (Egyptalum) reported a net profit of EGP 4.9 billion (USD 91 million) for the three months ended 30 September 2026. This growth was driven by higher financial investment income, foreign exchange gains, a stronger US dollar against the Egyptian pound, and higher average LME prices.
- Mon 21 Dec | AL Circle | Egypt Aluminum reports 104% rise in first-quarter net profit
  https://www.alcircle.com/news/egypt-aluminum-reports-104-per-cent-rise-in-first-quarter-net-profit-122430
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 21 Dec | AD HOC NEWS | Egypt Aluminum stock posts sharp first-quarter profit increase
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egypt-aluminum-stock-posts-sharp-first-quarter-profit-increase/70691526
  > Egypt Aluminum reported a reviewed net profit of EGP 4,928,632,566 for the quarter from July 1 through September 30, 2026, according to a December 16 announcement by the Egyptian Exchange. The result compares with EGP 2,415,725,216 in the same period a year earlier.
## EFID  (1 leads)
- Sat 19 Dec | جريدة البورصة | "إيديتا".. توسعات مرتقبة تدفع النمو
  https://alborsaanews.com/2026/12/19/2014665
  (page: did not load (404))
## AAPL  (6 leads)
- Mon 21 Dec | The Motley Fool | With Services Growth Slowing, Apple Is Capping Free Siri AI Usage to Push iCloud+ Upgrades. Will It Pay Off?
  https://www.fool.com/investing/2026/12/21/with-services-growth-slowing-apple-is-capping-free-siri-ai-usage-to-push-icloud-upgrades-will-it-pay-off/
  > By Chris Neiger – - Apple is implementing daily usage limits for the most advanced Siri AI features. Just as Apple's (AAPL +1.26%) latest Siri AI features rolled out across its devices, the company imposed usage restrictions on some of them and began pushing customers toward iCloud+ subscriptions.
- Mon 21 Dec | Yahoo Finance | From $1,000 to More Than $12,000 in a Decade: Apple’s Run Continues, With Shares Up More Than 20% in 2026
  https://finance.yahoo.com/markets/stocks/articles/1-000-more-12-000-215148836.html
  > - A $1,000 Apple investment a decade ago grew to roughly $12,500 with dividends reinvested, far outpacing the S&P 500's roughly $3,200. - Services generated a 76% gross margin, and a new $100 billion buyback program boosts each share's slice of profits.
- Mon 21 Dec | The Motley Fool | Apple CEO John Ternus Just Made an $8.5 Billion Deal With Micron. Is Apple Stock a Buy in December?
  https://www.fool.com/investing/2026/12/21/apple-ceo-john-ternus-made-usd8-billion-deal-micron-apple-stock-buy-december/
  > By Neil Patel – - The memory covered by the agreement is meant for cellular modems. Memory has become a headache for Apple (AAPL +1.26%). Now Apple is planning further ahead. 16, it committed $8.5 billion to buy memory that Micron Technology (MU -0.79%) will produce in Virginia.
## MSFT  (8 leads)
- Tue 22 Dec | Pluang | Microsoft expects revenue from its commercial b...
  https://pluang.com/en/news-feed/apakah-saham-microsoft-layak-dibeli-usai-menguat-empat-hari
  (page: did not load (403))
- Tue 22 Dec | The Motley Fool | Is Microsoft Stock a Buy After Its Best 4-Day Run Since August?
  https://www.fool.com/investing/2026/12/22/is-microsoft-stock-a-buy-after-its-best-4-day-run-since-august/
  > By Daniel Sparks – - Microsoft stock barely outperformed the Nasdaq-100 during its best four-day stretch since early August. - The portion of Microsoft's commercial backlog it expects to recognize as revenue over the next 12 months grew 29% year over year. - Management expects capital expenditures to exceed $50 billion this quarter.
- Tue 22 Dec | Investing.com India | Form 4 Microsoft Corporation For: 22 December By Investing.com
  https://in.investing.com/news/stock-market-news/form-4-microsoft-corporation-for-22-december-93CH-5769171
  (page: did not load (403))
## NVDA  (8 leads)
- Tue 22 Dec | The Motley Fool | Nvidia Stock Just Had Its Second-Best Day of 2026. Is the Worst Over?
  https://www.fool.com/investing/2026/12/22/nvidia-stock-just-had-its-second-best-day-of-2026-is-the-worst-over/
  > By Steven Porrello – - Nvidia stock gained nearly 12% on Dec. 17 amid renewed optimism about chip sales to China. - Demand for Nvidia's AI chips is expected to remain strong in 2027. - Still, several of the problems that have weighed on Nvidia stock since October remain unresolved.
- Tue 22 Dec | FXStreet | Top stock reports for NVIDIA, Walmart and Merck
  https://www.fxstreet.com/news/top-stock-reports-for-nvidia-walmart-and-merck-202612220722
  (page: did not load (403))
- Tue 22 Dec | Benzinga | ‘Don’t Come Back Tonight’: Jim Cramer Takes Aim at Nvidia’s ‘Pajama Traders’ as NVDA Stock Slides
  https://www.benzinga.com/markets/tech/26/12/64365491/nvidia-gives-up-monday-gains-overnight-jim-cramer-pajama-traders
  (page: did not load (403))
## AMZN  (8 leads)
- Tue 22 Dec | TipRanks | Vistra Stock Gains 6.5% on Amazon Deal as Analysts Reaffirm Buy Ratings
  https://www.tipranks.com/news/vistra-stock-gains-6-5-on-amazon-deal-as-analysts-reaffirm-buy-ratings
  (page: did not load (403))
- Tue 22 Dec | Yahoo Finance | XE Stock Eyes Best Month Ever — Wall Street Sees Shares Doubling As Another Amazon-Backed Nuclear Project Clears NRC Hurdle
  https://finance.yahoo.com/markets/stocks/articles/xe-stock-eyes-best-month-054234365.html
  > XE Stock Eyes Best Month Ever — Wall Street Sees Shares Doubling As Another Amazon-Backed Nuclear Project Clears NRC Hurdle - On Monday, X-Energy's planned nuclear project in Washington cleared a regulatory hurdle after the U.S.
- Tue 22 Dec | AktienCheck.de | Amazon Stock: AI Agents Shake Up Advertising Business
  https://aktiencheck.de/en/artikel/amazon-aktie-ki-agenten-werbung
  (page: did not load (429))
## GOOGL  (8 leads)
- Tue 22 Dec | The Economic Times | Alphabet shares rally: How Google's Gemini Helium AI model is changing the game
  https://m.economictimes.com/markets/us-stocks/news/alphabet-shares-rally-how-googles-gemini-helium-ai-model-is-changing-the-game/slideshow/136942485.cms
  > Gemini Helium matches rival AI model at a fraction of the cost Google's Gemini Helium scores 55 on Artificial Analysis' Intelligence Index, matching Anthropic's Claude Opus 5.5. However, the cost per task is just $3.80, compared with $11.99 for Claude. The findings strengthen Google's position in the increasingly competitive AI market.
- Tue 22 Dec | Moomoo | Options Scan | Alphabet Volume Doubles; Nvidia Leads With 5.08 Million Contracts
  https://www.moomoo.com/community/feed/options-scan-alphabet-volume-doubles-nvidia-leads-with-5-08-117828681990150
  > Publication date: December 22, 2026 (Beijing) | Reviewed U.S. trading session: December 21, 2026. The$Dow Jones Industrial Average (.DJI.US)$finished at 49,799.83, up 0.45%; the$Nasdaq Composite Index (.IXIC.US)$closed at 25,017.284, up 0.52%; and the$S&P 500 Index (.SPX.US)$ended at 7,349.16, up 0.66%. December 21 was a full trading day.
- Tue 22 Dec | FXLeaders | Alphabet Stock GOOG Extends Higher With $400 Wall Street Target, Huge Army Contracts and Gemini Launch
  https://www.fxleaders.com/news/2026/12/21/alphabet-stock-goog-extends-higher-with-400-wall-street-target-huge-army-contracts-and-gemini-launch/
  > Alphabet Stock GOOG Extends Higher With $400 Wall Street Target, Huge Army Contracts and Gemini Launch Alphabet Google stock is recovering from support near $260, with Gemini's latest launch, expanding government cloud contracts and bullish analyst targets helping buyers push the stock towards $300.
- Tue 22 Dec | Nasdaq | Is Alphabet Stock a Buy After Google's Gemini Tied Claude Opus on an AI Test at About a Third of the Cost?
  https://www.nasdaq.com/articles/alphabet-stock-buy-after-googles-gemini-tied-claude-opus-ai-test-about-third-cost
  (page: did not load (TimeoutError))
- Tue 22 Dec | Stocktwits | GOOGL, BX Stock In Focus — Banking Consortium Reportedly Lines Up $22B AI Chip Financing For Blackstone-Alphabet Venture
  https://stocktwits.com/news-articles/markets/equity/googl-bx-stock-in-focus-banking-consortium-reportedly-lines-up-22-b-ai-chip-financing-for-blackstone-alphabet-venture/cZtYHJjRBPr
- Tue 22 Dec | 재경일보 | Alphabet's New AI Unveiling Boosts New York Stock Market, Fueling Santa Rally Hopes
  https://news.jkn.co.kr/editions/english/post/1185347
- Tue 22 Dec | Reuters | Wall St closes higher for fourth straight day as Alphabet, Meta climb
  https://www.reuters.com/business/wall-st-futures-edge-up-chips-megacaps-fuel-year-end-rally-hopes-2026-12-21/
- Mon 21 Dec | Investing.com Australia | Form 4 Alphabet Inc Class C For: 21 December By Investing.com
  https://au.investing.com/news/stock-market-news/form-4-alphabet-inc-class-c-for-21-december-93CH-4847870
## META  (8 leads)
- Tue 22 Dec | FinanceFeeds | Meta Stock $722: Highest Close Since Mid-October
  https://financefeeds.com/meta-stock-722-tuesday-highest-close-since-october-whatsapp-ai-probe-bull-778-bear-658/
  > - Last close: $722.49 on Monday 21 December, up $10.03. The day’s range was $721.45 to $735.88 (Yahoo Finance data). - The run: four straight gains, from $657.72 on 15 December (Yahoo Finance data, FinanceFeeds calculation). - From the low: 28.8 percent above the close of $560.84 on 20 November.
- Tue 22 Dec | Benzinga | Dan Ives Sees Amazon, Meta, Microsoft and Google Leading 2027 AI Trade, Bets on Magnificent 7 Comeback
  https://www.benzinga.com/markets/equities/26/12/64365247/dan-ives-sees-amazon-meta-microsoft-and-google-leading-2027-ai-trade-bets-on-magnificent-7-comeback
  (page: did not load (403))
- Tue 22 Dec | Yahoo Finance | Opinion: 2027 Will Be “a Show Me Market for Tech.” Microsoft and Meta Have to Deliver, Not Talk
  https://finance.yahoo.com/markets/stocks/articles/opinion-2027-show-market-tech-055655883.html
  > - Microsoft (MSFT) is already demonstrating earnings growth, with adjusted EPS rising 18% in its fiscal first quarter against analysts' expectations of 16% growth for the full fiscal year. - Meta Platforms (META) has more to prove, with analysts expecting 21% earnings growth in 2027 despite mounting capital expenditures.
## TSLA  (8 leads)
- Tue 22 Dec | marketscreener.com | Tesla, Inc. : JP Morgan remains Neutral
  https://www.marketscreener.com/news/tesla-inc-jp-morgan-remains-neutral-ce7850d3df8bf52c
  (page: did not load (403))
- Tue 22 Dec | Investor's Business Daily | Dow Jones Futures: Stocks Extend Winning Streaks As Elon Musk-Led SpaceX, Tesla, Rubrik Eye Latest Buy Points
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-sp500-nasdaq-elon-musk-spacex-tesla-stock/
  > Futures for the Dow Jones Industrial Average and the other major stock indexes traded mixed ahead of Tuesday's open after the Dow industrials, S&P 500 and Nasdaq composite extended their winning streaks to four sessions Monday in a holiday-shortened week.
- Tue 22 Dec | Pluang | Tesla has lagged the S&P 500 since its 2020 inc...
  https://pluang.com/en/news-feed/kinerja-tesla-tertinggal-dari-sp-500-usai-masuk-indeks
  (page: did not load (403))
## JPM  (8 leads)
- Tue 22 Dec | The Financial Express | Astral, Hitachi Energy to Polycab: JPMorgan sees 8% to 33% upside in 7 industrial stocks
  https://www.financialexpress.com/market/astral-hitachi-energy-to-polycab-jpmorgan-sees-8-to-33-upside-in-7-industrial-stocks-4416710/
  (page: did not load (403))
- Tue 22 Dec | FlipItMoney | Gold's decline prompts JPMorgan, Morgan Stanley to highlight top stock picks
  https://flipit.money/flips/golds-decline-prompts-jpmorgan-morgan-stanley-to-highlight-top-stock-picks
  (page: only 56 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | Adgully | Citi brings in ex-JPMorgan Chase marketer Kristin Faucher to lead 100-member brand team
  https://www.adgully.com/post/25340/citi-brings-in-ex-jpmorgan-chase-marketer-kristin-faucher-to-lead-100-member-brand-team
  > Citi has created a new senior brand leadership role, appointing Kristin Faucher as Managing Director and Head of Brand and Creative. The former JPMorgan Chase executive will oversee a team of more than 100 professionals responsible for advertising, events, social media and the bank's in-house creative agency.
## XOM  (8 leads)
- Mon 21 Dec | MarketBeat | ExxonMobil (NYSE:XOM) Shares Climb 1% After Analyst Upgrade
  https://www.marketbeat.com/instant-alerts/price-exxonmobil-nyse-xom-shares-climb-1-after-analyst-upgrade-2026-12-21/
  > ExxonMobil (NYSE:XOM) Shares Climb 1% After Analyst Upgrade - ExxonMobil shares rose 1% after Mizuho upgraded the stock from neutral to outperform and set a $192 price target. - Analyst sentiment was mixed overall: MarketBeat reported a consensus rating of Hold and an average price target of $177.04.
- Mon 21 Dec | MarketWatch | ExxonMobil Holdings Corp. stock underperforms Monday when compared to competitors despite daily gains
  https://www.marketwatch.com/data-news/exxonmobil-holdings-corp-stock-underperforms-monday-when-compared-to-competitors-despite-daily-gains-166498ef-b9052031168c?mod=mw_quote_news
  (page: did not load (401))
- Mon 21 Dec | GuruFocus | Emprise Bank's ExxonMobil Holdings Corp(XOM) Holding History
  https://www.gurufocus.com/guru-portfolio/Emprise Bank/XOM
  (page: did not load (403))
## AVGO  (8 leads)
- Tue 22 Dec | TradingKey | House Passes Chip Control Bill; Nvidia and AMD Fall 5%, TSMC and Broadcom Drop Over 3%
  https://www.tradingkey.com/analysis/stocks/us-stocks/262357601-house-chip-bill-nvidia-amd-tsmc-broadcom-ai-tradingkey
  > House Passes Chip Control Bill; Nvidia and AMD Fall 5%, TSMC and Broadcom Drop Over 3% On December 21, Eastern Time, the U.S. House passed the Export Control Modernization Act of 2026, triggering a sharp sell-off in AI chip stocks, led by Nvidia's 5.04% drop.
- Tue 22 Dec | AD HOC NEWS | Broadcom stock at EUR 362.83, down 1.10% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/broadcom-stock-at-eur-362-83-down-1-10-prozent-before-xetra/70694455
  > Broadcom develops advanced semiconductor solutions and critical infrastructure software. On Xetra, the stock closed at EUR 366.85 on Monday, December 21, 2026. Broadcom business and market context - Broadcom supplies advanced semiconductor solutions and critical infrastructure software.
- Tue 22 Dec | MarketBeat | Rep. Dan Newhouse Buys Shares of Broadcom Inc. (NASDAQ:AVGO)
  https://www.marketbeat.com/instant-alerts/congress-rep-dan-newhouse-buys-shares-of-broadcom-inc-nasdaq-avgo-2026-12-22/
  > Dan Newhouse Buys Shares of Broadcom Inc. Dan Newhouse bought $1,001–$15,000 of Broadcom shares on Dec. 11 in his Edward Jones IRA, according to a Dec. - Broadcom beat quarterly earnings and revenue estimates, with revenue up 96.7% year over year.
- Tue 22 Dec | Pluang | Broadcom expects AI chip revenue to surge throu...
  https://pluang.com/en/news-feed/pertumbuhan-ai-broadcom-batas-kapitalisasi-pasar-potensi-10-kali
  (page: did not load (403))
- Tue 22 Dec | Nasdaq | Is Broadcom a Millionaire-Maker Stock?
  https://www.nasdaq.com/articles/broadcom-millionaire-maker-stock-0
- Tue 22 Dec | Kalkine Media | S&P 500 Stock in Focus: Broadcom (NASDAQ:AVGO) Draws Attention Through Artificial-Intelligence Adoption
  https://kalkinemedia.com/us/stocks/artificial-intelligence/sp-500-stock-in-focus-broadcom-nasdaqavgo-draws-attention-through-artificial-intelligence-adoption
- Tue 22 Dec | BigGo Finance | Morgan Stanley Backs Broadcom's Jalapeno: Oracle's $15.7 Billion Financing Seen as Order Endorsement, Maintains Overweight
  https://finance.biggo.com/news/b8c50721-eaae-4b0e-98b5-52928dda9a0e
- Tue 22 Dec | AAstocks | M Stanley: Broadcom Inc. (AVGO.US) Jalapeno Chip Shows Positive Signs, Maintains Overweight Rating
  https://www.aastocks.com/en/stocks/news/aafn-news/NOW.1560695/1
## BRK.B  (8 leads)
- Tue 22 Dec | Farm Progress | Top hits from Warren Buffett
  https://www.farmprogress.com/farm-business/top-hits-from-warren-buffett
  (page: did not load (403))
- Tue 22 Dec | The Globe and Mail | Does Micron’s Massive Share Repurchase Plan Make the Stock a Buy? Here’s What Warren Buffett Might Have Said.
  https://www.theglobeandmail.com/investing/markets/stocks/BRK-B-N/pressreleases/9389963/does-microns-massive-share-repurchase-plan-make-the-stock-a-buy-heres-what-warren-buffett-might-have-said/
  > - Micron bought back $19 billion worth of stock and has $52 billion remaining in its authorization. - Buffett's explanation of why Berkshire doesn't always use excess cash to buy back shares has big implications for Micron's stock value. 9 and its first-quarter earnings report on Dec.
- Tue 22 Dec | Investing.com Nigeria | Form 13D/A Berkshire Hathaway Inc. For: 22 December By Investing.com
  https://ng.investing.com/news/stock-market-news/form-13da-berkshire-hathaway-inc-for-22-december-93CH-2872346
  (page: did not load (403))
## WMT  (8 leads)
- Tue 22 Dec | AD HOC NEWS | Walmart stock at EUR 115.58, up 2.45% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-at-eur-115-58-up-2-45-prozent-before-xetra/70694473
  > Walmart runs a tech-powered omnichannel retail network across stores, online channels and mobile devices. On Xetra, the stock closed at EUR 112.82 on Monday, December 21, 2026. - Walmart operates a tech-powered omnichannel retail business across stores, online channels and mobile devices.
- Tue 22 Dec | FXStreet | Top stock reports for NVIDIA, Walmart and Merck
  https://www.fxstreet.com/news/top-stock-reports-for-nvidia-walmart-and-merck-202612220722
  (page: did not load (403))
- Tue 22 Dec | The Globe and Mail | Walmart Gains 12.8% in 3 Months: Can Digital Momentum Keep It Going?
  https://www.theglobeandmail.com/investing/markets/stocks/WMT-Q/pressreleases/9382630/walmart-gains-12-8-in-3-months-can-digital-momentum-keep-it-going/
  > Walmart Gains 12.8% in 3 Months: Can Digital Momentum Keep It Going? Walmart Inc.WMT shares have gained 12.8% in the past three months, while its Zacks sub-industry has declined 3.9% and the S&P 500 has fallen 5.7%. comparable sales excluding fuel increased 2.9% in the third quarter of fiscal 2027. [Figures on the page: nine months; one quarter. Check which one each figure is.]
## V  (8 leads)
- Mon 21 Dec | MarketBeat | Visa (NYSE:V) Stock Price Up 1% on Analyst Upgrade
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-stock-price-up-1-on-analyst-upgrade-2026-12-21/
  > Visa (NYSE:V) Stock Price Up 1% on Analyst Upgrade - Visa shares rose 1% after Truist raised its price target from $470 to $482 and maintained a Buy rating; the stock traded around $432.70. - Analyst sentiment was broadly positive: the consensus rating was Buy, with an average price target of $447.63. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Mon 21 Dec | StockTitan | OpenTable Launches Visa Gift Card for U.S. Dining
  https://www.stocktitan.net/news/BKNG/give-the-gift-of-dining-out-with-the-new-open-table-visa-gift-bb86iq06p24q.html
  > Give the Gift of Dining Out with the New OpenTable Visa Gift Card OpenTable (BKNG) launched its Visa gift card in the U.S. for use at full-service restaurants and bars that accept Visa.
- Mon 21 Dec | MarketWatch | Visa Inc. Cl A stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/visa-inc-cl-a-stock-outperforms-competitors-on-strong-trading-day-39a7b46b-d19924f974dc?mod=mw_quote_news
  (page: did not load (401))
## ORCL  (8 leads)
- Tue 22 Dec | AD HOC NEWS | Oracle stock slips 2.74% to EUR 110.21 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/oracle-stock-slips-2-74-prozent-to-eur-110-21-before-xetra/70694516
  > Oracle stock traded at EUR 110.21 on Lang & Schwarz at 08:44 CET on Tuesday, December 22, 2026, 2.74% below the Xetra close of EUR 113.32 on Monday, December 21, 2026. Oracle provides cloud infrastructure, database technology and enterprise applications to businesses worldwide.
- Tue 22 Dec | Yahoo Finance | Cognizant introduces agentic AI offering for Oracle enterprise finance
  https://finance.yahoo.com/news/cognizant-introduces-agentic-ai-offering-071501099.html
  > Cognizant has announced the launch of Cognizant Agentic Finance Transformation for Oracle, a service intended to help businesses enhance their Oracle-based finance operations using agentic AI.
- Tue 22 Dec | Jagran Josh | Oracle Layoffs and Stock Recovery: How AI Growth, Cost Cutting, Investor Sentiment and US Government AI Initiatives Is Shaping Stock Performance
  https://www.jagranjosh.com/general-knowledge/oracle-layoffs-and-stock-recovery-how-ai-growth-cost-cutting-investor-sentiment-and-us-government-ai-initiatives-is-shaping-stock-performance-1820015094-1
  > Oracle Layoffs and Stock Recovery: How AI Growth, Cost Cutting, Investor Sentiment and US Government AI Initiatives Is Shaping Stock Performance Oracle's reported layoffs highlight the link between AI investments, workforce reduction, rising debt and stock market performance.
## COST  (8 leads)
- Tue 22 Dec | Simply Wall St | Missed Costco Wholesale (COST)'s Run? Here Is What Holders Saw
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/missed-costco-wholesale-costs-run-here-is-what-holders-saw
  > If you had put Costco Wholesale on your watchlist a year ago, the past 12 months probably forced you to revisit that call. Holding Costco Wholesale over the past year would have returned 25.4%, including dividends.
- Tue 22 Dec | Yahoo Finance | The Bet Costco Wholesale (COST) Holders Made
  https://finance.yahoo.com/markets/stocks/articles/bet-costco-wholesale-cost-holders-060907971.html
  > Costco Wholesale grabbed headlines late in the period with a record US$30 per share special dividend and a fresh buyback plan, all on the back of strong sales updates. For Costco Wholesale shareholders, the return over the past year was 25.4%, including dividends.
- Tue 22 Dec | Coinpaper | Costco Is Giving Tariff Money Back to Shoppers, but There’s a Catch
  https://coinpaper.com/41026/costco-is-giving-tariff-money-back-to-shoppers-but-there-s-a-catch
  > - Costco received $489 million in tariff refunds and is returning most of the money to customers through lower prices - Costco shares fell approximately 3.4% after the Dec. - Costco faces class-action lawsuits from customers seeking direct compensation for previously inflated prices
- Tue 22 Dec | Yahoo Finance | Costco Announces Nearly $500 Million Worth of Good News for Customers
  https://finance.yahoo.com/economy/policy/articles/costco-announces-nearly-500-million-023100053.html
  > Costco shoppers received some good news over the weekend as they can start to look forward to lower prices on a number of popular items in the new year.
- Tue 22 Dec | Yahoo Finance | Costco keeps cutting prices with Trump tariff refunds: 8 items to look for
  https://finance.yahoo.com/economy/policy/articles/costco-keeps-cutting-prices-trump-022711221.html
- Tue 22 Dec | Mashed | The 5 Best New Frozen Dinners From Costco In 2026
  https://www.mashed.com/2353501/best-new-frozen-dinners-costco-2026/
- Mon 21 Dec | Investing.com Nigeria | Mizuho reiterates Costco stock Outperform after investor meetings By Investing.com
  https://ng.investing.com/news/stock-market-news/mizuho-reiterates-costco-stock-outperform-after-investor-meetings-93CH-2871836
- Mon 21 Dec | MarketBeat | Costco Wholesale (NASDAQ:COST) Stock Price Down 1% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-costco-wholesale-nasdaq-cost-stock-price-down-1-heres-why-2026-12-21/
## NFLX  (8 leads)
- Tue 22 Dec | Moomoo | Hit Shows Lose Steam, Stock Price Halved: After Netflix’s Failed Bid for Warner, Where Is the Next Growth Engine?
  https://www.moomoo.com/news/post/1008256302/hit-shows-lose-steam-stock-price-halved-after-netflix-s
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | Yahoo Finance | Will Netflix Bounce Back in 2027? Hollywood Execs Think It's a Buy.
  https://finance.yahoo.com/markets/stocks/articles/netflix-bounce-back-2027-hollywood-025002193.html
  > Netflix (NASDAQ:NFLX) is one company that will be happy to turn the page on 2026. Shares of the leading streamer are down 33% year-to-date through Dec. 21 due to weak engagement trends, slowing revenue growth, and questions about its long-term growth opportunity after its attempt to buy Warner Bros. Missed Nvidia in 2009?
- Tue 22 Dec | Pluang | Hollywood executives picked Netflix as their top entertainment stock, though it ranked third as a place to sell TV shows.
  https://pluang.com/en/news-feed/prospek-saham-netflix-2027-eksekutif-hollywood-melihat-nilai
  (page: did not load (403))
## INTC  (8 leads)
- Tue 22 Dec | Invezz | Intel stock: could Nvidia's China crisis unlock a $20 billion windfall?
  https://invezz.com/za/news/2026/12/22/intel-stock-could-nvidias-china-crisis-unlock-a-dollar20-billion-windfall/
  > - Intel reportedly secures commitments for more than two million AI chips. - Nvidia's China troubles could unlock a $20 billion opportunity for Intel.
- Tue 22 Dec | PrimeXBT | Intel wins major China AI chip commitments as Nvidia shipments stall
  https://primexbt.com/news/intel-wins-major-china-ai-chip-commitments-as-nvidia-shipments-stall/
  > Intel has won major purchase commitments in China for its new Crescent Island AI chips, according to three people familiar with the matter. The opening comes as Nvidia suspends shipments of export-compliant chips to the country. No firm orders have been placed yet, and US export controls could also threaten Intel's plans.
- Tue 22 Dec | Kalkine Media | Intel (NASDAQ:INTC) Plunges After a Weak Forecast Despite Strong Quarterly Revenue Growth
  https://kalkinemedia.com/us/stocks/technology/intel-nasdaqintc-plunges-after-a-weak-forecast-despite-strong-quarterly-revenue-growth
  > - Revenue grew strongly, led by data center and foundry. - Guidance for the next quarter was far below analyst expectations.
## LLY  (8 leads)
- Tue 22 Dec | 헬스조선 | Next-Generation Obesity Drugs Target Amylin and Three Hormones as Wegovy-Mounjaro Rivalry Expands
  https://health.chosun.com/english/site/data/html_dir/2026/12/22/2026122202585.html
  > The obesity drug rivalry between Novo Nordisk and Eli Lilly is expanding into a competition over next-generation medicines. Novo has received U.S.
- Tue 22 Dec | The Globe and Mail | Eli Lilly’s Next Growth Chapter Could Extend Well Beyond Weight-Loss Drugs
  https://www.theglobeandmail.com/investing/markets/stocks/AMGN/pressreleases/9381741/eli-lillys-next-growth-chapter-could-extend-well-beyond-weight-loss-drugs/
  > Eli Lilly’s Next Growth Chapter Could Extend Well Beyond Weight-Loss Drugs The 24/7 Wall St. price target for Eli Lilly (NYSE:LLY) is $1,520.74. That is about 16% above the current $1,315 share price. Metric Value Current Price $1,315 Price Target from 24/7 Wall St. $1,520.74 Upside/Downside 15.6% Recommendation BUY Confidence Level 90%
- Mon 21 Dec | scanx.trade | Prelude Therapeutics signs supply deal with Eli Lilly for cancer trial
  https://scanx.trade/stock-market-news/companies/prelude-therapeutics-signs-supply-deal-eli-lilly-cancer-trial/53437044
  > Prelude Therapeutics signs supply deal with Eli Lilly for cancer trial - Prelude Therapeutics enters clinical trial collaboration with Eli Lilly - Agreement supplies abemaciclib and imlunestrant for Phase 1 trial of PRT13722 - FDA cleared IND application; enrolment starts Q4 2026 - Preclinical data shows improved safety profile versus dual KAT6A/B inhibitors
Read 83 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ABUK, ALCN, EMFD, AMOC, SKPC.
