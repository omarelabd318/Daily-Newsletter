# Desk brief, Wednesday, December 30, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-29 (15.55); Treasury yields to 2026-12-29 (10-year 5.07%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 133s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-15 ORCL results  2027-02-28
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 51.8
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 55 stocks, k 16.9%, median P/E 9.6; cheapest ENGC +123%, AMOC +95%, MASR +91%; dearest BTFH -61%, MOIN -62%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 56s (GitHub Actions). 
- **news**: ok in 151s (GitHub Actions). 
- **leads**: ok in 199s (GitHub Actions). 
- **sources**: english.mubasher.info: 47 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 7 needed a retry.

## Since the last desk (2026-12-29, closes as of 2026-12-28)
- EGX sessions to cover: 2026-12-29. Flows still missing for: 2026-12-29 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,818.30 (+0.29%); EGX70 EWI 16,794.90 (+0.69%); USD/EGP 53.88 (-0.15%); Gold 21K 5,595.00 (-0.36%); Brent 87.18 (-1.32%); S&P 500 7,393.40 (-0.34%); Nasdaq 24,936.33 (-0.61%); Bitcoin 48,540.00 (-0.15%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): ALCN +4.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ALCN: Turning down: below both its 50-day average (3.2% under) and its 200-day (1.7% under), though the 50-day is still above the 200-day; RSI 50, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - SKPC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 40, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - WMT: No clear trend: 0.1% below its 50-day average and 4.8% above the 200-day; RSI 52, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX LUTS (Lotus For Agricultural Investments And Development) +14.2%; EGX AREH (Egyptian Real Estate Group) +7.9%; EGX KORA (KORRA) +6.1%; EGX GGRN (Gogreen for Agricultural Investment and Development Company) +5.8%; EGX KABO (El Nasr Clothing & Textiles) +5.7%; US IONQ (IonQ) +8.4%; US BEP (Brookfield Renewable Partners) +6.9%; US MRNA (Moderna) +6.9%; US S (SentinelOne) +5.0%; US ALAB (Astera Labs) -5.3%; US SITM (SiTime) -5.2%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-29 (TradingView's previous closes, read during the next session; Mubasher's list refused), 183 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (198)
US: 2026-12-29, 843 companies
US week and month: US companies worth $10bn or more (843)
EGX30 heatmap: 2026-12-29, 31 members
US heatmap: 2026-12-29, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-29
## LUTS +14.2%  Lotus For Agricultural Investments And Development
- no headlines found
## AREH +7.9%  Egyptian Real Estate Group
- no headlines found
## KORA +6.1%  KORRA
- no headlines found
## GGRN +5.8%  Gogreen for Agricultural Investment and Development Company
- no headlines found
## KABO +5.7%  El Nasr Clothing & Textiles
- no headlines found
## SKPC -2.6%  Sidi Kerir Petrochemicals
- no headlines found
## RUBX -2.2%  Rubex International for Plastic & Acrylic Manufacturing
- no headlines found
## LCSW -2.2%  Lecico Egypt
- no headlines found
## ORAS -1.8%  Orascom Construction Plc
- no headlines found
## CNFN -1.5%  Contact Financial Holding
- Sun 27 Dec | AD HOC NEWS | Contact Financial Holding stock faces EGP 10,000 EGX penalty
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/contact-financial-holding-stock-faces-egp-10-000-egx-penalty/70703560

# US 2026-12-29
## IONQ +8.4%  IonQ
- Wed 30 Dec | WEEX | IonQ Joins the S&P MidCap 400 on January 4. Who Has to Buy?
  https://www.weex.com/learn/articles/ionq-joins-the-sp-midcap-400-on-january-4-who-has-to-buy-yu5dw6hbl0flg9ykb64zxrph
  > IonQ Joins the S&P MidCap 400 on January 4. Who Has to Buy? IonQ will enter the S&P MidCap 400 before the opening bell on Monday, January 4.
- Wed 30 Dec | Simply Wall St | What Does IonQ (IONQ) Joining A Midcap Index Mean For Its Stock?
  https://simplywall.st/stocks/us/semiconductors/nyse-ionq/ionq/news/what-does-ionq-ionq-joining-a-midcap-index-mean-for-its-stoc
  > - IonQ (NYSE: IONQ) is set to be added to the S&P MidCap 400 index, marking an index upgrade for the quantum computing company. - The S&P Dow Jones Indices decision increases the pool of institutional investors that may gain exposure to IonQ through index-linked products.
- Wed 30 Dec | The Motley Fool | Prediction: Down 60%, This Is What a $10,000 Investment in IonQ Could Be Worth by Year-End 2027
  https://www.fool.com/investing/2026/12/29/prediction-down-60-this-is-what-a-usd10-000-investment-in-ionq-could-be-worth-by-year-end-2027/
  > By Geoffrey Seiler – - IonQ's biggest strength is its accuracy leadership, which gives it a leg up in the race to create a fault-tolerant quantum computer.
- Wed 30 Dec | Foreign Policy Journal | IonQ (NYSE: IONQ) Posts Soaring Revenue But Deepening Losses As Stock Sits 57% Off Its Peak
  https://www.foreignpolicyjournal.com/2026/12/29/ionq-nyse-ionq-posts-soaring-revenue-but-deepening-losses-as-stock-sits-57-off-its-peak/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BEP +6.9%  Brookfield Renewable Partners
- Tue 29 Dec | GuruFocus | Brookfield Renewable Partners (BEP) Jumps 6.9%, GF Score 82/100
  https://www.gurufocus.com/news/9274623/brookfield-renewable-partners-bep-jumps-69-gf-score-82100
  (page: did not load (403))
- Tue 29 Dec | Yahoo Finance | BEPF-PA Interactive Stock Chart | Brookfield Renewable Partners L Stock
  https://finance.yahoo.com/chart/BEPF-PA
  (page: did not load (404))
- Tue 29 Dec | Yahoo! Finance Canada | Brookfield Renewable Partners Inc. (BEP.TO) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/BEP.TO/
  > Brookfield Renewable Partners Inc. - Previous Close  48.76 - Bid 53.40 x -- - Ask 53.50 x -- - Day's Range  50.13 - 53.60 - 52 Week Range  36.75 - 53.60 - Market Cap (intraday)  36.574B - Beta (5Y Monthly) 0.88 - EPS (TTM)  -0.92
- Tue 29 Dec | Yahoo! Finance Canada | Brookfield Renewable Partners Inc. (BEP.TO) Interactive Stock Chart - Yahoo Finance
  https://ca.finance.yahoo.com/quote/BEP.TO/chart/
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MRNA +6.9%  Moderna
- Wed 30 Dec | Trefis | The Court Win Saved Moderna $3 A Share. The Stock Jumped $16
  https://www.trefis.com/stock/mrna/articles/639957/the-court-win-saved-moderna-3-a-share-the-stock-jumped-16/2026-12-30
  > The Court Win Saved Moderna $3 A Share. The Stock Jumped $16 Moderna won a patent case on Tuesday. Unless the ruling is overturned, it doesn’t have to pay two smaller companies up to $1.3 billion. That is about $3 a share. But the stock jumped about $16.
- Wed 30 Dec | NAI500 | Moderna Leads US Stock Gainers as Clinical Breakthrough and Patent Victory Drive Valuation Reassessment
  https://nai500.com/blog/2026/12/moderna-leads-us-stock-gainers-as-clinical-breakthrough-and-patent-victory-drive-valuation-reassessment/
  > Moderna (MRNA) is the best-performing individual stock in the market this year. The company, widely known for its COVID-19 vaccine, saw its share price fall from a peak of nearly $450 in 2021 to a low of about $25 during the year, and has recently rebounded to around $250.
- Wed 30 Dec | PrimeXBT | UBS keeps Neutral on Moderna after report on RCC trial data timing
  https://primexbt.com/news/ubs-keeps-neutral-on-moderna-after-report-on-rcc-trial-data-timing/
  > UBS kept its Neutral rating on Moderna after a media report on the timing of kidney cancer trial data pushed the stock lower. The firm says the report contains nothing new and its base case still stands.
- Wed 30 Dec | Investing.com | Moderna stock rating reiterated by UBS amid RCC trial interim analysis timing
  https://www.investing.com/news/analyst-ratings/moderna-stock-rating-reiterated-by-ubs-amid-rcc-trial-interim-analysis-timing-93CH-5107103
  (page: did not load (403))
## S +5.0%  SentinelOne
- Tue 29 Dec | GuruFocus | SentinelOne (S) Looks 46% Overvalued
  https://www.gurufocus.com/news/9274664/sentinelone-s-looks-46-overvalued
  (page: did not load (403))
- Tue 29 Dec | GuruFocus | SentinelOne (S) Up 5.0%: GF Value $25.06 vs $36.58
  https://www.gurufocus.com/news/9274617/sentinelone-s-up-50-gf-value-2506-vs-3658
  (page: did not load (403))
- Tue 29 Dec | BigGo Finance | SentinelOne Hits 52-Week High as AI-Fueled Cyberattacks Ignite Sector Rally
  https://finance.biggo.com/news/b47c1270-fb21-409c-910a-7be9af43f390
  > SentinelOne Hits 52-Week High as AI-Fueled Cyberattacks Ignite Sector Rally SentinelOne (S) climbed 4% on Tuesday to a 52-week high, as a state-level cybersecurity emergency in Wyoming and a string of AI-assisted intrusions pushed investors toward the sector. 8 and extended through Christmas Day.
- Tue 29 Dec | Benzinga | SentinelOne Stock Hits 52-Week High — What's Going On?
  https://www.benzinga.com/trading-ideas/movers/26/12/64487393/sentinelone-stock-hits-52-week-high-whats-going-on
  (page: did not load (403))
## OKTA +5.0%  Okta
- Wed 30 Dec | BigGo Finance | Okta Shares Climb as Wyoming's AI-Driven Cyber Emergency Spotlights Identity Security Demand
  https://finance.biggo.com/news/b0fffa59-3780-4ac7-9e31-cb22f5770796
- Wed 30 Dec | saastr.com | 5 Interesting Learnings from Okta at $3.3 Billion in Revenue: Stock Up 167%, 109% NRR, and AI Is Driving Upgrades Before It Drives AI Revenue
  https://www.saastr.com/5-interesting-learnings-from-okta-at-3-3-billion-in-revenue-stock-up-147-109-nrr-and-ai-is-driving-upgrades-before-it-drives-ai-revenue/
- Wed 30 Dec | OrcaRouter | Okta (OKTA) Up 5.0%: GuruFocus Stock Alert, No Security Event
  https://www.orcarouter.ai/blog/okta-okta-up-5-0-gf-value-112-43-vs-242-50-gurufocus
- Wed 30 Dec | OrcaRouter | Okta (OKTA) Looks 116% Overvalued: GuruFocus Stock Alert, No Security Event
  https://www.orcarouter.ai/blog/okta-okta-looks-116-overvalued-gurufocus
## ALAB -5.3%  Astera Labs
- Tue 29 Dec | GuruFocus | Astera Labs (ALAB) Down 5.3%: GF Value $484.38 vs $197.75
  https://www.gurufocus.com/news/9274607/astera-labs-alab-down-53-gf-value-48438-vs-19775
  (page: did not load (403))
- Tue 29 Dec | MarketBeat | Astera Labs (NASDAQ:ALAB) Shares Down 5.3% - What's Next?
  https://www.marketbeat.com/instant-alerts/price-astera-labs-nasdaq-alab-shares-down-53-whats-next-2026-12-29/
  (page: did not load (403))
- Tue 29 Dec | FourWeekMBA | Amazon Never Used Its Rights to 1.9M Astera (ALAB) Shares
  https://fourweekmba.com/amazon-never-used-rights-1-9m-astera-alab/
  (page: did not load (403))
- Tue 29 Dec | Yahoo Finance | Astera Labs, Inc. (ALAB) Suffers a Larger Drop Than the General Market: Key Insights
  https://finance.yahoo.com/markets/stocks/articles/astera-labs-inc-alab-suffers-221503932.html
  > (ALAB) closed the most recent trading day at $197.75, moving -5.31% from the previous trading session. The stock fell short of the S&P 500, which registered a loss of 0.35% for the day. At the same time, the Dow lost 0.05%, and the tech-heavy Nasdaq lost 0.62%.
## SITM -5.2%  SiTime
- Tue 29 Dec | Investing.com South Africa | SiTime executive sells $78,961 in company stock By Investing.com
  https://za.investing.com/news/stock-market-news/sitime-executive-sells-78961-in-company-stock-93CH-4645873
  (page: did not load (403))
- Tue 29 Dec | MarketBeat | SiTime (NASDAQ:SITM) Insider Sells 504 Shares of Stock
  https://www.marketbeat.com/instant-alerts/insider-sitime-nasdaq-sitm-insider-sells-504-shares-of-stock-2026-12-29/
  (page: did not load (403))
- Tue 29 Dec | Quiver Quantitative | SiTime Falls as Chip Stocks Weaken and No Fresh Company Catalyst Emerges
  https://www.quiverquant.com/news/SiTime+Falls+as+Chip+Stocks+Weaken+and+No+Fresh+Company+Catalyst+Emerges
  > SiTime Corporation (SITM) is down 5.2% today. Here is some analysis on what might have caused this price movement. export restrictions on advanced chips to China, while also taking profits after SiTime’s recent split and sharp swings earlier this month. Associated Press, SiTime Investor Relations, SEC
- Tue 29 Dec | StockTitan | SiTime Engineering & Technology EVP Sells 504 Shares
  https://www.stocktitan.net/sec-filings/SITM/form-4-si-time-corp-insider-trading-activity-24d29136d226.html
  > SiTime Engineering & Technology EVP Sells 504 Shares How this Sentiment score works Rules score the purchases and sales in this filing on a scale of 1 to 5, by which side is larger and by how much.
## MU -4.5%  Micron Technology
- Wed 30 Dec | Blockchain News | Micron Technology (MU) Stock Price Prediction: $715 slide tests lower Bollinger support as JPM keeps $1,075 target
  https://blockchain.news/news/20261230-price-prediction-target-mu-715-slide-tests-lower-bollinger-support
- Wed 30 Dec | AD HOC NEWS | Micron Adds $36 Billion to Buyback as Pricing Forecasts Diverge
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/micron-adds-36-billion-to-buyback-as-pricing-forecasts-diverge/70711105
- Wed 30 Dec | Benzinga | Micron Stock Looks Too Cheap Versus Walmart, Says Investor Ross Gerber - Micron Technology (NASDAQ:MU)
  https://www.benzinga.com/markets/tech/26/12/64496653/micron-stock-walmart-valuation-gap-ross-gerber-largest-margin-of-safety
- Wed 30 Dec | AD HOC NEWS | Micron's $25 Billion New York Bet Lands as Washington Weighs Fresh China Curbs
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/micron-s-25-billion-new-york-bet-lands-as-washington-weighs-fresh-china-curbs/70710695
## CDE -4.5%  Coeur Mining
- Wed 30 Dec | Yahoo Finance | Why Coeur Mining (CDE) Just Lost Its Shine Ahead of 2027
  https://finance.yahoo.com/markets/stocks/articles/why-coeur-mining-cde-just-024134131.html
- Tue 29 Dec | GuruFocus | Coeur Mining (CDE) Down 4.5%: GF Value $13.03 vs $11.63
  https://www.gurufocus.com/news/9274620/coeur-mining-cde-down-45-gf-value-1303-vs-1163
- Tue 29 Dec | Quiver Quantitative | Why Coeur Mining (CDE) Stock Is Down Today
  https://www.quiverquant.com/news/Why+Coeur+Mining+(CDE)+Stock+Is+Down+Today
- Tue 29 Dec | Kalkine | How Much Is Cheaper Gold Hurting Coeur Mining (NYSE:CDE) After Its Big Third Quarter?
  https://kalkine.com.au/news/mining/how-much-is-cheaper-gold-hurting-coeur-mining-nysecde-after-its-big-third-quarter
## CBRS -4.5%  Cerebras Systems
- Wed 30 Dec | MarketBeat | Cerebras Systems (CBRS) Options Chain & Prices 2026
  https://www.marketbeat.com/stocks/NASDAQ/CBRS/options/
- Wed 30 Dec | Moomoo | Cerebras Systems(CBRS.US) Officer Sells US$7.3 Million in Common Stock
  https://www.moomoo.com/news/post/1008782801/cerebras-systems-cbrsus-officer-sells-us-7-3-million-in
- Wed 30 Dec | MarketBeat | Top Cerebras Systems (CBRS) Competitors 2026
  https://www.marketbeat.com/stocks/NASDAQ/CBRS/competitors-and-alternatives/
- Wed 30 Dec | MarketBeat | Cerebras Systems (NASDAQ:CBRS) CTO Sean Lie Sells 60,000 Shares of Company Stock
  https://www.marketbeat.com/instant-alerts/insider-cerebras-systems-nasdaq-cbrs-cto-sean-lie-sells-60000-shares-of-company-stock-2026-12-29/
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
- Changed since the last run: SCEM +34% -> +36% (medium -> low); GOUR new at -33%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.0, +123%), AMOC (P/E 4.2, +95%), MASR (P/E 4.6, +91%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, ADIB, MTIE, ZMID, MHOT, AMIA, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-30. Open each story before using it.
## COMI  (8 leads)
- Wed 30 Dec | جريدة الدستور | التجاري الدولي الأعلى شراء.. أسعار اليورو اليوم في البنوك
  https://www.dostor.org/5829483
  (page: did not load (403))
- Tue 29 Dec | EnterpriseAM | الأهلي ومصر والتجاري الدولي تقصر استخدام تطبيقاتها خارج البلاد على شرائح الاتصال المحلية
  https://enterpriseam.com/egypt-ar/2026/12/30/الأهلي-ومصر-والتجاري-الدولي-تقصر-استخ/
  > البنوك تقصر استخدام تطبيقاتها في الخارج على شرائح الاتصال المحلية بات استخدام المصريين في الخارج لتطبيقات البنك الأهلي المصري وبنك مصر والبنك التجاري الدولي مقتصرا على شريحة اتصال مصرية مفعل عليها خدمة التجوال الدولي؛
- Tue 29 Dec | تليجراف مصر | قبل استثمار 500 ألف جنيه.. تعرف على العائد الشهري في ميدبنك وشهادة CIB
  https://www.egypttelegraph.com/news/309713
  > إذا كنت تمتلك 500 ألف جنيه وتبحث عن أفضل وسيلة لاستثمارها والحصول على دخل شهري منتظم، فأمامك أكثر من اختيار مصرفي، أبرزها حساب MID PRIME من ميدبنك، الذي يقدم عائدًا سنويًا يصل إلى 17%، وشهادة Premium الثلاثية من البنك التجاري الدولي CIB، التي توفر عائدًا ثابتًا بنسبة 19% سنويًا يصرف شهريًا.
## TMGH  (3 leads)
- Wed 30 Dec | آراب فاينانس | سعر سهم مجموعة طلعت مصطفى القابضة (TMGH) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/tmgh
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 29 Dec | مجلة البوصلة الاقتصادية | صعود العقود المستقبلية لـ EGX30 والبنك التجاري الدولي.. وانخفاض "طلعت مصطفى" ببورصة المشتقات اليوم
  https://alboslanews.com/أسواق-مال/صعود-العقود-المستقبلية-لـ-egx30-والبنك-التجاري-الدولي-وانخفاض-طلعت-مصطفى-ببورصة-المشتقات-اليوم-433178
  > صعود العقود المستقبلية لـ EGX30 والبنك التجاري الدولي.. وانخفاض "طلعت مصطفى" ببورصة المشتقات اليوم الثلاثاء 29 ديسمبر 2026 -03:16 أظهرت بيانات البورصة المصرية الخاصة بسوق المشتقات المالية اليوم الثلاثاء 29 ديسمبر 2026، ارتفاع العقود الآجلة لمؤشر EGX30.
- Mon 28 Dec | بوابة مولانا | سحر طلعت مصطفى ترفض رد وزارة السياحة وتصفه بعدم كفاية الرقابة البرلمانية
  https://mwlana.com/details/558626/
  > رفضت النائبة سحر طلعت مصطفى رئيسة لجنة السياحة والطيران المدني بمجلس النواب ما قدمته وزارة السياحة من ردود بشأن طلبات إحاطة وشكاوى مرتبطة بملفات التسكين والتفويج والالتزامات التعاقدية، معتبرة أن المستندات المعروضة لا تكفي للرقابة البرلمانية ولا تجيب بوضوح عن أسئلة النواب.
## ETEL  (5 leads)
- Wed 30 Dec | أقرأ 24 | فريق المصرية للاتصالات – الترتيب والنتائج ومبارياته القادمة
  https://www.iqraa24.com/sports/فريق-المصرية-للاتصالات-الترتيب-والنت/
  > فريق المصرية للاتصالات لا يلعب في الدوري المصري الممتاز هذا الموسم. الفريق يشارك في دوري المحترفين المصري، وهو الاسم الحالي لدوري القسم الثاني (أ)، ويحتل المركز السابع برصيد 31 نقطة بعد 19 مباراة، بحسب صفحة الفريق على انستاكورة وترتيب اليوم السابع.
- Tue 29 Dec | جريدة العدد الاول | أدهم علاء يقود المصرية للاتصالات لفوز ثمين على الإنتاج الحربي
  https://aladadalawalnews.com/2026/12/29/أدهم-علاء-يقود-المصرية-للاتصالات-لفوز/
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 29 Dec | متن نيوز | استعلم عن فاتورة التليفون الأرضي WE لشهر يناير 2027.. خطوات الدفع وغرامة التأخير
  https://www.matnnews.com/321733
  > استعلم عن فاتورة التليفون الأرضي WE لشهر يناير 2027.. خطوات الدفع وغرامة التأخير يزداد بحث المواطنين عن فاتورة التليفون الأرضي لشهر يناير 2027، بالتزامن مع اقتراب موعد إصدار الفاتورة الجديدة، ورغبة عملاء الشركة المصرية للاتصالات WE في معرفة قيمة المستحقات وطرق الاستعلام والسداد، لتجنب التأخر في الدفع أو التعرض لإجراءات تقييد الخدمة.
## PHDC  (1 leads)
- Wed 30 Dec | آراب فاينانس | سعر سهم بالم هيلز للتعمير (PHDC) اليوم
  https://www.arabfinance.com/ar/home/companyprofile/phdc
  (page: only 15 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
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
## FWRY  (3 leads)
- Tue 29 Dec | sahafah24.net | اليمن على أبواب ثورة مدفوعات جديدة.. نظام التحويل الفوري ينطلق رسمياً في 23 يناير 2027 وينهي زمن الانتظار بين البنوك
  https://sahafah24.net/show772669486.html
  > اخبار وتقارير تفاصيل عن عدن توداي خاصتستعد اليمن لدخول مرحلة جديدة في عالم المدفوعات، مع اقتراب إطلاق نظام المدفوعات... اليمن على أبواب ثورة مدفوعات جديدة.. نظام التحويل الفوري ينطلق رسمياً في 23 يناير 2027 وينهي زمن الانتظار بين البنوك, والان ننشر لكم التفاصيل كما وردت فتابعونا.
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
## HRHO  (1 leads)
- Wed 30 Dec | Pioneers Misr | «هيرميس» تُخطر البورصة بانتهاء فترة تلقي أوامر استقرار سهم «مصر لتأمينات الحياة» 3 يناير 2027
  https://pioneersmisr.com/126745/
  > أخطرت شركة «إي إف جي هيرميس الدولية للسمسرة في الأوراق المالية» البورصة المصرية بأن يوم الأحد المقبل الموافق 3 يناير 2027 يمثل الموعد النهائي لتلقي أوامر البائعين الراغبين في عرض أسهمهم لصالح حساب استقرار سعر سهم شركة «مصر لتأمينات الحياة» عبر شاشة الصفقات الخاصة (OPR).
## CLHO  (1 leads)
- Tue 29 Dec | آراب فاينانس | مستشفي كليوباترا تسجل 270.7 مليون جنيه أرباحا بنهاية يونيو 2026
  https://www.arabfinance.com/ar/news/newdetails/مستشفي-كليوباترا-تسجل-270و7-مليون-جنيه-أرباحا-بنهاية-يونيو-2026
  (page: did not load (404))
## ALCN  (8 leads)
- Wed 30 Dec | جريدة البشاير | الإسكندرية لتداول الحاويات تستهدف استثمارات 2.49 مليار جنيه في 2027
  https://elbashayer.com/الإسكندرية-لتداول-الحاويات-تستهدف-اس/
  > اعتمد مجلس إدارة شركة الإسكندرية لتداول الحاويات والبضائع خطة استثمارات بقيمة 2.49 مليار جنيه خلال 2027 لرفع كفاءة القطاعات التشغيلية والهندسية، مع استهداف تداول 1.12 مليون حاوية وصافي ربح 7.82 مليار جنيه، وإيرادات نشاط 9.65 مليار جنيه، بحسب إفصاح الشركة للبورصة المصرية عن موازنة العام المقبل. الإسكندرية لتداول الحاويات: أرقام خطة 2027
- Wed 30 Dec | AD HOC NEWS | Alexandria Container stock targets EGP 7.821 billion profit
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/alexandria-container-stock-targets-egp-7-821-billion-profit/70710289
  > Alexandria Container and Cargo Handling approved its 2027 budget on December 27, 2026, setting targets for container throughput, operating revenue and net profit. The resolution was filed with the Egyptian Exchange. The company is targeting throughput of 1,120,220 TEUs in 2027, including 1,068,198 TEUs of foreign-trade containers and 52,022 TEUs of transshipment containers.
- Tue 29 Dec | آراب فاينانس | الإسكندرية لتداول الحاويات تقرر زيادة رأس المال
  https://www.arabfinance.com/ar/news/9130
  (page: did not load (404))
- Mon 28 Dec | بوابة بلوم | استثمارات الإسكندرية لتداول الحاويات Archives - Bloom Gate
  https://bloom-gate.com/tag/استثمارات-الإسكندرية-لتداول-الحاويا/
  (page: did not load (URLError))
- Mon 28 Dec | بالبلدي | بالبلدي : 7.82 مليار جنيه أرباحًا مستهدفة.. الإسكندرية لتداول الحاويات تعتمد
  https://belbalady.net/7743630
- Mon 28 Dec | الأسبوع | 7.82 مليار جنيه أرباحًا مستهدفة.. الإسكندرية لتداول الحاويات تعتمد موازنة 2027
  https://www.elaosboa.com/3069668/
- Mon 28 Dec | جريدة المال | اللواء بحري أشرف المغني عضوًا منتدبًا لشركة الإسكندرية لتداول الحاويات
  https://almalnews.com/2156906/اللواء-بحري-أشرف-المغني-عضوًا-منتدبًا-لشركة/
- Mon 28 Dec | المصري اليوم | «الإسكندرية لتداول الحاويات» تضخ استثمارات بـ2.4 مليار جنيه خلال 2027 لرفع كفاءة التشغيل
  https://www.almasryalyoum.com/news/details/4450778
## EAST  (2 leads)
- Tue 29 Dec | AfricaSoccer.com | Zamalek’s Chico Banza ruled out of Eastern Company Enppi clash with injury
  https://africasoccer.com/zamaleks-chico-banza-ruled-out-of-eastern-company-enppi-clash-with-injury/
  > Chico Banza will miss Zamalek’s Egyptian Cup last-16 tie against Eastern Company Enppi because of an injury. Zamalek are due to face Eastern Company Enppi on Thursday 31 December at the Suez Canal Authority Stadium. The player has made 20 appearances since the start of the current season, scoring six goals and providing three assists.
- Tue 29 Dec | https://www.youlyou.com/ | الزمالك يستأنف تدريباته استعدادًا لمواجهة الشرقية للدخان في كأس مصر
  https://www.youlyou.com/132497
  > يعود فريق الزمالك إلى التدريبات الجماعية مساء اليوم الثلاثاء على الملعب الفرعي باستاد الدفاع الجوي؛ استعدادًا لمواجهة الشرقية للدخان في دور الـ16 من بطولة كأس مصر. وخسر فريق الزمالك بهدف دون رد على يد نظيره بيراميدز خلال المباراة التي جمعتهما ضمن منافسات الجولة 13 من الدوري.
## BQDC  (7 leads)
- Wed 30 Dec | مدار الساعة | المدعى عليهم: أردنيون.. أقامها: بنك القاهرة عمان (أسماء) | مدار الساعة
  https://alsaa.net/article/661259/المدعى-عليهم-أردنيون-أقامها-بنك-القاهرة-عمان-أسماء
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Tue 29 Dec | بوابة بلوم | لموظفي القطاع الخاص.. قرض شخصي من بنك القاهرة يبدأ من 5 آلاف حتى مليوني جنيه
  https://bloom-gate.com/أسواق/لموظفي-القطاع-الخاص-قرض-شخصي-من-بنك-ال/
  (page: did not load (URLError))
- Mon 28 Dec | بنكي | مقارنة بين حسابات التوفير بعائد يومي من بنك القاهرة أم أبوظبي الأول مصر؟
  https://www.bankygate.com/204639
  > تتنافس حسابات التوفير ذات العائد اليومي في تقديم عوائد تنافسية للعملاء الراغبين في استثمار مدخراتهم مع الاحتفاظ بمرونة السحب والإيداع والاستفادة من العائد بشكل يومي.
## AMOC  (5 leads)
- Wed 30 Dec | أموال الغد | «أموك» تقر موازنة 2027 مستهدفة أرباحاً بقيمة 2.55 مليار جنيه بنمو 22%
  https://amwalalghad.com/2026/12/30/أموك-تقر-موازنة-2027-مستهدفة-أرباحاً-بق/
  > أقرت شركة الإسكندرية للزيوت المعدنية «أموك» الموازنتين الرأسمالية والتخطيطية الجارية المقترحتين للعام المالي 2027، بعد موافقة مجلس إدارة الشركة، مستهدفة تحقيق صافي ربح بعد الضريبة بقيمة 2.554 مليار جنيه، بزيادة 22% عن مستهدف العام المالي 2026.
- Wed 30 Dec | عالم المال | بزيادة 22%.. «أموك» تستهدف تحقيق أرباح بقيمة 2.55 مليار جنيه خلال 2027
  https://alamalmal.net/article/946996/بزيادة-22-«أموك»-تستهدف-تحقيق-أرباح-بقيمة
  > اعتمد مجلس إدارة شركة الإسكندرية للزيوت المعدنية «أموك»، الموازنة التخطيطية المقترحة للعام المالي 2027، والتي تستهدف تحقيق صافي ربح بعد الضريبة بقيمة 2.554 مليار جنيه، بزيادة 22% عن مستهدف العام المالي 2026.
- Wed 30 Dec | جريدة باور نيوز الاخبارية | أموك» تستهدف قفزة في أرباحها بنسبة 22% لتسجل 2.55 مليار جنيه في موازنة 2027.. وتستثمر 788 مليون جنيه للتطويرفي خطوة تعكس ثقتها في متانة أدائها التشغيلي وتوسعها الاستراتيجي
  https://powernews.cc/?p=297911
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (2 leads)
- Mon 28 Dec | اخبارك نت | «سيدي كرير للبتروكيماويات» تصرف 50 قرشًا للسهم كوبونًا نقديًا اعتبارًا من 31 ديسمبر | أموال الغد
  http://akhbarak.net/news/details/49633740/4/سيدي-كرير-للبتروكيماويات-تصرف-50-قرش-ا-للسهم-كوبون-ا-نقدي-ا-اعتبار-ا-من-31-ديسمبر-أموال-الغد
  > حددت شركة «سيدي كرير للبتروكيماويات – سيدبك» يوم 31 ديسمبر 2026 موعدًا لبدء صرف الكوبون النقدي رقم 22 للمساهمين، بقيمة صافية تبلغ 50 قرشًا للسهم، عن السنة المالية المنتهية في 31 ديسمبر 2025.
- Mon 28 Dec | Pioneers Misr | «سيدي كرير للبتروكيماويات» تحدد 31 ديسمبر لصرف كوبون نقدي بواقع 50 قرشاً للسهم
  https://pioneersmisr.com/126601/
  > حددت شركة «سيدي كرير للبتروكيماويات – سيدبك» يوم الخميس الموافق 31 ديسمبر 2026 موعداً لبدء صرف الكوبون النقدي رقم 22 للمساهمين، بقيمة صافية تبلغ 50 قرشاً للسهم الواحد، وذلك عن السنة المالية المنتهية في 31 ديسمبر 2025.
## EFID  (4 leads)
- Mon 28 Dec | الجريدة العقارية | إيديتا تعدم 11 مليون سهم وتخفض رأس مالها لـ416.7 مليون جنيه.. تفاصيل
  https://www.aleqaria.com.eg/post/details/363731/إيديتا-65302
  > عبر إعدام 11.006 مليون سهم خزينة بقيمة اسمية 20 قرشًا للسهم، وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية، على تخفيض رأس المال المصدر والمدفوع من 418.9 مليون جنيه إلى 416.7 مليون جنيه. إيديتا تعدم 11 مليون سهم
- Mon 28 Dec | المصدر | عمومية «إيديتا» تقر تمويلًا بقيمة 25 مليون دولار من «IFC»
  https://www.almasdar.com/177498
  > عمومية «إيديتا» تقر تمويلًا بقيمة 25 مليون دولار من «IFC» وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية، على إبرام عقد تمويل طويل الأجل بقيمة 25 مليون دولار مع مؤسسة التمويل الدولية (IFC)، لمدة 8 سنوات.
- Mon 28 Dec | جريدة المطور | «إيديتا» تخفض رأس مالها 2.2 مليون جنيه.. كواليس إعدام أسهم خزينة اشترتها بـ192.6 مليون جنيه
  https://almotawwer.com/stock-exchange-and-stocks/339147/
  > بين تكلفة شراء بلغت 192.6 مليون جنيه وقيمة اسمية لا تتجاوز 2.2 مليون جنيه، وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية على إعدام نحو 11 مليون سهم خزينة، في خطوة تستهدف تسوية أوضاع هذه الأسهم وإعادة تنظيم هيكل رأس المال، بالتزامن مع تحركات الشركة لتمويل توسعاتها الإقليمية.
## AAPL  (8 leads)
- Tue 29 Dec | 24/7 Wall St. | Tim Cook Was Told He'd Be 'a Fool' to Leave Compaq for Apple in 1998. Apple Promised to Buy Back His Stock Options for $3 Million if He Wanted Out. He Cashed Them In Early, and They Would Be Worth $2
  https://247wallst.com/investing/2026/12/29/tim-cook-was-told-hed-be-a-fool-to-leave-compaq-for-apple-in-1998-apple-promised-to-buy-back-his-stock-options-for-3-million-if-he-wanted-out-he-cashed-them-in-early-and-they-would-be-w
  > Tim Cook Was Told He’d Be ‘a Fool’ to Leave Compaq for Apple in 1998. Apple Promised to Buy Back His Stock Options for $3 Million if He Wanted Out. He Cashed Them In Early, and They Would Be Worth $27 Billion Today
- Tue 29 Dec | Yahoo Finance | Why Yorkville Ives Is Still Bullish on Apple Stock for 2027
  https://finance.yahoo.com/markets/stocks/articles/why-yorkville-ives-still-bullish-211408929.html
  > Heading into 2027, Wall Street is pivoting from speculative artificial intelligence (AI) infrastructure outlays toward ecosystem giants capable of monetizing consumer AI at massive scale. Even amid rising memory costs and geopolitical trade risks, premier hardware platforms with billions of active devices remain uniquely positioned to capture high-margin, recurring software revenue.
- Tue 29 Dec | Benzinga | What's Going On With Apple Stock?
  https://www.benzinga.com/trading-ideas/movers/26/12/64490181/whats-going-on-with-apple-stock
  (page: did not load (403))
## MSFT  (8 leads)
- Wed 30 Dec | Pluang | Microsoft’s Q1 revenue rose 19%, while free cas...
  https://pluang.com/en/news-feed/microsoft-saham-pertumbuhan-berkualitas-ai-dan-valuasi
  (page: did not load (403))
- Wed 30 Dec | Benzinga | Microsoft AI CEO Says Disaster Will Force AI Pause in 2027 - Microsoft (NASDAQ:MSFT)
  https://www.benzinga.com/markets/tech/26/12/64497203/microsoft-ai-ceo-predicts-disaster-will-force-world-leaders-to-pause-ai
  (page: did not load (403))
- Wed 30 Dec | Seeking Alpha | Microsoft: Still A Quality Growth Stock (MSFT)
  https://seekingalpha.com/article/4981013-microsoft-still-a-quality-growth-stock
  (page: did not load (403))
## NVDA  (8 leads)
- Wed 30 Dec | BigGo Finance | Can Nvidia Stock Double by 2027? Main Street Research Says It's Still the Top AI Chip Pick, With Broadcom as the Ideal Complement
  https://finance.biggo.com/news/8aa66fca-0133-407f-b7b2-ad6b85497c79
  > Can Nvidia Stock Double by 2027? Main Street Research Says It's Still the Top AI Chip Pick, With Broadcom as the Ideal Complement
- Wed 30 Dec | Yahoo Finance UK | Nvidia shares have plunged 40% since October. Should I invest now?
  https://uk.finance.yahoo.com/news/nvidia-shares-plunged-40-since-072100140.html
  > For the last few years, Nvidia (NASDAQ:NVDA) shares were the stock market's darling, erupting higher and, for some early investors, generating life-changing wealth. But that story's shifted dramatically. After a scandal surrounding its CEO and growing fears of an AI slowdown, the chip maker has fallen around 40% since October's record high.
- Wed 30 Dec | The Motley Fool | Prediction: $10,000 Invested in Nvidia Stock Will Be Worth This Much by the End of 2027
  https://www.fool.com/investing/2026/12/30/prediction-usd10-000-invested-in-nvidia-stock-will-be-worth-this-much-by-the-end-of-2027/
  > By Jennifer Saibil – - Nvidia has a dominant position in AI chips as it broadens its ecosystem with new, more powerful chips and other products. - Management raised its guidance for revenue to increase 75% next year, indicating confidence despite a changing AI landscape.
## AMZN  (8 leads)
- Wed 30 Dec | Blockchain News | Amazon (AMZN) Stock Price Prediction: $274.43 tests resistance as bullish moving averages meet aggressive selling pressure
  https://blockchain.news/news/20261230-price-prediction-amzn-27443-tests-resistance-as-bullish-moving
  > Price action: trend is still positive, but the next ceiling is close Amazon (AMZN) is holding at $274.43, up 0.03% over the last 24 hours, with a tight $275.17 to $272.79 range.
- Wed 30 Dec | The Motley Fool | Amazon Just Signed Up for 20 Years of Nuclear Power
  https://www.fool.com/investing/2026/12/30/amazon-just-signed-up-for-20-years-of-nuclear-power/
  > By Neil Patel – - Vistra's Beaver Valley nuclear power plant has almost 1,900 megawatts of existing capacity. - Amazon's heavy capex spending and negative free cash flow are the main risks. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Wed 30 Dec | AD HOC NEWS | Amazon.com Inc. stock gains 0.62% to EUR 258.15 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/amazon-com-inc-stock-gains-0-62-prozent-to-eur-258-15-before-xetra/70711070
  > Amazon combines consumer retail, advertising, digital services and AWS cloud computing. On Xetra, the stock closed at EUR 256.55 on December 29, 2026. stock traded at EUR 258.15 on Lang & Schwarz at 08:39 CET on December 30, 2026, 0.62% above the Xetra close of EUR 256.55 on December 29, 2026.
## GOOGL  (8 leads)
- Wed 30 Dec | Benzinga | Nasdaq Down 150 Points Amid Decline In Alphabet Shares: Investor Sentiment Weakens, Fear & Greed Index Re
  https://www.benzinga.com/markets/market-summary/26/12/64496843/nasdaq-down-150-points-amid-decline-in-alphabet-shares-investor-sentiment-weakens-fear-greed-index-remains-in-neutral-zone
  (page: did not load (403))
- Wed 30 Dec | TradingView | GOOGL: Alphabet Stock Sheds 1.6% After Hacker Steals Gemini AI Code
  https://www.tradingview.com/news/tradingview:7f9973b82094b:0-googl-alphabet-stock-sheds-1-6-after-hacker-steals-gemini-ai-code/
  > GOOGL: Alphabet Stock Sheds 1.6% After Hacker Steals Gemini AI Code - Alphabet stock falls 1.6% to $285.55 - Contractual commitments exceed $1 trillion Cybersecurity breach has exposed vulnerabilities in Alphabet’s artificial intelligence operation just as the tech giant prepares to ramp up its already enormous spending. 🎄 Google's unwanted Christmas surprise
- Wed 30 Dec | The Globe and Mail | Will Alphabet Reach a $5 Trillion Valuation in 2027?
  https://www.theglobeandmail.com/investing/markets/stocks/GOOGL-Q/pressreleases/9474165/will-alphabet-reach-a-5-trillion-valuation-in-2027/
  > - The key to Alphabet's success lies in its cloud computing division. - Wall Street projects nearly 30% revenue growth next year. Alphabet(NASDAQ:GOOG)(NASDAQ:GOOGL) is currently the second-largest company in the world, with a market cap of about $3.5 trillion. So, reaching $5 trillion in 2027 would be a big deal and lead to incredible returns.
## META  (8 leads)
- Wed 30 Dec | GuruFocus | META AI Chief Alexandr Wang Apologizes for Leaked Remarks
  https://www.gurufocus.com/news/9275280/meta-ai-chief-alexandr-wang-apologizes-for-leaked-remarks
  (page: did not load (403))
- Wed 30 Dec | Seeking Alpha | Meta's Alexandr Wang apologizes after leaked remarks say AI will surpass humans at business
  https://seekingalpha.com/news/4687379-metas-alexandr-wang-apologizes-after-leaked-remarks-say-ai-will-surpass-humans-at-business?utm_source=feed_news_all&utm_medium=referral&feed_item_type=news
  (page: did not load (403))
- Wed 30 Dec | Moomoo | $META: my biggest winner, +$7,477
  https://www.moomoo.com/community/feed/meta-my-biggest-winner-7-477-117873750966677
  (page: only 68 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## TSLA  (8 leads)
- Wed 30 Dec | Benzinga | Ron Baron Sees Tesla Generating $100,000 a Year Per Robotaxi - Tesla (NASDAQ:TSLA)
  https://www.benzinga.com/markets/tech/26/12/64497116/ron-baron-tesla-robotaxi-100000-a-year-elon-musk-bets-big-fsd-driverless-rides
  (page: did not load (403))
- Wed 30 Dec | TradingView | Key facts: Tesla probe covers 3.7 million; Tesla recalls nearly 3 million in China; Cybercabs arrive
  https://www.tradingview.com/news/tradingview:71e988a06bc10:0-key-facts-tesla-probe-covers-3-7-million-tesla-recalls-nearly-3-million-in-china-cybercabs-arrive/
  > Key facts: Tesla probe covers 3.7 million; Tesla recalls nearly 3 million in China; Cybercabs arrive Less than 1 min read - NHTSA expanded its Tesla door-handle probe to 3.7 million vehicles across five models, citing 34 complaints, 29 entrapments and one injury.
- Wed 30 Dec | Investing.com | Tesla stock gets Neutral rating reiterated by Baird amid 2027 outlook
  https://www.investing.com/news/analyst-ratings/tesla-stock-gets-neutral-rating-reiterated-by-baird-amid-2027-outlook-93CH-5107125
  (page: did not load (403))
## JPM  (8 leads)
- Wed 30 Dec | Borsatek | JPMorgan Chase hissesinde korunma talebi arttı
  https://www.borsatek.com/en/jpmorgan-chase-korunma-talebi/
  (page: did not load (403))
- Wed 30 Dec | Simply Wall St | JPMorgan Chase (JPM) Faces Card Rate Cap Questions As Valuation Upside Holds
  https://simplywall.st/stocks/us/banks/nyse-jpm/jpmorgan-chase/news/jpmorgan-chase-jpm-faces-card-rate-cap-questions-as-valuatio
  > Recent comments from JPMorgan Chase (JPM) chief executive Jamie Dimon about proposed 10% caps on credit card interest rates have sharpened attention on the bank’s lending yields and future net interest income profile.
- Tue 29 Dec | Kalkine | JPMorgan Chase & Co. Cuts Peet Ltd Stake from 5.89% to 0.09%
  https://kalkine.com.au/news/announcements/jpmorgan-chase-co-cuts-peet-ltd-stake-from-589-to-009
  (page: did not load (403))
## XOM  (8 leads)
- Wed 30 Dec | Simply Wall St | Exxon (XOM) Stock May Be Below Fair Value After Iraq Oilfield Deals
  https://simplywall.st/stocks/us/energy/nyse-xom/exxonmobil-holdings/news/exxon-xom-stock-may-be-below-fair-value-after-iraq-oilfield
  > ExxonMobil Holdings has delivered a powerful long run for shareholders, and the question now is whether the current share price lines up with the cash the business is expected to generate. With the stock near recent highs, the focus turns to what its future cash flows really justify.
- Wed 30 Dec | The Globe and Mail | Oil Prices Remain High: Will ExxonMobil's Upstream Business Gain?
  https://www.theglobeandmail.com/investing/markets/stocks/CVX-N/pressreleases/9468072/oil-prices-remain-high-will-exxonmobil-s-upstream-business-gain/
  > Oil Prices Remain High: Will ExxonMobil's Upstream Business Gain? West Texas Intermediate (“WTI”) crude is currently hovering around $80 per barrel according to data from Oilprice.com. Although the commodity recently declined from its peak of more than $100 per barrel, prices remain favorable for oil producers.
- Wed 30 Dec | NewsBreak: Local News & Alerts | Jefferson County approves 10-year tax break for ExxonMobil's $2 billion refinery expansion
  https://www.newsbreak.com/12newsnow-524528/5098252401016-jefferson-county-approves-10-year-tax-break-for-exxonmobil-s-2-billion-refinery-expansion
  (page: only 5 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AVGO  (8 leads)
- Wed 30 Dec | BigGo Finance | Can Nvidia Stock Double by 2027? Main Street Research Says It's Still the Top AI Chip Pick, With Broadcom as the Ideal Complement
  https://finance.biggo.com/news/8aa66fca-0133-407f-b7b2-ad6b85497c79
  > Can Nvidia Stock Double by 2027? Main Street Research Says It's Still the Top AI Chip Pick, With Broadcom as the Ideal Complement
- Wed 30 Dec | Invezz | Oracle taps Broadcom for $15.7B to fund OpenAI chip deal: how the financing works
  https://invezz.com/ca/news/2026/12/30/oracle-taps-broadcom-for-dollar157b-to-fund-openai-chip-deal-how-the-financing-works/
  (page: did not load (403))
- Wed 30 Dec | TradingView | Key facts: Broadcom agreed to lend Oracle; disclosed guarantees; listed $186B in contracts
  https://www.tradingview.com/news/tradingview:8948ee3bdaaa6:0-key-facts-broadcom-agreed-to-lend-oracle-disclosed-guarantees-listed-186b-in-contracts/
  > Key facts: Broadcom agreed to lend Oracle; disclosed guarantees; listed $186B in contracts Less than 1 min read - Agreed to lend Oracle up to $15.7 billion to buy OpenAI-designed Jalapeño AI chips, which Oracle may own and lease to OpenAI.
## BRK.B  (8 leads)
- Wed 30 Dec | GuruFocus | Is Berkshire Hathaway (BRK.B) Overvalued After 0.3% Rally?
  https://www.gurufocus.com/news/9274832/is-berkshire-hathaway-brkb-overvalued-after-03-rally
  (page: did not load (403))
- Tue 29 Dec | LEADERSHIP Newspapers | Warren Buffett: From A $25 Pinball Machine To A Multi-billion-dollar Business Empire
  https://leadership.ng/warren-buffett-from-a-25-pinball-machine-to-a-multi-billion-dollar-business-empire/
  > Warren Buffett, the “Oracle of Omaha,” died at age 96 with an estimated personal fortune of $157.5 billion, according to Forbes, while leaving behind Berkshire Hathaway—a business empire valued at about $1.2 trillion.
- Tue 29 Dec | TIKR.com | Berkshire’s BNSF Could Add “Almost $600 Million a Year” Without a Single New Customer, per Kyle Grieve
  https://www.tikr.com/blog/berkshires-bnsf-could-add-almost-600-million-a-year-without-a-single-new-customer-per-kyle-grieve?ref=yahoofinance&tlnk=yf-261229-r885mq62
  > - Berkshire Hathaway (BRK-B) could generate roughly $600 million in additional annual operating cash flow at BNSF by narrowing its margin gap with Union Pacific (UNP). - Union Pacific’s proposed acquisition of Norfolk Southern (NSC) could create a coast-to-coast competing rail network and put pressure on BNSF’s pricing power. [Figures on the page: consolidated; nine months. Check which one each figure is.]
## WMT  (8 leads)
- Wed 30 Dec | Simply Wall St | Walmart (WMT) Is Getting Fresh Attention, But What Is The Market Really Watching?
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-wmt/walmart/news/walmart-wmt-is-getting-fresh-attention-but-what-is-the-marke
  > Walmart (WMT) is back in focus after fresh headlines on its e-commerce profit model, with higher-margin advertising and membership fees, plus early work with AI shopping agents, drawing new attention to the stock’s rich valuation.
- Wed 30 Dec | AD HOC NEWS | Walmart stock at EUR 117.19, up 0.44% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-at-eur-117-19-up-0-44-prozent-before-xetra/70711023
  > Walmart operates an omnichannel retail business across stores, websites and mobile devices. On Xetra, the stock closed at EUR 116.68 on December 29, 2026. - Walmart combines stores, websites and mobile devices in one omnichannel retail business. - A dividend payment is scheduled for January 4, 2027.
- Wed 30 Dec | Benzinga | Micron Stock Looks Too Cheap Versus Walmart, Says Investor Ross Gerber - Micron Technology (NASDAQ:MU)
  https://www.benzinga.com/markets/tech/26/12/64496653/micron-stock-walmart-valuation-gap-ross-gerber-largest-margin-of-safety
  (page: did not load (403))
## V  (8 leads)
- Wed 30 Dec | The Economic Times | Australia to make new student visa mandatory for university transfers from July 2027
  https://m.economictimes.com/nri/study/australia-to-make-new-student-visa-mandatory-for-university-transfers-from-july-2027/amp_articleshow/137160455.cms
  > Australia to make new student visa mandatory for university transfers from July 2027 Australia will introduce a new Student visa Transfer stream from July 1, 2027, requiring international students to secure a new visa before changing education providers. The new visa will retain the existing visa expiry date, offering no additional validity.
- Wed 30 Dec | GuruFocus | Visa (V) Falls 0.0%, GF Score 96/100
  https://www.gurufocus.com/news/9274834/visa-v-falls-00-gf-score-96100
  (page: did not load (403))
- Tue 29 Dec | Legit.ng | Year-in-Review: 4 Countries that Increased Visa Application Fees for Foreign Students in 2026
  https://www.legit.ng/world/1749213-year-review-4-countries-increased-visa-application-fees-foreign-students-2026/
  > - Australia's Department of Home Affairs raised the subclass 500 student visa charge on July 1, 2026, Legit.ng confirmed - Legit.ng learnt that the UK Home Office also revised its student visa fees in April 2026 for applicants inside and outside Britain
## ORCL  (8 leads)
- Wed 30 Dec | blockchain.news | Oracle (ORCL) Stock Price Prediction: $115.57 price sits between strong support at $112.39 and resistance at $120.55 after a strong Q2 beat
  https://blockchain.news/news/20261230-price-prediction-price-orcl-11557-sits-between-strong-support-at
  > Oracle’s latest numbers changed the setup, but not the burden of proof Oracle’s December 14 Q2 update was the main fundamental driver in the evidence set. [Figures on the page: standalone; unaudited or preliminary; one quarter. Check which one each figure is.]
- Wed 30 Dec | Invezz | Oracle taps Broadcom for $15.7B to fund OpenAI chip deal: how the financing works
  https://invezz.com/ca/news/2026/12/30/oracle-taps-broadcom-for-dollar157b-to-fund-openai-chip-deal-how-the-financing-works/
  (page: did not load (403))
- Wed 30 Dec | TradingView | Key facts: Oracle agrees to up-to-$15.7B chip loan; $638B obligations; $59.3B capex
  https://www.tradingview.com/news/tradingview:9cacbfe7cb70c:0-key-facts-oracle-agrees-to-up-to-15-7b-chip-loan-638b-obligations-59-3b-capex/
  > Key facts: Oracle agrees to up-to-$15.7B chip loan; $638B obligations; $59.3B capex Less than 1 min read - Agreed to borrow up to $15.7 billion from Broadcom to buy OpenAI-designed Jalapeño AI chips, which it could own and lease to OpenAI. - Reported $638B in remaining performance obligations as of Nov.
- Wed 30 Dec | Benzinga | Oracle Taps Broadcom for Up to $15.7 Billion Financing for OpenAI’s Jalapeño Chips, Potentially Boosting
  https://www.benzinga.com/markets/tech/26/12/64496991/oracle-taps-broadcom-for-up-to-15-7-billion-financing-for-openais-jalapeno-chips-potentially-boosting-chatgpt-makers-ai-computing-power-report
  (page: did not load (403))
- Wed 30 Dec | TipRanks | Oracle Secures $15.7B Loan to Fund OpenAI Chip Purchases
  https://www.tipranks.com/news/oracle-secures-15-7b-loan-to-fund-openai-chip-purchases
- Wed 30 Dec | Pluang | Oracle could borrow up to $15.7 billion from Br...
  https://pluang.com/en/news-feed/oracle-siapkan-pendanaan-broadcom-untuk-chip-openai
- Wed 30 Dec | Seeking Alpha | Oracle to secure up to $15.7B from Broadcom for OpenAI's Jalapeño chips - report (ORCL)
  https://seekingalpha.com/news/4687387-oracle-to-secure-up-to-157b-from-broadcom-for-openais-jalapeno-chips---report
- Wed 30 Dec | BigGo Finance | Oracle Taps $15.7B Broadcom-Backed Loan for OpenAI Chips as Stock Heads for Worst Year Since 2001
  https://finance.biggo.com/news/002068b0-16d7-4ecd-aeef-6a3b46174250
## COST  (8 leads)
- Wed 30 Dec | AD HOC NEWS | Costco Wholesale stock: EUR 994.85, up 0.50%
  https://www.ad-hoc-news.de/boerse/news/vorboerse/costco-wholesale-stock-eur-994-85-up-0-50-prozent/70711063
  > Costco operates membership warehouses and e-commerce websites with a limited product selection. On Xetra, the stock closed at EUR 989.90 on December 29, 2026. Costco business and market setting - Costco combines membership warehouses with e-commerce websites and a limited product selection. - The S&P 500 provides the relevant US market backdrop.
- Wed 30 Dec | GuruFocus | Costco Wholesale (COST) Up 0.4% and Still Undervalued
  https://www.gurufocus.com/news/9274844/costco-wholesale-cost-up-04-and-still-undervalued
  (page: did not load (403))
- Tue 29 Dec | FourWeekMBA | Costco (COST) Owes Suppliers $4B More Than Its Goods Cost
  https://fourweekmba.com/costco-stock-cost-owes-suppliers-4-billion-more-than-goods/
  (page: did not load (403))
## NFLX  (8 leads)
- Wed 30 Dec | GuruFocus | Is Netflix (NFLX) a Bargain After 2.4% Drop?
  https://www.gurufocus.com/news/9274875/is-netflix-nflx-a-bargain-after-24-drop
  (page: did not load (403))
- Tue 29 Dec | MarketBeat | Netflix (NASDAQ:NFLX) Shares Down 2.4% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-shares-down-24-heres-why-2026-12-29/
  (page: did not load (403))
- Tue 29 Dec | Yahoo Finance | Netflix (NFLX) Dips More Than Broader Market: What You Should Know
  https://finance.yahoo.com/markets/stocks/articles/netflix-nflx-dips-more-broader-214502031.html
  > In the latest trading session, Netflix (NFLX) closed at $63.02, marking a -2.44% move from the previous day. This move lagged the S&P 500's daily loss of 0.35%. Meanwhile, the Dow lost 0.05%, and the Nasdaq, a tech-heavy index, lost 0.62%.
- Tue 29 Dec | Kalkine Media | Netflix (NASDAQ:NFLX) Bounces Off Its Lows But Faces Fears Of A Costly Mega Deal
  https://kalkinemedia.com/us/stocks/communication/netflix-nasdaqnflx-bounces-off-its-lows-but-faces-fears-of-a-costly-mega-deal
  > - Netflix rallied for several sessions after a tough year. - A well-known fund manager warned about a costly deal.
- Tue 29 Dec | Seeking Alpha | Netflix: The Streaming Race Is Entering Its Appointment TV Era
  https://seekingalpha.com/article/4980902-netflix-the-streaming-race-is-entering-its-appointment-tv-era
- Tue 29 Dec | TIKR.com | Netflix Fell 31% Because They “Just Don’t Have the Shows,” per Josh Brown. Time to Buy?
  https://www.tikr.com/blog/netflix-fell-31-because-they-just-dont-have-the-shows-per-josh-brown-time-to-buy
- Tue 29 Dec | Kalkine Media | Netflix (NASDAQ:NFLX) Keeps Above-Average Ratings As Strong Growth Continues
  https://kalkinemedia.com/us/stocks/communication/netflix-nasdaqnflx-keeps-above-average-ratings-as-strong-growth-continues
- Tue 29 Dec | 24/7 Wall St. | Bill Ackman Dumped Netflix at $22.62 in 2022. It’s $64.60 Now, and Cheap Again
  https://247wallst.com/investing/2026/12/29/bill-ackman-dumped-netflix-at-22-62-in-2022-its-64-60-now-and-cheap-again/
## INTC  (8 leads)
- Wed 30 Dec | Blockchain News | Intel (INTC) Stock Price Prediction: $57.86 holds above support as 2027 supply constraints and AI demand split the setup
  https://blockchain.news/news/20261230-price-prediction-intc-5786-holds-above-support-as-2027
  > What moved the stock Intel (INTC) is trading at $57.86 after a 1.09% drop over the past 24 hours, with the session range boxed between $58.60 and $57.31.
- Wed 30 Dec | Yahoo Finance | Intel (INTC) Is Central To US Chip Supply Security
  https://finance.yahoo.com/technology/articles/intel-intc-central-us-chip-061139983.html
  > - On 30 December 2026, experts highlighted Intel (NasdaqGS:INTC) as a key US chip producer in potential China Taiwan conflict scenarios. - Analysts pointed to Intel's US based manufacturing footprint as a possible buffer if access to Taiwan linked chip output is disrupted.
- Wed 30 Dec | GuruFocus | Intel (INTC) Falls 1.6%, GF Value Says Overvalued
  https://www.gurufocus.com/news/9274858/intel-intc-falls-16-gf-value-says-overvalued
  (page: did not load (403))
## LLY  (8 leads)
- Wed 30 Dec | KED Global | Japanese clinics woo Koreans with Eli Lilly’s new obesity pill, dubbed ‘Sushidayo'
  https://www.kedglobal.com/healthcare/newsView/ked202612300001
  (page: only 56 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 30 Dec | AD HOC NEWS | Eli Lilly and Company stock at EUR 1,272.70, up 0.67%
  https://www.ad-hoc-news.de/boerse/news/vorboerse/eli-lilly-and-company-stock-at-eur-1-272-70-up-0-67-prozent/70710999
  > Eli Lilly develops and commercializes medicines across diabetes, obesity and other therapeutic areas. On Xetra, the stock closed at EUR 1,264.20 on December 29, 2026. - Third-quarter 2026 revenue reached USD 24.397 billion for the period ended September 30, 2026.
- Wed 30 Dec | Simply Wall St | Why Eli Lilly (LLY) Is Back In The Spotlight
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/why-eli-lilly-lly-is-back-in-the-spotlight
  > Eli Lilly (LLY) drew fresh attention after Edison Scientific agreed to deploy AI agents across its drug discovery work, aiming to streamline molecule discovery tasks and shorten timelines for bringing treatments to patients.
Read 71 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ORAS, JUFO, MFPC, EFIH, EMFD, EGAL.
