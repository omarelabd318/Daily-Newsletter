# Desk brief, Friday, December 18, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-17 (20.38); Treasury yields to 2026-12-17 (10-year 4.99%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 134s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-03 TMGH results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 44.3
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.3%, median P/E 9.0; cheapest AMOC +106%, MASR +92%, ORWE +77%; dearest MOIN -62%, BTFH -64%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). 2026-11-26-dollar-below-56-50: on track -> right  (Judged on its date: USD/EGP at 54.16 from 54.76 (-1.1%).)
- **results**: ok in 78s (GitHub Actions). 
- **news**: ok in 191s (GitHub Actions). 
- **leads**: ok in 287s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 15 needed a retry.

## Since the last desk (2026-12-13, closes as of 2026-12-11)
- EGX sessions to cover: 2026-12-13, 2026-12-14, 2026-12-15, 2026-12-16, 2026-12-17. Flows still missing for: 2026-12-13, 2026-12-14, 2026-12-15, 2026-12-16, 2026-12-17 (add each to desk/flows.json, with its links).
- News leads reach back 6 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,029.40 (+2.09%); EGX70 EWI 15,981.20 (-1.12%); USD/EGP 54.16 (-0.12%); Gold 21K 5,835.00 (+0.26%); Brent 89.66 (+4.04%); S&P 500 7,196.60 (+3.19%); Nasdaq 24,420.18 (+4.14%); Bitcoin 44,397.00 (-1.86%)
- Since the last desk's closes (2026-12-11): EGX30 -1.37%; EGX70 EWI -6.34%; USD/EGP -0.31%; Gold 21K -2.51%; Brent -0.58%; S&P 500 +2.13%; Nasdaq +4.65%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): NVDA +11.8%, INTC +9.2%, AVGO +7.9%, ORCL +6.8%, GOOGL +5.2%, FWRY +4.9%, MSFT +4.0%, ETEL +4.0%, META +3.8%, AMZN +3.7%, TSLA +3.4%, EFID +3.3%, TMGH +3.1%, COMI +3.1%, JPM +3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - AMOC: No clear trend: 18.0% below its 50-day average and 5.7% above the 200-day; RSI 25, washed out: below 30.
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30.
    - EGAL: Turning down: below both its 50-day average (11.6% under) and its 200-day (11.1% under), though the 50-day is still above the 200-day; RSI 25, washed out: below 30.
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30; the 50-day average crossed below the 200-day 9 sessions ago; momentum turned down 2 sessions ago (MACD crossed its signal line).
    - NVDA: In a downtrend: below its 50-day average, which is below the 200-day; RSI 44, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX RUBX (Rubex International for Plastic & Acrylic Manufacturing) +60.7%; EGX EASB (Egyptian Arabian Company for Securities Brokerage EAC) +19.4%; EGX TWSA (Tawasoa Factoring) +9.7%; EGX RREI (Arab Real Estate Investment) -6.5%; EGX LCSW (Lecico Egypt) -5.7%; EGX MPRC (Egyptian Media Production City) +19.3% on 2026-12-13 (missed: set egx/missed/t=MPRC/why, source, url); EGX VERT (Vertika for Industry & Trade) +8.5% on 2026-12-13 (missed: set egx/missed/t=VERT/why, source, url); EGX CCAP (QALA For Financial Investments) +8.5% on 2026-12-13 (missed: set egx/missed/t=CCAP/why, source, url); EGX CCRS (Gulf Canadian Real Estate Investment) +6.7% on 2026-12-13 (missed: set egx/missed/t=CCRS/why, source, url); EGX LCSW (Lecico Egypt) -7.6% on 2026-12-13 (missed: set egx/missed/t=LCSW/why, source, url); EGX SCFM (South Cairo & Giza Mills & Bakeries) -5.3% on 2026-12-13 (missed: set egx/missed/t=SCFM/why, source, url); EGX CPCI (Kahira Pharmaceuticals & Chemical Industries) -5.1% on 2026-12-13 (missed: set egx/missed/t=CPCI/why, source, url); EGX GTWL (Golden Textiles & Clothes Wool) -5.1% on 2026-12-13 (missed: set egx/missed/t=GTWL/why, source, url); EGX INFI (Ismailia National Food Industries) -5.0% on 2026-12-13 (missed: set egx/missed/t=INFI/why, source, url); EGX VERT (Vertika for Industry & Trade) +5.4% on 2026-12-14 (missed: set egx/missed/t=VERT/why, source, url); EGX MLIC (Misr Life Insurance) -8.6% on 2026-12-14 (missed: set egx/missed/t=MLIC/why, source, url); EGX OFH (O B Financial Holding) -7.8% on 2026-12-14 (missed: set egx/missed/t=OFH/why, source, url); EGX MBEG (MB for Engineering & Contracting) -7.6% on 2026-12-14 (missed: set egx/missed/t=MBEG/why, source, url); EGX MPCI (Memphis Pharmaceutical & Chemical Industries) -7.2% on 2026-12-14 (missed: set egx/missed/t=MPCI/why, source, url); EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) -7.2% on 2026-12-14 (missed: set egx/missed/t=LKGP/why, source, url); US CRDO (Credo Technology Group Holding) +15.7%; US ALAB (Astera Labs) +14.7%; US SITM (SiTime) +13.9%; US ASTS (AST SpaceMobile) +12.8%; US TEM (Tempus AI) +12.7%; US WSO.B (Watsco) -8.9%; US LEN (Lennar) -5.5%; US SKYD (Skydance) +9.6% on 2026-12-14 (missed: set us/missed/t=SKYD/why, source, url); US DDOG (Datadog) +6.4% on 2026-12-14 (missed: set us/missed/t=DDOG/why, source, url); US PCG (PG&E) +6.2% on 2026-12-14 (missed: set us/missed/t=PCG/why, source, url); US INCY (Incyte) +5.9% on 2026-12-14 (missed: set us/missed/t=INCY/why, source, url); US UTHR (United Therapeutics) +5.5% on 2026-12-14 (missed: set us/missed/t=UTHR/why, source, url); US TTWO (Take-Two Interactive Software) -9.4% on 2026-12-14 (missed: set us/missed/t=TTWO/why, source, url); US BMY (Bristol-Myers Squibb) -8.4% on 2026-12-14 (missed: set us/missed/t=BMY/why, source, url); US STLA (Stellantis) -8.1% on 2026-12-14 (missed: set us/missed/t=STLA/why, source, url); US ENTG (Entegris) -6.2% on 2026-12-14 (missed: set us/missed/t=ENTG/why, source, url); US QXO (QXO) -6.1% on 2026-12-14 (missed: set us/missed/t=QXO/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-17 (TradingView's closes; Mubasher's list refused), 192 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (200)
US: 2026-12-17, 830 companies
US week and month: US companies worth $10bn or more (830)
EGX30 heatmap: 2026-12-17, 31 members
US heatmap: 2026-12-17, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-17
(then the movers of earlier sessions the desk did not cover: missed)
## RUBX +60.7%  Rubex International for Plastic & Acrylic Manufacturing
- no headlines found
## EASB +19.4%  Egyptian Arabian Company for Securities Brokerage EAC
- no headlines found
## TWSA +9.7%  Tawasoa Factoring
- no headlines found
## FWRY +4.9%  Fawry For Banking Technology And Electronic Payment
- no headlines found
## PRMH +4.8%  Prime Holding
- no headlines found
## RREI -6.5%  Arab Real Estate Investment
- no headlines found
## LCSW -5.7%  Lecico Egypt
- no headlines found
## NHPS -5.0%  National Housing for Professional Syndicates
- no headlines found
## ADCI -4.7%  Arab Pharmaceuticals
- no headlines found
## SMFR -3.8%  Samad Misr-EGYFERT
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
- Thu 17 Dec | TradingView | Number of employees of QALA For Financial Investments Rights 2026 - 12.01.27 For Shares – EGX:CCAPR2
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-statistics-and-ratios/number-of-employees/
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | TradingView | Free cash flow of QALA For Financial Investments Rights 2026 - 12.01.27 For Shares – EGX:CCAPR2
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-cash-flow/free-cash-flow/
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | TradingView | After tax other income/expense of QALA For Financial Investments Rights 2026 - 12.01.27 For Shares – EGX:CCAPR2
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-income-statement/after-tax-other-income/
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | TradingView | Cash flow from investing activities of QALA For Financial Investments Rights 2026 - 12.01.27 For
  https://www.tradingview.com/symbols/EGX-CCAPR2/financials-cash-flow/cash-f-investing-activities/
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## CCRS +6.7%  Gulf Canadian Real Estate Investment  (missed session 2026-12-13)
- Thu 17 Dec | آراب فاينانس | Gulf Canadian Real Estate Investment’s losses up 20% YoY in Q1 2024
  https://www.arabfinance.com/en/news/newdetails/gulf-canadian-real-estate-investment-s-losses-up-20-yoy-in-q1-2024
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | آراب فاينانس | Gulf Canadian Real Estate switches to losses in Q1
  https://www.arabfinance.com/en/news/newdetails/gulf-canadian-real-estate-switches-to-losses-in-q1
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | آراب فاينانس | Gulf Canadian shifts to net losses in 2024
  https://www.arabfinance.com/en/news/newdetails/gulf-canadian-shifts-to-net-losses-in-2024
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | آراب فاينانس | Gulf Canadian Real Estate Investment’s losses widen 105.5% YoY in 9 months
  https://www.arabfinance.com/en/news/newdetails/gulf-canadian-real-estate-investment-s-losses-widen-105-5-yoy-in-9-months
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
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
- Fri 11 Dec | TradingView | Operating margin % of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/operating-margin/
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Enterprise value to EBITDA forward of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/enterprise-value-ebitda-fwd/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Price to cash flow ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/price-cash-flow/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## INFI -5.0%  Ismailia National Food Industries  (missed session 2026-12-13)
- no headlines found
## VERT +5.4%  Vertika for Industry & Trade  (missed session 2026-12-14)
- no headlines found
## MLIC -8.6%  Misr Life Insurance  (missed session 2026-12-14)
- Wed 16 Dec | آراب فاينانس | Misr Life Insurance opens IPO subscriptions on November 24
  https://www.arabfinance.com/en/news/newdetails/misr-life-insurance-opens-ipo-subscriptions-on-november-24
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## OFH -7.8%  O B Financial Holding  (missed session 2026-12-14)
- no headlines found
## MBEG -7.6%  MB for Engineering & Contracting  (missed session 2026-12-14)
- no headlines found
## MPCI -7.2%  Memphis Pharmaceutical & Chemical Industries  (missed session 2026-12-14)
- no headlines found
## LKGP -7.2%  The Holding Company for Financial Investment - The Lakah Group  (missed session 2026-12-14)
- no headlines found

# US 2026-12-17
(then the movers of earlier sessions the desk did not cover: missed)
## CRDO +15.7%  Credo Technology Group Holding
- Fri 18 Dec | Seeking Alpha | Credo: Why I'm Turning Aggressively Bullish After The Selloff (NASDAQ:CRDO)
  https://seekingalpha.com/article/4978920-credo-why-im-turning-aggressively-bullish-after-the-selloff
  (page: did not load (403))
- Fri 18 Dec | Yahoo Finance | Credo Technology (CRDO) Gets a Huge Boost From $90B Market Potential
  https://finance.yahoo.com/markets/stocks/articles/credo-technology-crdo-gets-huge-025920585.html
  > Credo Technology Group Holding Ltd. (NASDAQ:CRDO) is one of the 10 Stocks With Eye-Popping Gains.
- Fri 18 Dec | Yahoo Finance | Credo Stock Gets New Bullish Coverage As AI Optical Demand Draws Attention
  https://finance.yahoo.com/markets/stocks/articles/credo-stock-gets-bullish-coverage-001441996.html
  > - Recent analyst coverage highlighted Credo Technology Group Holding as a key player in high speed optical interconnects for AI infrastructure, with reports pointing to strong demand for connectivity hardware that supports data centre build outs.
- Thu 17 Dec | TIKR.com | Credo Soars 12% as Anthropic’s $17 Billion Nvidia Chip Hunt Extends Chip Rally
  https://www.tikr.com/blog/credo-soars-12-as-anthropics-17-billion-nvidia-chip-hunt-extends-chip-rally
  > - Credo shares rose 12% after Bloomberg reported that Anthropic is trying to borrow $17 billion to buy Nvidia chips. - Lenders backing Anthropic’s chip purchases ease the AI funding worries behind Credo’s 72% slide from June.
## ALAB +14.7%  Astera Labs
- Fri 18 Dec | TIKR.com | Astera Labs Just Gained 32% in a Week. Take Profits, or Buy More?
  https://www.tikr.com/blog/astera-labs-just-gained-32-in-a-week-take-profits-or-buy-more?
  > - Astera Labs stock is up 32% in the past week with no news of its own, as AI chip stocks rallied on Broadcom’s outlook and Anthropic’s reported $17 billion chip talks.
- Fri 18 Dec | Yahoo Finance | Astera Labs Just Gained 32% in a Week. Take Profits, or Buy More?
  https://finance.yahoo.com/markets/stocks/articles/astera-labs-just-gained-32-092605013.html
  > - Astera Labs stock is up 32% in the past week with no news of its own, as AI chip stocks rallied on Broadcom's outlook and Anthropic's reported $17 billion chip talks.
- Fri 18 Dec | Yahoo Finance | Astera Labs (ALAB) Turns Heads as Xi-Trump Deal Fuels China Hopes
  https://finance.yahoo.com/markets/stocks/articles/astera-labs-alab-turns-heads-030411796.html
  > (NASDAQ:ALAB) is one of the 10 Stocks With Eye-Popping Gains. Astera Labs extended its winning streak to a third straight day on Thursday, jumping 14.66 percent to close at $237.81 apiece, mirroring the rally of its peers, helped by improving US-China semiconductor trade relations.
- Thu 17 Dec | MarketBeat | Astera Labs (NASDAQ:ALAB) Shares Climb 14.7% - Still a Buy?
  https://www.marketbeat.com/instant-alerts/price-astera-labs-nasdaq-alab-shares-climb-147-still-a-buy-2026-12-17/
  > Astera Labs (NASDAQ:ALAB) Shares Climb 14.7% - Still a Buy? - Astera Labs shares jumped 14.7% to $237.81, alongside a broader chip-sector rally that boosted sentiment toward AI infrastructure suppliers.
## SITM +13.9%  SiTime
- Fri 18 Dec | kalkine.com | SiTime (NASDAQ:SITM) Soars With the Chip Pack
  https://kalkine.com/news/technology/sitime-nasdaqsitm-soars-with-the-chip-pack
  > - SiTime shares jumped 13.9% on Thursday as chip stocks rallied for a second day. - The precision-timing chipmaker rode a rebound that began a session earlier.
- Fri 18 Dec | GuruFocus | SiTime (SITM) Up 13.9%: GF Value $230.38 vs $176.80
  https://www.gurufocus.com/news/9262889/sitime-sitm-up-139-gf-value-23038-vs-17680
  (page: did not load (403))
- Thu 17 Dec | kalkine.com | SiTime (NASDAQ:SITM) Stock Jumps 12% Today as Chip Rally Extends Into a Second Day
  https://kalkine.com/news/technology/sitime-nasdaqsitm-stock-jumps-12-today-as-chip-rally-extends-into-a-second-day
  > - SiTime shares rose 11.84% to $173.63 intraday as chip stocks rallied again. - Third-quarter Revenue rose 257% to $298.7 million, helped by a timing acquisition. - Fourth-quarter revenue is guided to between $331 million and $341 million.
- Thu 17 Dec | GuruFocus | Why Is SiTime (SITM) Stock Up Today? Chip Rally Lifts Semiconductors
  https://www.gurufocus.com/news/9262331/why-is-sitime-sitm-stock-up-today-chip-rally-lifts-semiconductors
  (page: did not load (403))
## ASTS +12.8%  AST SpaceMobile
- Fri 18 Dec | Simply Wall St | AST SpaceMobile Stock Gains Attention After Seamless Satellite Phone Handoffs
  https://simplywall.st/stocks/us/telecom/nasdaq-asts/ast-spacemobile/news/ast-spacemobile-stock-gains-attention-after-seamless-satelli
  > - AST SpaceMobile and AT&T reported successful handoffs of live voice calls and data between AT&T’s terrestrial network, the FirstNet public safety platform and AST’s BlueBird satellites using unmodified smartphones, supported by seven integrated U.S.
- Fri 18 Dec | Gotrade | AST SpaceMobile Stock (ASTS) Rises 12.8% on FirstNet Handoff (Dec 17)
  https://www.heygotrade.com/en/news/ast-spacemobile-asts-stock-news-december-18-2026/
  > - Financial media tied the gain to a December 16 release on live call and data handoffs between AT&T's FirstNet network and BlueBird satellites. - Even after the jump, the stock closed 80.61% below its 52-week high, and commercial service has not started.
- Thu 17 Dec | MarketBeat | AST SpaceMobile (NASDAQ:ASTS) Stock Jumps 12.8% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-ast-spacemobile-nasdaq-asts-stock-jumps-128-whats-next-2026-12-17/
  > AST SpaceMobile (NASDAQ:ASTS) Stock Jumps 12.8% - What's Next? - AST SpaceMobile shares jumped 12.8% after the company and AT&T demonstrated voice and data handoffs between FirstNet and an AST BlueBird satellite using ordinary smartphones, a milestone for public-safety readiness.
- Thu 17 Dec | Around Prague | Why Is AST SpaceMobile Stock Up Today? Shares Jump 12.77% to $25.96 on AT&T FirstNet Satellite Call Milestone
  https://aroundprague.cz/en/news/us/why-is-ast-spacemobile-stock-up-today-shares-jump-12-77-to-25-96-on-at-t
  (page: did not load (403))
## TEM +12.7%  Tempus AI
- Fri 18 Dec | Yahoo Finance UK | Tempus AI, Inc. (TEM) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/TEM/
  > - Previous close  58.37 - Bid 60.38 x 200 - Ask 69.22 x 200 - Day's range  61.95 - 66.44 - 52-week range  40.77 - 89.09 - Market cap (intra-day)  13.155B - Beta (5Y monthly) 3.70 - EPS (TTM)  -1.06 - Earnings date (est.) 23 Feb 2027
- Fri 18 Dec | MarketBeat | Tempus AI Sees Unusually High Options Volume (NASDAQ:TEM)
  https://www.marketbeat.com/instant-alerts/options-tempus-ai-sees-unusually-high-options-volume-nasdaq-tem-2026-12-18/
  > Tempus AI Sees Unusually High Options Volume (NASDAQ:TEM) - Call-option trading surged: Traders bought 27,792 Tempus AI call options, about 210% above the typical volume of 8,968.
- Fri 18 Dec | Yahoo Finance | Tempus AI (TEM) Stock Could Be Undervalued On Its 21% Jump
  https://finance.yahoo.com/healthcare/articles/tempus-ai-tem-stock-could-032049800.html
  > Tempus AI has had a busy stretch, with the share price moving sharply and new cancer data products rolling out, which puts fresh focus on whether the current valuation lines up with the cash the business can generate over time.
- Fri 18 Dec | Moomoo | Form 144 | Tempus AI(TEM.US) Officer Proposes to Sell 11.67 Million in Common Stocks
  https://www.moomoo.com/news/flash/1007966091/form-144-tempus-ai-temus-officer-proposes-to-sell-11
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## WSO.B -8.9%  Watsco
- Thu 17 Dec | scanx.trade | Morgan Stanley raises Watsco price target to $405
  https://scanx.trade/stock-market-news/investment-ideas/morgan-stanley-raises-watsco-price-target-to-405/45252376
  > Morgan Stanley raises Watsco price target to $405 Morgan Stanley analyst Chris Snyder maintained an Equal-Weight rating on Watsco and raised the price target from $370 to $405, indicating a revised valuation.
- Thu 17 Dec | Simply Wall St | Executive VP of Planning & Strategy Barry Logan Sold A Bunch Of Shares In Watsco
  https://simplywall.st/stocks/us/capital-goods/nyse-wso/watsco/news/executive-vp-of-planning-strategy-barry-logan-sold-a-bunch-o
  > (NYSE:WSO) shareholders may be a little concerned to see that the Executive VP of Planning & Strategy, Barry Logan, recently sold a substantial US$3.0m worth of stock at a price of US$297 per share.
- Thu 17 Dec | Yahoo! Finance Canada | Watsco, Inc. (WSO) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/ARGUS_4353_QuantitativeReport_1797379200000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | Yahoo Finance | Watsco, Inc. (WSO) Stock Forecasts
  https://finance.yahoo.com/research/reports/ARGUS_4353_QuantitativeReport_1797379200000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## LEN -5.5%  Lennar
- Fri 18 Dec | Investing.com India | Lennar stock price target cut to $48 from $58 by BofA on weak margins
  https://in.investing.com/news/stock-market-news/lennar-stock-price-target-cut-to-48-from-58-by-bofa-on-weak-margins-93CH-5764893
  (page: did not load (403))
- Fri 18 Dec | TradingView | Lennar Corporation Stock 12‑Month Price Target Cut to $62.92, Implies 3% Downside
  https://www.tradingview.com/news/tradingview:8e6f3f85427af:0-lennar-corporation-stock-12-month-price-target-cut-to-62-92-implies-3-downside/
  > Lennar Corporation Stock 12‑Month Price Target Cut to $62.92, Implies 3% Downside Less than 1 min read - According to estimates from 13 analysts, Lennar Corporation stock's average price target has fallen from $63.69 to $62.92, with forecasts ranging from $48 to $80 per share
- Fri 18 Dec | TradingView | Lennar Corporation Stock 12‑Month Price Target Cut to $64.5, Implies 2% Downside
  https://www.tradingview.com/news/tradingview:1fd3c579545d5:0-lennar-corporation-stock-12-month-price-target-cut-to-64-5-implies-2-downside/
  > Lennar Corporation Stock 12‑Month Price Target Cut to $64.5, Implies 2% Downside Less than 1 min read - According to estimates from 14 analysts, Lennar Corporation stock's average price target has fallen from $65.21 to $64.5, with forecasts ranging from $48 to $85 per share
- Fri 18 Dec | Simply Wall St | Lennar (LEN) Stock May Be A Bargain As Weak Results Raise Questions
  https://simplywall.st/stocks/us/consumer-durables/nyse-len/lennar/news/lennar-len-stock-may-be-a-bargain-as-weak-results-raise-ques
  > Lennar has seen its share price slide sharply over the past few years, which naturally puts the spotlight on what investors are paying for its earnings today.
## SPOT -5.0%  Spotify Technology SA
- Thu 17 Dec | GuruFocus | Spotify Technology (SPOT) Down 5.0% but Still Overvalued
  https://www.gurufocus.com/news/9262718/spotify-technology-spot-down-50-but-still-overvalued
- Thu 17 Dec | GuruFocus | Spotify Technology SA (SPOT)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9262719/spotify-technology-sa-spots-true-worth-a-complete-analysis-of-its-market-value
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
- judged right with no lesson yet: The one-year T-bill yield stays above 25% through the December 17 meeting  <- write its `lesson`
- judged right with no lesson yet: The dollar stays below EGP 56.50 through the central bank's December 17 meeting  <- write its `lesson`
    2026-12-04-tbill-above-25: on track -> right  (Judged on its date: 1-year T-bill yield at 26.54 from 26.36 (+0.7%).)
    2026-11-26-dollar-below-56-50: on track -> right  (Judged on its date: USD/EGP at 54.16 from 54.76 (-1.1%).)

## Fair value
- Changed since the last run: ENGC +64% -> +35% (medium -> medium).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 3.9, +106%), MASR (P/E 4.4, +92%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ORWE, EMFD, ENGC, MCQE, PRDC, MTIE, MHOT, ZMID, AMIA, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 6 days, 2026-12-18. Open each story before using it.
## COMI  (8 leads)
- Fri 18 Dec | الجريدة العقارية | البنك التجاري الدولي CIB يتيح تقسيط المشتريات حتى 60 شهرًا عبر تطبيقه الإلكتروني
  https://www.aleqaria.com.eg/post/details/362446/البنك-التجاري-الدولي-cib-يتيح-تقسيط-المشتريات-حتى-60-شهرًا-عبر-تطبيقه-الإلكتروني
  > أعلن البنك التجاري الدولي مصر CIB إتاحة خدمة تقسيط المشتريات لحاملي بطاقاته الائتمانية، بقيمة تبدأ من أكثر من 500 جنيه، مع إمكانية توزيع المبلغ المستحق على فترات سداد تتراوح بين 3 أشهر وتصل إلى 60 شهرًا.
- Thu 17 Dec | بوابة المصرف | قطاع البنوك بالبورصة يرتفع 1.74%.. والتجاري الدولي يتصدر التداولات
  https://www.almasraf.news/قطاع-البنوك-بالبورصة-يكسر-موجة-الهبوط/
  > استعاد قطاع البنوك بالبورصة المصرية جانبًا من خسائره المتراكمة، بعدما نجح في كسر موجة الهبوط التي امتدت لأربع جلسات متتالية، لينهي تعاملات الخميس 17 ديسمبر 2026 على ارتفاع بنسبة 1.74%، وسط انتعاش ملحوظ في النشاط التداولي للأسهم المصرفية.
- Thu 17 Dec | بنكي | البنك التجاري الدوليCIB يتيح تقسيط المشتريات
  https://www.bankygate.com/204208
  > يحرص البنك التجاري الدولي CIB على تقديم خدمات مصرفية متنوعة تلبي احتياجات العملاء وتمنحهم مرونة أكبر في إدارة مصروفاتهم، من خلال إتاحة حلول تقسيط تساعد حاملي البطاقات الائتمانية على شراء احتياجاتهم وسداد قيمتها على فترات زمنية مختلفة.
- Thu 17 Dec | Pioneers Misr | تنفيذ تحويلات على أسهم «التجاري الدولي» مقابل شهادات الإيداع الأجنبية بقيمة 622.68 ألف سهم
  https://pioneersmisr.com/125957/
  > أعلنت البورصة المصرية تنفيذ عمليات تحويل على أسهم البنك التجاري الدولي – مصر (CIB)، مقابل شهادات الإيداع الأجنبية (GDR)، خلال الفترة من 13 إلى 17 ديسمبر 2026، وذلك بتحويل 622.681 ألف سهم محلي إلى العدد نفسه من شهادات الإيداع الدولية من قِبل أحد المالكين المستفيدين من الداخليين بالبنك.
- Thu 17 Dec | اخبارك نت | «التجاري الدولي» يشهد تحويل 622.7 ألف سهم إلى شهادات إيداع دولية خلال أسبوع | أموال الغد
  https://akhbarak.net/news/details/49613006/4/التجاري-الدولي-يشهد-تحويل-622-7-ألف-سهم-إلى-شهادات-إيداع-دولية-خلال-أسبوع-أموال-الغد
- Thu 17 Dec | أموال الغد | مؤشر تغطية السيولة ببنك «CIB» يرتفع إلى 950% بنهاية سبتمبر 2026
  https://amwalalghad.com/2026/12/17/مؤشر-تغطية-السيولة-ببنك-cib-يرتفع-إلى-950-ب/
- Thu 17 Dec | متن نيوز | الدولار يسجل مستويات متباينة في البنوك المصرية.. البنك العقاري الأقل والتجاري الدولي الأعلى شراءً
  https://www.matnnews.com/319770
- Thu 17 Dec | بنكي | 150 ألف نقطة مكافآت .. مزايا بطاقة Platinum من CIB
  https://www.bankygate.com/204179
## TMGH  (8 leads)
- Fri 18 Dec | آراب فاينانس | سعر سهم مجموعة طلعت مصطفى القابضة (TMGH) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/tmgh
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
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
- Wed 16 Dec | Masrawy | طلعت مصطفى: مدارس التكنولوجيا التطبيقية نموذج متطور لدمج التكنولوجيا بالخبرات الصناعية والمناهج الت
  https://www.masrawy.com/news/news_egypt/details/2026/12/16/3095152/طلعت-مصطفى-مدارس-التكنولوجيا-التطبيقية-نموذج-متطور-لدمج-التكنولوجيا-بالخبرات
- Wed 16 Dec | بوابة مولانا | طلعت مصطفى: مدارس التكنولوجيا التطبيقية تفتح مساراً جديداً للتعليم الفني
  https://mwlana.com/details/509729/
- Wed 16 Dec | Billionaires.Africa | Egyptian property tycoon Hisham Talaat Moustafa to open three hotel training schools
  https://www.billionaires.africa/2026/12/16/egyptian-property-tycoon-hisham-talaat-moustafa-to-open-three-hotel-training-schools/
## ETEL  (8 leads)
- Thu 17 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات» تتيح البنية التحتية للإنترنت فائق السرعة لـ1896 وحدة سكنية بالوادي الجديد
  https://www.fintechgate.net/260490
  > 722 عميلًا يستفيدون من المشروع «المصرية للاتصالات» تتيح البنية التحتية للإنترنت فائق السرعة لـ1896 وحدة سكنية بالوادي الجديد
- Thu 17 Dec | اليوم السابع | المصرية للاتصالات تنتهى من تحويل الشبكات النحاسية للألياف الضوئية بالوادى الجديد
  https://www.youm7.com/story/2026/12/17/المصرية-للاتصالات-تنتهى-من-تحويل-الشبكات-النحاسية-للألياف-الضوئية-بالوادى/7659262
  > انتهت الشركة المصرية للاتصالات من تنفيذ أعمال تحويل الشبكات النحاسية إلى شبكات الألياف الضوئية بمحافظة الوادي الجديد، لتصبح أول محافظة تستكمل هذه الأعمال ضمن المرحلة الأولى من المبادرة الرئاسية "حياة كريمة".
- Thu 17 Dec | Submarine Networks | Telecom Egypt Expands Sinai Subsea Mesh with Sharm El Sheikh–Ras Ghareb Cable Landings
  https://www.submarinenetworks.com/en/systems/asia-europe-africa/sharm-el-sheikh–ras-ghareb/telecom-egypt-expands-sinai-subsea-mesh-with-sharm-el-sheikh–ras-ghareb-cable-landings
  > First-Ever Subsea Cable Landing at Sharm El Sheikh On December 5, 2026, Telecom Egypt announced the successful completion of both shore-end landings for its Sharm El Sheikh–Ras Ghareb Subsea Cable System at Sharm El Sheikh and Ras Ghareb, marking the first-ever submarine cable landing at the newly established Sharm El Sheikh landing point.
- Wed 16 Dec | DNE Africa | Egypt mobile networks: WE fastest at 82Mbps in Q3
  https://africa.dailynewsegypt.com/egypt-mobile-networks-quality/
  > Egypt mobile networks all posted faster average download speeds in the third quarter, with Telecom Egypt’s WE in front at 82Mbps, the telecom regulator said on Tuesday 15 December. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Wed 16 Dec | آراب فاينانس | كولت والمصرية للاتصالات تنشآن نقطتين لنقل الإنترنت فائق السرعة
  https://www.arabfinance.com/ar/news/19317
- Tue 15 Dec | اليوم السابع | الشهر العقاري يُطلق خدمات رقمية جديدة.. وزير العدل: مستمرون فى تطوير المنظومة.. لأول مرة الاستعلام عن العقود بتطبيق عقاراتى..وربط التوكيلات بـ 38 بنكا لمكافحة التزوير.. واستخدام 1500 منفذ من المصرية ل
  https://www.youm7.com/story/2026/12/15/الشهر-العقاري-يُطلق-خدمات-رقمية-جديدة-وزير-العدل-مستمرون-فى/7656839
- Tue 15 Dec | جريدة الدستور | أسعار باقات الإنترنت WE اليوم 15 ديسمبر 2026.. هل توجد زيادات جديدة؟
  https://www.dostor.org/5814593
- Tue 15 Dec | جريدة الدستور | حقيقة زيادة أسعار باقات الإنترنت الأرضي WE في مصر
  https://www.dostor.org/5813833
## PHDC  (8 leads)
- Fri 18 Dec | آراب فاينانس | سعر سهم بالم هيلز للتعمير (PHDC) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/phdc
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | آراب فاينانس | Palm Hills to establish subsidiary in Abu Dhabi
  https://www.arabfinance.com/en/news/23131
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | آراب فاينانس | رئيس بالم هيلز: ندرس مشروعات عقارية جديدة بالشراكة مع جهاز مستقبل مصر
  https://www.arabfinance.com/ar/news/newdetails/ندرس-مشروعات-عقارية-جديدة
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SWDY  (8 leads)
- Fri 18 Dec | العالم اليوم | أكاديمية أفريكسيم بنك وجامعة السويدي للتكنولوجيا تعززان شراكتهما لإعداد جيل جديد من الكفاءات الأفريقية المؤهلة
  https://alalamelyoum.co/302087/
  (page: did not load (403))
- Fri 18 Dec | أموال الغد | أفريكسيم بنك والسويدي للتكنولوجيا يدربان 145 شاباً أفريقياً خلال 2026
  https://amwalalghad.com/2026/12/18/أفريكسيم-بنك-والسويدي-للتكنولوجيا-يد/
  > عززت أكاديمية البنك الأفريقي للتصدير والاستيراد «أفريكسيم بنك» وجامعة السويدي للتكنولوجيا وشركة السويدي إليكتريك شراكتها لتنمية مهارات الشباب الأفريقي وتأهيلهم لسوق العمل، بعدما أتاحت برامج التعاون المشترك فرص التدريب العملي وتنمية المهارات لنحو 145 شاباً وشابة خلال عام 2026، إلى جانب مشاركة 260 فريقاً من 15 دولة في البرنامج الأفريقي للابتكار في التكنولوجيا النظيفة.
- Fri 18 Dec | Social News XYZ | Afreximbank Academy and ElSewedy University Deepen Partnership to Build Africa’s Next Generation of Skilled Talent
  https://www.socialnews.xyz/2026/12/17/afreximbank-academy-and-elsewedy-university-deepen-partnership-to-build-africas-next-generation-of-skilled-talent/
  > Afreximbank Academy (AFRACAD), the learning and capacity development arm of the African Export-Import Bank (Afreximbank) (www.Afreximbank.com), ELSewedy University - Polytechnic of Egypt, and Elsewedy Electric have announced new milestones in their partnership to equip young Africans with practical skills and industry experience.
## ORAS  (8 leads)
- Wed 16 Dec | جريدة البورصة | "أوراسكوم كونستراكشون" تسلم مركز مجدي يعقوب العالمي للقلب بمدينة 6 أكتوبر
  https://alborsaanews.com/2026/12/16/2013906
  (page: did not load (522))
- Wed 16 Dec | آراب فاينانس | Orascom Construction completes works at Magdi Yacoub Global Heart Centre
  https://www.arabfinance.com/en/news/newdetails/orascom-construction-completes-works-at-magdi-yacoub-centre
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | IntelliNews | UAE’s Orascom Construction inaugurates 304-bed health centre in Egypt
  https://www.intellinews.com/uaes-orascom-construction-inaugurates-304-bed-health-centre-in-egypt/
  (page: only 49 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (2 leads)
- Thu 17 Dec | مقالات نيوز - | تراجع 38 سهما من أسهم الشورت سيلينج في أول يوم وفوري تتصدر الرابحين بـ 4.92%
  https://ar.mqalat.nl/92763/
  > 1- تراجعت 38 سهما من الأسهم الـ80 المتاح عليها الشورت سيلينج في أول يوم لتطبيق الآلية بالبورصة المصرية مقابل ارتفاع 37 سهما واستقرار 5 أسهم 2- تصدر سهم فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية قائمة الأسهم الرابحة بنسبة ارتفاع 4.92% ليغلق عند 17.90 جنيه.
- Wed 16 Dec | CNBC عربية | فوري المصرية تحصل على موافقة مبدئية بإضافة "التخصيم" لنشاطها
  https://www.cnbcarabia.com/158689
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ABUK  (4 leads)
- Tue 15 Dec | بوابة أخبار اليوم الإلكترونية | الجونة يتقدم على أبو قير للأسمدة في الشوط الأول
  https://akhbarelyom.com/news/newdetails/4923857/1/الجونة-يتقدم-على-أبو-قير-للأسمدة-في-الشو
  > انتهى الشوط الأول من مباراة الجونة وأبو قير للأسمدة، على ملعب خالد بشارة بمدينة الغردقة، ضمن منافسات الجولة الحادية عشرة من مسابقة الدوري المصري. تقدم الجونة على أبو قير للأسمدة، بهدف دون رد، أحرزه نور السيد عند الدقيقة 14 من زمن المباراة عن طريق ركلة جزاء نفذها بنجاح.
- Tue 15 Dec | اليوم السابع | الجونة يتقدم على أبو قير للأسمدة بهدف في الشوط الأول
  https://www.youm7.com/story/2026/12/15/الجونة-يتقدم-على-أبو-قير-للأسمدة-بهدف-في-الشوط-الأول/7656765
  > أنهى فريق الجونة الشوط الأول أمام ضيفه أبو قير للأسمدة، متقدما بهدف دون رد في المباراة التي تجمع الفريقين اليوم، على ملعب خالد بشارة، ضمن منافسات الأسبوع الحادي عشر من الدوري المصري.
- Sun 13 Dec | عالم الطاقة | أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية
  https://www.alamaltaqa.com/52433
  > أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية حصولها على شهادة التحقق الدولية للبصمة الكربونية للشركة الصادرة عن جهة التحقق الدولية المستقلة (TUV HELLAS (TÜV NORD باليونان، وفقاً لمتطلبات المواصفة الدولية 1:2018-14064 ISO، حيث تمت أعمال المراجعة والتحقق وفقاً للمواصفة الدولية .ISO 14064-3:2019
## HRHO  (8 leads)
- Fri 18 Dec | موقع ليالينا | ماذا تفعل حقيبة هيرميس بيركين في كتالوج عرض سوبر ماركت تركي؟
  https://www.layalina.com/ماذا-تفعل-حقيبة-هيرميس-بيركين-في-كتالوج-عرض-سوبر-ماركت-تركي؟-902476.html
  (page: did not load (403))
- Thu 17 Dec | بوابة بلوم | هيرميس تتوقع استقرار الدولار بين 52 و55 جنيهاً خلال 2027
  https://bloom-gate.com/أسواق/هيرميس-تتوقع-استقرار-الدولار-بين-52-و55-جن/
  > رجحت مجموعة إي إف جي القابضة تحرك سعر صرف الدولار مقابل الجنيه المصري في نطاق يتراوح بين 52 و55 جنيهاً خلال عام 2027، وفقاً لتقديراتها الواردة في تقرير حديث. وتوقعت المجموعة أن يبلغ متوسط سعر الدولار نحو 52.19 جنيه خلال العام المالي 2026/2027، قبل أن يرتفع إلى 53 جنيهاً خلال العام المالي 2027/2028.
- Thu 17 Dec | ايكونومي بلس | "إي إف جي" تتوقع تحرك الدولار بين 52 و55 جنيها خلال 2027
  https://economyplusme.com/ar/news/34929
  > "إي إف جي" تتوقع تحرك الدولار بين 52 و55 جنيها خلال 2027 توقعت مجموعة إي إف جي القابضة أن يتحرك سعر صرف الدولار مقابل الجنيه داخل نطاق يتراوح بين 52 و55 جنيهاً للدولار خلال 2027.
## CLHO  (2 leads)
- Thu 17 Dec | آراب فاينانس | مستشفى كليوباترا تتعاون مع الذراع الطبية لفواز الحكير لإطلاق مستشفى في الرياض
  https://www.arabfinance.com/ar/news/13917
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | ad-hoc-news.de | Cleopatra Hospitals stock: Q3 net profit falls 6.3%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-q3-net-profit-falls-6-3-prozent/70669575
  > Cleopatra Hospitals Group's consolidated net profit fell 6.3 percent year over year to EGP 252.02 million in the third quarter of 2026, according to IntelliNews. The company released the results on December 7 for the quarter ended September 30. Quarterly revenue increased 38.79 percent year over year to EGP 2.69 billion. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
## JUFO  (8 leads)
- Fri 18 Dec | موقع بصراحة الإخباري | مطالب أهالي جهينة على مائدة التشاور المجتمعي
  https://besraha.com/293548
  > الصرف الصحي والغاز والرصف يتصدرون مطالب أهالي جهينة على مائدة التشاور المجتمعي شاركت النائبة غادة الضبع في جلسة التشاور المجتمعي التي نظمتها الوحدة المحلية لمركز ومدينة جهينة بسوهاج، لبحث مقترحات وأولويات المشروعات المستهدف إدراجها ضمن الخطة الاستثمارية للعام المالي 2027/2028.
- Wed 16 Dec | آراب فاينانس | جهينة تقرر توزيع أرباح على المساهمين وزيادة رأس المال
  https://www.arabfinance.com/ar/news/27764
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | اوان مصر | تموين جهينة يشن حملات رقابية على المخابز ومستودعات البوتاجاز.. وتحرير 16 مخالفة تموينية
  https://www.awanmasr.com/تموين-جهينة-يشن-حملات-رقابية-على-المخا/
  > شنت إدارة التموين بمركز جهينة بمحافظة سوهاج حملات رقابية مكثفة على المخابز البلدية ومستودعات البوتاجاز، لمتابعة انتظام العمل والتأكد من الالتزام بالقرارات التموينية، وضبط أي مخالفات من شأنها الإضرار بحقوق المواطنين أو التلاعب بالدعم، وذلك بتوجيهات الدكتور سامح التوني، وكيل وزارة التموين بسوهاج.
- Wed 16 Dec | Food Business Middle East & Africa | Juhayna Food Industries invests US$32.2M to expand Enmaa dairy farm
  https://www.foodbusinessmea.com/juhayna-food-industries-invests-us32-2m-to-expand-enmaa-dairy-farm/
  > Juhayna Food Industries invests US$32.2M to expand Enmaa dairy farm The company has not said how many cows it plans to add or how much extra milk the farm will produce. [Figures on the page: standalone; consolidated; attributable to shareholders. Check which one each figure is.]
- Wed 16 Dec | اليوم السابع | الكبار اشتروا في جهينة 3 مرات وباعوا في التجاري الدولي مرتين في نفس الجلسة
  https://www.youm7.com/story/2026/12/16/الكبار-اشتروا-في-جهينة-3-مرات-وباعوا-في-التجاري-الدولي/7657300
- Tue 15 Dec | أموال الغد | جهينة تضخ 1.3 مليار جنيه استثمارات جديدة في الآلات والمعدات
  https://amwalalghad.com/2026/12/15/جهينة-تضخ-1-3-مليار-جنيه-استثمارات-جديدة/
- Tue 15 Dec | Billionaires.Africa | Egyptian tycoon Safwan Thabet's Juhayna expands dairy farm with $32 million bank loan
  https://www.billionaires.africa/2026/12/15/egyptian-tycoon-safwan-thabets-juhayna-expands-dairy-farm-with-32-million-bank-loan/
- Mon 14 Dec | https://www.youlyou.com/ | حملة رقابية بجهينة تسفر عن تحرير 19 محضر مخالفة للمحال والمطاعم والمخابز
  https://www.youlyou.com/117244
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
## EAST  (1 leads)
- Wed 16 Dec | آراب فاينانس | Eastern Company sets new cigarette prices
  https://www.arabfinance.com/en/news/16443
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFIH  (8 leads)
- Fri 18 Dec | مجلة البوصلة الاقتصادية | "إي فاينانس": كارت الفلاح يدعم ترشيد الأسمدة والمياه ويحد من إهدار مستلزمات الإنتاج الزراعي
  https://alboslanews.com/زراعة/إي-فاينانس-كارت-الفلاح-يدعم-ترشيد-الأسمدة-والمياه-ويحد-من-إهدار-مستلزمات-الإنتاج-الزراعي-432580
  > "إي فاينانس": كارت الفلاح يدعم ترشيد الأسمدة والمياه ويحد من إهدار مستلزمات الإنتاج الزراعي الجمعة 18 ديسمبر 2026 -10:45
- Wed 16 Dec | جريدة البورصة | "إي فاينانس" ترشح "عبد الجواد" مراقبًا لحسابات المجموعة خلفًا لـ"القوصي"
  https://alborsaanews.com/2026/12/16/2013892
  (page: did not load (522))
- Wed 16 Dec | أموال الغد | «إي فاينانس» ترشح ياسر عبد الجواد مراقبًا لحسابات المجموعة خلفًا لحسام القوصي
  https://amwalalghad.com/2026/12/16/إي-فاينانس-ترشح-ياسر-عبد-الجواد-مراق/
  > أعلنت شركة «إي فاينانس للاستثمارات المالية والرقمية» ترشيح الأستاذ ياسر عبد الجواد، الشريك بمؤسسة «KPMG حازم حسن»، لتولي مهام مراقب حسابات المجموعة عن السنة المالية المنتهية في 31 ديسمبر 2026، خلفًا للأستاذ حسام القوصي.
## EMFD  (1 leads)
- Sun 13 Dec | مباشر | إعمار مصر للتنمية ش.م.م (EMFD) - بيانات الشركة | مباشر
  https://www.mubasher.info/markets/EGX/stocks/EMFD/profile
  (page read: it never names the company, so probably not about it: skip)
## BQDC  (8 leads)
- Fri 18 Dec | بوابة الوفد الإلكترونية | بنك القاهرة يطرح شهادتي «بريمو» الثلاثية ذات العائد المتغير
  https://www.alwafd.news/6028324
  (page: did not load (403))
- Fri 18 Dec | فيتو | بنك القاهرة يحسم الجدل بشأن فتح الحساب دون وظيفة مثبتة في البطاقة
  https://www.vetogate.com/5793731
  > بنك القاهرة يحسم الجدل بشأن فتح الحساب دون وظيفة مثبتة في البطاقة يبحث عدد كبير من عملاء بنك القاهرة عن شروط فتح الحسابات المصرفية، ومدى ضرورة إثبات المهنة في بطاقة الرقم القومي، خاصة بالنسبة للعملاء الذين لا تتضمن بطاقاتهم بيانات وظيفية أو يرغبون في إثبات مصدر دخلهم بمستندات بديلة.
- Thu 17 Dec | الحق والضلال | بنك القاهرة يطرح شهادتي ادخار بعائد متغير يصل إلى 20.5% وصرف يومي وشهري
  https://www.christian-dogma.com/2308984
  > الشراء يبدأ من ألف جنيه بنك القاهرة يطرح شهادتي ادخار بعائد متغير يصل إلى 20.5% وصرف يومي وشهري
## EGAL  (3 leads)
- Wed 16 Dec | آراب فاينانس | مصر للألومنيوم تعلن موعد أخر حق لمشتري السهم في التوزيع النقدي
  https://www.arabfinance.com/ar/news/29530
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | AL Circle | Egypt Aluminum plans to nearly double annual capacity to 600kt with Trafigura partnership
  https://www.alcircle.com/news/egypt-aluminum-plans-to-nearly-double-annual-capacity-to-600-000-tonnes-with-trafigura-partnership-122370
  (page: only 9 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 14 Dec | ad-hoc-news.de | Egypt Aluminum stock plans 300,000 tonnes of new capacity
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egypt-aluminum-stock-plans-300-000-tonnes-of-new-capacity/70669627
  > Egypt Aluminum plans to expand production and exports through a partnership with Trafigura, according to a report published by WNW on December 10, 2026. The expansion would add about 300,000 tonnes of annual capacity at the company's Nag Hammadi complex and bring total output close to 600,000 tonnes.
## AMOC  (2 leads)
- Fri 18 Dec | آراب فاينانس | سعر سهم الاسكندرية للزيوت المعدنية (AMOC) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/amoc
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - بيانات الشركة | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/profile
  (page read: it never names the company, so probably not about it: skip)
## SKPC  (5 leads)
- Fri 18 Dec | آراب فاينانس | سعر سهم سيدى كرير للبتروكيماويات - سيدبك (SKPC) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/skpc
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | آراب فاينانس | سيدي كرير للبتروكيماويات تدرس المشاركة في مشروع إنتاج الصوديوم سيانيد
  https://www.arabfinance.com/ar/news/19684
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | Pioneers Misr | زيادة الغاز.. ضغوط محتملة على «سيدبك» دون «أبو قير» بالبورصة
  https://pioneersmisr.com/125810/
  > كشفت بحوث شركة «نعيم للوساطة في الأوراق المالية» أن قرار الحكومة رفع أسعار الغاز الطبيعي المورد لعدد من الأنشطة الصناعية إلى 8.75 دولار لكل مليون وحدة حرارية بريطانية، اعتبارًا من 16 ديسمبر الجاري، لن يضيف ضغوطًا جديدة على ربحية شركات الأسمدة النيتروجينية المدرجة بالبورصة المصرية، بينما تظل شركة سيدي كرير للبتروكيماويات الأكثر عرضة للتأثيرات المحتملة ...
## EFID  (8 leads)
- Thu 17 Dec | آراب فاينانس | إيديتا للصناعات الغذائية تقترح توزيع 299.7 مليون جنيه أرباح للمساهمين
  https://www.arabfinance.com/ar/news/8257
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | آراب فاينانس | Edita acquires frozen bakery producer Fancy Foods in EGP 380M deal
  https://www.arabfinance.com/en/news/4297
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | آراب فاينانس | إيديتا تقرر بيع معدات مستعملة لوحدتها في المغرب بـ 2.4 مليون جنيه
  https://www.arabfinance.com/ar/news/newdetails/مصر-لتأمينات-الحياة-تطرح-15-من-أسهمها-في-البورصة-المصرية?id=401
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | اخبارك نت | إيديتا تحصل على تمويلات بأكثر من 2.75 مليار جنيه من 5 جهات | أموال الغد
  https://akhbarak.net/news/details/49611193/4/إيديتا-تحصل-على-تمويلات-بأكثر-من-2-75-مليار-جنيه-من-5-جهات-أموال-الغد
  > حصلت شركة إيديتا للصناعات الغذائية على تمويلات وقروض بإجمالي 2.75 مليار جنيه، بالإضافة إلى 25 مليون دولار من مؤسسة التمويل الدولية، خلال الفترة من بداية يناير وحتى نهاية سبتمبر 2026، وذلك عبر اتفاقيات تمويل مع 6 جهات مصرفية وتمويلية، بهدف دعم خطط التوسع وزيادة الطاقة الإنتاجية وتحديث خطوط الإنتاج، إلى جانب تمويل رأس المال العامل ...
- Tue 15 Dec | آراب فاينانس | إيديتا تفصح عن نيتها نحو زيادة أسعار منتجاتها بعد ارتفاع سعر الوقود
  https://www.arabfinance.com/ar/news/newdetails/إيديتا-تفصح-عن-نيتها-نحو-زيادة-أسعار-منتجاتها
- Tue 15 Dec | الاقتصادي نيوز | إيديتا تدعو عموميتها لبحث تخفيض رأس المال إلى 416.7 مليون جنيه
  https://eleqtisadenews.com/إيديتا-تدعو-عموميتها-لبحث-تخفيض-رأس-ال/
- Tue 15 Dec | ايكونومي بلس | "إيديتا": لا نية لرفع الأسعار حاليا رغم ارتفاع تكاليف الوقود
  https://economyplusme.com/ar/news/34849
- Tue 15 Dec | اخبارك نت | «إيديتا» تستعد لبدء تشغيل مصنعها الجديد بأكتوبر نهاية الربع الأول 2027 | أموال الغد
  https://akhbarak.net/news/details/49608820/4/إيديتا-تستعد-لبدء-تشغيل-مصنعها-الجديد-بأكتوبر-نهاية-الربع-الأول-2027-أموال-الغد
## AAPL  (8 leads)
- Fri 18 Dec | Seeking Alpha | Apple Stock: A Safe Haven At An Unsafe Valuation (Rating Downgrade) (NASDAQ:AAPL)
  https://seekingalpha.com/article/4978911-apple-a-safe-haven-at-an-unsafe-valuation-rating-downgrade?source=google_editors_picks
  (page: did not load (403))
- Fri 18 Dec | Seeking Alpha | Apple: The Reasons Why It Is Worth Holding For 2027 (NASDAQ:AAPL)
  https://seekingalpha.com/article/4978863-apple-stock-reasons-why-it-is-worth-holding-for-2027
  (page: did not load (403))
- Thu 17 Dec | Yahoo Finance | Apple’s Lead Over Alphabet Just Hit a Record $1.7 Trillion. Is It the Safest Big Tech Stock for 2027?
  https://finance.yahoo.com/markets/stocks/articles/apple-lead-over-alphabet-just-151730469.html
  > - Apple (AAPL) carries a $388 price target, implying 18% upside, backed by record fiscal 2026 revenue and a $100 billion buyback. - Alphabet (GOOGL) trades at a far lower P/E, but negative Q3 free cash flow and Microsoft's 103% capex surge leave Apple's lean spending standing out.
## MSFT  (8 leads)
- Fri 18 Dec | Invezz | Why Microsoft stock is becoming a Wall Street favourite for 2027
  https://invezz.com/nz/news/2026/12/18/why-microsoft-stock-is-becoming-a-wall-street-favourite-for-2027/
  > - Morgan Stanley names Microsoft among its top picks for 2027. - Azure, Copilot, and enterprise AI products could support Microsoft’s growth. Software stocks could face a difficult start to 2027, with analysts warning that upcoming earnings reports may disappoint investors as enterprise technology budgets come under pressure.
- Thu 17 Dec | investingLive | Microsoft is Morgan Stanley's top software pick for 2027. It was for 2026 too
  https://investinglive.com/stocks/microsoft-is-morgan-stanley-s-top-software-pick-for-2027-it-was-for-2026-too/
  > Microsoft is Morgan Stanley's top software pick for 2027. It was for 2026 too - Morgan Stanley names Microsoft its top large-cap software pick for 2027, with a $650 target implying a gain of nearly 50%.
- Thu 17 Dec | Yahoo Finance | Why Microsoft could be the 'best cybersecurity company in the world'
  https://finance.yahoo.com/video/why-microsoft-could-be-the-best-cybersecurity-company-in-the-world-194827189.html
  (page: only 69 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | MarketWatch | Microsoft is one of the best software stocks to own heading into next year, Morgan Stanley says
  https://www.marketwatch.com/story/microsoft-is-one-of-the-best-software-stocks-to-own-heading-into-next-year-morgan-stanley-says-956db99d
  (page: did not load (401))
- Thu 17 Dec | TipRanks | Microsoft Reportedly Invited to Sign Super Intelligence Accords, Microsoft Stock (NASDAQ:MSFT) Gains
  https://www.tipranks.com/news/microsoft-reported-invited-to-sign-super-intelligence-accords-microsoft-stock-nasdaqmsft-gains
- Thu 17 Dec | Seeking Alpha | Microsoft Copilot growth slowed sharply in September quarter: report (MSFT)
  https://seekingalpha.com/news/4684007-microsoft-copilot-growth-slowed-sharply-in-september-quarter-report
- Thu 17 Dec | Oninvest | "The Best Choice" in Challenging Times: Microsoft Is Now Morgan Stanley's Top Pick for 2027
  https://en.oninvest.com/article/the-best-choice-in-challenging-times-microsoft-is-now-morgan-stanley-s-top-pick-for-2027
- Thu 17 Dec | StreetInsider | Microsoft shares gain as Morgan Stanley names stock top software pick for 2027
  https://www.streetinsider.com/dr/news.php?id=27488785
## NVDA  (8 leads)
- Fri 18 Dec | The Motley Fool | Broadcom CEO Hock Tan Just Delivered Terrible News for Nvidia Stock Investors
  https://www.fool.com/investing/2026/12/18/broadcom-ceo-hock-tan-just-delivered-terrible-news-for-nvidia-stock-investors/
  > - According to Hock Tan, custom AI chips are rapidly gaining share from merchant GPUs among Broadcom’s five frontier model customers. - Those five customers drive more than 80% of AI workloads. - However, Nvidia’s revenue and guidance remain strong, and it is attractively valued right now.
- Fri 18 Dec | WSJ | See How Much Nvidia Stock Is Held by Members of Congress
  https://www.wsj.com/politics/policy/see-how-much-nvidia-stock-is-held-by-members-of-congress-fadcd9e0
  (page: did not load (401))
- Fri 18 Dec | TheStreet | Morgan Stanley rethinks Nvidia stock after key filing
  https://www.thestreet.com/investing/stocks/morgan-stanley-rethinks-nvidia-stock-after-key-filing
  (page: did not load (403))
- Thu 17 Dec | Nasdaq | Is Nvidia Stock a Bargain or a Falling Knife?
  https://www.nasdaq.com/articles/nvidia-stock-bargain-or-falling-knife
  (page: did not load (TimeoutError))
- Thu 17 Dec | Nasdaq | Prediction: Nvidia Stock Will Be Worth This Much by the End of 2027
  https://www.nasdaq.com/articles/prediction-nvidia-stock-will-be-worth-much-end-2027-0
- Thu 17 Dec | The Motley Fool | There’s Only 1 Way Nvidia Gets Back to $5 Trillion. It Has Little to Do With AI.
  https://www.fool.com/investing/2026/12/17/there-s-only-1-way-nvidia-gets-back-to-usd5-trillion-it-has-little-to-do-with-ai/
- Thu 17 Dec | MarketWatch | Nvidia’s stock books its biggest gain since the day of Jensen Huang’s return as CEO
  https://www.marketwatch.com/story/nvidias-stock-is-on-track-for-its-biggest-gain-since-the-day-of-jensen-huangs-return-759828c6
- Thu 17 Dec | NBC News | Tech stocks gain $1.5 trillion in value after Lutnick says ‘unlikely’ Nvidia chips went directly to China
  https://www.nbcnews.com/business/markets/tech-stocks-gain-15-trillion-value-lutnick-says-unlikely-nvidia-chips-rcna615198
## AMZN  (8 leads)
- Fri 18 Dec | Yahoo! Finance Canada | Amazon.com, Inc. (AMZN) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/AMZN/
  > - Previous Close  250.29 - Bid 259.28 x 100 - Ask 255.00 x 200 - Day's Range  253.87 - 260.30 - 52 Week Range  196.00 - 287.20 - Market Cap (intraday)  2.805T - Beta (5Y Monthly) 1.46 - PE Ratio (TTM)  20.64 - EPS (TTM)  12.57 - Earnings Date (est.) Feb 4, 2027
- Fri 18 Dec | Yahoo Finance | Jim Cramer Says AMZN Stock Is Ready To ‘Break Out’ Even As Amazon's NYC Delivery Model Faces Major Shake-Up
  https://finance.yahoo.com/markets/stocks/articles/jim-cramer-says-amzn-stock-061425717.html
  > Jim Cramer Says AMZN Stock Is Ready To ‘Break Out’ Even As Amazon's NYC Delivery Model Faces Major Shake-Up - Jim Cramer said Amazon's sideways stretch masks stronger underlying growth. - AWS's 39% Q3 revenue jump is its fastest expansion in nearly five years.
- Fri 18 Dec | Gotrade | Amazon Stock (AMZN) Rises 3.7% as Tech Stocks Rally (Dec 17)
  https://www.heygotrade.com/en/news/amazon-amzn-stock-news-december-18-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Amazon (AMZN) closed at $259.43 on December 17, 2026, up $9.14, or 3.65%. - Investing.com tied the session to a rebound in technology shares on renewed optimism around the AI trade, and no report reviewed named an Amazon-specific cause.
- Thu 17 Dec | TradingView | Jim Cramer Says Amazon Shares Are Poised for a Breakout
  https://www.tradingview.com/news/binance_news:5c07bc1a4094b:0-jim-cramer-says-amazon-shares-are-poised-for-a-breakout/
  > Jim Cramer Says Amazon Shares Are Poised for a Breakout According to CNBC, Jim Cramer said Thursday that Amazon shares were poised for a breakout and that he viewed the stock as a buy. Amazon shares gained 12% over the past two years, compared with a nearly 15% advance for the S&P 500.
- Thu 17 Dec | CNBC | Jim Cramer says now is the time to scoop up shares of Amazon. Here's why
  https://www.cnbc.com/2026/12/17/jim-cramer-says-now-is-the-time-to-scoop-up-shares-of-amazon.html
- Thu 17 Dec | Stocks Down Under | Amazon Stock Rises as CEO Eyes $1 Trillion in AWS Revenue
  https://stocksdownunder.com/amazon-stock-trillion-aws-revenue-ai-spending/
- Thu 17 Dec | Yahoo Finance | Amazon Leo Could Be Its Next Big Bet. But Is It Worth the Risk?
  https://finance.yahoo.com/technology/articles/amazon-leo-could-next-big-200501543.html
- Thu 17 Dec | CPA Practice Advisor | Taxbit Demonstrates Real-World Enterprise AI Adoption With Amazon Web Services
  https://www.cpapracticeadvisor.com/2026/12/17/taxbit-demonstrates-real-world-enterprise-ai-adoption-with-amazon-web-services/196349/
## GOOGL  (8 leads)
- Fri 18 Dec | Yahoo Finance | Not Nvidia. Not Alphabet. This Is the AI Stock I'd Buy With $5,000 Before 2027.
  https://finance.yahoo.com/markets/stocks/articles/not-nvidia-not-alphabet-ai-092601187.html
  > When considering which AI stock to buy right now with a $5,000 investment, some investors may be thinking of investing in two of the biggest names in artificial intelligence: Alphabet (NASDAQ:GOOG) (NASDAQ:GOOGL) and Nvidia (NASDAQ:NVDA).
- Fri 18 Dec | Simply Wall St | Alphabet (GOOGL) Stock Could Be 48% Undervalued Following $1B Privacy Settlement
  https://simplywall.st/stocks/us/media/nasdaq-googl/alphabet/news/alphabet-googl-stock-could-be-48-undervalued-following-1b-pr
  > Alphabet has delivered a strong 3 year share price gain while contending with fresh legal, regulatory and AI investment pressures, which raises a simple but important question for you as an investor. Is the current valuation really supported by the cash the business is expected to generate over time, once those pressures are factored in.
- Fri 18 Dec | Seeking Alpha | Alphabet After The Selloff: Better AI, Still A Demanding Price (NASDAQ:GOOG)
  https://seekingalpha.com/article/4978866-alphabet-after-the-selloff-better-ai-still-a-demanding-price
  (page: did not load (403))
- Thu 17 Dec | MarketWatch | Alphabet Inc. Cl C stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/alphabet-inc-cl-c-stock-outperforms-competitors-on-strong-trading-day-9a0e89cc-b532a8351c9d
  (page: did not load (401))
- Thu 17 Dec | Seeking Alpha | Alphabet: Market's Pessimism Creates A Clear Mispricing (NASDAQ:GOOGL)
  https://seekingalpha.com/article/4978774-alphabet-markets-pessimism-creates-a-clear-mispricing
- Thu 17 Dec | Google | Alphabet Inc Class C (GOOG: NASDAQ) Analyst Ratings & Forecast
  https://www.google.com/finance/quote/GOOG:NASDAQ/analysis
- Thu 17 Dec | Moomoo | Dow's Nearly 1025-Point Surge Led By Gains In NVIDIA Corp., Alphabet Inc. Cl A Shares
  https://www.moomoo.com/news/post/1007946462/dow-s-nearly-1025-point-surge-led-by-gains-in
- Thu 17 Dec | Invezz | Alphabet stock rebounds as Gemini launch offsets concerns over AI spending slowdown
  https://invezz.com/news/2026/12/17/alphabet-stock-rebounds-as-gemini-launch-offsets-concerns-over-ai-spending-slowdown/
## META  (8 leads)
- Fri 18 Dec | Gotrade | Meta Stock Rises 3.8% as Tech Stocks Rally (Dec 17)
  https://www.heygotrade.com/en/news/meta-meta-stock-news-december-18-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Meta Platforms (META) closed at $703.80 on December 17, 2026, a move of +$25.89 (+3.82%). - US stocks surged on renewed optimism around the AI trade, according to Investing.com, while no source named a Meta-specific cause.
- Fri 18 Dec | TradingView | Operating margin % of Meta Platforms, Inc. - Depositary Shares representing a 1/20th Interest in a Share of Series A Mandatory Convertible Preferred Stock – BOATS:METAM
  https://www.tradingview.com/symbols/BOATS-METAM/financials-statistics-and-ratios/operating-margin/
  (page: only 24 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | Seeking Alpha | Meta's 2027 strategy includes push into enterprise AI services (META)
  https://seekingalpha.com/news/4684066-metas-2027-strategy-includes-push-into-enterprise-ai-services
  (page: did not load (403))
- Thu 17 Dec | Barron's | Meta Platforms Inc. Dep. Pfd. (Rep. 1/20th Share Conv. Pfd. Series A) Advanced Charts | METAM
  https://www.barrons.com/market-data/stocks/metam/interactive-chart?mod=quotes
  (page: did not load (401))
- Thu 17 Dec | The Globe and Mail | Meta Has 55 Buy Ratings and Just One Sell, and It’s Up 10% in a Month. Here’s What Wall Street Expects
  https://www.theglobeandmail.com/investing/markets/stocks/META/pressreleases/9335745/meta-has-55-buy-ratings-and-just-one-sell-and-its-up-10-in-a-month-heres-what-wall-street-expects/
- Thu 17 Dec | Barron's | Meta Platforms Inc. Dep. Pfd. (Rep. 1/20th Share Conv. Pfd. Series A) Stock Grades | METAM
  https://www.barrons.com/market-data/stocks/metam/stock-grader?mod=md_funds_majorHoldings
- Thu 17 Dec | Barron's | Meta Platforms Inc. Dep. Pfd. (Rep. 1/20th Share Conv. Pfd. Series A) Company & People | METAM
  https://www.barrons.com/market-data/stocks/metam/company-people?mod=quotes
- Thu 17 Dec | 24/7 Wall St. | Meta Will Give Employees Monthly AI Token Budgets Starting in January
  https://247wallst.com/investing/2026/12/17/meta-will-give-employees-monthly-ai-token-budgets-starting-in-january/
## TSLA  (8 leads)
- Fri 18 Dec | Yahoo Finance | Tesla's Robotaxi Fleet Just Passed 1,500 Cars. Here's How Many It Needs to Justify the Stock Price.
  https://finance.yahoo.com/markets/stocks/articles/teslas-robotaxi-fleet-just-passed-095002437.html
  > Forecasting Tesla's (NASDAQ:TSLA) robotaxi fleet growth is hard because it doesn't depend solely on Tesla's actions. Given that management told investors that it was building its dedicated robotaxi, Cybercab, at a rate that the robotaxi service "needs the vehicles," there doesn't appear to be a production bottleneck.
- Fri 18 Dec | Nasdaq | Tesla and SpaceX Aren't Merging. What Does That Mean for Investors?
  https://www.nasdaq.com/articles/tesla-and-spacex-arent-merging-what-does-mean-investors
  (page: did not load (TimeoutError))
- Fri 18 Dec | The Motley Fool | Prediction: 2027 Will Be Tesla Robotaxi's Breakout Year -- Here's Why
  https://www.fool.com/investing/2026/12/17/prediction-2027-will-be-tesla-robotaxi-s-breakout-year-here-s-why/
  > By Lee Samaha – - Tesla's software and hardware are largely in place for a robotaxi ramp, and the main issue in 2027 could prove regulatory.
- Thu 17 Dec | Yahoo Finance | Tesla Stock Is Down 18% in 2026. Europe Could Help in 2027.
  https://finance.yahoo.com/markets/stocks/articles/tesla-stock-down-18-2026-232002399.html
  > Tesla (NASDAQ:TSLA) stock is down 18% in 2026 as of Dec. A lack of growth in its core car business has held the stock in check over the past few years. The shares sank more than 10% on Dec. 7 after Tesla and SpaceX called off merger talks. But Europe could help in 2027.
- Thu 17 Dec | CEO Economy | Tesla stock jumps after filing for California permit to test driverless robotaxis
  https://ceoeconomy.com/article/tesla-stock-jumps-after-filing-for-california-permit-to-test-driverles
- Thu 17 Dec | The Motley Fool | Stellantis Plans to Idle North American Production Plants. Should Tesla, Rivian, or Lucid Investors Worry?
  https://www.fool.com/investing/2026/12/17/stellantis-plans-to-idle-north-american-production-plants-should-tesla-rivian-or-lucid-investors-worry/
- Thu 17 Dec | Yahoo Finance | Cathie Wood’s ARK Sees $46 Trillion in SpaceX Profit by 2036. What It Means for Tesla Shareholders
  https://finance.yahoo.com/markets/stocks/articles/cathie-wood-ark-sees-46-171704356.html
- Thu 17 Dec | Yahoo Finance | A 65-Year-Old Who Bought 1,000 Tesla Shares at $311 Just Watched a Tech Rally Push It Up 4%. Here’s How Much His Gain Has Grown
  https://finance.yahoo.com/markets/stocks/articles/65-old-bought-1-000-170400841.html
## JPM  (8 leads)
- Fri 18 Dec | CryptoRank | JPMorgan Stock Forecast 2027: Could AI Agents Drive the Bank's Next Wave of Growth?
  https://cryptorank.io/news/feed/df2ba-jp-morgan-stock-forecast-2027-could-ai-agents-drive-the-bank-s-next-wave-of-growth
  (page: did not load (403))
- Fri 18 Dec | marketscreener.com | JPMorgan Chase Aiming for Post-Quantum Encryption by Mid-2027
  https://www.marketscreener.com/news/jpmorgan-chase-aiming-for-post-quantum-encryption-by-mid-2027-ce7850ddd089f626
  (page: did not load (403))
- Fri 18 Dec | electronics.economictimes.indiatimes.com | JPMorgan, BofA to help finance $21 billion Japan-backed US chip project
  https://electronics.economictimes.indiatimes.com/news/semiconductors/jpmorgan-bofa-to-help-finance-21-billion-japan-backed-us-chip-project/136841911
  > TOKYO: JPMorgan Chase and Bank of America will join Japan Bank for International Cooperation (JBIC) in financing a project to build two semiconductor factories worth up to $21 billion in New York state, Japan's state-owned lender said.GlobalFoundries, are part of Japan's pledge of $550 billion in US investment, made in exchange for lower US tariffs ...
- Fri 18 Dec | Seeking Alpha | Dimon pushes JPMorgan toward post-quantum encryption by July: Reuters (JPM)
  https://seekingalpha.com/news/4684203-dimon-pushes-jpmorgan-toward-post-quantum-encryption-by-july-reuters
  (page: did not load (403))
- Fri 18 Dec | Reuters | EXCLUSIVE: Dimon told bank CEOs JPMorgan is targeting July for post-quantum encryption
  https://www.reuters.com/world/dimon-told-bank-ceos-jpmorgan-is-targeting-july-post-quantum-encryption-2026-12-18/
- Fri 18 Dec | Yahoo Finance | JPMorgan Chase (JPM) Adds Paul Ryan To Board Risk Committee
  https://finance.yahoo.com/economy/policy/articles/jpmorgan-chase-jpm-adds-paul-042421546.html
- Fri 18 Dec | Yahoo Finance | JPMorgan revamps S&P 500 target for 2027 in a rare flip
  https://finance.yahoo.com/markets/stocks/articles/jpmorgan-revamps-p-500-target-021700138.html
- Fri 18 Dec | The Globe and Mail | RBC Capital Sticks to Their Buy Rating for JPMorgan Chase (JPM)
  https://www.theglobeandmail.com/investing/markets/stocks/JPM/pressreleases/9341821/rbc-capital-sticks-to-their-buy-rating-for-jpmorgan-chase-jpm/
## XOM  (8 leads)
- Fri 18 Dec | CNBC | ExxonMobil says first LNG from Papua New Guinea project expected by 2031
  https://www.cnbc.com/video/2026/12/18/exxonmobil-says-first-lng-from-pnm-project-expected-by-2031.html
  (page: only 59 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 18 Dec | WSJ | ExxonMobil, Partners Reach Final Investment Decision on $13.85 Billion Papua LNG Project
  https://www.wsj.com/business/energy-oil/santos-jv-partners-take-final-investment-decision-on-13-85-billion-papua-lng-project-74a9eedb
  (page: did not load (401))
- Thu 17 Dec | Offshore Magazine | ExxonMobil-led venture sanctions $13.5B Papua LNG project
  https://www.offshore-mag.com/field-development/news/55426053/exxonmobil-led-venture-sanctions-135b-papua-lng-project
  > - Major LNG investment: The $13.5 billion FID advances a significant gas development in Papua New Guinea, including new offshore pipeline and export infrastructure. - Improved project economics: Nearly $4 billion in reported cost reductions and the use of existing LNG facilities helped support the investment decision.
- Thu 17 Dec | Yahoo Finance | Exxon Mobil Holdings (XOM) Ascends But Remains Behind Market: Some Facts to Note
  https://finance.yahoo.com/markets/stocks/articles/exxon-mobil-holdings-xom-ascends-214504966.html
  > In the latest trading session, Exxon Mobil Holdings (XOM) closed at $150.13, marking a +2.2% move from the previous day. The stock lagged the S&P 500's daily gain of 3.19%. Meanwhile, the Dow gained 2.21%, and the Nasdaq, a tech-heavy index, added 4.14%.
- Thu 17 Dec | MarketWatch | ExxonMobil Holdings Corp. stock rises Thursday, still underperforms market
  https://www.marketwatch.com/data-news/exxonmobil-holdings-corp-stock-rises-thursday-still-underperforms-market-d42a6e19-c37479a9f566?mod=mw_quote_news
- Thu 17 Dec | Hart Energy | ExxonMobil Leverages PNG LNG Assets in $13.85B Papua Project
  https://www.hartenergy.com/energy-market-transactions/lng/he-exxon-papua-new-guinea-lng/
- Thu 17 Dec | Carbon Herald | ExxonMobil Invests $14.5 Billion In Papua LNG Project Featuring Carbon Capture Technology
  https://carbonherald.com/exxonmobil-invests-14-5-billion-in-papua-lng-project-featuring-carbon-capture-technology/
- Thu 17 Dec | Egypt Oil & Gas | ExxonMobil, TotalEnergies Invest in $14 Bn Papua LNG Project
  https://egyptoil-gas.com/news/exxonmobil-totalenergies-invest-in-14-bn-papua-lng-project/
## AVGO  (8 leads)
- Fri 18 Dec | Trefis | What Could Send Broadcom Stock Higher?
  https://www.trefis.com/stock/avgo/articles/636275/what-could-send-broadcom-stock-higher/2026-12-18
  > What Could Send Broadcom Stock Higher? Today’s big story: Congress Just Voted To Ban Chinese Cars. Tesla Has $21 Billion Riding On China’s Answer If you own Broadcom or are weighing it, the hard part is that a lot of good news already looks paid for.
- Fri 18 Dec | The Motley Fool | Broadcom CEO Hock Tan Just Delivered Terrible News for Nvidia Stock Investors
  https://www.fool.com/investing/2026/12/18/broadcom-ceo-hock-tan-just-delivered-terrible-news-for-nvidia-stock-investors/
  > - According to Hock Tan, custom AI chips are rapidly gaining share from merchant GPUs among Broadcom’s five frontier model customers. - Those five customers drive more than 80% of AI workloads. Nvidia (NVDA +11.75%) has been going through numerous trials and tribulations.
- Thu 17 Dec | Yahoo Finance | If You Buy Broadcom (AVGO) Stock Below $400 Per Share, Could It Make You a Millionaire?
  https://finance.yahoo.com/markets/stocks/articles/buy-broadcom-avgo-stock-below-212002958.html
  > As I write this, shares of semiconductor giant Broadcom (NASDAQ:AVGO) are trading at about $350 per share, down 27.4% from the stock's 52-week high. Such declines often have investors wondering whether it's a good time to buy.
- Thu 17 Dec | Forbes | Broadcom Stock Could Extend Rebound Into 2027
  https://www.forbes.com/sites/greatspeculations/2026/12/17/broadcom-stock-could-extend-rebound-into-2027/
  (page: did not load (403))
- Thu 17 Dec | Yahoo Finance | Broadcom Soars 7% in Chip Rally as Musk Calls SpaceX Chip Report “Not true”
  https://finance.yahoo.com/markets/stocks/articles/broadcom-soars-7-chip-rally-190528286.html
- Thu 17 Dec | The Globe and Mail | Broadcom Rises 6% as Wells Fargo Names It a Top Chip Stock for 2027. CEO Hock Tan Said Its Next Switch ‘Will Likely Scale Even Faster’
  https://www.theglobeandmail.com/investing/markets/stocks/LITE/pressreleases/9334896/broadcom-rises-6-as-wells-fargo-names-it-a-top-chip-stock-for-2027-ceo-hock-tan-said-its-next-switch-will-likely-scale-even-faster/
- Thu 17 Dec | Yahoo Finance | Musk disputes SpaceX chip report as Broadcom says 5 customers drive half its sales
  https://finance.yahoo.com/technology/article/musk-disputes-spacex-chip-report-as-broadcom-says-5-customers-drive-half-its-sales-165851446.html
- Thu 17 Dec | MarketWatch | Why AMD and Broadcom are among Wells Fargo’s top chip stocks for next year — but Micron isn’t
  https://www.marketwatch.com/story/why-amd-and-broadcom-are-among-wells-fargos-top-chip-stocks-for-next-year-but-micron-isnt-d9cadfe7
## BRK.B  (8 leads)
- Fri 18 Dec | Yahoo Finance | Warren Buffett's Successor, Greg Abel, Is Set to Enter 2027 With 47% of Berkshire Hathaway's $338 Billion Portfolio Invested in Just 3 Stocks
  https://finance.yahoo.com/markets/stocks/articles/warren-buffetts-successor-greg-abel-102401975.html
  > It's been a year of immense change at Berkshire Hathaway (NYSE:BRKA)(NYSE:BRKB). Longtime CEO and billionaire investor extraordinaire Warren Buffett retired at the end of 2025 and passed away at age 96 just 11 months later. This gives his understudy, Greg Abel, full control over Berkshire's $338 billion investment portfolio.
- Fri 18 Dec | The Globe and Mail | Berkshire Hathaway's Biggest Buy Last Quarter Wasn't in Its $304 Billion Portfolio
  https://www.theglobeandmail.com/investing/markets/markets-news/motley/9344798/berkshire-hathaway-s-biggest-buy-last-quarter-wasn-t-in-its-304-billion-portfolio/
  > - Berkshire spent $9.6 billion on its own shares in the third quarter after buying back none in 2025. - Abel paid about 1.4 times book value, below the 1.5 times Buffett passed on at the end of 2025. - The shares now trade near 1.6 times book value. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 18 Dec | Times Argus | The Latest: Berkshire Hathaway's Warren Buffett dies at age 96
  https://www.timesargus.com/news/business/the-latest-berkshire-hathaways-warren-buffett-dies-at-age-96/article_d7300b9b-9aca-59f4-8a02-a5308c410484.html
  > Warren Buffett, the longtime Berkshire Hathaway leader and billionaire philanthropist, has died at 96. His no-nonsense approach to investing made him one of the world’s richest people. He gave away more than $60 billion worth of stock, mostly to Bill Gates’ foundation, and instructed that his remaining Berkshire stock go to charity.
## WMT  (8 leads)
- Fri 18 Dec | AD HOC NEWS | Walmart stock at EUR 113.63, up 2.00% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-at-eur-113-63-up-2-00-prozent-before-xetra/70685379
  > Walmart combines stores, wholesale operations and e-commerce across several markets. On Xetra, the stock closed at EUR 111.40 on Thursday, December 17, 2026. Walmart stock before Xetra - Walmart operates a retail, wholesale and e-commerce business across multiple markets.
- Fri 18 Dec | The Globe and Mail | How Walmart Turned $1,000 Into More Than $5,500 in a Decade, and Why It Has Slipped About 9% Since Early May
  https://www.theglobeandmail.com/investing/markets/stocks/WMT/pressreleases/9336622/how-walmart-turned-1000-into-more-than-5500-in-a-decade-and-why-it-has-slipped-about-9-since-early-may/
  > How Walmart Turned $1,000 Into More Than $5,500 in a Decade, and Why It Has Slipped About 9% Since Early May Over the past decade, Walmart (NASDAQ:WMT) showed that a discount retailer could compete in e-commerce. A $1,000 stake made 10 years ago is worth $5,910 today, a gain of 491.03%.
- Fri 18 Dec | Yahoo Finance | Amazon versus Walmart – the race for faster delivery
  https://finance.yahoo.com/small-business/articles/amazon-versus-walmart-race-faster-000256711.html
  > I'm waiting for a delivery of novelty holiday socks. Having compared Amazon and Walmart's websites to see which could deliver it fastest, Amazon has come out ahead – largely by virtue of where I live. Smack in the middle of San Francisco, there are no Walmart stores in the city.
## V  (8 leads)
- Thu 17 Dec | MarketBeat | Visa (NYSE:V) Stock Price Up 1.1% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-stock-price-up-11-heres-why-2026-12-17/
  > Visa (NYSE:V) Stock Price Up 1.1% - Here's Why - Visa shares rose 1.1% to $423.65, while trading volume was 19% below its average. - Visa beat quarterly earnings and revenue estimates, reporting EPS of $3.48 and revenue of $12.14 billion; revenue grew 13.2% year over year.
- Thu 17 Dec | MarketWatch | Visa Inc. Cl A stock rises Thursday, still underperforms market
  https://www.marketwatch.com/data-news/visa-inc-cl-a-stock-rises-thursday-still-underperforms-market-fbe9429d-dc0a6953f4b0
  (page: did not load (401))
- Thu 17 Dec | National Legal and Policy Center | Visa Investors Asked to Vote to Protect Shareholder Proposal Rights
  https://nlpc.org/proxy-solicitations/visa-inc-annual-meeting-shareholder-proposal-2026/
  > National Legal and Policy Center urges Visa Inc. shareholders to vote FOR Proposal 7 today, ahead of the company’s January 26, 2027, annual meeting.¹
## ORCL  (8 leads)
- Fri 18 Dec | Yahoo Finance | Oracle Stock Is Down by 38% in 2026. Is It a Buy for 2027?
  https://finance.yahoo.com/markets/stocks/articles/oracle-stock-down-38-2026-100601031.html
  > Oracle (NYSE:ORCL) stock is down 38% so far in 2026 as of the close of trading on Dec. 17, up from being down by more than 50% before it delivered its fiscal 2027 second-quarter earnings results on Dec.
- Fri 18 Dec | Trefis | Oracle Stock Climbs 24% On A 5-Day Winning Streak
  https://www.trefis.com/stock/orcl/articles/636234/oracle-stock-climbs-24-on-a-5-day-winning-streak/2026-12-18
  > Oracle Stock Climbs 24% On A 5-Day Winning Streak Shares of Oracle (ORCL) have closed higher in each of the last 5 sessions, a cumulative gain of 24.0%. That added about $71.4 billion to the company’s market value, which now stands at about $368.7 billion.
- Fri 18 Dec | Yahoo Finance | One Mistaken Assumption Could Signal an Opportunity in Oracle Stock
  https://finance.yahoo.com/markets/stocks/articles/one-mistaken-assumption-could-signal-003938061.html
  > Oracle (NYSE:ORCL) stock is surging higher following its earnings release for the second quarter of fiscal 2027 (ended Nov. Indeed, investors can find news that bolsters both bullish and bearish cases when examining the results. Moreover, the reports and investor reactions to said report confirm what I think is a misdirected assumption about Oracle stock. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Fri 18 Dec | Yahoo Finance | Prediction: Even After Rally, Oracle Stock Has the Potential to Double by the End of 2027
  https://finance.yahoo.com/markets/stocks/articles/prediction-even-rally-oracle-stock-000502510.html
  > When it comes to the AI data center buildout, Oracle (NYSE:ORCL) is a hot-button stock. The cloud computing company has one of the largest backlogs in the space and is seeing strong cloud growth, but it also carries a substantial amount of debt and is generating negative free cash flow. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Thu 17 Dec | 24/7 Wall St. | 'Has Got Room to Go,' Says Citizens Analyst Pat Walravens of Oracle Stock. Shares Just Climbed 7% but Are Still Down 37% This Year
  https://247wallst.com/investing/2026/12/17/has-got-room-to-go-says-citizens-analyst-pat-walravens-of-oracle-stock-shares-just-climbed-7-but-are-still-down-37-this-year/
- Thu 17 Dec | Yahoo Finance | Oracle Stocks Rise 5.6% as Chip Export Relief Revives the AI Cloud Trade
  https://finance.yahoo.com/markets/stocks/articles/oracle-stocks-rise-5-6-175541932.html
- Thu 17 Dec | Yahoo Finance | Oracle stock rises on OpenAI data center gas pipeline approval
  https://finance.yahoo.com/technology/article/oracle-stock-rises-on-openai-data-center-gas-pipeline-approval-173437038.html
- Thu 17 Dec | Yahoo Finance | Why Oracle Stock Keeps Gaining
  https://finance.yahoo.com/markets/stocks/articles/why-oracle-stock-keeps-gaining-171501127.html
## COST  (8 leads)
- Fri 18 Dec | Yahoo Finance | Is Costco Stock a Buy If You Missed the Special Dividend?
  https://finance.yahoo.com/markets/stocks/articles/costco-stock-buy-missed-special-102602612.html
  > Costco Wholesale (NASDAQ:COST) stock has been a top market-beating stock for years. Investors love its reliable revenue and income growth and its nearly fail-proof operating model, and it also pays a dividend. The regular quarterly dividend only yields 0.55% at the current price, and that's about where it usually is.
- Thu 17 Dec | Yahoo Finance | Costco Stock Cools as Jefferies Downgrades on Valuation. How to Play COST Here.
  https://finance.yahoo.com/markets/stocks/articles/costco-stock-cools-jefferies-downgrades-195303170.html
  > Defending market share in consumer staples has rewarded premier warehouse retailers with massive stock rallies as investors rotate away from volatile technology names. However, even best-in-class retail operators face valuation ceilings when forward earnings multiples stretch past historical norms, prompting disciplined Wall Street analysts to lock in gains despite strong operational fundamentals.
- Thu 17 Dec | The Globe and Mail | Costco Just Reported Earnings. Is Now a Good Time to Buy the Stock?
  https://www.theglobeandmail.com/investing/markets/stocks/NFLX-Q/pressreleases/9336424/costco-just-reported-earnings-is-now-a-good-time-to-buy-the-stock/
  > - Costco’s Q1 earnings easily beat Wall Street’s estimates. - Its stock isn’t cheap, but it deserves its premium valuation. Costco(NASDAQ:COST) posted its latest earnings report on Dec. In the first quarter of fiscal 2027 (which ended on Nov. 22), its net sales and EPS rose 13% and 26%, respectively. Missed AI’s "Act 1"?
## NFLX  (8 leads)
- Fri 18 Dec | TipRanks | Netflix Scores U.S. Rights to 2030, 2034 FIFA Men’s World Cup; NFLX Stock Gains
  https://www.tipranks.com/news/netflix-scores-u-s-rights-to-2030-2034-fifa-mens-world-cup-nflx-stock-gains
  (page: did not load (403))
- Fri 18 Dec | Seeking Alpha | World Cup goes to Netflix: Exclusive U.S. rights for 2030, 2034 (NFLX)
  https://seekingalpha.com/news/4684212-world-cup-goes-to-netflix-exclusive-us-rights-for-2030-2034
  (page: did not load (403))
- Fri 18 Dec | Simply Wall St | What Could Netflix (NFLX) Gain From A Media Merger Revival?
  https://simplywall.st/stocks/us/media/nasdaq-nflx/netflix/news/what-could-netflix-nflx-gain-from-a-media-merger-revival
  > Netflix, a US based entertainment group with a market value of about $244.7b, runs a global streaming platform that sits alongside traditional studios and broadcasters, which makes any closer link to NBCUniversal particularly relevant for how content is sourced and distributed across the sector. What a possible NBCUniversal deal would really test for Netflix investors
## INTC  (8 leads)
- Fri 18 Dec | Investing.com India | Why is Intel stock sliding today? By Investing.com
  https://in.investing.com/news/stock-market-news/why-is-intel-stock-sliding-today-93CH-5764851
  (page: did not load (403))
- Fri 18 Dec | TIKR.com | Wells Fargo Just Cut Its Intel Target From $80 to $50
  https://www.tikr.com/blog/wells-fargo-just-cut-its-intel-target-from-80-to-50?ref=yahoofinance&tlnk=yf-261218-2pfp43jg
  > - Wells Fargo cut its Intel price target to $50 from $80 and kept its Equal Weight rating. The new target is 15% below the stock’s Dec. - In the same outlook, Wells Fargo named AMD a top chip pick for 2027, citing share gains in server processors. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Fri 18 Dec | Benzinga | Intel's 14A Production Progress 'Intact' for 2028 as Yields Improve, TSMC Has No 'Reason' to Act as Backu
  https://www.benzinga.com/markets/tech/26/12/64283288/intels-14a-production-progress-intact-for-2028-as-yields-improve-tsmc-has-no-reason-to-act-as-backup-for-tpu-packaging-analyst
  (page: did not load (403))
- Fri 18 Dec | www.tokenpost.com | Intel Shares Close at $56.83 as Wells Fargo and Cantor Cut Targets
  https://www.tokenpost.com/news/investing/78015
  > Intel (INTC) closed its latest session at $56.83, up 3.59% on the day, after Wells Fargo and Cantor Fitzgerald lowered their price targets for the chipmaker on Dec. Wells Fargo cut its target to $50 from $80 on Dec. Cantor Fitzgerald lowered its target to $60 from $90 a day earlier.
- Fri 18 Dec | Moomoo | Options Scan | Nvidia Leads With 5.85 Million Contracts; Intel Volume Jumps 65%
  https://www.moomoo.com/community/feed/options-scan-nvidia-leads-with-5-85-million-contracts-intel-117806030454790
- Fri 18 Dec | Livemint | Micron Q1 results impact on US chip stocks: Nvidia, AMD, Intel fall up to 3%; what should investors watch ahead?
  https://www.livemint.com/market/stock-market-news/micron-q1-results-impact-on-us-chip-stocks-nvidia-amd-intel-fall-up-to-3-what-should-investors-watch-ahead-11797570844139.html
- Fri 18 Dec | scanx.trade | Intel shares drop 23% after hours on weak Q4 revenue guidance
  https://scanx.trade/stock-market-news/equity-markets/intel-shares-drop-23-hours-weak-q4-revenue-guidance/54868942
- Fri 18 Dec | The Globe and Mail | Nvidia Sold $6.5 Billion of Intel Stock and Bought More SpaceX Stock. Here’s Which One I’d Buy.
  https://www.theglobeandmail.com/investing/markets/stocks/INTC/pressreleases/9340879/nvidia-sold-65-billion-of-intel-stock-and-bought-more-spacex-stock-heres-which-one-id-buy/
## LLY  (8 leads)
- Fri 18 Dec | Reuters | Novo gets US approval for next-gen obesity drug in race with Lilly
  https://www.reuters.com/legal/litigation/novos-next-gen-obesity-drug-secures-fda-nod-2026-12-17/
  (page: did not load (401))
- Fri 18 Dec | Yahoo Finance | What Could Eli Lilly (LLY) Gain From Its New AI Drug Discovery Deal?
  https://finance.yahoo.com/healthcare/articles/could-eli-lilly-lly-gain-042130611.html
  > - Eli Lilly (NYSE:LLY) has entered a multi-year collaboration with Edison Scientific to apply advanced AI agents to drug discovery. - The partnership focuses on using AI to support molecule discovery and a range of drug development tasks across Eli Lilly's R&D efforts.
- Thu 17 Dec | Financial Times | Novo Nordisk obesity jab wins US approval as it battles to catch Eli Lilly
  https://www.ft.com/content/32172922-e667-4fcc-ba46-e50267fcc7f7?syn-25a6b1a6=1
  (page: did not load (403))
Read 82 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN.
