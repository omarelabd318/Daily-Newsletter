# Desk brief, Saturday, December 19, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-18 (17.39); Treasury yields to 2026-12-18 (10-year 4.98%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 135s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-04 ETEL results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 44.3
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 55 stocks, k 17.0%, median P/E 9.0; cheapest AMOC +109%, MASR +94%, ORWE +79%; dearest VALU -62%, BTFH -64%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 241s (GitHub Actions). 
- **leads**: ok in 325s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 4 failed, 28 needed a retry (stock_news.py).

## Since the last desk (2026-12-13, closes as of 2026-12-11)
- EGX sessions to cover: 2026-12-13, 2026-12-14, 2026-12-15, 2026-12-16, 2026-12-17. Flows still missing for: 2026-12-13, 2026-12-14, 2026-12-15, 2026-12-16, 2026-12-17 (add each to desk/flows.json, with its links).
- News leads reach back 6 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,029.40 (+2.09%); EGX70 EWI 15,981.20 (-1.12%); USD/EGP 54.15 (-0.02%); Gold 21K 5,810.00 (-0.43%); Brent 90.02 (+0.40%); S&P 500 7,301.33 (+1.46%); Nasdaq 24,888.18 (+1.92%); Bitcoin 46,983.00 (+5.82%)
- Since the last desk's closes (2026-12-11): EGX30 -1.37%; USD/EGP -0.33%; Gold 21K -2.92%; Brent -0.18%; S&P 500 +3.62%; Nasdaq +6.66%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): FWRY +4.9%, TSLA +4.6%, ETEL +4.0%, EFID +3.3%, TMGH +3.1%, COMI +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - AMOC: No clear trend: 18.0% below its 50-day average and 5.7% above the 200-day; RSI 25, washed out: below 30.
    - CLHO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30.
    - EGAL: Turning down: below both its 50-day average (11.6% under) and its 200-day (11.1% under), though the 50-day is still above the 200-day; RSI 25, washed out: below 30.
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 26, washed out: below 30; the 50-day average crossed below the 200-day 9 sessions ago; momentum turned down 2 sessions ago (MACD crossed its signal line).
    - AMZN: In an uptrend: above its 50-day average, which is above the 200-day; RSI 57, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - GOOGL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 49, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX RUBX (Rubex International for Plastic & Acrylic Manufacturing) +60.7%; EGX EASB (Egyptian Arabian Company for Securities Brokerage EAC) +19.4%; EGX TWSA (Tawasoa Factoring) +9.7%; EGX RREI (Arab Real Estate Investment) -6.5%; EGX LCSW (Lecico Egypt) -5.7%; EGX MPRC (Egyptian Media Production City) +19.3% on 2026-12-13 (missed: set egx/missed/t=MPRC/why, source, url); EGX VERT (Vertika for Industry & Trade) +8.5% on 2026-12-13 (missed: set egx/missed/t=VERT/why, source, url); EGX CCAP (QALA For Financial Investments) +8.5% on 2026-12-13 (missed: set egx/missed/t=CCAP/why, source, url); EGX CCRS (Gulf Canadian Real Estate Investment) +6.7% on 2026-12-13 (missed: set egx/missed/t=CCRS/why, source, url); EGX LCSW (Lecico Egypt) -7.6% on 2026-12-13 (missed: set egx/missed/t=LCSW/why, source, url); EGX SCFM (South Cairo & Giza Mills & Bakeries) -5.3% on 2026-12-13 (missed: set egx/missed/t=SCFM/why, source, url); EGX CPCI (Kahira Pharmaceuticals & Chemical Industries) -5.1% on 2026-12-13 (missed: set egx/missed/t=CPCI/why, source, url); EGX GTWL (Golden Textiles & Clothes Wool) -5.1% on 2026-12-13 (missed: set egx/missed/t=GTWL/why, source, url); EGX INFI (Ismailia National Food Industries) -5.0% on 2026-12-13 (missed: set egx/missed/t=INFI/why, source, url); EGX VERT (Vertika for Industry & Trade) +5.4% on 2026-12-14 (missed: set egx/missed/t=VERT/why, source, url); EGX MLIC (Misr Life Insurance) -8.6% on 2026-12-14 (missed: set egx/missed/t=MLIC/why, source, url); EGX OFH (O B Financial Holding) -7.8% on 2026-12-14 (missed: set egx/missed/t=OFH/why, source, url); EGX MBEG (MB for Engineering & Contracting) -7.6% on 2026-12-14 (missed: set egx/missed/t=MBEG/why, source, url); EGX MPCI (Memphis Pharmaceutical & Chemical Industries) -7.2% on 2026-12-14 (missed: set egx/missed/t=MPCI/why, source, url); EGX LKGP (The Holding Company for Financial Investment - The Lakah Group) -7.2% on 2026-12-14 (missed: set egx/missed/t=LKGP/why, source, url); US QNT (Quantinuum) +16.2%; US ANT (Anthropic, PBC) +12.8%; US IONQ (IonQ) +11.1%; US RBRK (Rubrik) +9.7%; US APP (AppLovin) +9.2%; US WSO.B (Watsco) -8.9%; US NKE (NIKE) -6.6%; US MU (Micron Technology) -6.2%; US SKYD (Skydance) +9.6% on 2026-12-14 (missed: set us/missed/t=SKYD/why, source, url); US DDOG (Datadog) +6.4% on 2026-12-14 (missed: set us/missed/t=DDOG/why, source, url); US PCG (PG&E) +6.2% on 2026-12-14 (missed: set us/missed/t=PCG/why, source, url); US INCY (Incyte) +5.9% on 2026-12-14 (missed: set us/missed/t=INCY/why, source, url); US UTHR (United Therapeutics) +5.5% on 2026-12-14 (missed: set us/missed/t=UTHR/why, source, url); US TTWO (Take-Two Interactive Software) -9.4% on 2026-12-14 (missed: set us/missed/t=TTWO/why, source, url); US BMY (Bristol-Myers Squibb) -8.4% on 2026-12-14 (missed: set us/missed/t=BMY/why, source, url); US STLA (Stellantis) -8.1% on 2026-12-14 (missed: set us/missed/t=STLA/why, source, url); US ENTG (Entegris) -6.2% on 2026-12-14 (missed: set us/missed/t=ENTG/why, source, url); US QXO (QXO) -6.1% on 2026-12-14 (missed: set us/missed/t=QXO/why, source, url); US CRDO (Credo Technology Group Holding) +15.7% on 2026-12-17 (missed: set us/missed/t=CRDO/why, source, url); US ALAB (Astera Labs) +14.7% on 2026-12-17 (missed: set us/missed/t=ALAB/why, source, url); US SITM (SiTime) +13.9% on 2026-12-17 (missed: set us/missed/t=SITM/why, source, url); US ASTS (AST SpaceMobile) +12.8% on 2026-12-17 (missed: set us/missed/t=ASTS/why, source, url); US TEM (Tempus AI) +12.7% on 2026-12-17 (missed: set us/missed/t=TEM/why, source, url); US WSO.B (Watsco) -8.9% on 2026-12-17 (missed: set us/missed/t=WSO.B/why, source, url); US LEN (Lennar) -5.5% on 2026-12-17 (missed: set us/missed/t=LEN/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-17 (TradingView's closes; Mubasher's list refused), 192 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (200)
US: 2026-12-18, 844 companies
US week and month: US companies worth $10bn or more (844)
EGX30 heatmap: 2026-12-17, 31 members
US heatmap: 2026-12-18, 100 members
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
- Fri 18 Dec | آراب فاينانس | Lecico’s consolidated profits soar 144% YoY in H1 2024
  https://www.arabfinance.com/en/news/17432
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## NHPS -5.0%  National Housing for Professional Syndicates
- no headlines found
## ADCI -4.7%  Arab Pharmaceuticals
- no headlines found
## SMFR -3.8%  Samad Misr-EGYFERT
- Fri 18 Dec | Yahoo! Finance Canada | Samad Misr EGYFERT.S.A.E (SMFR.CA) Performance History
  https://ca.finance.yahoo.com/quote/SMFR.CA/performance/
- Fri 18 Dec | Yahoo! Finance Canada | Samad Misr EGYFERT.S.A.E (SMFR.CA) Company Profile & Facts - Yahoo Finance
  https://ca.finance.yahoo.com/quote/SMFR.CA/profile/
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
- Wed 16 Dec | آراب فاينانس | FRA nods to Gulf Canadian Real Estate’s nominal value split
  https://www.arabfinance.com/en/news/newdetails/fra-nods-to-gulf-canadian-real-estate-s-nominal-value-split
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## LCSW -7.6%  Lecico Egypt  (missed session 2026-12-13)
- Fri 18 Dec | آراب فاينانس | Lecico’s consolidated profits soar 144% YoY in H1 2024
  https://www.arabfinance.com/en/news/17432
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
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
- Fri 11 Dec | TradingView | Price to cash flow ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/price-cash-flow/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | EBITDA margin % of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/ebitda-margin/
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## INFI -5.0%  Ismailia National Food Industries  (missed session 2026-12-13)
- no headlines found
## VERT +5.4%  Vertika for Industry & Trade  (missed session 2026-12-14)
- no headlines found
## MLIC -8.6%  Misr Life Insurance  (missed session 2026-12-14)
- no headlines found
## OFH -7.8%  O B Financial Holding  (missed session 2026-12-14)
- Fri 18 Dec | Yahoo! Finance Canada | Extrafin S.R.L. (EFIN.VI) Insider Ownership & Holdings - Yahoo Finance
  https://ca.finance.yahoo.com/quote/EFIN.VI/insider-roster/
  (page: did not load (404))
## MBEG -7.6%  MB for Engineering & Contracting  (missed session 2026-12-14)
- no headlines found
## MPCI -7.2%  Memphis Pharmaceutical & Chemical Industries  (missed session 2026-12-14)
- no headlines found
## LKGP -7.2%  The Holding Company for Financial Investment - The Lakah Group  (missed session 2026-12-14)
- no headlines found

# US 2026-12-18
(then the movers of earlier sessions the desk did not cover: missed)
## QNT +16.2%  Quantinuum
- Sat 19 Dec | Investing.com India | Form 144 Quantinuum Inc. For: 19 December By Investing.com
  https://in.investing.com/news/stock-market-news/form-144-quantinuum-inc-for-19-december-93CH-5766327
  (page: did not load (403))
- Sat 19 Dec | The Globe and Mail | Why Quantinuum Stock Popped on Friday
  https://www.theglobeandmail.com/investing/markets/markets-news/motley/9357901/why-quantinuum-stock-popped-on-friday/
  > - The NSA warned of the quantum computer hacking threat in early December. - American bankers are already holding meetings to develop a response. - One bank -- JPMorgan -- hopes to have a solution ready by mid-2027.
- Fri 18 Dec | TOKENPOST | Quantinuum Shares Climb 16.24% as JPMorgan Sets Encryption Target
  https://www.tokenpost.com/news/investing/78622
  > Quantinuum shares rose 16.24% to close at $67.70 on Dec. 18, as JPMorgan Chase set a July 1, 2027, target for preparing parts of its systems for post-quantum encryption. Rigetti rose 13%, while IonQ gained between 9% and 11%.
- Fri 18 Dec | Crypto Briefing | Quantinuum stock jumps 16.2% after JPMorgan post-quantum encryption timeline
  https://cryptobriefing.com/quantinuum-stock-jumps-jpmorgan-post-quantum/
  > Shares closed at $67.70 as a Reuters report on JPMorgan's encryption deadline lifted quantum computing names across the board. Quantinuum shares closed up 16.24% at $67.70 on December 18, 2026, The Motley Fool reported.
## ANT +12.8%  Anthropic, PBC
- Sat 19 Dec | Yahoo! Finance Canada | Anthropic, PBC (ANT) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT/
  > - Previous Close  137.50 - Bid 144.03 x 600 - Ask 156.97 x 300 - Day's Range  136.10 - 155.99 - 52 Week Range  73.85 - 155.99 - Market Cap (intraday)  2.073T - Beta (5Y Monthly) -- - EPS (TTM)  -10.71 - Forward Dividend & Yield -- (0.00%)
- Fri 18 Dec | Yahoo! Finance Canada | Anthropic, PBC (ANT.SW) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT.SW/
  (page: did not load (404))
- Fri 18 Dec | Yahoo Finance UK | Anthropic, PBC (ANT) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/ANT/
  > - Previous close  137.50 - Bid 144.03 x 600 - Ask 156.97 x 300 - Day's range  136.10 - 155.99 - 52-week range  73.85 - 155.99 - Market cap (intra-day)  2.073T - Beta (5Y monthly) -- - EPS (TTM)  -10.71 - Forward dividend & yield -- (0.00%)
- Fri 18 Dec | TIKR.com | Every Fund “Has to Own Anthropic,” per Nomura’s Charlie McElligott. That’s a Crowded Trade Heading Into Its Lockups
  https://www.tikr.com/blog/every-fund-has-to-own-anthropic-per-nomuras-charlie-mcelligott-thats-a-crowded-trade-heading-into-its-lockups?
  > - Anthropic closed at a record $137.50 on Dec. 17, and Nomura’s Charlie McElligott says every fund manager has to own it. - JPMorgan estimates up to 15.2 billion shares come out of lockup by next November, more than 13 for every share index funds will have to buy.
## IONQ +11.1%  IonQ
- Sat 19 Dec | AD HOC NEWS | IonQ Rides Quantum Sector Wave as Overseas Deals Pile Up
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-rides-quantum-sector-wave-as-overseas-deals-pile-up/70688400
  > IonQ shares jumped 12% on Tradegate Friday, lifted by a broad recovery across quantum computing stocks. Rigetti, D-Wave and Quantinuum all advanced alongside the sector bellwether. On Wednesday, IonQ and the Indian Institute of Science signed a memorandum of understanding to establish a joint quantum computing center in India.
- Fri 18 Dec | MarketBeat | IonQ (NYSE:IONQ) Stock Price Up 11.4% - Should You Buy?
  https://www.marketbeat.com/instant-alerts/price-ionq-nyse-ionq-stock-price-up-114-should-you-buy-2026-12-18/
  > IonQ (NYSE:IONQ) Stock Price Up 11.4% - Should You Buy? - IonQ shares jumped 11.4% to about $36.82 in Friday midday trading, with volume 65% above its daily average amid a broader quantum-stock rally.
- Fri 18 Dec | Yahoo Finance | Why IonQ Quantum Stock Popped Today
  https://finance.yahoo.com/markets/stocks/articles/why-ionq-quantum-stock-popped-213906974.html
  > IonQ (NYSE:IONQ) stock soared in Friday trading, closing up 11.3% -- and you can thank Jamie Dimon for that. Reuters reported today that the JPMorgan CEO met with other banking CEOs earlier this month to discuss the threat posed by quantum computing to banks' most sensitive data.
- Fri 18 Dec | AD HOC NEWS | IonQ stock: UAE quantum-security collaboration announced
  https://www.ad-hoc-news.de/boerse/news/corporate-news/ionq-stock-uae-quantum-security-collaboration-announced/70687638
  > IonQ and the UAE Cyber Security Council have announced a strategic collaboration to explore quantum computing, networking, sensing and quantum-safe cybersecurity cooperation in the United Arab Emirates. Quantum Computing Report reported the announcement on Friday, December 18, 2026. The announcement extends IonQ's international activity in the Middle East and Asia-Pacific.
## RBRK +9.7%  Rubrik
- Sat 19 Dec | MarketBeat | Rubrik (NYSE:RBRK) Upgraded to Buy at Wall Street Zen
  https://www.marketbeat.com/instant-alerts/analyst-rubrik-nyse-rbrk-upgraded-to-buy-at-wall-street-zen-2026-12-19/
  > Rubrik (NYSE:RBRK) Upgraded to Buy at Wall Street Zen - Wall Street Zen upgraded Rubrik to Buy from Hold. Overall, 23 analysts rate the stock Buy and one rates it Hold; MarketBeat reports a Moderate Buy consensus and an average price target of $122.84.
- Fri 18 Dec | MarketBeat | Rubrik (NYSE:RBRK) Stock Price Up 9.4% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-rubrik-nyse-rbrk-stock-price-up-94-heres-why-2026-12-18/
  > Rubrik (NYSE:RBRK) Stock Price Up 9.4% - Here's Why - Rubrik shares rose 9.4% to about $130.98 on Friday, with trading volume 93% above its average.
- Fri 18 Dec | Investor's Business Daily | Market Shifts Gears With 3 Days Of Strength; Palantir, Cisco, Rubrik In Focus - Video
  https://www.investors.com/ibd-videos
  > Dec 18, 2026|05:35 PM ET|Alissa Coram, Mike Webster Alissa Coram and Mike Webster walk through Friday's market action with a discussion of key stocks to watch in Stock Market Today. Market Shifts Gears With 3 Days Of Strength; Palantir, Cisco, Rubrik In Focus Energy Stocks Face A Volatile 2027. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Fri 18 Dec | Yahoo Finance UK | Rubrik, Inc. (RBRK) latest stock news and headlines
  https://uk.finance.yahoo.com/quote/RBRK/news/
  (page: only 45 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## APP +9.2%  AppLovin
- Sat 19 Dec | AD HOC NEWS | AppLovin stock: Binding USD 1.5 billion Criteo bid targets EU growth
  https://www.ad-hoc-news.de/boerse/news/corporate-news/applovin-stock-binding-usd-1-5-billion-criteo-bid-targets-eu-growth/70688714
  > On December 16, AppLovin made a binding offer to acquire French advertising technology company Criteo for 27.50 US dollars per share in cash, valuing the target at about 1.5 billion US dollars.
- Sat 19 Dec | Quantisnow | S&P 500 wins a third day as AppLovin and comm stocks run and MU slips
  https://www.quantisnow.com/reports/2026-12-18/post-market
  (page: did not load (403))
- Fri 18 Dec | TIKR.com | AppLovin Soars 9%, Trade Desk Up 6% as Zacks Sees AI Stocks Showing “Encouraging Signs of Life”
  https://www.tikr.com/blog/applovin-soars-9-trade-desk-up-6-as-zacks-sees-ai-stocks-showing-encouraging-signs-of-life
  > - AppLovin jumped 9% today with no company news, as The Trade Desk, Unity Software and Arista Networks rose with a rebound in AI and ad-tech stocks. - AppLovin has the best numbers behind its bounce, with third-quarter revenue up 55% and net income up 72%.
- Fri 18 Dec | MLQ.ai | AppLovin completes its reincorporation from Delaware to Nevada
  https://mlq.ai/news/applovin-completes-its-move-from-delaware-to-nevada/
  (page: did not load (403))
## WSO.B -8.9%  Watsco
- Fri 18 Dec | Webull | Executive VP of Planning & Strategy Barry Logan Sold A Bunch Of Shares In Watsco
  https://www.webull.com/news/16108457909109760
- Thu 17 Dec | GuruFocus | Watsco (WSO) Stock: A Hidden Value Trap? Unpacking the Risks and Rewards
  https://www.gurufocus.com/news/9262737/watsco-wso-stock-a-hidden-value-trap-unpacking-the-risks-and-rewards
  (page: did not load (403))
- Thu 17 Dec | scanx.trade | Morgan Stanley raises Watsco price target to $405
  https://scanx.trade/stock-market-news/investment-ideas/morgan-stanley-raises-watsco-price-target-to-405/45252376
  > Morgan Stanley raises Watsco price target to $405 Morgan Stanley analyst Chris Snyder maintained an Equal-Weight rating on Watsco and raised the price target from $370 to $405, indicating a revised valuation.
- Thu 17 Dec | Yahoo! Finance Canada | Watsco, Inc. (WSO) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/ARGUS_4353_QuantitativeReport_1797379200000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## NKE -6.6%  NIKE
- Sat 19 Dec | CryptoRank | NIKE Tokenized Stock (Backpack Securities): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/nike-tokenized-stock-backpack-securities
  (page: did not load (403))
## MU -6.2%  Micron Technology
- Sat 19 Dec | Livemint | Micron shares crash 6% after Q1 results but US stock market rally extends to 3rd day: How Nvidia, AMD performed?
  https://www.livemint.com/market/stock-market-news/micron-shares-crash-6-after-q1-results-but-us-stock-market-rally-extends-to-3rd-day-how-nvidia-amd-performed-11797668605959.html
  > US Stock Markets: Wall Street extended its recovery for a third consecutive session on Friday, with the Dow Jones Industrial Average climbing more than 600 points and the Nasdaq Composite gaining nearly 2%. A broad-based advance in consumer discretionary, energy, consumer goods and traditional technology stocks lifted the market. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Sat 19 Dec | Reuters | Stocks close higher for third day but Micron weighs on chip rally
  https://www.reuters.com/business/us-stock-futures-dip-chip-rally-pauses-micron-nike-slide-after-results-2026-12-18/
  (page: did not load (401))
- Sat 19 Dec | The Business Times | US stocks close higher for third day but Micron weighs on chip rally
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
    Views: nothing to change.

## Fair value
- Changed since the last run: EMFD +40% -> +41% (high -> medium); PHAR -4% -> -3% (low -> medium); VALU new at -62%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 3.9, +109%), MASR (P/E 4.4, +94%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ORWE, EMFD, ENGC, MCQE, MTIE, MHOT, ZMID, AMIA, VALU, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 6 days, 2026-12-19. Open each story before using it.
## COMI  (8 leads)
- Sat 19 Dec | الأسبوع | بعائد 40% يُصرف مقدمًا.. أعلى شهادات ادخار بنك CIB بعد قرار تثبيت أسعار الفائدة
  https://www.elaosboa.com/3059672/
  > بعائد 40% يُصرف مقدمًا.. أعلى شهادات ادخار بنك CIB بعد قرار تثبيت أسعار الفائدة يواصل البنك التجاري الدولي CIB طرح شهادات ادخار (بريميم) بعائد شهري ثابت يبلغ 19% سنويا، وبأجل يمتد على ثلاث سنوات. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Fri 18 Dec | بوابة المصرف | أسهم البنوك بالبورصة.. QNB وCIB يقتنصان المكاسب و10 أسهم تتراجع في أسبوع
  https://www.almasraf.news/أسهم-البنوك-بالبورصة-qnb-وcib-يقتنصان-المكا/
  > انحصر اللون الأخضر في سهمي بنك قطر الوطني QNB مصر والبنك التجاري الدولي CIB، خلال تعاملات الأسبوع المنتهي في 17 ديسمبر 2026. وتكشف حسابات «بوابة المصرف» عن تراجع 10 أوراق مالية مصرفية، وارتفاع سهمين واستقرار سهم، من بين 13 ورقة توافرت لها أسعار مقارنة.
- Fri 18 Dec | بوابة المصرف | «تتويج»: بـ4.07 مليار جنيه.. «التجاري الدولي» يدخل تحالفًا تمويليًا دوليًا بقيادة البنك الأوروبي لإعادة الإعمار والتنمية
  https://www.almasraf.news/تتويج-بـ4-07-مليار-جنيه-التجاري-الدول/
  > في خطوة تعكس اتساع حضور البنك التجاري الدولي – مصر (CIB) في تمويل المشروعات الاستراتيجية الكبرى، تكشف قراءة بحثية خاصة بـ«بوابة المصرف»، بالتعاون مع منصتها البحثية المتخصصة «تتويج للدراسات المصرفية»، عن الأبعاد المصرفية والاقتصادية لمشاركة البنك بنحو 4.07 مليار جنيه في تحالف تمويلي دولي يقوده البنك الأوروبي لإعادة الإعمار والتنمية، لدعم دخول مصر عصر تخزين ...
- Fri 18 Dec | الجريدة العقارية | البنك التجاري الدولي CIB يتيح تقسيط المشتريات حتى 60 شهرًا عبر تطبيقه الإلكتروني
  https://www.aleqaria.com.eg/post/details/362446/البنك-التجاري-الدولي-cib-يتيح-تقسيط-المشتريات-حتى-60-شهرًا-عبر-تطبيقه-الإلكتروني
  > أعلن البنك التجاري الدولي مصر CIB إتاحة خدمة تقسيط المشتريات لحاملي بطاقاته الائتمانية، بقيمة تبدأ من أكثر من 500 جنيه، مع إمكانية توزيع المبلغ المستحق على فترات سداد تتراوح بين 3 أشهر وتصل إلى 60 شهرًا.
- Thu 17 Dec | بوابة المصرف | قطاع البنوك بالبورصة يرتفع 1.74%.. والتجاري الدولي يتصدر التداولات
  https://www.almasraf.news/قطاع-البنوك-بالبورصة-يكسر-موجة-الهبوط/
- Thu 17 Dec | بنكي | البنك التجاري الدوليCIB يتيح تقسيط المشتريات
  https://www.bankygate.com/204208
- Thu 17 Dec | Pioneers Misr | تنفيذ تحويلات على أسهم «التجاري الدولي» مقابل شهادات الإيداع الأجنبية بقيمة 622.68 ألف سهم
  https://pioneersmisr.com/125957/
- Thu 17 Dec | اخبارك نت | «التجاري الدولي» يشهد تحويل 622.7 ألف سهم إلى شهادات إيداع دولية خلال أسبوع | أموال الغد
  https://akhbarak.net/news/details/49613006/4/التجاري-الدولي-يشهد-تحويل-622-7-ألف-سهم-إلى-شهادات-إيداع-دولية-خلال-أسبوع-أموال-الغد
## TMGH  (8 leads)
- Fri 18 Dec | Daily Forex | التحليل الفني لسهم طلعت مصطفى: لماذا تصدر سهم طلعت مصطفى ارتفاعات الأسهم العقارية في البورصة المصرية اليوم؟
  https://arab.dailyforex.com/stocks-news/2026/12/التحليل-الفني-لسهم-طلعت-مصطفى-لماذا-تصدر-سهم-طلعت-مصطفى-ارتفاعات-الأسهم-العقارية-في-البورصة-المصرية-اليوم/252960
  > قاد سهم طلعت مصطفى موجة الصعود التي شهدها القطاع العقاري في ختام تعاملات جلسة الخميس 17/12/2026، ليحقق مكاسب يومية لافتة جذبت أنظار المستثمرين والمتداولين في السوق المصري. وأنهى السهم تداولاته عند مستوى 83.80 جنيه مصري مرتفعاً بمقدار 2.55 جنيه مصري، أي بنسبة صعود بلغت 3.14% مقارنة بإغلاق الجلسة السابقة البالغ 81.25 جنيه مصري.
- Fri 18 Dec | آراب فاينانس | طلعت مصطفى تتحول إلى الربحية في 3 شهور
  https://news.google.com/rss/articles/CBMiU0FVX3lxTE5qSkc3dzVGRmJSaWtWb3hzdzZaRDdDeXBhZ1pwZEV5NDlleXlyVE5ES1EzcDdiZkZfRDF4ODJraDdSV0R1U2FUOFlaRTFpWk1JYnQ0?oc=5
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | أصول مصر | طلعت مصطفى تقود ارتفاع الأسهم العقارية بالبورصة المصرية الخميس
  https://news.google.com/rss/articles/CBMiUkFVX3lxTE0wdE5qNlNYVGI3QkpJbklGbjFPcTVZSlRlS0dqc21VS0NWMlRFaHkxYkc2aTgtR2ctblBGS0RrTE9BLVdicFdGeUZ1RlBZazJqalE?oc=5
  > طلعت مصطفى تقود ارتفاع الأسهم العقارية بالبورصة المصرية الخميس غلب الارتفاع على أداء أسهم الشركات العقارية المدرجة بالبورصة المصرية في ختام تعاملات جلسة اليوم الخميس، إذ صعدت أسهم 5 شركات، مقابل تراجع 4 أسهم، فيما استقر سهم واحد دون تغيير.
- Thu 17 Dec | جريدة المال | مشروعات هشام طلعت مصطفى
  https://almalnews.com/tag/مشروعات-هشام-طلعت-مصطفى/1/
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | https://www.youlyou.com/ | البورصة المصرية تدرج اليوم عقودا مستقبلية جديدة على CIB وطلعت مصطفى و EGX30
  https://www.youlyou.com/120536
- Wed 16 Dec | AD HOC NEWS | Talaat Moustafa Group stock: TMG signs 10.73m Omani rial contract
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/talaat-moustafa-group-stock-tmg-signs-10-73m-omani-rial-contract/70680189
- Wed 16 Dec | Masrawy | طلعت مصطفى: مدارس التكنولوجيا التطبيقية نموذج متطور لدمج التكنولوجيا بالخبرات الصناعية والمناهج الت
  https://news.google.com/rss/articles/CBMimgVBVV95cUxPQWNha3QtY2pvdzNWTDNXQ3pUbTlKNXM3SWtmem5lMmpsQmRKUVJUb2tXb21XNFRaSkZaMVVBS0kwWVhYcElZdW9RcUJmc28yb2dhdG1aVnQ0TWw4a0dfMjQ0THV0NXZvOUQ3VlgzZVNUYWNpZml1MnhvU2M5T3VzOGdVcFBGSjFwWUp
- Wed 16 Dec | بوابة مولانا | طلعت مصطفى: مدارس التكنولوجيا التطبيقية تفتح مساراً جديداً للتعليم الفني
  https://mwlana.com/details/509729/
## ETEL  (8 leads)
- Sat 19 Dec | اليوم السابع | السويدي الأعلى تداولا بـ6 مليارات.. والمصرية للاتصالات سهمها زاد 8 جنيهات
  https://www.youm7.com/story/2026/12/19/السويدي-الأعلى-تداولا-بـ6-مليارات-والمصرية-للاتصالات-سهمها-زاد-8/7660124
  > تصدرت شركة السويدي إليكتريك قائمة الأسهم الأكثر تداولًا من حيث قيمة التداول بالسوق الرئيسي للبورصة المصرية، دون احتساب الصفقات، خلال جلسات الأسبوع الماضي، بعدما سجلت تداولات بقيمة 5.966 مليار جنيه، تمثل 18.8% من إجمالي قيم التداول للأسهم المدرجة بالقائمة، من خلال تداول 55.347 مليون ورقة مالية، وأغلق السهم عند مستوى 111 جنيهًا، متراجعًا بنسبة 2.63%.
- Fri 18 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات» تمد التقديم لبرنامج احتضان الشركات التكنولوجية الناشئة حتى 30 ديسمبر
  https://www.fintechgate.net/260508
  > فرص للشراكة والتوسع مع «WE» «المصرية للاتصالات» تمد التقديم لبرنامج احتضان الشركات التكنولوجية الناشئة حتى 30 ديسمبر أعلنت الشركة المصرية للاتصالات «WE»، من خلال مبادرة «WE Innovate»، مد مهلة التقديم لبرنامج احتضان الشركات التكنولوجية الناشئة «WE Innovate STAR» لمدة أسبوعين إضافيين، لينتهي استقبال طلبات الالتحاق في 30 ديسمبر 2026، بدلًا من 16 ديسمبر الجاري.
- Thu 17 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات» تتيح البنية التحتية للإنترنت فائق السرعة لـ1896 وحدة سكنية بالوادي الجديد
  https://www.fintechgate.net/260490
  > 722 عميلًا يستفيدون من المشروع «المصرية للاتصالات» تتيح البنية التحتية للإنترنت فائق السرعة لـ1896 وحدة سكنية بالوادي الجديد
- Thu 17 Dec | اليوم السابع | المصرية للاتصالات تنتهى من تحويل الشبكات النحاسية للألياف الضوئية بالوادى الجديد
  https://www.youm7.com/story/2026/12/17/المصرية-للاتصالات-تنتهى-من-تحويل-الشبكات-النحاسية-للألياف-الضوئية-بالوادى/7659262
  > انتهت الشركة المصرية للاتصالات من تنفيذ أعمال تحويل الشبكات النحاسية إلى شبكات الألياف الضوئية بمحافظة الوادي الجديد، لتصبح أول محافظة تستكمل هذه الأعمال ضمن المرحلة الأولى من المبادرة الرئاسية "حياة كريمة".
- Thu 17 Dec | Submarine Networks | Telecom Egypt Expands Sinai Subsea Mesh with Sharm El Sheikh–Ras Ghareb Cable Landings
  https://www.submarinenetworks.com/en/systems/asia-europe-africa/sharm-el-sheikh–ras-ghareb/telecom-egypt-expands-sinai-subsea-mesh-with-sharm-el-sheikh–ras-ghareb-cable-landings
- Wed 16 Dec | DNE Africa | Egypt mobile networks: WE fastest at 82Mbps in Q3
  https://africa.dailynewsegypt.com/egypt-mobile-networks-quality/
- Tue 15 Dec | اليوم السابع | الشهر العقاري يُطلق خدمات رقمية جديدة.. وزير العدل: مستمرون فى تطوير المنظومة.. لأول مرة الاستعلام عن العقود بتطبيق عقاراتى..وربط التوكيلات بـ 38 بنكا لمكافحة التزوير.. واستخدام 1500 منفذ من المصرية ل
  https://www.youm7.com/story/2026/12/15/الشهر-العقاري-يُطلق-خدمات-رقمية-جديدة-وزير-العدل-مستمرون-فى/7656839
- Tue 15 Dec | جريدة الدستور | أسعار باقات الإنترنت WE اليوم 15 ديسمبر 2026.. هل توجد زيادات جديدة؟
  https://news.google.com/rss/articles/CBMiREFVX3lxTE5nZ09nN2R6dVN0WTJBcXAzckNxTmxwZkxEYVA2Qkswam1hUk9LZlZLa2h0YlllejYzRlhrLXlVQmhGaV9p?oc=5
## PHDC  (8 leads)
- Thu 17 Dec | آراب فاينانس | Palm Hills to establish subsidiary in Abu Dhabi
  https://www.arabfinance.com/en/news/23131
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | آراب فاينانس | رئيس بالم هيلز: ندرس مشروعات عقارية جديدة بالشراكة مع جهاز مستقبل مصر
  https://www.arabfinance.com/ar/news/newdetails/ندرس-مشروعات-عقارية-جديدة
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | https://www.youlyou.com/ | بالم هيلز مستقر.. أسعار الأسهم القيادية بالبورصة المصرية اليوم 15 ديسمبر 2026
  https://www.youlyou.com/119008
  > 1- إي إف جي القابضة تتصدر الأسهم القيادية المرتفعة بالبورصة بنسبة 3.40% 2- الإسكندرية لتداول الحاويات تصعد 2.46% وابن سينا فارما ترتفع 2.73% 3- جهينة تتصدر الأسهم المتراجعة بنسبة 3.56% 4- جي بي كوربوريشن تهبط 2.90% وموبكو تتراجع 2.63% 5- سهم بالم هيلز يستقر عند 11 جنيها دون تغيير
## SWDY  (8 leads)
- Fri 18 Dec | مجلة البوصلة الاقتصادية | بقيمة تداول 5.9 مليار جنيه.. سهم السويدي إليكتريك أنشط الأسهم بالبورصة خلال الأسبوع
  https://alboslanews.com/أسواق-مال/بقيمة-تداول-59-مليار-جنيه-سهم-السويدي-إليكتريك-أنشط-الأسهم-بالبورصة-خلال-الأسبوع-432604
  > بقيمة تداول 5.9 مليار جنيه.. سهم السويدي إليكتريك أنشط الأسهم بالبورصة خلال الأسبوع الجمعة 18 ديسمبر 2026 -10:57 تصدر سهم السويدي إليكتريك المركز الأول في ترتيب الأسهم من حيث قيم التداول بدون الصفقات في البورصة المصرية خلال جلسات الأسبوع المنتهي، بقيمة تداول بلغت 5.9 مليار جنيه وبنسبة 18.8%، وبحجم تداول 55 مليون ورقة.
- Fri 18 Dec | وكالة الأنباء الجزائرية | Adjal discusses industrial expansion with Elsewedy Electric Algeria
  https://www.aps.dz/en/economy/industry-energy-mining/mxt3wbc0-adjal-discusses-industrial-expansion-with-elsewedy-electric-algeria
  (page: only 65 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 18 Dec | جريدة باور نيوز الاخبارية | السويدي إليكتريك PSP تحتفي بتحقيق 6 ملايين ساعة عمل آمنة في مشروع محطة "مرجان" للطاقة خلال اجتماع مراجعة الصحة والسلامة والبيئة لعام 2026
  https://powernews.cc/?p=296896
  > أعلنت شركة السويدي إليكتريك PSP عن تحقيق إنجاز تشغيلي بارز في مجال الصحة والسلامة والبيئة (HSE)، وذلك بوصول فريق مشروع محطة “مرجان” للطاقة (Murjan Power Plant) إلى 6 ملايين ساعة عمل آمنة دون تسجيل أي إصابات تؤدي إلى ضياع الوقت (LTIs)، في خطوة تعكس ترسّخ ثقافة السلامة والانضباط الهندسي عبر مواقع الشركة.
## ORAS  (8 leads)
- Thu 17 Dec | آراب فاينانس | نجيب ساويرس ينقل كامل حصته في أوراسكوم كونستراكشون إلى ناصف ساويرس
  https://www.arabfinance.com/ar/news/newdetails/نجيب-ساويرس-ينقل-كامل-حصته-في-أوراسكوم-كونستراكشون-إلى-ناصف-ساويرس
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | جريدة البورصة | "أوراسكوم كونستراكشون" تسلم مركز مجدي يعقوب العالمي للقلب بمدينة 6 أكتوبر
  https://alborsaanews.com/2026/12/16/2013906
  > يستهدف المركز استقبال أكثر من 120 ألف زيارة بالعيادات الخارجية وإجراء 12 ألف تدخل طبي للقلب سنويًا سجل المشروع 20 مليون ساعة عمل آمنة دون إصابات أدت إلى فقدان وقت العمل كشفت شركة أوراسكوم كونستراكشون، عن افتتاح وتسليم مركز مجدي يعقوب العالمي للقلب بمدينة السادس من أكتوبر.
- Wed 16 Dec | آراب فاينانس | Orascom Construction completes works at Magdi Yacoub Global Heart Centre
  https://www.arabfinance.com/en/news/newdetails/orascom-construction-completes-works-at-magdi-yacoub-centre
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (4 leads)
- Thu 17 Dec | مقالات نيوز - | تراجع 38 سهما من أسهم الشورت سيلينج في أول يوم وفوري تتصدر الرابحين بـ 4.92%
  https://ar.mqalat.nl/92763/
  > 1- تراجعت 38 سهما من الأسهم الـ80 المتاح عليها الشورت سيلينج في أول يوم لتطبيق الآلية بالبورصة المصرية مقابل ارتفاع 37 سهما واستقرار 5 أسهم 2- تصدر سهم فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية قائمة الأسهم الرابحة بنسبة ارتفاع 4.92% ليغلق عند 17.90 جنيه.
- Thu 17 Dec | مباشر | سعر سهم فوري لتكنولوجيا البنوك والمدفوعات الالكترونية ش.م.م - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/FWRY
  (page read: it never names the company, so probably not about it: skip)
- Wed 16 Dec | CNBC عربية | فوري المصرية تحصل على موافقة مبدئية بإضافة "التخصيم" لنشاطها
  https://www.cnbcarabia.com/158689
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 15 Dec | مباشر | الدعم والمقاومة لسهم فوري لتكنولوجيا البنوك والمدفوعات الالكترونية ش.م.م - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/FWRY/support-resistance
  (page: only 21 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ABUK  (4 leads)
- Tue 15 Dec | البشاير كوتش | تعادل مثير بين الجونة وأبو قير للأسمدة بهدف في الدقيقة 90+8
  https://www.elbashayer.coach/news/573550
  > حسم التعادل الإيجابي 1 – 1 مباراة الجونة أمام ضيفه أبو قير للأسمدة، في لقاء شهد إثارة حتى اللحظات الأخيرة بعدما أدرك الضيف التعادل في الدقيقة الأخيرة من عمر المباراة التي جمعتهما على ملعب خالد بشارة، ضمن منافسات الأسبوع الـ 11 من عمر مسابقة الدوري المصري للموسم الجاري 2026-2027.
- Tue 15 Dec | بوابة أخبار اليوم الإلكترونية | الجونة يتقدم على أبو قير للأسمدة في الشوط الأول
  https://akhbarelyom.com/news/newdetails/4923857/1/الجونة-يتقدم-على-أبو-قير-للأسمدة-في-الشو
  > انتهى الشوط الأول من مباراة الجونة وأبو قير للأسمدة، على ملعب خالد بشارة بمدينة الغردقة، ضمن منافسات الجولة الحادية عشرة من مسابقة الدوري المصري. تقدم الجونة على أبو قير للأسمدة، بهدف دون رد، أحرزه نور السيد عند الدقيقة 14 من زمن المباراة عن طريق ركلة جزاء نفذها بنجاح.
- Tue 15 Dec | اليوم السابع | الجونة يتقدم على أبو قير للأسمدة بهدف في الشوط الأول
  https://www.youm7.com/story/2026/12/15/الجونة-يتقدم-على-أبو-قير-للأسمدة-بهدف-في-الشوط-الأول/7656765
  > أنهى فريق الجونة الشوط الأول أمام ضيفه أبو قير للأسمدة، متقدما بهدف دون رد في المباراة التي تجمع الفريقين اليوم، على ملعب خالد بشارة، ضمن منافسات الأسبوع الحادي عشر من الدوري المصري.
## HRHO  (8 leads)
- Sat 19 Dec | CNN الاقتصادية | «هيرميس» و«شانيل» أمام منافسين غير متوقعين في الصين
  https://cnnbusinessarabic.com/sectors/1154733/هيرميس-وشانيل-أمام-منافسين-غير-متوقعين-في-الصين
  > «هيرميس» و«شانيل» أمام منافسين غير متوقعين في الصين تاريخ النشر: قبل ساعتين العلامات الصينية تزاحم «هيرميس» و«شانيل» في مراكز التسوق الفاخرة بالصين (شترستوك)
- Fri 18 Dec | تركيا اليوم | بعد حقيبة هيرميس بمليون ليرة.. أزمة جديدة تفجّر الغضب داخل A101 في تركيا
  https://www.turkeytodey.com/189852/بعد-حقيبة-هيرميس-بمليون-ليرة-أزمة-جديد/
  > عادت سلسلة متاجر A101 التركية إلى واجهة الاهتمام الإعلامي، لكن هذه المرة ليس بسبب أسعار منتجاتها اليومية، بل على خلفية مطالب عمالية أثارت جدلاً واسعاً، وذلك بعد الضجة التي صاحبت عرض حقيبة فاخرة من علامة هيرميس للبيع على موقعها الإلكتروني مقابل 1,249,000 ليرة تركية.
- Fri 18 Dec | موقع ليالينا | ماذا تفعل حقيبة هيرميس بيركين في كتالوج عرض سوبر ماركت تركي؟
  https://www.layalina.com/ماذا-تفعل-حقيبة-هيرميس-بيركين-في-كتالوج-عرض-سوبر-ماركت-تركي؟-902476.html
  (page: did not load (403))
## CLHO  (2 leads)
- Thu 17 Dec | آراب فاينانس | مستشفى كليوباترا تتعاون مع الذراع الطبية لفواز الحكير لإطلاق مستشفى في الرياض
  https://www.arabfinance.com/ar/news/13917
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | ad-hoc-news.de | Cleopatra Hospitals stock: Q3 net profit falls 6.3%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-q3-net-profit-falls-6-3-prozent/70669575
  > Cleopatra Hospitals Group's consolidated net profit fell 6.3 percent year over year to EGP 252.02 million in the third quarter of 2026, according to IntelliNews. The company released the results on December 7 for the quarter ended September 30. Quarterly revenue increased 38.79 percent year over year to EGP 2.69 billion. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
## JUFO  (8 leads)
- Fri 18 Dec | آراب فاينانس | سعر سهم جهينة للصناعات الغذائية (JUFO) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/jufo
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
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
- Wed 16 Dec | برس بي | الكبار اشتروا في جهينة 3 مرات وباعوا في التجاري الدولي مرتين في نفس الجلسة
  https://arabic.pressbee.net/show11179210.html?title=الكبار-اشتروا-في-جهينة-3-مرات-وباعوا-في-التجاري-الدولي-مرتين-في-ن
- Tue 15 Dec | أموال الغد | جهينة تضخ 1.3 مليار جنيه استثمارات جديدة في الآلات والمعدات
  https://amwalalghad.com/2026/12/15/جهينة-تضخ-1-3-مليار-جنيه-استثمارات-جديدة/
- Tue 15 Dec | Billionaires.Africa | Egyptian tycoon Safwan Thabet's Juhayna expands dairy farm with $32 million bank loan
  https://www.billionaires.africa/2026/12/15/egyptian-tycoon-safwan-thabets-juhayna-expands-dairy-farm-with-32-million-bank-loan/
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
  https://www.alboslanews.com/زراعة/إي-فاينانس-كارت-الفلاح-يدعم-ترشيد-الأسمدة-والمياه-ويحد-من-إهدار-مستلزمات-الإنتاج-الزراعي-432580
  > "إي فاينانس": كارت الفلاح يدعم ترشيد الأسمدة والمياه ويحد من إهدار مستلزمات الإنتاج الزراعي الجمعة 18 ديسمبر 2026 -10:45
- Thu 17 Dec | اخبارك نت | وزير التخطيط يبحث مع «إي فاينانس» تطوير تطبيق «شارك» والخريطة التفاعلية للمشروعات التنموية | أموال الغد
  https://akhbarak.net/news/details/49599740/4/وزير-التخطيط-يبحث-مع-إي-فاينانس-تطوير-تط
  > بحث وزير التخطيط والتنمية الاقتصادية أحمد رستم مع شركة «إي فاينانس» للاستثمارات المالية والرقمية، آليات التعاون لتطوير وتحديث بيانات تطبيق «شارك»، وتحديث الخريطة المكانية والتفاعلية للمشروعات التنموية، بما يتيح للمواطنين متابعة الاستثمارات العامة المنفذة ومواقعها وتكاليفها في مختلف المحافظات.
- Thu 17 Dec | آراب فاينانس | e-finance’s consolidated profits grow 68.1% YoY in 9 months
  https://www.arabfinance.com/en/news/9380
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EMFD  (2 leads)
- Fri 18 Dec | آراب فاينانس | سعر سهم إعمار مصر للتنمية (EMFD) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/emfd
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 16 Dec | الشرق بلومبرغ | معلومات وتحديثات إعمار مصر للتنمية
  https://asharqbusiness.com/stocks/security/EMFD:EC/emaar-misr-for-development-sae/
  > Emaar Misr for Development SAE التغير منذ بداية العام متوسط حجم التداول - 30 يوم موعد الإعلان عن الأرباح للفترة المنتهية في الربع الأول : 2027-06-03 عن إعمار مصر للتنمية تأسست شركة إعمار مصر للتنمية (إعمار مصر)، كشركة مساهمة مصرية في جمهورية مصر العربية، في 16 مارس عام 2005م.
## BQDC  (8 leads)
- Fri 18 Dec | مصريون في الكويت | أعلى شهادات الادخار في مصر 2026.. أسعار الفائدة بالبنك الأهلي وبنك مصر وبنك القاهرة بعد قرار المركزي
  https://egkw.com/أعلى-شهادات-الادخار-في-مصر-2026-أسعار-الفا/
  > تتصدر شهادات الادخار اهتمامات المواطنين مع نهاية عام 2026، في ظل حرص أصحاب المدخرات على اختيار الأوعية البنكية التي تحقق عوائد مرتفعة وتوفر دورية صرف مناسبة لاحتياجاتهم المالية، سواء يومياً أو شهرياً أو ربع سنوي أو سنوياً.
- Fri 18 Dec | نجوم مصرية | ودائع بنك مصر وبنك القاهرة: الأنواع والشروط وأسعار العائد | ديسمبر 2026
  https://www.ngmisr.com/finance/bank-misr-deposits-certificates-december-2026
  > آخر تحديث: 18 ديسمبر 2026. بعد قرار البنك المركزي المصري يوم 17 ديسمبر بتثبيت الفائدة عند 20% للإيداع و21% للإقراض، أعلن بنك مصر عن طرح أجل جديد لمدة عام على وديعة «فليكس بلس» بعائد يصل إلى 17.5% سنويًا يُصرف شهريًا، حسب شريحة العميل. ويقدّم بنك القاهرة بدوره ودائع بعوائد ومدد مختلفة. [Figures on the page: nine months; first half; one quarter. Check which one each figure is.]
- Fri 18 Dec | العين الإخبارية | شهادات ادخار بعوائد تصل إلى 20.50% من بنك القاهرة.. تعرف على التفاصيل
  https://al-ain.com/article/banque-du-caire-new-certificates-december-2026
  > في أعقاب قرار البنك المركزي المصري تثبيت أسعار الفائدة في آخر اجتماعاته خلال عام 2026، تتزايد المنافسة بين البنوك العاملة في السوق المصري على جذب مدخرات المواطنين، من خلال تقديم أوعية ادخارية بعوائد تنافسية ودوريات صرف متنوعة.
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
## AMOC  (1 leads)
- Thu 17 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - حركة السعر | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/price-movement
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (3 leads)
- Fri 18 Dec | آراب فاينانس | سيدي كرير للبتروكيماويات تعتمد الموازنة الاستثمارية بسعر متوقع للدولار 55 جنيه
  https://www.arabfinance.com/en/news/21217
  (page: only 14 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 17 Dec | آراب فاينانس | سيدي كرير للبتروكيماويات تدرس المشاركة في مشروع إنتاج الصوديوم سيانيد
  https://www.arabfinance.com/ar/news/19684
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | https://www.youlyou.com/ | القلعة وسيدبك وبالم هيلز تقود ارتفاعات الأسهم القيادية بالبورصة.. وإي إف جي تتراجع 4.7%
  https://www.youlyou.com/116384
  > 1- القلعة للاستثمارات المالية تتصدر ارتفاعات الأسهم القيادية بنسبة 8.47% إلى 5.76 جنيه 2- مجموعة إي إف جي القابضة تتصدر التراجعات بنسبة 4.7% إلى 25.16 جنيه 3- إي فاينانس تتراجع 4.07% وراية القابضة تهبط 3.10% 4- سهم القلعة يتصدر كميات التداول بنحو 168.8 مليون سهم 5- البنك التجاري الدولي يتراجع 0.56% وطلعت مصطفى تنخفض 1.83%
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
- Sat 19 Dec | The Globe and Mail | Prediction: $10,000 Invested in Apple Stock Today Will Be Worth This Much in 2031
  https://www.theglobeandmail.com/investing/markets/markets-news/Motley Fool/9361711/prediction-10-000-invested-in-apple-stock-today-will-be-worth-this-much-in-2031/
  > - Apple's new iPhone Duo sold out on its launch day. - Revenue is growing double digits, but management expects a lower gross margin as memory costs soar. - Apple has pricing power and can pass some price increases on to consumers.
- Sat 19 Dec | Yahoo Finance | 1 Major Red Flag for Apple Investors in 2027
  https://finance.yahoo.com/markets/stocks/articles/1-major-red-flag-apple-030002881.html
  > If you invested in Apple (NASDAQ:AAPL) during 2026, you're a pretty happy and satisfied investor. It's easily beating the major indexes after rising around 20% this year. However, the last week has seen a pretty steep sell-off, as its year-to-date performance was over 30% before the sell-off began.
- Fri 18 Dec | Yahoo Finance | Apple's Newest iPhone Could Kick Off a Big Upgrade Cycle. Is the Stock a Buy Before 2027?
  https://finance.yahoo.com/markets/stocks/articles/apples-newest-iphone-could-kick-233001892.html
  > Somewhere out there, a lot of iPhones are still doing their jobs on batteries that need a top-up by lunchtime. Those aging phones are a big part of why I'm paying attention to Apple (NASDAQ:AAPL) heading into 2027.
- Fri 18 Dec | Yahoo Finance | If Apple and Nvidia Traded at the Same P/E Valuation, This Is How Much Nvidia's Stock Would Be Worth
  https://finance.yahoo.com/markets/stocks/articles/apple-nvidia-traded-same-p-213202745.html
  > If Apple and Nvidia Traded at the Same P/E Valuation, This Is How Much Nvidia's Stock Would Be Worth Earlier this year, Apple (NASDAQ:AAPL) and Nvidia (NASDAQ:NVDA) were locked in a battle to be the largest in the world. The narrative around Apple stock has taken it completely in the opposite direction.
- Fri 18 Dec | Investing.com | Why is Apple stock rallying today?
  https://www.investing.com/news/stock-market-news/why-is-apple-stock-rallying-today-93CH-5095480
- Fri 18 Dec | TradingView | MoffettNathanson Flags Growing Risks for Apple Stock in 2027
  https://www.tradingview.com/news/gurufocus:bde304527094b:0-moffettnathanson-flags-growing-risks-for-apple-stock-in-2027/
- Fri 18 Dec | BeInCrypto | MU Stock Soars on New Apple Deal, but Options Price 8% Micron Earnings Swing
  https://beincrypto.com/micron-stock-apple-deal-earnings/
- Fri 18 Dec | Benzinga | What's Going On With Apple Stock Friday?
  https://www.benzinga.com/markets/tech/26/12/64299065/whats-going-on-with-apple-stock-friday-3
## MSFT  (8 leads)
- Fri 18 Dec | Investor's Business Daily | Microsoft Stock Named Top Large-Cap Pick For 2027
  https://www.investors.com/news/technology/microsoft-stock-named-top-large-cap-pick-for-2027/
  > Investment bank Morgan Stanley has named Microsoft (MSFT) as its "top pick" among large-cap enterprise software names for 2027. Microsoft stock rose on Friday amid a Santa Claus rally. Morgan Stanley analysts expect a "bumpy start" to the year for software stocks but see artificial intelligence tailwinds as 2027 progresses.
- Fri 18 Dec | International Business Times | Microsoft Shares Extend Rebound as Wall Street Names Stock a 2027 Favorite Despite Citi Target Cut
  https://mx.ibtimes.com/microsoft-shares-2027-favorite-7048
  > Microsoft shares rose more than 2% Friday, extending a rebound in major technology stocks even after a leading brokerage lowered its price target. The stock was up 2.28% at $449.20 by midday, adding to Thursday's rally, when shares gained about 4% as technology stocks led a broad market advance.
- Fri 18 Dec | Barron's | Microsoft, Palo Alto, and More Stocks That Can Survive the Next Wave of AI Selling
  https://www.barrons.com/articles/microsoft-stock-palo-alto-crowdstrike-ai-selling-7b9b92f7
  (page: did not load (401))
- Fri 18 Dec | GuruFocus | Citi Cuts Microsoft Stock Target to $650 but Remains Bullish
  https://www.gurufocus.com/news/9264439/citi-cuts-microsoft-stock-target-to-650-but-remains-bullish
  (page: did not load (403))
- Fri 18 Dec | TipRanks | Buy Microsoft Stock (MSFT) for Long-Term Growth, Says Citigroup
  https://www.tipranks.com/news/buy-microsoft-stock-msft-for-long-term-growth-says-citigroup
- Fri 18 Dec | The Globe and Mail | Neither MSFO nor MSFU Holds Microsoft the Way Most Investors Assume
  https://www.theglobeandmail.com/investing/markets/stocks/MSFT/pressreleases/9351560/neither-msfo-nor-msfu-holds-microsoft-the-way-most-investors-assume/
- Fri 18 Dec | Seeking Alpha | Microsoft faces near-term risk on M365 growth, but well-positioned for long term: Citi
  https://seekingalpha.com/news/4684433-microsoft-faces-near-term-risk-on-m365-growth-but-well-positioned-for-long-term-citi
- Fri 18 Dec | Seeking Alpha | Microsoft: A Strong Buy With A Particularly Attractive Risk-Reward Profile (Rating Upgrade)
  https://seekingalpha.com/article/4979007-microsoft-a-strong-buy-with-a-particularly-attractive-risk-reward-profile
## NVDA  (8 leads)
- Sat 19 Dec | The Motley Fool | Prediction: This Is What a $1,000 Investment in Nvidia Stock Will Be Worth by 2030
  https://www.fool.com/investing/2026/12/18/prediction-this-is-what-a-usd1-000-investment-in-nvidia-stock-will-be-worth-by-2030/
  > By Harsh Chauhan – - Nvidia is witnessing exponential growth in the physical AI and optical networking markets. - These end markets should drive outstanding growth in Nvidia's revenue and earnings, given multibillion-dollar revenue opportunities.
- Sat 19 Dec | Nasdaq | If You Had Invested $10,000 in Nvidia Stock 20 Years Ago, Here's How Much You'd Have Today
  https://www.nasdaq.com/articles/if-you-had-invested-10000-nvidia-stock-20-years-ago-heres-how-much-youd-have-today
  (page: did not load (TimeoutError))
- Sat 19 Dec | Barron's | Nvidia Stock’s Recovery Is an Uphill Battle
  https://www.barrons.com/articles/nvidia-stock-recovery-uphill-battle-0104c8a4
  (page: did not load (401))
- Fri 18 Dec | The Motley Fool | If Apple and Nvidia Traded at the Same P/E Valuation, This Is How Much Nvidia's Stock Would Be Worth
  https://www.fool.com/investing/2026/12/18/if-apple-and-nvidia-had-the-same-valuation-this-is-how-much-nvidia-s-stock-would-be-worth/
  > By Keithen Drury – - Nvidia's problems have caused its share price and its P/E valuation to tumble. Earlier this year, Apple (AAPL +2.75%) and Nvidia (NVDA +2.50%) were locked in a battle to be the largest in the world.
- Fri 18 Dec | Nasdaq | Here's How Much Nvidia Stock Could Be Worth by the End of 2027, According to Wall Street Analysts
  https://www.nasdaq.com/articles/heres-how-much-nvidia-stock-could-be-worth-end-2027-according-wall-street-analysts
- Fri 18 Dec | WSJ | See How Much Nvidia Stock Is Held by Members of Congress
  https://www.wsj.com/politics/policy/see-how-much-nvidia-stock-is-held-by-members-of-congress-fadcd9e0
- Fri 18 Dec | Barron's | Nvidia Stock’s 12% Lutnick Rally Looks Like Desperation
  https://www.barrons.com/articles/nvidia-stock-lutnick-chips-ai-e5ff0754
- Fri 18 Dec | The Motley Fool | TSMC’s November Revenue Surged Once Again. Is This a Signal to Buy Nvidia Stock?
  https://www.fool.com/investing/2026/12/18/tsmc-s-november-revenue-surged-once-again-is-this-a-signal-to-buy-nvidia-stock/
## AMZN  (8 leads)
- Sat 19 Dec | Yahoo! Finance Canada | Amazon.com, Inc. (AMZN) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/AMZN/
  > - Previous Close  259.43 - Bid 259.43 x 900 - Ask 265.00 x 100 - Day's Range  258.89 - 266.70 - 52 Week Range  196.00 - 287.20 - Market Cap (intraday)  2.859T - Beta (5Y Monthly) 1.46 - PE Ratio (TTM)  21.37 - EPS (TTM)  12.37 - Earnings Date (est.) Feb 4, 2027
- Sat 19 Dec | Mashable | The Pokémon TCG 30th Celebration Ultra-Premium Collection gets a price cut at Amazon: Shop for $374.99
  https://mashable.com/life/dec-14-pokemon-tcg-30th-celebration-ultra-premium-collection-deal
  > TL;DR: The Pokémon TCG 30th Celebration Ultra-Premium Collection is back in stock for $374.99 at Amazon. We're not looking for incredible deals on the Pokémon TCG 30th Celebration Ultra-Premium Collection. The latest Amazon deal qualifies. The Pokémon TCG 30th Celebration Ultra-Premium Collection is available to buy again on Amazon.
- Fri 18 Dec | WLBT | Amazon Web Services donates $500,000 to Canton Public School District
  https://www.wlbt.com/2026/12/18/amazon-web-services-donates-500000-canton-public-school-district/
  > (WLBT) - Amazon Web Services has donated $500,000 to the Canton Public School District. AWS cites workforce goal “If you look at the careers that we’re building here in Mississippi right now, these are jobs that these kids’ parents didn’t even imagine being here five years ago, 10 years ago.
## GOOGL  (8 leads)
- Sat 19 Dec | Investing.com | Grace Meng reports Alphabet buys, L3Harris stock sale
  https://www.investing.com/news/company-news/grace-meng-reports-alphabet-buys-l3harris-stock-sale-93CH-5096366
  (page: did not load (403))
- Sat 19 Dec | Seeking Alpha | Alphabet: Misconstrued, Unloved, And On Sale For Christmas
  https://seekingalpha.com/article/4979153-alphabet-misconstrued-unloved-and-on-sale-for-christmas
  (page: did not load (403))
- Sat 19 Dec | Investing.com | Grace Meng reports Alphabet buys and L3Harris stock sale
  https://www.investing.com/news/company-news/grace-meng-reports-alphabet-buys-and-l3harris-stock-sale-93CH-5096228
  (page: did not load (403))
## META  (8 leads)
- Fri 18 Dec | Coinpaper | Meta Stock Forecast: Advertising Growth Holds the Key to Its AI Strategy
  https://coinpaper.com/40755/meta-stock-forecast-advertising-growth-holds-the-key-to-its-ai-strategy
  > - Meta's advertising revenue increased 26% year-over-year to $63.06 billion in Q3 2026. - Quarterly capital expenditures reached $34.91 billion, pushing free cash flow into negative territory. - Meta's 2027 stock outlook depends on whether AI-driven advertising growth can offset rising infrastructure costs. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 18 Dec | CME Group | Meta Platforms
  https://www.cmegroup.com/markets/equities/single-stock/meta-platforms/overview
  (page: did not load (403))
- Fri 18 Dec | Yahoo Finance | Meta (META) Stock Looks Cheap Based On Future Cash Flow
  https://finance.yahoo.com/markets/stocks/articles/meta-meta-stock-looks-cheap-200727614.html
  > Meta Platforms has climbed sharply over the past few years, and with the stock last closing at US$703.80, the real question for you now is whether that price can be explained by the cash the business is expected to generate.
## TSLA  (8 leads)
- Fri 18 Dec | Barron's | Micron, Sandisk, Nvidia, CrowdStrike, Tesla, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/stock-movers-3e361d68
  (page: did not load (401))
- Fri 18 Dec | Seeking Alpha | Tesla And TSLL: Gravity Doesn't Apply Here (NASDAQ:TSLA)
  https://seekingalpha.com/article/4979089-tesla-and-tsll-gravity-doesnt-apply-here
  (page: did not load (403))
- Fri 18 Dec | Barron's | Tesla Cybercab Crash Is a Trillion-Dollar Issue
  https://www.barrons.com/articles/tesla-stock-price-cybercab-crash-2a544026
  (page: did not load (401))
- Fri 18 Dec | Yahoo Finance | Does Tesla (TSLA) Face A Bigger Robotaxi Setback After The Texas Crash?
  https://finance.yahoo.com/markets/stocks/articles/does-tesla-tsla-face-bigger-191341995.html
  > - Tesla (NasdaqGS:TSLA) paused its Cybercab robotaxi service in parts of Texas after a reported crash involving an autonomous vehicle. - State transportation officials said the incident triggered a temporary suspension order for new Cybercab rides while data is reviewed.
- Fri 18 Dec | Yahoo Finance | ‘No Demand… No Awareness’: Gary Black Has a Blunt Warning for Tesla Bulls Betting on Robotaxi
  https://finance.yahoo.com/markets/stocks/articles/no-demand-no-awareness-gary-183009993.html
- Fri 18 Dec | The Motley Fool | SpaceX and Tesla Just Called Off Their Merger. Here's What $10,000 in SpaceX Stock Could Be Worth by 2030.
  https://www.fool.com/investing/2026/12/18/spacex-and-tesla-just-called-off-their-merger-here-s-what-usd10-000-in-spacex-stock-could-be-worth-by-2030/
- Fri 18 Dec | Benzinga | What's Going On with Tesla Stock Friday?
  https://www.benzinga.com/trading-ideas/movers/26/12/64298567/whats-going-on-with-tesla-stock-friday-3
- Fri 18 Dec | Investor's Business Daily | Stock Market Stages Powerful Rebound; Oracle, Micron, Tesla In Focus: Weekly Review
  https://www.investors.com/news/stock-market-rebound-oracle-micron-tesla/
## JPM  (8 leads)
- Sat 19 Dec | TradingView | Key facts: MTU weighs possible Melrose offer; JPMorgan Chase discloses 4.47% position
  https://www.tradingview.com/news/tradingview:c9d0a35621467:0-key-facts-mtu-weighs-possible-melrose-offer-jpmorgan-chase-discloses-4-47-position/
  > Key facts: MTU weighs possible Melrose offer; JPMorgan Chase discloses 4.47% position Less than 1 min read - Is evaluating a possible offer for Melrose Industries, owner of GKN Aerospace; no specific proposal has been made, and MTU must announce its intention by 15 January 2027.
- Fri 18 Dec | The Globe and Mail | $140 Billion of Stock Buying Could Be Coming Before Year-End, JPMorgan Says
  https://www.theglobeandmail.com/investing/markets/stocks/C/pressreleases/9356637/140-billion-of-stock-buying-could-be-coming-before-year-end-jpmorgan-says/
  > $140 Billion of Stock Buying Could Be Coming Before Year-End, JPMorgan Says The S&P 500 rose 3.2% on Thursday, Dec. 17, its second-best session of 2026. That same day, JPMorgan Chase (NYSE:JPM) strategists raised their estimate of the buying that could follow.
- Fri 18 Dec | StreetInsider | Guarantor: JPMorgan Chase & Co.
  https://www.streetinsider.com/SEC+Filings/Form+424B2+JPMORGAN+CHASE+&amp;+CO/27495984.html
  (page: did not load (403))
## XOM  (8 leads)
- Fri 18 Dec | International Institute for Sustainable Development | ExxonMobil challenges the EU’s Net-Zero Industry Act – Investment Treaty News
  https://www.iisd.org/itn/2026/12/18/exxonmobil-challenges-the-eus-net-zero-industry-act/
  (page: did not load (403))
- Fri 18 Dec | MarketWatch | ExxonMobil Holdings Corp. stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/exxonmobil-holdings-corp-stock-outperforms-competitors-on-strong-trading-day-44957388-a0de675f38dc
  (page: did not load (401))
- Fri 18 Dec | Offshore Magazine | ExxonMobil turns once more to SLB OneSubsea for Longtail umbilicals
  https://www.offshore-mag.com/subsea/news/55426354/onesubsea-exxonmobil-turns-once-more-to-slb-onesubsea-for-longtail-umbilicals
  > ExxonMobil turns once more to SLB OneSubsea for Longtail umbilicals ExxonMobil awarded SLB OneSubsea a sixth consecutive Stabroek Block umbilical contract for the Longtail project offshore Guyana. - Guyana's deepwater growth: The 55-km umbilical contract signals continued investment in subsea infrastructure supporting ExxonMobil's Longtail development in the Stabroek Block.
- Fri 18 Dec | Bloomberg Tax | ExxonMobil Bid for Property Tax Hearing Gets Texas Justices’ Eye
  https://news.bloombergtax.com/daily-tax-report-state/exxonmobil-bid-for-property-tax-hearing-gets-texas-justices-eye
  > An ExxonMobil Holdings Corp. unit convinced the Texas Supreme Court to review a claim that the state administrative hearings office wrongly denied the company’s property tax appeal without an evidentiary hearing. Exxon Mobil Global Services appealed a Houston-area appraisal district’s assessments of computer equipment at its ...
- Fri 18 Dec | Quartz | ExxonMobil greenlights about $14 billion Papua LNG project, targeting 2031 startup
  https://qz.com/exxonmobil-papua-lng-final-investment-decision-121826
- Fri 18 Dec | Responsible Investor | ExxonMobil backs SEC move to shift shareholder process to state level
  https://www.responsible-investor.com/exxonmobil-backs-sec-move-to-shift-shareholder-process-to-state-level/
- Fri 18 Dec | Offshore Energy | ExxonMobil kicks off EPC work on $13.85 billion LNG project with award to JGC-Hyundai JV
  https://www.offshore-energy.biz/2026/12/18/exxonmobil-kicks-off-epc-work-on-dollar1385-billion-lng-project-with-award-to-jgc-hyundai-jv
- Fri 18 Dec | CNBC | ExxonMobil says first LNG from Papua New Guinea project expected by 2031
  https://www.cnbc.com/video/2026/12/18/exxonmobil-says-first-lng-from-pnm-project-expected-by-2031.html
## AVGO  (8 leads)
- Fri 18 Dec | Nasdaq | Should You Sell Broadcom Stock After a 20% Rally Since Its Earnings Report?
  https://www.nasdaq.com/articles/should-you-sell-broadcom-stock-after-20-rally-its-earnings-report
  (page: did not load (TimeoutError))
- Fri 18 Dec | Yahoo Finance | What Explains The Move In Broadcom Stock?
  https://finance.yahoo.com/markets/stocks/articles/explains-move-broadcom-stock-195051518.html
  > Today's big story: Congress Just Voted To Ban Chinese Cars. Tesla Has $21 Billion Riding On China's Answer Broadcom stock rose 7.9% on Thursday, December 17. The S&P 500 gained 3.2% that day.
- Fri 18 Dec | Yahoo Finance | Broadcom (AVGO) Stock May Be 28% Below Fair Value After Raised AI Outlook
  https://finance.yahoo.com/markets/stocks/articles/broadcom-avgo-stock-may-28-180933185.html
  > Broadcom has delivered very strong long term gains, yet with the stock around US$389 at the last close, the real issue for you is whether that market price lines up with the cash the business is expected to generate.
## BRK.B  (8 leads)
- Sat 19 Dec | Private Jet Card Comparisons | NetJets' owner Berkshire Hathaway ups Delta Air Lines stake again
  https://privatejetcardcomparisons.com/2026/12/19/netjets-owner-berkshire-hathaway-ups-delta-air-lines-stake-again/
  > Delta Air Lines owns 36% of Wheels Up, the fourth-largest U.S. charter/fractional operator; Berkshire Hathaway owns #1 NetJets. Berkshire Hathaway has increased its stake in Delta Air Lines again. Shares were purchased in multiple transactions at prices ranging from $79.08 to $80.05.
- Sat 19 Dec | GuruFocus | Berkshire Hathaway Adds Delta Air Lines (DAL) Stake
  https://www.gurufocus.com/news/9265140/berkshire-hathaway-adds-delta-air-lines-dal-stake
  (page: did not load (403))
- Sat 19 Dec | Investing.com | Berkshire Hathaway buys $308.4M in Delta Air Lines stock
  https://www.investing.com/news/insider-trading-news/berkshire-hathaway-buys-3084m-in-delta-air-lines-stock-93CH-5096068
  (page: did not load (403))
## WMT  (8 leads)
- Sat 19 Dec | CME Group | Walmart Futures - Calendar
  https://www.cmegroup.com/markets/equities/single-stock/walmart/calendar
  (page: did not load (403))
- Sat 19 Dec | Investing.com | Walmart executive sells $343,853 in company stock
  https://www.investing.com/news/insider-trading-news/walmart-executive-sells-343853-in-company-stock-93CH-5096190
  (page: did not load (403))
- Sat 19 Dec | Investing.com | Walmart CEO John Furner sells $1.56 million in company stock
  https://www.investing.com/news/insider-trading-news/walmart-ceo-john-furner-sells-156-million-in-company-stock-93CH-5096182
  (page: did not load (403))
## V  (8 leads)
- Sat 19 Dec | TIKR.com | BMO Raises Its Visa Target to $485. Is It Still Too Low?
  https://www.tikr.com/blog/bmo-raises-its-visa-target-to-485-is-it-still-too-low?ref=yahoofinance&tlnk=yf-261219-4h83282p&.tsrc=rss
  > - BMO Capital raised its Visa price target to $485 from $438 on Dec. 18 and kept its Outperform rating, and Truist raised its own target the same day. - BMO’s case rests on Visa’s core card network plus faster growth in services and commercial payments, and Mastercard’s latest quarter shows the whole industry growing.
- Fri 18 Dec | www.sharewise.com | Visa Inc. A: Buy by Truist Financial Co (Dec 18, 2026)
  https://www.sharewise.com/us/ratings/buy_Visa_Truist_Financial_Co__1797615025
  (page: only 41 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 18 Dec | Yahoo Finance | What Visa (V) Got for Roughly $2.4 Billion
  https://finance.yahoo.com/markets/stocks/articles/visa-v-got-roughly-2-223737107.html
  > We just published a list of the Hedge Funds' 10 Favorite Stocks Right Now and Visa Inc. (NYSE:V) ranked 8th on this list.
## ORCL  (8 leads)
- Sat 19 Dec | Trefis | 6 Green Days In A Row: Oracle Stock Is Up 25%
  https://www.trefis.com/stock/orcl/articles/636920/6-green-days-in-a-row-oracle-stock-is-up-25/2026-12-19
  > 6 Green Days In A Row: Oracle Stock Is Up 25% Shares of Oracle (ORCL) have closed higher in each of the last 6 sessions, a cumulative gain of 24.5%. That added about $72.8 billion to the company’s market value, which now stands at about $370.1 billion.
- Fri 18 Dec | Yahoo Finance | Oracle Stock Is Down Nearly 40% in 2026, but This Analyst Says It Is a Top Buy for the New Year
  https://finance.yahoo.com/markets/stocks/articles/oracle-stock-down-nearly-40-211311762.html
  > Oracle (ORCL) shares have been in a sharp downtrend since mid-2026 amidst mounting concerns about the economics of its aggressive artificial intelligence (AI) push. But Wells Fargo's Senior Analyst Michael Turrin remains optimistic on the cloud computing giant heading into 2027.
- Fri 18 Dec | Nasdaq | Why Oracle Stock Surged Over 20% This Week
  https://www.nasdaq.com/articles/why-oracle-stock-surged-over-20-week
  (page: did not load (TimeoutError))
## COST  (8 leads)
- Sat 19 Dec | BroBible | California Woman Makes Simple Request With Her Costco Pizza Order. Then The Cashier Says Something Bewildering: ‘They Were Just Lazy’
  https://brobible.com/culture/article/costco-food-court-pizza-aluminum-foil/
  > Where does Costco go when it runs out of supplies? One California woman was left scratching her head after making a simple request at the warehouse retailer’s food court, only to learn that employees had run out of aluminum foil. Costco Shopper Questions How The Food Court Restocks Its Inventory
- Sat 19 Dec | Yahoo Finance | Costco, Sam’s Club finally agree on key store policy
  https://finance.yahoo.com/small-business/articles/costco-sam-club-finally-agree-000000754.html
  > Costco and Sam's Club spend much of the year competing for shoppers. And each chain has a leg up over the other in some regard. Costco, for example, is known for its product quality and highly regarded Kirkland Signature brand. It also offers the convenience of curbside pickup, an option Costco has yet to embrace.
- Fri 18 Dec | Simply Wall St | Costco (COST) Stock Looks Overvalued On Its 101% Five Year Run
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/costco-cost-stock-looks-overvalued-on-its-101-five-year-run
  > Costco Wholesale has delivered strong multi year gains even as the share price has pulled back in recent weeks, which puts a spotlight on whether the current US$1,019.70 level is justified by the cash the business can generate over time.
- Fri 18 Dec | Yahoo Finance | Earnings Beat Tests The Costco Stock Case
  https://finance.yahoo.com/markets/stocks/articles/earnings-beat-tests-costco-stock-170943889.html
  > - Costco Wholesale reported fiscal Q1 2027 sales of US$74.36b and revenue of US$75.77b, with net income of US$2.51b and digital sales growth of 19.6% year over year.
- Fri 18 Dec | Yahoo Finance | Costco Just Paid Its Biggest Special Dividend Ever. History Says What the Stock Did After the Last 3.
  https://finance.yahoo.com/markets/stocks/articles/costco-just-paid-biggest-special-170513967.html
- Fri 18 Dec | Trefis | What Could Stall Costco Stock’s Run?
  https://www.trefis.com/stock/cost/articles/636730/what-could-stall-costco-stock-s-run/2026-12-18
- Fri 18 Dec | Yahoo | 19 Costco Items Smart Homeowners Should Stock Up On For Winter
  https://shopping.yahoo.com/home-garden/kitchen/articles/19-costco-items-smart-homeowners-140000020.html
- Fri 18 Dec | Yahoo Finance | Costco Stock Has One Thing Left To Prove
  https://finance.yahoo.com/markets/stocks/articles/costco-stock-one-thing-left-132957262.html
## NFLX  (8 leads)
- Sat 19 Dec | Chosunbiz | Netflix wins U.S. rights to 2030 and 2034 World Cups, sparking paywall backlash
  https://biz.chosun.com/en/en-sports/2026/12/19/PSDJET3MXJEO3MWAQOHZOETHTE/
  > To watch the World Cup in the United States, viewers will now have to subscribe to Netflix. Netflix reportedly invested as much as 3.1 billion pounds to secure the rights.
- Sat 19 Dec | Simply Wall St | Learn Why The Bull Case For Netflix (NFLX) Could Change Following World Cup Rights Deal
  https://simplywall.st/stocks/us/media/nasdaq-nflx/netflix/news/learn-why-the-bull-case-for-netflix-nflx-could-change-follow
  > - Netflix has agreed to pay about US$3.5b to secure exclusive U.S. English and Spanish broadcasting rights for the 2030 and 2034 men’s FIFA World Cups, with every match streamed live across all subscription tiers.
- Sat 19 Dec | Moomoo | $Netflix (NFLX.US)$
  https://www.moomoo.com/community/feed/netflix-nflx-us-117810701139974
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## INTC  (8 leads)
- Fri 18 Dec | Yahoo Finance | What Intel (INTC) Told UBS About Server Chip Demand
  https://finance.yahoo.com/markets/stocks/articles/intel-intc-told-ubs-server-223734376.html
  > We just published a list of the Hedge Funds' 10 Favorite Stocks Right Now and Intel Corporation (NASDAQ:INTC) ranked 7th on this list.
- Fri 18 Dec | Morningstar | Robbins LLP Urges INTC Stockholders to Contact the Firm for Information About the Intel Corporation Class Action Lawsuit
  https://www.morningstar.com/news/pr-newswire/20261218la24316/robbins-llp-urges-intc-stockholders-to-contact-the-firm-for-information-about-the-intel-corporation-class-action-lawsuit
  > Robbins LLP Urges INTC Stockholders to Contact the Firm for Information About the Intel Corporation Class Action Lawsuit
- Fri 18 Dec | TipRanks | Is Intel Undervalued? Intel Stock (NASDAQ:INTC) Slips
  https://www.tipranks.com/news/is-intel-undervalued-intel-stock-nasdaqintc-slips
  (page: did not load (403))
## LLY  (8 leads)
- Fri 18 Dec | Yahoo Finance | Is Eli Lilly the Next Nvidia? CIO Says Weight-Loss Opportunity Is ‘Just Getting Started’ as Morgan Stanley Sees 35% Upside
  https://finance.yahoo.com/markets/stocks/articles/eli-lilly-next-nvidia-cio-230004663.html
  > Benzinga and Yahoo Finance LLC may earn commission or revenue on some items through the links below. - Eli Lilly is being compared to Nvidia as one wealth manager sees its weight-loss drug opportunity as still in the early innings, despite the company's massive valuation.
- Fri 18 Dec | Yahoo Finance | Eli Lilly (LLY) Could Be 10% Undervalued As AI Research Deal Meets Valuation Gap
  https://finance.yahoo.com/healthcare/articles/eli-lilly-lly-could-10-221013302.html
  > Eli Lilly (LLY) has moved deeper into AI driven research, with Edison Scientific set to build custom scientific agents for the drugmaker's discovery work across molecule design and early stage development tasks.
- Fri 18 Dec | New York Post | Novo’s next-gen obesity drug approved by FDA in race with rival Eli Lilly
  https://nypost.com/2026/12/18/health/novo-gets-us-approval-for-next-gen-obesity-drug-in-race-with-eli-lilly/
  > Novo’s next-gen obesity drug approved by FDA in race with rival Eli Lilly 18, 2026, 3:13 p.m.
Read 81 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN.
