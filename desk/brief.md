# Desk brief, Friday, December 11, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 282s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-10 (26.23); Treasury yields to 2026-12-10 (10-year 4.93%).
- **valuation**: ok in 23s (GitHub Actions). LLY: $1.29tn, P/E (last 12 months) 42.9, Forecast P/E (fiscal 2026) 38.4 (the four quarters to Sep 2026)
- **movers**: ok in 11s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-24 NVDA results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 46.6
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 16.7%, median P/E 10.1; cheapest AMOC +108%, MASR +91%, ORWE +76%; dearest BTFH -63%, LCSW -64%, ARAB -66%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 150s (GitHub Actions). 
- **leads**: ok in 71s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 4 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 1 failed, 18 needed a retry (stock_news.py).

## Since the last desk (2026-12-10, closes as of 2026-12-09)
- EGX sessions to cover: 2026-12-10. Flows still missing for: 2026-12-10 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,725.20 (-0.44%); EGX70 EWI 17,062.70 (+0.27%); USD/EGP 54.33 (+0.24%); Gold 21K 5,985.00 (+0.08%); Brent 90.18 (-0.50%); S&P 500 7,046.57 (-2.91%); Nasdaq 23,334.34 (-3.03%); Bitcoin 46,588.00 (-3.84%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): INTC -7.4%, NVDA -5.5%, GOOGL -3.8%, MSFT -3.6%, AAPL -3.1%, JPM -3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - HRHO: No clear trend: 4.9% above its 50-day average and 0.3% below the 200-day; RSI 55, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 42, neither stretched nor washed out; the 50-day average crossed below the 200-day 5 sessions ago; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX GIHD (Gharbia Islamic Housing Development) +10.6%; EGX AMII (Arabian Metal Industries and Industrial Investments) +6.3%; EGX EPCO (Egypt for Poultry) +6.2%; EGX MTIE (MM Group for Industry & International Trade) +5.6%; EGX GOUR (Gourmet Egypt.Com Foods) +5.5%; EGX ELWA (Elwadi for International Investment & Development) -5.6%; US SKYD (Skydance) +7.4%; US FRHC (Freedom Holding) +5.6%; US TEM (Tempus AI) -12.4%; US CIEN (Ciena) -11.6%; US URI (United Rentals) -10.2%; US SYM (Symbotic) -10.2%; US NBIS (Nebius Group) -9.9%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-10 (TradingView's closes; Mubasher's list refused), 195 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (204)
US: 2026-12-10, 833 companies
US week and month: US companies worth $10bn or more (832)
EGX30 heatmap: 2026-12-10, 31 members
US heatmap: 2026-12-10, 100 members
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
- no headlines found
## UNIP -2.5%  Universal Co. for Paper & Packaging Materials-Unipack
- no headlines found

# US 2026-12-10
## SKYD +7.4%  Skydance
- Fri 11 Dec | The Cryptonomist | Skydance stock gains 7.44% but remains below key daily averages
  https://en.cryptonomist.ch/2026/12/11/skydance-stock-analysis-close-693-gain/
  > Skydance stock closed at $6.93 on Thursday, leaving the daily technical outlook mixed. Price holds above the 20-session EMA but remains below longer daily averages. - Skydance stock closed at $6.93 on Thursday, December 10, 2026, gaining 7.44% from the prior close of $6.45 on volume of 32,851,500 shares.
- Fri 11 Dec | Yahoo Finance | SKYD Stock Heads For A Green Week: Director Adds Shares As Skydance Inks Deal With ‘Avatar’ Fame James Cameron
  https://finance.yahoo.com/markets/stocks/articles/skyd-stock-heads-green-week-065215030.html
  > - Skydance board Director Gerald Cardinale bought 78,055 shares in two transactions. - James Cameron has signed an exclusive deal with Skydance to direct films. - Skydance became the leading U.S. TV distributor, capturing 14.4% of October viewing.
- Fri 11 Dec | Media Play News | James Cameron Deal, Insider Purchase Lift Skydance Stock Price 7.4%
  https://www.mediaplaynews.com/james-cameron-deal-insider-purchase-lift-skydance-stock-price-7-4/
  > Skydance’s stock price closed up 7.4% Dec. 10, on a day when nearly every media company’s stock finished in the red. “Incredibly excited to welcome my good friend and visionary filmmaker James Cameron to the Skydance family,” CEO David Ellison posted on social media.
- Fri 11 Dec | BigGo Finance | Skydance Taps James Cameron in Exclusive Deal as Stock Slips After 8% Surge
  https://finance.biggo.com/news/5f967058-735b-43b3-9a81-763a15951bd7
  > Skydance Taps James Cameron in Exclusive Deal as Stock Slips After 8% Surge Skydance Corporation (NYSE:SKYD) said Thursday it has signed an exclusive partnership with James Cameron and his production and technology company Lightstorm, making the studio the creative home for the filmmaker's upcoming film and television work.
## FRHC +5.6%  Freedom Holding
- Thu 10 Dec | FinanceFeeds | S&P Affirms International Credit Ratings of Freedom Holding Corp. and Its Key Subsidiaries
  https://financefeeds.com/sp-affirms-international-credit-ratings-of-freedom-holding-corp-and-its-key-subsidiaries/
  > New York, United States, December 10th, 2026, FinanceWire S&P expects Freedom to meet its near-term debt obligations and does not anticipate a material impact from the U.S.
- Thu 10 Dec | StockTitan | Freedom Holding Keeps B- S&P Rating, Gets Negative Outlook
  https://www.stocktitan.net/news/FRHC/s-p-affirms-international-credit-ratings-of-freedom-holding-corp-and-eqpbbmgidilz.html
  > S&P Affirms International Credit Ratings of Freedom Holding Corp. and Its Key Subsidiaries Freedom Holding (FRHC) retained its B- credit rating from S&P Global Ratings, but its outlook moved from positive to negative.
- Thu 10 Dec | finchannel | What Will Happen to Freedom Holding Corp. Clients After the SEC Lawsuit? Timur Turlov Explains
  https://finchannel.com/what-will-happen-to-freedom-holding-corp-clients-after-the-sec-lawsuit-timur-turlov-explains/144783/american-business-trends/2026/12/
  > The head of Freedom Holding Corp., Timur Turlov spoke to journalists about the safekeeping of securities, margin transactions and the potential outflow of funds. Turlov assured them that the company continues to operate and that the dispute with the SEC concerns the accounting for and execution of certain transactions.
- Thu 10 Dec | Investing.com UK | Freedom Holding Corp stock hits 52-week high at 190.62 USD
  https://uk.investing.com/news/stock-market-news/freedom-holding-corp-stock-hits-52week-high-at-19062-usd-93CH-5030744
  (page: did not load (403))
## CPRT +4.5%  Copart
- Fri 11 Dec | Trefis | A 5-Day Winning Streak Has Copart Stock Up 15%
  https://www.trefis.com/stock/cprt/articles/633965/a-5-day-winning-streak-has-copart-stock-up-15/2026-12-11
- Thu 10 Dec | MarketWatch | Copart Inc. stock outperforms competitors on strong trading day
  https://www.marketwatch.com/data-news/copart-inc-stock-outperforms-competitors-on-strong-trading-day-18348a19-7a4b9fa47c72
- Thu 10 Dec | MarketBeat | Copart (NASDAQ:CPRT) Stock Price Up 3.4% Following Insider Buying Activity
  https://www.marketbeat.com/instant-alerts/price-copart-nasdaq-cprt-stock-price-up-34-following-insider-buying-activity-2026-12-10/
- Thu 10 Dec | MarketBeat | Traders Buy High Volume of Put Options on Copart (NASDAQ:CPRT)
  https://www.marketbeat.com/instant-alerts/options-traders-buy-high-volume-of-put-options-on-copart-nasdaq-cprt-2026-12-09/
## SUN +3.5%  Sunoco LP
- Thu 10 Dec | ad-hoc-news.de | Sunoco stock: Barclays raises target to USD 84, keeps Overweight
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/sunoco-stock-barclays-raises-target-to-usd-84-keeps-overweight/70664054
- Wed 09 Dec | Yahoo Finance Singapore | Sunoco LP (SUN) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/SUN/
- Wed 09 Dec | Yahoo Finance UK | Is It Worth Investing in Sunoco LP (SUN) Based on Wall Street's Bullish Views?
  https://uk.finance.yahoo.com/news/worth-investing-sunoco-lp-sun-133004640.html
- Wed 09 Dec | Investing.com South Africa | Form 4 Sunoco LP Unit: Brian A. Hand (EVP-Chief Sales Officer) For: 5 December By Investing.com
  https://za.investing.com/news/stock-market-news/form-4-sunoco-lp-unit-brian-a-hand-evpchief-sales-officer-for-5-december-93CH-4618299
## MOG.B +3.1%  Moog
- Thu 10 Dec | Yahoo Finance Australia | Moog Inc. (MOG.MX) stock price, news, quote and history
  https://au.finance.yahoo.com/quote/MOG.MX/
- Thu 10 Dec | Yahoo! Finance Canada | Moog Inc (MO7A.HA) Interactive Stock Chart - Yahoo Finance
  https://ca.finance.yahoo.com/quote/MO7A.HA/chart/
- Wed 09 Dec | Yahoo Finance Australia | Moog Inc (MO7A.HA) stock price, news, quote and history
  https://au.finance.yahoo.com/quote/MO7A.HA/latest-news/
- Wed 09 Dec | ET Manufacturing | Hical Technologies signs long-term manufacturing deal with US-based Moog for aircraft programmes
  https://manufacturing.economictimes.indiatimes.com/amp/news/aerospace-defence/hical-technologies-signs-long-term-manufacturing-deal-with-us-based-moog-for-aircraft-programmes/136590245
## TEM -12.4%  Tempus AI
- Fri 11 Dec | Trefis | What Are Tempus AI Stock Bulls Missing?
  https://www.trefis.com/stock/tem/articles/634018/what-are-tempus-ai-stock-bulls-missing/2026-12-11
  > What Are Tempus AI Stock Bulls Missing? Today’s big story: Why Love The Yo-Yo Economy?
- Fri 11 Dec | Benzinga | Tempus AI Shares Edge 0.13% Lower in Overnight Trading - Tempus AI (NASDAQ:TEM)
  https://www.benzinga.com/markets/equities/26/12/64064974/tempus-ai-shares-slip-overnight-trading-wells-fargo-coverage
  (page: did not load (403))
- Fri 11 Dec | TradingView | Tempus AI (TEM) Stock Is Trending Overnight: Here's Why
  https://www.tradingview.com/news/benzinga:07836bf43094b:0-tempus-ai-tem-stock-is-trending-overnight-here-s-why/
  (page: only 59 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | Yahoo Finance | Tempus AI (TEM) Investors Shrug Off New Launch. Here’s What Happened
  https://finance.yahoo.com/technology/ai/articles/tempus-ai-tem-investors-shrug-025843225.html
  > Tempus AI (NASDAQ:TEM) is one of the 10 Stocks Bearing the Brunt of Wall Street's Sell-Off. Tempus AI dropped its share price by 12.37 percent on Thursday to close at $54.55 apiece as investors appeared to sell on the news of a new oncology data offering across expanded cancer types.
## CIEN -11.6%  Ciena
- Fri 11 Dec | Trefis | Ciena Stock Fell On All 4 Raised Outlooks This Year. Buy Or Sell?
  https://www.trefis.com/stock/cien/articles/633811/ciena-stock-fell-on-all-4-raised-outlooks-this-year-buy-or-sell/2026-12-11
  > Ciena Stock Fell On All 4 Raised Outlooks This Year. For questions about this article or underlying research, email help@trefis.com. - Sales for the year to October: $6.47 billion, up 36%. The 2027 outlook: $8.6 billion, up 33%, plus a $5 billion buyback, about 15% of the company.
- Fri 11 Dec | TradingView | Ciena Corporation Stock 12‑Month Price Target Cut to $413.1, Implies 77% Upside
  https://www.tradingview.com/news/tradingview:abd48799e1917:0-ciena-corporation-stock-12-month-price-target-cut-to-413-1-implies-77-upside/
  > Ciena Corporation Stock 12‑Month Price Target Cut to $413.1, Implies 77% Upside Less than 1 min read - According to estimates from 19 analysts, Ciena Corporation stock's average price target has fallen from $418.88 to $413.1, with forecasts ranging from $285 to $658 per share
- Fri 11 Dec | TradingView | Ciena Corporation: 12-Monats-Kursziel auf $413,1 gesenkt, Aufwärtspotenzial von 77%
  https://www.tradingview.com/news/tradingview:df4256fa1b38c:0/
  > Ciena Corporation: 12-Monats-Kursziel auf $413,1 gesenkt, Aufwärtspotenzial von 77% Less than 1 min read - Laut Schätzungen von 19 Analysten ist das durchschnittliche Kursziel für die Aktie von Ciena Corporation von $418,88 auf $413,1 gesunken; die Prognosen reichen von $285 bis $658 je Aktie - Gemessen am Schlusskurs vom 10.
- Fri 11 Dec | MEXC | Why Is Ciena (CIEN) Stock Down 11.6% Despite 33% Revenue Growth?
  https://www.mexc.com/learn/article/why-ciena-cien-stock-down-q4-2026-earnings
  (page: did not load (403))
## URI -10.2%  United Rentals
- Fri 11 Dec | Investing.com Canada | Form 4 United Rentals: Andrew B. Limoges (VP, Controller) For: 9 December
  https://ca.investing.com/news/stock-market-news/form-4-united-rentals-andrew-b-limoges-vp-controller-for-9-december-93CH-5008680
  (page: did not load (403))
- Thu 10 Dec | GuruFocus | United Rentals (URI)'s True Worth: A Complete Analysis of Its Market Value
  https://www.gurufocus.com/news/9251300/united-rentals-uris-true-worth-a-complete-analysis-of-its-market-value
  (page: did not load (403))
- Thu 10 Dec | Quantisnow | United Rentals and Sunbelt fall sharply on Dec. 10 with no company-specific news found
  https://www.quantisnow.com/articles/rental-stocks-fell-hardest-in-construction-selloff-and-no-filing-says-why
  (page: did not load (403))
- Thu 10 Dec | StockTitan | United Rentals Controller Limoges Gifts 30 Shares
  https://www.stocktitan.net/sec-filings/URI/form-4-united-rentals-inc-insider-trading-activity-02e10937c4dc.html
  > United Rentals Controller Limoges Gifts 30 Shares Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale.
## SYM -10.2%  Symbotic
- Thu 10 Dec | Investing.com Australia | Symbotic shares fall after SoftBank sells $284M stake By Investing.com
  https://au.investing.com/news/stock-market-news/symbotic-shares-fall-after-softbank-sells-284m-stake-4827473
  (page: did not load (403))
- Thu 10 Dec | Investing.com | Symbotic shares fall after SoftBank sells $284M stake
  https://www.investing.com/news/stock-market-news/symbotic-shares-fall-after-softbank-sells-284m-stake-5080048
  (page: did not load (403))
- Thu 10 Dec | kalkine.ca | Is the Recent Chief Technology Officer Change Behind Symbotic (NASDAQ:SYM) Shares Falling 6.60%?
  https://kalkine.ca/news/technology/is-the-recent-chief-technology-officer-change-behind-symbotic-nasdaqsym-shares-falling-660
  (page: did not load (403))
- Thu 10 Dec | Kalkine | Does a Chief Technology Officer Change Explain Symbotic (NASDAQ:SYM) Shares Falling 6.60% Today?
  https://kalkine.com.au/news/technology/does-a-chief-technology-officer-change-explain-symbotic-nasdaqsym-shares-falling-660-today
  (page: did not load (403))
## NBIS -9.9%  Nebius Group
- Thu 10 Dec | MarketBeat | Nebius Group (NASDAQ:NBIS) Shares Down 9.9% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-nebius-group-nasdaq-nbis-shares-down-99-time-to-sell-2026-12-10/
  > Nebius Group (NASDAQ:NBIS) Shares Down 9.9% - Time to Sell? - Nebius shares fell 9.9% to $90.23 in Thursday trading, with volume 21% above average.
- Thu 10 Dec | scanx.trade | Nebius shares up 12% premarket on CoreWeave earnings boost
  https://scanx.trade/stock-market-news/equity-markets/nebius-group-shares-fall-4-4-ai-competition-funding-concerns/53447125
  > Nebius shares up 12% premarket on CoreWeave earnings boost - Nebius shares rose 11.89% to $149.93 in premarket trading - Q3FY26 earnings due Thursday; consensus expects $907.53 million revenue - Stock remains below 20-day and 50-day moving averages despite bounce [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Thu 10 Dec | www.tokenpost.com | Nebius Shares Drop Nearly 10% After Nvidia’s Form 10-Q Flags Risks
  https://www.tokenpost.com/news/investing/72402
  > (NBIS) shares fell nearly 10% Thursday after Nvidia’s Form 10-Q filing highlighted risks involving partner financing, data-center construction and access to land and power. The stock ended the session at $90.23, down $9.88. The decline adds to recent pressure on Nebius shares, which have also fallen during broader technology-sector selling.
- Thu 10 Dec | Seeking Alpha | Nebius fell 10% amid Nvidia filing risk disclosures (NBIS:NASDAQ)
  https://seekingalpha.com/news/4681378-nebius-fell-10-amid-nvidia-filing-risk-disclosures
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
- 2026-12-11 WMT dividend
- 2026-12-14 META dividend
- 2026-12-14 ORCL results (expected)  <- write its preview

## Views
- due 2026-12-17: The one-year T-bill yield stays above 25% through the December 17 meeting (on track)
- due 2026-12-17: The dollar stays below EGP 56.50 through the central bank's December 17 meeting (on track)
    Views: nothing to change.

## Fair value
- Changed since the last run: MASR +82% -> +91% (medium -> high); ARCC +23% -> +28% (medium -> high); CCAP -59% -> +21% (low -> medium); JUFO +7% -> +5% (high -> medium); PHAR -1% -> -3% (medium -> low); ARAB -64% -> -66% (low -> medium).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.2, +108%), MASR (P/E 4.4, +91%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, QNBE, MHOT, MTIE, ZMID, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-11. Open each story before using it.
## COMI  (8 leads)
- Fri 11 Dec | شبكة تواصل الإخبارية | لدعم المباني المستدامة.. البنك التجاري الدولي يعزز التمويل الأخضر للقطاع العقاري
  https://twaslnews1.twaslnews.com/9320881/
  (page: did not load (403))
- Thu 10 Dec | الوطن | وظائف خالية في بنك CIB.. فرص عمل جديدة بمعرض الغرفة التجارية الأمريكية للتوظيف
  https://www.elwatannews.com/news/details/8414518
  > وظائف خالية في بنك CIB.. فرص عمل جديدة بمعرض الغرفة التجارية الأمريكية للتوظيف أعلن البنك التجاري الدولي مصر CIB مشاركته في معرض الغرفة التجارية الأمريكية للتوظيف، الذي يُعقد يومي 11 و12 ديسمبر 2026، بفندق The Nile Ritz-Carlton بالقاهرة، ضمن جهوده لاستقطاب الكفاءات والكوادر الشابة وأصحاب الخبرات للعمل بالقطاع المصرفي.
- Thu 10 Dec | جريدة الدستور | CIB يشارك في قرض مشترك بقيمة 326 مليون دولار لتمويل مشروعي «نفرتيتي» و«حورس»
  https://www.dostor.org/5808864
  (page: did not load (403))
## TMGH  (4 leads)
- Thu 10 Dec | جريدة المال | عمر طلعت مصطفى: سائح الجولف ينفق 3 إلى 4 أضعاف السائح العادي
  https://almalnews.com/2152972/عمر-طلعت-مصطفى-سائح-الجولف-ينفق-3/
  > أكد عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، أن تنشيط سياحة الجولف في مصر يمثل فرصة لزيادة الإيرادات السياحية وتعزيز الاستفادة من الملاعب القائمة، مشيرًا إلى أن سائح الجولف ينفق ما يتراوح بين 3 و4 أضعاف متوسط إنفاق السائح العادي.
- Thu 10 Dec | جريدة المال | عمر طلعت مصطفى: الاحتكاك بالعملاء خلال تسليم وحدات مدينتي شكل رؤيتي لتطوير الأعمال ورفع جودة الحياة
  https://almalnews.com/2152971/عمر-طلعت-مصطفى-الاحتكاك-بالعملاء-خلال-تسليم/
  > كشف عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة ورئيس الاتحاد المصري للجولف، أن احتكاكه المباشر بالعملاء خلال المراحل الأولى لتسليم الوحدات السكنية في مدينتي كان نقطة انطلاق لتركيزه على تطوير الخدمات وتحسين جودة الحياة داخل المدن التابعة للمجموعة.
- Wed 09 Dec | نيوز رووم | «طلعت مصطفى» تراهن على 3 ملايين سائح سنويًا.. توسع فندقي إلى 5 آلاف غرفة
  https://www.newsroom.info/493730
  > «طلعت مصطفى» تراهن على 3 ملايين سائح سنويًا.. توسع فندقي إلى 5 آلاف غرفة
## ETEL  (8 leads)
- Fri 11 Dec | Data Center Dynamics | Telecom Egypt launches new domestic subsea cable and cable landing station
  https://www.datacenterdynamics.com/en/news/telecom-egypt-launches-new-domestic-subsea-cable-and-cable-landing-station/
  > Telecom Egypt has launched a new cable landing station and domestic subsea cable. The company this month announced a “major milestone in its international infrastructure expansion” with the first subsea cable landing at its new Sharm El Sheikh landing point.
- Fri 11 Dec | شبكة تواصل الإخبارية | المصرية للاتصالات تعين نائبين للرئيس التنفيذي وتستبدل مراقب حساباتها لعام 2026
  https://twaslnews1.twaslnews.com/9251962/
  (page: did not load (403))
- Thu 10 Dec | القاهرة 24 | المصرية للاتصالات تعين محمد سامي نائبًا للرئيس التنفيذي للموارد البشرية
  https://www.cairo24.com/2544713
  > المصرية للاتصالات تعين محمد سامي نائبًا للرئيس التنفيذي للموارد البشرية
- Thu 10 Dec | TradingView | REG - Telecom Egypt S.A.E - Conslidated FS prepared with IFRSs for 9 Months
  https://www.tradingview.com/news/reuters.com,2026-12-10:newsml_RSJ7805Ga:0-reg-telecom-egypt-s-a-e-conslidated-fs-prepared-with-ifrss-for-9-months/
  > REG - Telecom Egypt S.A.E - Conslidated FS prepared with IFRSs for 9 Months RefinitivLess than 1 min read RNS Number : 7805G Telecom Egypt S.A.E 10 December 2026    Consolidated Financial Statements For The Nine Months Ended September 30, 2026 [Figures on the page: consolidated; nine months. Check which one each figure is.]
- Thu 10 Dec | followict | كريم كامل نائبًا للرئيس التنفيذي للشؤون التجارية للأفراد بالمصرية للاتصالات
  https://followict.news/كريم-كامل-نائبًا-للرئيس-التنفيذي-للشؤ/
- Thu 10 Dec | اليوم السابع | من هو كريم كامل الذي تولى قيادة الشؤون التجارية بالمصرية للاتصالات؟
  https://www.youm7.com/story/2026/12/10/من-هو-كريم-كامل-الذي-تولى-قيادة-الشؤون-التجارية-بالمصرية/7650230
- Thu 10 Dec | جريدة البورصة | "المصرية للاتصالات" تعين "كامل" و"سامي" نائبين للرئيس التنفيذي
  https://alborsaanews.com/2026/12/10/2012651
- Thu 10 Dec | جريدة المال | المصرية للاتصالات تعين نائبين للرئيس التنفيذي للشئون التجارية والموارد البشرية
  https://almalnews.com/2152913/المصرية-للاتصالات-تعين-نائبين-للرئيس-التنفيذي-للشئون/
## PHDC  (3 leads)
- Thu 10 Dec | جريدة المال | بالم هيلز للتمور: 2500 طن إنتاج مستهدف في 2026.. وخطة لزيادته إلى 10 آلاف بحلول 2030
  https://almalnews.com/2153129/بالم-هيلز-للتمور-2500-طن-إنتاج-مستهدف/
  > تدرس شركة «بالم هيلز للتمور» دخول السوق البرازيلية، خلال الفترة المقبلة، مستفيدة من إعفاء التمور من الرسوم الجمركية هناك، بالتزامن مع تنفيذ خطة استثمارية لزيادة إنتاجها السنوي إلى 10 آلاف طن بحلول عام 2030، مقابل نحو 2500 طن مستهدفة خلال 2026.
- Thu 10 Dec | أموال الغد | «بالم هيلز للتمور» تستهدف رفع إنتاجها إلى 10 آلاف طن بحلول 2030 والتوسع في السوق البرازيلي
  https://amwalalghad.com/2026/12/10/بالم-هيلز-للتمور-تستهدف-رفع-إنتاجها/
  > قال المهندس إيهاب هلال، رئيس مجلس إدارة شركة «تمور بالم هيلز»، إن الشركة تستهدف زيادة إنتاجها من التمور إلى 10 آلاف طن سنويًا بحلول عام 2030، مقابل 2500 طن خلال 2026، في إطار استكمال التوسعات الزراعية بمزرعتها في الواحات البحرية.
- Wed 09 Dec | YouTube | شقتك استلام فوري بإطلالة مفتوحة على اللاندسكيب في (بالم هيلز الإسكندرية)
  https://youtu.be/7RdsS1qxB_4
  (page: did not load (429))
## SWDY  (8 leads)
- Thu 10 Dec | جريدة باور نيوز الاخبارية | بحضور السفير التركي.. أحمد السويدي استضاف وفدًا صناعيًا تركيًا لبحث فرص إقامة مصانع في مصر
  https://powernews.cc/?p=296217
  > «السويدي للتنمية الصناعية» استعرضت فرص الاستثمار في الأراضي الصناعية المرفَّقة ودور أكاديمية السويدي الفنية في تأهيل الكوادر الصناعية استقبل المهندس أحمد السويدي، الرئيس التنفيذي والعضو المنتدب لشركة السويدي إليكتريك، بمقر الشركة وفدًا من مصدري الصناعات الكهربائية والإلكترونية في تركيا ، ضمن فعاليات ملتقى الاستثمار الصناعي المصري–التركيا الذي نظمته شركة السويدي.
- Thu 10 Dec | جريدة المال | السويدي تستقبل وفدًا تركيًا من 30 شركة لبحث إقامة مصانع جديدة بمصر
  https://almalnews.com/2153000/السويدي-تستقبل-وفدًا-تركيًا-من-30-شركة/
  > استضاف المهندس أحمد السويدي، الرئيس التنفيذي والعضو المنتدب لشركة السويدي إليكتريك، وفدًا يضم 30 ممثلًا عن شركات صناعية تركية، لبحث فرص إقامة مصانع جديدة في مصر، واستكشاف مجالات التعاون الصناعي وتوطين عدد من الصناعات، وذلك بحضور صالح موطلو شن، سفير تركيا لدى مصر، والمهندس محمد القماح، رئيس مجلس الإدارة والعضو المنتدب لشركة السويدي للتنمية الصناعية.
- Thu 10 Dec | شبكة تواصل الإخبارية | السويدي تستضيف وفدًا صناعيًا تركيًا لبحث إقامة مصانع جديدة في مصر بحضور السفير التركي
  https://twaslnews1.twaslnews.com/9270896/
  (page: did not load (403))
## ORAS  (8 leads)
- Thu 10 Dec | آراب فاينانس | إي اف چي هيرميس مستشارا ماليا لأوراسكوم كونستراكشون في صفقة الاندماج مع OCI
  https://www.arabfinance.com/ar/news/newdetails/إي-اف-چي-هيرميس-مستشارا-ماليا-لأوراسكوم-كونستراكشون-في-صفقة-الاندماج-مع-OCI
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | ايكونومي بلس | خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. خاص: التضخم في مصر.. استقرار أم ارتفاع؟
  https://news.google.com/rss/articles/CBMiUEFVX3lxTE9UY1VsVE55NXpuV3BfV3RLRnE4ZjRrNVIzdXNUSVJKdTVIcHgyQkhFTVNRX3ZVUU04d0VzZEdDQkxtaVJjTmhGd1NHcndDb3ZH?oc=5
  > خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. مصر تخطط لطرح 10 شركات بالبورصة المصرية خلال 2027 "المالية" تسعى لجمع 44 مليار جنيه من إصلاحات تسعير المعاملات والضرائب الدولية "البترول" تسند 27 قطاعًا للتنقيب عن الذهب والفوسفات إلى 11 شركة [Figures on the page: unaudited or preliminary; first half; one quarter. Check which one each figure is.]
- Thu 10 Dec | Stibbe | Stibbe represented NNS on its public offer for OCI Global, facilitating the strategic combination between OCI and Orascom Construction
  https://www.stibbe.com/publications-and-insights/stibbe-represented-nns-on-its-public-offer-for-oci-global-facilitating
  (page read: it never names the company, so probably not about it: skip)
## FWRY  (8 leads)
- Fri 11 Dec | أخبار عجمان | "مالية عجمان" تطلق خدمة الدفع الفوري عبر «آني» على منصة "سداد عجمان" في جيتكس جلوبال 2026
  https://ajmannews.ae/news.php?id=153621&cat_id=1
  > أطلقت دائرة المالية في عجمان خدمة الدفع الفوري عبر "آني" منصة الدفع الفوري الوطنية، على منصة الدفع الحكومي الموحد "سداد عجمان" وذلك ضمن مشاركتها في معرض "جيتكس جلوبال 2026" تحت مظلة منصة حكومة عجمان.
- Thu 10 Dec | آراب فاينانس | الرقابة المالية توافق على نشر إفصاح فوري لزيادة رأس المال
  https://www.arabfinance.com/ar/news/newdetails/الرقابة-المالية-توافق-على-نشر-إفصاح-فوري-البنوك-لزيادة-رأس-المال
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 09 Dec | المصري اليوم | فوري تعتزم مضاعفة رأسمالها المصدر والمدفوع.. والرقابة المالية تقر الإجراءات
  https://www.almasryalyoum.com/news/details/4433520
  > فوري تعتزم مضاعفة رأسمالها المصدر والمدفوع.. والرقابة المالية تقر الإجراءات
## ABUK  (4 leads)
- Thu 10 Dec | مصر تايمز | أبوقير للأسمدة يفوز على سموحه بهدف دون رد ليرتفع رصيده إلى 8 نقاط
  https://www.masrtimes.com/787670
  > أبوقير للأسمدة يفوز على سموحه بهدف دون رد ليرتفع رصيده إلى 8 نقاط فاز الفريق الأول لكرة القدم بنادي أبوقير للأسمدة على نظيره سموحه بهدف دون رد في المباراة التي جمعت بينهما مساء اليوم على ستاد الإسكندرية ضمن مباريات الجولة العاشرة من مسابقة دوري أورا. سجل اللاعب برينس توينيبواه هدف المباراة الوحيد في الدقيقة 50.
- Thu 10 Dec | Egypt Oil & Gas | Abu Qir Fertilizers Boosts Abu Qir 2 Efficiency Amid Gas Supply Pressures
  https://egyptoil-gas.com/news/abu-qir-fertilizers-boosts-abu-qir-2-efficiency-amid-gas-supply-pressures/
  > Abu Qir Fertilizers and Chemical Industries Company has completed scheduled maintenance and upgrading of major equipment at its Abu Qir 2 plant, allowing the facility to resume production with higher operational efficiency, according to a disclosure submitted to the Egyptian Exchange (EGX).
- Wed 09 Dec | https://www.youlyou.com/ | أبو قير للأسمدة تنتهي من صيانة وتحديث معدات مصنع أبوقير 2 وتعيد تشغيله
  https://www.youlyou.com/113706
  > 1- أبو قير للأسمدة تنتهي من صيانة وتحديث المعدات الأساسية بمصنع أبوقير 2 وتعيد تشغيله بكفاءة أعلى 2- الشركة تستهدف رفع كفاءة التشغيل واستدامة الإنتاج وزيادة الاستفادة من أصولها الإنتاجية 3- صافي أرباح أبو قير للأسمدة المجمعة يرتفع 103% إلى 12.97 مليار جنيه خلال أول 9 شهور من 2026 [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
## HRHO  (8 leads)
- Fri 11 Dec | أراجيك - Arageek | إي إف جي القابضة تعتمد تقنية Raid AI المصرية لكشف التزييف العميق
  https://www.arageek.com/إي-إف-جي-القابضة-تعتمد-تقنية-raid-ai-المصرية
  > - إي إف جي القابضة تتعاون مع الشركة الناشئة المصرية Raid AI. - النظام يكشف المحتوى المزيف في الفيديو والصوت والصور والمستندات. - من المقرر تشغيله في المجموعة بالكامل يوم 1 يناير 2027.
- Thu 10 Dec | الشرق بلومبرغ | "إي إف جي هيرميس": التضخم ورفع أسعار الوقود يزيدان من فرص رفع الفائدة في مصر
  https://asharqbusiness.com/economics/159901/التضخم-ورفع-أسعار-الوقود-يزيدان-من-فرص-رفع-الفائدة-في-مصر/
  > يرى بنك الاستثمار الإقليمي "إي إف جي هيرميس" أن تسارع التضخم في مصر خلال شهر نوفمبر ورفع أسعار الوقود يزيدان من فرص أن يرفع البنك المركزي أسعار الفائدة مرة أخرى.
- Thu 10 Dec | آراب فاينانس | إي اف چي هيرميس مستشارا ماليا لأوراسكوم كونستراكشون في صفقة الاندماج مع OCI
  https://www.arabfinance.com/ar/news/newdetails/إي-اف-چي-هيرميس-مستشارا-ماليا-لأوراسكوم-كونستراكشون-في-صفقة-الاندماج-مع-OCI
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## CLHO  (1 leads)
- Thu 10 Dec | اليوم السابع | صفقات الكبار بالبورصة.. مبيعات في كليوباترا وCIB وشراء في أبوقير والنساجون
  https://www.youm7.com/story/2026/12/10/صفقات-الكبار-بالبورصة-مبيعات-في-كليوباترا-وCIB-وشراء-في-أبوقير/7649940
  > سجلت تعاملات الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم بالبورصة المصرية خلال جلسة تداول أمس الأربعاء، تنفيذ 26 عملية على أسهم 17 شركة، تضمنت 9 عمليات شراء بإجمالي 8.085 مليون سهم، مقابل 17 عملية بيع بإجمالي 1.225 مليون سهم، وفقًا لبيانات التعاملات المعلنة.
## JUFO  (2 leads)
- Fri 11 Dec | Food Business Middle East & Africa | Juhayna expands business strategy with merger of subsidiaries
  https://www.foodbusinessmea.com/juhayna-expands-business-strategy-with-merger-of-subsidiaries/
  > Juhayna expands business strategy with merger of subsidiaries EGYPT – Juhayna Food Industries, a leader in Egypt’s food sector, has moved to consolidate its operations with the merger of four of its subsidiaries: Elmasreya for Dairy Products Company, Eldawleya Modern Food Industries Company, Egyptian Food Industries Company (Egyfood), and El Marwa Food Industries.
- Thu 10 Dec | شبكة تواصل الإخبارية | Juhayna Hosts a Delegation of 40 Global Dairy Industry Leaders on Global Dairy Farmers’ First Visit to the Middle East
  https://twaslnews1.twaslnews.com/9275144/
  (page: did not load (403))
## MFPC  (2 leads)
- Thu 10 Dec | آراب فاينانس | موبكو: خطة صيانة للمصانع لحين تحسين ظروف التشغيل
  https://www.arabfinance.com/ar/news/25837
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (2 leads)
- Thu 10 Dec | موقع الصفحة الأولى | تسريب فاتورة بالشرقية للدخان تفيد استئجار سيارة بـ30 ألف دولار من أبوغالى تورز
  https://www.safha1.com/17389
  > لخدمة الرئيس التنفيذى والعضو المنتدب لايسترن كومبانى تسريب فاتورة بالشرقية للدخان تفيد استئجار سيارة بـ30 ألف دولار من أبوغالى تورز هزة قد تؤدى إلى تصديع مجلس غدارة الشركة الشرقية للدخان "إيسترن كومبانى" بعد تسريب مستندات تكشف تعامل الشركة بالعملة الاجنبية فى تأجير السيارات لقيادات الشركة.
- Thu 10 Dec | شبكة تواصل الإخبارية | عرض إماراتي لتطوير أرض الشرقية للدخان بالجيزة.. صفقة مرتقبة لاستغلال مقر الشركة القديم
  https://twaslnews1.twaslnews.com/9244163/
  (page: did not load (403))
## EFIH  (8 leads)
- Thu 10 Dec | بوابة الأهرام | تنفيذًا لتكليفات منتدى مصر ..وزير التخطيط يبحث مع «إي فاينانس» دعم القطاعات ذات الأولوية وتوظيف الحلول الرقمية في تطوير الخدمات وتحسين كفاءتها
  https://gate.ahram.org.eg/Massai/News/6030769.aspx
  (page: did not load (403))
- Thu 10 Dec | اخبارك نت | وزير التخطيط يبحث مع «إي فاينانس» تطوير تطبيق «شارك» والخريطة التفاعلية للمشروعات التنموية | أموال الغد
  https://akhbarak.net/news/details/49599740/4/وزير-التخطيط-يبحث-مع-إي-فاينانس-تطوير-تطبيق-شارك-والخريطة-التفاعلية-للمشروعات-التنموية-أموال-الغد
  > بحث وزير التخطيط والتنمية الاقتصادية أحمد رستم مع شركة «إي فاينانس» للاستثمارات المالية والرقمية، آليات التعاون لتطوير وتحديث بيانات تطبيق «شارك»، وتحديث الخريطة المكانية والتفاعلية للمشروعات التنموية، بما يتيح للمواطنين متابعة الاستثمارات العامة المنفذة ومواقعها وتكاليفها في مختلف المحافظات.
- Thu 10 Dec | شبكة تواصل الإخبارية | وزير التخطيط يبحث مع «إي فاينانس» تطوير تطبيق «شارك» وتحديث بياناته
  https://twaslnews1.twaslnews.com/9258367/
  (page: did not load (403))
## EMFD  (1 leads)
- Wed 09 Dec | آراب فاينانس | سعر سهم إعمار مصر للتنمية (EMFD) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/emfd
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Thu 10 Dec | فيتو | مزايا حساب ميجا توفير في بنك القاهرة
  https://www.vetogate.com/5788443
  > مزايا حساب ميجا توفير في بنك القاهرة يبحث الكثير من عملاء بنك القاهرة عن تفاصيل حساب ميجا توفير. وقال مسئولو بنك القاهرة إن العائد يصل إلى 18.75% سنويًا مع حساب ميجا توفير من بنك القاهرة. • عائد تنافسي يصل إلى 18.75% سنويًا. • تغطية تأمينية مجانية على الحياة تصل إلى 200,000 جنيه.
- Thu 10 Dec | خبري نيوز | بنك القاهرة يتيح حساب «ميجا توفير» بعائد تصاعدي وتغطية تأمينية على الحياة
  https://khabrynews.com/217601/
  (page: did not load (403))
- Thu 10 Dec | شبكة تواصل الإخبارية | 100 ألف جنيه في «ميجا توفير» بنك القاهرة.. كم يبلغ العائد؟
  https://twaslnews1.twaslnews.com/9258674/
  (page: did not load (403))
## EGAL  (2 leads)
- Thu 10 Dec | أقرأ 24 | أرباح مصر للألومنيوم 2026: 15.49 مليار جنيه وخطة توسعة 300 ألف طن
  https://iqraa24.com/106446/egyptalum-2026-profits-expansion-300k-tons/
  > الخلاصة في سطر: حققت شركة مصر للألومنيوم إيرادات 53.137 مليار جنيه وصافي أرباح 15.491 مليار جنيه في العام المالي 2025-2026، وتخطط لإضافة 300 ألف طن لطاقتها الإنتاجية بالتعاون مع شركة «ترافيجورا» في مجمع نجع حمادي، ورفع صادراتها من نحو 650 مليون دولار إلى مليار دولار. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Thu 10 Dec | اليوم السابع | مصر للألومنيوم تستهدف إضافة 300 ألف طن للإنتاج.. وخطة لرفع الصادرات إلى مليار دولار
  https://www.youm7.com/story/2026/12/10/مصر-للألومنيوم-تستهدف-إضافة-300-ألف-طن-للإنتاج-وخطة-لرفع/7648906
  > الشركة تحقق إيرادات 53.1 مليار جنيه وأرباحًا بقيمة 15.49 مليار جنيه.. وتخطط للتوسع في الفويل وأقراص الألومنيوم والطاقة المتجددة
## SKPC  (1 leads)
- Wed 09 Dec | Oil & Gas Middle East | Sidi Kerir restart due in 2-3 days
  https://www.oilandgasmiddleeast.com/news/sidi-kerir-saudi-loadings-resume
  (page: did not load (403))
## AAPL  (8 leads)
- Fri 11 Dec | Gotrade | Apple Stock (AAPL) Falls 3.1% as Inflation Data Hits Stocks (Dec 10)
  https://www.heygotrade.com/en/news/apple-aapl-stock-news-december-11-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Apple (AAPL) closed at $341.43 on December 10, 2026, down 3.08%, in line with a broad market sell-off. - The stock now sits 5.38% below its 52-week high of $360.83.
- Fri 11 Dec | Yahoo Finance | Warren Buffett's Favorite Tech Stock Was Apple. Here's What Berkshire's $76 Billion Stake Says Heading Into 2027.
  https://finance.yahoo.com/markets/stocks/articles/warren-buffetts-favorite-tech-stock-002002818.html
  > Warren Buffett's Favorite Tech Stock Was Apple. Here's What Berkshire's $76 Billion Stake Says Heading Into 2027. The late Warren Buffett had one tech stock that he favored above all others: Apple (NASDAQ:AAPL).
- Thu 10 Dec | Yahoo! Finance Canada | Apple Inc. (AAPL19.BK) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/AAPL19.BK/
  (page: did not load (404))
- Thu 10 Dec | Yahoo Finance | Elon Musk's Brother Cashed Out His Last $375,000 in Apple Stock for Tesla While the Bank Threatened to Take Both Houses
  https://finance.yahoo.com/markets/stocks/articles/elon-musks-brother-cashed-last-193010270.html
  > Benzinga and Yahoo Finance LLC may earn commission or revenue on some items through the links below. - Kimbal Musk sold his remaining $375,000 in Apple stock in 2008 to help keep Tesla afloat, despite his bank threatening foreclosure on both of his homes.
- Thu 10 Dec | Nasdaq | Nvidia and Apple Stocks: Wall Street Says to Buy 1 and Avoid the Other in 2027
  https://www.nasdaq.com/articles/nvidia-and-apple-stocks-wall-street-says-buy-1-and-avoid-other-2027
- Thu 10 Dec | Yahoo Finance | ‘The Single Best Buy Here Is Apple,’ Dan Ives Says. He Calls It a $450 to $500 Stock. Here’s What That Would Mean for a 67-Year-Old With 500 Apple Shares
  https://finance.yahoo.com/markets/stocks/articles/single-best-buy-apple-dan-171315097.html
- Thu 10 Dec | The Motley Fool | Apple Crushed the Rest of the “Magnificent Seven” This Year. Could It Do the Same in 2027?
  https://www.fool.com/investing/2026/12/10/apple-crushed-the-rest-of-the-magnificent-seven-this-year-could-it-do-the-same-in-2027/
- Thu 10 Dec | TradingView | Apple stock overvalued? Morningstar flags AAPL and Take-Two shares to sell
  https://www.tradingview.com/news/invezz:0fe3bd7c5094b:0-apple-stock-overvalued-morningstar-flags-aapl-and-take-two-shares-to-sell/
## MSFT  (8 leads)
- Fri 11 Dec | Seeking Alpha | Microsoft rushes security update for second critical flaw this week
  https://seekingalpha.com/news/4681486-microsoft-rushes-security-update-for-second-critical-flaw-this-week
  (page: did not load (403))
- Fri 11 Dec | FourWeekMBA | Microsoft Paid $27B for LinkedIn; in MSFT Stock, $195B Now
  https://fourweekmba.com/ai-microsoft-paid-27b-for-linkedin-in-msft-stock-195b-now/
  > Microsoft paid $27.0 billion, mostly in cash, for LinkedIn, its filing shows. Had that money bought Microsoft stock at the 8 December 2016 close of $61.01, it would be worth about $195.4 billion at Thursday’s close of $441.60, by our arithmetic. Microsoft’s shares now trade at 7.24 times their 8 December 2016 close.
- Fri 11 Dec | blockchain.news | Microsoft (MSFT) Stock Price Prediction: $436.45 tests lower Bollinger support as analysts still see room to $710
  https://blockchain.news/news/20261211-price-prediction-msft-43645-tests-lower-bollinger-support-as
  > Price action has weakened faster than the analyst backdrop Microsoft (MSFT) is trading at $436.45, down 4.05% over the last 24 hours, after moving inside a $463.76 to $436.39 range.
- Fri 11 Dec | TradingView | Key facts: Microsoft Risks; The New York Times Sues Microsoft, OpenAI
  https://www.tradingview.com/news/tradingview:feb6f1de23558:0-key-facts-microsoft-risks-the-new-york-times-sues-microsoft-openai/
  > Key facts: Microsoft Risks; The New York Times Sues Microsoft, OpenAI Less than 1 min read - Cleveland Research said a recent service outage may weigh on Microsoft 365, while weaker Azure and AI sales and reliance on outside computing capacity pose challenges for Microsoft (MSFT).
- Fri 11 Dec | FourWeekMBA | Whale Rock Ranks Meta 1st of 40 Stocks; Microsoft Is New
  https://fourweekmba.com/ai-whale-rock-ranks-meta-1st-of-40-stocks-microsoft-is-new/
- Fri 11 Dec | Yahoo Finance | Microsoft Corp (MSF0.HA) Stock Price, News, Quote & History
  https://finance.yahoo.com/quote/MSF0.HA/latest-news/
- Thu 10 Dec | TradingNEWS | Microsoft (MSFT) Slides to $457.89 on EU Gatekeeper and China Cloud Probe; 48% Azure Growth Puts $490 in Reach
  https://www.tradingnews.com/news/microsoft-msft-slides-to-457-89-on-eu-gatekeeper-and-china-cloud-probe-48-percent-azure-growth-puts-490-usd-in-reach
- Thu 10 Dec | FXLeaders | MSFT Stock Breaks $450 as Microsoft Dividend Yield Trails Treasury Bonds while AI Costs Rise
  https://www.fxleaders.com/news/2026/12/10/msft-stock-breaks-450-as-microsoft-dividend-yield-trails-treasury-bonds-while-ai-costs-rise/
## NVDA  (8 leads)
- Fri 11 Dec | Invezz | Nvidia stock loses all gains from Huang's return: what's next for NVDA in 2027?
  https://invezz.com/pk/news/2026/12/11/nvidia-stock-loses-all-gains-from-huangs-return-whats-next-for-nvda-in-2027/
  (page: did not load (403))
- Fri 11 Dec | Techzine Global | Nvidia’s stock price returns to lows before CEO’s return
  https://www.techzine.eu/news/privacy-compliance/146518/nvidias-stock-price-returns-to-lows-before-ceos-return/
  (page: did not load (403))
- Fri 11 Dec | CNN | GOP Sen. Rand Paul called for a stock trading ban, after buying Nvidia shares amid the spy scandal
  https://www.cnn.com/2026/12/11/politics/stock-trade-ban-nvidia-scandal-vis
  > Rand Paul has been adamant that Congress should ban stock trading — not just for lawmakers but for the president and judiciary too, writing on social media on Monday: “Ban stock trading across ALL branches of government.”
- Fri 11 Dec | Crypto Briefing | Nvidia stock risk rises amid investigations and leadership concerns: Motley Fool
  https://cryptobriefing.com/nvidia-stock-risk-rises-amid-investigations-and-leadership-concerns-motley-fool/
  > Nvidia’s stock faces an elevated risk profile, as reported by Motley Fool, due to ongoing investigations involving regulatory compliance and leadership challenges. The scrutiny extends from the SEC, DOJ, and Commerce Department, raising concerns about potential export-control violations and CEO Jensen Huang’s conduct.
- Fri 11 Dec | The Motley Fool | How Risky Is Nvidia Stock Right Now?
  https://www.fool.com/investing/2026/12/11/how-risky-is-nvidia-stock-right-now/
- Fri 11 Dec | Yahoo Finance | Nvidia Stock Faces Export Probe And AI Project Funding Risks
  https://finance.yahoo.com/markets/stocks/articles/nvidia-stock-faces-export-probe-081307505.html
- Fri 11 Dec | Bloomberg.com | Watch AI Fears Hit Global Stock Markets, Nvidia Tightens Chip Controls
  https://www.bloomberg.com/news/videos/2026-12-11/daybreak-europe-12-11-2026-video
- Fri 11 Dec | Yahoo Finance | Nvidia’s woes aggravate US stocks dive: Investopedia editor-in-chief
  https://finance.yahoo.com/markets/stocks/articles/nvidia-woes-aggravate-us-stocks-080000032.html
## AMZN  (8 leads)
- Fri 11 Dec | The Motley Fool | Amazon Wants to Challenge Nvidia With Its AI Chip. Is This a Winning Strategy?
  https://www.fool.com/investing/2026/12/11/amazon-wants-to-challenge-nvidia-with-its-ai-chip-is-this-a-winning-strategy/
  > Amazon (AMZN -2.97%) wants to become more than a company that rents computing power to businesses. It also wants to build the chips that power artificial intelligence (AI). 1, Amazon unveiled Trainium3SR, a new system designed to accelerate AI responses. It also shared an encouraging update on Trainium4, its next-generation AI chip.
- Fri 11 Dec | blockchain.news | Amazon (AMZN) Stock Price Prediction: $248 tests the lower Bollinger Band as analysts keep their bullish stance
  https://blockchain.news/news/20261211-price-prediction-amzn-248-tests-the-lower-bollinger-band
  > Price action: a pullback into support, not a clean breakdown Amazon (AMZN) is trading at $248.39, down 2.76% over the last 24 hours, after moving inside a $258.81 to $248.15 range. The stock is now below its 7-day, 20-day, 50-day, 200-day, 12-day EMA, and 26-day EMA, which puts the short-term tape in a bearish alignment.
- Fri 11 Dec | Albert Lea Tribune | Who is using the cloud of Amazon, and what for?
  https://www.albertleatribune.com/sponsored-content/who-is-using-the-cloud-of-amazon-and-what-for-e0ed1318
  > When the people think about Amazon, it is easy for them to forget that the gigantic retailer has built also a whole world of virtual computing, which has changed in a fundamental way the business in America, and in particular the small business.
- Fri 11 Dec | 디자인 나침반 | Amazon Web Services Unveils New Brand Identity Made of Small Blocks
  https://designcompass.org/en/2026/12/11/aws-rebrand-koto-building-blocks/
  (page read: it never names the company, so probably not about it: skip)
- Fri 11 Dec | CoinMarketCap | Amazon Tokenized Stock (Robinhood) price today, AMZN to USD live price, marketcap and chart
  https://coinmarketcap.com/currencies/amazon-tokenized-stock-robinhood/
- Thu 10 Dec | TipRanks | Amazon’s Cloud Demand Is Strong. Here’s Why One Analyst Thinks It Could Get Even Stronger
  https://www.tipranks.com/news/amazons-cloud-demand-is-strong-heres-why-one-analyst-thinks-it-could-get-even-stronger
- Thu 10 Dec | TradingKey | Amazon.com Inc Stock (AMZN) Moved Down by 3.04% on Dec 10: Facts Behind the Movement
  https://www.tradingkey.com/news/market-movers/262344484-market-movers-amzn-20261210
- Thu 10 Dec | Traders Union | Amazon stock stays above the 200-day moving average as oversold signals limit further selling
  https://tradersunion.com/news/stocks/show/4655916-amazon-slides-3-21percent-to-usd249-72/
## GOOGL  (8 leads)
- Fri 11 Dec | The Cryptonomist | Alphabet stock drops 3.74%, closing below all three daily EMAs
  https://en.cryptonomist.ch/2026/12/11/googl-alphabet-stock-analysis-closes-27198/
  > Alphabet stock fell 3.74% on Thursday, closing at $271.98. The price sits below all three daily exponential averages, keeping the bearish daily bias intact. - Alphabet stock closed Thursday at $271.98, below the 20-session EMA at $286.50, the 50-session EMA at $301.35, and the 200-session EMA at $318.67.
- Fri 11 Dec | The Cryptonomist | Alphabet stock Analysis closes at $268.34, down 3.68%
  https://en.cryptonomist.ch/2026/12/11/goog-alphabet-stock-analysis-closes-26834/
  > - Alphabet closed at $268.34 on Thursday, down 3.68% from the previous close of $278.59. - Daily RSI14 is 37.62, below the neutral 50 level but above oversold territory. - The daily MACD histogram is positive at 0.8, while both MACD lines remain below zero. - Hourly RSI14 is 28.92, in oversold territory.
- Fri 11 Dec | Wisevoter | Alphabet's GOOG Shares Fall 3.68 Percent to Lowest Close Since Nov. 20 as Stocks Sell Off
  https://wisevoter.com/world/us/2026/12/11/alphabet-goog-shares-fall-lowest-close
  > Alphabet's GOOG Shares Fall 3.68 Percent to Lowest Close Since Nov. 20 as Stocks Sell Off 9 and projected two more increases in 2027, and the S&P 500 fell 2.91 percent on Thursday. 11, 2026, 3:11 a.m. Alphabet Class C shares (GOOG) closed at $268.34 on Thursday, Dec.
- Fri 11 Dec | Blockchain News | Alphabet (GOOGL) Stock Price Prediction: $267.82 tests the lower Bollinger Band after a sharp 24-hour slide
  https://blockchain.news/news/20261211-price-prediction-googl-26782-tests-the-lower-bollinger-band
  > Price action: a fast reset into support Alphabet (Google) (GOOGL) closed at $267.82 after a 4.85% 24-hour decline, with the session range running from $283.02 down to $267.52. That leaves the stock trading beneath its 7-day, 20-day, 50-day and 200-day moving averages, which is a clean bearish alignment rather than a one-off dip.
- Fri 11 Dec | ad-hoc-news.de | Alphabet stock falls 2.33% to EUR 248.53 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/alphabet-stock-falls-2-33-prozent-to-eur-248-53-before-xetra/70664894
- Thu 10 Dec | GuruFocus | Is Alphabet Inc (GOOGL) a Bargain After 3.7% Drop? GF Value Says Undervalued
  https://www.gurufocus.com/news/9251218/is-alphabet-inc-googl-a-bargain-after-37-drop-gf-value-says-undervalued
- Thu 10 Dec | www.tokenpost.com | Apple, Nvidia and Alphabet Among at Least 66 Issuers Opposing SEC Stock Token Plan
  https://www.tokenpost.com/news/regulation/72459
- Thu 10 Dec | Yahoo Finance | Alphabet (GOOGL) Falls More Steeply Than Broader Market: What Investors Need to Know
  https://finance.yahoo.com/markets/stocks/articles/alphabet-googl-falls-more-steeply-214505415.html
## META  (8 leads)
- Fri 11 Dec | marketscreener.com | Meta to Impose Restrictions on Personal Assistants' Access to WhatsApp
  https://www.marketscreener.com/news/meta-to-impose-restrictions-on-personal-assistants-access-to-whatsapp-ce7850d8df8ef321
  (page: did not load (403))
- Fri 11 Dec | Seeking Alpha | AI startup Instinct expands beyond WhatsApp as restrictions loom (META:NASDAQ)
  https://seekingalpha.com/news/4681498-ai-startup-instinct-expands-beyond-whatsapp-as-restrictions-loom
  (page: did not load (403))
- Fri 11 Dec | https://www.mexc.co/ | MEXC Cash Dividend Settlement for META and STRC Stock Futures
  https://www.mexc.co/en-US/announcements/article/mexc-cash-dividend-settlement-for-meta-and-strc-stock-futures-17827791540286
  > In accordance with the dividend distribution schedules of the underlying companies, META (Meta Platforms, Inc.), STRC (Strategy Inc Series A PrefeSTRC (Strategy Inc Series A Prefe Stock Futures will undergo a cash dividend settlement. Users holding positions in the relevant Stock Futures are advised to take note of the following information.
## TSLA  (8 leads)
- Fri 11 Dec | The Motley Fool | Elon Musk Is Saving Tesla's Best Chip for Optimus. Here's the Supplier That Wins.
  https://www.fool.com/investing/2026/12/11/elon-musk-is-saving-teslas-best-chip-for-optimus-heres-the-supplier-that-wins/
  > By Chris Neiger – - Taiwan Semiconductor is a key manufacturer of Tesla's advanced AI5 chip. Tesla (TSLA -0.33%) CEO Elon Musk has big plans for the company's future, even if they don't involve a merger with Space Exploration Technologies (for now).
- Fri 11 Dec | PrimeXBT | SpaceX and Tesla end merger talks after failing to agree on Tesla’s valuation
  https://primexbt.com/news/spacex-and-tesla-end-merger-talks-after-failing-to-agree-on-teslas-valuation/
  > SpaceX and Tesla have ended merger discussions after their special committees could not agree on Tesla's valuation. Prediction markets cut the odds of an announcement by December 31 to 1.4% YES. SpaceX and Tesla ended discussions over a proposed merger after failing to agree on Tesla's valuation, according to a report by Motley Fool.
- Fri 11 Dec | The Motley Fool | Rivian and Tesla Are Gaining Ground. Lucid Is Going in the Wrong Direction.
  https://www.fool.com/investing/2026/12/11/rivian-tesla-gaining-ground-lucid-going-in-wrong-direction/
  > By Daniel Miller – - Tesla and Rivian posted double-digit U.S. - Lucid's struggles are particularly concerning given the weak comparison to November 2025. That said, Tesla (TSLA -0.33%) and Rivian Automotive (RIVN +1.85%) appear to be gaining sales momentum toward the end of the year.
## JPM  (8 leads)
- Fri 11 Dec | Investing.com India | Airbnb stock rating upgraded by JPMorgan on AI growth, 2027 outlook
  https://in.investing.com/news/stock-market-news/airbnb-stock-rating-upgraded-by-jpmorgan-on-ai-growth-2027-outlook-93CH-5753092
  (page: did not load (403))
- Fri 11 Dec | Investing.com India | Logitech stock rating reiterated Underweight by JPMorgan on earnings risk
  https://in.investing.com/news/stock-market-news/logitech-stock-rating-reiterated-underweight-by-jpmorgan-on-earnings-risk-93CH-5752956
  (page: did not load (403))
- Fri 11 Dec | TradingView | REG - JPMorgan Japanese IT - Final Results
  https://www.tradingview.com/news/reuters.com,2026-12-11:newsml_RSK8384Ga:0-reg-jpmorgan-japanese-it-final-results/
  > REG - JPMorgan Japanese IT - Final Results RNS Number : 8384G JPMorgan Japanese Inv. Trust PLC 11 December 2026 JPMORGAN JAPANESE INVESTMENT TRUST PLC FINAL RESULTS FOR THE YEAR ENDED 30TH SEPTEMBER 2026 Legal Entity Identifier: 549300JZW3TSSO464R15 Information disclosed in accordance with the DTR 4.1.3
- Fri 11 Dec | Banks.am | JPMorgan Chase creates AI lab
  https://banks.am/en/news/fintech/31655
  (page: did not load (403))
- Fri 11 Dec | TipRanks | JPMorgan Affiliates Report Ceasing as Ausgold Substantial Holders
  https://www.tipranks.com/news/company-announcements/jpmorgan-affiliates-report-ceasing-as-ausgold-substantial-holders
- Fri 11 Dec | TipRanks | JPMorgan Affiliates’ Zip Co Voting Interest Drops to 4.67%
  https://www.tipranks.com/news/company-announcements/jpmorgan-affiliates-zip-co-voting-interest-drops-to-4-67
- Fri 11 Dec | TipRanks | JPMorgan’s NEXTDC voting power declines to 5.92%
  https://www.tipranks.com/news/company-announcements/jpmorgans-nextdc-voting-power-declines-to-5-92
- Fri 11 Dec | TipRanks | JPMorgan Chase Affiliates Disclose 5.15% Elsight Holding
  https://www.tipranks.com/news/company-announcements/jpmorgan-chase-affiliates-disclose-5-15-elsight-holding
## XOM  (8 leads)
- Fri 11 Dec | TradingView | Key facts: ExxonMobil wins $12.5B Longtail approval; Uaru begins output
  https://www.tradingview.com/news/tradingview:71ad3735b644b:0-key-facts-exxonmobil-wins-12-5b-longtail-approval-uaru-begins-output/
  > Key facts: ExxonMobil wins $12.5B Longtail approval; Uaru begins output Less than 1 min read - ExxonMobil (XOM) won approval for a $12.5 billion Guyana offshore project. Longtail is designed to process 1.2 billion cubic feet of gas and produce up to 250,000 barrels of condensate daily.
- Fri 11 Dec | Splash247 | Venezuela warns Guyana over ExxonMobil offshore exploration plans
  https://splash247.com/venezuela-warns-guyana-over-exxonmobil-offshore-exploration-plans/
  > Venezuela has objected to plans to resume offshore exploration in Guyana’s Roraima block following ExxonMobil’s acquisition of an 80% interest and operatorship of the acreage. Venezuela’s foreign ministry rejected comments made by Guyanese natural resources minister Vickram Bharrat concerning potential exploration activity in the disputed maritime region.
- Thu 10 Dec | energynews.pro | Guyana Says ExxonMobil Is Joining Roraima Block Disputed by Venezuela
  https://energynews.pro/en/guyana-says-exxonmobil-is-joining-roraima-block-disputed-by-venezuela
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AVGO  (8 leads)
- Fri 11 Dec | Trefis | Are Broadcom’s $50 Billion Guarantees An AI Bubble Risk?
  https://www.trefis.com/stock/avgo/articles/634025/are-broadcom-s-50-billion-guarantees-an-ai-bubble-risk/2026-12-11
  > Are Broadcom’s $50 Billion Guarantees An AI Bubble Risk? Today’s big story: Why Love The Yo-Yo Economy? Broadcom‘s report on Wednesday night was mostly reassuring, because most of its big chip customers pay their own way.
- Fri 11 Dec | www.equiti.com | Broadcom shares rise following robust quarterly earnings results
  https://www.equiti.com/uae-en/news/stock-market/broadcom-shares-rise-following-robust-quarterly-earnings-results/
  (page: did not load (403))
- Fri 11 Dec | Seeking Alpha | Broadcom: Silence Stronger Than Stellar Numbers - Still Buy
  https://seekingalpha.com/article/4976980-broadcom-silence-stronger-than-stellar-numbers-still-buy
  (page: did not load (403))
## BRK.B  (8 leads)
- Fri 11 Dec | The Motley Fool | Warren Buffett's Successor, Greg Abel, Has 61% of Berkshire Hathaway's $355 Billion Portfolio Invested in 5 Time-Tested Stocks
  https://www.fool.com/investing/2026/12/11/warren-buffett-successor-greg-abel-61-berkshire-hathaway-355-billion-portfolio-invested-in-5-stocks/
  > By Sean Williams – - Berkshire Hathaway has undergone significant changes following the Oracle of Omaha’s retirement at the end of last year and his passing on Dec. - Like his predecessor, Greg Abel believes in concentrating Berkshire’s invested capital into his best ideas. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Fri 11 Dec | The New York Times | Since 2009, Even Buffett Didn’t Beat the Stock Market
  https://www.nytimes.com/2026/12/11/business/buffett-stock-market-dividends-index-funds.html
  (page: did not load (403))
- Fri 11 Dec | MoneyWise.com | 'It mushroomed like an atomic bomb': Warren Buffett turned a neighbor’s $67K into a fortune that could be worth $1B now
  https://moneywise.com/investing/investing-basics/warren-buffett-neighbor-67k-investment-billion
  (page: did not load (403))
## WMT  (8 leads)
- Fri 11 Dec | MarketWatch | Investors hiding out in Walmart, Apple and Costco could be walking into a recession trap, Bank of America warns
  https://www.marketwatch.com/story/investors-hiding-out-in-walmart-apple-and-costco-could-be-walking-into-a-recession-trap-bank-of-america-warns-d6d80c98
  (page: did not load (401))
- Fri 11 Dec | Smartkarma | Primer: Walmart (WALM34 BR) - Dec 2026
  https://www.smartkarma.com/insights/primer-walmart-walm34-br-dec-2026?utm_medium=feed&utm_source=RSS
  (page: did not load (403))
- Fri 11 Dec | Yahoo Finance | Here is What Investors Need to Know About Walmart (WMT) Heading into 2027
  https://finance.yahoo.com/markets/stocks/articles/investors-know-walmart-wmt-heading-025715247.html
  > We just published the list of the 15 Biggest Companies in the World by Market Cap Heading into 2027 and Walmart Inc. (NASDAQ:WMT) ranked 15th on this list. 2026 marked the global market-cap leaderboard undergoing a seismic transformation. Backed by a leadership transition, a consumer-electronics giant surpassed the $5 trillion mark.
## V  (8 leads)
- Fri 11 Dec | Türkiye Today | US hacker says he breached passport and visa systems in six countries
  https://www.turkiyetoday.com/business/us-hacker-says-he-breached-passport-and-visa-systems-in-six-countries-3234303
  > A U.S.-based hacker says he broke into online immigration systems in Nigeria and five other countries, gaining access to the passport details and visa applications of politicians, royals and chief executives. The hacker, Eaton Zveare, presented his findings on Thursday at a cybersecurity conference in London.
- Fri 11 Dec | Smartkarma | Primer: Visa (VISA06 TB) - Dec 2026
  https://www.smartkarma.com/insights/primer-visa-visa06-tb-dec-2026?utm_medium=feed&utm_source=RSS
  (page: did not load (403))
- Fri 11 Dec | The Economic Times | Study: Study visa latest news. Know about study visa process, eligibility
  https://m.economictimes.com/nri/study
  > Quebec has confirmed that it has permanently closed the Quebec Experience Program (PEQ) or will never conduct a second application intake, closing a key permanent residence pathway for international students and foreign workers. The decision, announced recently, follows an unexpectedly high 31,000 applications during the latest intake, against an initial projection of 8,000 to 12,000.
- Fri 11 Dec | Gulf News | Trump orders tougher US visa screening: What applicants need to know
  https://gulfnews.com/amp/story/world/americas/trump-orders-tougher-us-visa-screening-what-applicants-need-to-know-1.500779627
  > Washington: US President Donald Trump has ordered stricter screening of foreign nationals seeking American visas, directing consular officers to examine their views on a range of issues, including violence, government benefits and hostility towards Americans.
- Thu 10 Dec | MarketBeat | Visa (NYSE:V) Shares Down 2.1% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-visa-nyse-v-shares-down-21-should-you-sell-2026-12-10/
- Thu 10 Dec | Smartkarma | Visa (V US) — Earnings Calls, Decks & Events
  https://www.smartkarma.com/entities/visa-inc-class-a-shares/announcements?tab=events&item=521077
- Thu 10 Dec | 24/7 Wall St. | Visa Is Up More Than 25% This Year, and $1,000 From a Decade Ago Is Worth More Than $5,500
  https://247wallst.com/investing/2026/12/10/visa-is-up-more-than-25-this-year-and-1000-from-a-decade-ago-is-worth-more-than-5500/
- Thu 10 Dec | ad-hoc-news.de | Visa stock: Visa selects France for European data centre
  https://www.ad-hoc-news.de/boerse/news/corporate-news/visa-stock-visa-selects-france-for-european-data-centre/70663411
## ORCL  (8 leads)
- Fri 11 Dec | Trefis | Buying Oracle? Watch Its Nearly $29 Billion Cash Gap
  https://www.trefis.com/stock/orcl/articles/634020/buying-oracle-watch-its-nearly-29-billion-cash-gap/2026-12-11
  > Watch Its Nearly $29 Billion Cash Gap Today’s big story: Why Love The Yo-Yo Economy? If you’re deciding whether to buy Oracle before it reports on Monday, Dec 14, after the market closes, the number to watch isn’t cloud growth or the backlog.
- Fri 11 Dec | Simply Wall St | Oracle (ORCL) Faces New Data Center Pushback As Approvals Get Harder
  https://simplywall.st/stocks/us/software/nyse-orcl/oracle/news/oracle-orcl-faces-new-data-center-pushback-as-approvals-get
  > Consider widening your watchlist to other companies building critical digital plumbing for AI infrastructure through 54 AI infrastructure stocks.
- Fri 11 Dec | TipRanks | Oracle (ORCL) Gains a New Bull Ahead of Q2 Earnings on Dec. 14
  https://www.tipranks.com/news/truist-starts-oracle-orcl-coverage-with-a-buy-rating-ahead-of-q2-earnings-says-shares-are-too-cheap-to-ignore
  (page: did not load (403))
- Fri 11 Dec | TIKR.com | Guggenheim’s $400 Target Says Oracle’s Selloff Went Too Far
  https://www.tikr.com/blog/guggenheims-400-target-says-oracles-selloff-went-too-far?ref=yahoofinance&tlnk=yf-261210-7r57m8w9
  > - Guggenheim kept its Buy rating and $400 price target on Oracle on Dec. 10, with the stock 61% below its June high. - Guggenheim hasn’t changed its target in a year, while the Street’s average target has fallen to $231 from $334.
- Fri 11 Dec | Branson Globe | Stock Market Insights: Remembering Warren Buffett - five financial lessons from the Oracle
  https://www.bransonglobe.com/post/stock-market-insights-remembering-warren-buffett-five-financial-lessons-from-the-oracle
- Thu 10 Dec | MarketBeat | Oracle (NYSE:ORCL) Stock Falls 2.7% After Analyst Downgrade
  https://www.marketbeat.com/instant-alerts/price-oracle-nyse-orcl-stock-falls-27-after-analyst-downgrade-2026-12-10/
- Thu 10 Dec | MarketWatch | Oracle Corp. stock outperforms competitors despite losses on the day
  https://www.marketwatch.com/data-news/oracle-corp-stock-outperforms-competitors-despite-losses-on-the-day-022940ed-e7ebdfaff63e
- Thu 10 Dec | FXLeaders | ORCL Stock Fails to Reclaim $100: Can Oracle Earnings Reverse the Selloff?
  https://www.fxleaders.com/news/2026/12/10/orcl-stock-fails-to-reclaim-100-can-oracle-earnings-reverse-the-selloff/
## COST  (8 leads)
- Fri 11 Dec | Benzinga | What's Going On With Costco Stock Friday? - Costco Wholesale (NASDAQ:COST)
  https://www.benzinga.com/markets/earnings/26/12/64065935/costco-wants-to-be-first-to-cut-prices-and-last-to-raise-them
  (page: did not load (403))
- Fri 11 Dec | MarketWatch | Investors hiding out in Walmart, Apple and Costco could be walking into a recession trap, Bank of America warns
  https://www.marketwatch.com/story/investors-hiding-out-in-walmart-apple-and-costco-could-be-walking-into-a-recession-trap-bank-of-america-warns-d6d80c98
  (page: did not load (401))
- Fri 11 Dec | NewsBreak: Local News & Alerts | Costco Stock Forecast Into Q1 2027: Can COST Hold $1,063.30?
  https://www.newsbreak.com/tradingkey-331884976/5062269960076-costco-stock-forecast-into-q1-2027-can-cost-hold-1-063-30
  > TradingKey is a comprehensive financial markets platform dedicated to equipping investors and traders with the tools and insights they need. TradingKey's mission is to empower you to make smarter, more informed decisions. Costco Stock Forecast Into Q1 2027: Can COST Hold $1,063.30?
## NFLX  (8 leads)
- Fri 11 Dec | Benzinga | AMC Stock Traders Place Huge Bullish Bets After Netflix’s Theater Push — Here’s What They’re Buying
  https://www.benzinga.com/markets/options/26/12/64065982/amc-stock-traders-place-huge-bullish-bets-after-netflixs-theater-push-heres-what-theyre-buying
  (page: did not load (403))
- Fri 11 Dec | Investing.com | Netflix stock price target cut to $75 by Bernstein SocGen on growth outlook
  https://www.investing.com/news/analyst-ratings/netflix-stock-price-target-cut-to-75-by-bernstein-socgen-on-growth-outlook-93CH-5081217
  (page: did not load (403))
- Thu 10 Dec | Seeking Alpha | Netflix: Too Much Pessimism Reflected In Multiple (NASDAQ:NFLX)
  https://seekingalpha.com/article/4976873-netflix-too-much-pessimism-reflected-in-multiple
  (page: did not load (403))
## INTC  (8 leads)
- Fri 11 Dec | Trefis | What Is The Biggest Threat To Intel Stock?
  https://www.trefis.com/stock/intc/articles/634017/what-is-the-biggest-threat-to-intel-stock/2026-12-11
  > What Is The Biggest Threat To Intel Stock? Today’s big story: Why Love The Yo-Yo Economy? Intel stock closed on Thursday, December 10, about 62% below its late-June high, even though demand for its server chips still runs ahead of what the company can make.
- Fri 11 Dec | The Globe and Mail | Intel (INTC) Receives a Rating Update from a Top Analyst
  https://www.theglobeandmail.com/investing/markets/stocks/INTC-Q/pressreleases/9239628/intel-intc-receives-a-rating-update-from-a-top-analyst/
  > In a report released today, Thomas O’Malley from Barclays maintained a Hold rating on Intel, with a price target of $75.00. O’Malley covers the Technology sector, focusing on stocks such as Nvidia, Intel, and Marvell. According to TipRanks, O’Malley has an average return of 34.1% and a 54.73% success rate on recommended stocks.
- Fri 11 Dec | blockchain.news | Intel (INTC) Stock Price Prediction: $52.18 tests lower Bollinger support after a 7.42% slide, while Citi trims its target to $90
  https://blockchain.news/news/20261211-price-prediction-target-intc-5218-tests-lower-bollinger-support-after
  > What moved Intel and why it matters Intel shares finished Dec. 10 at $53.28 and were quoted at $52.18 in the latest reading, extending a sharp pullback that put the stock just above immediate support at $50.51 and within reach of strong support at $48.85.
- Fri 11 Dec | Simply Wall St | Intel Stock Is Down 7.4% Has The Bull Case Changed?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-intc/intel/news/intel-stock-is-down-74-has-the-bull-case-changed
  > - Duality Technologies recently announced a three way collaboration with Intel and Red Hat to tighten control over sensitive AI data and workloads using Intel Trust Domain Extensions, Red Hat OpenShift confidential computing tools, and Duality's AI security and governance layer.
- Fri 11 Dec | Kotak Neo | Why are AI Stocks Down? Nvidia Loses Over $2.7 Trillion in Market Value; AMD, Intel, Micron and Nebius Shares Decline
  https://www.kotakneo.com/news/global-markets/why-are-ai-stocks-down-nvidia-loses-over-2-7-trillion-in-market-value-amd-intel-micron-and-nebius-shares-decline/
- Fri 11 Dec | FourWeekMBA | Soros Ranks Intel 1st of 220 Stocks; Meta Stake Up 7.0x
  https://fourweekmba.com/ai-soros-ranks-intel-1st-of-220-stocks-meta-stake-up-7x/
- Fri 11 Dec | Seeking Alpha | Intel Has Not Yet Turned The Corner
  https://seekingalpha.com/article/4976959-intel-has-not-yet-turned-the-corner
- Fri 11 Dec | Yahoo Finance | Is Intel (INTC) Expensive On Its AI Data Collaboration News?
  https://finance.yahoo.com/markets/stocks/articles/intel-intc-expensive-ai-data-011837342.html
## LLY  (8 leads)
- Fri 11 Dec | Singapore Economic Development Board (EDB) | Smart toilet, AI platform among tech in use at drugmaker Eli Lilly’s new S$42 million hub in Singapore
  https://www.edb.gov.sg/news-and-insights/smart-toilet-ai-platform-among-tech-in-use-at-drugmaker-eli-lillys-new-s42-million-hub-in-singapore
  > How can clinical trial participants be prevented from recording information inaccurately? One solution for pharmaceutical giant Eli Lilly and Company comes in the form of a smart toilet that detects when – and for how long – a person is using it, saving him the trouble of logging the information himself.
- Fri 11 Dec | Simply Wall St | What Eli Lilly Holders Saw Early
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/what-eli-lilly-holders-saw-early
  > If Eli Lilly was on your watchlist rather than in your portfolio, the return may sting. For Eli Lilly shareholders, the return over the past year was 36.5%, including dividends.
- Fri 11 Dec | Yahoo Finance | Eli Lilly (LLY) Captivating Investor Interest With Interesting Prospects for the Coming Year
  https://finance.yahoo.com/markets/stocks/articles/eli-lilly-lly-captivating-investor-025448950.html
  > We just published the list of the 15 Biggest Companies in the World by Market Cap Heading into 2027 and Eli Lilly and Co. (NYSE:LLY) ranked 12th on this list. 2026 marked the global market-cap leaderboard undergoing a seismic transformation. Backed by a leadership transition, a consumer-electronics giant surpassed the $5 trillion mark.
- Thu 10 Dec | Yahoo Finance | Eli Lilly (LLY) Stock Moves -2.68%: What You Should Know
  https://finance.yahoo.com/markets/stocks/articles/eli-lilly-lly-stock-moves-214502369.html
  > Eli Lilly (LLY) closed the most recent trading day at $1,369.98, moving -2.68% from the previous trading session. This move was narrower than the S&P 500's daily loss of 2.91%. Elsewhere, the Dow saw a downswing of 3.13%, while the tech-heavy Nasdaq depreciated by 3.03%.
- Thu 10 Dec | AOL.com | Eli Lilly to test oral GLP-1 Foundayo for PMOS, menopause
  https://www.aol.com/articles/eli-lilly-test-oral-glp-214129000.html
- Thu 10 Dec | MarketWatch | Eli Lilly & Co. stock outperforms competitors despite losses on the day
  https://www.marketwatch.com/data-news/eli-lilly-co-stock-outperforms-competitors-despite-losses-on-the-day-163b50ad-f2da3a2796c8
- Thu 10 Dec | Investor's Business Daily | Biotech Rattles Lilly's Doors And Catapults 64%. What To Know.
  https://www.investors.com/news/technology/mbx-stock-mbx-biosciences-weight-loss-drug/
- Thu 10 Dec | Kalkine Media | Eli Lilly (NYSE:LLY) Beats Its Own Blockbuster As Retatrutide Outshines Zepbound
  https://kalkinemedia.com/us/stocks/healthcare/eli-lilly-nyselly-beats-its-own-blockbuster-as-retatrutide-outshines-zepbound
Read 78 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN, AMOC, EFID.
