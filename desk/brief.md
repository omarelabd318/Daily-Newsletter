# Desk brief, Sunday, December 13, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 25s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-11 (23.25); Treasury yields to 2026-12-11 (10-year 4.88%).
- **valuation**: ok in 21s (GitHub Actions). LLY: $1.29tn, P/E (last 12 months) 43.0, Forecast P/E (fiscal 2026) 38.5 (the four quarters to Sep 2026)
- **movers**: ok in 9s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-24 NVDA results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 46.6
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 54 stocks, k 16.7%, median P/E 10.1; cheapest AMOC +108%, MASR +99%, ORWE +83%; dearest BTFH -63%, ARAB -64%, LCSW -64%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 187s (GitHub Actions). 
- **leads**: ok in 64s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 6 failed, 23 needed a retry (stock_news.py).

## Since the last desk (2026-12-12, closes as of 2026-12-11)
- EGX sessions to cover: none.
- News leads reach back 3 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,725.20 (-0.44%); EGX70 EWI 17,062.70 (+0.27%); USD/EGP 54.33 (+0.16%); Gold 21K 5,910.00 (-0.51%); Brent 84.77 (-6.00%); S&P 500 7,066.17 (+0.28%); Nasdaq 23,587.96 (+1.09%); Bitcoin 48,525.00 (+1.73%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): AVGO +8.8%, META +5.9%, XOM -5.3%, NFLX +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - HRHO: No clear trend: 4.9% above its 50-day average and 0.3% below the 200-day; RSI 55, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - JUFO: In a downtrend: below its 50-day average, which is below the 200-day; RSI 42, neither stretched nor washed out; the 50-day average crossed below the 200-day 5 sessions ago; momentum turned up today (MACD crossed its signal line).
    - AVGO: No clear trend: 4.8% above its 50-day average and 4.5% below the 200-day; RSI 57, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - JPM: Turning down: below both its 50-day average (8.2% under) and its 200-day (7.0% under), though the 50-day is still above the 200-day; RSI 30, neither stretched nor washed out.
    - V: In an uptrend: above its 50-day average, which is above the 200-day; RSI 55, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - XOM: Turning down: below both its 50-day average (9.6% under) and its 200-day (3.2% under), though the 50-day is still above the 200-day; RSI 30, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- None: every one has a reason or is under 5%.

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
- Fri 11 Dec | TradingView | Working capital per share of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/working-capital-per-share/
- Fri 11 Dec | TradingView | Debt to equity ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/debt-to-equity/
- Fri 11 Dec | TradingView | Enterprise value to EBITDA ratio of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-statistics-and-ratios/enterprise-value-ebitda/
- Fri 11 Dec | TradingView | Free cash flow of Golden Textiles & Clothes Wool Rights 2026 - 06.01.27 For shares – EGX:GTWLR1
  https://www.tradingview.com/symbols/EGX-GTWLR1/financials-cash-flow/free-cash-flow/
## UNIP -2.5%  Universal Co. for Paper & Packaging Materials-Unipack
- no headlines found

# US 2026-12-11
## UAL +10.8%  United Airlines Holdings
- Sat 12 Dec | Business Insider | United Airlines Holdings, Inc. Common Stock (UAL) Stock Price and Data
  https://www.businessinsider.com/markets/stocks/ual-stock
- Sat 12 Dec | Yahoo Finance | United Airlines (UAL) Shares Are Flying High. Here’s Why
  https://finance.yahoo.com/markets/stocks/articles/united-airlines-ual-shares-flying-021415195.html
- Fri 11 Dec | GuruFocus | United Airlines Holdings Inc (UAL) Shares Surge 10.8% -- What GF Score of 84 Tells Investors
  https://www.gurufocus.com/news/9253492/united-airlines-holdings-inc-ual-shares-surge-108-what-gf-score-of-84-tells-investors
- Fri 11 Dec | GuruFocus | United Airlines Holdings (UAL) Stock Valuation: Is the Airline Priced Right After a 10.81% Surge?
  https://www.gurufocus.com/news/9253364/united-airlines-holdings-ual-stock-valuation-is-the-airline-priced-right-after-a-1081-surge
## SHOP +10.3%  Shopify
- Sat 12 Dec | TIKR.com | Shopify Is Up 14% in a Week. Is Meta’s Muse Really That Good?
  https://www.tikr.com/blog/shopify-is-up-14-in-a-week-is-metas-muse-really-that-good?ref=tikrblog
- Sat 12 Dec | Yahoo Finance | Shopify (SHOP) Jumps 10%, Is The Upside Already Priced In?
  https://finance.yahoo.com/markets/stocks/articles/shopify-shop-jumps-10-upside-160742568.html
- Sat 12 Dec | Yahoo Finance | Holiday Sales Surge Could Change The Case For Shopify Stock
  https://finance.yahoo.com/markets/stocks/articles/holiday-sales-surge-could-change-151050345.html
- Sat 12 Dec | 24/7 Wall St. | Cathie Wood Sold Shopify and Bought This Beaten-Down Nuclear Stock
  https://247wallst.com/investing/2026/12/12/cathie-wood-sold-shopify-and-bought-this-beaten-down-nuclear-stock/
## LSCC +9.0%  Lattice Semiconductor
- Sun 13 Dec | Simply Wall St | Lattice Semiconductor (LSCC) Could Be 6% Undervalued Following Deutsche Bank Call
  https://simplywall.st/stocks/us/semiconductors/nasdaq-lscc/lattice-semiconductor/news/lattice-semiconductor-lscc-could-be-6-undervalued-following
- Sat 12 Dec | Yahoo Finance | Lattice Semiconductor (LSCC) Stock May Be 23% Overvalued As Cybersecurity Demand Builds
  https://finance.yahoo.com/markets/stocks/articles/lattice-semiconductor-lscc-stock-may-231334400.html
- Sat 12 Dec | Yahoo Finance | 6% Undervalued? Lattice Semiconductor (LSCC) After Post Quantum Cryptography Buzz
  https://finance.yahoo.com/markets/stocks/articles/6-undervalued-lattice-semiconductor-lscc-221205782.html
- Sat 12 Dec | Investing.com UK | Lattice Semiconductor SVP Erhaan Shaikh sells $214,127 in stock By Investing.com
  https://uk.investing.com/news/stock-market-news/lattice-semiconductor-svp-erhaan-shaikh-sells-214127-in-stock-93CH-5033824
## RIVN +8.8%  Rivian Automotive
- Sat 12 Dec | Simply Wall St | Rivian Stock Gets A Fresh Look After Self Driving And Uber Van Reveal
  https://simplywall.st/stocks/us/automobiles/nasdaq-rivn/rivian-automotive/news/rivian-stock-gets-a-fresh-look-after-self-driving-and-uber-v
- Sat 12 Dec | The Globe and Mail | Analysts Offer Insights on Consumer Cyclical Companies: Birkenstock Holding plc (BIRK) and Rivian Automotive (RIVN)
  https://www.theglobeandmail.com/investing/markets/stocks/RIVN-Q/pressreleases/9254556/analysts-offer-insights-on-consumer-cyclical-companies-birkenstock-holding-plc-birk-and-rivian-automotive-rivn/
- Sat 12 Dec | Yahoo Finance | Rivian Automotive (RIVN) Gets Double Win From Analysts, Investors
  https://finance.yahoo.com/markets/stocks/articles/rivian-automotive-rivn-gets-double-023248169.html
- Sat 12 Dec | Yahoo Finance | What Rivian Automotive Doubters Saw Before The Drop
  https://finance.yahoo.com/markets/stocks/articles/rivian-automotive-doubters-saw-drop-001338206.html
## AVGO +8.7%  Broadcom
- Sun 13 Dec | TIKR.com | “For Every Nvidia, You Have a Broadcom,” per Stephanie Link. Broadcom Holders Get the Steadier Half of AI
  https://www.tikr.com/blog/for-every-nvidia-you-have-a-broadcom-per-stephanie-link-broadcom-holders-get-the-steadier-half-of-ai
- Sun 13 Dec | Yahoo Finance | Broadcom CEO Expects AI Customers to Outgrow Its Financial 'Crutches'
  https://finance.yahoo.com/technology/ai/articles/broadcom-ceo-expects-ai-customers-023005871.html
- Sat 12 Dec | TIKR.com | Broadcom Is “a Net Beneficiary” of Any Nvidia Trouble, per an Analyst. Nvidia’s Mess Is Broadcom’s Opening
  https://www.tikr.com/blog/broadcom-net-beneficiary-nvidia-trouble-stonex
- Sat 12 Dec | Yahoo Finance | Broadcom CEO Hock Tan Is Only Counting on 60% of AI Data Centers Coming Online in 2028: Here's Why AI Demand Will Get a 'Haircut'
  https://finance.yahoo.com/technology/ai/articles/broadcom-ceo-hock-tan-only-193006065.html
## GME -17.6%  GameStop
- Sat 12 Dec | Simply Wall St | Should GameStop (GME) Stock Worry About 600 Million New Shares?
  https://simplywall.st/stocks/us/retail/nyse-gme/gamestop/news/should-gamestop-gme-stock-worry-about-600-million-new-shares
- Sat 12 Dec | YouTube | GameStop Stock - Next Chapter
  https://youtu.be/8g7u-O9xG0k?is=wGfxUeQZunPsWsjZ
- Sat 12 Dec | Cryptonews.net | GameStop says it’s not an investment company despite threshold
  https://cryptonews.net/en/news/finance/33889531/
- Sat 12 Dec | Benzinga | GameStop, Micron, Tesla and More: 5 Stocks Investors Couldn't Stop Buzzing About This Week
  https://www.benzinga.com/markets/equities/26/12/64102569/gamestop-micron-tesla-and-more-5-stocks-investors-couldnt-stop-buzzing-about-this-week
## DELL -8.8%  Dell Technologies
- Sat 12 Dec | 24/7 Wall St. | Michael Dell Bought Out His Own Shareholders in 2013. Carl Icahn Warned They Were Being 'Forced to Sell' Too Cheap. His Dell Shares Are Worth About $80 Billion Today
  https://247wallst.com/investing/2026/12/12/michael-dell-bought-out-his-own-shareholders-in-2013-carl-icahn-warned-they-were-being-forced-to-sell-too-cheap-his-dell-shares-are-worth-about-80-billion-today/
- Sat 12 Dec | TradingKey | Dell Stock Forecast: $95B AI Backlog Meets Rising Channel Support at $559
  https://www.tradingkey.com/analysis/stocks/us-stocks/262178315-dell-stock-forecast-ai-backlog-559-support-tradingkey
- Sat 12 Dec | MLQ.ai | Dell falls 8.85% as Nvidia says it will keep ownership of AI systems
  https://mlq.ai/news/dell-falls-885-as-nvidia-says-it-will-keep-ownership-of-ai-systems/
- Sat 12 Dec | Beinsure | Dell stock falls 9% as Nvidia shifts to AI server leasing
  https://beinsure.com/news/dell-stock-falls-9-as-nvidia-shifts-to-ai-server-leasing/
## PFG -8.6%  Principal Financial Group
- Sun 13 Dec | Investing.com Australia | Form 4 Principal Financial Group Inc: Scott Mills (Director) For: 4 December
  https://au.investing.com/news/stock-market-news/form-4-principal-financial-group-inc-scott-mills-director-for-4-december-93CH-4831194
- Sat 12 Dec | MarketWatch | Is the money in my 401(k) safe? What to know as Principal Financial locks people out of their retirement accounts.
  https://www.marketwatch.com/story/is-the-money-in-my-401-k-safe-what-to-know-as-principal-financial-locks-people-out-of-their-retirement-accounts-2af5770d
- Sat 12 Dec | Seeking Alpha | Large banks, Principal Financial, IREN, Brighthouse lead losers: week's financials wrap (XLF:NYSEARCA)
  https://seekingalpha.com/news/4681826-large-banks-principal-financial-iren-brighthouse-lead-losers-weeks-financials-wrap
- Sat 12 Dec | TradingView | ServiceNow, Salesforce, Occidental and Principal Financial Flagged as Oversold After Market Pullback
  https://www.tradingview.com/news/binance_news:2e09b43bf094b:0-servicenow-salesforce-occidental-and-principal-financial-flagged-as-oversold-after-market-pullback/
## PR -8.3%  Permian Resources
- Sat 12 Dec | Simply Wall St | Permian Resources (PR) In Focus On 2026 Growth Story With Valuation In The Spotlight
  https://simplywall.st/stocks/us/energy/nyse-pr/permian-resources/news/permian-resources-pr-in-focus-on-2026-growth-story-with-valu
- Sat 12 Dec | MarketBeat | Permian Resources (NYSE:PR) Raised to "Buy" at Wall Street Zen
  https://www.marketbeat.com/instant-alerts/analyst-permian-resources-nyse-pr-raised-to-buy-at-wall-street-zen-2026-12-12/
- Sat 12 Dec | GuruFocus | Permian Resources Corp (PR) Shares Fall 8.3% -- What GF Score of 81 Tells Investors
  https://www.gurufocus.com/news/9253566/permian-resources-corp-pr-shares-fall-83-what-gf-score-of-81-tells-investors
- Fri 11 Dec | GuruFocus | Permian Resources (PR) Valuation: Is the Stock Modestly Overvalued?
  https://www.gurufocus.com/news/9253421/permian-resources-pr-valuation-is-the-stock-modestly-overvalued
## APA -8.3%  APA
- Sun 13 Dec | Yahoo Finance | APA (APA) Stock May Be A Bargain On Cash Flow
  https://finance.yahoo.com/markets/stocks/articles/apa-apa-stock-may-bargain-070827249.html
- Sat 12 Dec | GuruFocus | APA (APA)'s True Worth: Is the Oil & Gas Stock Significantly Overpriced?
  https://www.gurufocus.com/news/9253370/apa-apas-true-worth-is-the-oil--gas-stock-significantly-overpriced
- Sat 12 Dec | GuruFocus | APA Shares Drop 8% in Energy Selloff; Dividend and Guru Ownership in Focus
  https://www.gurufocus.com/news/9253704/apa-shares-drop-8-in-energy-selloff-dividend-and-guru-ownership-in-focus
- Sat 12 Dec | GuruFocus | A Look at APA Corp (APA) After 8.3% Decline -- GF Value $29.66 vs Price $39.98
  https://www.gurufocus.com/news/9253601/a-look-at-apa-corp-apa-after-83-decline-gf-value-2966-vs-price-3998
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
- Changed since the last run: nothing by 10 points or more.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.2, +108%), MASR (P/E 4.4, +99%), ORWE (P/E 4.9, +83%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, QNBE, MHOT, MTIE, ZMID, AMIA, BINV, ARAB.

## Due today
- Light run (no session since Saturday's desk): carry both sections over, update only news, the week ahead and views due; no movers' reasons; side sessions only if there is work for them.
- Sunday: write the desk's note for two more stocks (11 still without one; next: META, TSLA), and read the whole fair-value table for figures that cannot be right.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-13. Open each story before using it.
## COMI  (8 leads)
- Sat 12 Dec | شبكة تواصل الإخبارية | شهادات CIB في ديسمبر 2026.. عائد يصل إلى 40% مقدمًا و20.50% سنويًا
  https://twaslnews1.twaslnews.com/9413691/
  (page: did not load (403))
- Sat 12 Dec | شبكة تواصل الإخبارية | CIB يرفع العائد على شهادات الادخار إلى 20.50%.. ويطرح شهادة جديدة بعائد مقدم 40%
  https://twaslnews1.twaslnews.com/9411494/
  (page: did not load (403))
- Sat 12 Dec | مباشر بنوك مصر | "التجاري الدولي" يتصدر قائمة أسهم "الشورت سيلينج" بالبورصة المصرية في 17 ديسمبر
  https://egyptbanks.info/13489/article/-التجاري-الدولي-يتصدر-قائمة-أسهم-الشورت-سيلينج-بالبورصة-المصرية-في-17-ديسمبر
  > مسؤول لـ"مباشر بنوك مصر": نعول على سيولة السهم وثقله في المؤشر الرئيسي لدعم التعاملات الأولى يتصدر سهم البنك التجاري الدولي – مصر "CIB" قائمة الأسهم المتاحة للاقتراض بغرض البيع عند إطلاق آلية "الشورت سيلينج" في البورصة المصرية يوم الخميس 17 ديسمبر الجاري، بحسب مصدر مسؤول تحدث لـ"مباشر بنوك مصر".
## TMGH  (8 leads)
- Sun 13 Dec | جريدة المال | من الأندية والمراكز التجارية والسياحة إلى الأسواق الإقليمية.. عمر طلعت مصطفى يكشف إستراتيجية تطوير الأعمال وخطط التوسع بمجموعة «TMG
  https://almalnews.com/2153425/من-الأندية-والمراكز-التجارية-والسياحة-إلى-الأسواق/
  > في حلقة جديدة من CEO Level Podcast، استضاف حازم شريف، رئيس تحرير جريدة «المال»، عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بمجموعة طلعت مصطفى القابضة «TMG»، ورئيس الاتحاد المصري للجولف، للحديث عن تجربته المهنية داخل المجموعة، ومسار تطوره من العمل في عدد من قطاعاتها إلى توليه مسؤوليات أوسع في تطوير الأعمال والمبيعات، والمشاركة في ...
- Sun 13 Dec | annahar.com | مشروع طلعت مصطفى على النيل: استثمار سياحي متكامل في القاهرة
  https://www.annahar.com/economy/373699/مليار-دولار-على-ضفاف-النيل-القاهرة-تراهن-على-السياحة-الفاخرة
  > مليار دولار على ضفاف النيل... القاهرة تراهن على السياحة الفاخرة تخطّط مجموعة "طلعت مصطفى" لتطوير أرض المقرّ السابق للحزب الوطني قرب ميدان التحرير باستثمارات مستهدفة تتجاوز مليار دولار. في المقابل، تراهن مجموعة "طلعت مصطفى" على أن يمدّد بعض هؤلاء الزوار إقامتهم ليقضوا ليلة إضافية على النيل في قلب القاهرة.
- Sat 12 Dec | اكسبراس أف أم | حصلت شركة TMR (التابعة لمجموعة طلعت مصطفى المصرية) على حقوق الامتياز التجاري الحصري (Franchise) ل MarryBrown لتشغيل وتطوير العلامة في مصر فقط، مع خطة لافتتاح أكثر من 100 مطعم خلال 10 سنوات
  https://radioexpressfm.com/ar/podcast/حصلت-شركة-tmr-التابعة-لمجموعة-طلعت-مصطفى/
  > حصلت شركة TMR (التابعة لمجموعة طلعت مصطفى المصرية) على حقوق الامتياز التجاري الحصري (Franchise) ل MarryBrown لتشغيل وتطوير العلامة في مصر فقط، مع خطة لافتتاح أكثر من 100 مطعم خلال 10 سنوات
## ETEL  (8 leads)
- Sun 13 Dec | أقرأ 24 | تامر المهدي: مين رئيس المصرية للاتصالات التنفيذي؟ مسيرته من جيزي إلى WE
  https://iqraa24.com/109330/tamer-el-mahdi-telecom-egypt-ceo-profile/
  > المهندس تامر المهدي هو العضو المنتدب والرئيس التنفيذي للشركة المصرية للاتصالات، وتولى المنصب في 30 سبتمبر 2025 خلفًا للمهندس محمد نصر الدين، بعدما كان عضوًا بمجلس إدارة الشركة منذ مارس 2025 ممثلًا عن الحكومة المصرية. دوره الحالي في المصرية للاتصالات مسيرته قبل المصرية للاتصالات
- Sat 12 Dec | شبكة تواصل الإخبارية | 59% من أرباح «المصرية للاتصالات» من «فودافون» و53.5% من القروض تستحق خلال عام
  https://twaslnews1.twaslnews.com/9410096/
  (page: did not load (403))
- Sat 12 Dec | شبكة تواصل الإخبارية | «المصرية للاتصالات» تعين كريم عيد ومحمد سامي نائبين للرئيس التنفيذي
  https://twaslnews1.twaslnews.com/9255069/
  (page: did not load (403))
- Fri 11 Dec | elnabaa elwatany newspaper | عبد الواحد السيد: مسار تعرض لظلم تحكيمي أمام المصرية للاتصالات
  https://www.elnabaa.net/1208106
  > عبد الواحد السيد: مسار تعرض لظلم تحكيمي أمام المصرية للاتصالات أكد عبد الواحد السيد، مدير الكرة بنادي مسار، تعرض فريقه لظلم تحكيمي خلال مباراة اليوم أمام المصرية للاتصالات، مشيرًا إلى أن هذه ليست المرة الأولى، وسبق أن تكرر الأمر في مباراة كهرباء الإسماعيلية.
- Fri 11 Dec | بطولات | عبد الواحد السيد: مسار تعرض لظلم تحكيمي أمام المصرية للاتصالات.. ونرفض محاولات عرقلتنا
  https://www.btolat.com/news/417739
- Fri 11 Dec | FilGoal | عبد الواحد السيد لـ في الجول: فريقي تعرض للظلم التحكيمي ضد المصرية للاتصالات
  https://www.filgoal.com/articles/543922/عبد-الواحد-السيد-لـ-في-الجول-فريقي-تعرض-للظلم-التحكيمي-ضد-المصرية-للاتصالات
- Fri 11 Dec | اليوم السابع | كيف انتقل كريم كامل من فودافون وأورنج إلى قيادة قطاع الأفراد بالمصرية للاتصالات؟
  https://www.youm7.com/story/2026/12/11/كيف-انتقل-كريم-كامل-من-فودافون-وأورنج-إلى-قيادة-قطاع/7651490
- Fri 11 Dec | Data Center Dynamics | Telecom Egypt launches new domestic subsea cable and cable landing station
  https://www.datacenterdynamics.com/en/news/telecom-egypt-launches-new-domestic-subsea-cable-and-cable-landing-station/
## PHDC  (3 leads)
- Fri 11 Dec | كورة بلس | نشوى شرابي تتولى القيادة الفنية لـ بالم هيلز خلفًا للإسباني خوان فرنانديز
  https://koraplus.com/article/140679/نشوى-شرابي-تتولى-القيادة-الفنية-لـ-بالم-هيلز-خلفًا-للإسباني
  > نشوى شرابي تتولى القيادة الفنية لـ بالم هيلز خلفًا للإسباني خوان فرنانديز
- Thu 10 Dec | جريدة المال | بالم هيلز للتمور: 2500 طن إنتاج مستهدف في 2026.. وخطة لزيادته إلى 10 آلاف بحلول 2030
  https://almalnews.com/2153129/بالم-هيلز-للتمور-2500-طن-إنتاج-مستهدف/
  > تدرس شركة «بالم هيلز للتمور» دخول السوق البرازيلية، خلال الفترة المقبلة، مستفيدة من إعفاء التمور من الرسوم الجمركية هناك، بالتزامن مع تنفيذ خطة استثمارية لزيادة إنتاجها السنوي إلى 10 آلاف طن بحلول عام 2030، مقابل نحو 2500 طن مستهدفة خلال 2026.
- Thu 10 Dec | مباشر | بالم هيلز - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/PHDC
  (page: only 49 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SWDY  (7 leads)
- Fri 11 Dec | آراب فاينانس | إليكترا انفستمنت تعرض الاستحواذ على 24.5% من السويدي إليكتريك
  https://www.arabfinance.com/ar/news/14878
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | جريدة باور نيوز الاخبارية | بحضور السفير التركي.. أحمد السويدي استضاف وفدًا صناعيًا تركيًا لبحث فرص إقامة مصانع في مصر
  https://powernews.cc/?p=296217
  > «السويدي للتنمية الصناعية» استعرضت فرص الاستثمار في الأراضي الصناعية المرفَّقة ودور أكاديمية السويدي الفنية في تأهيل الكوادر الصناعية استقبل المهندس أحمد السويدي، الرئيس التنفيذي والعضو المنتدب لشركة السويدي إليكتريك، بمقر الشركة وفدًا من مصدري الصناعات الكهربائية والإلكترونية في تركيا ، ضمن فعاليات ملتقى الاستثمار الصناعي المصري–التركيا الذي نظمته شركة السويدي.
- Thu 10 Dec | جريدة المال | السويدي تستقبل وفدًا تركيًا من 30 شركة لبحث إقامة مصانع جديدة بمصر
  https://almalnews.com/2153000/السويدي-تستقبل-وفدًا-تركيًا-من-30-شركة/
  > استضاف المهندس أحمد السويدي، الرئيس التنفيذي والعضو المنتدب لشركة السويدي إليكتريك، وفدًا يضم 30 ممثلًا عن شركات صناعية تركية، لبحث فرص إقامة مصانع جديدة في مصر، واستكشاف مجالات التعاون الصناعي وتوطين عدد من الصناعات، وذلك بحضور صالح موطلو شن، سفير تركيا لدى مصر، والمهندس محمد القماح، رئيس مجلس الإدارة والعضو المنتدب لشركة السويدي للتنمية الصناعية.
## ORAS  (8 leads)
- Fri 11 Dec | آراب فاينانس | إي اف چي هيرميس مستشارا ماليا لأوراسكوم كونستراكشون في صفقة الاندماج مع OCI
  https://www.arabfinance.com/ar/news/newdetails/إي-اف-چي-هيرميس-مستشارا-ماليا-لأوراسكوم-كونستراكشون-في-صفقة-الاندماج-مع-OCI
  (page: only 16 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | Smartkarma | Orascom Construction (ADX: ORAS). We set our Investibility Scoring at 6.6/10. Selective Accumulation
  https://www.smartkarma.com/insights/orascom-construction-adx-oras-we-set-our-investibility-scoring-at-6-6-10-selective-accumulation
  (page: did not load (403))
- Thu 10 Dec | ايكونومي بلس | خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. خاص: التضخم في مصر.. استقرار أم ارتفاع؟
  https://economyplusme.com/ar/news/34725
  > خاص - «أوراسكوم كونستراكشون» تتفاوض على تعويضات خليجية.. طرح 10 شركات بالبورصة في 2027.. مصر تخطط لطرح 10 شركات بالبورصة المصرية خلال 2027 "المالية" تسعى لجمع 44 مليار جنيه من إصلاحات تسعير المعاملات والضرائب الدولية "البترول" تسند 27 قطاعًا للتنقيب عن الذهب والفوسفات إلى 11 شركة [Figures on the page: unaudited or preliminary; first half; one quarter. Check which one each figure is.]
## FWRY  (7 leads)
- Fri 11 Dec | جريدة البلاد | قيمة تحويلات “فوري+” تقترب من المليار دينار في نوفمبر
  https://www.albiladpress.com/news/2026/6633/finance/1035930.html
  > قيمة تحويلات “فوري+” تقترب من المليار دينار في نوفمبر
- Fri 11 Dec | مباشر | فوري لتكنولوجيا البنوك والمدفوعات الالكترونية ش.م.م (FWRY) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/EGX/stocks/FWRY/major-shareholders
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | www.wam.ae | "مالية عجمان" تطلق خدمة الدفع الفوري عبر «آني» على منصة «سداد عجمان» في «جيتكس»
  https://www.wam.ae/ar/article/c3p510d-مالية-عجمان-تطلق-خدمة-الدفع-الفوري-عبر-«آني»-على
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ABUK  (1 leads)
- Thu 10 Dec | Egypt Oil & Gas | Abu Qir Fertilizers Boosts Abu Qir 2 Efficiency Amid Gas Supply Pressures
  https://egyptoil-gas.com/news/abu-qir-fertilizers-boosts-abu-qir-2-efficiency-amid-gas-supply-pressures/
  > Abu Qir Fertilizers and Chemical Industries Company has completed scheduled maintenance and upgrading of major equipment at its Abu Qir 2 plant, allowing the facility to resume production with higher operational efficiency, according to a disclosure submitted to the Egyptian Exchange (EGX).
## HRHO  (8 leads)
- Sat 12 Dec | EnterpriseAM | "دي سكويرز" تخطط لطرح 30% من أسهمها في البورصة المصرية خلال النصف الثاني من 2027.. وتعين "إي إف جي هيرميس" مستشارا
  https://enterpriseam.com/egypt-ar/2026/12/13/دي-سكويرز-تخطط-لطرح-30-من-أسهمها-في-البور/
  > تعتزم منصة "دي سكويرز" لحلول الولاء والمكافآت المتكاملة للشركات طرح 30% من أسهمها في البورصة المصرية خلال الربع الثالث أو الرابع من عام 2027، وقد استعانت بشركة "إي إف جي هيرميس" مستشارا للطرح، وفق ما قاله مروان قناوي (لينكد إن)، الشريك المؤسس والرئيس التنفيذي للشركة، في تصريحات لنشرة إنتربرايز الصباحية.
- Fri 11 Dec | عربي21 | التضخم يواصل صعوده بمصر.. "هيرميس" يتوقع بلوغه 16% خلال هذا الشهر
  https://arabi21.com/story/1808002/التضخم-يواصل-صعوده-بمصر-هيرميس-يتوقع-بلوغه-16-خلال-هذا-الشهر
  (page: did not load (403))
- Fri 11 Dec | EBC Financial Group | تقسيم إيصالات الإيداع الأمريكية لهيرميس 2026: نسبة 5 مقابل 1 وموعد التداول في 14 ديسمبر
  https://www.ebc.com/ar/forex/322491.html
  > يُتوقع أن تبدأ إيصالات الإيداع الأمريكية (ADR) لشركة هيرميس إنترناشونال (Hermès International) المتداولة في السوق الأمريكية (OTC: HESAY) التداول وفق التقسيم المعدل بنسبة 5 مقابل 1 يوم 14 ديسمبر 2026، ليبلغ سعرها النظري نحو 26.30 دولارًا استنادًا إلى إغلاق 10 ديسمبر عند 131.495 دولارًا. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
## CLHO  (2 leads)
- Thu 10 Dec | اليوم السابع | صفقات الكبار بالبورصة.. مبيعات في كليوباترا وCIB وشراء في أبوقير والنساجون
  https://www.youm7.com/story/2026/12/10/صفقات-الكبار-بالبورصة-مبيعات-في-كليوباترا-وCIB-وشراء-في-أبوقير/7649940
  > سجلت تعاملات الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم بالبورصة المصرية خلال جلسة تداول أمس الأربعاء، تنفيذ 26 عملية على أسهم 17 شركة، تضمنت 9 عمليات شراء بإجمالي 8.085 مليون سهم، مقابل 17 عملية بيع بإجمالي 1.225 مليون سهم، وفقًا لبيانات التعاملات المعلنة.
- Thu 10 Dec | مباشر | شركة مستشفى كليوباترا - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/CLHO
  (page: only 28 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (8 leads)
- Sat 12 Dec | مقالات نيوز - | جهينة تستضيف 40 خبيرًا ومستثمرًا دوليًا وتوسّع مزرعة «إنماء» باستثمارات 1.73 مليار جنيه
  https://ar.mqalat.nl/70674/
  (page read: it never names the company, so probably not about it: skip)
- Fri 11 Dec | مباشر | جهينة للصناعات الغذائية ش م م (JUFO) - مقارنة الشركات | مباشر
  https://www.mubasher.info/markets/EGX/stocks/JUFO/companies-comparison
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | مباشر | جهينة للصناعات الغذائية ش م م (JUFO) - التقارير | مباشر
  https://www.mubasher.info/markets/EGX/stocks/JUFO/profile/reports
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ALCN  (1 leads)
- Thu 10 Dec | مباشر | الاسكندرية لتداول الحاويات والبضائع - معلومات مباشر
  https://www.mubasher.info/markets/EGX/stocks/ALCN
  (page: only 36 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MFPC  (2 leads)
- Fri 11 Dec | مباشر | مصر لإنتاج الأسمدة ش م م (MFPC) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/EGX/stocks/MFPC/major-shareholders
  (page: only 7 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 10 Dec | آراب فاينانس | موبكو تقفز بأرباحها إلى 12.139 مليار جنيه بنهاية سبتمبر 2026
  https://www.arabfinance.com/ar/news/newdetails/موبكو-تقفز-بأرباحها-إلى-12-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EAST  (4 leads)
- Sat 12 Dec | Pioneers Misr | «الشرقية للدخان» تتصدر الأسهم الأكثر تداولًا بالبورصة المصرية بقيمة 1.87 مليار جنيه خلال أسبوع
  https://pioneersmisr.com/125538/
  > تصدرت شركة الشرقية للدخان «إيسترن كومباني» قائمة الأسهم الأكثر تداولًا من حيث قيمة التعاملات بالبورصة المصرية خلال الأسبوع الممتد من 6 إلى 10 ديسمبر 2026، بقيمة تداول بلغت 1.87 مليار جنيه، وفقًا للتقرير الأسبوعي للبورصة المصرية.
- Sat 12 Dec | جريدة المال | الشرقية للدخان تتصدر الأسهم الأكثر تداولًا بالبورصة بقيمة 1.88 مليار جنيه خلال أسبوع
  https://almalnews.com/2153284/الشرقية-للدخان-تتصدر-الأسهم-الأكثر-تداولًا-بالبورصة/
  > تصدر سهم «الشرقية - إيسترن كومباني» قائمة الأسهم الأكثر نشاطًا من حيث قيمة التداول في السوق الرئيسي (بدون الصفقات) خلال تعاملات الأسبوع المنتهي، وسجل قيمة تداول بلغت 1.88 مليار جنيه بنسبة 6.1% من إجمالي التداول، بحجم تداول وصل إلى 55.96 مليون ورقة، وأغلق عند 33.81 جنيه مرتفعًا بنسبة 0.12%.
- Sat 12 Dec | مجلة البوصلة الاقتصادية | بـ 1.87 مليار جنيه.. سهم "الشرقية للدخان" الأكثر نشاطًا في البورصة خلال أسبوع
  https://www.alboslanews.com/أسواق-مال/بـ-187-مليار-جنيه-سهم-الشرقية-للدخان-الأكثر-نشاطًا-في-البورصة-خلال-أسبوع-432362
  > بـ 1.87 مليار جنيه.. سهم "الشرقية للدخان" الأكثر نشاطًا في البورصة خلال أسبوع السبت 12 ديسمبر 2026 -09:49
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
## BQDC  (6 leads)
- Fri 11 Dec | مباشر | بنك القاهرة عمان - الأردن (CABK) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/ASE/stocks/CABK/major-shareholders
  (page: only 6 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | مباشر | بنك القاهرة (BQDC) - كبار الملاك | مباشر
  https://www.mubasher.info/markets/EGX/stocks/BQDC/major-shareholders
  (page: only 3 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 11 Dec | فيتو | الخطوات والمستندات لفتح حساب وفر لذوي الهمم في بنك القاهرة
  https://www.vetogate.com/5788971
  > الخطوات والمستندات لفتح حساب وفر لذوي الهمم في بنك القاهرة تنتهي الثلاثاء المقبل فعاليات الشمول المالي بمناسبة اليوم العالمي لذوي الهمم تحت مظلة البنك المركزي المصري في بنك القاهرة. ويستفسر الكثير من عملاء بنك القاهرة عن خطوات فتح حساب وفر وكافة الحسابات خلال تلك الفترة والمستندات المطلوبة.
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
- Fri 11 Dec | Egypt Oil & Gas | Saudi Arabia Reportedly Resumes Oil Shipments from Egypt’s Sidi Kerir Port
  https://egyptoil-gas.com/news/saudi-arabia-reportedly-resumes-oil-shipments-from-egypts-sidi-kerir-port/
  > Saudi Arabia has resumed loading crude oil cargoes at Egypt’s Sidi Kerir terminal on the Mediterranean coast, a key export hub for shipments to Europe and the Americas, after operations were suspended in late November, Bloomberg reported.
- Fri 11 Dec | Wisevoter | Oil Tankers Resume Loading Crude at Egypt's Sidi Kerir Terminal
  https://wisevoter.com/world/2026/12/11/oil-tankers-resume-loading-sidi-kerir-egypt
  > Oil Tankers Resume Loading Crude at Egypt's Sidi Kerir Terminal Loading at the Mediterranean port, a key outlet for Saudi crude bound for Europe and the Americas, had been idle since late November. 11, 2026, 9:51 a.m. Oil tankers resumed loading crude at Egypt's Sidi Kerir oil terminal on the Mediterranean on Thursday, Dec.
## AAPL  (8 leads)
- Sat 12 Dec | Barchart.com | Warren Buffett Called Apple ‘a Better Business Than Any We Own,’ Then Sold 75% of It. Here’s What That Sale Cost Berkshire as AAPL Stock Hits $5 Trillion.
  https://www.barchart.com/story/news/9258716/warren-buffett-called-apple-a-better-business-than-any-we-own-then-sold-75-of-it-heres-what-that-sale-cost-berkshire-as-aapl-stock-hits-5-trillion
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 12 Dec | The Motley Fool | Apple Is Up 29% So Far This Year. Is It a Buy Heading Into 2027?
  https://www.fool.com/investing/2026/12/12/apple-is-up-29-this-year-is-it-a-buy-heading-into-2027/
  > By Chris Neiger – - Apple's capital expenditures declined in the first nine months of 2026, while its peers ramped up AI spending. - Apple's margins are declining as memory costs rise. - The company's stock is expensive right now, so investors should know they're paying a premium if they buy Apple.
- Fri 11 Dec | US News Money | Should You Buy Apple (AAPL) Stock?
  https://money.usnews.com/investing/articles/pros-and-cons-to-buying-apple-aapl-stock
  (page: did not load (TimeoutError))
## MSFT  (8 leads)
- Sun 13 Dec | FourWeekMBA | JPMorgan Ranks Nvidia 1st of 4,826 Stocks; Microsoft Up 17%
  https://fourweekmba.com/ai-jpmorgan-ranks-nvidia-1st-of-4826-stocks-microsoft-up-17/
  > Nvidia ranks first of 4,826 stocks in the Form 13F that JPMorgan Chase filed on 12 November for the quarter ended 30 September: 462,163,595 shares worth $105.0 billion. Microsoft, second, is up 16.9% to 157,973,965 shares from 135,173,516, by our arithmetic, the largest increase among its top five names. The Nvidia count is up 2.8%.
- Sun 13 Dec | TIKR.com | OpenAI and Anthropic “Are IBM and Oracle,” per an AI Startup Founder. So Who Becomes the Microsoft of AI?
  https://www.tikr.com/blog/openai-and-anthropic-are-ibm-and-oracle-per-an-ai-startup-founder-so-who-becomes-the-microsoft-of-ai?ref=yahoofinance&tlnk=yf-261212-xj6pv35q
  > - Factory co-founder Eno Reyes compared OpenAI and Anthropic to IBM and Oracle, with Anthropic worth about $1.66 trillion three weeks after its IPO. - Coders are moving to Alphabet’s Gemini 4 Neon, and OpenAI’s revenue stalled after an 80% price cut, a sign aggregators may keep more of AI’s profit than the labs.
- Sat 12 Dec | TIKR.com | Losing Control of AI Is “No Longer a Theoretical Risk,” Says Microsoft’s Brad Smith. Rules Are Coming for Microsoft Too
  https://www.tikr.com/blog/losing-control-of-ai-is-no-longer-a-theoretical-risk-says-microsofts-brad-smith-rules-are-coming-for-microsoft-too
  > - Microsoft President Brad Smith said losing human control over AI is now a practical problem, and Microsoft wants lawmakers to set AI safety rules as soon as the first half of 2027. - Microsoft’s own proposal would reach its cloud, the OpenAI and Anthropic models it sells, and its own AI agents.
## NVDA  (8 leads)
- Sun 13 Dec | Yahoo Finance | SpaceX, Anthropic, or Nvidia: Which Is the Best Artificial Intelligence (AI) Stock to Buy for 2027?
  https://finance.yahoo.com/technology/ai/articles/spacex-anthropic-nvidia-best-artificial-074701272.html
  > Artificial intelligence (AI) made major strides this year, and competition is heating up between all of the developers to see which will be the biggest winner.
- Sun 13 Dec | 조선일보 | NVIDIA Issues Additional Stock Grants to Retain Talent After Share Price Plunge
  https://www.chosun.com/english/industry-en/2026/12/13/XPISGYJLGJAITJX533EX5A6IU4/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | The Motley Fool | Could Nvidia Be the Most Undervalued Stock in AI Right Now and Ready to Surge in 2027?
  https://www.fool.com/investing/2026/12/12/could-nvidia-be-the-most-undervalued-stock-in-ai-right-now-and-ready-to-surge-in-2027/
  > By Geoffrey Seiler – - Nvidia now trades at a forward price-to-earnings ratio of less than 8. Since artificial intelligence (AI) started to go mainstream several years ago, Nvidia (NVDA +1.56%) has been arguably the biggest beneficiary.
## AMZN  (8 leads)
- Sat 12 Dec | Mashable | Cyber Monday PS5 and PS5 Pro deals: Check deals at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/cyber-monday-best-ps5-live-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
- Sat 12 Dec | FourWeekMBA | Amazon Paid $3.5B for One Medical; in AMZN Stock, $9.22B Now
  https://fourweekmba.com/ai-amazon-paid-3-5b-for-one-medical-in-amzn-stock-9-22b-now/
  > Amazon paid about $3.5 billion in cash, net of cash acquired, for One Medical, its filing shows. Had that money bought Amazon stock at the 22 February 2023 close of $95.79, it would be worth about $9.22 billion at Friday’s close of $252.39, by our arithmetic.
- Sat 12 Dec | Stocktwits | AMZN Stock Drops Nearly 2% After-Hours — Senate Panel Reportedly Probes Amazon Over Alleged Chinese Influence
  https://stocktwits.com/news-articles/markets/equity/senate-panel-reportedly-probes-amazon-over-alleged-chinese-influence/cZZmUZ0R7DD
  > Senate panel is investigating Amazon.com Inc. (AMZN) over allegations that the e-commerce titan allowed China to exert undue influence over its online marketplace. Amazon stock dropped about 2% after-hours on Wednesday. In that scheme, Amazon workers based in China allegedly accepted bribes from merchants in exchange for administrative favors and competitive advantages on the site.
## GOOGL  (8 leads)
- Sun 13 Dec | CEOWORLD magazine | How Much Voting Power Do the Founders of Snap, Meta and Alphabet Hold?
  https://ceoworld.biz/2026/12/13/how-much-voting-power-do-the-founders-of-snap-meta-and-alphabet-hold/
  > Founders hold a majority of shareholder votes at all three companies, and Meta’s suspended Class C dividend sends the gap between ownership and control to a Delaware courtroom in April 2027.
- Sat 12 Dec | FourWeekMBA | Google Paid $2.6B for Nest; in Alphabet Stock, $23.0B Now
  https://news.google.com/rss/articles/CBMiiAFBVV95cUxOM29rRXB4czkzU1JIYTMtODQzd0VlMi04RDhqVl9zQkpzcFF3MndtdjlmeVJCaXdObmRTYkJZWkM0SC1TYkQ5aHJ1UFlvZ2dxVHM2eHlCWGdJS2F2TEFEUDlIYjVpWG45cEpudzJLeWo2a1Roa09KU01zc0RxaVBJQWgtSC1JbDlQ?oc
  > Google paid a total purchase price of $2.6 billion for Nest, its filing shows. Had that money bought Google stock at the 28 February 2014 close of $30.42, it would be worth about $23.0 billion at Friday’s close of $268.85, by our arithmetic.
- Sat 12 Dec | Finbold | Here’s why you need to buy Google stock now
  https://finbold.com/heres-why-you-need-to-buy-google-stock-now/
  > Alphabet (NASDAQ: GOOGL) could be approaching a significant rebound after its shares returned to a key technical support level, with a potential over 25% upside. The bullish outlook comes as Google stock tests the lower boundary of a parallel trading channel that has guided its price movements since November 2025.
## META  (8 leads)
- Sun 13 Dec | Simply Wall St | Muse Rollout Might Change The Case For Meta Platforms (META)
  https://simplywall.st/stocks/us/media/nasdaq-meta/meta-platforms/news/muse-rollout-might-change-the-case-for-meta-platforms-meta
  > - Recent announcements from Prisjakt, Trivago, Zocdoc and Videowise show Meta Platforms’ Muse agent increasingly wired into shopping, travel, healthcare and live commerce workflows across Europe and the Nordics, giving consumers product, pricing and booking tools directly inside the assistant.
- Sun 13 Dec | CME Group | Meta Platforms Futures
  https://www.cmegroup.com/markets/equities/single-stock/meta-platforms
  (page: did not load (403))
- Sat 12 Dec | TIKR.com | Shopify Is Up 14% in a Week. Is Meta’s Muse Really That Good?
  https://www.tikr.com/blog/shopify-is-up-14-in-a-week-is-metas-muse-really-that-good?ref=tikrblog
  > - Shopify stock rose 14% in a week as the market fell, after Meta brought its Muse shopping agent, which checks out with Shop Pay, to Europe. - Muse looks like a real new storefront for Shopify, but it isn’t in the numbers yet.
- Sat 12 Dec | Seeking Alpha | Meta: A JPMorgan Top Pick Into 2027, FCF Risks Overblown (NASDAQ:META)
  https://seekingalpha.com/article/4977392-meta-jpmorgan-top-pick-into-2027-fcf-risks-overblown
  (page: did not load (403))
- Sat 12 Dec | Yahoo Finance | Meta Stock Rose 10% in a Week the Market Fell. Time to Take Profits?
  https://finance.yahoo.com/markets/stocks/articles/meta-stock-rose-10-week-133333858.html
- Sat 12 Dec | Yahoo Finance UK | META Feb 2027 635.000 put (META270219P00635000) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/META270219P00635000/
- Sat 12 Dec | Yahoo! Finance Canada | META Dec 2026 685.000 put (META261214P00685000) Interactive Stock Chart - Yahoo Finance
  https://ca.finance.yahoo.com/quote/META261214P00685000/chart/
- Sat 12 Dec | Yahoo Finance UK | META Dec 2026 685.000 put (META261214P00685000) stock price, news, quote and history
  https://news.google.com/rss/articles/CBMiZkFVX3lxTE9aZF9jRno4NTNTNlFHcWpiUUt6NGRSLXZuVGdzTHhqNTg4bW5FYktWVlE0SjBJeUpQWE8xOWtHY19jMVRvZVJ3aUFFOTluVm1WcExHNjA2QTIzcXpEbTlRRnVwS1NBUQ?oc=5
## TSLA  (8 leads)
- Sun 13 Dec | Nasdaq | Tesla and SpaceX Already Work Together. Does the Failed Merger Really Matter?
  https://news.google.com/rss/articles/CBMipgFBVV95cUxQSndWdUdfMWRIM1JGZUlkcGxKSERfN2UxRjBJYVh5c1NpRF9fWnVHajdvaHhLTER0WHVGcHZjUWNyd2ptLWdxdXFqYXhRdVBVVm8wU0VmeVJMbE84TE96ZWdXSzVtdDlJNzF0dTBMWXNzUDVGbHlzSXdhZGRYRFlYR2xjLWlEaUE5YzM
  (page: did not load (403))
- Sat 12 Dec | TIKR.com | Tesla Was “Going to Make $8” in 2025, per George Noble, and Made $1.66. Why Trust Today’s Estimates?
  https://news.google.com/rss/articles/CBMiuAFBVV95cUxOaW1CRjFDQjBPeXRweThmV19GaDNOWkZnOXFTZnZ3dl9jRG9OdlcyaW9qLUpSUGFaOGplR0VIb0xBd3BHQzdiQ2FSem5Vc2JaeW5ZNWNtNGVqNlo2NUNnT3VpaXVZdldLVmgxVWk5cFdPcmNqYjZWQVlHNFNmaUd5ODc2S1N6d0pubWh
  > - George Noble said consensus once expected Tesla to earn $8 a share in 2025, but its normalized EPS came in at $1.66. - The forecasts missed because margins fell: Tesla’s GAAP operating margin dropped from 16.8% in 2022 to 4.6% in 2025, while revenue only grew slowly.
- Sat 12 Dec | Simply Wall St | Tesla (TSLA) Stock Looks Overvalued On Its 38% Three Year Run
  https://simplywall.st/stocks/us/automobiles/nasdaq-tsla/tesla/news/tesla-tsla-stock-looks-overvalued-on-its-38-three-year-run
  > Tesla shares have swung sharply in recent months, and with the business leaning harder into robotaxis, energy storage and AI projects, the live question is whether the current US$349.17 price tag is still supported by its sales profile.
## JPM  (8 leads)
- Sun 13 Dec | Simply Wall St | JPMorgan Chase (JPM) Says Daniel Pinto Will Leave The Bank
  https://simplywall.st/stocks/us/banks/nyse-jpm/jpmorgan-chase/news/jpmorgan-chase-jpm-says-daniel-pinto-will-leave-the-bank
  > Large banks are not the only ones exposed to AI driven cyber risk and real estate commitments, so widen the search through 29 high quality undervalued stocks.
- Sat 12 Dec | TipRanks | AFM Register Notification Shows JPMorgan Chase 4.50% QIAGEN Holding
  https://www.tipranks.com/news/company-announcements/afm-register-notification-shows-jpmorgan-chase-4-50-qiagen-holding
  (page: did not load (403))
- Sat 12 Dec | MarketBeat | JPMorgan Chase & Co. (NYSE:JPM) Shares Purchased by Rep. David Taylor
  https://www.marketbeat.com/instant-alerts/congress-jpmorgan-chase-co-nyse-jpm-shares-purchased-by-rep-david-taylor-2026-12-12/
  > JPMorgan Chase & Co. (NYSE:JPM) Shares Purchased by Rep. David Taylor disclosed purchasing $1,001–$15,000 of JPMorgan Chase shares on December 9 through a joint brokerage account. - JPMorgan reported quarterly EPS of $5.75, below the $5.94 consensus estimate, and revenue of $50.17 billion, also below forecasts; revenue nevertheless rose 8.1% year over year.
## XOM  (8 leads)
- Sun 13 Dec | Yahoo Finance | Oil Sinks and Exxon Mobil Falls 5%. A 68-Year-Old Who Bought 2,000 Shares the Day the Dow Replaced It With Salesforce Lost $17,000 and Is Still Up $225,000
  https://finance.yahoo.com/markets/stocks/articles/oil-sinks-exxon-mobil-falls-024700026.html
  > - Exxon Mobil (NYSE: XOM) fell 5% on Friday as oil sank 6%, its biggest one-day drop since April 2025. It still trades at almost four times its price on Aug. 31, 2020, the day the Dow replaced it with Salesforce.
- Sun 13 Dec | TIKR.com | ExxonMobil Is Up 28% in a Year. Morgan Stanley Sees Another 19%
  https://www.tikr.com/blog/exxonmobil-is-up-28-in-a-year-morgan-stanley-sees-another-19
  > 11, Morgan Stanley cut its ExxonMobil price target to $182 from $187 and kept its Overweight rating. The new target is 19% above the Dec. - ExxonMobil’s management says the gains from refining, Guyana and the Permian will last after this year’s oil and fuel windfall fades.
- Sat 12 Dec | Energies Media | ExxonMobil sets 2027 production target of 5 million barrels per day and reaffirms 2030 growth plans
  https://energiesmedia.com/exxonmobil-production-target-pump-texas/
  > ExxonMobil sets 2027 production target of 5 million barrels per day and reaffirms 2030 growth plans ExxonMobil is planning to pump more oil than ever.
- Sat 12 Dec | Yahoo Finance | “Lasting Improvements”? ExxonMobil Is Up 27% in 2026, but Oil Is Sliding. Take Profits, or Buy More?
  https://finance.yahoo.com/markets/stocks/articles/lasting-improvements-exxonmobil-27-2026-135057368.html
  > - ExxonMobil is up 27% in 2026, but it has fallen 19% from its Oct. 30 high as oil gives back its Iran war premium. - The war lifted Exxon's crude prices and its refining margins at the same time, and the same windfall showed up in Marathon Petroleum's third-quarter refining margin.
- Sat 12 Dec | The National Scot | Four potential buyers eye former ExxonMobil plant amid explosives factory plans
  https://news.google.com/rss/articles/CBMimwFBVV95cUxPZE9pci01LThGSzRDZ0QzYlZQU3p4Y2Zhc3pNYmlKczlDRnhDUFh1YzZ4ekl6c3lhaWRUMUVDUnYxUXNzaGlCVnIzWm9MUTRta0xIdm02VmU2UndMSkhoRzY1OEVfV1haVWgyMHB0V3JsSWVTdVpMYjBhUklmWnNSM19INm0taWpQRk4
- Fri 11 Dec | EnergyNow.com | THE SUITORS: Exxon, Lyondell Among Suitors for Shell’s US Chemical Assets, Could Fetch $8 Billion
  https://energynow.com/2026/08/the-suitors-exxon-lyondell-among-suitors-for-shells-us-chemical-assets-could-fetch-8-billion/
- Fri 11 Dec | MarketBeat | ExxonMobil (NYSE:XOM) Shares Down 5.4% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-exxonmobil-nyse-xom-shares-down-54-should-you-sell-2026-12-11/
- Fri 11 Dec | EnergyNow.com | U.S. Supreme Court to Hear Landmark Climate Lawsuit Against ExxonMobil and Suncor – Billions in Potential Liability at Stake
  https://energynow.com/2026/10/u-s-supreme-court-to-hear-landmark-climate-lawsuit-against-exxonmobil-and-suncor-billions-in-potential-liability-at-stake/
## AVGO  (8 leads)
- Sun 13 Dec | TIKR.com | “For Every Nvidia, You Have a Broadcom,” per Stephanie Link. Broadcom Holders Get the Steadier Half of AI
  https://www.tikr.com/blog/for-every-nvidia-you-have-a-broadcom-per-stephanie-link-broadcom-holders-get-the-steadier-half-of-ai
  > - Broadcom (AVGO) reported fourth-quarter revenue of $35.4 billion, up 97%, while AI semiconductor revenue surged 245%. - Nvidia (NVDA) faces export-control investigations as Broadcom’s custom AI chips gain traction. - Alphabet (GOOGL) remains a major customer for Broadcom, while Taiwan Semiconductor Manufacturing (TSM) reported November revenue growth of 63.5%.
- Sun 13 Dec | Yahoo Finance | Broadcom CEO Expects AI Customers to Outgrow Its Financial 'Crutches'
  https://finance.yahoo.com/technology/ai/articles/broadcom-ceo-expects-ai-customers-023005871.html
  > Benzinga and Yahoo Finance LLC may earn commission or revenue on some items through the links below. - Broadcom beat fourth-quarter revenue and earnings estimates, issued stronger-than-expected first-quarter guidance and raised its fiscal 2027 AI revenue forecast by $10 billion to $125 billion.
- Sat 12 Dec | TIKR.com | Broadcom Is “a Net Beneficiary” of Any Nvidia Trouble, per an Analyst. Nvidia’s Mess Is Broadcom’s Opening
  https://www.tikr.com/blog/broadcom-net-beneficiary-nvidia-trouble-stonex
  > - Nvidia (NVDA)‘s late quarterly report, filed Dec. 9, warned it could face material fines over possible US export-control violations. - StoneX analyst Cody Acree said Broadcom (AVGO) gains from any trouble at Nvidia, because buyers would speed up work on their own custom chips.
- Sat 12 Dec | Yahoo Finance | Broadcom CEO Hock Tan Is Only Counting on 60% of AI Data Centers Coming Online in 2028: Here's Why AI Demand Will Get a 'Haircut'
  https://finance.yahoo.com/technology/ai/articles/broadcom-ceo-hock-tan-only-193006065.html
  > Broadcom CEO Hock Tan Is Only Counting on 60% of AI Data Centers Coming Online in 2028: Here's Why AI Demand Will Get a 'Haircut' Benzinga and Yahoo Finance LLC may earn commission or revenue on some items through the links below.
- Sat 12 Dec | Yahoo Finance | Broadcom's AI Sales Just Surged 245%, Yet the Stock Is Still Down Over 30%. Here's the Exact Price I'd Pay to Buy It for 2027.
  https://finance.yahoo.com/markets/stocks/articles/broadcoms-ai-sales-just-surged-172002088.html
- Sat 12 Dec | Seeking Alpha | Broadcom: Brace For A Bigger 2027 (NASDAQ:AVGO)
  https://seekingalpha.com/article/4977382-broadcom-brace-for-bigger-2027
- Sat 12 Dec | TIKR.com | Broadcom’s AI Chips Beat by $600 Million. Nothing Else Moved the Needle
  https://www.tikr.com/blog/broadcom-ai-chips-beat-q4-earnings-arista?ref=tikrblog
- Sat 12 Dec | Seeking Alpha | Broadcom: Rarely Been Cheaper, Yet Headwinds Mount; Contrarian Strong Buy (NASDAQ:AVGO)
  https://seekingalpha.com/article/4977313-broadcom-rarely-been-cheaper-yet-headwinds-mount-contrarian-strong-buy
## BRK.B  (8 leads)
- Sun 13 Dec | Nasdaq | Warren Buffett Called Economic Forecasts an "Expensive Distraction." History Says He Was Right About the Stock Market.
  https://www.nasdaq.com/articles/warren-buffett-called-economic-forecasts-expensive-distraction-history-says-he-was-right
  (page: did not load (403))
- Sun 13 Dec | Equitymaster | 5 Berkshire Hathaway Like Stocks in India
  https://www.equitymaster.com/detail.asp?date=12/13/2026&story=1&title=5-Berkshire-Hathaway-Like-Stocks-in-India
  (page: did not load (403))
- Sat 12 Dec | Yahoo Finance | Warren Buffett Wrote in March 2000 That He Had "No Insights" Into Tech Stocks. His Berkshire Hathaway Then Gained 65% While the Nasdaq Lost 78%.
  https://finance.yahoo.com/markets/stocks/articles/warren-buffett-wrote-march-2000-220402273.html
  > Warren Buffett passed away on Dec. 1 at the age of 96, and we all know he left behind a mountain of wisdom about investing. But there is so much to learn from the longtime CEO of Berkshire Hathaway (NYSE:BRKB) (NYSE:BRKA) that goes beyond the quotable quips.
## WMT  (8 leads)
- Sat 12 Dec | Mashable | Cyber Monday PS5 and PS5 Pro deals: Check deals at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/cyber-monday-best-ps5-live-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
- Sat 12 Dec | Stocktwits | Walmart Downgraded Ahead Of Earnings This Month – Oppenheimer Sees A ‘Less Compelling Outperformance Case’
  https://stocktwits.com/news-articles/markets/equity/walmart-downgraded-ahead-of-earnings-this-month-oppenheimer-sees-a-less-compelling-outperformance-case/cZo5iYPRJEB
  > Oppenheimer on Tuesday downgraded Walmart (WMT) to ‘Perform’ from ‘Outperform’ ahead of the consumer retail giant’s second-quarter earnings report expected later this month, flagging concerns about its pharmacy operations, which could affect its financial metrics. It added that the stock’s premium valuation leaves limited room for upside.
- Sat 12 Dec | The Sun | Walmart sets date for LAST opening of the year as 20-store expansion continues
  https://www.the-sun.com/money/17422131/walmart-store-opening-december-the-villages-florida/
  (page: only 10 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## V  (8 leads)
- Sat 12 Dec | Yahoo Finance Australia | Visa Inc. (V) Stock forecasts
  https://au.finance.yahoo.com/research/reports/ARGUS_49148_TechnicalAnalysis_1796993041000
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 12 Dec | Simply Wall St | Visa (V) Could Be 76% Overvalued On Strong Earnings And Dividend News
  https://simplywall.st/stocks/us/diversified-financials/nyse-v/visa/news/visa-v-could-be-76-overvalued-on-strong-earnings-and-dividen
  > Visa (V) has just put fresh numbers on the board. Quarterly earnings and revenue came in ahead of expectations, the dividend stepped up sharply, and analysts quickly followed with more upbeat commentary.
- Sat 12 Dec | ad-hoc-news.de | Visa stock: McInerney set to become board chair in January
  https://www.ad-hoc-news.de/boerse/news/corporate-news/visa-stock-mcinerney-set-to-become-board-chair-in-january/70667480
  > Visa is preparing a leadership change at the top of its board. In proxy materials dated December 9, the company said Chief Executive Officer Ryan McInerney had been elected to serve as board chair after the January 26, 2027 annual meeting, subject to his reelection as a director.
## ORCL  (8 leads)
- Sun 13 Dec | FXEmpire | The Week Ahead: Oracle, Micron Earnings and Retail Sales Test Stocks
  https://www.fxempire.com/forecasts/article/the-week-ahead-oracle-micron-earnings-and-retail-sales-test-stocks-1651899
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 13 Dec | Investor's Business Daily | Futures: After Ugly Week, Oracle And Micron Due
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-anthropic-meta-oracle-micron-earnings/
  > Dow Jones futures will open Sunday evening, along with S&P 500 futures and Nasdaq futures. Oracle and Micron Technology earnings this coming week have big implications for the battered AI ecosystem. Copyright ©2026 Investor's Business Daily, LLC.
- Sun 13 Dec | 파이낸셜뉴스 | Weekly Stock Market Outlook: Oracle, Micron Earnings to Test KOSPI's 5,000 Level
  https://en.fnnews.com/news/202612130949166417
  > An index is displayed on a screen in Hana Bank's dealing room in Seoul's Jung district on the afternoon of Dec. Provided by Newsis  [Financial News] After plunging more than 5% last Friday amid concerns over funding for U.S.
## COST  (8 leads)
- Sat 12 Dec | Yahoo Finance | Costco is Opening 33 New Stores in 2027 — See Where
  https://finance.yahoo.com/small-business/articles/costco-opening-33-stores-2027-195738664.html
  > Costco shoppers could have more options for warehouse shopping in the coming year. The retailer has ambitious expansion plans for 2027, with 33 new warehouse openings planned across the United States and international markets.
- Sat 12 Dec | Retail News Asia | Costco Lifts Net Sales 12.7 Per Cent To $74.36bn
  https://retailnews.asia/costco-lifts-net-sales-12-7-per-cent-to-74-36bn
  > - Costco Lifts net sales 12.7 per cent to $74.36bn retailnews.asia - The numbers Costco Wholesale lifted net sales by 12.7% to $74.36bn for the first quarter of fiscal 2027 ended 22 November 2026.
- Sat 12 Dec | TradingView | Costco's $30 Dividend Is Paid—Now Investors May Get a Better Entry Point
  https://www.tradingview.com/news/marketbeat:d43f9b33f094b:0-costco-s-30-dividend-is-paid-now-investors-may-get-a-better-entry-point/?mobileapp_new=true
  > Costco's $30 Dividend Is Paid—Now Investors May Get a Better Entry Point Costco COST paid its special dividend, and consolidation or a correction is the likely next step. The $30-per-share dividend, worth about $13.3 billion, is already reflected in the stock’s price action, and a deeper pullback is likely.
## NFLX  (8 leads)
- Sat 12 Dec | The Globe and Mail | Josh Brown Says Netflix Has Been ‘Overly Punished’ With $15.75 Billion in Free Cash Flow Projected
  https://www.theglobeandmail.com/investing/markets/stocks/NFLX/pressreleases/9258160/josh-brown-says-netflix-has-been-overly-punished-with-1575-billion-in-free-cash-flow-projected/
  > Josh Brown Says Netflix Has Been ‘Overly Punished’ With $15.75 Billion in Free Cash Flow Projected Netflix (NASDAQ:NFLX) stock got a public vote of confidence on Friday. rights to the 2030 and 2034 FIFA World Cups. On CNBC’s Halftime Report on December 11, 2026, Josh Brown argued that Netflix’s selloff has gone too far.
- Sat 12 Dec | Yahoo Finance | Is Netflix Stock a Buy After Reportedly Landing the Next 2 Men's World Cups?
  https://finance.yahoo.com/markets/stocks/articles/netflix-stock-buy-reportedly-landing-184701692.html
  > Shares of Netflix (NASDAQ:NFLX) rose about 3% on Friday after the Associated Press reported that the streaming giant had won the U.S. rights to the 2030 and 2034 men's World Cups. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Sat 12 Dec | Foreign Policy Journal | Netflix (NASDAQ: NFLX) Trades At A Five-Year Low Valuation Multiple Even As Profits Surge
  https://www.foreignpolicyjournal.com/2026/12/12/netflix-nasdaq-nflx-trades-at-a-five-year-low-valuation-multiple-even-as-profits-surge/
  > Shares of Netflix (NASDAQ: NFLX) now change hands at roughly 15 times analysts’ 2027 earnings estimates, a steep discount to the 25 times forward earnings the stock commanded at the close of 2025.
- Sat 12 Dec | The Globe and Mail | Netflix Just Won the World Cup Rights for 2030 and 2034
  https://www.theglobeandmail.com/investing/markets/stocks/NFLX/pressreleases/9257744/netflix-just-won-the-world-cup-rights-for-2030-and-2034/
  > Netflix Just Won the World Cup Rights for 2030 and 2034 Netflix (NASDAQ:NFLX) reportedly won the U.S. media rights to the 2030 and 2034 men’s FIFA World Cups on Dec. 11, 2026, beating Amazon (NASDAQ:AMZN) and a joint bid from Fox Corporation (NASDAQ:FOXA) and Univision.
- Sat 12 Dec | Yahoo Finance | Is Piper Sandler Wrong to Give Up on Netflix? Wall Street Still Sees $84
  https://finance.yahoo.com/markets/stocks/articles/piper-sandler-wrong-netflix-wall-173742031.html
- Sat 12 Dec | Yahoo Finance | Netflix (NFLX) Lands $3.5 Billion U.S. World Cup Rights Deal
  https://finance.yahoo.com/media-advertising/articles/netflix-nflx-lands-3-5-160704833.html
- Sat 12 Dec | TradingView | Notable analyst calls this week: Netflix, Target and Uber among top picks
  https://www.tradingview.com/news/seekingalpha:c52261bcb094b:0-notable-analyst-calls-this-week-netflix-target-and-uber-among-top-picks/
- Sat 12 Dec | Pluang | Netflix shares are down about 38% this year des...
  https://pluang.com/en/news-feed/alasan-netflix-berpotensi-unggul-pada-2027
## INTC  (8 leads)
- Sun 13 Dec | Investing.com India | Form 4 Intel Corporation For: 13 December
  https://in.investing.com/news/stock-market-news/form-4-intel-corporation-for-13-december-93CH-5755291
  (page: did not load (403))
- Sun 13 Dec | FinanceFeeds | Intel Stock $54.65: Lagged Chip Rally After 6.6% Weekly Loss
  https://financefeeds.com/intel-intc-stock-55-saturday-week-ahead-after-6-6-percent-weekly-loss-bull-58-bear-51/
  > - Latest close: $54.65 on Friday 11 December, up $1.37 or 2.57 percent; range $52.90-$55.22 on about 80.2 million shares (StockAnalysis). - The week: down 6.60 percent from the 4 December close of $58.51, with Thursday’s 7.42 percent drop the largest daily loss (StockAnalysis daily data). [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sat 12 Dec | Stocktwits | INTC Stock Slides Overnight: Intel Sees Nvidia Taking AI Server CPU Share — But Bets AI Agents Could Double Its Opportunity
  https://stocktwits.com/news-articles/markets/equity/intc-stock-intel-nvidia-ai-server-cpu-share-ai-agents-double-opportunity/cN5jjaBR9vO
  > Shares of Intel (INTC) fell over 2% overnight heading into Wednesday after the company said it expects the company to lose share in the chips that coordinate AI servers as rivals such as Nvidia (NVDA) build their own.
- Sat 12 Dec | Stocktwits | SPCX Stock Dethrones Intel As Nvidia’s Biggest Holding — Druckenmiller Buys In And Tepper Ups His Stake Over 1,600%
  https://stocktwits.com/news-articles/markets/equity/spcx-stock-dethrones-intel-nvidia-biggest-holding-druckenmiller-buys-in-tepper-ups-stake/cNba0UWR9gq
  > Shares of SpaceX (SPCX) overtook Intel as Nvidia’s (NVDA) largest disclosed holding in the third quarter, while David Tepper boosted his SpaceX (SPCX) stake by 1,626% and a billionaire’s family office opened a $30.5 million position. The new investor was Stanley Druckenmiller’s Duquesne Family Office.
- Sat 12 Dec | TradingKey | Intel Stock Forecast: $20 Billion Offering, AI Growth and Foundry Risks
  https://www.tradingkey.com/analysis/stocks/us-stocks/262103780-intel-stock-forecast-ai-foundry-tradingkey
- Sat 12 Dec | FinanceFeeds | Intel Stock $53: 7.4% Drop to Lowest Close Since Nov 20
  https://financefeeds.com/intel-intc-stock-53-friday-after-7-percent-drop-citi-cuts-target-bull-58-bear-51/
- Sat 12 Dec | Stocktwits | Ex-AMD Exec Says Nvidia Is Using Its Bigger War Chest To Counter AI Gains: ‘I Experienced This Same Play’ Against Intel
  https://stocktwits.com/news-articles/markets/equity/ex-amd-exec-nvidia-war-chest-ai-gains-play-against-intel/cZoFHKiRJg5
- Sat 12 Dec | ad-hoc-news.de | Intel stock drops 6.44% as week ends below prior Xetra close
  https://www.ad-hoc-news.de/boerse/news/corporate-news/intel-stock-drops-6-44-prozent-as-week-ends-below-prior-xetra-close/70667504
## LLY  (8 leads)
- Sun 13 Dec | Health and Me | Lilly's New GLP-1 Pill Foundayo Can Be Taken Any Time Of Day Without Fasting: FDA Approves It For Type 2 Diabetes
  https://www.healthandme.com/health-news/lillys-new-glp-1-pill-foundayo-can-be-taken-any-time-of-day-without-fasting-fda-approves-it-for-type-2-diabetes-article-156663494
  (page: only 21 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 12 Dec | The Motley Fool | Eli Lilly Just Delivered Incredible News to Investors for 2027
  https://www.fool.com/investing/2026/12/12/eli-lilly-just-delivered-incredible-news-to-investors-for-2027/
  > Eli Lilly (LLY +0.36%) has seen its stock price take off in recent years, making it look more like a growth stock than a pharma player. Typically, pharmaceutical companies offer investors steady revenue and a feeling of "safety" as patients always need their medicines.
- Sat 12 Dec | Pulse 2.0 | Eli Lilly Receives FDA Approval For Foundayo Oral GLP-1 Treatment For Type 2 Diabetes
  https://pulse2.com/eli-lilly-receives-fda-approval-for-foundayo-oral-glp-1-treatment-for-type-2-diabetes/
  > Eli Lilly and Company, the pharmaceutical company behind Mounjaro and Zepbound, has received approval from the U.S. Food and Drug Administration (FDA) for Foundayo (orforglipron), a once-daily oral GLP-1 receptor agonist designed to improve blood sugar control in adults with type 2 diabetes.
Read 87 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: EMFD, EGAL, EFID.
