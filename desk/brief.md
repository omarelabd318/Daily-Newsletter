# Desk brief, Saturday, January 2, 2027

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-31 (17.69).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 133s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-17 SWDY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 57.8
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 55 stocks, k 16.6%, median P/E 9.6; cheapest ENGC +125%, AMOC +96%, MASR +90%; dearest MOIN -62%, BTFH -64%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). WARNING 2026-12-06-brent-below-100: due 2026-12-31 but its track cannot decide it: judge it by hand.
- **results**: ok in 55s (GitHub Actions). 
- **news**: ok in 145s (GitHub Actions). 
- **leads**: ok in 196s (GitHub Actions). 
- **sources**: english.mubasher.info: 46 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); home.treasury.gov: 1 failed, 0 needed a retry (fetch_rates.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 1 failed, 12 needed a retry (stock_news.py).

## Since the last desk (2026-12-31, closes as of 2026-12-30)
- EGX sessions to cover: 2026-12-31. Flows still missing for: 2026-12-31 (add each to desk/flows.json, with its links).
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 51,328.80 (+0.58%); EGX70 EWI 16,942.30 (-0.16%); USD/EGP 53.38 (-0.32%); Gold 21K 5,620.00 (+0.36%); Brent 90.33 (+7.13%); S&P 500 7,265.61 (-0.90%); Nasdaq 24,493.17 (-0.96%); Bitcoin 47,018.00 (-5.05%)
- Since the last desk's closes (2026-12-30): USD/EGP -0.92%; Gold 21K +0.45%; Brent +3.61%; S&P 500 -1.73%; Nasdaq -1.78%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): none.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - SWDY: No clear trend: 2.5% below its 50-day average and 9.0% above the 200-day; RSI 45, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX MIPH (Minapharm Pharmaceuticals) +11.5%; EGX INFI (Ismailia National Food Industries) +8.9%; EGX HBCO (Heibco for Commercial Investments & Real Estate Development) +6.6%; EGX MPCO (Mansourah Poultry) +6.5%; EGX VALU (U Consumer Finance) +6.2%; US FCX (Freeport-McMoRan) +12.5%; US FTAI (FTAI Aviation) -6.2%; US ANT (Anthropic, PBC) -5.7%; US FCX (Freeport-McMoRan) +12.5% on 2026-12-31 (missed: set us/missed/t=FCX/why, source, url); US FTAI (FTAI Aviation) -6.2% on 2026-12-31 (missed: set us/missed/t=FTAI/why, source, url); US ANT (Anthropic, PBC) -5.7% on 2026-12-31 (missed: set us/missed/t=ANT/why, source, url)

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-31 (TradingView's closes; Mubasher's list refused), 200 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (206)
US: 2027-01-01, 832 companies
US week and month: US companies worth $10bn or more (831)
EGX30 heatmap: 2026-12-31, 31 members
US heatmap: 2027-01-01, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-31
## MIPH +11.5%  Minapharm Pharmaceuticals
- no headlines found
## INFI +8.9%  Ismailia National Food Industries
- no headlines found
## HBCO +6.6%  Heibco for Commercial Investments & Real Estate Development
- no headlines found
## MPCO +6.5%  Mansourah Poultry
- no headlines found
## VALU +6.2%  U Consumer Finance
- no headlines found
## ARAB -4.5%  Arab Developers Holding
- no headlines found
## SPIN -4.0%  Alexandria Spinning & Weaving
- no headlines found
## ELEC -3.9%  Electro Cable Egypt
- no headlines found
## OIH -3.8%  Orascom Investment Holding
- no headlines found
## KABO -3.7%  El Nasr Clothing & Textiles
- no headlines found

# US 2027-01-01
(then the movers of earlier sessions the desk did not cover: missed)
## FCX +12.5%  Freeport-McMoRan
- Fri 01 Jan | JournalArta | Freeport-McMoRan (FCX) Stock Surges 12.53% as Copper Tariffs Reshape Supply Economics
  https://journalarta.com/en/2027/01/01/freeport-mcmoran-fcx-stock-surges-12-53-as-copper-tariffs-reshape-supply-economics/
  > Freeport-McMoRan (FCX) Stock Surges 12.53% as Copper Tariffs Reshape Supply Economics Freeport-McMoRan closed December 31 at $56.30 after a 12.53% surge on 3.18 times average volume. Freeport-McMoRan (FCX) stock’s 12.53% surge on December 31, 2026, may extend its near-term recovery if subsequent sessions sustain $56.30.
- Fri 01 Jan | The Globe and Mail | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://www.theglobeandmail.com/investing/markets/markets-news/motley/9500120/why-freeport-mcmoran-stock-crushed-it-on-thursday/
  > - The company is by far the largest American copper miner. - It's responsible for roughly 60% of all domestic production. Freeport-McMoRan (NYSE:FCX) stock closed out 2026 on quite a high note. It closed Thursday, the year's last trading session, more than 12% higher.
- Thu 31 Dec | Yahoo Finance | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://finance.yahoo.com/markets/stocks/articles/why-freeport-mcmoran-stock-crushed-235241157.html
  > Freeport-McMoRan (NYSE:FCX) stock closed out 2026 on quite a high note. Following President Trump's imposition of copper tariffs on foreign producers, the company's equity surged. It closed Thursday, the year's last trading session, more than 12% higher.
- Thu 31 Dec | The Motley Fool | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://www.fool.com/investing/2026/12/31/why-freeport-mcmoran-stock-crushed-it-on-thursday/
  > Freeport-McMoRan (FCX +12.53%) stock closed out 2026 on quite a high note. Following President Trump's imposition of copper tariffs on foreign producers, the company's equity surged. It closed Thursday, the year's last trading session, more than 12% higher.
## SCCO +4.5%  Southern Copper
- Sat 02 Jan | NewsBreak: Local News & Alerts | Freeport-McMoRan, Southern Copper Rally in Pre-Market as Trump Imposes 15% Tariff on Refined Copper Imports, Rate Set to Double in 2028 (UPDATED)
  https://www.newsbreak.com/benzinga-520061/5100398429544-trump-imposes-15-tariff-on-refined-copper-imports-rate-set-to-double-in-2028-freeport-mcmoran-southern-copper-rally-overnight
- Fri 01 Jan | Simply Wall St | What Southern Copper Stock's Refined Copper Tariff Means For Shareholders
  https://simplywall.st/stocks/us/materials/nyse-scco/southern-copper/news/what-southern-copper-stocks-refined-copper-tariff-means-for
- Fri 01 Jan | Yahoo Finance | Southern Copper Corporation (SCCO) is Attracting Investor Attention: Here is What You Should Know
  https://finance.yahoo.com/markets/stocks/articles/southern-copper-corporation-scco-attracting-130003512.html
- Thu 31 Dec | GuruFocus | Southern Copper (SCCO) Modestly Undervalued: Intrinsic Value
  https://www.gurufocus.com/news/9277159/southern-copper-scco-modestly-undervalued-intrinsic-value
## TECK +4.3%  Teck Resources Limited
- Thu 31 Dec | 재경일보 | Teck Resources Shares Rise More Than Four Per Cent in Toronto
  https://news.jkn.co.kr/editions/english/post/1217799
- Thu 31 Dec | AD HOC NEWS | Teck Resources stock gains after US sets copper import tariffs
  https://www.ad-hoc-news.de/boerse/news/corporate-news/teck-resources-stock-gains-after-us-sets-copper-import-tariffs/70714422
- Wed 30 Dec | Seeking Alpha | Teck Resources: No Discount Left For China or Chile (NYSE:TECK)
  https://seekingalpha.com/article/4981170-teck-resources-no-discount-left-for-china-or-chile
## BG +3.7%  Bunge Global SA
- Thu 31 Dec | GuruFocus | Bunge Global (BG) Modestly Undervalued: Intrinsic Value Analysis
  https://www.gurufocus.com/news/9277135/bunge-global-bg-modestly-undervalued-intrinsic-value-analysis
- Thu 31 Dec | GuruFocus | Bunge Global (BG) Jumps 3.7%, GF Score 78/100
  https://www.gurufocus.com/news/9277110/bunge-global-bg-jumps-37-gf-score-78100
- Thu 31 Dec | MarketWatch | Bunge Global S.A. stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/bunge-global-s-a-stock-outperforms-competitors-on-strong-trading-day-89cd5d02-674eb761cc95
- Thu 31 Dec | NewsBreak: Local News & Alerts | This Bunge Global Analyst Begins Coverage On A Bullish Note; Here Are Top 5 Initiations For Thursday
  https://www.newsbreak.com/benzinga-520061/5100774048188-this-bunge-global-analyst-begins-coverage-on-a-bullish-note-here-are-top-5-initiations-for-thursday
## CHRW +3.3%  C.H. Robinson Worldwide
- Fri 01 Jan | The Cryptonomist | C.H. Robinson stock gains 3.31% to $150.23 at close
  https://en.cryptonomist.ch/2027/01/01/c-h-robinson-stock-resistance/
- Fri 01 Jan | Yahoo Finance | C.H. Robinson Worldwide, Inc. (CHRW) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P000000YD_AnalystReport_1798764869000
- Thu 31 Dec | GuruFocus | C.H. Robinson Worldwide (CHRW) Jumps 3.3%, GF Score 77/100
  https://www.gurufocus.com/news/9277111/ch-robinson-worldwide-chrw-jumps-33-gf-score-77100
- Thu 31 Dec | Yahoo Finance | C.H. Robinson Worldwide (CHRW) Flags Higher Insurance Costs, Is Its 19% Undervalued View Still Convincing?
  https://finance.yahoo.com/markets/stocks/articles/c-h-robinson-worldwide-chrw-210812249.html
## FTAI -6.2%  FTAI Aviation
- Fri 01 Jan | Stock Traders Daily | FTAI Breaks Below $167.35 Support
  https://news.stocktradersdaily.com/news_release/52/FTAI_Movement_as_an_Input_in_Quant_Signal_Sets_010127014201_1798785722.html
  > Long Term Observation for FTAI Aviation Ltd. (FTAI) as of December 31, 2026 Long Term support at 167.35 was the most recent boundary tested and is holding. Since reclaiming, price has moved 13.99 points higher toward resistance at 198.73.
- Thu 31 Dec | GuruFocus | FTAI Aviation (FTAI) Falls 6.2%, GF Score 90/100
  https://www.gurufocus.com/news/9277109/ftai-aviation-ftai-falls-62-gf-score-90100
  (page: did not load (403))
- Thu 31 Dec | Quiver Quantitative | FTAI Aviation Slides 6.2% as Investors Weigh Recent Financing and Profit-Taking
  https://www.quiverquant.com/news/FTAI+Aviation+Slides+6.2%+as+Investors+Weigh+Recent+Financing+and+Profit-Taking
  > (FTAI) is down 6.2% today. Here is some analysis on what might have caused this price movement. This could be because investors are taking profits after a strong run and reassessing valuation, while also weighing FTAI’s recent debt financing and the execution risk tied to its long-term growth targets.
- Thu 31 Dec | Barron's | U.S. Indexes Decreased Thursday; FTAI Aviation Posted Biggest Loss
  https://www.barrons.com/articles/u-s-indexes-decreased-thursday-ftai-aviation-posted-biggest-loss-e6ababd1
  (page: did not load (401))
## ANT -5.7%  Anthropic, PBC
- Fri 01 Jan | Yahoo Finance Singapore | Anthropic, PBC (ANT) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/ANT/
  > - Previous close  153.37 - Bid 141.38 x 100 - Ask 144.48 x 300 - Day's range  141.97 - 152.84 - 52-week range  73.85 - 161.87 - Market cap (intra-day)  1.934T - Beta (5Y monthly) -- - EPS (TTM)  -9.49 - Forward dividend & yield -- (0.00%)
- Fri 01 Jan | Benzinga | Anthropic, Micron, Palo Alto Networks and More: 5 Stocks Investors Couldn't Stop Buzzing About This Week
  https://www.benzinga.com/markets/equities/26/01/64547885/anthropic-micron-palo-alto-networks-and-more-5-stocks-investors-couldnt-stop-buzzing-about-this-week
  (page: did not load (403))
- Thu 31 Dec | Yahoo! Finance Canada | Anthropic, PBC Class A Common Stock (ANT) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT/
  > - Previous Close  153.37 - Bid 141.38 x 100 - Ask 144.48 x 300 - Day's Range  141.97 - 152.84 - 52 Week Range  73.85 - 161.87 - Market Cap (intraday)  1.934T - Beta (5Y Monthly) -- - EPS (TTM)  -9.49 - Forward Dividend & Yield -- (0.00%)
- Wed 30 Dec | Yahoo! Finance Canada | Anthropic, PBC (ANT.SW) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT.SW/
  (page: did not load (404))
## SYM -4.4%  Symbotic
- Fri 01 Jan | MoneyWeek | Symbotic has a wide moat and profit-making robots – should you invest?
  https://moneyweek.com/investments/tech-stocks/symbotic-has-a-wide-moat-and-profit-making-robots
- Thu 31 Dec | GuruFocus | Symbotic (SYM): Value Trap or Bargain?
  https://www.gurufocus.com/news/9277204/symbotic-sym-value-trap-or-bargain
- Thu 31 Dec | GuruFocus | Symbotic (SYM) Down 4.4%: GF Value $53.53 vs $30.72
  https://www.gurufocus.com/news/9277158/symbotic-sym-down-44-gf-value-5353-vs-3072
- Thu 31 Dec | Traders Union | Symbotic stock falls nearly 5% as shares close well below key moving averages
  https://tradersunion.com/news/stocks/show/4925488-symbotic-slides-4-67percent-today/
## IONQ -4.2%  IonQ
- Sat 02 Jan | AD HOC NEWS | IonQ's 2027 Outlook Hinges on Earnings Report as Korean Production Plans Take Shape
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-s-2027-outlook-hinges-on-earnings-report-as-korean-production-plans-take-shape/70718350
- Fri 01 Jan | Simply Wall St | Can IonQ (IONQ) Trade At A Premium With $1.2B Backlog?
  https://simplywall.st/stocks/us/semiconductors/nyse-ionq/ionq/news/can-ionq-ionq-trade-at-a-premium-with-12b-backlog
- Fri 01 Jan | Yahoo Finance | Prediction: A $1,000 Investment in IonQ Today Will Be Worth This Much by the End of 2027 (In a Best-Case Scenario)
  https://finance.yahoo.com/markets/stocks/articles/prediction-1-000-investment-ionq-213501571.html
- Fri 01 Jan | AOL.co.uk | Prediction: A $1,000 Investment in IonQ Today Will Be Worth This Much by the End of 2027 (In a Best-Case Scenario)
  https://www.aol.co.uk/articles/prediction-1-000-investment-ionq-213501000.html
## UAL -4.2%  United Airlines Holdings
- Fri 01 Jan | 재경일보 | United Airlines Holdings Shares Decline Amid Broad Market Volatility
  https://news.jkn.co.kr/editions/english/post/1220674
- Thu 31 Dec | GuruFocus | UAL Fairly Valued at $107.5: Is United Airlines a Buy?
  https://www.gurufocus.com/news/9277146/ual-fairly-valued-at-1075-is-united-airlines-a-buy
- Thu 31 Dec | GuruFocus | Is United Airlines Holdings (UAL) a Bargain After 4.2% Drop?
  https://www.gurufocus.com/news/9277105/is-united-airlines-holdings-ual-a-bargain-after-42-drop
- Thu 31 Dec | MarketWatch | United Airlines Holdings Inc. stock underperforms Thursday when compared to competitors
  https://www.marketwatch.com/data-news/united-airlines-holdings-inc-stock-underperforms-thursday-when-compared-to-competitors-70736d73-8d71630fbfbe
## FCX +12.5%  Freeport-McMoRan  (missed session 2026-12-31)
- Fri 01 Jan | JournalArta | Freeport-McMoRan (FCX) Stock Surges 12.53% as Copper Tariffs Reshape Supply Economics
  https://journalarta.com/en/2027/01/01/freeport-mcmoran-fcx-stock-surges-12-53-as-copper-tariffs-reshape-supply-economics/
  > Freeport-McMoRan (FCX) Stock Surges 12.53% as Copper Tariffs Reshape Supply Economics Freeport-McMoRan closed December 31 at $56.30 after a 12.53% surge on 3.18 times average volume. Freeport-McMoRan (FCX) stock’s 12.53% surge on December 31, 2026, may extend its near-term recovery if subsequent sessions sustain $56.30.
- Fri 01 Jan | The Globe and Mail | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://www.theglobeandmail.com/investing/markets/markets-news/motley/9500120/why-freeport-mcmoran-stock-crushed-it-on-thursday/
  > - The company is by far the largest American copper miner. - It's responsible for roughly 60% of all domestic production. Freeport-McMoRan (NYSE:FCX) stock closed out 2026 on quite a high note. It closed Thursday, the year's last trading session, more than 12% higher.
- Thu 31 Dec | Yahoo Finance | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://finance.yahoo.com/markets/stocks/articles/why-freeport-mcmoran-stock-crushed-235241157.html
  > Freeport-McMoRan (NYSE:FCX) stock closed out 2026 on quite a high note. Following President Trump's imposition of copper tariffs on foreign producers, the company's equity surged. It closed Thursday, the year's last trading session, more than 12% higher.
- Thu 31 Dec | The Motley Fool | Why Freeport-McMoRan Stock Crushed it on Thursday
  https://www.fool.com/investing/2026/12/31/why-freeport-mcmoran-stock-crushed-it-on-thursday/
  > Freeport-McMoRan (FCX +12.53%) stock closed out 2026 on quite a high note. Following President Trump's imposition of copper tariffs on foreign producers, the company's equity surged. It closed Thursday, the year's last trading session, more than 12% higher.
## FTAI -6.2%  FTAI Aviation  (missed session 2026-12-31)
- Fri 01 Jan | Stock Traders Daily | FTAI Breaks Below $167.35 Support
  https://news.stocktradersdaily.com/news_release/52/FTAI_Movement_as_an_Input_in_Quant_Signal_Sets_010127014201_1798785722.html
  > Long Term Observation for FTAI Aviation Ltd. (FTAI) as of December 31, 2026 Long Term support at 167.35 was the most recent boundary tested and is holding. Since reclaiming, price has moved 13.99 points higher toward resistance at 198.73.
- Thu 31 Dec | GuruFocus | FTAI Aviation (FTAI) Falls 6.2%, GF Score 90/100
  https://www.gurufocus.com/news/9277109/ftai-aviation-ftai-falls-62-gf-score-90100
  (page: did not load (403))
- Thu 31 Dec | Quiver Quantitative | FTAI Aviation Slides 6.2% as Investors Weigh Recent Financing and Profit-Taking
  https://www.quiverquant.com/news/FTAI+Aviation+Slides+6.2%+as+Investors+Weigh+Recent+Financing+and+Profit-Taking
  > (FTAI) is down 6.2% today. Here is some analysis on what might have caused this price movement. This could be because investors are taking profits after a strong run and reassessing valuation, while also weighing FTAI’s recent debt financing and the execution risk tied to its long-term growth targets.
- Thu 31 Dec | Barron's | U.S. Indexes Decreased Thursday; FTAI Aviation Posted Biggest Loss
  https://www.barrons.com/articles/u-s-indexes-decreased-thursday-ftai-aviation-posted-biggest-loss-e6ababd1
  (page: did not load (401))
## ANT -5.7%  Anthropic, PBC  (missed session 2026-12-31)
- Fri 01 Jan | Yahoo Finance Singapore | Anthropic, PBC (ANT) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/ANT/
  > - Previous close  153.37 - Bid 141.38 x 100 - Ask 144.48 x 300 - Day's range  141.97 - 152.84 - 52-week range  73.85 - 161.87 - Market cap (intra-day)  1.934T - Beta (5Y monthly) -- - EPS (TTM)  -9.49 - Forward dividend & yield -- (0.00%)
- Fri 01 Jan | Benzinga | Anthropic, Micron, Palo Alto Networks and More: 5 Stocks Investors Couldn't Stop Buzzing About This Week
  https://www.benzinga.com/markets/equities/26/01/64547885/anthropic-micron-palo-alto-networks-and-more-5-stocks-investors-couldnt-stop-buzzing-about-this-week
  (page: did not load (403))
- Thu 31 Dec | Yahoo! Finance Canada | Anthropic, PBC Class A Common Stock (ANT) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT/
  > - Previous Close  153.37 - Bid 141.38 x 100 - Ask 144.48 x 300 - Day's Range  141.97 - 152.84 - 52 Week Range  73.85 - 161.87 - Market Cap (intraday)  1.934T - Beta (5Y Monthly) -- - EPS (TTM)  -9.49 - Forward Dividend & Yield -- (0.00%)
- Wed 30 Dec | Yahoo! Finance Canada | Anthropic, PBC (ANT.SW) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT.SW/
  (page: did not load (404))
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2027-01-06 JPM dividend
- 2027-01-08 ORCL dividend

## Views
- due 2026-12-31: Brent stays below $100 through December 31 (open)
- judged wrong with no lesson yet: The Nasdaq trails the Dow through December 31  <- write its `lesson`
- judged wrong with no lesson yet: Palm Hills eases to EGP 10.20–10.80 by end of December  <- write its `lesson`
    WARNING 2026-12-06-brent-below-100: due 2026-12-31 but its track cannot decide it: judge it by hand.

## Fair value
- Changed since the last run: EGAL +35% -> +30% (high -> medium).
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.0, +125%), AMOC (P/E 4.2, +96%), MASR (P/E 4.6, +90%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN, AMOC.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, ADIB, MCQE, MTIE, PRDC, ZMID, MHOT, AMIA, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2027-01-02. Open each story before using it.
## COMI  (8 leads)
- Sat 02 Jan | بوابة المصرف | صافي أرباح البنك التجاري الدولي
  https://www.almasraf.news/tag/صافي-أرباح-البنك-التجاري-الدولي/
  (page: only 25 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 02 Jan | بنكي | شهادات البنك التجاري الدولي-CIB
  https://www.bankygate.com/Keyword/96914
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 02 Jan | بنكي | أسعار الفائدة على شهادات البنك التجاري الدولي CIB لعام 2027
  https://www.bankygate.com/204816
  > يقدم البنك التجاري الدولي CIB مجموعة متنوعة من شهادات الادخار بالجنيه المصري والعملات الأجنبية، بمدد ودوريات صرف مختلفة، بما يتيح للعملاء اختيار الشهادة المناسبة لاحتياجاتهم الادخارية، سواء من خلال الحصول على عائد ثابت أو متغير.
## TMGH  (2 leads)
- Thu 31 Dec | جريدة المال | استثمارات هشام طلعت مصطفى
  https://almalnews.com/tag/استثمارات-هشام-طلعت-مصطفى/1/
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | مباشر | سعر سهم مجموعة طلعت مصطفى القابضة - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/TMGH
  (page: did not load (403))
## ETEL  (8 leads)
- Sat 02 Jan | مصر الآن | المصرية للاتصالات تتيح شراء وتفعيل شريحة eSIM للمصريين بالخارج عبر تطبيق My WE
  https://misrelaan.com/article/149184/المصرية-للاتصالات-تتيح-شراء-وتفعيل-شريحة
  > المصرية للاتصالات تتيح شراء وتفعيل شريحة eSIM للمصريين بالخارج عبر تطبيق My WE أتاحت الشركة المصرية للاتصالات «WE» خدمة شراء وتفعيل شرائح الاتصال الإلكترونية eSIM من خلال تطبيق My WE، بما يتيح للمستخدمين المصريين بالخارج، الحصول على شريحة إلكترونية وتفعيلها بسهولة، مع إمكانية استبدال الشريحة الحالية والاحتفاظ بنفس رقم الهاتف ولفترة محدودة.
- Sat 02 Jan | جريدة كابيتال | المصرية للاتصالات تتيح شراء وتفعيل شريحة eSIM عبر تطبيق My WE في الخارج
  https://capitalnewseg.com/273049/
  (page: did not load (403))
- Fri 01 Jan | الحق والضلال | خدمة مجانية من المصرية للاتصالات للمسافرين.. استخدام تطبيقات 10 بنوك دون استهلاك باقة الإنترنت
  https://www.christian-dogma.com/2309954
  > خدمة مجانية من المصرية للاتصالات للمسافرين.. استخدام تطبيقات 10 بنوك دون استهلاك باقة الإنترنت
## PHDC  (4 leads)
- Fri 01 Jan | خليج نيوز | الأهلي يتفوق على المقاولون بسبعة أهداف وزد تتأهل على حساب بالم هيلز في كأس مصر للسيدات
  https://www.5lejnews.com/mix/373481/الأهلي-يتفوق-على-المقاولون-بسبعة-أهدا/
  > الأهلي يتفوق على المقاولون بسبعة أهداف وزد تتأهل على حساب بالم هيلز في كأس مصر للسيدات تأهلت فرق الأهلي ومسار وزد إلى نصف نهائي كأس مصر للكرة النسائية لموسم 2026-2027 بعد منافسات مثيرة في ربع النهائي.
- Fri 01 Jan | البوابة نيوز | الأهلي يكتسح المقاولون بسباعية وزد يتأهل على حساب بالم هيلز في كأس مصر للسيدات
  https://www.albawabhnews.com/5455820
  (page: did not load (403))
- Thu 31 Dec | مباشر | بالم هيلز للتعمير ش م م (PHDC) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/PHDC/profile/reports
  (page: did not load (403))
## SWDY  (4 leads)
- Sat 02 Jan | آراب فاينانس | السويدي إليكتريك تعرض إنشاء منطقة صناعية جديدة في غرب القاهرة | آراب فاينانس
  https://www.arabfinance.com/ar/news/newdetails/مصر-توقع-7-اتفاقيات-كبرى-لإنتاج-الهيدروجين-الأخضر-بقيمة-40-مليار-دولار?id=601
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 01 Jan | جريدة باور نيوز الاخبارية | السويدي إليكتريك الجزائر.. 20 عاماً من التوسع الصناعي وشراكة استراتيجية مع سونلغاز واستثمارات بمليارات الدولارات لاقتحام أسواق السيارات والطاقة في أفريقيا
  https://powernews.cc/?p=298199
  > على مدار نحو عقدين من العمل في السوق الجزائرية، نجحت مجموعة السويدي إليكتريك المصرية في بناء واحدة من أبرز القواعد الصناعية المصرية في شمال أفريقيا، لتتحول من مستثمر متخصص في تصنيع الكابلات والمعدات الكهربائية إلى مجموعة متعددة الأنشطة تمتد استثماراتها إلى قطاعات الطاقة والبنية التحتية والصناعات التحويلية، مع طموحات جديدة لدخول صناعة السيارات الكهربائية والهجينة.
- Thu 31 Dec | energynews.pro | Elsewedy Electric KSA Trains Saudi Energy Teams on Cable Jointing Work
  https://energynews.pro/elsewedy-electric-ksa-trains-saudi-energy-teams-on-cable-jointing-work
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## FWRY  (4 leads)
- Thu 31 Dec | بوابة التكنولوجيا المالية | «إي فاينانس» و«حالا» و «فوري» تعزز حضور مصر في قائمة أكبر 10 شركات للتكنولوجيا المالية في أفريقيا ونيجيريا تستحوذ على أكثر 50%
  https://www.fintechgate.net/261530
  > 18 مليار دولار قيمة 10 من أكبر شركات التكنولوجيا المالية في أفريقيا خلال 2026 «إي فاينانس» و«حالا» و «فوري» تعزز حضور مصر في قائمة أكبر 10 شركات للتكنولوجيا المالية في أفريقيا ونيجيريا في الصدارة
- Thu 31 Dec | القاهرة 24 | الرقابة المالية توافق على نشر إفصاح «فوري» بشأن تخصيص 2.2% من أسهمها لنظام الإثابة والتحفيز
  https://www.cairo24.com/2557234
  > الرقابة المالية توافق على نشر إفصاح «فوري» بشأن تخصيص 2.2% من أسهمها لنظام الإثابة والتحفيز وافقت الهيئة العامة للرقابة المالية على نشر تقرير الإفصاح الخاص بشركة فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية، بشأن إعادة تطبيق نظام الإثابة والتحفيز للعاملين والمديرين وأعضاء مجلس الإدارة التنفيذيين، على شاشات إعلانات البورصة المصرية. تفاصيل نظام الإثابة والتحفيز المقترح في فوري
- Thu 31 Dec | بوابة التكنولوجيا المالية | «فوري» المصرية تعتزم تخصيص 2.2% من أسهمها للعاملين وإتاحة شراء أسهم بخصم 50%
  https://www.fintechgate.net/261516
  > أسهم مجانية ضمن برنامج التحفيز «فوري» المصرية تعتزم تخصيص 2.2% من أسهمها للعاملين وإتاحة شراء أسهم بخصم 50%
## ABUK  (2 leads)
- Fri 01 Jan | بوابة المصرف | شركة أبوقير للأسمدة والصناعات الكيماوية
  https://www.almasraf.news/tag/شركة-أبوقير-للأسمدة-والصناعات-الكيما/
  (page: only 25 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | اخبارك نت | البورصة توقف التداول على «موبكو» و«أبوقير للأسمدة» لحين ورود بيان من الشركتين | أموال الغد
  https://akhbarak.net/news/details/49584208/4/البورصة-توقف-التداول-على-موبكو-و-أبوقير-
  > قررت إدارة البورصة المصرية إيقاف التعامل على أسهم شركتي مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة والصناعات الكيماوية، اعتبارًا من بداية جلسة تداول اليوم الأربعاء 2 ديسمبر 2026، لحين ورود بيان من الشركتين.
## HRHO  (8 leads)
- Sat 02 Jan | وكالة سبأ | الجيش الإيراني يعلن تدمير طائرة مسيّرة صهيونية من طراز "هيرميس 450" في أصفهان
  https://www.saba.ye/ar/news3874411.htm
  (page: did not load (403))
- Sat 02 Jan | الوطن | إيران تعلن إسقاط مسيرة إسرائيلية من طراز «هيرميس 450»
  https://www.elwatannews.com/news/details/8429401
  (page: did not load (403))
- Fri 01 Jan | بوابة التكنولوجيا المالية | «كريم عوض» الرئيس التنفيذي لـ«إي إف جي القابضة»: عام 2026 كان عاما صعبا
  https://www.fintechgate.net/261544
  > تداعيات الحرب تطال أسواق المجموعة «كريم عوض» الرئيس التنفيذي لـ«إي إف جي القابضة»: عام 2026 كان عاما صعبا قال كريم عوض، الرئيس التنفيذي لمجموعة «إي إف جي القابضة»، إن المجموعة واجهت خلال 2026 عامًا صعبًا للغاية، في ظل تداعيات الحرب وتأثيراتها على مختلف الأسواق التي تعمل بها، إلى جانب التغيرات في القرارات الرقابية ونظم العمل.
## JUFO  (5 leads)
- Fri 01 Jan | elnabaa elwatany newspaper | النائب علاء الحديوي يطالب باستكمال توصيل الغاز الطبيعي لقرى ومناطق جهينة وطهطا وطما
  https://www.elnabaa.net/1212061
  > النائب علاء الحديوي يطالب باستكمال توصيل الغاز الطبيعي لقرى ومناطق جهينة وطهطا وطما
- Fri 01 Jan | بوابة الوفد الإلكترونية | انقطاع مياه الشرب عن مدينة جهينة بسبب أعمال الصيانة
  https://www.alwafd.news/6037875
  (page: did not load (403))
- Fri 01 Jan | اليوم السابع | قطع مياه الشرب عن مدينة جهينة 24 ساعة بسبب أعمال صيانة بمحطة المياه.. اليوم
  https://www.youm7.com/story/2027/1/1/قطع-مياه-الشرب-عن-مدينة-جهينة-24-ساعة-بسبب-أعمال/7675144
  (page: did not load (503))
## ALCN  (2 leads)
- Thu 31 Dec | اخبارك نت | «الإسكندرية لتداول الحاويات» تستهدف تداول 1.12 مليون حاوية وتحقيق إيرادات 9.65 مليار جنيه خلال 2027 | أموال الغد
  http://akhbarak.net/news/details/49633752/4/الإسكندرية-لتداول-الحاويات-تستهدف-تداول-1-12-مليون-حاوية-وتحقيق-إيرادات-9-65-مليار-جنيه-خلال-2027-أموال-الغد
  > اعتمد مجلس إدارة شركة «الإسكندرية لتداول الحاويات والبضائع» الموازنة التقديرية للشركة عن عام 2027، مستهدفًا تداول نحو 1.12 مليون حاوية مكافئة، وتحقيق إيرادات نشاط جارٍ بقيمة 9.65 مليار جنيه.
- Thu 31 Dec | مباشر | سعر سهم الاسكندرية لتداول الحاويات والبضائع - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/ALCN
  (page: did not load (403))
## MFPC  (3 leads)
- Thu 31 Dec | اخبارك نت | البورصة توقف التداول على «موبكو» و«أبوقير للأسمدة» لحين ورود بيان من الشركتين | أموال الغد
  https://akhbarak.net/news/details/49584208/4/البورصة-توقف-التداول-على-موبكو-و-أبوقير-
  > قررت إدارة البورصة المصرية إيقاف التعامل على أسهم شركتي مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة والصناعات الكيماوية، اعتبارًا من بداية جلسة تداول اليوم الأربعاء 2 ديسمبر 2026، لحين ورود بيان من الشركتين.
- Thu 31 Dec | مباشر | سعر سهم مصر لإنتاج الأسمدة ش م م (موبكو) - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/MFPC
  (page: did not load (403))
- Wed 30 Dec | أموال الغد | النعيم: عدالة تقييم المساهمين واختلاف تسعير الغاز يحسمان شروط اندماج «أبوقير» و«موبكو»
  https://amwalalghad.com/2026/12/30/النعيم-عدالة-تقييم-المساهمين-واختلاف/
  > رأت نوران أحمد، محلل قطاعي السلع الاستهلاكية والأسمدة بشركة النعيم، أن مقترح الحكومة دمج شركتي أبوقير للأسمدة (ABUK) ومصر لإنتاج الأسمدة – موبكو (MFPC) قد يفضي إلى إنشاء منصة متكاملة أكبر حجمًا، تجمع أكبر شركتين مدرجتين لإنتاج الأسمدة النيتروجينية في مصر، وتتمتع بطاقة إنتاجية مرتفعة وقدرات تصديرية أوسع وأهمية استراتيجية للقطاعين الصناعي والتصديري. [Figures on the page: consolidated; nine months. Check which one each figure is.]
## EAST  (5 leads)
- Thu 31 Dec | بوابة الزهراء الإخبارية | الزمالك يودع بطولة كأس مصر عقب هزيمته المفاجئة أمام فريق الشرقية للدخان إنبي
  https://www.zahraa.mr/115276/الزمالك-يودع-بطولة-كأس-مصر-عقب-هزيمته-ا/
  (page read: it never names the company, so probably not about it: skip)
- Thu 31 Dec | بوابة الزهراء الإخبارية | تعادل سلبي يخيم على مواجهة الزمالك وفريق الشرقية للدخان ضمن منافسات كأس مصر
  https://www.zahraa.mr/115238/تعادل-سلبي-يخيم-على-مواجهة-الزمالك-وفر/
  (page read: it never names the company, so probably not about it: skip)
- Thu 31 Dec | بوابة الزهراء الإخبارية | شاهد البث المباشر لمواجهة الزمالك وفريق الشرقية للدخان في منافسات كأس مصر لكرة القدم
  https://www.zahraa.mr/115074/شاهد-البث-المباشر-لمواجهة-الزمالك-وفر/
  (page read: it never names the company, so probably not about it: skip)
## EFIH  (4 leads)
- Fri 01 Jan | آراب فاينانس | إي فاينانس تعلن تأسيس أول شركة مصرية للتجارة الإلكترونية
  https://www.arabfinance.com/ar/news/18586
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 31 Dec | القاهرة 24 | الرقابة المالية توافق على نشر إفصاح إي فاينانس بشأن تخصيص 258 مليون سهم لنظام إثابة العاملين
  https://www.cairo24.com/2557224
  > الرقابة المالية توافق على نشر إفصاح إي فاينانس بشأن تخصيص 258 مليون سهم لنظام إثابة العاملين وافقت الهيئة العامة للرقابة المالية على نشر تقرير إفصاح شركة إي فاينانس للاستثمارات المالية والرقمية وشركاتها التابعة، بشأن نظام الإثابة والتحفيز المقترح للعاملين، على شاشات إعلانات البورصة المصرية، وذلك وفقًا لأحكام المادة 50 من قواعد قيد وشطب الأوراق المالية.
- Thu 31 Dec | جريدة البورصة | «إي فاينانس» تقر زيادة رأسمالها 3% عبر نظام إثابة وتحفيز العاملين
  https://alborsaanews.com/2026/12/31/2017274
  > وافقت شركة إي فاينانس للاستثمارات المالية والرقمية على تطبيق نظام للإثابة والتحفيز من خلال الوعد ببيع أسهم الشركة بأسعار ميسرة للعاملين وأعضاء مجلس الإدارة التنفيذيين والمديرين والموظفين بالشركة وشركاتها التابعة، بما يتضمن زيادة رأسمال الشركة بنسبة 3%.
## BQDC  (8 leads)
- Sat 02 Jan | بنكي | بنك القاهرة يتيح كاش باك 5% على المشتريات الدولية ببطاقاته الائتمانية حتى 31 يناير 2027
  https://www.bankygate.com/204820
  > أعلن بنك القاهرة عن إطلاق عرض ترويجي جديد لحاملي بطاقاته الائتمانية، يتيح الحصول على كاش باك بنسبة 5% على المشتريات الدولية، سواء من خلال نقاط البيع أثناء السفر بالخارج أو عبر عمليات الشراء أونلاين، وذلك حتى 31 يناير 2027.
- Sat 02 Jan | بوابة المصرف | بنك القاهرة في البورصة.
  https://www.almasraf.news/tag/بنك-القاهرة-في-البورصة/
  (page: only 24 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 01 Jan | بوابة المصرف | تقييم بنك القاهرة
  https://www.almasraf.news/tag/تقييم-بنك-القاهرة/
  (page: only 25 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMOC  (6 leads)
- Thu 31 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/profile/reports
  (page: did not load (403))
- Wed 30 Dec | المصري اليوم | «أموك» تستهدف 2.554 مليار جنيه أرباحًا خلال 2027
  https://www.almasryalyoum.com/news/details/4453267
  > «أموك» تستهدف 2.554 مليار جنيه أرباحًا خلال 2027 وافق مجلس إدارة شركة الإسكندرية للزيوت المعدنية «أموك»، على الموازنة التخطيطية الجارية المقترحة للعام المالى 2027، والتى تستهدف تحقيق صافى ربح بعد الضريبة بقيمة 2.554 مليار جنيه، بزيادة نسبتها 22٪ مقارنةً بمستهدف العام المالى 2026 البالغ 2.099 مليار جنيه، وذلك بعد عرضها على لجنة المراجعة والحوكمة.
- Wed 30 Dec | Howl.Link | بأرباح مستهدفة 2.55 مليار جنيه.. "أموك" تكشف عن خطتها المالية لعام 2027 - إيجي إن
  https://news.google.com/rss/articles/CBMiO0FVX3lxTE9wbl9GdWYtZ29nTGo5YS1hTGdHV3dpZFZObDBHZjNXR2dRS3ppaFl2Slc2eFIxTGdYNWJz?oc=5
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFID  (1 leads)
- Thu 31 Dec | Trendtype | Edita signs toll manufacturing deal with Future Foods to expand rusks capacity
  https://trendtype.com/insights/edita-signs-toll-manufacturing-deal-with-future-foods-to-expand-rusks-capacity/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AAPL  (8 leads)
- Sat 02 Jan | TradingView | Can Apple stock drift higher without a clear trend for NASDAQ:AAPL by chanceuponatrade
  https://www.tradingview.com/chart/AAPL/if2wRX0G-Can-Apple-stock-drift-higher-without-a-clear-trend/
  > From 29 January to 30 April 2026 Apple rose about 5 percent. That sounds like a gentle climb. - Start 258.28, end 271.35 US dollars. Distance covered: about 13. - All daily moves added up: about 199. So the stock walked 199 dollars to get 13 dollars away.
- Fri 01 Jan | Yahoo Finance | Apple (AAPL) Stock Could Be 31% Overvalued After Memory Cost Warning
  https://finance.yahoo.com/markets/stocks/articles/apple-aapl-stock-could-31-210645981.html
  > has delivered a strong share price run over the past few years, and with the stock closing at US$337.33 most recently, the question for you is whether that price still lines up with the cash the business is expected to generate.
- Fri 01 Jan | Barchart.com | Apple Stock Is Treading Water - But This AAPL Play Has Made Serious Money
  https://www.barchart.com/story/news/9506594/apple-stock-is-treading-water-but-this-aapl-play-has-made-serious-money
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MSFT  (8 leads)
- Sat 02 Jan | TradingView | Dan Ives Says Microsoft Is The ‘Most Underrated’ Big Tech Stock, Sees Shares Soaring Over 53% To $700
  https://www.tradingview.com/news/stocktwits:e843ab568094b:0-dan-ives-says-microsoft-is-the-most-underrated-big-tech-stock-sees-shares-soaring-over-53-to-700/
  > Dan Ives Says Microsoft Is The ‘Most Underrated’ Big Tech Stock, Sees Shares Soaring Over 53% To $700 - Ives believes investors are overlooking how much room Microsoft has to expand its AI business through existing enterprise customers.
- Sat 02 Jan | Seeking Alpha | Microsoft: Damned If It Spends, Damned If It Doesn't
  https://seekingalpha.com/article/4981473-microsoft-damned-if-it-spends-damned-if-it-does-not
  (page: did not load (403))
- Sat 02 Jan | Nasdaq | Microsoft, Costco, and Micron Have Gone Decades Without a Stock Split. Here's the One I Think Goes First.
  https://www.nasdaq.com/articles/microsoft-costco-and-micron-have-gone-decades-without-stock-split-heres-one-i-think-goes
  (page: did not load (TimeoutError))
## NVDA  (8 leads)
- Sat 02 Jan | The Motley Fool | 2 Reasons to Buy Nvidia Stock in the New Year and 1 Reason to Sell
  https://www.fool.com/investing/2027/01/02/2-reasons-to-buy-nvidia-stock-in-the-new-year-and-1-reason-to-sell/
  > Few companies have defined the artificial intelligence (AI) boom the way Nvidia (NVDA -1.33%) has. Its graphics processing units (GPUs) – the chips that train and run AI models – became the backbone of data centers, and patient shareholders were richly rewarded along the way.
- Sat 02 Jan | USA Today | How much of your 401(k) is riding on Nvidia?
  https://www.usatoday.com/story/graphics/2027/01/02/nvidia-stock-401k-exposure/93410392007/
  (page: did not load (402))
- Sat 02 Jan | The Motley Fool | Nvidia Stock Investors Just Got Great News From Wall Street (Hint: Analysts Expect the Stock to Soar)
  https://www.fool.com/investing/2027/01/02/nvidia-stock-investors-got-great-news-wall-street/
  > By Trevor Jennewine – - Nvidia stock fell 28% in 2026 despite continued demand for AI infrastructure. - Nvidia stock looks cheap, especially because earnings could grow faster than expected in 2027. Nvidia (NVDA -1.33%) shareholders just had a difficult year.
## AMZN  (8 leads)
- Fri 01 Jan | Yahoo Finance | 1 Reason to Buy Amazon Stock for the New Year
  https://finance.yahoo.com/markets/stocks/articles/1-reason-buy-amazon-stock-205001563.html
  > Amazon (NASDAQ:AMZN) stock rose about 17% in 2026. The reason to buy now, and why it might move higher in 2027, is automated shopping with artificial intelligence (AI) agents. Amazon is quietly building a new growth engine for its online store.
- Fri 01 Jan | TipRanks | SPCX Stock Forecast – Amazon’s Race to Catch Starlink Could Fuel SpaceX’s Launch Revenue
  https://www.tipranks.com/news/spcx-stock-forecast-amazons-race-to-catch-starlink-could-fuel-spacexs-launch-revenue
  (page: did not load (403))
- Fri 01 Jan | Stocktwits | Amazon's AWS Just Gave Investors A Big Growth Signal — And Gene Munster Thinks It's Only The Beginning
  https://stocktwits.com/news-articles/markets/equity/amazon-aws-investors-big-growth-signal-gene-munster-just-beginning/cZUKqoQR9cL
  > Deepwater Asset Management’s Gene Munster believes that Amazon.com Inc. (AMZN) just gave investors a much bigger glimpse into the future of AWS than it typically does.
## GOOGL  (8 leads)
- Fri 01 Jan | TradingView | Operating cash flow per share of Alphabet Inc. Class C (GEM) – EURONEXT:1GOOG
  https://www.tradingview.com/symbols/EURONEXT-1GOOG/financials-statistics-and-ratios/operating-cash-flow-per-share/
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 01 Jan | TIKR.com | Schumer Calls AI Guardrails “a Top Priority” for the New Democratic Majority. That’s a Big Risk for Alphabet and Meta
  https://www.tikr.com/blog/schumer-calls-ai-guardrails-a-top-priority-for-the-new-democratic-majority-thats-a-big-risk-for-alphabet-and-meta?
  > - Alphabet (GOOG) and Meta Platforms (META) closed at $277.68 and $703.13 on December 31. Chuck Schumer called AI guardrails “a top priority” after Google disclosed the theft of Gemini model code.
- Fri 01 Jan | TIKR.com | Alphabet Is the Real Loser in Trump’s Chinese Car Ban. Waymo’s New Robotaxi Is Chinese-Built
  https://www.tikr.com/blog/alphabet-is-the-real-loser-in-trumps-chinese-car-ban-waymos-new-robotaxi-is-chinese-built
  > - Alphabet (GOOG) closed at $277.68 on December 31. Its Waymo robotaxi business faces new restrictions on the Chinese-built Ojai. - BYD (BYDDY) sold 4.05 million new-energy passenger vehicles through November 2026, while Ojai supplier Geely Automobile sold 2.86 million vehicles overall in the same period. [Figures on the page: consolidated; one quarter. Check which one each figure is.]
## META  (8 leads)
- Sat 02 Jan | Seeking Alpha | Meta Platforms: Muse Opportunity Is Exiting, Valuation Less So (Downgrade)
  https://seekingalpha.com/article/4981462-meta-platforms-muse-opportunity-is-exiting-valuation-less-so
  (page: did not load (403))
- Sat 02 Jan | shattered.io | Arm Stock Jumps 16% on Meta Muse, CPU Link Unproven
  https://shattered.io/arm-stock-jumps-16-percent-meta-muse-agi-cpu-rally-link-unproven-jan-2/
  > Arm Holdings plc shares reportedly jumped about 16% on September 21, 2026, and the trade behind that move still shapes how investors price AI hardware. According to a Stocktwits report carried by TradingView, the Arm stock surge tracked investor enthusiasm for Meta Muse and a fresh look at data center CPUs.
- Fri 01 Jan | TIKR.com | Opinion: “Meta Could Benefit From an AI Bust,” per Dan Niles. Here Are His Other 2027 Picks
  https://www.tikr.com/blog/opinion-meta-could-benefit-from-an-ai-bust-per-dan-niles-here-are-his-other-2027-picks?ref=tikrblog
  > - Dan Niles named Meta Platforms (META), Alphabet (GOOGL), Apple (AAPL), Amazon (AMZN), and three-month Treasury bills as his top picks for 2027. - Niles believes Meta could benefit from lower AI infrastructure costs while AI agents continue to strengthen its advertising business.
## TSLA  (8 leads)
- Sat 02 Jan | Stocktwits | Gary Black Compares Tesla Bulls To Titanic Captain, Says Robotaxi Success Isn't Enough To Save TSLA Stock — 'Never Saw The Giant Iceberg'
  https://stocktwits.com/news-articles/markets/equity/gary-black-tesla-bulls-titanic-captain-robotaxi-not-enough-save-tsla-stock/cAuXvAyRaW0
  > The Future Fund LLC Managing Partner Gary Black pushed back against bullish arguments that Tesla Inc.’s (TSLA) progress in robotaxis vindicates its long-term investment thesis, saying technological breakthroughs alone have failed to translate into meaningful stock gains.
- Fri 01 Jan | Barron's | Tesla Unveils Optimus Gen 3 Robot: What the Viral Video Means for the Stock
  https://www.barrons.com/articles/tesla-stock-optimus-gen-3-ai-78c012ef
  (page: did not load (401))
- Fri 01 Jan | Barron's | Tesla Q4 Deliveries: What to Watch for Saturday’s Report
  https://www.barrons.com/articles/tesla-stock-q4-deliveries-258dff36
  (page: did not load (401))
## JPM  (8 leads)
- Sat 02 Jan | Billionaires.Africa | JPMorgan billionaire Jamie Dimon among Wall Street bosses unlocking $3.2 billion stock awards
  https://www.billionaires.africa/2027/01/02/jpmorgan-billionaire-jamie-dimon-among-wall-street-bosses-unlocking-3-2-billion-stock-awards/
  > JPMorgan Chase & Co. Chief Executive Officer Jamie Dimon is among eight senior Wall Street leaders unlocking a combined $3.2 billion in equity awards, even after a year in which shares of several of their firms fell, according to Bloomberg. The awards went to top executives at JPMorgan, Goldman Sachs Group Inc., KKR & Co.
- Sat 02 Jan | AD HOC NEWS | JPMorgan Chase stock linked to $747 million Syria payment
  https://www.ad-hoc-news.de/boerse/news/corporate-news/jpmorgan-chase-stock-linked-to-747-million-syria-payment/70718347
  > JPMorgan Chase drew attention during the week after Forbes Middle East reported on December 29, 2026 that the bank helped facilitate a $747 million payment from Kuwait-based Zain to the Syrian government. JPMorgan declined to comment, while the bank's exact role in the transaction was not disclosed.
- Sat 02 Jan | Simply Wall St | JPMorgan Chase (JPM) Stock Could Be 40% Below Fair Value After Fed Capital Relief
  https://simplywall.st/stocks/us/banks/nyse-jpm/jpmorgan-chase/news/jpmorgan-chase-jpm-stock-could-be-40-below-fair-value-after
  > JPMorgan Chase has delivered strong share price gains over the past several years, and the question now is whether the current price still lines up with the returns it earns on its capital.
## XOM  (8 leads)
- Sat 02 Jan | Simply Wall St | ExxonMobil Holdings (XOM) Following Iraq Deals And Papua LNG Approval Looks Undervalued
  https://simplywall.st/stocks/us/energy/nyse-xom/exxonmobil-holdings/news/exxonmobil-holdings-xom-following-iraq-deals-and-papua-lng-a
  > ExxonMobil Holdings (XOM) is back under the spotlight after Iraq signed fresh agreements covering the Majnoon and West Qurna 2 oilfields, alongside the group’s green light for the Papua LNG development.
- Sat 02 Jan | The Guardian Nigeria News | ExxonMobil says usan production will rise above 70,000bpd in 2027
  https://guardian.ng/business-services/exxonmobil-says-usan-production-will-rise-above-70000bpd-in-2027/
  > ExxonMobil has projected that crude oil production from its Usandeepwater field will surpass 70,000 barrels per day (bpd) next year, following the planned completion of four remaining infill wells.
- Sat 02 Jan | Punch Newspapers | Oil output gets boost from ExxonMobil’s Usan field
  https://punchng.com/oil-output-gets-boost-from-exxonmobils-usan-field/
  > ExxonMobil Nigeria is targeting production of more than 70,000 barrels of crude oil per day from its Usan deepwater field in 2027 as it accelerates the development of additional wells to increase Nigeria’s oil output.
## AVGO  (8 leads)
- Sat 02 Jan | WEEX | Broadcom's AI Business Is Growing at a 245% Pace. Is the Stock Still a Buy for 2027?
  https://www.weex.com/news/detail/broadcoms-ai-business-is-growing-at-a-245-pace-is-the-stock-still-a-buy-for-2027-u168brhs1uh3ci7yrzqidg9t
  > Broadcom's AI Business Is Growing at a 245% Pace. Is the Stock Still a Buy for 2027? Broadcom's custom AI chip business is outgrowing its rivals. By Keithen Drury -- Jan 2, 2027 at 2:15AM EST Broadcom's stock is reasonably priced. 2027 isn't the last year of strong growth for Broadcom.
- Sat 02 Jan | PrimeXBT | Broadcom expects $125 billion in AI semiconductor revenue for fiscal 2027
  https://primexbt.com/news/broadcom-expects-125-billion-in-ai-semiconductor-revenue-for-fiscal-2027
  > A Raymond James analyst reportedly kept a $350 target on Nvidia, above the roughly $240 where the shares peaked in… Broadcom's AI semiconductor revenue grew 245% year over year in Q4 of fiscal 2026, and the company expects $125 billion from the division next year.
- Sat 02 Jan | Pluang | Broadcom expects AI semiconductor revenue to re...
  https://pluang.com/en/news-feed/pertumbuhan-chip-ai-broadcom-saham-layak-dibeli-2027
  (page: did not load (403))
## BRK.B  (8 leads)
- Sat 02 Jan | The Motley Fool | Warren Buffett Said Buy This Vanguard Index Fund -- It Could Turn $500 Per Month Into $961,000
  https://www.fool.com/investing/2027/01/02/warren-buffett-said-buy-vanguard-index-fund-turn-500-to-961100/
  > By Trevor Jennewine – - Warren Buffett believed an S&P 500 index fund was the most prudent form of stock market exposure for most investors. - The S&P 500 returned 1,580% (9.8% annually) over the 30 years despite three U.S. recessions and 17 market corrections.
- Sat 02 Jan | 조선일보 | If Buffett Were Alive, He Would Warn Caution on AI Stocks
  https://www.chosun.com/english/market-money-en/2027/01/02/BQX23WR4KFH33PN7TS5Y4PHVA4/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 02 Jan | NDTV | Warren Buffett Feared Death For Years. What Changed In His Final Days?
  https://www.ndtv.com/world-news/warren-buffetts-final-days-how-the-billionaire-made-peace-with-death-at-96-12541486
  (page: did not load (403))
## WMT  (8 leads)
- Fri 01 Jan | Stocktwits | RIVN Stock Rebounds As Unconfirmed Walmart Delivery Van Sparks Fleet Hopes
  https://stocktwits.com/news-articles/markets/equity/rivn-stock-rebounds-as-unconfirmed-walmart-delivery-van-sparks-fleet-hopes/cZUemCqRBCy
  > Shares of Rivian Automotive (RIVN) rose over 3% on Tuesday after a commercial van wrapped in Walmart+ livery was spotted on a car hauler in Indiana, raising hopes of a potential new fleet customer, a day after the stock hit a fresh 52-week low. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 01 Jan | MarketWatch | The most popular Moneyist column of 2026 came from a man in his 70s working at Walmart
  https://www.marketwatch.com/story/the-most-popular-moneyist-column-of-2026-came-from-a-man-in-his-70s-working-at-walmart-f471edcb
  (page: did not load (401))
- Fri 01 Jan | TIKR.com | Micron Trades at 3.7x Forward Earnings, Walmart at 40x. “It’s Unexplainable,” Says Ross Gerber. Time to Buy Micron?
  https://www.tikr.com/blog/micron-trades-at-3-7x-forward-earnings-walmart-at-40x-its-unexplainable-says-ross-gerber-time-to-buy-micron
  > - Micron Technology (MU) traded at 3.7x forward earnings on December 29, compared with 40.1x for Walmart (WMT), an even wider valuation gap than Ross Gerber cited. - SK hynix (SKHY) traded at 2.4x forward earnings, while Costco Wholesale (COST) commanded 46.1x.
## V  (8 leads)
- Fri 01 Jan | The Globe and Mail | Visa (V) Wins Even When You Don’t Pay with Visa
  https://www.theglobeandmail.com/investing/markets/stocks/PYPL-Q/pressreleases/9504330/visa-v-wins-even-when-you-dont-pay-with-visa/
  > I believe Visa (V) can win even when you don’t pay with Visa. How attractive that proposition is to me as an investor, however, depends on whether the company had any revenue to lose in the first place.
- Fri 01 Jan | Borsatek | Visa hisseleri 2026'da yüzde 25'e yakın yükseldi
  https://www.borsatek.com/en/visa-hisseleri-2026-yili-performansi/
  > Visa shares closed the year 2026 with an approximate value gain of 24.8 percent, significantly outperforming the S&P 500 index, which gained 6.1 percent. The shares of the global payment technology company fell by 2 percent on Thursday, December 31, to 434.24 dollars.
- Fri 01 Jan | TradingKey | Visa Stock Forecast: Can V Clear $448.98 in a Heavy Renewal Year?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262365926-visa-stock-forecast-v-448-98-resistance-contract-renewals-client-incentives-fiscal-2027-guidance-431-92-pivot-january-1-2027-tradingkey
  > Visa Stock Forecast: Can V Clear $448.98 in a Heavy Renewal Year? Visa enters 2027 near record highs, supported by a 26.3% gain in 2026. Management guides fiscal 2027 net revenue growth to low double digits, stepping down from 15% due to slower projected growth and elevated client renewals affecting roughly 25% of payments volume.
- Fri 01 Jan | Yahoo Finance | Visa Stock Has Soared 27% This Year. Is There More Room to Run in 2027?
  https://finance.yahoo.com/markets/stocks/articles/visa-stock-soared-27-more-115602389.html
  > In late March, Visa (NYSE:V) was down more than 15% for the year, and investors worried that artificial intelligence (AI) and stablecoins might cut the card networks out of the loop. Nine months later, on Dec. 24, the stock closed at a record $447.41, and it's poised to end 2026 up roughly 25%. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 01 Jan | JournalArta | Visa stock fell 1.85% as the S&P 500 lost 0.9%
  https://journalarta.com/en/2027/01/01/visa-shares-fell-1-85-as-the-sp-500-slipped-0-9-despite-a-stronger-month-for-the-payments-processor/
- Thu 31 Dec | MarketBeat | Visa (NYSE:V) Stock Price Down 1.9% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-stock-price-down-19-heres-why-2026-12-31/
- Thu 31 Dec | Yahoo Finance UK | VISA INC. (VCL1.SN) insider ownership and holdings
  https://uk.finance.yahoo.com/quote/VCL1.SN/insider-roster/
- Thu 31 Dec | Yahoo! Finance Canada | Visa Inc. (V) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/ARGUS_49290_TechnicalAnalysis_1798546455000
## ORCL  (8 leads)
- Sat 02 Jan | AD HOC NEWS | Oracle stock faces $15.7 billion chip financing disclosure
  https://www.ad-hoc-news.de/boerse/news/corporate-news/oracle-stock-faces-15-7-billion-chip-financing-disclosure/70718467
  > Oracle disclosed on December 30, 2026, that it had arranged access to up to 15.7 billion US dollars in financing linked to OpenAI chip purchases. CNBC reported that the facility could fund custom chips developed by OpenAI and potentially leased to OpenAI for its infrastructure needs.
- Sat 02 Jan | AD HOC NEWS | Broadcom stock rises 2.82% as Oracle financing report emerges
  https://www.ad-hoc-news.de/boerse/news/corporate-news/broadcom-stock-rises-2-82-prozent-as-oracle-financing-report-emerges/70718324
  > Broadcom stock closed at 380.80 euros on Xetra on Wednesday, December 30, 2.82 percent above the Xetra close of Wednesday, December 23. The move came as investors assessed a report linking Broadcom to a major financing arrangement for AI equipment. Reported Oracle financing adds a new angle
- Fri 01 Jan | FXLeaders | Michael Burry’s Oracle Warning Gains Attention as OpenAI Growth Slows, While ORCL Suffers
  https://www.fxleaders.com/news/2027/01/01/michael-burrys-oracle-warning-gains-attention-as-openai-growth-slows-while-orcl-suffers/
  > Michael Burry’s Oracle Warning Gains Attention as OpenAI Growth Slows, While ORCL Suffers Oracle's cloud business continues to expand rapidly, but OpenAI's reported financial setbacks, rising debt and enormous infrastructure costs are raising questions about whether its record contract backlog can deliver sustainable cash flow.
- Fri 01 Jan | Yahoo Finance | Oracle and Broadcom line up $15.7 billion bet on OpenAI
  https://finance.yahoo.com/technology/ai/articles/oracle-broadcom-line-15-7-183237547.html
  > Oracle has spent the past year trying to convince investors that it can afford its place in the artificial intelligence boom. Its data centers cost a fortune, its cash is actually going out faster than it is coming in, and much of its future now depends on just one very well-known customer.
- Fri 01 Jan | Yahoo Finance | Oracle (ORCL) Stock May Be 41% Undervalued Despite Fresh AI Chip Financing
  https://finance.yahoo.com/markets/stocks/articles/oracle-orcl-stock-may-41-130707472.html
- Fri 01 Jan | AD HOC NEWS | Oracle stock opens first public cloud data center in Israel
  https://www.ad-hoc-news.de/boerse/news/corporate-news/oracle-stock-opens-first-public-cloud-data-center-in-israel/70716658
- Fri 01 Jan | 24/7 Wall St. | Sugar Water Beat AI Again as Coca-Cola Is Now Worth More Than Oracle
  https://247wallst.com/investing/2027/01/01/sugar-water-beat-ai-again-as-coca-cola-is-now-worth-more-than-oracle/
- Fri 01 Jan | TIKR.com | Oracle Has Fallen 43% in a Year. What Will It Take to Get Back to $195?
  https://www.tikr.com/blog/oracle-has-fallen-43-in-a-year-what-will-it-take-to-get-back-to-195
## COST  (8 leads)
- Sat 02 Jan | AD HOC NEWS | Costco Wholesale stock faces EEOC lawsuit over Atlanta stores
  https://www.ad-hoc-news.de/boerse/news/corporate-news/costco-wholesale-stock-faces-eeoc-lawsuit-over-atlanta-stores/70718329
  > Costco Wholesale stock faces fresh legal scrutiny after the Equal Employment Opportunity Commission filed a complaint on December 30, 2026, alleging that the retailer failed to intervene after female workers reported sexual harassment. Bloomberg Law reported the case on December 31, 2026.
- Sat 02 Jan | Nasdaq | Microsoft, Costco, and Micron Have Gone Decades Without a Stock Split. Here's the One I Think Goes First.
  https://www.nasdaq.com/articles/microsoft-costco-and-micron-have-gone-decades-without-stock-split-heres-one-i-think-goes
  (page: did not load (TimeoutError))
- Sat 02 Jan | Pluang | Costco, Microsoft and Micron have no announced ...
  https://pluang.com/en/news-feed/peluang-split-saham-microsoft-costco-micron
  (page: did not load (403))
## NFLX  (8 leads)
- Sat 02 Jan | AD HOC NEWS | Netflix Banks a Record NFL Christmas Audience While Wall Street Trims Its Targets
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/netflix-banks-a-record-nfl-christmas-audience-while-wall-street-trims-its-targets/70718061
  > Netflix's push into live sports delivered a milestone over the holidays: the NFL Christmas Day matchup between the Buffalo Bills and the Denver Broncos averaged 36 million viewers in the U.S., the company said Wednesday. That makes it the most-streamed NFL game on record and the most-watched NFL game ever played on Christmas Day.
- Sat 02 Jan | Foreign Policy Journal | Gray Media (NYSE: GTN) Valuation Metrics Dwarf Netflix (NASDAQ: NFLX) As Value Play, Analysis Shows
  https://www.foreignpolicyjournal.com/2027/01/02/gray-media-nyse-gtn-valuation-metrics-dwarf-netflix-nasdaq-nflx-as-value-play-analysis-shows/
  > A striking gap in valuation metrics is drawing attention to Gray Media (NYSE: GTN) as a compelling value opportunity against streaming giant Netflix (NASDAQ: NFLX).
- Sat 02 Jan | Yahoo Finance | Netflix (NFLX) Stock Trades At A Discount To Fair Value
  https://finance.yahoo.com/markets/stocks/articles/netflix-nflx-stock-trades-discount-070552909.html
  > Netflix has delivered a solid 31.5% share price gain over the past three years, yet recent volatility and debate over its growth options put a fresh spotlight on whether today's valuation is properly supported by the cash the business can generate.
## INTC  (8 leads)
- Fri 01 Jan | Simply Wall St | Intel (INTC) Draws Fresh Focus As A Taiwan Conflict Supply Chain Backstop
  https://simplywall.st/stocks/us/semiconductors/nasdaq-intc/intel/news/intel-intc-draws-fresh-focus-as-a-taiwan-conflict-supply-cha
  > Intel designs and manufactures computing hardware and related services across the US, Europe, and Israel, which gives it a rare mix of chip design and large scale fabrication capacity when many semiconductor peers rely heavily on third party foundries in East Asia.
- Fri 01 Jan | TipRanks | Should Intel (NASDAQ:INTC) Make Its Own AGV Lineup?
  https://www.tipranks.com/news/should-intel-nasdaqintc-make-its-own-agv-lineup
  (page: did not load (403))
- Fri 01 Jan | Stocktwits | TSMC CEO Hints Company Could Step In If Intel Cannot Meet Customers’ Advanced Packaging Demand
  https://stocktwits.com/news-articles/markets/equity/tsmc-ceo-hints-company-could-back-up-customers-if-intel-s-advanced-packaging-ramp-up-falls-short/cZxWCNbRBrT
  > Taiwan Semiconductor Manufacturing (TSM) CEO C.C. Wei hinted during the company’s earnings call that the chipmaker could step in if customers struggle to secure enough advanced-packaging supply from Intel (INTC).
## LLY  (8 leads)
- Sat 02 Jan | Simply Wall St | What Eli Lilly (LLY) Doubters Missed
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/what-eli-lilly-lly-doubters-missed
  > If you only skimmed the latest headlines about Eli Lilly’s blockbuster obesity drugs and acquisitions in vaccines, oncology, and neuroscience, you might expect its shareholders to have either been wildly rewarded or badly whipsawed. For Eli Lilly shareholders, the return over the past year was 23.5%, including dividends.
- Sat 02 Jan | Indian Pharma Post | Lilly offers $100 savings on Zepbound for first two monthly fills in new year promotion
  https://www.indianpharmapost.com/news/lilly-offers-100-savings-on-zepbound-for-first-two-monthly-fills-in-new-year-promotion-22829
  > Eli Lilly is rolling out a limited-time savings programme for its blockbuster weight-loss drug Zepbound (tirzepatide), offering eligible self-paying patients $100 off each of their first two monthly prescriptions as the company seeks to make obesity treatment more accessible in the new year.
- Sat 02 Jan | TIKR.com | Moderna Is “Going to Be the Most Valuable Drug Company in the World,” per Steve Weiss. Eli Lilly Stands in the Way
  https://www.tikr.com/blog/moderna-is-going-to-be-the-most-valuable-drug-company-in-the-world-per-steve-weiss-eli-lilly-stands-in-the-way
  > - Moderna (MRNA) closed at $255.01 on December 31 after gaining approximately 765% in 2026. Investor Steve Weiss believes it will become the world’s most valuable drug company. - Eli Lilly (LLY) is worth approximately $1.18 trillion, more than 11 times Moderna’s market capitalization of $103.18 billion.
Read 78 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ORAS, CLHO, EMFD, EGAL, SKPC.
