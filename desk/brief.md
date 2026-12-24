# Desk brief, Thursday, December 24, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-23 (15.68); Treasury yields to 2026-12-23 (10-year 5.03%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 137s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-04 ETEL results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 51.4
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.0%, median P/E 9.4; cheapest ENGC +117%, AMOC +96%, MASR +88%; dearest VALU -53%, BTFH -61%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 170s (GitHub Actions). 
- **leads**: ok in 242s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 8 needed a retry.

## Since the last desk (2026-12-22, closes as of 2026-12-21)
- EGX sessions to cover: 2026-12-22, 2026-12-23. Flows still missing for: 2026-12-22, 2026-12-23 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,806.10 (+0.39%); EGX70 EWI 16,555.20 (+0.32%); USD/EGP 53.99 (+0.18%); Gold 21K 5,630.00 (-0.09%); Brent 90.65 (-3.46%); S&P 500 7,378.44 (+0.82%); Nasdaq 25,028.96 (+1.14%); Bitcoin 47,781.00 (+1.00%)
- Since the last desk's closes (2026-12-21): EGX30 +1.00%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): NVDA +4.4%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - EGAL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 34, neither stretched nor washed out; the 50-day average crossed below the 200-day today.
    - V: In an uptrend: above its 50-day average, which is above the 200-day; RSI 62, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX AREH (Egyptian Real Estate Group) +8.6%; EGX BONY (Bonyan for Development and Trade) +7.9%; EGX MEPA (Medical Packaging Company) +5.7%; EGX OFH (O B Financial Holding) +5.6%; EGX ATQA (Misr National Steel) +5.5%; EGX RUBX (Rubex International for Plastic & Acrylic Manufacturing) -5.8%; EGX COSG (Cairo Oils & Soap) +14.8% on 2026-12-22 (missed: set egx/missed/t=COSG/why, source, url); EGX TANM (Tanmiya for Real Estate Investment) +7.2% on 2026-12-22 (missed: set egx/missed/t=TANM/why, source, url); EGX SUGR (Delta Sugar) +6.8% on 2026-12-22 (missed: set egx/missed/t=SUGR/why, source, url); EGX KABO (El Nasr Clothing & Textiles) +5.8% on 2026-12-22 (missed: set egx/missed/t=KABO/why, source, url); EGX EGTS (Egyptian for Tourism Resorts) +5.4% on 2026-12-22 (missed: set egx/missed/t=EGTS/why, source, url); EGX CRST (Creast mark For Contracting) -7.9% on 2026-12-22 (missed: set egx/missed/t=CRST/why, source, url); US ANT (Anthropic, PBC) +10.9%; US CRWV (CoreWeave) +6.6%; US SMCI (Super Micro Computer) +5.5%; US COHR (Coherent) +5.3%; US FTAI (FTAI Aviation) +5.2%; US ASTS (AST SpaceMobile) -5.2%; US STRD (Strategy Inc 10 % Perp Stride Pfd Registered Shs Series A) +8.2% on 2026-12-22 (missed: set us/missed/t=STRD/why, source, url); US STRK (Strategy Inc 8 % Pfd Registered shs Series A) +6.4% on 2026-12-22 (missed: set us/missed/t=STRK/why, source, url); US MSTR (Strategy) +6.1% on 2026-12-22 (missed: set us/missed/t=MSTR/why, source, url); US CDNS (Cadence Design Systems) -13.9% on 2026-12-22 (missed: set us/missed/t=CDNS/why, source, url); US COHR (Coherent) -12.6% on 2026-12-22 (missed: set us/missed/t=COHR/why, source, url); US SNPS (Synopsys) -10.7% on 2026-12-22 (missed: set us/missed/t=SNPS/why, source, url); US IONQ (IonQ) -9.7% on 2026-12-22 (missed: set us/missed/t=IONQ/why, source, url); US CBRS (Cerebras Systems) -9.5% on 2026-12-22 (missed: set us/missed/t=CBRS/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-23 (TradingView's previous closes, read during the next session; Mubasher's list refused), 197 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (200)
US: 2026-12-23, 842 companies
US week and month: US companies worth $10bn or more (841)
EGX30 heatmap: 2026-12-23, 31 members
US heatmap: 2026-12-23, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-23
(then the movers of earlier sessions the desk did not cover: missed)
## AREH +8.6%  Egyptian Real Estate Group
- no headlines found
## BONY +7.9%  Bonyan for Development and Trade
- no headlines found
## MEPA +5.7%  Medical Packaging Company
- Wed 23 Dec | TradingView | Medical Packaging Company Market Cap – EGX:MEPA
  https://www.tradingview.com/symbols/EGX-MEPA/financials-market-cap/
  > Current and historical market cap As of Dec 24, 2026, Medical Packaging Company market cap is 799.10 M EGP. It moves with the MEPA stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Medical Packaging Company valuation.
## OFH +5.6%  O B Financial Holding
- Wed 23 Dec | TradingView | O B Financial Holding Market Cap – EGX:OFH
  https://www.tradingview.com/symbols/EGX-OFH/financials-market-cap/
  > Current and historical market cap As of Dec 24, 2026, O B Financial Holding market cap is 2.85 B EGP. It moves with the OFH stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives O B Financial Holding valuation.
## ATQA +5.5%  Misr National Steel
- no headlines found
## RUBX -5.8%  Rubex International for Plastic & Acrylic Manufacturing
- Tue 22 Dec | TradingView | Rubex International for Plastic & Acrylic Manufacturing Market Cap – EGX:RUBX
  https://www.tradingview.com/symbols/EGX-RUBX/financials-market-cap/
  (page: only 58 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EPPK -5.0%  El Ahram Co. for Printing & Packing
- no headlines found
## EBSC -4.3%  Osool ESB Securities Brokerage
- no headlines found
## ARAB -3.3%  Arab Developers Holding
- no headlines found
## GGCC -3.2%  Giza General Contracting & Real Estate Investment
- no headlines found
## COSG +14.8%  Cairo Oils & Soap  (missed session 2026-12-22)
- Tue 22 Dec | TradingView | Cairo Oils & Soap Market Cap – EGX:COSG
  https://www.tradingview.com/symbols/EGX-COSG/financials-market-cap/
  > Current and historical market cap As of Dec 24, 2026, Cairo Oils & Soap market cap is 967.20 M EGP. It moves with the COSG stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Cairo Oils & Soap valuation.
## TANM +7.2%  Tanmiya for Real Estate Investment  (missed session 2026-12-22)
- no headlines found
## SUGR +6.8%  Delta Sugar  (missed session 2026-12-22)
- Wed 23 Dec | TradingView | Delta Sugar Market Cap – EGX:SUGR
  https://www.tradingview.com/symbols/EGX-SUGR/financials-market-cap/
  > Current and historical market cap As of Dec 24, 2026, Delta Sugar market cap is 8.05 B EGP. It moves with the SUGR stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Delta Sugar valuation.
## KABO +5.8%  El Nasr Clothing & Textiles  (missed session 2026-12-22)
- no headlines found
## EGTS +5.4%  Egyptian for Tourism Resorts  (missed session 2026-12-22)
- no headlines found
## CRST -7.9%  Creast mark For Contracting  (missed session 2026-12-22)
- Wed 23 Dec | TradingView | Creast Mark For Contracting And Real Estate Development Market Cap – EGX:CRST
  https://www.tradingview.com/symbols/EGX-CRST/financials-market-cap/
  (page: only 60 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)

# US 2026-12-23
(then the movers of earlier sessions the desk did not cover: missed)
## ANT +10.9%  Anthropic, PBC
- Wed 23 Dec | Yahoo! Finance Canada | Anthropic, PBC (ANT.SW) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT.SW/
  > Skip to navigation Skip to main content Skip to right column Swiss - Delayed Quote • CHF Anthropic, PBC (ANT.SW) Math.sign(t - n)" __svelte_plugins="[object Object],[object Object]" data="[object Object]"> :host{display:inline-block;direction:ltr;white-space:nowrap;line-height:1}span{display:inline-block}:host([data-will-change]) span{will-change:transform}.number,.digit{padding:round(nearest, calc(var(--number-flow-mask-height, 0.25em) / 2), 1px) 0}.symbol{white-space:pre}130.06:where(number-flow-svelte){line-height:1}number-flow-svelte > span{font-kerning:none;display:inline-block;padding:calc(round(nearest, calc(var(--number-flow-mask-height, 0.25em) / 2), 1px) * 2) 0}130.06 Math.sign
- Wed 23 Dec | Yahoo Finance UK | Anthropic, PBC (ANT) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/ANT/
  > Anthropic, PBC Class A Common Stock (ANT) - Previous close  137.85 - Bid 151.60 x 1000 - Ask 153.80 x 1000 - Day's range  140.45 - 153.07 - 52-week range  73.85 - 155.99 - Market cap (intra-day)  2.044T - Beta (5Y monthly) -- - EPS (TTM)  -8.56
- Tue 22 Dec | www.marketscreener.com | Anthropic, PBC : Jefferies reiterates its Buy rating
  https://www.marketscreener.com/quote/stock/ANTHROPIC-PBC-209670355/news/Anthropic-PBC-Jefferies-reiterates-its-Buy-rating-55001829/?utm_medium=RSS&utm_source=googlenews&utm_content=20261222
  (page: did not load (403))
- Tue 22 Dec | TIKR.com | Anthropic Soars 21% in a Week Into Its Nasdaq-100 Debut: Every Fund “Has to Own Anthropic,” per Nomura
  https://www.tikr.com/blog/anthropic-soars-21-in-a-week-into-its-nasdaq-100-debut-every-fund-has-to-own-anthropic-per-nomura?ref=tikrblog
  > - Anthropic stock rose 21% in the week through Monday, Dec. 21, and closed above a $2 trillion market value on Friday, its last session before joining the Nasdaq-100.
## CRWV +6.6%  CoreWeave
- Thu 24 Dec | TradingKey | CoreWeave Draws Institutional Buying After 75% Stock Plunge, Is a 2027 Rebound Opportunity Emerging?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262360400-coreweave-retreats-brad-gerstner-accumulate-crwv-tradingkey
  > CoreWeave Draws Institutional Buying After 75% Stock Plunge, Is a 2027 Rebound Opportunity Emerging? Altimeter Capital has repurchased shares of CoreWeave following a sharp pullback, signaling improved risk compensation. CoreWeave demonstrated robust Q3 2026 revenue growth of 168% year-over-year to $3.661 billion, supported by a substantial $132.5 billion backlog.
- Thu 24 Dec | The Globe and Mail | CoreWeave Has Jumped 35% in a Week and Is Climbing 7% Today. What Will It Take to Get CRWV Stock Back to $70?
  https://www.theglobeandmail.com/investing/markets/stocks/IREN/pressreleases/9417942/coreweave-has-jumped-35-in-a-week-and-is-climbing-7-today-what-will-it-take-to-get-crwv-stock-back-to-70/
  > CoreWeave Has Jumped 35% in a Week and Is Climbing 7% Today. What Will It Take to Get CRWV Stock Back to $70? - CoreWeave (CRWV) has surged 35% in a week yet remains down 22% this year, needing a 26% gain to reclaim $70.
- Thu 24 Dec | Quantisnow | CoreWeave (CRWV) CFO Agrawal sold 57,483 shares for $3M at an average $52.19 under a 10b5-1 plan
  https://www.quantisnow.com/insight/chief-financial-officer-nitin-agrawal-sold-3000076-worth-of-shares-6840431
  (page: did not load (403))
- Thu 24 Dec | Tekedia | Altimeter’s Brad Gerstner returns to Nvidia and CoreWeave after steep AI stock sell-off
  https://www.tekedia.com/altimeters-brad-gerstner-returns-to-nvidia-and-coreweave-after-steep-ai-stock-sell-off/
  > Altimeter Capital founder Brad Gerstner has rebuilt positions in Nvidia and CoreWeave after sharply reducing the investment firm’s exposure to artificial intelligence infrastructure stocks earlier this year, explaining that the latest market sell-off has created an attractive entry point for investors willing to accept economic and sector risks.
## SMCI +5.5%  Super Micro Computer
- Thu 24 Dec | Kalkine Media | S&P 500 Stock in Focus: Super Micro Computer (NASDAQ:SMCI): The Story Behind AI Server Systems
  https://kalkinemedia.com/us/stocks/technology/sp-500-stock-in-focus-super-micro-computer-nasdaqsmci-the-story-behind-ai-server-systems
  > - AI server systems, rack scale computing and liquid cooling products shape how Super Micro Computer (SMCI) is read within technology stocks. - Super Micro Computer's announcements, results and filings stand as the primary record beneath this article.
- Thu 24 Dec | AD HOC NEWS | Super Micro Gains as Chip Stocks Bounce Back; Board Seeks Bigger Share Reserve
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/super-micro-gains-as-chip-stocks-bounce-back-board-seeks-bigger-share-reserve/70698511
  > Super Micro Computer shares closed at 27.40 USD on Wednesday, rising 5.5% as AI hardware and chip names recovered from the previous session's sell-off. The rebound followed a Tuesday slump across the sector, triggered after the US Congress passed legislation tightening export controls on advanced AI chips destined for China.
- Wed 23 Dec | GuruFocus | Super Micro Computer (SMCI): A Smart Investment or a Value Trap? An In-Depth Exploration
  https://www.gurufocus.com/news/9269603/super-micro-computer-smci-a-smart-investment-or-a-value-trap-an-indepth-exploration?utm_source=marketwatch&utm_medium=syndication&utm_campaign=headlines&utm_term=SMCI&r=4bf001661e6fdd88d0cd
  (page: did not load (403))
- Wed 23 Dec | Investing.com | Super Micro Computer (SMCI) Stock Forums
  https://www.investing.com/equities/super-micro-compu-commentary
  (page: did not load (403))
## COHR +5.3%  Coherent
- Thu 24 Dec | Yahoo Finance | Coherent Corp. (COHR) Stock Forecasts
  https://finance.yahoo.com/research/reports/ARGUS_3813_QuantitativeReport_1797984000000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | Yahoo Finance | Coherent (COHR) Could Be a Major AI Winner in 2027 as Wall Street Bets on Optical Networking
  https://finance.yahoo.com/technology/ai/articles/coherent-cohr-could-major-ai-231025452.html
  > We just published our list of the 10 Best AI Stocks to Buy for 2027 as Michael Burry Bets on an Nvidia Rebound, and Coherent Corp. (NYSE:COHR) ranked 7th on this list.
- Wed 23 Dec | TIKR.com | Coherent Is Up 34% in a Year, and Its CEO Expects Revenue Growth to “Exceed 60%.” Time to Buy?
  https://www.tikr.com/blog/coherent-is-up-34-in-a-year-and-its-ceo-expects-revenue-growth-to-exceed-60-time-to-buy?ref=tikrblog
  > - Coherent stock is up 34% in a year, even after Tuesday’s 13% drop on a chip-export bill. - Pro forma revenue rose 56% last quarter, and management expects fiscal 2027 growth above 60%. - Lumentum has gained more on faster growth, while Coherent is burning cash to add capacity.
- Wed 23 Dec | Admirals | Coherent Stock (COHR): Why It Fell 13% on 22 Dec 2026
  https://admiralmarkets.com/education/articles/shares/coherent-stock-cohr
  (page: did not load (403))
## FTAI +5.2%  FTAI Aviation
- Wed 23 Dec | GuruFocus | FTAI Aviation (FTAI)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9269638/ftai-aviation-ftais-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Wed 23 Dec | GuruFocus | Too Late to Buy FTAI Aviation (FTAI) After 5.2% Rally?
  https://www.gurufocus.com/news/9269575/too-late-to-buy-ftai-aviation-ftai-after-52-rally
  (page: did not load (403))
- Wed 23 Dec | TradingView | FTAI Aviation stock rises 5% as SpaceX link boosts power business prospects
  https://www.tradingview.com/news/invezz:b3a54a688094b:0-ftai-aviation-stock-rises-5-as-spacex-link-boosts-power-business-prospects/
  > FTAI Aviation stock rises 5% as SpaceX link boosts power business prospects FTAI Aviation stock (FTAI) gained nearly 5% on Wednesday after a Jefferies analyst pointed out that SpaceX is a potential client for the company's emerging power business.
- Wed 23 Dec | TOKENPOST | FTAI Aviation Shares Rose 4.86% Intraday on Dec. 23
  https://www.tokenpost.com/news/investing/81516
  > FTAI Aviation shares traded at $199.01 at 3:12 p.m. ET (20:12 UTC) on Dec. 23, up 4.86% from the previous close and just below an hourly resistance level of $199.15.
## ASTS -5.2%  AST SpaceMobile
- Thu 24 Dec | Kalkine Media | Nasdaq Composite Stock in Focus: AST SpaceMobile (NASDAQ:ASTS) Brings Its Story in View
  https://kalkinemedia.com/us/stocks/growth/nasdaq-composite-stock-in-focus-ast-spacemobile-nasdaqasts-brings-its-story-in-view
  > - AST SpaceMobile (ASTS) is viewed through space-based cellular broadband, satellite network and carrier partnerships within growth stocks coverage. - The primary source on AST SpaceMobile is found in the company's statements, results and filings, which followers can consult in full.
- Wed 23 Dec | MarketBeat | AST SpaceMobile (NASDAQ:ASTS) Stock Price Down 5.2% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-ast-spacemobile-nasdaq-asts-stock-price-down-52-whats-next-2026-12-23/
  > AST SpaceMobile (NASDAQ:ASTS) Stock Price Down 5.2% - What's Next? - AST SpaceMobile shares fell 5.2% to $28.56, below their prior close of $30.12; trading volume was roughly in line with its daily average.
- Wed 23 Dec | MarketBeat | William Blair Reaffirms "Outperform" Rating for AST SpaceMobile (NASDAQ:ASTS)
  https://www.marketbeat.com/instant-alerts/analyst-william-blair-reaffirms-outperform-rating-for-ast-spacemobile-nasdaq-asts-2026-12-23/
  > William Blair Reaffirms "Outperform" Rating for AST SpaceMobile (NASDAQ:ASTS) - William Blair reiterated its “Outperform” rating on AST SpaceMobile. Across analysts, the stock has a “Moderate Buy” consensus and an average price target of $58.48.
- Wed 23 Dec | kalkine.com | AST SpaceMobile (NASDAQ:ASTS) Stock Trading Down 5% Today as Satellite Names Slip While SpaceX Climbs
  https://kalkine.com/news/technology/ast-spacemobile-nasdaqasts-stock-trading-down-5-today-as-satellite-names-slip-while-spacex-climbs
  > - AST SpaceMobile is trading down 4.55% near $28.75 without a company announcement. - Management targets about 45 BlueBird satellites in orbit by the middle of 2027. - Capital cost is estimated at $21 million to $23 million per satellite, launch included.
## IONQ -4.6%  IonQ
- Thu 24 Dec | AD HOC NEWS | IonQ's Overseas Ambitions Meet a Double Dose of Sector Pressure
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-s-overseas-ambitions-meet-a-double-dose-of-sector-pressure/70698830
- Thu 24 Dec | Foreign Policy Journal | Quantum Stocks Surge In Lockstep But Revenue Gaps Between IonQ (NASDAQ: IONQ), Rigetti (NASDAQ: RGTI), And D-Wave (NYSE: QBTS) Tell A Different Story
  https://www.foreignpolicyjournal.com/2026/12/23/quantum-stocks-surge-in-lockstep-but-revenue-gaps-between-ionq-nasdaq-ionq-rigetti-nasdaq-rgti-and-d-wave-nyse-qbts-tell-a-different-story/
- Thu 24 Dec | AD HOC NEWS | IonQ Extends Global Push Through Gulf and India Tie-Ups While Shares Retreat on Export-Control Fears
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-extends-global-push-through-gulf-and-india-tie-ups-while-shares-retreat-on-export-control-fears/70698539
- Wed 23 Dec | scanx.trade | IonQ shares rise 1.19% after signing multi-year quantum deal with Notch
  https://scanx.trade/stock-market-news/companies/ionq-shares-rise-1-19-signing-multi-year-quantum-deal-notch/58225037
## ZETA -3.3%  Zeta Global Holdings
- Thu 24 Dec | TradingView | Zeta Global Holdings Corp. Class A Market Cap – FWB:8EO
  https://www.tradingview.com/symbols/FWB-8EO/financials-market-cap/
- Wed 23 Dec | GuruFocus | Zeta Global Holdings (ZETA)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9269718/zeta-global-holdings-zetas-true-worth-a-complete-analysis-of-its-market-value
- Wed 23 Dec | GuruFocus | Zeta Global Holdings (ZETA) Down 3.3% but Still Overvalued
  https://www.gurufocus.com/news/9269592/zeta-global-holdings-zeta-down-33-but-still-overvalued
- Wed 23 Dec | Quiver Quantitative | Zeta Global Falls as Investors Digest Recent Deal Activity and a Strong Prior Run
  https://www.quiverquant.com/news/Zeta+Global+Falls+as+Investors+Digest+Recent+Deal+Activity+and+a+Strong+Prior+Run
## BSP -2.8%  Bending Spoons S.p.A
- Wed 23 Dec | Minichart | Bending Spoons Form 144: Affiliate Intends to Resell 1,649,583 Class A Shares
  https://www.minichart.com.sg/2026/12/23/mc-hkex-e8958ddc9617f0236585f7745484e292-bending-spoons-form-144-affiliate-intends-to-resell-1-649-583-class-a-shares/
- Wed 23 Dec | Minichart | Bending Spoons Form 144: Affiliate Files Notice to Sell Up to 1,981,654 Class A Shares
  https://www.minichart.com.sg/2026/12/23/mc-hkex-c7ac017ede18deca8da3506356a6f9e5-bending-spoons-form-144-affiliate-files-notice-to-sell-up-to-1-981-654-class-a-shares/
- Wed 23 Dec | Minichart | Bending Spoons Form 144: Proposed Sale of 1.52M Shares by Affiliates
  https://www.minichart.com.sg/2026/12/23/mc-hkex-0485b1506a40709f56493c0e43dcc0f1-bending-spoons-form-144-proposed-sale-of-1-52m-shares-by-affiliates/
- Wed 23 Dec | Business Insider | Bending Spoons S.p.A. Ordinary Shares (BSP) Stock Price and Data
  https://www.businessinsider.com/markets/stocks/bsp-stock
## BSY -2.8%  Bentley Systems, Incorporated
- Thu 24 Dec | Yahoo Finance | Bentley Systems, Incorporated (BSY) Stock Forecasts
  https://finance.yahoo.com/research/reports/ARGUS_6749_QuantitativeReport_1797984000000/
- Wed 23 Dec | TradingView | Bentley Systems, Incorporated Market Cap – NASDAQ:BSY
  https://www.tradingview.com/symbols/NASDAQ-BSY/financials-market-cap/
- Mon 21 Dec | Yahoo Finance UK | Bentley Systems, Incorporated (BSY) Stock forecasts
  https://uk.finance.yahoo.com/research/reports/ARGUS_6749_QuantitativeReport_1797379200000
## STRD +8.2%  Strategy Inc 10 % Perp Stride Pfd Registered Shs Series A  (missed session 2026-12-22)
- no headlines found
## STRK +6.4%  Strategy Inc 8 % Pfd Registered shs Series A  (missed session 2026-12-22)
- Tue 22 Dec | TradingView | Strategy Inc 8 % Pfd Registered shs Series A Market Cap – DUS:MIG
  https://www.tradingview.com/symbols/DUS-MIG/financials-market-cap/
  (page: only 62 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MSTR +6.1%  Strategy  (missed session 2026-12-22)
- Thu 24 Dec | Seeking Alpha | Strategy: I'm Down 50%, But I've Seen This Movie Before (MSTR)
  https://seekingalpha.com/article/4980115-strategy-im-down-50-percent-but-ive-seen-this-movie-before
  (page: did not load (403))
- Thu 24 Dec | TechGraph | Strategy Inc (MSTR) Share Price Today, Live Chart and News
  https://techgraph.co/stock-market/quote/mstr/
  > Buy or sell Strategy With our partner brokers The company MicroStrategy Inc was founded in 1989 and is headquartered in Tysons Corner, Virginia. MicroStrategy also specializes in providing mobile solutions that allow businesses to access important business data from anywhere and at any time.
- Thu 24 Dec | 파이낸셜뉴스 | Korea Investment & Securities’ Top Analysts Unveil 2027 Stock Market Strategy
  https://en.fnnews.com/news/202612241351048128
  > Provided by Korea Investment & Securities  [Financial News] Korea Investment & Securities will bring its leading research analysts together to assess the 2027 stock market outlook and identify promising investment opportunities.
- Thu 24 Dec | Stockhouse | Stock Market Winter Sale: Strategy, Vonovia and Power Metallic Mines – Where Are the Buying Opportunities?
  https://stockhouse.com/opinion/contributors/2026/12/23/stock-market-winter-sale-strategy-vonovia-and-power-metallic-mines-where-are
  (page: did not load (403))
## CDNS -13.9%  Cadence Design Systems  (missed session 2026-12-22)
- Thu 24 Dec | Yahoo Finance | Cadence Design Systems, Inc. (CDNS) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P00000100_AnalystReport_1798073662000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | MarketBeat | Cadence Design Systems (NASDAQ:CDNS) Stock Sale Disclosed by Rep. Kevin Hern
  https://www.marketbeat.com/instant-alerts/congress-cadence-design-systems-nasdaq-cdns-stock-sale-disclosed-by-rep-kevin-hern-2026-12-24/
  > Cadence Design Systems (NASDAQ:CDNS) Stock Sale Disclosed by Rep. Kevin Hern disclosed selling $15,001–$50,000 of Cadence Design Systems shares on November 27 from the Hern Family Foundation account; the disclosure was filed December 22.
- Wed 23 Dec | The Globe and Mail | Cadence Stock Just Had Its Worst Day Since December 2008
  https://www.theglobeandmail.com/investing/markets/stocks/COHR/pressreleases/9414020/cadence-stock-just-had-its-worst-day-since-december-2008/
  > Cadence Stock Just Had Its Worst Day Since December 2008 - Cadence (CDNS) plunged 14% to $278, its worst day since 2008, erasing $12 billion in market value and leaving shares 33% below June's record.
- Wed 23 Dec | TOKENPOST | Cadence Shares Trade at $275.675 as Hourly RSI Stands at 19.16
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
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.1, +117%), AMOC (P/E 4.2, +96%), MASR (P/E 4.6, +88%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, MCQE, PRDC, MTIE, ZMID, AMIA, VALU, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-24. Open each story before using it.
## COMI  (8 leads)
- Thu 24 Dec | بنكي | CIB بقائمة فوربس لأقوى 30 بنكًا عامًا في الشرق الأوسط
  https://www.bankygate.com/204472
  > واصل البنك التجاري الدولي مصر (CIB) تعزيز مكانته الإقليمية، بعد أن حلّ في المركز الثاني والعشرين ضمن قائمة مجلة «فوربس الشرق الأوسط» لأقوى 30 بنكًا عامًا مدرجًا في أسواق المال بالمنطقة لعام 2026، والتي ضمت كبرى المؤسسات المصرفية من 8 دول عربية. مؤشرات مالية قوية ونمو ملحوظ [Figures on the page: unaudited or preliminary; nine months. Check which one each figure is.]
- Thu 24 Dec | بوابة التكنولوجيا المالية | البنك التجاري الدولي «CIB» ضمن قائمة «فوربس» لأقوى 30 بنكًا عامًا في الشرق الأوسط لعام 2026
  https://fintechgate.net/260997
  > البنك التجاري الدولي «CIB» ضمن قائمة «فوربس» لأقوى 30 بنكًا عامًا في الشرق الأوسط لعام 2026 حلّ البنك التجاري الدولي (CIB) ضمن قائمة «فوربس» لأقوى 30 بنكًا عامًا في الشرق الأوسط لعام 2026. وتأسس البنك التجاري الدولي عام 1975، ويقوده الرئيس التنفيذي هشام عز العرب، ويدير 215 فرعًا و11 وحدة في مصر.
- Thu 24 Dec | متن نيوز | أرباح 100 ألف جنيه في شهادات البنك الأهلي وبنك مصر والتجاري الدولي
  https://www.matnnews.com/320883
  > أرباح 100 ألف جنيه في شهادات البنك الأهلي وبنك مصر والتجاري الدولي تواصل شهادات الادخار المطروحة في البنوك جذب اهتمام المدخرين، في ظل تنوع الأوعية الادخارية واختلاف أسعار العائد ودوريات الصرف، مع وصول العائد على بعض الشهادات إلى 22% سنويًا، وذلك بعد قرار البنك المركزي المصري بتثبيت أسعار الفائدة.
## TMGH  (7 leads)
- Wed 23 Dec | AD HOC NEWS | Talaat Moustafa Group stock: Noor City opens after 4.42bn US dollars
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/talaat-moustafa-group-stock-noor-city-opens-after-4-42bn-us-dollars/70698341
  > Talaat Moustafa Group's Noor City opened east of Cairo on December 20 after the developer invested 4.42 billion US dollars over four years, according to Forbes Middle East. Prime Minister Mostafa Madbouly inaugurated the project in Capital Gardens, east of Cairo.
- Wed 23 Dec | جريدة المال | طلعت مصطفى للتجزئة
  https://almalnews.com/tag/طلعت-مصطفى-للتجزئة/1/
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | جريدة حابي | طلعت مصطفى للتجزئة تفتتح ثاني متاجر Calliope الإيطالية في مصر
  https://hapijournal.com/2026/12/22/طلعت-مصطفى-للتجزئة-تفتتح-ثاني-متاجر-calliope/
  > مادة تسجيلية_ افتتحت شركة طلعت مصطفى للتجزئة (TMR) ، أحدث فروع العلامة الإيطالية العالمية Calliope في مول مصر، ليكون ثاني متاجر العلامة في مصر، بعد افتتاح الفرع الأول في سيتي سنتر ألماظة خلال شهر سبتمبر الماضي.
## ETEL  (4 leads)
- Wed 23 Dec | صدى البلد | محافظ أسوان يبحث مع المصرية للاتصالات خطة تطوير الخدمات الرقمية حتى 2028
  https://www.elbalad.news/7229215
  (page read: it never names the company, so probably not about it: skip)
- Wed 23 Dec | الأسبوع | المصرية للاتصالات ترسم خريطة التطوير الرقمي بأسوان حتى 2028
  https://www.elaosboa.com/3064396/
  > المصرية للاتصالات ترسم خريطة التطوير الرقمي بأسوان حتى 2028
- Wed 23 Dec | بوابة مولانا | أسوان تبحث مع المصرية للاتصالات تطوير الخدمات الرقمية حتى 2028
  https://mwlana.com/details/537909/
  > ناقش محافظ أسوان المهندس عمرو لاشين اليوم الأربعاء مع وفد الشركة المصرية للاتصالات خطة تطوير خدمات الاتصالات والبنية التحتية الرقمية بالمحافظة خلال السنوات الثلاث المقبلة من 2026 إلى 2028.
## PHDC  (8 leads)
- Wed 23 Dec | www.mltzm.com | بالم هيلز للتعمير تدعو مساهميها لحضور جمعية غير عادية لمناقشة تخفيض رأس المال في 14 يناير
  https://www.mltzm.com/28376
  > بالم هيلز للتعمير تدعو مساهميها لحضور جمعية غير عادية لمناقشة تخفيض رأس المال في 14 يناير أعلنت شركة بالم هيلز للتعمير عن انعقاد الجمعية العامة غير العادية يوم الخميس، 14 يناير 2027، في الساعة الثانية والنصف مساء.
- Wed 23 Dec | https://www.youlyou.com/ | بالم هيلز للتعمير تدعو مساهميها لجمعية غير عادية 14 يناير لمناقشة تخفيض رأس المال
  https://www.youlyou.com/126671
  > 1- بالم هيلز للتعمير تدعو مساهميها لحضور الجمعية العامة غير العادية يوم 14 يناير 2027 عبر التصويت الإلكتروني عن بعد. 2- الجمعية تناقش تخفيض رأس المال المصدر للشركة عن طريق إعدام أسهم الخزينة 3- تخفيض رأس المال يستلزم تعديل المادتين 6 و7 من النظام الأساسي للشركة
- Wed 23 Dec | مجلة البوصلة الاقتصادية | 14 يناير.. عمومية "بالم هيلز" تناقش تخفيض رأس المال إلى 5.6 مليار جنيه عبر إعدام أسهم الخزينة
  https://www.alboslanews.com/أسواق-مال/14-يناير-عمومية-بالم-هيلز-تناقش-تخفيض-رأس-المال-إلى-56-مليار-جنيه-عبر-إعدام-أسهم-الخزينة-432843
  > عمومية "بالم هيلز" تناقش تخفيض رأس المال إلى 5.6 مليار جنيه عبر إعدام أسهم الخزينة الأربعاء 23 ديسمبر 2026 -11:17 [Figures on the page: standalone; consolidated; nine months. Check which one each figure is.]
## SWDY  (3 leads)
- Wed 23 Dec | جريدة المال | السفير التركي بالقاهرة يرحب بتأسيس «السويدي إليكتريك» شركة في تركيا
  https://almalnews.com/2155872/السفير-التركي-بالقاهرة-يرحب-بتأسيس-«السويدي-إليكتريك»/
  > رحب صالح موطلو شن، السفير التركي لدى مصر، بقرار شركة السويدي إليكتريك تأسيس شركة في تركيا، معتبرًا الخطوة فرصة لتعزيز التعاون الاقتصادي والاستثماري بين القاهرة وأنقرة، وتوسيع مجالات الشراكة الصناعية بين الشركات المصرية والتركية.
- Wed 23 Dec | Wire & Cable India | Elsewedy Telecom Cables Signs Fibre Optic Supply Contract with Egypt’s EETC
  https://www.wirecable.in/elsewedy-telecom-cables-signs/
  > Elsewedy Telecom Cables has signed a new contract with Egyptian Electricity Transmission Company (EETC) to supply fibre optic solutions for connecting transformer substations across the Cairo region to Egypt’s national grid. The project aims to strengthen communication infrastructure and improve network reliability across the country’s power transmission system.
- Tue 22 Dec | اخبارك نت | أفريكسيم بنك والسويدي للتكنولوجيا يدربان 145 شاباً أفريقياً خلال 2026 | أموال الغد
  http://akhbarak.net/news/details/49614627/4/أفريكسيم-بنك-والسويدي-للتكنولوجيا-يدربان-145-شابا-أفريقيا-خلال-2026-أموال-الغد
  > عززت أكاديمية البنك الأفريقي للتصدير والاستيراد «أفريكسيم بنك» وجامعة السويدي للتكنولوجيا وشركة السويدي إليكتريك شراكتها لتنمية مهارات الشباب الأفريقي وتأهيلهم لسوق العمل، بعدما أتاحت برامج التعاون المشترك فرص التدريب العملي وتنمية المهارات لنحو 145 شاباً وشابة خلال عام 2026، إلى جانب مشاركة 260 فريقاً من 15 دولة في البرنامج الأفريقي للابتكار في التكنولوجيا النظيفة.
## ORAS  (2 leads)
- Wed 23 Dec | آراب فاينانس | EFG Hermes concludes advisory on Orascom Construction’s combination with OCI
  https://www.arabfinance.com/en/news/newdetails/efg-hermes-concludes-advisory-on-orascom-construction-combination-with-oci
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | TradingView | Orascom Construction PLC Market Cap – ADX:ORAS
  https://www.tradingview.com/symbols/ADX-ORAS/financials-market-cap/
  > Current and historical market cap As of Dec 24, 2026, Orascom Construction PLC market cap is 5.71 B AED. It moves with the ORAS stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Orascom Construction PLC valuation.
## FWRY  (4 leads)
- Thu 24 Dec | جريدة المال | بحوث نعيم توصي بشراء سهم فوري بسعر مستهدف 22.50 جنيه
  https://almalnews.com/2155982/بحوث-نعيم-توصي-بشراء-سهم-فوري-بسعر/
  (page: only 37 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 23 Dec | Alayam.com | «بنفت» ترفع سقف تحويلات «فوري» عبر تطبيقها لـ 45 ألف دينار
  https://www.alayam.com/alayam/economic/1156051/News.html
  (page: did not load (403))
- Wed 23 Dec | آراب فاينانس | Fawry sees EGP 1.02B block trading on EGX
  https://www.arabfinance.com/en/news/16131
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ABUK  (5 leads)
- Thu 24 Dec | اليوم السابع | 33 مليار إيرادات و6.65 مليار أرباح.. اعرف خطة أبوقير للأسمدة للسنة الجاية
  https://www.youm7.com/story/2026/12/24/33-مليار-إيرادات-و6-65-مليار-أرباح-اعرف-خطة-أبوقير/7666851
  > أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية، في إفصاح مرسل إلى البورصة المصرية، ملخص قرارات مجلس إدارتها الصادرة خلال اجتماعه المنعقد أمس الأربعاء، والذي شهد الموافقة بالإجماع على اعتماد الإطار العام لمشروع الموازنة التخطيطية للشركة عن العام المالي 2027، إلى جانب الموافقة على تعيين مراقب حسابات جديد لمراجعة القوائم المالية عن السنة المالية المنتهية في 31 ...
- Thu 24 Dec | مباشر | أبوقير للأسمدة تستهدف 6.65 مليار جنيه أرباحاً قبل الضريبة خلال 2027
  https://www.mubasher.info/news/21594697/أبوقير-للأسمدة-تستهدف-6-65-مليار-جنيه-أرباحا-قبل-الضريبة-خلال-2027
  > القاهرة ـ مباشر: وافق مجلس إدارة شركة أبوقير للأسمدة والصناعات الكيماوية، على اعتماد الإطار العام لمشروع الموازنة التخطيطية للشركة للعام المالي 2027. وأوضحت الشركة، في بيان لبورصة مصر اليوم الخميس، أنها تستهدف تحقيق إجمالي إيرادات قدره 33.24 مليار جنيه خلال العام المالي 2027، مقابل إجمالي مصروفات متوقعة بنحو 26.59 مليار جنيه؛
- Wed 23 Dec | AD HOC NEWS | Abu Qir Fertilizers stock: Abu Qir 2 restarts after overhaul
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/abu-qir-fertilizers-stock-abu-qir-2-restarts-after-overhaul/70696109
  > Abu Qir Fertilizers completed scheduled maintenance and equipment upgrades at its Abu Qir 2 plant, which returned to production on December 10, 2026, according to Egypt Oil & Gas. The company expects the work to support operating efficiency, production stability and higher output.
## HRHO  (8 leads)
- Wed 23 Dec | بوابة التكنولوجيا المالية | «هيرميس»: التكنولوجيا المالية ومراكز البيانات تقود موجة جديدة من نمو شركات الاتصالات في مصر خلال 2027
  https://www.fintechgate.net/260992
  > توسع في خدمات الحوسبة السحابية والجيل الخامس «هيرميس»: التكنولوجيا المالية ومراكز البيانات تقود موجة جديدة من نمو شركات الاتصالات في مصر خلال 2027
- Wed 23 Dec | بوابة التكنولوجيا المالية | «هيرميس»: 1.35 تريليون جنيه مبيعات عقارات مصر خلال 9 أشهر.. والساحل الشمالي يستحوذ على 43% من مبيعات كبار المطورين
  https://www.fintechgate.net/260991
  > 1.07 تريليون جنيه مبيعات أكبر 10 مطورين عقاريين.. و500 مليار جنيه مبيعات تراكمية لمشروع «ساوث ميد» «هيرميس»: 1.35 تريليون جنيه مبيعات عقارات مصر خلال 9 أشهر.. والساحل الشمالي يستحوذ على 43% من مبيعات كبار المطورين [Figures on the page: nine months; first half. Check which one each figure is.]
- Wed 23 Dec | بوابة التكنولوجيا المالية | «هيرميس» تتوقع انتعاش سوق السلع الاستهلاكية في مصر 2027 وصمود القطاع العقاري أمام التحديات
  https://www.fintechgate.net/260990
  > 1.07 تريليون جنيه مبيعات أكبر 10 مطورين عقاريين في مصر خلال 9 أشهر «هيرميس» تتوقع انتعاش سوق السلع الاستهلاكية في مصر 2027 وصمود القطاع العقاري أمام التحديات [Figures on the page: consolidated; nine months; first half. Check which one each figure is.]
## CLHO  (1 leads)
- Thu 24 Dec | TradingView | Cleopatra Hospital Company Market Cap – EGX:CLHO
  https://www.tradingview.com/symbols/EGX-CLHO/financials-market-cap/
  > Current and historical market cap As of Dec 24, 2026, Cleopatra Hospital Company market cap is 18.64 B EGP. It moves with the CLHO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Cleopatra Hospital Company valuation.
## JUFO  (8 leads)
- Wed 23 Dec | جريدة المال | زيادة جديدة في أسعار العصائر.. جهينة وبيتي ترفعان سعر عبوة 235 مل جنيهين
  https://almalnews.com/2155880/زيادة-جديدة-في-أسعار-العصائر-جهينة-وبيتي/
  > قال حازم المنوفي، عضو شعبة المواد الغذائية بالاتحاد العام للغرف التجارية، إن أسعار عبوات العصائر من علامتي «جهينة» و«بيتي» شهدت زيادة جديدة بنسبة 20%، اعتبارًا من اليوم الأربعاء، بواقع جنيهين للعبوة الواحدة سعة 235 مل.
- Wed 23 Dec | إقرأ نيوز | 20% زيادة بعبوات عصير جهينة وبيتي في السوق المحلية
  https://www.iqraa.news/article/498517/
  > 20% زيادة ضربت أسعار عبوات عصير جهينة وبيتي سعة 235 مل في السوق المحلية بعدما صعد سعر العبوة من 10 جنيهات إلى 12 جنيهًا. الزيادة الجديدة تعادل جنيهين للعبوة الواحدة بحسب ما رصده حازم المنوفي عضو شعبة المواد الغذائية بالغرفة التجارية.
- Wed 23 Dec | فيتو | 20 % زيادة في أسعار عبوات عصير جهينة وبيتي
  https://www.vetogate.com/5797417
  > 20 % زيادة في أسعار عبوات عصير جهينة وبيتي رغم تأكيدات رئيس مجلس الوزراء الدكتور مصطفى مدبولي، بشأن استقرار أسعار السلع في السوق المحلية بعد رفع سعر البنزين والسولار، إلا أن شركات الصناعات الغذائية كان لها رأي آخر، بإقرار زيادات في أسعار منتجاتها. زيادة أسعار عبوات عصير جهينة وبيتي
## ALCN  (3 leads)
- Wed 23 Dec | موقع بصراحة الإخباري | «صناع الخير» والإسكندرية لتداول الحاويات تسلمان مراكب صيد حديثة وتوزعان بطاطين على الأسر الأولى بالرعاية
  https://besraha.com/295421
  > «صناع الخير» والإسكندرية لتداول الحاويات تسلمان مراكب صيد حديثة وتوزعان بطاطين على الأسر الأولى بالرعاية
- Wed 23 Dec | اليوم السابع | صناع الخير وشركة الإسكندرية لتداول الحاويات تسلمان مراكب صيد وتوزعان عددا من البطاطين
  https://m.youm7.com/amp/2026/12/23/صناع-الخير-وشركة-الإسكندرية-لتداول-الحاويات-تسلمان-مراكب-صيد-وتوزعان/7665970
  > صناع الخير وشركة الإسكندرية لتداول الحاويات تسلمان مراكب صيد وتوزعان عددا من البطاطين
- Wed 23 Dec | AD HOC NEWS | Alexandria Container stock gets new port authority board representative
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/alexandria-container-stock-gets-new-port-authority-board-representative/70696133
  > Alexandria Container and Cargo Handling said on December 17, 2026, that its board had been informed of the appointment of Major General Hisham Safwat Mohamed El-Sayed as the Alexandria Port Authority's representative. He replaces Rear Admiral Ehab Mohamed Salah Mahmoud, according to the Egyptian Exchange disclosure.
## MFPC  (2 leads)
- Tue 22 Dec | TradingView | Misr Fertilizers Production Company MOPCO Market Cap – EGX:MFPC
  https://www.tradingview.com/symbols/EGX-MFPC/financials-market-cap/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 22 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (1 leads)
- Wed 23 Dec | فيتو | الزمالك يتمسك بحقه في الحصول على نصف سعة المدرجات أمام الشرقية للدخان
  https://www.vetogate.com/5797353
  > الزمالك يتمسك بحقه في الحصول على نصف سعة المدرجات أمام الشرقية للدخان أكد مصدر مسؤول بنادي الزمالك أن إدارة القلعة البيضاء أبلغت اتحاد الكرة بتمسكها بالحصة المخصصة لجماهير الفريق خلال مواجهة الشرقية للدخان، المقرر إقامتها يوم 31 ديسمبر الجاري، على ستاد هيئة قناة السويس، ضمن منافسات بطولة كأس مصر.
## EFIH  (3 leads)
- Tue 22 Dec | almotawwer.com | «إي فاينانس» وإسلام الجمل يحصدان جائزتين في تكنوتايم للتميز 2026
  https://almotawwer.com/communications-and-technology/338620/
  > في إنجاز جديد يعكس دورها في تطوير البنية التحتية للاقتصاد الرقمي المصري، حصدت مجموعة إي فاينانس للاستثمارات المالية والرقمية جائزة الريادة في تكامل المنظومات المالية والرقمية، ضمن فعاليات الدورة الثانية من جوائز تكنوتايم للتميز 2026، التي أقيمت بالقاهرة برعاية وزارة الاتصالات وتكنولوجيا المعلومات للعام الثاني على التوالي.
- Tue 22 Dec | belbalady | «إي فاينانس» تحصد جائزة الريادة في تكامل المنظومات المالية والرقمية بتكنوتايم 2026 | بالبلدي
  https://belbalady.net/7736205
  > حصدت مجموعة «إي فاينانس» للاستثمارات المالية والرقمية جائزة «الريادة في تكامل المنظومات المالية والرقمية»، ضمن فعاليات الدورة الثانية من مؤتمر وحفل جوائز «تكنوتايم للتميز 2026»، تقديرًا لدورها في تطوير وتكامل البنية التحتية للخدمات المالية والرقمية في مصر.
- Mon 21 Dec | belbalady | إسلام الجمل يتسلم جائزة الريادة في التكامل والمنظومات الرقمية لـ«إي فاينانس» من تكنو تايم | بالبلدي
  https://belbalady.net/7735502
  > تسلم إسلام الجمل، مدير التسويق بمجموعة إي فاينانس للاستثمارات المالية والرقمية، جائزة «الريادة في التكامل والمنظومات الرقمية»، التي حصدتها المجموعة ضمن جوائز «تكنو تايم للتميز 2026»، تقديرًا لدورها في تطوير منظومة الخدمات الرقمية وتعزيز التكامل بين الأنظمة.
## EMFD  (1 leads)
- Tue 22 Dec | TradingView | Emaar Misr for Development SAE Market Cap – EGX:EMFD
  https://www.tradingview.com/symbols/EGX-EMFD/financials-market-cap/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Thu 24 Dec | متن نيوز | بنك القاهرة يطرح شهادتين ثلاثيتين بعائد يومي أو شهري.. اعرف التفاصيل
  https://www.matnnews.com/320973
  > بنك القاهرة يطرح شهادتين ثلاثيتين بعائد يومي أو شهري..
- Wed 23 Dec | الحق والضلال | بنك القاهرة وتيلدا يطلقان خدمة تيلدا باي للدفع بالموبايل دون إنترنت
  https://www.christian-dogma.com/2309391
  > مدفوعات لاتلامسية دون استخدام البطاقة البنكية بنك القاهرة وتيلدا يطلقان خدمة تيلدا باي للدفع بالموبايل دون إنترنت
- Wed 23 Dec | بوابة المصرف | بنك القاهرة يعلن عن وظيفة جديدة .. تعرّف على الشروط وطريقة التقديم
  https://www.almasraf.news/بنك-القاهرة-يعلن-عن-وظيفة-جديدة-تعرّف/
  > أعلن بنك القاهرة عن توافر فرصة عمل جديدة بقطاع الموارد البشرية، بمسمى Talent Acquisition Partner (Fresh Graduate)، ضمن جهوده لاستقطاب الكفاءات وتعزيز قدراته البشرية بما يدعم خطط النمو والتطوير وتحقيق أهدافه الاستراتيجية.
## EGAL  (2 leads)
- Wed 23 Dec | TradingView | Egypt Aluminum Market Cap – EGX:EGAL
  https://www.tradingview.com/symbols/EGX-EGAL/financials-market-cap/
  > Current and historical market cap As of Dec 24, 2026, Egypt Aluminum market cap is 114.76 B EGP. It moves with the EGAL stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Egypt Aluminum valuation.
- Tue 22 Dec | Aluminium International Today | Egyptalum achieves 104% YoY profit increase
  https://aluminiumtoday.com/news/egyptalum-achieves-104-yoy-profit-increase
  > Egypt Aluminium Company (Egyptalum) reported a net profit of EGP 4.9 billion (USD 91 million) for the three months ended 30 September 2026. This growth was driven by higher financial investment income, foreign exchange gains, a stronger US dollar against the Egyptian pound, and higher average LME prices.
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
  > Current and historical market cap As of Dec 24, 2026, Sidi Kerir Petrochemicals market cap is 16.35 B EGP. It moves with the SKPC stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Sidi Kerir Petrochemicals valuation.
## EFID  (8 leads)
- Wed 23 Dec | Daily News Egypt | Edita, Future Foods sign toll manufacturing deal for rusks
  https://dailynewsegypt.com/2026/12/23/edita-future-foods-sign-toll-manufacturing-deal-for-rusks/
  > Edita Food Industries has signed a toll manufacturing agreement with Future Foods for Food Industries to produce salty snacks under its rusks segment, the company said on Tuesday. Future Foods is an Egyptian manufacturer of pretzels and baked salty snacks.
- Wed 23 Dec | القاهرة 24 | إيديتا للصناعات الغذائية توقع اتفاقية تصنيع لدى الغير مع فيوتشر فودز للصناعات الغذائية
  https://www.cairo24.com/2552673
  > إيديتا للصناعات الغذائية توقع اتفاقية تصنيع لدى الغير مع فيوتشر فودز للصناعات الغذائية أعلنت شركة إيديتا للصناعات الغذائية (EFID.CA)، وفقًا لإفصاح مرسل إلى البورصة المصرية، عن إبرام اتفاقية تصنيع لدى الغير مع شركة «فيوتشر فودز للصناعات الغذائية»، لإنتاج المقرمشات المالحة ضمن قطاع المقرمشات التابع لها.
- Wed 23 Dec | almotawwer.com | إيديتا تتوسع في سوق المقرمشات المالحة بشراكة تصنيع جديدة مع «فيوتشر فودز»
  https://almotawwer.com/companies-and-investments/338697/
  > تتجه شركات الصناعات الغذائية في مصر إلى تبني نماذج تشغيل أكثر مرونة لزيادة الطاقة الإنتاجية ومواكبة تغيرات الطلب الاستهلاكي، دون تحمل أعباء استثمارية ضخمة لإنشاء خطوط إنتاج جديدة، وهو ما يدفع نحو التوسع في اتفاقيات التصنيع لدى الغير والشراكات التشغيلية.
## AAPL  (8 leads)
- Thu 24 Dec | Yahoo Finance | AAPL Stock Heads For 4th Year Of Gains: Yorkville Ives Calls Apple A ‘Toll Collector’ On The ‘AI Highway’, Sees 17% Upside
  https://finance.yahoo.com/markets/stocks/articles/aapl-stock-heads-4th-gains-052247422.html
  > - Apple's 2.5 billion active devices and high-margin Services business offer AI opportunity, said Yorkville Ives. - The firm added that demand for the iPhone 18 Pro and foldable Duo is driving hardware growth. - Yorkville Ives reaffirmed its 'Outperform' rating for Apple with a $400 price target.
- Thu 24 Dec | The Information | What Apple’s Stock Ascendancy Signals for AI Devices
  https://www.theinformation.com/newsletters/the-briefing/apples-stock-ascendancy-signals-ai-devices
  (page: did not load (403))
- Wed 23 Dec | Investor's Business Daily | Apple Eyes AI Advancements, Smart Glasses In 2027
  https://www.investors.com/news/technology/apple-stock-2027-preview-ai-advancements-siri-smart-glasses/
  > With Apple's iPhone and services businesses seeing slower growth, investors are wondering what the consumer electronics giant can do to keep the momentum going for Apple (AAPL) stock. That could mean new hardware, such as smart glasses, and artificial intelligence services, analysts say. Copyright ©2026 Investor's Business Daily, LLC.
## MSFT  (8 leads)
- Thu 24 Dec | The Motley Fool | Microsoft CEO Satya Nadella Just Issued a Bleak Warning on the State of Cybersecurity in the World of Artificial Intelligence. He's Now Calling on the Frontier Models to Do More.
  https://www.fool.com/investing/2026/12/24/microsoft-ceo-satya-nadella-just-issued-a-bleak-warning-on-the-state-of-cybersecurity-in-the-world-of-artificial-intelligence-he-s-now-calling-on-the-frontier-models-to-do-more/
  > By Bram Berkowitz – - Satya Nadella raised the question of whether artificial intelligence is doing more harm than good. - Microsoft has had to patch 4.5 times as many cyber vulnerabilities as it did in 2025.
- Thu 24 Dec | Kalkine Media | S&P 500 Stock in Focus: Microsoft (NASDAQ:MSFT) Moves Into the Conversation
  https://kalkinemedia.com/us/stocks/technology/sp-500-stock-in-focus-microsoft-nasdaqmsft-moves-into-the-conversation
  > - Microsoft (MSFT) is discussed in technology stocks through Azure cloud services, Copilot products and productivity software. - The main source on Microsoft is held in the company's releases, results and filings, which audiences can read directly. - Index names for Microsoft serve as reference points, not as proof of outcomes.
- Thu 24 Dec | Coinpaper | How Much Stock Did Nvidia, Apple and Microsoft Buy Back in 2026?
  https://coinpaper.com/41196/how-much-stock-did-nvidia-apple-and-microsoft-buy-back-in-2026
  > - Apple, Nvidia and Microsoft spent $142.9 billion on FY2026 stock buybacks - Apple led the three companies with $85.8 billion in share repurchases - Nvidia subsequently authorized another $230 billion in potential buybacks
## NVDA  (8 leads)
- Thu 24 Dec | The Motley Fool | Could Nvidia Stock Really Fall to $62 a Share?
  https://www.fool.com/investing/2026/12/24/could-nvidia-stock-really-fall-to-62-a-share/
  > By Steven Porrello – - In its fiscal 2023, Nvidia's earnings per share fell nearly 55% even as its revenue held steady. - Demand for Nvidia's chips could fall even as more people and businesses use artificial intelligence. - Nvidia is considerably more profitable today than it was going into its last major earnings slump.
- Thu 24 Dec | Yahoo Finance | Nvidia Became the AI Boom's Banker. That Role Looks Riskier Now
  https://finance.yahoo.com/technology/ai/articles/nvidia-became-ai-booms-banker-064244593.html
  > Some of the companies buying Nvidia's chips lean on its good name to fund their projects. This week's Nvidia downgrade has put a dent in that name. Nvidia shareholders are exposed too, because orders from those customers help drive its growth. How Nvidia Became AI's Banker
- Thu 24 Dec | Benzinga | Gene Munster Names Nvidia His Top Stock Pick For 2027, Sees Revenue Growth Above 75% While Admitting It I
  https://www.benzinga.com/markets/tech/26/12/64425673/gene-munster-names-nvidia-his-top-stock-pick-for-2027-sees-revenue-growth-above-75-while-admitting-it-is-getting-some-heat
  (page: did not load (403))
- Thu 24 Dec | Yahoo Finance | Nvidia Could Be The Mag 9's Best-Performing Stock In H1 2027 — Gene Munster Sees Revenue Growth Beating 75%
  https://finance.yahoo.com/markets/stocks/articles/nvidia-could-mag-9s-best-041433005.html
  > Nvidia Could Be The Mag 9's Best-Performing Stock In H1 2027 — Gene Munster Sees Revenue Growth Beating 75% - Munster forecasts Nvidia's 2027 revenue growth exceeding 75%, beating market estimates. - Munster sees SpaceX as a growing Nvidia customer, pointing to $250 billion in chip orders for 2027.
- Thu 24 Dec | Investor's Business Daily | Dow Jones Futures Rise: Stocks Rally On China Trade Truce; Anthropic, SpaceX, Nvidia Lead
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-us-china-trade-truce-anthropic-spacex-nvidia/
- Thu 24 Dec | Gotrade | Nvidia Stock (NVDA) Rises 4.4% on Reports of SpaceX Order (Dec 23)
  https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-24-2026/
- Thu 24 Dec | The Motley Fool | Here's Where Nvidia Will Be by 2030
  https://www.fool.com/investing/2026/12/23/heres-where-nvidia-will-be-by-2030/
- Thu 24 Dec | Yahoo Finance | Trump’s Deal With Xi Jinping Send Nvidia Stock Surging 4%? Jim Cramer Floats Another Theory Involving OpenAI
  https://finance.yahoo.com/markets/stocks/articles/trump-deal-xi-jinping-send-021208250.html
## AMZN  (8 leads)
- Thu 24 Dec | Nasdaq | The Zacks Analyst Blog Highlights Amazon, Texas, CrowdStrike, High Roller and Natural Alternatives
  https://www.nasdaq.com/articles/zacks-analyst-blog-highlights-amazon-texas-crowdstrike-high-roller-and-natural
  (page: did not load (TimeoutError))
- Thu 24 Dec | CryptoRank | Amazon Stock Forecast: Could Nuclear Energy Help AMZN Reach $350 in 2027?
  https://cryptorank.io/news/feed/d7aef-amazon-stock-forecast-could-nuclear-energy-help-amzn-reach-350-in-2027
  (page: did not load (403))
- Thu 24 Dec | Yahoo Finance | Mark Cuban Compared a Stock With No Dividend to a Baseball Card, Then Called Amazon His Biggest Holding. A 66-Year-Old Living on $1 Million of It Has Sold Shares Every Quarter Since 2022 to Get Paid
  https://finance.yahoo.com/markets/stocks/articles/mark-cuban-compared-stock-no-024700226.html
  > - Mark Cuban wrote in April 2004 that a stock with no dividend is little different from a baseball card, and three months later called dividends "the investors' best friend." In September 2019 he said he had close to a billion dollars in Amazon, his biggest holding. - Amazon has never paid a cash dividend.
## GOOGL  (8 leads)
- Thu 24 Dec | Pluang | Alphabet's operating P/E suggests the stock is ...
  https://pluang.com/en/news-feed/valuasi-saham-alphabet-tidak-semurah-kelihatannya
  (page: did not load (403))
- Thu 24 Dec | The Globe and Mail | 1 Number Tells Me Alphabet's Stock Has Never Been This Cheap Before. But There's a Catch.
  https://www.theglobeandmail.com/investing/markets/stocks/ANT/pressreleases/9423061/1-number-tells-me-alphabets-stock-has-never-been-this-cheap-before-but-theres-a-catch/
  > - Alphabet's earnings-per-share metric is skewed due to one-time events. - The stock is only slightly below its average when a different valuation measure is used. Alphabet(NASDAQ:GOOG)(NASDAQ:GOOGL) has not been immune to the artificial intelligence (AI) sell-off that has rocked the stock market.
- Thu 24 Dec | Yahoo Finance | Prediction: These Will Be Amazon's and Alphabet's Stock Prices by Year-End 2027 (Hint: Only 1 Is a Buy)
  https://finance.yahoo.com/markets/stocks/articles/prediction-amazons-alphabets-stock-prices-012002851.html
  > Amazon (NASDAQ:AMZN) and Alphabet (NASDAQ:GOOGL)(NASDAQ:GOOG) are two tech giants that still have plenty to gain from the artificial intelligence (AI) revolution, but one is in a stronger position to deliver better investor returns. Image source: Getty Images.
## META  (8 leads)
- Thu 24 Dec | Yahoo Finance | 'People Spy on One Another': Meta Faces Potential Ban on Smart Glasses in the Netherlands
  https://finance.yahoo.com/technology/ai/articles/people-spy-one-another-meta-062447325.html
  > (NASDAQ:META) faces a potential sales ban on its Ray-Ban and Oakley smart glasses in the Netherlands as digital rights groups warn the devices could enable covert filming of women, children and unsuspecting bystanders. Dutch Court Weighs Meta Smart Glasses Sales Ban
- Thu 24 Dec | Kalkine Media | S&P 500 Stock in Focus: Meta Platforms (NASDAQ:META) Sees Its Muse Video Model Top Arena's Leaderboard
  https://kalkinemedia.com/us/stocks/bluechip/sp-500-stock-in-focus-meta-platforms-nasdaqmeta-sees-its-muse-video-model-top-arenas-leaderboard
  > - Meta's latest Muse video model took the top spot on Arena's text-to-video leaderboard, ahead of a model from Google. - Meta launched its Muse AI agent in India, where WhatsApp has a very large user base. NASDAQ:META ( 732.04 USD ) Communication Services Meta Platforms Inc.
- Thu 24 Dec | Benzinga | Meta, Google and SpaceX Must Not Silence Whistleblowers, Says Richard Blumenthal
  https://www.benzinga.com/markets/tech/26/12/64425179/richard-blumenthal-whistleblower-meta
  (page: did not load (403))
## TSLA  (8 leads)
- Thu 24 Dec | Nasdaq | Tesla Cybercab Reaches Its Buyer
  https://www.nasdaq.com/articles/tesla-cybercab-reaches-its-buyer
  (page: did not load (TimeoutError))
- Thu 24 Dec | CryptoRank | What Happened to Every Major Tesla Stock Prediction for 2026?
  https://cryptorank.io/news/feed/37e16-what-happened-to-every-major-tesla-stock-prediction-for-2026
  (page: did not load (403))
- Thu 24 Dec | Gotrade | Tesla Stock (TSLA) Rises 0.5% to $394.02 (Dec 23)
  https://www.heygotrade.com/en/news/tesla-tsla-stock-news-december-24-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Tesla (TSLA) closed at $394.02 on December 23, 2026, up 0.47%, on volume 38.38% below average. - The reports cited name no company-specific cause; the gain came during a tech-led market rally, according to Bloomberg, and trailed QQQ by 0.74 percentage points.
## JPM  (8 leads)
- Thu 24 Dec | Urbanize Atlanta | JPMorgan Chase Bank
  https://atlanta.urbanize.city/tags/jpmorgan-chase-bank
  (page: only 24 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 24 Dec | Investing.com India | Form 4 JPMorgan Chase and Co For: 23 December By Investing.com
  https://in.investing.com/news/stock-market-news/form-4-jpmorgan-chase-and-co-for-23-december-93CH-5772450
  (page: did not load (403))
- Thu 24 Dec | Investing.com Canada | Form 4 Aberdeen Municipal Income Closed End Fund: JPMorgan Chase Bank, N.A. (10% Owner) For: 23 December
  https://ca.investing.com/news/stock-market-news/form-4-aberdeen-municipal-income-closed-end-fund-jpmorgan-chase-bank-na-10-owner-for-23-december-93CH-5028699
  (page: did not load (403))
## XOM  (8 leads)
- Thu 24 Dec | Blueprint Newspapers | ExxonMobil honours Sahara group for 30 years of energy, infrastructure development
  https://blueprint.ng/exxonmobil-honours-sahara-group-for-30-years-of-energy-infrastructure-development/
  > ExxonMobil affiliates in Nigeria have commended Sahara Group for its contributions to energy access, infrastructure development and community empowerment over the past three decades, describing the company’s growth as evidence of the capacity of African enterprises to compete and thrive on the global stage.
- Thu 24 Dec | Simply Wall St | What ExxonMobil (XOM) Doubters Got Wrong
  https://simplywall.st/stocks/us/energy/nyse-xom/exxonmobil-holdings/news/what-exxonmobil-xom-doubters-got-wrong
  > If you only glanced at ExxonMobil headlines in late 2025, the loudest debate was whether it was a cash machine or a value trap in an energy transition. Investors who held ExxonMobil over the past year are up 37.1%, including dividends.
- Thu 24 Dec | The Guardian Nigeria News | ExxonMobil lauds Sahara Group’s contribution to energy development
  https://guardian.ng/news/exxonmobil-lauds-sahara-groups-contribution-to-energy-development/
  (same wording as the Blueprint Newspapers story above: one source, not two)
## AVGO  (8 leads)
- Thu 24 Dec | www.marketscreener.com | Broadcom Insider Sold Shares Worth $3,635,667, According to a Recent SEC Filing
  https://www.marketscreener.com/news/broadcom-insider-sold-shares-worth-3-635-667-according-to-a-recent-sec-filing-ce7959dbd98cf324
  (page: did not load (403))
- Thu 24 Dec | TradingView | Key facts: Broadcom lifts AI forecast to $125B; UVA sues; Erste upgrades, targets cut
  https://www.tradingview.com/news/tradingview:0ed98f98dc7ff:0-key-facts-broadcom-lifts-ai-forecast-to-125b-uva-sues-erste-upgrades-targets-cut/
  > Key facts: Broadcom lifts AI forecast to $125B; UVA sues; Erste upgrades, targets cut Less than 1 min read - Reported quarterly revenue of $35.44B, including AI semiconductor revenue of $22.3B, up 245% year over year; raised its fiscal 2027 AI revenue forecast to $125B from $115B.
- Thu 24 Dec | Stocktwits | Michael Burry Goes Long AVGO After Quick NVDA Exit: Says Broadcom Is ‘A Natural Winner’ As Nvidia Reign Fades
  https://stocktwits.com/news-articles/markets/equity/big-short-investor-michael-burry-goes-long-avgo-after-quick-nvda-exit-says-broadcom-is-a-natural-winner-as-nvidia-reign-fades/cNdK6QjRa7c
  > ‘The Big Short’ investor Michael Burry on Wednesday initiated a new long position in Broadcom (AVGO), merely days after exiting his position in rival chipmaker Nvidia (NVDA).
- Thu 24 Dec | Investing.com Nigeria | Broadcom legal chief sells $5.05 million in common stock By Investing.com
  https://ng.investing.com/news/stock-market-news/broadcom-legal-chief-sells-505-million-in-common-stock-93CH-2875793
  (page: did not load (403))
- Thu 24 Dec | BigGo Finance | Burry Buys Broadcom in Bulk Two Days After Exiting Nvidia Stake, Calls It 'Winner of AI Localization'
  https://finance.biggo.com/news/06053eec-9a06-4b02-a036-cf32864ac03d
- Thu 24 Dec | news.sbs.co.kr | 'Big Short' Investor Michael Burry Dumps Nvidia, Buys Broadcom
  https://news.sbs.co.kr/amp/news.amp?news_id=N1008908672
- Thu 24 Dec | Yahoo Finance | Micron, Broadcom, CrowdStrike Insiders Cash Out Millions As AI Stocks Regain Momentum
  https://finance.yahoo.com/markets/stocks/articles/micron-broadcom-crowdstrike-insiders-cash-042909168.html
- Thu 24 Dec | FXLeaders | Broadcom Extends Recovery as Analyst Upgrades and AI Deals Help AVGO Stock
  https://www.fxleaders.com/news/2026/12/23/broadcom-extends-recovery-as-analyst-upgrades-and-ai-deals-help-avgo-stock/
## BRK.B  (8 leads)
- Thu 24 Dec | FinanceBuzz | Warren Buffett Says People Over 60 Should Never Do These 6 Things With Money
  https://financebuzz.com/news/warren-buffett-money-mistakes-over-60
  > Warren Buffett, who led Berkshire Hathaway as CEO for decades and recently stepped down at 95, has several pieces of money advice for people over 60. His advice isn't earth-shattering. Here is some of Buffett's advice that's applicable to everyone, regardless of account type, socioeconomic status, or portfolio size.
- Thu 24 Dec | New Hampshire Union Leader | Jeff Woodburn: A lesson Warren Buffett learned in NH
  https://www.unionleader.com/opinion/op-eds/jeff-woodburn-warren-buffetts-biggest-mistake-and-most-enduring-lessons-were-learned-in-nh-a51a0512
  (page: did not load (403))
- Thu 24 Dec | TradingView | Berkshire Hathaway Inc. Class A Market Cap – BX:BRH
  https://www.tradingview.com/symbols/BX-BRH/financials-market-cap/
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## WMT  (8 leads)
- Thu 24 Dec | MarketBeat | Walmart (NASDAQ:WMT) Shares Unloaded by Rep. Kevin Hern
  https://www.marketbeat.com/instant-alerts/congress-walmart-nasdaq-wmt-shares-unloaded-by-rep-kevin-hern-2026-12-24/
  > Walmart (NASDAQ:WMT) Shares Unloaded by Rep. Kevin Hern disclosed selling $15,001–$50,000 of Walmart shares from his traditional IRA on December 17, alongside sales of several other stocks.
- Thu 24 Dec | GuruFocus | Is Walmart (WMT) Overvalued After 0.3% Rally?
  https://www.gurufocus.com/news/9269907/is-walmart-wmt-overvalued-after-03-rally
  (page: did not load (403))
- Wed 23 Dec | Startup Fortune | Walmart deal drives beyond meat share surge
  https://startupfortune.com/tag/walmart-deal-drives-beyond-meat-share-surge/
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## V  (8 leads)
- Thu 24 Dec | MarketBeat | Visa (NYSE:V) Stock Sale Reported by Rep. Kevin Hern
  https://www.marketbeat.com/instant-alerts/congress-visa-nyse-v-stock-sale-reported-by-rep-kevin-hern-2026-12-24/
  > Visa (NYSE:V) Stock Sale Reported by Rep. Kevin Hern disclosed selling $15,001–$50,000 of Visa shares from his traditional IRA on December 17; he also reported selling shares in several other companies that day.
- Thu 24 Dec | The Globe and Mail | Can Stronger Online Spending Support Visa's Growth in 2027?
  https://www.theglobeandmail.com/investing/markets/stocks/AXP/pressreleases/9414930/can-stronger-online-spending-support-visas-growth-in-2027/
  > Can Stronger Online Spending Support Visa's Growth in 2027? Visa Inc.V enters 2027 with encouraging signs of consumer resilience, as holiday retail spending in the United States accelerated this season. According to Visa Consulting & Analytics’ annual Retail Spend Monitor, U.S.
- Thu 24 Dec | GuruFocus | Is Visa (V) Overvalued After 0.5% Rally?
  https://www.gurufocus.com/news/9269910/is-visa-v-overvalued-after-05-rally
  (page: did not load (403))
## ORCL  (8 leads)
- Thu 24 Dec | MarketBeat | Oracle Corporation (NYSE:ORCL) Stock Now Rated "Moderate Buy" by Sell-Side Analysts
  https://www.marketbeat.com/instant-alerts/consensus-oracle-corporation-nyse-orcl-stock-now-rated-moderate-buy-by-sell-side-analysts-2026-12-24/
  > Oracle Corporation (NYSE:ORCL) Stock Now Rated "Moderate Buy" by Sell-Side Analysts - Analysts rate Oracle a “Moderate Buy”: Of 45 covering firms, 39 recommend buy or strong buy, and the average 12-month price target is $222.02.
- Thu 24 Dec | Simply Wall St | Oracle (ORCL) Must Refund $13.3 Billion In China Linked AI Contracts
  https://simplywall.st/stocks/us/software/nyse-orcl/oracle/news/oracle-orcl-must-refund-133-billion-in-china-linked-ai-contr
  > Broader changes in AI hardware and cloud policy are reshaping who supplies the infrastructure that trains and runs large models, so it is worth looking at peers exposed to the same theme through 53 AI infrastructure stocks.
- Thu 24 Dec | Yahoo Finance | Oracle (ORCL) Stock Fair Value Moves Lower As Analysts Debate AI Cloud Risks
  https://finance.yahoo.com/markets/stocks/articles/oracle-orcl-stock-fair-value-042057447.html
  > Oracle is in focus after its Fair Value Estimate moved from US$233.06 to US$204.25, pointing to a reduced implied upside range in current analyst models.
## COST  (8 leads)
- Thu 24 Dec | MarketBeat | Rep. Kevin Hern Sells Shares of Costco Wholesale Corporation (NASDAQ:COST)
  https://www.marketbeat.com/instant-alerts/congress-rep-kevin-hern-sells-shares-of-costco-wholesale-corporation-nasdaq-cost-2026-12-24/
  > Kevin Hern Sells Shares of Costco Wholesale Corporation (NASDAQ:COST) Kevin Hern disclosed selling $1,001–$15,000 of Costco shares on December 17 from the Hern Family Foundation account; the filing also listed sales in several other companies.
- Thu 24 Dec | Yahoo Finance | Costco's Membership Fee Growth Just Slowed Sharply. Should Investors Worry?
  https://finance.yahoo.com/markets/stocks/articles/costcos-membership-fee-growth-just-055002493.html
  > Retail giant Costco Wholesale (NASDAQ:COST) recently reported its first-quarter results for fiscal 2027, and there was much to like about the announcement. There was, however, something that may concern investors: a slowing in the company's membership fee growth.
- Thu 24 Dec | Pluang | Costco's fiscal 2027 first-quarter revenue rose 12.6%, while membership fee growth slowed to 6.25%.
  https://pluang.com/en/news-feed/pertumbuhan-iuran-keanggotaan-costco-melambat-kuartal-pertama-2027
  (page: did not load (403))
## NFLX  (8 leads)
- Thu 24 Dec | Simply Wall St | Netflix (NFLX) Stock Could Trade Below Fair Value As 32% Gain Holds
  https://simplywall.st/stocks/us/media/nasdaq-nflx/netflix/news/netflix-nflx-stock-could-trade-below-fair-value-as-32-gain-h
  > Netflix shares have had a mixed few years, with a strong 3 year gain sitting alongside a sharp fall this year, which puts fresh focus on whether the current price lines up with the cash the business can generate.
- Thu 24 Dec | Yahoo Finance | 4 Reasons Netflix Could Be a Big Winner in 2027
  https://finance.yahoo.com/markets/stocks/articles/4-reasons-netflix-could-big-064902742.html
  > With a week left in 2026, Netflix (NASDAQ:NFLX) is set to go down as one of the biggest losers this year, down 31% year-to-date. The company has struggled with slowing engagement, a lack of a big hit, and market share losses to YouTube, among other concerns.
- Thu 24 Dec | Foreign Policy Journal | Valuation, Not Earnings, Will Decide Where Netflix (NASDAQ: NFLX) Stock Lands By End Of 2027
  https://www.foreignpolicyjournal.com/2026/12/23/valuation-not-earnings-will-decide-where-netflix-nasdaq-nflx-stock-lands-by-end-of-2027/
  > The single biggest variable in any price target for Netflix (NASDAQ: NFLX) right now has nothing to do with subscriber counts or revenue growth – it is the multiple investors are willing to pay. Apply 15 times projected 2027 earnings and the stock lands at roughly $54, well below its current price of around $63.
- Wed 23 Dec | MarketBeat | Netflix (NASDAQ:NFLX) Shares Climb 2.5% - Still a Buy?
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-shares-climb-25-still-a-buy-2026-12-23/
  > Netflix (NASDAQ:NFLX) Shares Climb 2.5% - Still a Buy? - Netflix shares rose 2.5% to $64.75, while trading volume was 24% below its average. - Analysts rate the stock a consensus “Moderate Buy,” with an average price target of $87.60, although some recently downgraded their ratings or lowered targets.
- Wed 23 Dec | GuruFocus | Netflix Stock Gets a Fresh Revenue Play Beyond Streaming
  https://www.gurufocus.com/news/9269145/netflix-stock-gets-a-fresh-revenue-play-beyond-streaming?utm_source=yahoo_finance&utm_medium=syndication&utm_campaign=headlines&r=caf6fe0e0db70d936033da5461e60141
- Wed 23 Dec | TipRanks | Netflix Wants to Turn Its Biggest Film Ever into a High-Margin Merchandise Business
  https://www.tipranks.com/news/netflix-wants-to-turn-its-biggest-film-ever-into-a-high-margin-merchandise-business
- Wed 23 Dec | GuruFocus | Netflix Eyes Bigger Share of $99 Billion Merchandise Market
  https://www.gurufocus.com/news/9269174/netflix-eyes-bigger-share-of-99-billion-merchandise-market?utm_source=yahoo_finance&utm_medium=syndication&utm_campaign=headlines&r=caf6fe0e0db70d936033da5461e60141
- Wed 23 Dec | Pluang | Netflix could reach $90 per share in 2027 if ad...
  https://pluang.com/en/news-feed/prediksi-saham-netflix-berpotensi-menguat-pada-2027
## INTC  (8 leads)
- Thu 24 Dec | MarketBeat | Intel (NASDAQ:INTC) Stock Unloaded by Rep. Kevin Hern
  https://www.marketbeat.com/instant-alerts/congress-intel-nasdaq-intc-stock-unloaded-by-rep-kevin-hern-2026-12-24/
  > Intel (NASDAQ:INTC) Stock Unloaded by Rep. Kevin Hern disclosed selling $15,001–$50,000 of Intel shares on November 27 from the Hern Family Foundation account; the sale was reported in a December 22 filing.
- Thu 24 Dec | TIKR.com | SoftBank Has 64% of Its 13F Stock Portfolio in Intel. Intel Stock Has Dropped 53% Since Sept. 30
  https://www.tikr.com/blog/softbank-has-64-of-its-13f-stock-portfolio-in-intel-intel-stock-has-dropped-51-since-sept-30
  > - SoftBank’s 13F for the quarter ended Sept. 30 shows 86.96 million Intel shares worth $10.45 billion, which is 64% of the US stocks it reported. - Intel stock has dropped 53% since then, after Intel guided to a weaker fourth quarter, AI chip stocks sold off and analysts cut their targets. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Thu 24 Dec | Kalkine Media | S&P 500 Stock in Focus: Intel (NASDAQ:INTC) Keeps Its Story in View
  https://kalkinemedia.com/us/stocks/technology/sp-500-stock-in-focus-intel-nasdaqintc-keeps-its-story-in-view
  > - Intel (INTC) is examined through personal computer processors, foundry services and GPU programs within technology stocks coverage. - For Intel, the primary source is the company's own releases, results and filings, checked in full. - Any index mentioned for Intel is a marker and does not show outcomes.
## LLY  (8 leads)
- Thu 24 Dec | 매일경제 | Dime Bio Teams Up With Eli Lilly to Develop Alzheimer's Drug Candidate 'DM3159'... Moves Toward U.S. IND
  https://www.mk.co.kr/en/it/12242328
  > Dime Bio is working with Eli Lilly to advance its Alzheimer’s disease candidate DM3159 toward clinical trials in the United States. Dime Bio said on its official LinkedIn page on the 23rd that it had signed a development collaboration agreement for DM3159 with Lilly Catalyze R&D Solutions, an R&D support organization under Eli Lilly.
- Thu 24 Dec | 뉴스웍스 | Dong-A ST participates in Lilly's AI drug development platform 'TuneLab'
  https://www.newsworks.co.kr/en/articleView.html?idxno=908055
  > [Newsworks = Reporter Park Si-eun] On the 24th, Dong-A ST announced that it will participate in Eli Lilly's AI-based drug development collaboration platform, 'Lilly TuneLab.' TuneLab is an AI and machine learning (ML)-based drug development platform introduced by Eli Lilly in September last year.
- Thu 24 Dec | Seoul Economic Daily | Dong-A ST Joins Eli Lilly's AI Drug Discovery Platform TuneLab
  https://en.sedaily.com/market/2026/12/24/dong-a-st-joins-eli-lillys-ai-drug-discovery-platform
  > Dong-A ST (170900.KS) is joining global drugmaker Eli Lilly's artificial intelligence-based drug development platform to strengthen its research and development capabilities. Dong-A ST said on Dec. 24 that it is participating in TuneLab, an AI and machine learning-based drug development collaboration platform developed by Eli Lilly.
Read 91 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
