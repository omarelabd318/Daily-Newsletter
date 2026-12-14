# Desk brief, Monday, December 14, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 279s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-11 (23.25); Treasury yields to 2026-12-11 (10-year 4.88%).
- **valuation**: ok in 22s (GitHub Actions). LLY: $1.30tn, P/E (last 12 months) 43.0, Forecast P/E (fiscal 2026) 38.5 (the four quarters to Sep 2026)
- **movers**: ok in 10s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-24 NVDA results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 41.3
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 17.1%, median P/E 9.6; cheapest AMOC +104%, MASR +95%, ORWE +79%; dearest MOIN -64%, BTFH -65%, ARAB -66%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 58s (GitHub Actions). 
- **news**: ok in 145s (GitHub Actions). 
- **leads**: ok in 79s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 4 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 22 needed a retry.

## Since the last desk (2026-12-13, closes as of 2026-12-11)
- EGX sessions to cover: 2026-12-13. Flows still missing for: 2026-12-13 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,116.50 (-1.20%); EGX70 EWI 16,779.50 (-1.66%); USD/EGP 54.08 (-0.45%); Gold 21K 5,900.00 (-0.17%); Brent 84.77 (-6.00%); S&P 500 7,066.17 (+0.28%); Nasdaq 23,587.96 (+1.09%); Bitcoin 47,334.00 (-2.45%)
- Since the last desk's closes (2026-12-11): EGX30 -1.20%; EGX70 EWI -1.66%; USD/EGP -0.45%; Gold 21K -1.42%; Brent -6.00%; S&P 500 +0.28%; Nasdaq +1.09%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): AVGO +8.8%, META +5.9%, XOM -5.3%, HRHO -4.7%, EFIH -4.1%, NFLX +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ABUK: In a downtrend: below its 50-day average, which is below the 200-day; RSI 34, neither stretched nor washed out; the 50-day average crossed below the 200-day today; momentum turned down 3 sessions ago (MACD crossed its signal line).
    - AMOC: No clear trend: 15.1% below its 50-day average and 11.6% above the 200-day; RSI 29, washed out: below 30.
    - EMFD: No clear trend: 0.5% below its 50-day average and 8.8% above the 200-day; RSI 47, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - AVGO: No clear trend: 4.8% above its 50-day average and 4.5% below the 200-day; RSI 57, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - JPM: Turning down: below both its 50-day average (8.2% under) and its 200-day (7.0% under), though the 50-day is still above the 200-day; RSI 30, neither stretched nor washed out.
    - V: In an uptrend: above its 50-day average, which is above the 200-day; RSI 55, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - XOM: Turning down: below both its 50-day average (9.6% under) and its 200-day (3.2% under), though the 50-day is still above the 200-day; RSI 30, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX MPRC (Egyptian Media Production City) +19.3%; EGX VERT (Vertika for Industry & Trade) +8.5%; EGX CCAP (QALA For Financial Investments) +8.5%; EGX CCRS (Gulf Canadian Real Estate Investment) +6.7%; EGX LCSW (Lecico Egypt) -7.6%; EGX SCFM (South Cairo & Giza Mills & Bakeries) -5.3%; EGX CPCI (Kahira Pharmaceuticals & Chemical Industries) -5.1%; EGX GTWL (Golden Textiles & Clothes Wool) -5.1%; EGX INFI (Ismailia National Food Industries) -5.0%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-13 (TradingView's closes; Mubasher's list refused), 186 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-11, 835 companies
US week and month: US companies worth $10bn or more (835)
EGX30 heatmap: 2026-12-13, 31 members
US heatmap: 2026-12-11, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-13
## MPRC +19.3%  Egyptian Media Production City
- Mon 14 Dec | ad-hoc-news.de | Egyptian Media Production City stock reaches bonus-share date
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egyptian-media-production-city-stock-reaches-bonus-share-date/70669628
  > Egyptian Media Production City reached the distribution date for a stock dividend on Sunday, December 13, according to a notice from The Egyptian Exchange. The notice specifies 0.1865211200 shares for each underlying share and identifies the company by ISIN EGS78021C010.
## VERT +8.5%  Vertika for Industry & Trade
- no headlines found
## CCAP +8.5%  QALA For Financial Investments
- no headlines found
## CCRS +6.7%  Gulf Canadian Real Estate Investment
- no headlines found
## ICID +3.5%  International Company for Investment & Development
- no headlines found
## LCSW -7.6%  Lecico Egypt
- no headlines found
## SCFM -5.3%  South Cairo & Giza Mills & Bakeries
- no headlines found
## CPCI -5.1%  Kahira Pharmaceuticals & Chemical Industries
- no headlines found
## GTWL -5.1%  Golden Textiles & Clothes Wool
- Fri 11 Dec | TradingView | Working capital per share of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/working-capital-per-share/
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Enterprise value to EBIT forward of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/enterprise-value-ebit-fwd/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Debt to equity ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/debt-to-equity/
  (page: only 17 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | TradingView | Enterprise value to EBITDA ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/enterprise-value-ebitda/
  (page: only 18 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## INFI -5.0%  Ismailia National Food Industries
- no headlines found

# US 2026-12-11
## UAL +10.8%  United Airlines Holdings
- Sat 12 Dec | Yahoo Finance | United Airlines (UAL) Shares Are Flying High. Here’s Why
  https://finance.yahoo.com/markets/stocks/articles/united-airlines-ual-shares-flying-021415195.html
- Fri 11 Dec | GuruFocus | United Airlines Holdings Inc (UAL) Shares Surge 10.8% -- What GF Score of 84 Tells Investors
  https://www.gurufocus.com/news/9253492/united-airlines-holdings-inc-ual-shares-surge-108-what-gf-score-of-84-tells-investors
- Fri 11 Dec | GuruFocus | United Airlines Holdings (UAL) Stock Valuation: Is the Airline Priced Right After a 10.81% Surge?
  https://www.gurufocus.com/news/9253364/united-airlines-holdings-ual-stock-valuation-is-the-airline-priced-right-after-a-1081-surge
- Fri 11 Dec | Blockonomi | United Airlines Holdings (UAL) Stock: Skyrockets as Japan Expansion and Travel Rewards Take Center Stage
  https://blockonomi.com/united-airlines-holdings-ual-stock-skyrockets-as-japan-expansion-and-travel-rewards-take-center-stage/
## SHOP +10.3%  Shopify
- Mon 14 Dec | Nasdaq | Is Shopify Stock a Buy After Its Biggest 1-Day Gain Since August?
  https://www.nasdaq.com/articles/shopify-stock-buy-after-its-biggest-1-day-gain-august
- Mon 14 Dec | Pluang | Shopify shares rose more than 10% Friday, while gross profit grew more slowly than revenue.
  https://pluang.com/en/news-feed/saham-shopify-naik-di-tengah-kekhawatiran-pertumbuhan-dan-valuasi
- Sat 12 Dec | Yahoo Finance | Shopify (SHOP) Jumps 10%, Is The Upside Already Priced In?
  https://finance.yahoo.com/markets/stocks/articles/shopify-shop-jumps-10-upside-160742568.html
- Sat 12 Dec | Yahoo Finance | Holiday Sales Surge Could Change The Case For Shopify Stock
  https://finance.yahoo.com/markets/stocks/articles/holiday-sales-surge-could-change-151050345.html
## LSCC +9.0%  Lattice Semiconductor
- Mon 14 Dec | Simply Wall St | Lattice Semiconductor Stock Gets A Fresh Look After Security Award
  https://simplywall.st/stocks/us/semiconductors/nasdaq-lscc/lattice-semiconductor/news/lattice-semiconductor-stock-gets-a-fresh-look-after-security
- Sun 13 Dec | Simply Wall St | Lattice Semiconductor (LSCC) Could Be 6% Undervalued Following Deutsche Bank Call
  https://simplywall.st/stocks/us/semiconductors/nasdaq-lscc/lattice-semiconductor/news/lattice-semiconductor-lscc-could-be-6-undervalued-following
- Sat 12 Dec | Yahoo Finance | Lattice Semiconductor (LSCC) Stock May Be 23% Overvalued As Cybersecurity Demand Builds
  https://finance.yahoo.com/markets/stocks/articles/lattice-semiconductor-lscc-stock-may-231334400.html
- Sat 12 Dec | Yahoo Finance | 6% Undervalued? Lattice Semiconductor (LSCC) After Post Quantum Cryptography Buzz
  https://finance.yahoo.com/markets/stocks/articles/6-undervalued-lattice-semiconductor-lscc-221205782.html
## RIVN +8.8%  Rivian Automotive
- Mon 14 Dec | Trefis | Is Rivian Stock A Buy While It Loses Money?
  https://www.trefis.com/stock/rivn/articles/634459/is-rivian-stock-a-buy-while-it-loses-money/2026-12-14
- Sat 12 Dec | Simply Wall St | Rivian Stock Gets A Fresh Look After Self Driving And Uber Van Reveal
  https://simplywall.st/stocks/us/automobiles/nasdaq-rivn/rivian-automotive/news/rivian-stock-gets-a-fresh-look-after-self-driving-and-uber-v
- Sat 12 Dec | scanx.trade | Rivian recalls 98,828 vehicles; stock flat on OTA fix
  https://scanx.trade/stock-market-news/companies/rivian-recalls-98-828-vehicles-rearview-camera-obstruction/51695537
- Sat 12 Dec | The Globe and Mail | Analysts Offer Insights on Consumer Cyclical Companies: Birkenstock Holding plc (BIRK) and Rivian Automotive (RIVN)
  https://www.theglobeandmail.com/investing/markets/stocks/RIVN-Q/pressreleases/9254556/analysts-offer-insights-on-consumer-cyclical-companies-birkenstock-holding-plc-birk-and-rivian-automotive-rivn/
## AVGO +8.7%  Broadcom
- Mon 14 Dec | FourWeekMBA | Broadcom Paid 544M Shares for VMware; Now Worth $191B
  https://fourweekmba.com/ai-broadcom-paid-544m-shares-for-vmware-now-worth-191b/
- Mon 14 Dec | Insider Monkey | Investors Are Gobbling Up Broadcom (AVGO) Shares Ahead of These Shareholder Initiatives
  https://www.insidermonkey.com/news/investors-are-gobbling-up-broadcom-avgo-shares-ahead-of-these-shareholder-initiatives-1877607/?amp=1
- Mon 14 Dec | Yahoo Finance | Investors Are Gobbling Up Broadcom (AVGO) Shares Ahead of These Shareholder Initiatives
  https://finance.yahoo.com/markets/stocks/articles/investors-gobbling-broadcom-avgo-shares-024525142.html
- Mon 14 Dec | Simply Wall St | Broadcom (AVGO) Stock May Be Reasonably Priced Following Raised AI Outlook
  https://simplywall.st/stocks/us/semiconductors/nasdaq-avgo/broadcom/news/broadcom-avgo-stock-may-be-reasonably-priced-following-raise
## GME -17.6%  GameStop
- Mon 14 Dec | Yahoo Finance | Meme Stock GameStop Just Sold All Its Bitcoin. Is This the End of the Bitcoin Treasury Model?
  https://finance.yahoo.com/markets/crypto/articles/meme-stock-gamestop-just-sold-075002563.html
- Sun 13 Dec | Latin Times | GameStop Tumbles 17.6% After Quietly Dumping All Its Bitcoin and Floating a Massive Share Sale
  https://www.latintimes.com/gamestop-exits-bitcoin-files-600-million-share-sale-602642
- Sun 13 Dec | Yahoo Finance | GameStop confirms full Bitcoin exit in Q3 filing: 3,858 BTC sold for $328.7M
  https://finance.yahoo.com/markets/crypto/articles/gamestop-confirms-full-bitcoin-exit-164437552.html
- Sun 13 Dec | TheStreet | GameStop’s 600 million-share gamble raises a big question
  https://www.thestreet.com/investing/gamestops-600-million-share-gamble-raises-a-big-question
## DELL -8.8%  Dell Technologies
- Mon 14 Dec | Simply Wall St | Why Dell Stock Is Down 8.8% And What's Next
  https://simplywall.st/stocks/us/tech/nyse-dell/dell-technologies/news/why-dell-stock-is-down-88-and-whats-next
- Sun 13 Dec | TradingKey | Dell Stock Forecast: $95B AI Backlog Meets Rising Channel Support at $559
  https://www.tradingkey.com/analysis/stocks/us-stocks/262178315-dell-stock-forecast-ai-backlog-559-support-tradingkey
- Sat 12 Dec | 24/7 Wall St. | Michael Dell Bought Out His Own Shareholders in 2013. Carl Icahn Warned They Were Being 'Forced to Sell' Too Cheap. His Dell Shares Are Worth About $80 Billion Today
  https://247wallst.com/investing/2026/12/12/michael-dell-bought-out-his-own-shareholders-in-2013-carl-icahn-warned-they-were-being-forced-to-sell-too-cheap-his-dell-shares-are-worth-about-80-billion-today/
- Sat 12 Dec | Yahoo! Finance Canada | Dell Technologies Inc. (DELL) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/MS_0P0001FDGE_AnalystReport_1797037188000
## PFG -8.6%  Principal Financial Group
- Sun 13 Dec | The Globe and Mail | Principal Financial Establishes $450 Million Commercial Paper Program
  https://www.theglobeandmail.com/investing/markets/markets-news/Tipranks/9266501/principal-financial-establishes-450-million-commercial-paper-program/
- Sun 13 Dec | Investing.com Nigeria | Form 4 Principal Financial Group Inc: Roger C. Hochschild (Director) For: 4 December
  https://ng.investing.com/news/stock-market-news/form-4-principal-financial-group-inc-roger-c-hochschild-director-for-4-december-93CH-2858492
- Sat 12 Dec | TipRanks | Principal Financial Establishes $450 Million Commercial Paper Program
  https://www.tipranks.com/news/company-announcements/principal-financial-establishes-450-million-commercial-paper-program
- Sat 12 Dec | MarketWatch | Is the money in my 401(k) safe? What to know as Principal Financial locks people out of their retirement accounts.
  https://www.marketwatch.com/story/is-the-money-in-my-401-k-safe-what-to-know-as-principal-financial-locks-people-out-of-their-retirement-accounts-2af5770d
## PR -8.3%  Permian Resources
- Sat 12 Dec | Simply Wall St | Permian Resources (PR) In Focus On 2026 Growth Story With Valuation In The Spotlight
  https://simplywall.st/stocks/us/energy/nyse-pr/permian-resources/news/permian-resources-pr-in-focus-on-2026-growth-story-with-valu
- Sat 12 Dec | MarketBeat | Permian Resources (NYSE:PR) Raised to "Buy" at Wall Street Zen
  https://www.marketbeat.com/instant-alerts/analyst-permian-resources-nyse-pr-raised-to-buy-at-wall-street-zen-2026-12-12/
- Sat 12 Dec | Yahoo Finance Singapore | Permian Resources Corporation (PR) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/PR/
- Sat 12 Dec | Yahoo! Finance Canada | Permian Resources Corporation (PR) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/PR/
## APA -8.3%  APA
- Mon 14 Dec | Kalkine Media | S&P 500 Stock in Focus: APA (NASDAQ:APA) Declares a Regular Dividend
  https://kalkinemedia.com/us/stocks/oil-gas/sp-500-stock-in-focus-apa-nasdaqapa-declares-a-regular-dividend
- Mon 14 Dec | TipRanks | APA Group Announces AUD 0.28000000 Distribution for Stapled Securities
  https://www.tipranks.com/news/company-announcements/apa-group-announces-aud-0-28000000-distribution-for-stapled-securities
- Sun 13 Dec | AFR | Gas pipelines giant APA Group launches $1.1b share placement
  https://www.afr.com/street-talk/pipelines-giant-apa-group-launches-1-1b-cash-call-20261214-p61m6d
- Sun 13 Dec | Yahoo Finance | Is APA (APA) Undervalued After Reaffirming Its Quarterly Dividend?
  https://finance.yahoo.com/markets/stocks/articles/apa-apa-undervalued-reaffirming-quarterly-080725770.html
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: AVGO, NVDA, COST, COMI, ABUK, ETEL, ORAS, CLHO, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-14 META dividend
- 2026-12-14 ORCL results (expected)

## Views
- due 2026-12-17: The one-year T-bill yield stays above 25% through the December 17 meeting (on track)
- due 2026-12-17: The dollar stays below EGP 56.50 through the central bank's December 17 meeting (on track)
    Views: nothing to change.

## Fair value
- Changed since the last run: EMFD +46% -> +41% (medium -> high); CSAG +17% -> +16% (medium -> low); MPRC +1% -> +14% (medium -> medium); CCAP +21% -> +8% (medium -> medium).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.1, +104%), MASR (P/E 4.3, +95%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, QNBE, ADIB, MHOT, MTIE, ZMID, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-14. Open each story before using it.
## COMI  (8 leads)
- Mon 14 Dec | شبكة تواصل الإخبارية | البنك التجاري الدولي CIB يشارك في برنامج التطوير المهني بالجامعة الألمانية بالقاهرة اليوم
  https://twaslnews1.twaslnews.com/9509183/
  (page: did not load (403))
- Sun 13 Dec | ad-hoc-news.de | Commercial International Bank stock signs USD 43.2m Hayat deal
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/commercial-international-bank-stock-signs-usd-43-2m-hayat-deal/70669590
  > Commercial International Bank Egypt has signed a USD 43.2 million investment-financing agreement with Hayat Egypt, according to IntelliNews. The report was published on Sunday, December 13, 2026, and said the agreement is intended to support Hayat Egypt's manufacturing and international expansion plans.
- Sun 13 Dec | عالم المال | شهادة ادخار CIB الثلاثية بعائد 40% مقدمًا.. كيف تحسب الأرباح؟
  https://alamalmal.net/article/945640/شهادة-ادخار-CIB-الثلاثية-بعائد-40-مقدمًا
  > طرح البنك التجاري الدولي CIB شهادة ادخار ثلاثية جديدة بعائد إجمالي يصل إلى 40% يصرف مقدمًا، في إطار تنويع الأوعية الادخارية المتاحة أمام العملاء خلال ديسمبر 2026، مع إتاحة شهادات أخرى بعوائد ثابتة ومتغيرة ودوريات صرف مختلفة.
## TMGH  (8 leads)
- Mon 14 Dec | الجريدة العقارية | شركة الكثيري القابضة توقع عقدًا بـ105 ملايين ريال مع مجموعة طلعت مصطفى في سلطنة عمان
  https://www.aleqaria.com.eg/post/details/361904/مجموعة-طلعت-مصطفى-30936
  > أعلنت شركة الكثيري القابضة توقيع شركتها التابعة، شركة مساندة الإمداد، عقدًا مع شركة مجموعة طلعت مصطفى مسقط للتطوير العقاري، بقيمة تقارب 105 ملايين ريال، لتنفيذ أعمال ضمن مشروع «جود بروجكت» (Jood Project) في مدينة السلطان هيثم بسلطنة عمان.
- Mon 14 Dec | العربية | "الكثيري" توقع عقداً مع "طلعت مصطفى" بـ28 مليون دولار لتنفيذ مشروع سكني بعُمان
  https://www.alarabiya.net/aswaq/realestate/2026/12/14/الكثيري-توقع-عقدا-مع-طلعت-مصطفى-بـ28-مليون-دولار-لتنفيذ-مشروع-سكني-بع-مان-
  (page: did not load (403))
- Mon 14 Dec | الجريدة العقارية | هشام طلعت مصطفى: لا توجد فقاعة عقارية في مصر والطلب يصل إلى مليون وحدة سنويًا (فيديو)
  https://www.aleqaria.com.eg/post/details/361887/هشام-طلعت-مصطفى-لا-توجد-فقاعة-عقارية-في-مصر-والطلب-يصل-إلى-مليون-وحدة-سنويًا-فيديو
  > قال هشام طلعت مصطفى، الرئيس التنفيذي لمجموعة طلعت مصطفى القابضة، إن الحديث عن وجود فقاعة عقارية في مصر نتيجة التضخم أو تحركات سعر العملة المحلية لا يعكس، من وجهة نظره، حقيقة الطلب في السوق، مؤكدًا أن هناك احتياجًا حقيقيًا يتراوح بين 900 ألف ومليون وحدة سكنية سنويًا.
## ETEL  (3 leads)
- Sun 13 Dec | بوابة التكنولوجيا المالية | «المصرية للاتصالات»: نستحوذ على 92% من سوق خدمات الاتصالات بالمجتمعات العمرانية المغلقة
  https://fintechgate.net/260048
  > التكنولوجيا تعيد تشكيل المنافسة العقارية «المصرية للاتصالات»: نستحوذ على 92% من سوق خدمات الاتصالات بالمجتمعات العمرانية المغلقة
- Sun 13 Dec | أقرأ 24 | تامر المهدي: مين رئيس المصرية للاتصالات التنفيذي؟ مسيرته من جيزي إلى WE
  https://iqraa24.com/109330/tamer-el-mahdi-telecom-egypt-ceo-profile/
  > المهندس تامر المهدي هو العضو المنتدب والرئيس التنفيذي للشركة المصرية للاتصالات، وتولى المنصب في 30 سبتمبر 2025 خلفًا للمهندس محمد نصر الدين، بعدما كان عضوًا بمجلس إدارة الشركة منذ مارس 2025 ممثلًا عن الحكومة المصرية. دوره الحالي في المصرية للاتصالات مسيرته قبل المصرية للاتصالات
- Sat 12 Dec | شبكة تواصل الإخبارية | 59% من أرباح «المصرية للاتصالات» من «فودافون» و53.5% من القروض تستحق خلال عام
  https://twaslnews1.twaslnews.com/9410096/
  (page: did not load (403))
## PHDC  (3 leads)
- Sun 13 Dec | أصول مصر | الأسهم العقارية بالبورصة المصرية.. المطورون العرب وبالم هيلز تتصدران الارتفاعات الأحد
  https://www.osoulmisrmagazine.com/454807
  > الأسهم العقارية بالبورصة المصرية.. المطورون العرب وبالم هيلز تتصدران الارتفاعات الأحد تراجعت غالبية أسهم الشركات العقارية المدرجة بالبورصة المصرية في ختام تعاملات جلسة اليوم الأحد، إذ انخفضت أسهم 8 شركات، مقابل ارتفاع سهمين. تصدر سهم عامر جروب قائمة الأسهم العقارية الأكثر تراجعاً، بنسبة 2.90%، ليغلق عند مستوى 3.68 جنيه، مقابل 3.79 جنيه بنهاية الجلسة السابقة.
- Sun 13 Dec | https://www.youlyou.com/ | القلعة وسيدبك وبالم هيلز تقود ارتفاعات الأسهم القيادية بالبورصة.. وإي إف جي تتراجع 4.7%
  https://www.youlyou.com/116384
  > 1- القلعة للاستثمارات المالية تتصدر ارتفاعات الأسهم القيادية بنسبة 8.47% إلى 5.76 جنيه 2- مجموعة إي إف جي القابضة تتصدر التراجعات بنسبة 4.7% إلى 25.16 جنيه 3- إي فاينانس تتراجع 4.07% وراية القابضة تهبط 3.10% 4- سهم القلعة يتصدر كميات التداول بنحو 168.8 مليون سهم 5- البنك التجاري الدولي يتراجع 0.56% وطلعت مصطفى تنخفض 1.83%
- Sun 13 Dec | بوابة التكنولوجيا المالية | «بالم هيلز» تدرس تنفيذ مشروعين عقاريين جديدين بالشراكة مع «جهاز مستقبل مصر»
  https://www.fintechgate.net/260022
  > توسعات مرتقبة بعد مشروع غرب القاهرة «بالم هيلز» تدرس تنفيذ مشروعين عقاريين جديدين بالشراكة مع «جهاز مستقبل مصر»
## SWDY  (1 leads)
- Sun 13 Dec | بوابة التكنولوجيا المالية | «السويدي» تصنع معدات الري المحوري محليًا بنسبة 100% لمشروعات «جهاز مستقبل مصر» بالداخل والخارج
  https://www.fintechgate.net/260025
  > شراكة تستهدف زيادة الصادرات المصرية «السويدي» تصنع معدات الري المحوري محليًا بنسبة 100% لمشروعات «جهاز مستقبل مصر» بالداخل والخارج
## ORAS  (8 leads)
- Mon 14 Dec | شبكة تواصل الإخبارية | أوراسكوم كونستراكشون تبدأ إنتاج المياه المعالجة بمشروع إمدادات المياه المستدامة في أبوظبي
  https://twaslnews1.twaslnews.com/9510258/
  (page: did not load (403))
- Mon 14 Dec | شبكة تواصل الإخبارية | أوراسكوم للإنشاءات تبدأ إنتاج المياه المعالجة ضمن مشروع إمدادات المياه المستدامة في أبوظبي
  https://twaslnews1.twaslnews.com/9509481/
  (page: did not load (403))
- Mon 14 Dec | جريدة المال | تحالف أوراسكوم للإنشاءات يبدأ إنتاج المياه المعالجة ضمن مشروع إمدادات المياه المستدامة في أبوظبي
  https://almalnews.com/2153695/تحالف-أوراسكوم-للإنشاءات-يبدأ-إنتاج-المياه-المعالجة/
  > تعلن شركة أوراسكوم كونستراكشون بي. سي أن تحالف أوراسكوم للإنشاءات بدأ بإنتاج المياه المعالجة في منشأة معالجة مياه البحر التابعة لمشروع إمدادات المياه المستدامة (Project Wave) في إمارة أبوظبي بدولة الإمارات العربية المتحدة.
- Mon 14 Dec | شبكة تواصل الإخبارية | تحالف «أوراسكوم للإنشاءات» يبدأ إنتاج المياه المعالجة في أبوظبي
  https://twaslnews1.twaslnews.com/9509205/
  (page: did not load (403))
- Mon 14 Dec | جريدة حابي | تحالف أوراسكوم للإنشاءات يبدأ إنتاج المياه المعالجة ضمن مشروع Project Wave في أبوظبي
  https://hapijournal.com/2026/12/14/تحالف-أوراسكوم-للإنشاءات-يبدأ-إنتاج-ا/
- Mon 14 Dec | أموال الغد | «أوراسكوم للإنشاءات» تبدأ إنتاج المياه المعالجة بمشروع «ويف» في أبوظبي
  https://amwalalghad.com/2026/12/14/أوراسكوم-للإنشاءات-تبدأ-إنتاج-المي/
- Mon 14 Dec | https://www.youlyou.com/ | تحالف أوراسكوم كونستراكشون يبدأ إنتاج المياه المعالجة لحقول أدنوك في أبوظبي
  https://www.youlyou.com/117052
- Mon 14 Dec | بوابة التكنولوجيا المالية | تحالف «أوراسكوم للإنشاءات» يبدأ إنتاج المياه المعالجة بأكبر محطة لإزالة الكبريتات عالميًا في أبوظبي
  https://fintechgate.net/260080
## FWRY  (1 leads)
- Mon 14 Dec | ad-hoc-news.de | Fawry stock capital plan doubles paid-in capital to EGP 3.4bn
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/fawry-stock-capital-plan-doubles-paid-in-capital-to-egp-3-4bn/70669647
  > Fawry plans to double its issued and paid-in capital to about EGP 3.41 billion after the Financial Regulatory Authority approved the proposal on Wednesday, December 9, 2026.
## ABUK  (3 leads)
- Sun 13 Dec | عالم الطاقة | أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية
  https://www.alamaltaqa.com/52433
  > أبوقير للأسمدة تحصل على شهادة التحقق الدولي للبصمة الكربونية أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية حصولها على شهادة التحقق الدولية للبصمة الكربونية للشركة الصادرة عن جهة التحقق الدولية المستقلة (TUV HELLAS (TÜV NORD باليونان، وفقاً لمتطلبات المواصفة الدولية 1:2018-14064 ISO، حيث تمت أعمال المراجعة والتحقق وفقاً للمواصفة الدولية .ISO 14064-3:2019
- Sun 13 Dec | اخبارك نت | «أبوقير للأسمدة» تحصل على شهادة البصمة الكربونية وتصدر إعلانات بيئية لمنتجاتها الرئيسية | أموال الغد
  https://akhbarak.net/news/details/49605291/4/أبوقير-للأسمدة-تحصل-على-شهادة-البصمة-الكربونية-وتصدر-إعلانات-بيئية-لمنتجاتها-الرئيسية-أموال-الغد
  > أعلنت شركة أبوقير للأسمدة والصناعات الكيماوية نجاحها في الحصول على شهادة التحقق الدولية للبصمة الكربونية للشركة، إلى جانب إصدار ونشر الإعلانات البيئية لعدد من منتجاتها الرئيسية على منصة دولية متخصصة، في خطوة تستهدف تعزيز الاستدامة البيئية ورفع القدرة التنافسية لمنتجاتها بالأسواق العالمية.
- Sun 13 Dec | جريدة البورصة | "أبو قير للأسمدة" تحصل على شهادة دولية للبصمة الكربونية لمنتجاتها
  https://alborsaanews.com/2026/12/13/2013104
  > كشفت شركة أبو قير للأسمدة والصناعات الكيماوية، عن نجاحها في الحصول على شهادة التحقق الدولية للبصمة الكربونية للشركة. بالإضافة إلى إصدار الإعلانات البيئية لعدد من منتجاتها الرئيسية ونشرها على منصة دولية متخصصة، لتصبح أول شركة في قطاع الأسمدة المصري تجمع بين الإنجازين.
## HRHO  (8 leads)
- Mon 14 Dec | شبكة تواصل الإخبارية | رئيس وحدة الاقتصاد بهيرميس: استمرار أسعار الوقود دون مستويات استرداد التكلفة ما يرجح زيادة جديدة في مارس
  https://twaslnews1.twaslnews.com/9509943/
  (page: did not load (403))
- Mon 14 Dec | waya.media | انقسام توقعات بنوك الاستثمار بشأن الفائدة في مصر.. «غولدمان ساكس» و«هيرميس» يرجحان رفعها 1%
  https://waya.media/arabi/انقسام-توقعات-بنوك-الاستثمار-بشأن-الف/
  > تتباين توقعات بنوك الاستثمار بشأن قرار البنك المركزي المصري في اجتماع ديسمبر، بين ترجيحات برفع أسعار الفائدة 100 نقطة أساس، مدفوعة بتسارع التضخم إلى 14.3% في نوفمبر وزيادة أسعار الوقود، وتوقعات بتثبيت الفائدة استنادًا إلى ارتفاع العائد الحقيقي.
- Mon 14 Dec | اوان مصر | هل ترفع الحكومة أسعار الوقود مجددا في مارس المقبل؟.. «هيرميس» تكشف مفاجأة
  https://www.awanmasr.com/هل-ترفع-الحكومة-أسعار-الوقود-مجددا-في-م/
  > توقع بنك «غولدمان ساكس» ومؤسسة الاستثمار الإقليمية «إي إف جي هيرميس» اتجاه البنك المركزي المصري إلى رفع أسعار الفائدة بمقدار 100 نقطة أساس، بما يعادل 1%، خلال اجتماعه المقرر هذا الأسبوع، في ظل تزايد الاختلاف بين توقعات المؤسسات المالية بشأن مستقبل السياسة النقدية، عقب الارتفاع المفاجئ لمعدلات التضخم وزيادة أسعار الوقود.
- Mon 14 Dec | بوابة المصرف | جولدمان ساكس يغيّر رهاناته على الفائدة في مصر.. وهيرميس ترسم مسار الخفض في 2027
  https://www.almasraf.news/جولدمان-ساكس-يغيّر-رهاناته-على-الفائد/
  > 22 يومًا فقط فصلت بين توقعات «جولدمان ساكس» بتثبيت الفائدة المصرية عند 20% وترجيحه رفعها 100 نقطة أساس في الاجتماع الأخير للبنك المركزي المصري خلال 2026. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Mon 14 Dec | DNE Africa | Goldman and EFG Hermes expect Egypt interest rates to rise
  https://africa.dailynewsegypt.com/egypt-interest-rates-goldman-efg/
- Mon 14 Dec | ad-hoc-news.de | EFG Holding stock: EFG Hermes completes EGP 9.6 billion IPO role
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/efg-holding-stock-efg-hermes-completes-egp-9-6-billion-ipo-role/70669630
- Sun 13 Dec | موقع متناهي | إي اف چي هيرميس لإدارة الأصول تطلق صندوقًا استثماريًا متخصصًا في الطروحات العامة الأولية (IPO Fund) بمصر
  https://motanahy.com/إي-اف-چي-هيرميس-لإدارة-الأصول-تطلق-صندو/
- Sun 13 Dec | موقع الموقع | «جولدمان ساكس» و«هيرميس» يتوقعان رفع أسعار الفائدة 1% الخميس المقبل
  https://almawq3.com/جولدمان-ساكس-وهيرميس-يتوقعان-رفع/
## CLHO  (1 leads)
- Sun 13 Dec | ad-hoc-news.de | Cleopatra Hospitals stock: Q3 net profit falls 6.3%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-q3-net-profit-falls-6-3-prozent/70669575
  > Cleopatra Hospitals Group's consolidated net profit fell 6.3 percent year over year to EGP 252.02 million in the third quarter of 2026, according to IntelliNews. The company released the results on December 7 for the quarter ended September 30. Quarterly revenue increased 38.79 percent year over year to EGP 2.69 billion. [Figures on the page: consolidated; nine months; one quarter. Check which one each figure is.]
## JUFO  (2 leads)
- Mon 14 Dec | ad-hoc-news.de | Juhayna stock: EGP 1.73 billion Enmaa farm expansion under way
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/juhayna-stock-egp-1-73-billion-enmaa-farm-expansion-under-way/70669678
  > Juhayna Food Industries is advancing an EGP 1.73 billion expansion at its Enmaa dairy farm in Mandisha, Bahariya Oasis, according to FollowICT. The company presented the project during a visit by Global Dairy Farmers from December 5 to 8, 2026.
- Sat 12 Dec | https://www.youlyou.com/ | جهينة تستضيف 40 خبيرًا ومستثمرًا دوليًا وتوسّع مزرعة «إنماء» باستثمارات 1.73 مليار جنيه
  https://www.youlyou.com/115645
  (page read: it never names the company, so probably not about it: skip)
## MFPC  (4 leads)
- Sun 13 Dec | جريدة حابي | ملف.. أصداء إيجابية لصفقة استحواذ موبكو وأبو قير للأسمدة
  https://hapijournal.com/2026/12/13/ملف-أصداء-إيجابية-لصفقة-استحواذ-موبكو/
  > أصداء إيجابية لصفقة استحواذ موبكو وأبو قير للأسمدة تم الكشف عنها لأول مرة خلال مؤتمر جريدة حابي السنوي الثامن [Figures on the page: consolidated; attributable to shareholders. Check which one each figure is.]
- Sun 13 Dec | شبكة تواصل الإخبارية | أحمد سالم: صفقة استحواذ موبكو وأبو قير خطوة إيجابية لتعظيم القيمة الاستثمارية
  https://twaslnews1.twaslnews.com/9459899/
  (page: did not load (403))
- Sun 13 Dec | شبكة تواصل الإخبارية | محمد عياد: تبادل الأسهم الأنسب لتنفيذ صفقة موبكو وأبو قير مع الحفاظ على حقوق صغار المساهمين
  https://twaslnews1.twaslnews.com/9459577/
  (page: did not load (403))
## EAST  (2 leads)
- Sat 12 Dec | Pioneers Misr | «الشرقية للدخان» تتصدر الأسهم الأكثر تداولًا بالبورصة المصرية بقيمة 1.87 مليار جنيه خلال أسبوع
  https://pioneersmisr.com/125538/
  > تصدرت شركة الشرقية للدخان «إيسترن كومباني» قائمة الأسهم الأكثر تداولًا من حيث قيمة التعاملات بالبورصة المصرية خلال الأسبوع الممتد من 6 إلى 10 ديسمبر 2026، بقيمة تداول بلغت 1.87 مليار جنيه، وفقًا للتقرير الأسبوعي للبورصة المصرية.
- Sat 12 Dec | جريدة المال | الشرقية للدخان تتصدر الأسهم الأكثر تداولًا بالبورصة بقيمة 1.88 مليار جنيه خلال أسبوع
  https://almalnews.com/2153284/الشرقية-للدخان-تتصدر-الأسهم-الأكثر-تداولًا-بالبورصة/
  > تصدر سهم «الشرقية - إيسترن كومباني» قائمة الأسهم الأكثر نشاطًا من حيث قيمة التداول في السوق الرئيسي (بدون الصفقات) خلال تعاملات الأسبوع المنتهي، وسجل قيمة تداول بلغت 1.88 مليار جنيه بنسبة 6.1% من إجمالي التداول، بحجم تداول وصل إلى 55.96 مليون ورقة، وأغلق عند 33.81 جنيه مرتفعًا بنسبة 0.12%.
## EFIH  (5 leads)
- Sun 13 Dec | مجلة البوصلة الاقتصادية | البورصة توافق على قيد أسهم زيادة رأسمال "إي فاينانس" تمهيداً للاستحواذ على "تمويلي"
  https://www.alboslanews.com/أسواق-مال/البورصة-توافق-على-قيد-أسهم-زيادة-رأسمال-إي-فاينانس-تمهيداً-للاستحواذ-على-تمويلي-432406
  > البورصة توافق على قيد أسهم زيادة رأسمال "إي فاينانس" تمهيداً للاستحواذ على "تمويلي" الأحد 13 ديسمبر 2026 -05:08 [Figures on the page: standalone; consolidated; nine months. Check which one each figure is.]
- Sun 13 Dec | شبكة تواصل الإخبارية | البورصة توافق على زيادة رأسمال إي فاينانس إلى 1.8 مليار جنيه عبر مبادلة أسهم تمويلي
  https://twaslnews1.twaslnews.com/9456256/
  (page: did not load (403))
- Sun 13 Dec | https://www.youlyou.com/ | غدا.. إدراج أسهم زيادة رأسمال إي فاينانس بالبورصة بعد الاستحواذ على تمويلي
  https://www.youlyou.com/116258
  > 1- البورصة توافق على زيادة رأسمال إي فاينانس بقيمة 73.04 مليون جنيه 2- يرتفع رأس المال المصدر والمدفوع للشركة إلى 1.806 مليار جنيه 3- الزيادة موزعة على 146.08 مليون سهم بقيمة اسمية 50 قرشا للسهم. 4- الزيادة مقابل الاستحواذ غير المباشر على 99.32% من أسهم شركة تمويلي للخدمات المالية
- Sun 13 Dec | أموال الغد | البورصة تقيد 146.08 مليون سهم زيادة لرأسمال «إي فاينانس» إلى 1.806 مليار جنيه
  https://amwalalghad.com/2026/12/13/البورصة-تقيد-146-08-مليون-سهم-زيادة-لرأسمال/
  > وافقت لجنة قيد الأوراق المالية بالبورصة المصرية على قيد أسهم زيادة رأس المال المصدر والمدفوع لشركة «إي فاينانس للاستثمارات المالية والرقمية» بقيمة 73.04 مليون جنيه، ليرتفع رأس المال من 1.733 مليار جنيه إلى 1.806 مليار جنيه.
- Sun 13 Dec | مباشر | البورصة المصرية تقر قيد أسهم زيادة رأسمال إي فاينانس إلى 1.8 مليار جنيه
  https://www.mubasher.info/news/21592643/البورصة-المصرية-تقر-قيد-أسهم-زيادة-رأسمال-إي-فاينانس-إلى-1-8-مليار-جنيه
## BQDC  (3 leads)
- Mon 14 Dec | مدار الساعة | المدعى عليهم: أردنيون.. أقامها: بنك القاهرة عمان (أسماء) | مدار الساعة
  https://alsaa.net/article/659823/المدعى-عليهم-أردنيون-أقامها-بنك-القاهرة-عمان-أسماء
  (page: only 31 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | بنكي | بنك القاهرة يوظف 55.1% من ودائع في منح القروض
  https://www.bankygate.com/203965
  > كشف تحليل أجراه موقع «بنكي» على القوائم المالية المستقلة لبنك القاهرة عن الفترة المنتهية في سبتمبر 2026، عن تحسن ملحوظ في كفاءة توظيف الموارد، حيث سجل معدل توظيف الودائع في القروض 55.1% بنهاية الربع الثالث من 2026، ما يعكس توجه البنك نحو تعظيم العائد من قاعدة ودائعه مع الحفاظ على مستويات آمنة من السيولة. [Figures on the page: standalone; nine months; one quarter. Check which one each figure is.]
- Sun 13 Dec | بنكي | بنك القاهرة
  https://www.bankygate.com/Keyword/94208
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EGAL  (1 leads)
- Mon 14 Dec | ad-hoc-news.de | Egypt Aluminum stock plans 300,000 tonnes of new capacity
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egypt-aluminum-stock-plans-300-000-tonnes-of-new-capacity/70669627
  > Egypt Aluminum plans to expand production and exports through a partnership with Trafigura, according to a report published by WNW on December 10, 2026. The expansion would add about 300,000 tonnes of annual capacity at the company's Nag Hammadi complex and bring total output close to 600,000 tonnes.
## AMOC  (3 leads)
- Sat 12 Dec | جريدة البورصة | "أموك".. زيادة أسعار المنتجات تدعم الربحية
  https://alborsaanews.com/2026/12/12/2012976
  > تتجه الأنظار إلى سهم الإسكندرية للزيوت المعدنية “أموك”، في ظل تحريك أسعار المنتجات البترولية محليًا الأسبوع الماضي، وما قد يتيحه ذلك من فرص لتحسين القيمة البيعية لمنتجات الشركة، التي تشمل السولار والجازولين والمازوت والنافتا والزيوت المعدنية.
- Sat 12 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - آراء المحللين | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/analyst-opinion
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 12 Dec | مباشر | الاسكندرية للزيوت المعدنية (AMOC) - التقسيم | مباشر
  https://www.mubasher.info/markets/EGX/stocks/AMOC/segmentation
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (2 leads)
- Sun 13 Dec | https://www.youlyou.com/ | القلعة وسيدبك وبالم هيلز تقود ارتفاعات الأسهم القيادية بالبورصة.. وإي إف جي تتراجع 4.7%
  https://www.youlyou.com/116384
  > 1- القلعة للاستثمارات المالية تتصدر ارتفاعات الأسهم القيادية بنسبة 8.47% إلى 5.76 جنيه 2- مجموعة إي إف جي القابضة تتصدر التراجعات بنسبة 4.7% إلى 25.16 جنيه 3- إي فاينانس تتراجع 4.07% وراية القابضة تهبط 3.10% 4- سهم القلعة يتصدر كميات التداول بنحو 168.8 مليون سهم 5- البنك التجاري الدولي يتراجع 0.56% وطلعت مصطفى تنخفض 1.83%
- Sat 12 Dec | EnterpriseAM | Saudi crude is loading again at Sidi Kerir terminal after ten days without a cargo
  https://enterpriseam.com/egypt/2026/12/13/saudi-crude-is-loading-again-at-sidi-kerir-terminal-after-ten-days-without-a-cargo/
  > IN TODAY’S ISSUE: The IMF has signed our last check. The Fund cleared the final reviews of our program on Friday, releasing about USD 2.3 bn four days before the program expires on 15 December and bringing total disbursements to about USD 9.5 bn.
## EFID  (1 leads)
- Sun 13 Dec | ad-hoc-news.de | Edita Food Industries stock raises Morocco stake to 99.02%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/edita-food-industries-stock-raises-morocco-stake-to-99-02-prozent/70669574
  > Edita Food Industries acquired Dislog Group's 20.35 percent stake in Edita Food Industries Morocco on December 3, lifting its ownership of the subsidiary to 99.02 percent. The company announced the transaction in a company release. Edita said the acquisition strengthens its presence in Morocco, where it has operated with Dislog Group since 2018.
## AAPL  (8 leads)
- Sun 13 Dec | Yahoo Finance | Why Wall Street Sees Just 1.3% Upside in Apple's Largest-Ever Product Cycle
  https://finance.yahoo.com/markets/stocks/articles/why-wall-street-sees-just-230000654.html
  > Apple is planning six new iPhones and its first smart glasses for 2027, in what Bloomberg calls the company's largest-ever product cycle. Wall Street's average price target still sits just 1.3% above Apple stock's Friday close. The 28 analysts tracked by TipRanks average $342.95, against a $338.65 close.
- Sun 13 Dec | FourWeekMBA | Microsoft Paid $150M for Apple Stock; in MSFT, $3.68B Now
  https://fourweekmba.com/ai-microsoft-paid-150m-for-apple-stock-in-msft-3-68b-now/
  (page: did not load (403))
- Sun 13 Dec | Bybit | $AAPLXUSDT has a defined link to Apple stock, but scarcity
  https://www.bybit.com/es-MX/social/post/5476377146884550512
  > $AAPLXUSDT has a defined link to Apple stock, but scarcity alone does not explain its price performance. What matters is whether demand for AAPLX can consistently absorb available token supply and whether existing holders are willing to distribute their positions.
## MSFT  (8 leads)
- Mon 14 Dec | blockchain.news | Microsoft (MSFT) Stock Price Prediction: $442.62 tests support as bearish averages collide with bullish analyst targets
  https://blockchain.news/news/20261214-price-prediction-msft-44262-tests-support-as-bearish-averages
  > MSFT price action is weak, but not disorderly Microsoft (MSFT) was trading at $442.62, down 0.11% on the session, with a 24-hour range of $443.62 to $440.47. That puts the stock just above immediate support at $440.85 and still below strong resistance at $445.39.
- Mon 14 Dec | ad-hoc-news.de | Microsoft stock slips to EUR 409.00, down 0.37%
  https://www.ad-hoc-news.de/boerse/news/vorboerse/microsoft-stock-slips-to-eur-409-00-down-0-37-prozent/70670139
  > Microsoft operates across cloud services, productivity software, gaming and artificial-intelligence platforms. On Xetra, the stock closed at EUR 410.50 on Friday, December 11, 2026. - Microsoft stock traded below Friday's Xetra close in early Monday dealings.
- Mon 14 Dec | Upstox | IndiGo shares fall 1%: Airline cancels 12% of scheduled flights due to global Microsoft outage; systems back online
  https://upstox.com/news/market-news/stocks/indi-go-shares-fall-1-airline-cancels-12-of-scheduled-flights-due-to-global-microsoft-outage-systems-back-online/article-204978/
  (page read: it never names the company, so probably not about it: skip)
## NVDA  (8 leads)
- Mon 14 Dec | TradingView | Nvidia Should Lower Its Guidance In 2027 To Help Semiconductor Industry Bottom, Says Klay Group Analyst
  https://www.tradingview.com/news/stocktwits:726e96ac1094b:0-nvidia-should-lower-its-guidance-in-2027-to-help-semiconductor-industry-bottom-says-klay-group-analyst/
  > Nvidia Should Lower Its Guidance In 2027 To Help Semiconductor Industry Bottom, Says Klay Group Analyst - Ebrahim said that as Nvidia battles legislative challenges to exporting its chips to China, some sales to Southeast Asia are going to “disappear,” and reallocation to competitors is also unlikely.
- Mon 14 Dec | Investing.com | Nvidia: Is the Stock a Bargain or a Falling Knife?
  https://www.investing.com/analysis/nvidia-is-the-stock-a-bargain-or-a-falling-knife-200693476
  > Last week Nvidia’s stock price reached an area that gives us several reasons to think it’s a bargain and could be forming a major low. However, there are at least as many arguments that it’s a falling knife that will cut through $125.
- Mon 14 Dec | PrimeXBT | Nvidia Could Help Chip Stocks Find a Floor by Cutting Its 2027 Guidance, Analyst Says
  https://primexbt.com/news/nvidia-could-help-chip-stocks-find-a-floor-by-cutting-its-2027-guidance-analyst/
  > Aadil Ebrahim of Klay Group says Nvidia could help chip stocks find a bottom by cutting its 2027 revenue growth forecast. The Philadelphia Semiconductor Index closed Friday about 37% below its June 22 peak.
## AMZN  (8 leads)
- Mon 14 Dec | Trefis | How Much Of Amazon’s Profit Is Really Anthropic?
  https://www.trefis.com/stock/amzn/articles/634509/how-much-of-amazon-s-profit-is-really-anthropic/2026-12-14
  > How Much Of Amazon’s Profit Is Really Anthropic? If you own Amazon.com and hope Anthropic‘s arrival on the stock market lifts your shares, it helps to know that Amazon has already counted a big part of that windfall in its profit.
- Mon 14 Dec | Kalkine Media | S&P 500 Stock in Focus: Amazon (NASDAQ:AMZN) Unveils Ergo Model and Faster Trainium Chips
  https://kalkinemedia.com/us/stocks/bluechip/sp-500-stock-in-focus-amazon-nasdaqamzn-unveils-ergo-model-and-faster-trainium-chips
  > - According to Dataquest, a speed that matters for coding assistants and automated agents where latency directly affects usability. - For regulated industries and government agencies, that flexibility can be decisive.
- Mon 14 Dec | The Motley Fool | Amazon Just Reiterated Its Plan to Deploy 2 Million More Nvidia GPUs. Here's What I Think of Nvidia Stock Now.
  https://www.fool.com/investing/2026/12/13/amazon-just-reiterated-its-plan-to-deploy-2-million-more-nvidia-gpus-here-s-what-i-think-of-nvidia-stock-now/
  > By Daniel Sparks – - Amazon's cloud boss repeated plans to deploy 2 million more Nvidia GPUs in the next two years. - Nvidia's revenue from the largest cloud and internet companies climbed 23% in its fiscal third quarter from a quarter earlier.
## GOOGL  (8 leads)
- Mon 14 Dec | ad-hoc-news.de | Alphabet stock at EUR 252.03, up 0.95% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/alphabet-stock-at-eur-252-03-up-0-95-prozent-before-xetra/70670269
  > Alphabet stock traded at EUR 252.03 on Lang & Schwarz at 08:28 CET on Monday, December 14, 0.95 percent above the Xetra close of Friday, December 11. Investing.com reported on December 11 that Piper Sandler lowered its Alphabet target from USD 345 to USD 342 while maintaining an Overweight rating.
- Mon 14 Dec | TradingView | Google Reportedly Keeps Next-Gen AI Chips In-House — Cathie Wood Says AI Agents Put Google Search In Harm’s Way
  https://www.tradingview.com/news/stocktwits:f6b9461e0094b:0-google-reportedly-keeps-next-gen-ai-chips-in-house-cathie-wood-says-ai-agents-put-google-search-in-harm-s-way/
  > Google Reportedly Keeps Next-Gen AI Chips In-House — Cathie Wood Says AI Agents Put Google Search In Harm’s Way - Google could reserve its TPU V9 chips for its own data centers from 2028. - Meanwhile, the tech giant will continue to supply TPU V8 chips to OpenAI and Anthropic.
- Mon 14 Dec | Kalkine Media | S&P 500 Stock in Focus: Alphabet (NASDAQ:GOOGL) Takes Gemini Agent Global for Businesses
  https://kalkinemedia.com/us/stocks/communication/sp-500-stock-in-focus-alphabet-nasdaqgoogl-takes-gemini-agent-global-for-businesses
  > - The core design is different from the prompt-and-response chatbots that defined the initial wave of generative AI products. - According to a report from a Google-focused technology news site, the agent is woven into the Workspace applications that a vast number of businesses already use:
## META  (8 leads)
- Mon 14 Dec | marketscreener.com | Meta surges, JPMorgan names it one of its best picks for 2027
  https://www.marketscreener.com/news/meta-surges-jpmorgan-names-it-one-of-its-best-picks-for-2027-ce7850d9db81f124
  (page: did not load (403))
- Mon 14 Dec | Investing.com Canada | Meta’s Instagram, Facebook and WhatsApp hit by widespread outage
  https://ca.investing.com/news/stock-market-news/metas-instagram-facebook-and-whatsapp-hit-by-widespread-outage-5011616
  (page: did not load (403))
- Mon 14 Dec | Investing.com UK | Form 144 Meta Platforms For: 14 December By Investing.com
  https://uk.investing.com/news/stock-market-news/form-144-meta-platforms-for-14-december-93CH-5034578
  (page: did not load (403))
- Mon 14 Dec | ad-hoc-news.de | Meta Platforms stock at EUR 640.35, up 0.91% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/meta-platforms-stock-at-eur-640-35-up-0-91-prozent-before-xetra/70670130
  > Meta Platforms operates social networks, messaging services and digital advertising platforms. On Xetra, the stock closed at EUR 634.60 on Friday, December 11, 2026. Meta Platforms before European trading - The next regular Xetra session falls on Monday, December 14, 2026.
- Mon 14 Dec | marketscreener.com | Thousands of US Users Flag Problems with Meta's Platforms
  https://www.marketscreener.com/news/thousands-of-us-users-flag-problems-with-meta-s-platforms-ce7850d9df8ff122
- Mon 14 Dec | Investing.com | Instagram, Whatsapp, other Meta products down for thousands of US users, Downdetector shows By Reuters
  https://www.investing.com/news/stock-market-news/instagram-whatsapp-other-meta-products-down-for-thousands-of-us-users-downdetector-shows-5084363
- Mon 14 Dec | Benzinga | Instagram, WhatsApp and Facebook Face Widespread Outages as Meta Flags ‘High Disruptions’
  https://www.benzinga.com/markets/tech/26/12/64107123/meta-instagram-facebook-whatsapp-outage
- Mon 14 Dec | Stocktwits | Why Is Meta Stock Rising Today?
  https://stocktwits.com/news-articles/markets/equity/meta-stock-jumps-as-jp-morgan-names-it-among-top-internet-picks-for-2027-muse-tops-eu-app-store-charts/cN580FaR9yD
## TSLA  (8 leads)
- Mon 14 Dec | Gotrade | AI Stocks, Did Nvidia's Huang Derail the Tesla-SpaceX Deal?
  https://www.heygotrade.com/en/news/ai-stocks-nvidia-huang-tesla-spacex-merger/
  > Gotrade News - Tesla stock fell 10.3% on Dec. 7 after Tesla and SpaceX ended their merger talks, according to The Motley Fool. The companies cited valuation, but former Tesla president Jon McNeill says the congressional grilling of Nvidia's Jensen Huang, a central figure for AI stocks, may have played a role. [Figures on the page: standalone; first half. Check which one each figure is.]
- Mon 14 Dec | Gotrade | Tesla Stock (TSLA) Rises 0.4% to $349.17 (Dec 11)
  https://www.heygotrade.com/en/news/tesla-tsla-stock-news-december-14-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Tesla (TSLA) rose 0.37% to $349.17 on December 11, 2026, its first gain after five straight losing sessions.
- Mon 14 Dec | Yahoo Finance | Tesla-SpaceX Merger Talk Collapse Rekindles ‘Piggy Bank’ Concerns Among Musk Supporters – Gary Black Sees FSD Marketing Gaps
  https://finance.yahoo.com/markets/stocks/articles/tesla-spacex-merger-talk-collapse-025921081.html
  > Tesla-SpaceX Merger Talk Collapse Rekindles ‘Piggy Bank’ Concerns Among Musk Supporters – Gary Black Sees FSD Marketing Gaps - Tesla shares plunged 15% last week, while SpaceX gained nearly 10% after merger talks collapsed. - Tesla's $2 billion investment in xAI ultimately became a SpaceX stake worth $2.87 billion at September-end.
## JPM  (8 leads)
- Mon 14 Dec | JournalArta | JPMorgan Chase (JPM) slips as Pinto exit sharpens succession focus
  https://journalarta.com/en/2026/12/14/jpmorgan-chase-jpm-slips-as-pinto-exit-sharpens-succession-focus/
  > JPMorgan Chase (JPM) slips as Pinto exit sharpens succession focus JPMorgan Chase ended Friday little changed but down 4.70% over five sessions, with Daniel Pinto's departure adding to the focus on leadership succession.
- Mon 14 Dec | Investing.com Canada | MGE Energy stock rating cut by JPMorgan on valuation concerns
  https://ca.investing.com/news/stock-market-news/mge-energy-stock-rating-cut-by-jpmorgan-on-valuation-concerns-93CH-5011562
  (page: did not load (403))
- Mon 14 Dec | Investing.com Australia | IDEX stock gets Neutral rating, $242 price target from JPMorgan By Investing.com
  https://au.investing.com/news/stock-market-news/idex-stock-gets-neutral-rating-242-price-target-from-jpmorgan-93CH-4832002
  (page: did not load (403))
## XOM  (8 leads)
- Mon 14 Dec | Trefis | Is ExxonMobil Stock’s Dividend Safe After Oil’s Drop?
  https://www.trefis.com/stock/xom/articles/634557/is-exxonmobil-stock-s-dividend-safe-after-oil-s-drop/2026-12-14
  > Is ExxonMobil Stock’s Dividend Safe After Oil’s Drop? Exxon Mobil stock fell about 5% on Friday, Dec 11, to $152.54. On the same day, a fund that tracks oil futures dropped about 5.5%.
- Mon 14 Dec | KLSE Screener | Petronas faces commercial test to revive Vietnam project after Exxon exit
  https://www.klsescreener.com/v2/news/view/1842484/petronas-faces-commercial-test-to-revive-vietnam-project-after-exxon-exit
  > SINGAPORE: Petronas has taken over Vietnam's largest gas field, sharply improving prospects for production to start as soon as early next decade, but the firm still faces commercial hurdles that long stalled ExxonMobil , officials and analysts say.
- Mon 14 Dec | GuruFocus | ExxonMobil (XOM) Plans $45B in LNG Projects to Diversify Global Supply
  https://www.gurufocus.com/news/9254306/exxonmobil-xom-plans-45b-in-lng-projects-to-diversify-global-supply
  (page: did not load (403))
- Mon 14 Dec | Construction Review | ExxonMobil Advances $45 Billion LNG Projects in Mozambique and Papua New Guinea
  https://constructionreviewonline.com/exxonmobil-advances-45-billion-lng-projects-in-mozambique-and-papua-new-guinea/
  > ExxonMobil is preparing to approve nearly US$45 billion in investments in two major liquefied natural gas (LNG) projects in Mozambique and Papua New Guinea. The proposed developments, Rovuma LNG and Papua LNG, are expected to advance towards construction within weeks, strengthening the company’s position in the global LNG market.
- Mon 14 Dec | ChemAnalyst | Exxon Set to Approve $45 Billion LNG Projects in Mozambique, PNG
  https://www.chemanalyst.com/NewsAndDeals/NewsDetails/exxon-set-to-approve-45-billion-lng-projects-in-mozambique-45918
- Mon 14 Dec | Kalkine Media | S&P 500 Stock in Focus: Exxon Mobil (NYSE:XOM) Steps Into Guyana's Roraima Area
  https://kalkinemedia.com/us/stocks/oil-gas/sp-500-stock-in-focus-exxon-mobil-nysexom-steps-into-guyanas-roraima-area
- Mon 14 Dec | Oil & Gas Middle East | ExxonMobil set to approve $30bn Rovuma LNG project in Mozambique within weeks, FT reports
  https://www.oilandgasmiddleeast.com/news/rovuma-lng-exxonmobil-approval
- Mon 14 Dec | Gulf News | Exxon’s Guyana oil boom hits 1.1 million bopd as Venezuela dispute threatens expansion
  https://gulfnews.com/amp/story/business/energy/exxons-guyana-oil-boom-hits-11-million-bopd-as-venezuela-dispute-threatens-expansion-1.500782671
## AVGO  (8 leads)
- Mon 14 Dec | SSBCrack | Why Broadcom Looks Like a Better AI Stock Bet Than Nvidia Right Now
  https://news.ssbcrack.com/why-broadcom-looks-like-a-better-ai-stock-bet-than-nvidia-right-now/
  > An investor weighing Nvidia and Broadcom in the unsettled artificial-intelligence stock market may find Nvidia’s lower valuation and steep recent decline appealing. But a recent comparison of the two companies favors Broadcom, citing its strong quarterly results, cash generation and exposure to several parts of the AI infrastructure market.
- Mon 14 Dec | Stockhouse | The Next AI Wave Is Inevitable – Siemens Energy, Broadcom and Power Metallic Mines Offer Attractive Opportunities with Triple-Digit Upside Potential
  https://stockhouse.com/opinion/contributors/2026/12/14/the-next-ai-wave-is-inevitable-siemens-energy-broadcom-and-power-metallic-mines
  (page: did not load (403))
- Mon 14 Dec | FourWeekMBA | Broadcom Paid 544M Shares for VMware; Now Worth $191B
  https://fourweekmba.com/ai-broadcom-paid-544m-shares-for-vmware-now-worth-191b/
  (page: did not load (403))
- Mon 14 Dec | BigGo Finance | AI Chip Stocks Diverge: What Separated Nvidia's 8% Weekly Drop From Broadcom's 10% Gain
  https://finance.biggo.com/news/d1854748-760a-4a86-bf6b-67d27e5276dc
  (page: did not load (URLError))
- Mon 14 Dec | Insider Monkey | Investors Are Gobbling Up Broadcom (AVGO) Shares Ahead of These Shareholder Initiatives
  https://www.insidermonkey.com/news/investors-are-gobbling-up-broadcom-avgo-shares-ahead-of-these-shareholder-initiatives-1877607/?amp=1
- Mon 14 Dec | Simply Wall St | Broadcom (AVGO) Stock May Be Reasonably Priced Following Raised AI Outlook
  https://simplywall.st/stocks/us/semiconductors/nasdaq-avgo/broadcom/news/broadcom-avgo-stock-may-be-reasonably-priced-following-raise
- Sun 13 Dec | Nasdaq | Not Nvidia. Not Broadcom. This AI Chipmaker Just Posted Record Revenue and Raised Its Outlook.
  https://www.nasdaq.com/articles/not-nvidia-not-broadcom-ai-chipmaker-just-posted-record-revenue-and-raised-its-outlook
- Sun 13 Dec | TIKR.com | No Nvidia Chip Renter Should “Trade at Valuations Higher Than Nvidia,” Says Jim Chanos. A Warning for AMD and Broadcom
  https://www.tikr.com/blog/no-nvidia-chip-renter-should-trade-at-valuations-higher-than-nvidia-says-jim-chanos-a-warning-for-amd-and-broadcom
## BRK.B  (8 leads)
- Mon 14 Dec | 朝日新聞 | Berkshire-backed Itochu, Mitsubishi among trading houses interested in TEPCO deal, sources say
  https://www.asahi.com/ajw/articles/17131147
  > December 14, 2026 at 16:42 JST The TEPCO logo is seen in this illustration taken November 6, 2026. Japan’s Berkshire Hathaway-backed trading houses Itochu and Mitsubishi are among firms showing interest in joining consortiums vying for a capital partnership with Tokyo Electric Power, three people familiar with the matter said.
- Mon 14 Dec | Business Today | Elon Musk chased Warren Buffett's investment for years. Here's why he missed out
  https://www.businesstoday.in/technology/news/story/elon-musk-chased-warren-buffetts-investment-for-years-heres-why-he-missed-out-573056-2026-12-14
  > Elon Musk has admired Warren Buffett for years and also wanted the legendary investor to invest in Tesla. The tech billionaire has publicly expressed his desire to have Buffett invest in his electric vehicle company on several occasions, even calling it an “obvious move.” However, Buffett never accepted his offer.
- Mon 14 Dec | 24/7 Wall St. | Warren Buffett Bought Mastercard 15 Years Ago and Sold All Of It This Year – $5,000 Invested Then is Now Worth This
  https://247wallst.com/investing/2026/12/13/warren-buffett-bought-mastercard-15-years-ago-and-sold-all-of-it-this-year-5000-invested-then-is-now-worth-this-2/
  > Warren Buffett Bought Mastercard 15 Years Ago and Sold All Of It This Year – $5,000 Invested Then is Now Worth This This post may contain links from our sponsors and affiliates, and Flywheel Publishing may receive compensation for actions taken through them.
## WMT  (8 leads)
- Mon 14 Dec | Investing.com Australia | Form 4 Walmart Inc: Latriece Watkins (Executive Vice President) For: 8 September
  https://au.investing.com/news/stock-market-news/form-4-walmart-inc-latriece-watkins-executive-vice-president-for-8-september-93CH-4831733
  (page: did not load (403))
- Mon 14 Dec | Simply Wall St | Walmart (WMT) Lands A Doritos Exclusive, Is It Still 20% Below Fair Value?
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-wmt/walmart/news/walmart-wmt-lands-a-doritos-exclusive-is-it-still-20-below-f
  > PepsiCo’s new Doritos Protein Spicy Sweet Chili flavor will launch first through Walmart (WMT), with pre orders on Walmart.com from early December ahead of an early 2027 store rollout.
- Sun 13 Dec | AOL.com | Lowe's and Walmart just fixed one of the worst parts of appliance shopping for consumers
  https://www.aol.com/articles/lowes-walmart-just-fixed-one-141700000.html
  > When I noticed that the bottom of my oven had small holes, I panicked and planned to buy a new one first thing tomorrow, though with a heavy heart due to my tight budget, and the stress that appliance picking brings.
## V  (8 leads)
- Mon 14 Dec | NTD News | Over 400,000 Visas Revoked During Trump’s Second Term, State Department Says
  https://www.ntd.com/over-400000-visas-revoked-during-trumps-second-term-state-department-says_1191019.html
  > More than 400,000 visas have been revoked by the U.S. Department of State during the second Trump administration so far, a department spokesperson said.
- Mon 14 Dec | Simply Wall St | Missed Out On Visa's Run? Here's What Holders Saw
  https://simplywall.st/stocks/us/diversified-financials/nyse-v/visa/news/missed-out-on-visas-run-heres-what-holders-saw
  > Visa spent 2026 signing concrete deals that pushed digital payments further into stablecoins, AI agents and cross-border flows, while quarterly filings showed higher revenue and net income by year end. Holding Visa from the start of the year would have returned 24.9%, including dividends.
- Sun 13 Dec | Yahoo Finance | Visa Raised Its Dividend 16% After Buying Back $20.5 Billion of Stock
  https://finance.yahoo.com/markets/stocks/articles/visa-raised-dividend-16-buying-210501144.html
  > Not many stocks have rewarded patient owners like Visa (NYSE:V). Including reinvested dividends, shares of the payments giant delivered a total return of 492% over the past 10 years (as of Dec. Visa doesn't lend money or take on credit risk. CEO Invests $2.6 Billion In One Stock. Fiscal 2026 (ended Sept.
## ORCL  (8 leads)
- Mon 14 Dec | TradingKey | Oracle Earnings Preview: Revenue Seen Surging Over 30%, Yet Stock Remains Under Pressure
  https://www.tradingkey.com/analysis/stocks/us-stocks/262347581-stock-orcal-orcl-ai-oci-gpu-tradingkey
  > Oracle Earnings Preview: Revenue Seen Surging Over 30%, Yet Stock Remains Under Pressure Oracle is projected to report a 32.8% year-over-year revenue increase to $21.32 billion for Q2 FY2027 on Monday, December 14, 2026, Eastern Time, driven by over 122% growth in OCI cloud infrastructure.
- Mon 14 Dec | Trefis | Should You Hold Oracle Stock Through Its Report?
  https://www.trefis.com/stock/orcl/articles/634527/should-you-hold-oracle-stock-through-its-report/2026-12-14
  > Should You Hold Oracle Stock Through Its Report? Oracle reports its results on Monday, Dec 14, after the market closes, and if they disappoint, its own history gives a rough idea of the first hit. Its worst report-night fall since 2006 was 13.5%.
- Mon 14 Dec | TradingKey | Oracle Earnings Tonight: Can ORCL Clear $102.29 on a 15% Implied Move?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262347560-oracle-earnings-tonight-orcl-102-29-trendline-15-percent-implied-move-december-14-2026-tradingkey
  > Oracle Earnings Tonight: Can ORCL Clear $102.29 on a 15% Implied Move? Oracle reports fiscal second-quarter results on Monday, December 14, with options pricing an implied post-earnings move of about 15%. Analysts expect adjusted EPS of $1.89 on $21.33 billion in revenue, though headline earnings will decline year-over-year due to a prior one-time gain.
## COST  (8 leads)
- Mon 14 Dec | Investing.com Canada | Jefferies downgrades Costco stock rating to Hold on valuation By Investing.com
  https://ca.investing.com/news/stock-market-news/jefferies-downgrades-costco-stock-rating-to-hold-on-valuation-93CH-5011487
  (page: did not load (403))
- Mon 14 Dec | Stocktwits | Costco’s Membership Engine Is Firing, But This Analyst Sees Limited Room For Margin Expansion
  https://stocktwits.com/news-articles/markets/equity/costco-cost-stock-worst-week-since-may-goldman-morningstar-valuation/cN5v0HOR9CB
  > (COST) stock suffered its worst weekly performance since May, despite strong first-quarter (Q1) results driven by rising membership engagement and digital sales growth. Analysts praised the retailer's performance but warned that its premium valuation leaves limited room for upside, and margin expectations raise concerns about future returns. Costco Wholesale stock edged up 0.2% overnight.
- Mon 14 Dec | Yahoo Finance | Costco Stock Faces Reality Check After Worst Week Since May – Here’s What Analysts See Ahead
  https://finance.yahoo.com/markets/stocks/articles/costco-stock-faces-reality-check-033731136.html
  (same wording as the Stocktwits story above: one source, not two)
## NFLX  (8 leads)
- Mon 14 Dec | Investing.com Canada | Form 4 Netflix Inc: Richard N. Barton (Director) For: 8 September
  https://ca.investing.com/news/stock-market-news/form-4-netflix-inc-richard-n-barton-director-for-8-september-93CH-5011582
  (page: did not load (403))
- Mon 14 Dec | Investing.com UK | Netflix director Richard Barton sells $55,871 in stock By Investing.com
  https://uk.investing.com/news/stock-market-news/netflix-director-richard-barton-sells-55871-in-stock-93CH-5034585
  (page: did not load (403))
- Mon 14 Dec | ad-hoc-news.de | Netflix stock rises 2.17% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/netflix-stock-rises-2-17-prozent-before-xetra/70670154
  > Netflix runs a global streaming entertainment platform spanning films, series, games and live programming. On Xetra, the stock closed at EUR 56.63 on Friday, December 11, 2026. - Netflix operates a global streaming entertainment platform spanning films, series, games and live programming.
- Mon 14 Dec | Kalkine Media | S&P 500 Stock in Focus: Netflix (NASDAQ:NFLX) Details TV-Led Plans for Film and Sports
  https://kalkinemedia.com/us/stocks/communication/sp-500-stock-in-focus-netflix-nasdaqnflx-details-tv-led-plans-for-film-and-sports
  > - That emphasis matters because series drive the habitual viewing that keeps subscribers paying month after month. - He cited the series "From" and a licensing agreement with Disney for earlier seasons of "Percy Jackson and the Olympians" as examples.
- Sun 13 Dec | TheStreet | Netflix subscribers are getting a huge sports surprise
  https://www.thestreet.com/investing/stocks/netflix-streaming-2030-2034-mens-world-cup-subscribers-surprise
- Sun 13 Dec | Howl.Link | Is Netflix Stock Too Cheap? Maybe. One Play Is Attractive: Shorting NFLX Puts - TalkMarkets
  https://t.co/hzj8uHAzsS
- Sun 13 Dec | Phemex | Is Netflix Stock Going Up? NFLX Rose as the Nasdaq-100 Fell
  https://phemex.com/blogs/is-netflix-stock-going-up
- Sun 13 Dec | Simply Wall St | Is Netflix (NFLX) A Bargain After Its $3.5B World Cup Bet?
  https://simplywall.st/stocks/us/media/nasdaq-nflx/netflix/news/is-netflix-nflx-a-bargain-after-its-35b-world-cup-bet
## INTC  (8 leads)
- Mon 14 Dec | Trefis | What Could Go Wrong With Intel Stock?
  https://www.trefis.com/stock/intc/articles/634515/what-could-go-wrong-with-intel-stock-2/2026-12-14
  > What Could Go Wrong With Intel Stock? The number an Intel holder should watch most closely is the drop of more than 20% that Intel expects in sales from its PC chip group between the September and December quarters. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Mon 14 Dec | Yahoo Finance | What Is Intel (INTC) Telling Investors About Alleged Government Pressure?
  https://finance.yahoo.com/markets/stocks/articles/intel-intc-telling-investors-alleged-042245318.html
  > - Intel (NasdaqGS: INTC) is facing shareholder lawsuits after reports that its board and CEO were pressured by the Trump administration to accept a funding deal involving a government equity stake. - Plaintiffs allege the US government conditioned financial support for Intel on the firm agreeing to issue a direct ownership interest to the state.
- Mon 14 Dec | Pluang | Apple outpaced Intel in revenue in all eight co...
  https://pluang.com/en/news-feed/tren-pendapatan-apple-dan-intel
  (page: did not load (403))
- Mon 14 Dec | FinanceFeeds | Intel Stock $54.65: 62% Below High Before Micron Week
  https://financefeeds.com/intel-intc-stock-55-sunday-62-percent-below-52-week-high-bull-60-bear-51/
  > - Latest close: $54.65 on Friday 11 December, up $1.37 or 2.57 percent; range $52.90-$55.22 on about 80.2 million shares (StockAnalysis). - The week: down 6.60 percent from the 4 December close of $58.51, with Thursday’s 7.42 percent drop the largest daily loss (StockAnalysis daily data). [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sun 13 Dec | TheStreet | Jim Cramer sends a strong signal to Intel stock investors
  https://www.thestreet.com/investing/stocks/jim-cramer-sends-a-strong-signal-to-intel-stock-investors
- Sun 13 Dec | Simply Wall St | Intel (INTC) Shares Moved, What Is Catching Investors’ Attention?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-intc/intel/news/intel-intc-shares-moved-what-is-catching-investors-attention
- Sun 13 Dec | Wccftech | Intel Arrow Lake CPU Sales Surge By 579% In November, According To Amazon US Data, Marking One Of The Biggest Jumps In Intel Processor Sales
  https://wccftech.com/intel-arrow-lake-cpu-sales-surge-by-579-in-november-according-to-amazon-us-data/
- Sun 13 Dec | TradingKey | Intel Stock Forecast: INTC Breaks $116 as AI CPU Demand Revives the Turnaround
  https://www.tradingkey.com/analysis/stocks/us-stocks/262180050-intel-stock-forecast-ai-cpu-116-breakout-tradingkey
## LLY  (8 leads)
- Mon 14 Dec | Livemint | Can AstraZeneca challenge Eli Lilly, Novo Nordisk with $10 bn acquisition of obesity drugmaker Rhythm Pharmaceuticals?
  https://www.livemint.com/companies/news/can-astrazeneca-challenge-eli-lilly-novo-nordisk-with-10-billion-acquisition-of-obesity-drugmaker-rhythm-pharmaceutica-11797223819911.html
  > British drugmaker AstraZeneca is close to acquiring Rhythm Pharmaceuticals, the Massachusetts-based pharmaceutical company that specialises in precision therapies for rare neuroendocrine diseases causing severe obesity and insatiable hunger. According to the Financial Times, the deal could be worth more than $10.5 billion, and the two companies are hashing out the terms of the deal.
- Mon 14 Dec | Kalkine Media | S&P 500 Stock in Focus: Eli Lilly (NYSE:LLY) Extends Foundayo Pill Into Diabetes Care
  https://kalkinemedia.com/us/stocks/healthcare/sp-500-stock-in-focus-eli-lilly-nyselly-extends-foundayo-pill-into-diabetes-care
  > - The FDA decision rests on the ACHIEVE program. - The most commercially relevant study compared Foundayo with oral semaglutide, the Novo Nordisk pill sold as Rybelsus, in patients already taking metformin.
- Mon 14 Dec | Foreign Policy Journal | Novo Nordisk's Price War With Eli Lilly (NYSE: LLY) Exposes A Structural Weakness That Should Worry Investors In Both GLP-1 Giants
  https://www.foreignpolicyjournal.com/2026/12/13/novo-nordisks-price-war-with-eli-lilly-nyse-lly-exposes-a-structural-weakness-that-should-worry-investors-in-both-glp-1-giants/
  > Novo Nordisk (NYSE: NVO) has already abandoned its premium pricing strategy, pivoting to a volume-driven model that is squeezing revenues across the entire GLP-1 weight-loss drug market.
Read 89 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ALCN, EMFD.
