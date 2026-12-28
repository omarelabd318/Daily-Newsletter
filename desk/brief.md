# Desk brief, Monday, December 28, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: FAILED in 420s (GitHub Actions). STOPPED after 420s
    STOPPED after 420s
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-24 (14.82); Treasury yields to 2026-12-24 (10-year 5.04%).
- **valuation**: FAILED in 240s (GitHub Actions). STOPPED after 240s
    STOPPED after 240s
- **movers**: ok in 135s (GitHub Actions). Market values: 21 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-03-11 AVGO results  2027-01-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 mixed, RSI 50.5
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 55 stocks, k 17.0%, median P/E 9.4; cheapest ENGC +115%, AMOC +93%, MASR +88%; dearest MOIN -62%, BTFH -62%, ARAB -76%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 100s (GitHub Actions). 
- **leads**: ok in 188s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); api.nasdaq.com: 29 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 5 needed a retry.

## Since the last desk (2026-12-27, closes as of 2026-12-24)
- EGX sessions to cover: 2026-12-27. Flows still missing for: 2026-12-27 (add each to desk/flows.json, with its links).
- News leads reach back 2 days. Write the sections, stories and stock news across every session since the last desk, not only the latest one; the movers of the sessions in between are under "missed" below.

## What moved (latest close against the one before)
- EGX30 50,716.57 (-0.09%); EGX70 EWI 16,717.40 (+0.26%); USD/EGP 53.96 (-0.05%); Gold 21K 5,630.00 (-0.18%); Brent 88.22 (-2.68%); S&P 500 7,430.93 (+0.71%); Nasdaq 25,187.15 (+0.63%); Bitcoin 47,812.00 (-3.44%)
- Since the last desk's closes (2026-12-24): EGX30 -0.18%; EGX70 EWI +0.98%; USD/EGP -0.06%; Gold 21K +0.00%; Brent -2.68%; S&P 500 +0.71%; Nasdaq +0.63%
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): none.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - AMOC: No clear trend: 10.3% below its 50-day average and 12.5% above the 200-day; RSI 42, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - EFID: In an uptrend: above its 50-day average, which is above the 200-day; RSI 62, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - EFIH: In an uptrend: above its 50-day average, which is above the 200-day; RSI 55, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - SKPC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 49, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - AAPL: No clear trend: 0.0% above its 50-day average and 10.7% above the 200-day; RSI 53, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX SAIB (Societe Arabe Internationale de Banque) +19.8%; EGX ICID (International Company for Investment & Development) +17.3%; EGX SNFC (Sharkia National Food) +10.1%; EGX COSG (Cairo Oils & Soap) +8.6%; EGX DOMT (Arabian Food Industries) +7.0%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-27 (TradingView's previous closes, read during the next session; Mubasher's list refused), 184 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (199)
US: 2026-12-25, 847 companies
US week and month: US companies worth $10bn or more (846)
EGX30 heatmap: 2026-12-27, 31 members
US heatmap: 2026-12-25, 100 members
Market values: 21 of 39 updated

# EGX 2026-12-27
## SAIB +19.8%  Societe Arabe Internationale de Banque
- no headlines found
## ICID +17.3%  International Company for Investment & Development
- Fri 25 Dec | TradingView | International Company for Investment & Development Market Cap – EGX:ICID
  https://www.tradingview.com/symbols/EGX-ICID/financials-market-cap/
  (page: only 56 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SNFC +10.1%  Sharkia National Food
- no headlines found
## COSG +8.6%  Cairo Oils & Soap
- Sun 27 Dec | AD HOC NEWS | Cairo Oils & Soap stock: Qorra raises stake on December 23
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cairo-oils-und-soap-stock-qorra-raises-stake-on-december-23/70703541
  > On December 23, 2026, Mohamed Ayman Kamal El-Din Mohamed Abdel Khalek Qorra bought 8,450,961 Cairo Oils & Soap shares for 13.744 million Egyptian pounds. The disclosure, published by the Egyptian Exchange on December 24, 2026, said his direct holding rose from 3.61 percent to 4.96 percent.
## DOMT +7.0%  Arabian Food Industries
- no headlines found
## RUBX -3.1%  Rubex International for Plastic & Acrylic Manufacturing
- no headlines found
## ELSH -2.9%  El-Shams Housing & Development SA
- no headlines found
## SUGR -2.4%  Delta Sugar
- no headlines found
## MPRC -2.2%  Egyptian Media Production City
- Mon 28 Dec | AD HOC NEWS | Egyptian Media Production City stock: 2027 budget set on December 24
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egyptian-media-production-city-stock-2027-budget-set-on-december-24/70703596
## INEG -2.1%  Integrated Engineering Group
- no headlines found

# US 2026-12-25
## MAAS +18.9%  Maase
- no headlines found
## MSTR +7.3%  Strategy
- Mon 28 Dec | Stock Traders Daily | Price-Driven Insight from (BTCZ) for Rule-Based Strategy
  https://news.stocktradersdaily.com/news_release/15/Price-Driven_Insight_from_BTCZ_for_Rule-Based_Strategy_122826033801_1798447082.html
- Mon 28 Dec | Stock Traders Daily | How MBRX Inc (MBRX) Affects Rotational Strategy Timing
  https://news.stocktradersdaily.com/news_release/43/How_MBRX_Inc_MBRX_Affects_Rotational_Strategy_Timing_122826014002_1798440003.html
- Mon 28 Dec | Stock Traders Daily | (TSLY) Comprehensive Trading Strategy Report (TSLY:CA)
  https://news.stocktradersdaily.com/canada/tsly-comprehensive-trading-strategy-report_20261228_15dd0e
- Mon 28 Dec | Stock Traders Daily | (COST) Trading Strategy and Analysis (COST:CA)
  https://news.stocktradersdaily.com/canada/cost-trading-strategy-and-analysis_20261228_0ef009
## GNRC +6.4%  Generac Holdings
- Sun 27 Dec | Yahoo Finance | Generac (GNRC) Stock May Be 11% Undervalued Following AI Backup Power Demand
  https://finance.yahoo.com/markets/stocks/articles/generac-gnrc-stock-may-11-140645685.html
- Fri 25 Dec | Simply Wall St | Generac (GNRC) Stock May Trade At A Discount Following Its 83% Run
  https://simplywall.st/stocks/us/capital-goods/nyse-gnrc/generac-holdings/news/generac-gnrc-stock-may-trade-at-a-discount-following-its-83
- Fri 25 Dec | 24/7 Wall St. | "The Bulk Power Overhang Is Over": Why Generac Stock Keeps Surging
  https://247wallst.com/investing/2026/12/25/the-bulk-power-overhang-is-over-why-generac-stock-keeps-surging/
- Fri 25 Dec | MEXC | Why Is Generac (GNRC) Stock Up 6%? What the DOE Grid Proposal Means for Data Centers
  https://www.mexc.com/crypto-pulse/article/why-is-generac-gnrc-stock-up-6-what-the-doe-grid-proposal-means-for-data-centers-205113
## TPR +5.8%  Tapestry
- Sun 27 Dec | SNKRDUNK | Maison Margiela Tapestry Patch Cotton T-Shirt "Black"
  https://snkrdunk.com/en/streetwears/975303
- Fri 25 Dec | 재경일보 | Tapestry Shares Advance as Retail Sector Gains Momentum in New York
  https://news.jkn.co.kr/editions/english/post/1196646
- Fri 25 Dec | Yahoo Finance | Wall Street Analysts Believe Tapestry (TPR) Could Rally 26.06%: Here's is How to Trade
  https://finance.yahoo.com/markets/stocks/articles/wall-street-analysts-believe-tapestry-135502896.html
## U +4.1%  Unity Software
- Sun 27 Dec | scanx.trade | Susquehanna initiates Unity Software with positive rating, $72 target
  https://scanx.trade/stock-market-news/companies/susquehanna-initiates-unity-software-positive-rating-72-target/57684422
- Sat 26 Dec | Yahoo Finance | Unity (U) Stock Looks About Right Following Fresh AI Ad Growth News
  https://finance.yahoo.com/markets/stocks/articles/unity-u-stock-looks-following-190534191.html
- Sat 26 Dec | Yahoo Finance | What’s Behind Unity Software (U) Shares Moving Today?
  https://finance.yahoo.com/markets/stocks/articles/behind-unity-software-u-shares-180543893.html
- Sat 26 Dec | Yahoo Finance | Does First GAAP Profit Change The Bull Case For Unity Software (U)?
  https://finance.yahoo.com/markets/stocks/articles/does-first-gaap-profit-change-170824474.html
## SMTC -3.8%  Semtech
- no headlines found
## TSEM -3.7%  Tower Semiconductor
- Sun 27 Dec | BigGo Finance | Tower Bets $4 Billion on Silicon Photonics as AI Data Center Demand Reshapes Foundry Race
  https://finance.biggo.com/news/04e60319-1428-4c0b-be54-28276b432dec
- Sat 26 Dec | Simply Wall St | Tower Semiconductor (TSEM) Shares Dropped, What Is Behind The Fresh Attention?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-tsem/tower-semiconductor/news/tower-semiconductor-tsem-shares-dropped-what-is-behind-the-f
## BEP -3.6%  Brookfield Renewable Partners
- Mon 28 Dec | Yahoo! Finance Canada | Brookfield Renewable Partners Inc. (BEPF-PA) Stock Major Holders - Yahoo Finance
  https://ca.finance.yahoo.com/quote/BEPF-PA/holders/
- Sun 27 Dec | Yahoo! Finance Canada | Brookfield Renewable Partners Inc. (BEPF-PA) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/BEPF-PA/
- Sun 27 Dec | Yahoo Finance Australia | Brookfield Renewable Partners Inc. (BEP) stock price, news, quote and history
  https://au.finance.yahoo.com/quote/BEP/
- Sun 27 Dec | Yahoo! Finance Canada | Brookfield Renewable Partners L.P. (BEP-UN.TO) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/BEP-UN.TO/
## CRDO -2.9%  Credo Technology Group Holding
- Sun 27 Dec | Coingecko | Credo Technology Group Holding Ltd Ordinary Shares • Robinhood Token
  https://www.coingecko.com/en/coins/credo-technology-group-holding-ltd-ordinary-shares-robinhood-token
- Sat 26 Dec | Simply Wall St | Credo Technology Group Holding (CRDO) Dropped, So What Is Driving Attention Now?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-crdo/credo-technology-group-holding/news/credo-technology-group-holding-crdo-dropped-so-what-is-drivi
## TER -2.7%  Teradyne
- Sun 27 Dec | The Cryptonomist | Teradyne stock: closed at $220.35, support at $216.80
  https://en.cryptonomist.ch/2026/12/27/teradyne-stock-closed-support/
- Sat 26 Dec | Simply Wall St | How Investors Are Reacting To Teradyne Stock As Robotics Turns Profitable
  https://simplywall.st/stocks/us/semiconductors/nasdaq-ter/teradyne/news/how-investors-are-reacting-to-teradyne-stock-as-robotics-tur
- Fri 25 Dec | Webull | Teradyne Inc. Stock Falls 2.7%, Underperforms Peers
  https://www.webull.com/news/16150756410147840
- Fri 25 Dec | Quiver Quantitative | Teradyne Slides as Investors Weigh Chip-Sector Pressure and a Recent Target Cut
  https://www.quiverquant.com/news/Teradyne+Slides+as+Investors+Weigh+Chip-Sector+Pressure+and+a+Recent+Target+Cut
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
- Changed since the last run: PHAR -4% -> -3% (low -> medium); FWRY +10% -> -3% (low -> low); VALU new at -53%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): ENGC (P/E 5.1, +115%), AMOC (P/E 4.2, +93%), MASR (P/E 4.6, +88%).
- Notes more than a month old: MASR, EXPA, MFPC, ORHD, EGAL, ABUK, COMI, PHDC, FWRY, ALCN, SWDY, EFIH, BTFH, CLHO, RMDA, JUFO, TMGH, ETEL, HRHO, CANA, MOIN.
- In the ten cheapest or dearest with no note: ENGC, ORWE, EMFD, ARCC, ADIB, PRDC, MTIE, ZMID, AMIA, VALU, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-28. Open each story before using it.
## COMI  (8 leads)
- Sun 27 Dec | بوابة المصرف | تفاصيل عرض CIB Plus على نون.. خصم 20% مرتين لكل عميل
  https://www.almasraf.news/تفاصيل-عرض-cib-plus-على-نون-خصم-20-مرتين-لكل-عمي/
  > أعلن البنك التجاري الدولي CIB إتاحة خصم فوري لعملاء CIB Plus على مشترياتهم من منصة نون، بنسبة 20% وبحد أقصى 400 جنيه للمعاملة الواحدة. ويستمر العرض خلال الفترة من 25 إلى 28 ديسمبر 2026، أو حتى نفاد الكمية، مع إتاحة الاستفادة منه عند استخدام بطاقات CIB Plus للخصم المباشر أو الائتمان.
- Sun 27 Dec | بنكي | بطاقة «ميزة» المدفوعة مقدماً للمرتبات الحكومية​ — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/debit-cards/1726
  > بطاقة «ميزة» المدفوعة مقدماً للمرتبات الحكومية بطاقة مسبقة الدفع بالجنيه المصري، تناسب تخصيص ميزانية للإنفاق، مع مراعاة رسوم السحب والإصدار وحدود الاستخدام المحلي. حد السحب النقدي اليومي المسجل 30,000 جنيه؛ | بطاقة «ميزة» المدفوعة مقدماً للمرتبات الحكومية البنك التجاري الدولي-CIB هذا المنتج | بطاقة تيلدا بنك القاهرة | البطاقة المدفوعة مقدما كريدي أجريكول مصر |
- Sun 27 Dec | بنكي | البنك التجاري الدولي مصر
  https://www.bankygate.com/Keyword/96217
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## TMGH  (2 leads)
- Mon 28 Dec | سي نيوز | فرصة الأسبوع: عروض طلعت مصطفى بمقدم 1.4% وتقسيط يصل إلى 16 عاماً في «ذا سباين»
  https://www.cnewsarab.com/فرصة-الأسبوع-عروض-طلعت-مصطفى-بمقدم-1-4-وت/
  > عروض طلعت مصطفى تتصدر المشهد العقاري هذا الأسبوع بأرقام يصعب تجاهلها: مقدم يبدأ من 1.4 في المئة في مشروع «ذا سباين»، وفترات سداد تصل إلى 16 عاماً، وفي «شرم باي» فيلات بمقدم يبدأ من 2 في المئة وسداد يصل إلى 10 سنوات، وهي أطول مدة تقسيط معروضة في السوق المصرية حتى الآن، وأقل مقدم على ... [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Sun 27 Dec | مجلة أرقام | أيمن زهران ضمن أقوى قادة التسويق بالشرق الأوسط.. استراتيجية تواكب طموحات «طلعت مصطفى»
  https://arqam.news/619529/
  > في سوق عقارية تتجاوز فيه المنافسة حدود المنتج والمساحة والموقع، أصبحت القدرة على بناء وجهة متكاملة وتقديمها للجمهور باعتبارها أسلوب حياة أحد أبرز عناصر التميز.
## ETEL  (5 leads)
- Sun 27 Dec | القاهرة 24 | وفاة والد تامر المهدي الرئيس التنفيذي للشركة المصرية للاتصالات.. وصلاة الجنازة غدًا بالتجمع الخامس
  https://www.cairo24.com/2555118
  > وفاة والد تامر المهدي الرئيس التنفيذي للشركة المصرية للاتصالات.. وصلاة الجنازة غدًا بالتجمع الخامس توفي والد المهندس تامر المهدي، العضو المنتدب والرئيس التنفيذي للشركة المصرية للاتصالات، ومن المقرر إقامة صلاة الجنازة غدًا الاثنين، 28 ديسمبر 2026، عقب صلاة الظهر، بمسجد فاطمة الشربتلي في التجمع الخامس.
- Sun 27 Dec | أهل مصر | «أهل مصر» تنعي والد الرئيس التنفيذي للشركة المصرية للاتصالات
  https://ahlmasrnews.com/news/technology/13513315/أهل-مصر-تنعي-والد-الرئيس-التنفيذي-للشركة-المصرية-للاتصالات
  (page: only 63 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 27 Dec | followict | منصة «FollowICT» تنعى والد المهندس تامر المهدي الرئيس التنفيذي للشركة المصرية للاتصالات
  https://followict.news/منصة-followict-تنعى-والد-المهندس-تامر-المهد/
  > تنعى منصة الاقتصاد الرقمي «FollowICT» ببالغ الحزن والأسى، وفاة والد السيد المهندس/ تامر المهدي، العضو المنتدب والرئيس التنفيذي للشركة المصرية للاتصالات، الذي رحل عن دنيانا تاركًا خلفه سيرةً عطرةً وأثرًا طيبًا لا تمحوه الأيام.
## SWDY  (8 leads)
- Mon 28 Dec | موقع بصراحة الإخباري | قناة السويس والسويدي إليكتريك تتعاونان لتطوير التدريب الفني وتأهيل الكوادر البشرية
  https://besraha.com/296747
  > قناة السويس والسويدي إليكتريك تتعاونان لتطوير التدريب الفني وتأهيل الكوادر البشرية وقع الفريق أسامة ربيع، رئيس هيئة قناة السويس، والمهندس أحمد السويدي، الرئيس التنفيذي لمؤسسة السويدي إليكتريك، مذكرة تفاهم للتعاون في مجالات التدريب الفني والتأهيل المهني وتنمية الكوادر البشرية، وذلك في إطار استراتيجية الهيئة لتطوير المنظومة التعليمية بمراكز التدريب المهني التابعة لها.
- Mon 28 Dec | قناة صدى البلد | قناة السويس تتعاون مع السويدي إليكتريك لإعداد كوادر تواكب التطور التكنولوجي
  https://elbaladtv.net/قناة-السويس-تتعاون-مع-السويدي-إليكتري
  (page: did not load (403))
- Sun 27 Dec | بوابة مولانا | وزيرة الإسكان تبحث مع السويدي فرص الاستثمار في 3 مدن جديدة
  https://mwlana.com/details/555934/
  > بحثت وزيرة الإسكان والمرافق والمجتمعات العمرانية المهندسة راندة المنشاوي مع المهندس أحمد السويدي الرئيس التنفيذي والعضو المنتدب لـ”السويدي إليكتريك” فرصاً استثمارية في ثلاث مدن جديدة ومجالات تعاون مباشرة في البنية التحتية.
## FWRY  (6 leads)
- Mon 28 Dec | اليوم السابع | رجال الأعمال يراهنون على فوري ومصر الجديدة ويتخارجون من بنيان وإم إم جروب
  https://www.youm7.com/story/2026/12/28/رجال-الأعمال-يراهنون-على-فوري-ومصر-الجديدة-ويتخارجون-من-بنيان/7671170
  > شهدت جلسة تداول البورصة المصرية، أمس الأحد، تنفيذ 21 عملية على أسهم الشركات المقيدة، من جانب الداخليين والمساهمين الرئيسيين والمجموعات المرتبطة بهم، تنوعت بين الشراء والبيع، وفقًا لبيانات تعاملات الداخليين المعلنة. 5 ملايين سهم شراء في العربية لإدارة الأصول
- Mon 28 Dec | بنكي | البنك الأهلي المصري ينظم ورشتي عمل لفرق «جيديا» و«فوري» لتعزيز أمان المدفوعات ومواجهة مخاطر الاحتيال
  https://www.bankygate.com/204613
  > نظم قطاع مخاطر نقاط البيع والتجارة الإلكترونية بمجموعة مخاطر التجزئة المصرفية في البنك الأهلي المصري، برئاسة محمد عيسى، ورشتي عمل متخصصتين لفرق العمل بشركتي جيديا (Geidea) وفوري (Fawry)، وذلك في إطار جهود البنك المستمرة لتعزيز الوعي بمخاطر أنشطة التجار لدى شركات ميسري الدفع ومقدمي الخدمات، وترسيخ أمان منظومة المدفوعات الإلكترونية.
- Sun 27 Dec | الاقتصادي نيوز | Aspire Consulting International and Fawry Sign MoU to Support Entrepreneurs and Foster Business Growth in Egypt
  https://eleqtisadenews.com/en/aspire-consulting-international-and-fawry-sign-mou-to-support-entrepreneurs-and-foster-business-growth-in-egypt/
  (page: did not load (403))
## HRHO  (1 leads)
- Mon 28 Dec | AD HOC NEWS | EFG Holding stock: EFG Hermes arranges EGP 5 billion bond issue on December 20, 2026
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/efg-holding-stock-efg-hermes-arranges-egp-5-billion-bond-issue-on-december-20-2026/70703602
  > EFG Holding's investment-banking arm EFG Hermes arranged saib Bank's first bond issue, completed on December 20, 2026, according to Forbes Middle East. The transaction raised 5 billion Egyptian pounds and was structured as a single tranche with a three-year maturity. EFG Hermes expands debt-market role
## CLHO  (2 leads)
- Sun 27 Dec | AD HOC NEWS | Cleopatra Hospitals stock adds Gypto Pharma protocol on December 21, 2026
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospitals-stock-adds-gypto-pharma-protocol-on-december-21-2026/70703570
  > Cleopatra Hospitals Group signed a cooperation protocol with Gypto Pharma on December 21, 2026, according to Al Mal News. The agreement is intended to expand cooperation between Egypt's pharmaceutical industry and private healthcare providers. The protocol covers pharmaceutical products and biological treatment solutions for patients at Cleopatra Hospitals facilities. Cleopatra Hospitals business profile
- Sat 26 Dec | مباشر | مستشفى كليوباترا (CLHO) - الصفقات | مباشر
  https://www.mubasher.info/markets/EGX/stocks/CLHO/time-and-sales
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## JUFO  (3 leads)
- Sun 27 Dec | يلا بيزنس | لماذا يصل سعر الزبادي اليوناني إلى 50 جنيهًا؟.. جهينة تكشف سر ارتفاع تكلفته عن الزبادي التقليدي
  https://yalla.business/article/255964/لماذا-يصل-سعر-الزبادي-اليوناني-إلى-50
  > لماذا يصل سعر الزبادي اليوناني إلى 50 جنيهًا؟.. جهينة تكشف سر ارتفاع تكلفته عن الزبادي التقليدي كشف إبراهيم علي، مدير أول توريد الألبان بشركة جهينة، أن ارتفاع سعر الزبادي اليوناني مقارنة بالتقليدي يرجع إلى زيادة كمية اللبن المستخدمة في إنتاجه، والتي قد تصل إلى خمسة أضعاف الكمية المعتادة.
- Sat 26 Dec | جريدة البورصة | "جهينة" تراهن على التوسع فى قطاع الألبان
  https://alborsaanews.com/2026/12/26/2016225
  > تراهن شركة جهينة للصناعات الغذائية على تعزيز التكامل الرأسي بين الإنتاج الزراعي والحيواني والتصنيع، عبر خطة توسعية تستهدف زيادة الطاقة الإنتاجية وتأمين احتياجات مصانعها من اللبن الخام. وحصلت شركتها التابعة “إنماء للثروة الحيوانية” على تمويل بقيمة 1.73 مليار جنيه من البنك التجاري الدولي، لتطوير مزرعة الواحات البحرية وزيادة أعداد القطيع وإنشاء محلب جديد.
- Sat 26 Dec | TradingView | Juhayna Food Industries Market Cap – EGX:JUFO
  https://www.tradingview.com/symbols/EGX-JUFO/financials-market-cap/
  > Current and historical market cap As of Dec 28, 2026, Juhayna Food Industries market cap is 29.73 B EGP. It moves with the JUFO stock price and the number of shares outstanding — track both below alongside yearly changes to see what drives Juhayna Food Industries valuation.
## ALCN  (5 leads)
- Mon 28 Dec | القاهرة 24 | الإسكندرية لتداول الحاويات تستهدف 7.82 مليار جنيه أرباحًا في 2027
  https://www.cairo24.com/2555212
  > الإسكندرية لتداول الحاويات تستهدف 7.82 مليار جنيه أرباحًا في 2027 اعتمد مجلس إدارة شركة الإسكندرية لتداول الحاويات والبضائع الموازنة التقديرية للعام المالي 2027، مستهدفًا تحقيق صافي ربح بقيمة 7.82 مليار جنيه، وذلك دون احتساب أثر التعويض عن حادث أوناش الرصيف رقمي 12 و13 بمحطة الدخيلة، وفق إفصاح مرسل إلى البورصة المصرية.
- Mon 28 Dec | جريدة حابي | الإسكندرية لتداول الحاويات تستهدف 7.82 مليار جنيه أرباحًا خلال 2027
  https://hapijournal.com/2026/12/28/الإسكندرية-لتداول-الحاويات-تستهدف-7-82-م/
  > الإسكندرية لتداول الحاويات تستهدف 7.82 مليار جنيه أرباحًا خلال 2027 الموازنة التقديرية تستهدف تداول 1.12 مليون حاوية مكافئة وإيرادات نشاط بقيمة 9.65 مليار جنيه
- Mon 28 Dec | عالم المال | «الإسكندرية لتداول الحاويات» تستهدف تداول 1.12 مليون حاوية وتحقيق إيرادات 9.65 مليار جنيه خلال 2027
  https://alamalmal.net/article/946775/«الإسكندرية-لتداول-الحاويات»-تستهدف-تداول-1-12
  > اعتمد مجلس إدارة شركة «الإسكندرية لتداول الحاويات والبضائع» الموازنة التقديرية للشركة عن عام 2027، مستهدفًا تداول نحو 1.12 مليون حاوية مكافئة، وتحقيق إيرادات نشاط جارٍ بقيمة 9.65 مليار جنيه.
## EAST  (1 leads)
- Sun 27 Dec | جريدة الدستور | موقف الونش من مواجهة الزمالك والشرقية للدخان وإنبي في كأس مصر
  https://www.dostor.org/5827007
  (page: did not load (403))
## EFIH  (8 leads)
- Mon 28 Dec | AD HOC NEWS | e-finance stock: EGM call on December 27, 2026 sets January 20 vote
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/e-finance-stock-egm-call-on-december-27-2026-sets-january-20-vote/70703603
  > The Egyptian Exchange reported on December 27, 2026 that e-finance For Digital and Financial Investments had invited stakeholders to an extraordinary general meeting scheduled for January 20, 2027. The Egyptian Exchange notice identifies the company by ISIN EGS743O1C013 and ticker EFIH.CA. The meeting is scheduled for January 20, 2027 at 3:00 p.m.
- Sun 27 Dec | مجلة البوصلة الاقتصادية | اليوم.. نهاية الحق في الحصول على التوزيع النقدي لـ "إي فاينانس"
  https://www.alboslanews.com/أسواق-مال/اليوم-نهاية-الحق-في-الحصول-على-التوزيع-النقدي-لـ-إي-فاينانس-433050
  > نهاية الحق في الحصول على التوزيع النقدي لـ "إي فاينانس" الأحد 27 ديسمبر 2026 -11:26 بنتهي مع ختام جلسة اليوم الأحد نهاية الحق في الحصول على توزيع الكوبون النقدي لشركة إي فاينانس للاستثمارات المالية والرقمية، بواقع 0.11 جنيه للسهم. [Figures on the page: standalone; consolidated; nine months. Check which one each figure is.]
- Sun 27 Dec | بوابة الأهرام | «إي فاينانس» في 2026.. قوة رقمية تدير معاملات تقترب من تريليوني جنيه وتفتح آفاقًا جديدة للاقتصاد المصري
  https://gate.ahram.org.eg/News/6040537.aspx
  (page: did not load (403))
## BQDC  (7 leads)
- Mon 28 Dec | بالبلدي | بالبلدي : سعر اليوان الصيني مقابل الجنيه في بنك القاهرة اليوم الإثنين 28-12-2026
  https://belbalady.net/7742801
  (page read: it never names the company, so probably not about it: skip)
- Mon 28 Dec | فيتو | سعر اليوان الصيني مقابل الجنيه في بنك القاهرة اليوم الإثنين 28-12-2026
  https://www.vetogate.com/5799837
  (same wording as the بالبلدي story above: one source, not two)
- Sun 27 Dec | يلا بيزنس | وديعة بنك القاهرة بعائد 22% لمدة 18 شهرًا.. الحد الأدنى 10 آلاف جنيه وشروط الاستثمار
  https://yalla.business/article/255981/وديعة-بنك-القاهرة-بعائد-22-لمدة-18
  > وديعة بنك القاهرة بعائد 22% لمدة 18 شهرًا.. الحد الأدنى 10 آلاف جنيه وشروط الاستثمار كما تختلف مدتها عن بعض الشهادات الادخارية التي تصل آجالها إلى 10 سنوات. تبلغ نسبة العائد على الوديعة 22% طوال مدة الاستثمار البالغة 18 شهرًا.
## SKPC  (2 leads)
- Mon 28 Dec | أموال الغد | «سيدي كرير للبتروكيماويات» تصرف 50 قرشًا للسهم كوبونًا نقديًا اعتبارًا من 31 ديسمبر
  https://amwalalghad.com/2026/12/28/سيدي-كرير-للبتروكيماويات-تصرف-50-قرشً/
  > حددت شركة «سيدي كرير للبتروكيماويات – سيدبك» يوم 31 ديسمبر 2026 موعدًا لبدء صرف الكوبون النقدي رقم 22 للمساهمين، بقيمة صافية تبلغ 50 قرشًا للسهم، عن السنة المالية المنتهية في 31 ديسمبر 2025.
- Mon 28 Dec | مباشر | اليوم.. نهاية الحق في كوبون "سيدي كرير للبتروكيماويات"
  https://www.mubasher.info/news/21595261/اليوم-نهاية-الحق-في-كوبون-سيدي-كرير-للبتروكيماويات
  (page: only 43 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFID  (8 leads)
- Mon 28 Dec | جريدة البورصة | عمومية “إيديتا” تُقر خفض رأسمالها إلى 416.7 مليون جنيه عبر إعدام أسهم خزينة
  https://alborsaanews.com/2026/12/28/2016496
  > أقرت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية، تخفيض رأس المال المصدر والمدفوع من 418.9 مليون جنيه إلى 416.7 مليون جنيه. وسيتم التخفيض عبر إعدام 11 مليون سهم خزينة بقيمة اسمية 20 قرشًا للسهم. [Figures on the page: unaudited or preliminary; nine months; one quarter. Check which one each figure is.]
- Mon 28 Dec | جريدة حابي | عمومية إيديتا توافق على تخفيض رأس المال المُصدر إلى 416.7 مليون جنيه
  https://hapijournal.com/2026/12/28/عمومية-إيديتا-توافق-على-تخفيض-رأس-الما/
  > عمومية إيديتا توافق على تخفيض رأس المال المُصدر إلى 416.7 مليون جنيه عبر إعدام 11.006 مليون سهم خزينة رنا ممدوح _ وافقت الجمعية العامة غير العادية لشركة إيديتا للصناعات الغذائية، بجلستها المُنعقدة أمس 27 ديسمبر، على تخفيض رأسمال الشركة المُصدر من 418.907 مليون جنيه إلى 416.706 مليون جنيه، عن طريق إعدام أسهم خزينة.
- Mon 28 Dec | آراب فاينانس | إيديتا تخفض رأس مالها 2.2 مليون جنيه وتعتمد قرضا بـ25 مليون دولار من مؤسسة التمويل الدولية
  https://www.arabfinance.com/ar/news/newdetails/إيديتا-تخفض-رأس-مالها-2و2-مليون-جنيه-وتعتمد-قرضا-بـ25-مليون-دولار-من-مؤسسة-التمويل-الدولية
  (page: only 19 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AAPL  (8 leads)
- Mon 28 Dec | TradingView | Apple Beats Nvidia In AI’s Biggest Year — Dan Niles Says AI Stocks Could Hit A ‘Rough’ Patch In Q1 2027 Before The Rebound
  https://www.tradingview.com/news/stocktwits:7207ce6d7094b:0-apple-beats-nvidia-in-ai-s-biggest-year-dan-niles-says-ai-stocks-could-hit-a-rough-patch-in-q1-2027-before-the-rebound/
  > Apple Beats Nvidia In AI’s Biggest Year — Dan Niles Says AI Stocks Could Hit A ‘Rough’ Patch In Q1 2027 Before The Rebound - Apple topped the Magnificent Seven with a 27% YTD gain, while Nvidia lagged.
- Mon 28 Dec | 조선일보 | George Soros Fund Picks Meta Over Apple as AI Investment
  https://www.chosun.com/english/market-money-en/2026/12/28/SNDER52MHVE4NFWGRFSRGIK6OI/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | Simply Wall St | Apple (AAPL) Stock Looks Fully Valued On Cash Flow Alone
  https://simplywall.st/stocks/us/tech/nasdaq-aapl/apple/news/apple-aapl-stock-looks-fully-valued-on-cash-flow-alone
  > has nearly doubled investors' money over the past five years, which raises a simple question for anyone looking at the current US$345.67 share price. Do the cash flows the business is expected to generate actually support where the stock trades today?
## MSFT  (8 leads)
- Mon 28 Dec | Blockchain News | Microsoft (MSFT) Stock Price Prediction: Citi trims target to $650 as MSFT holds above $460 support
  https://blockchain.news/news/20261228-price-prediction-target-msft-citi-trims-to-650-as-msft
  > Price action: firm, but not yet decisive Microsoft closed near $462.26, leaving the stock in a narrow band between immediate support at $460.39 and resistance at $465.00, with stronger resistance at $467.73. The 24-hour range of $465.86 to $461.25 shows a tight tape rather than a clean trend break.
- Mon 28 Dec | Benzinga | Elon Musk’s SpaceX Could Push Microsoft Out of America’s Top 3 Corporate Spenders in 2027, Morgan Stanley Says
  https://www.benzinga.com/markets/equities/26/12/64443835/elon-musks-spacex-could-push-microsoft-out-of-americas-top-3-corporate-spenders-in-2027-morgan-stanley-says
  (page: did not load (403))
- Mon 28 Dec | AD HOC NEWS | Microsoft stock gains 1.50% to EUR 434.63 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/microsoft-stock-gains-1-50-prozent-to-eur-434-63-before-xetra/70704160
  > Microsoft operates across productivity software, intelligent cloud services and personal computing. On Xetra, the stock closed at EUR 428.20 on December 23, 2026. Microsoft business and market context Microsoft stock traded at EUR 434.63 on Lang & Schwarz at 07:52 CET on December 28, 2026, 1.50% above the Xetra close of December 23, 2026.
## NVDA  (8 leads)
- Mon 28 Dec | TradingView | Apple Beats Nvidia In AI’s Biggest Year — Dan Niles Says AI Stocks Could Hit A ‘Rough’ Patch In Q1 2027 Before The Rebound
  https://www.tradingview.com/news/stocktwits:7207ce6d7094b:0-apple-beats-nvidia-in-ai-s-biggest-year-dan-niles-says-ai-stocks-could-hit-a-rough-patch-in-q1-2027-before-the-rebound/
  > Apple Beats Nvidia In AI’s Biggest Year — Dan Niles Says AI Stocks Could Hit A ‘Rough’ Patch In Q1 2027 Before The Rebound - Apple topped the Magnificent Seven with a 27% YTD gain, while Nvidia lagged.
- Mon 28 Dec | Seeking Alpha | Singapore charges Megaspeed in Nvidia chip smuggling probe (NVDA)
  https://seekingalpha.com/news/4686775-singapore-charges-megaspeed-in-nvidia-chip-smuggling-probe
  (page: only 42 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | Simply Wall St | 3 AI Infrastructure Stocks Investors May Prefer as Nvidia Export Risks Grow
  https://simplywall.st/stocks/tw/semiconductors/twse-3711/ase-technology-holding-shares/news/3-ai-infrastructure-stocks-investors-may-prefer-as-nvidia-ex
  > Fresh charges against Megaspeed in Singapore have dragged Nvidia’s export risks into the spotlight and suddenly made AI chip supply chains feel far less predictable. For investors, that kind of shock can shift where capital flows fastest as money looks for businesses less exposed to future clampdowns and better placed to handle tighter rules.
## AMZN  (8 leads)
- Mon 28 Dec | blockchain.news | Amazon (AMZN) Stock Price Prediction: $271.42 tests resistance as Bank of America’s $317 target stays in view
  https://blockchain.news/news/20261228-price-prediction-target-amzn-27142-tests-resistance-as-bank-of
  > What the tape is saying Amazon (AMZN) is trading at $271.42 after a modest 0.80% decline, with the day’s range sitting between $274.23 and $270.92. That keeps the stock near its pivot point at $272.19 and just above immediate support at $270.15, while still below immediate resistance at $273.46 and stronger resistance at $275.50.
- Mon 28 Dec | FlipItMoney | Top Data Center Cable Stock Supplying Google and Amazon to Watch Closely
  https://flipit.money/flips/top-data-center-cable-stock-supplying-google-and-amazon-to-watch-closely
  (page: only 57 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 28 Dec | Trade Brains | Data Centre Cable Stock That Serves Google and Amazon to Keep an Eye On
  https://tradebrains.in/indian-markets/data-centre-cable-stock-that-serves-google-and-amazon-to-keep-an-eye-on-12838104
  > The article outlines the order book and outlook of the company, which is a Mumbai-based Indian manufacturer of electrical conductors, cables, and specialty oils and lubricants, serving customers across more than 140 countries. Apar Industries is an established player in the power transmission and cable industry, with a growing presence in the data centre segment. [Figures on the page: consolidated; first half; one quarter. Check which one each figure is.]
## GOOGL  (8 leads)
- Mon 28 Dec | AD HOC NEWS | Alphabet's Spending Bill Meets a $1 Billion Settlement and a 27x Earnings Test
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/alphabet-s-spending-bill-meets-a-1-billion-settlement-and-a-27x-earnings-test/70704500
  > Alphabet has agreed to pay $1 billion to settle allegations brought by the US Federal Trade Commission, a proposed deal disclosed on 16 December that would also give users a search option without an AI chatbot.
- Mon 28 Dec | Blockchain News | Alphabet (GOOGL) Stock Price Prediction: $287.72 tests a neutral RSI as $291.14 resistance caps the rebound
  https://blockchain.news/news/20261228-price-prediction-googl-28772-tests-a-neutral-rsi-as
  > What the tape is saying Alphabet (Google) (GOOGL) is holding a constructive short-term structure, but the rebound is still being tested. The stock is at $287.72, inside a 24-hour range of $292.34 to $286.71, and just below the pivot at $288.92.
- Mon 28 Dec | The Motley Fool | Alphabet Stock Is Headed for a Losing Year. History Says What Happens to "Magnificent Seven" Stocks After One.
  https://www.fool.com/investing/2026/12/28/alphabet-stock-is-headed-for-a-losing-year-history-says-what-happens-to-magnificent-seven-stocks-after-one/
  > By Daniel Sparks – - In 14 of the 15 rebounds, the stock beat the market. - Eleven of the 15 rebounds came in just two years when the broader market soared. - Alphabet's capital expenditures declined in four of the five years its stock rebounded and increased just 2% in the fifth.
## META  (8 leads)
- Mon 28 Dec | TOKENPOST | KeyBanc Cuts Meta Price Target to $880 and Keeps Overweight Rating
  https://www.tokenpost.com/news/investing/82899
  > KeyBanc Capital Markets analyst Justin Patterson lowered his price target for Meta Platforms (META) to $880 from $905 on Dec. 22, while retaining an Overweight rating on the stock.
- Mon 28 Dec | Blockchain News | Meta Platforms (META) Stock Price Prediction: $726.70 holds above short-term support as KeyBanc trims target to $880
  https://blockchain.news/news/20261228-price-prediction-target-meta-72670-holds-above-short-term-support
  > What happened and why it matters Meta Platforms (META) is modestly lower at $726.70, down 0.65% over the last 24 hours, after trading between $736.22 and $722.85.
- Mon 28 Dec | TIKR.com | OpenAI “Can’t Really Compete With Meta and Google” in Agents or Ads, per Bradley Tusk. That’s Great News for Meta
  https://www.tikr.com/blog/openai-cant-really-compete-with-meta-and-google-in-agents-or-ads-per-bradley-tusk-thats-great-news-for-meta?ref=tikrblog
  > - Tusk Ventures CEO Bradley Tusk said OpenAI can’t really compete with Meta and Alphabet’s Google in consumer agents or ads, and may have to accept a $700 billion valuation instead of $1.25 trillion.
## TSLA  (8 leads)
- Mon 28 Dec | FXLeaders | Tesla Stock Forecast: TSLA Struggles Below $400 as FSD and Sales Improve
  https://www.fxleaders.com/news/2026/12/28/tesla-stock-forecast-tsla-struggles-below-400-as-fsd-and-sales-improve/
  > Tesla Stock Forecast: TSLA Struggles Below $400 as FSD and Sales Improve Tesla (NASDAQ: TSLA) closed at $393.52 on Thursday with -0.13% losses for the day. - Tesla closed at $393.52, experiencing a slight loss of -0.13% for the day, and has struggled to surpass the $400 mark despite a recent rally.
- Mon 28 Dec | Yahoo Finance UK | Where will Tesla stock go in 2027?
  https://uk.finance.yahoo.com/news/where-tesla-stock-2027-073100952.html
  > Tesla (NASDAQ:TSLA) stock may be a fan favourite among growth investors, but 2026 hasn't been kind to the electric vehicle maker. In fact, shares in Tesla have dropped by around 12% since January, lagging the S&P 500 by a wide margin. And could 2027 be a far more exciting year for this business?
- Mon 28 Dec | Gotrade | Tesla Stock (TSLA) Falls 0.1% to $393.52 (Dec 24)
  https://www.heygotrade.com/en/news/tesla-tsla-stock-news-december-25-2026/
  > AI-powered contentSome parts of this article are powered by AI. - Tesla (TSLA) closed at $393.52 on December 24, 2026, down 0.13% in a shortened session. - Tesla trailed QQQ (Nasdaq-100 ETF) by 0.66 percentage points, while Rivian and NIO rose. [Figures on the page: nine months; one quarter. Check which one each figure is.]
## JPM  (8 leads)
- Mon 28 Dec | AD HOC NEWS | JPMorgan Chase stock at EUR 291.43, up 1.00%
  https://www.ad-hoc-news.de/boerse/news/vorboerse/jpmorgan-chase-stock-at-eur-291-43-up-1-00-prozent/70704154
  > JPMorgan Chase operates across investment banking, consumer finance, commercial banking, payments and asset management. On Xetra, the stock closed at EUR 288.55 on December 23, 2026. - JPMorganChase will release fourth-quarter and full-year 2026 results on January 14, 2027. - The earnings call is scheduled for 8:30 a.m. ET on January 14, 2027.
- Mon 28 Dec | Gotrade | S&P 500 Forecast January 2027, JPMorgan and UBS Cut Targets
  https://www.heygotrade.com/en/news/sp-500-forecast-january-2027/
  (page read: it never names the company, so probably not about it: skip)
- Mon 28 Dec | Business Today | Cyient DLM investors in a fix: JPMorgan's five concerns post management's revised guidance
  https://www.businesstoday.in/markets/stocks/story/cyient-dlm-investors-in-a-fix-jpmorgans-five-concerns-post-managements-revised-guidance-575855-2026-12-28
  > Shares of Cyient DLM Ltd are facing heightened earnings concerns after JPMorgan significantly reduced its financial estimates for the company, citing raw material shortages, supply-chain constraints and a slower-than-expected recovery in revenue realisation. The stock is down 20% in the current session.
## XOM  (8 leads)
- Mon 28 Dec | The Globe and Mail | Zacks Industry Outlook Highlights ExxonMobil, Chevron, BP and Shell
  https://www.theglobeandmail.com/investing/markets/stocks/CVX/pressreleases/9450151/zacks-industry-outlook-highlights-exxonmobil-chevron-bp-and-shell/
  > Zacks Industry Outlook Highlights ExxonMobil, Chevron, BP and Shell Chicago, IL – December 28, 2026 – Today, Zacks Equity Research discusses ExxonMobil Holdings Corp. Due to their integrated business model, ExxonMobil Holdings Corp., Chevron Corp., BP plc and Shell plc are well-positioned to make the most of the promising business environment.
- Mon 28 Dec | Kalkine Media | Exxon Mobil (NYSE:XOM) Leads Oil Majors As Refining Muscle Offsets Softer Crude
  https://kalkinemedia.com/us/stocks/oil-gas/exxon-mobil-nysexom-leads-oil-majors-as-refining-muscle-offsets-softer-crude
  > Exxon Mobil NYSE:XOM ( 160.04 USD ) Energy ExxonMobil Holdings Corporation (NYSE:XOM) 160.04 USD Price as at 24 Dec 2026, 10:02 am PST is the largest oil and gas company on major exchanges by market value, followed by Chevron, Shell, TotalEnergies and ConocoPhillips, as refining helped offset softer crude.
- Mon 28 Dec | Polymerupdate | Petrochemical News - ExxonMobil plans US$1.9 billion expansion at Beaumont refinery
  https://www.polymerupdate.com/News/Details/1527218
  > ExxonMobil plans to invest US$1.9 billion in expanding its existing Beaumont refinery in Southeast Texas, marking another major investment in the US refining sector aimed at strengthening its capacity to produce diesel and other high-value petroleum products.
## AVGO  (8 leads)
- Mon 28 Dec | The Motley Fool | Broadcom Stock Is Headed for Another Winning Fourth Quarter. History Says What Tends to Happen After New Year's.
  https://www.fool.com/investing/2026/12/28/broadcom-stock-is-headed-for-another-winning-fourth-quarter-history-says-what-tends-to-happen-after-new-year-s/
  > By Daniel Sparks – - Broadcom stock has gained about 26% since the company reported earnings on Dec. - In each of the last 13 first quarters, Broadcom stock moved in the same direction as the S&P 500. Just before Broadcom (AVGO -0.32%) reported earnings after market close on Dec.
- Mon 28 Dec | Blockchain News | Broadcom (AVGO) Stock Price Prediction: $392.26 tests support as analysts split between $502 average and $690 upside calls
  https://blockchain.news/news/20261228-price-prediction-avgo-39226-tests-support-as-analysts-split
  > AVGO is pulling back, but the structure is still constructive Broadcom (AVGO) is trading at $392.26 after a 1.65% decline, inside a $401.61 to $389.76 daily range. That leaves the stock below its $394.54 pivot and just above immediate support at $387.48, so the next move matters more than the day’s small loss.
- Mon 28 Dec | AD HOC NEWS | Broadcom stock EUR 365.88, down 1.21% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/broadcom-stock-eur-365-88-down-1-21-prozent-before-xetra/70704400
  > Broadcom develops semiconductor and infrastructure software solutions for technology markets. On Xetra, the stock closed at EUR 370.35 on December 23, 2026. - Broadcom combines semiconductor solutions with infrastructure software.
## BRK.B  (8 leads)
- Mon 28 Dec | The Motley Fool | Inflation Is Heating Up Again. Here's What History Says Warren Buffett Would Recommend to Investors Right Now.
  https://www.fool.com/investing/2026/12/28/inflation-is-heating-up-again-heres-what-history-says-warren-buffett-would-recommend-to-investors-right-now/
  > By Ben Gran – - Higher inflation (and higher interest rates) could be bad news for the stock market in 2027. - Warren Buffett didn't over-react to short-term changes in the economy; instead, he recommended investing consistently in the S&P 500.
- Mon 28 Dec | AD HOC NEWS | Berkshire Hathaway stock gains 0.31% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/berkshire-hathaway-stock-gains-0-31-prozent-before-xetra/70704379
  > Berkshire Hathaway's official website links investors with its operating companies and annual and interim reports. On Xetra, the stock closed at EUR 551.00 on December 23, 2026. - Berkshire Hathaway provides links to its operating companies and annual and interim reports.
- Mon 28 Dec | Celebrity Net Worth | These Lucky Entrepreneurs Became Billionaires By Selling Their Companies To Warren Buffett
  https://www.celebritynetworth.com/articles/billionaire-news/these-lucky-entrepreneurs-became-billionaires-by-selling-their-companies-to-warren-buffett/
  (page: did not load (403))
## WMT  (8 leads)
- Mon 28 Dec | AD HOC NEWS | Walmart stock at EUR 117.72, up 1.89% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-at-eur-117-72-up-1-89-prozent-before-xetra/70704355
  > Walmart operates an omnichannel retail business spanning stores, websites and mobile devices. On Xetra, the stock closed at EUR 115.54 on December 23, 2026. Walmart stock before Xetra - The next scheduled dividend payment is set for January 4, 2027.
- Mon 28 Dec | Simply Wall St | Walmart (WMT) Is Under FTC Investigation Over Personalized Pricing
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-wmt/walmart/news/walmart-wmt-is-under-ftc-investigation-over-personalized-pri
  > - The FTC opened a formal investigation into Walmart (NasdaqGS:WMT) over its use of personalized pricing technology and consumer data practices. - Regulators are assessing whether Walmart’s individualized prices rely on sensitive shopper information and if disclosures to customers are adequate.
- Sun 27 Dec | FourWeekMBA | Retail Stocks 2026: Target +62%, Walmart +12%, Dick’s -36%
  https://fourweekmba.com/best-worst-retail-stocks-2026/
  (page: did not load (403))
## V  (8 leads)
- Mon 28 Dec | Borsatek | Visa hissesi 447 dolarla rekor kırdı
  https://www.borsatek.com/en/visa-hissesi-rekor-degerleme/
  > Visa shares rose 1.51% on Thursday, December 24, 2026, closing at a record level of $447.41 and sparking a new debate. Before 2026 comes to an end, the year-to-date return reached 27.6%. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Mon 28 Dec | Investor's Business Daily | Dow Jones Futures Fall: Trump Says This Is Our 'Most Dangerous Enemy'; Amazon, SpaceX, Visa Near Buy Points
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-bullish-move-into-christmas-amazon-spacex-visa-near-buy-points/
  (page read: it never names the company, so probably not about it: skip)
- Sun 27 Dec | Yahoo Finance | Mastercard Just Raised Its Quarterly Dividend to $1 but Visa Is Growing Its Payout Faster
  https://finance.yahoo.com/markets/stocks/articles/mastercard-just-raised-quarterly-dividend-140731715.html
  > - Visa beats Mastercard for retirement income: it raised its dividend 16% versus Mastercard's 15%, despite Mastercard's bigger $1 quarterly payout. - Visa yields 0.63% to Mastercard's 0.52% at nearly identical valuations, so its higher starting income costs investors nothing extra.
## ORCL  (8 leads)
- Mon 28 Dec | blockchain.news | Oracle (ORCL) Stock Price Prediction: $115.65 tests support after strong Q2 cloud growth and a $42 billion contract haul
  https://blockchain.news/news/20261228-price-prediction-orcl-11565-tests-support-after-strong-q2
  > What the Q2 report changed Oracle’s latest quarter was strong on the operating line. On December 14, 2026, the company said Q2 total revenue rose 38% year over year to $22.1 billion, cloud revenue rose 80% to $14.3 billion, and cloud infrastructure revenue jumped 146% to $10.0 billion.
- Mon 28 Dec | AD HOC NEWS | Oracle stock EUR 108.25, down 1.27% before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/oracle-stock-eur-108-25-down-1-27-prozent-before-xetra/70704403
  > Oracle provides cloud infrastructure, database technology and enterprise applications to businesses worldwide. On Xetra, the stock closed at EUR 109.64 on December 23, 2026. Oracle's Cloud and Software Business - Oracle supplies cloud infrastructure, database technology and enterprise applications to businesses worldwide.
- Mon 28 Dec | Borsatek | Oracle CDS primi 420 baz puanı aşarak rekor kırdı
  https://www.borsatek.com/en/oracle-cds-primi-rekor/
  > Oracle’s 5-year credit default swap (CDS) premium broke a record by exceeding 420 basis points for the first time in December 2026. While rising borrowing for artificial intelligence investments creates stress in credit markets, the company’s negative cash flow, data center projects in the Gulf, and new cloud customers are on investors’ agendas. [Figures on the page: unaudited or preliminary; first half; one quarter. Check which one each figure is.]
## COST  (8 leads)
- Mon 28 Dec | cwibc.co.id | Costco Cardholders Face December 31 Rewards Deadline
  https://cwibc.co.id/en/costco-card-rewards-deadline
  > Costco Cardholders Face December 31 Rewards Deadline Costco Anywhere Visa cardholders have until December 31, 2026, to redeem reward certificates issued in February, with unused certificates losing all monetary value after the deadline. Costco warehouses, including locations in Puerto Rico, according to Citi.
- Mon 28 Dec | cwibc.co.id | Costco Sets December 31 Deadline for 2026 Credit Card Rewards
  https://cwibc.co.id/en/costco-credit-card-reward-deadline
  > Costco Sets December 31 Deadline for 2026 Credit Card Rewards Millions of Costco credit card customers have until December 31, 2026, to redeem their accumulated cash back rewards at participating warehouses across the United States.
- Mon 28 Dec | Borsatek | Costco Wholesale vergi iadesiyle fiyatları düşürüyor
  https://www.borsatek.com/en/costco-wholesale-vergi-iadesi-fiyat-indirimi/
  > Costco Wholesale, is channeling customs duty refunds totaling $489 million into price cuts on selected products. According to a Richmond Fed analysis, the U.S. retail giant is following a path that only about 16 percent of companies have implemented or plan to follow.
## NFLX  (8 leads)
- Mon 28 Dec | TipRanks | Michael Burry Drops a Christmas Warning on Netflix While Backing Broadcom over Nvidia
  https://www.tipranks.com/news/michael-burry-drops-a-christmas-warning-on-netflix-while-backing-broadcom-over-nvidia
  (page: did not load (403))
- Sun 27 Dec | FinanceFeeds | Netflix’s NFL Christmas Is Over. The Week 18 Finale Is Next, and the Deal Now Runs to 2029-30
  https://financefeeds.com/netflixs-nfl-christmas-is-over-the-week-18-finale-is-next-and-the-deal-now-runs-to-2029-30/
  > No NFL games are being streamed live on Netflix today, Sunday, December 27. After broadcasting two Christmas Day matchups, Netflix has handed regular Sunday football coverage back to the league’s traditional broadcasting partners, with CBS, Fox and NBC carrying today’s games in the United States.
- Sun 27 Dec | Foreign Policy Journal | Netflix (NASDAQ: NFLX) Premium Subscribers Still See Ads During NFL Games Despite Paying $324 A Year
  https://www.foreignpolicyjournal.com/2026/12/27/netflix-nasdaq-nflx-premium-subscribers-still-see-ads-during-nfl-games-despite-paying-324-a-year/
  > Even the most expensive Netflix (NASDAQ: NFLX) subscription plan does not shield customers from advertising when live sports are on the screen.
## INTC  (8 leads)
- Mon 28 Dec | blockchain.news | Intel (INTC) Stock Price Prediction: $55.31 slips below short-term averages as GF Securities trims target to $103
  https://blockchain.news/news/20261228-price-prediction-target-intc-5531-slips-below-short-term-averages
  > What the tape is saying now Intel (INTC) is under pressure at $55.31, and the near-term setup has weakened as price trades beneath the 7-day, 20-day, and 50-day moving averages.
- Mon 28 Dec | Univest | AI Chip Stocks Today: Nvidia, AMD, Intel in Focus on Cyber Fears
  https://univest.in/blogs/ai-chip-stocks-nvidia-amd-intel-broadcom-marvell-in-focus-ai-cyberattack-reports-28-december-2026
  > AI Chip Stocks in Focus on 28 December 2026: Why Nvidia, AMD, Intel, Broadcom and Marvell Stay on Watch as AI-Related Cyberattack Reports Surface Updated: 28 Dec 2026 • 11:05 am I could not find the 28 December report itself, so the cyberattack link rests on the headline and on earlier reports.
- Mon 28 Dec | Livemint | US markets today: Why Nvidia, AMD, Intel and other AI chip stocks will remain in focus amid AI-related cyberattacks buzz
  https://www.livemint.com/market/stock-market-news/us-markets-today-why-nvidia-amd-intel-and-other-ai-chip-stocks-will-remain-in-focus-amid-ai-related-cyberattacks-buzz-11798426227795.html
  > US markets today: AI chip stocks like Nvidia, AMD, Intel, Broadcom and Marvell Technology are likely to remain in focus on Monday, December 28, as reports of AI-assisted cyberattacks across Asia raise fresh questions about the growing cybersecurity risks associated with artificial intelligence.
## LLY  (8 leads)
- Mon 28 Dec | Yahoo Finance | The Zacks Analyst Blog Highlights Eli Lilly, AbbVie, Amgen, Biogen and Gilead
  https://finance.yahoo.com/healthcare/articles/zacks-analyst-blog-highlights-eli-061400376.html
  > Chicago, IL – December 28, 2026 – Zacks.com announces the list of stocks featured in the Analyst Blog. Every day the Zacks Equity Research analysts discuss the latest news and events impacting stocks and the financial markets.
- Mon 28 Dec | 더파마뉴스 | Lilly’s oral obesity drug Foundayo approved in Japan
  https://thepharmanews.net/en/article/rilli-meongneun-bimannyak-paundayo-ilbon-heoga
  (page: did not load (429))
- Mon 28 Dec | Stocktwits | Beyond Obesity: How Eli Lilly’s $30B-Plus Acquisition Spree Is Reshaping Its Drug Pipeline
  https://stocktwits.com/news-articles/markets/equity/beyond-obesity-how-eli-lilly-30-b-plus-acquisition-spree-is-reshaping-its-drug-pipeline/cNdlRLzRaJ8
  > Eli Lilly (LLY) went on an acquisition spree in 2026, investing nearly $34 billion to expand its pipeline across oncology, neuroscience, immunology and infectious diseases, even as the weight-loss treatment business continued to expand. LLY shares were up more than 1% at the time of writing.
Read 95 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, ORAS, ABUK, MFPC, EMFD, EGAL, AMOC.
