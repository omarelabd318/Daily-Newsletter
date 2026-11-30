# Desk brief, Monday, November 30, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 27s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-11-27 (23.81); Treasury yields to 2026-11-27 (10-year 4.94%).
- **valuation**: ok in 24s (GitHub Actions). LLY: $1.31tn, P/E (last 12 months) 43.6, Forecast P/E (fiscal 2026) 39.0 (the four quarters to Sep 2026)
- **movers**: ok in 20s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 235s (GitHub Actions). 2027-02-10 LLY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 47.5
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 52 stocks, k 16.6%, median P/E 9.7; cheapest AMOC +103%, MASR +68%, ORWE +62%; dearest ARAB -67%, LCSW -69%, BTFH -70%
- **views**: ok in 0s (GitHub Actions). 2026-11-26-dollar-below-56-50: open -> on track
- **results**: ok in 52s (GitHub Actions). 
- **news**: ok in 140s (GitHub Actions). 
- **leads**: ok in 76s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 2 failed, 28 needed a retry (stock_news.py).

## What moved (latest close against the one before)
- EGX30 50,747.00 (+0.87%); EGX70 EWI 17,364.40 (+2.83%); USD/EGP 54.69 (-0.41%); Gold 21K 5,810.00 (-0.17%); Brent 90.84 (-4.82%); S&P 500 7,297.49 (+1.60%); Nasdaq 24,129.50 (+2.31%); Bitcoin 59,606.00 (+0.16%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): INTC +5.4%, TSLA +5.2%, AMZN +4.0%, AVGO +3.8%, ORCL +3.1%, META +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - EFIH: In an uptrend: above its 50-day average, which is above the 200-day; RSI 53, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - AAPL: In an uptrend: above its 50-day average, which is above the 200-day; RSI 60, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - INTC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 40, neither stretched nor washed out; the 50-day average crossed below the 200-day today.
    - META: No clear trend: 6.3% below its 50-day average and 0.3% above the 200-day; RSI 50, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - NFLX: In a downtrend: below its 50-day average, which is below the 200-day; RSI 45, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - NVDA: In a downtrend: below its 50-day average, which is below the 200-day; RSI 38, neither stretched nor washed out; the 50-day average crossed below the 200-day today.
    - TSLA: Turning up: above both its 50-day average (5.9% over) and its 200-day (5.0% over), though the 50-day is still below the 200-day; RSI 56, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - WMT: Turning up: above both its 50-day average (12.2% over) and its 200-day (11.7% over), though the 50-day is still below the 200-day; RSI 72, stretched after a run: above 70; momentum turned up 1 sessions ago (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX AREH (Egyptian Real Estate Group) +19.8%; EGX AJWA (Ajwa for Food Industries Co. Egypt) +11.9%; EGX UNIT (United Housing Construction SA) +10.9%; EGX OBRI (El Obour Real Estate Investment) +10.5%; EGX ISMA (Ismailia Misr Poultry) +9.2%; EGX CPME (Catalyst Partners Middle East) -6.8%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-11-29 (TradingView's closes; Mubasher's list refused), 192 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (203)
US: 2026-11-27, 840 companies
US week and month: US companies worth $10bn or more (840)
EGX30 heatmap: 2026-11-29, 31 members
US heatmap: 2026-11-27, 100 members
Market values: 39 of 39 updated

# EGX 2026-11-29
## AREH +19.8%  Egyptian Real Estate Group
- no headlines found
## AJWA +11.9%  Ajwa for Food Industries Co. Egypt
- no headlines found
## UNIT +10.9%  United Housing Construction SA
- no headlines found
## OBRI +10.5%  El Obour Real Estate Investment
- no headlines found
## ISMA +9.2%  Ismailia Misr Poultry
- no headlines found
## CPME -6.8%  Catalyst Partners Middle East
- no headlines found
## RKAZ -4.6%  REKAZ Financial Holding
- no headlines found
## VERT -4.2%  Vertika for Industry & Trade
- no headlines found
## CRST -3.6%  Creast mark For Contracting
- no headlines found
## UBEE -3.3%  United Bank
- Mon 30 Nov | Investify | UBL Financial Results & Fundamentals - United Bank Ltd
  https://www.investify.pk/company/UBL/fundamentals
- Sat 28 Nov | Investify | UBL Stock Discussion and Investor Sentiment - United Bank Ltd
  https://www.investify.pk/company/UBL/discussion

# US 2026-11-27
## XP +18.1%  XP
- Mon 30 Nov | Yahoo Finance UK | XP Nov 2026 14.000 call (XP261127C00014000) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/XP261127C00014000/
- Sun 29 Nov | Yahoo Finance Australia | XP Dec 2026 15.500 put (XP261224P00015500) interactive stock chart
  https://au.finance.yahoo.com/quote/XP261224P00015500/chart/
- Sun 29 Nov | Yahoo Finance Singapore | XP Dec 2026 39.000 put (XP261204P00039000) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/XP261204P00039000/
- Sun 29 Nov | Yahoo Finance Singapore | XP Dec 2026 34.500 put (XP261204P00034500) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/XP261204P00034500/
## SNDK +16.0%  Sandisk
- Mon 30 Nov | FinanceFeeds | Sandisk Stock $85.36: Seoul Memory Rally Before UBS Talk
  https://financefeeds.com/sandisk-sndk-stock-85-monday-seoul-memory-rally-before-ubs-talk-bull-94-bear-73/
- Mon 30 Nov | Gotrade | Sandisk Stock (SNDK) Rises 16.0% as Memory Stocks Rebound (Nov 27)
  https://www.heygotrade.com/en/news/sandisk-sndk-stock-news-november-30-2026/
- Mon 30 Nov | TipRanks | Why Micron and Sandisk Stocks Keep Climbing Overnight After Friday’s Rally — and Which Has More Upside Ahead
  https://www.tipranks.com/news/why-micron-and-sandisk-stocks-keep-climbing-overnight-after-fridays-rally-and-which-has-more-upside-ahead
- Sun 29 Nov | Yahoo Finance | Sandisk Just Did Its 8-for-1 Stock Split. Now Is the Time to Buy.
  https://finance.yahoo.com/markets/stocks/articles/sandisk-just-did-8-1-203902291.html
## COHR +14.1%  Coherent
- Mon 30 Nov | Investing.com South Africa | Form 4 Coherent Inc: Robert P. Beard (Chief Strategy & Legal Officer) For: 9 September By Investing.com
  https://za.investing.com/news/stock-market-news/form-4-coherent-inc-robert-p-beard-chief-strategy--legal-officer-for-9-september-93CH-4600170?utm_source=flipboard&utm_content=topic/businessplanning
- Sun 29 Nov | Investing.com | Coherent legal chief sells $154,660 in company stock
  https://www.investing.com/news/insider-trading-news/coherent-legal-chief-sells-154660-in-company-stock-93CH-5054667
- Sun 29 Nov | Simply Wall St | Why Coherent Stock Is In Focus As AI Optics Demand Grows
  https://simplywall.st/stocks/us/tech/nyse-cohr/coherent/news/why-coherent-stock-is-in-focus-as-ai-optics-demand-grows
- Sat 28 Nov | Yahoo Finance Singapore | Coherent Corp. (COHR) stock price, news, quote and history
  https://sg.finance.yahoo.com/quote/COHR/
## ANT +11.0%  Anthropic, PBC
- Sun 29 Nov | Yahoo Finance UK | Anthropic, PBC (1ANT.SG) stock major holders
  https://uk.finance.yahoo.com/quote/1ANT.SG/holders/
- Sun 29 Nov | Yahoo Finance UK | Anthropic, PBC (1ANT.DU) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/1ANT.DU/
- Sun 29 Nov | Yahoo Finance UK | Anthropic, PBC (1ANT.HM) stock major holders
  https://uk.finance.yahoo.com/quote/1ANT.HM/holders/
- Fri 27 Nov | FinancialContent | Anthropic, PBC - Class A Common Stock (Nasdaq:ANT) Stock Quote
  https://markets.financialcontent.com/stocks/quote?Symbol=NQ:ANT
## ALAB +8.7%  Astera Labs
- Sun 29 Nov | Simply Wall St | Astera Labs (ALAB) Expands Hyve Partnership, Is The Pullback A Valuation Opportunity?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-alab/astera-labs/news/astera-labs-alab-expands-hyve-partnership-is-the-pullback-a/amp
- Sat 28 Nov | MarketBeat | 1,242,311 Astera Labs, Inc. $ALAB Shares Acquired by Atreides Management LP
  https://www.marketbeat.com/instant-alerts/filing-1242311-astera-labs-inc-alab-shares-acquired-by-atreides-management-lp-2026-11-28/
- Fri 27 Nov | MarketBeat | Astera Labs (NASDAQ:ALAB) Shares Climb 7.6% - Still a Buy?
  https://www.marketbeat.com/instant-alerts/price-astera-labs-nasdaq-alab-shares-climb-76-still-a-buy-2026-11-27/
- Fri 27 Nov | Benzinga | Astera Labs Inc (ALAB) Stock Price, Quote, News & History
  https://www.benzinga.com/quote/ALAB
## WSO.B -5.4%  Watsco
- Fri 27 Nov | StockInvest.us | Watsco Stock Price Forecast. Should You Buy WSO?
  https://stockinvest.us/stock/WSO
## VRTX -5.2%  Vertex Pharmaceuticals Incorporated
- Sat 28 Nov | Quantisnow | Vertex loses $7.5 billion of market value after the FDA extends review of its kidney drug
  https://www.quantisnow.com/articles/vertex-falls-5-2-after-fda-delays-povetacicept-decision-by-up-to-three-months
- Fri 27 Nov | StockInvest.us | Vertex Pharmaceuticals Stock Price Forecast. Should You Buy VRTX?
  https://stockinvest.us/stock/VRTX
- Fri 27 Nov | Blockonomi | Vertex Pharma (VRTX) Stock: Falls 5% as FDA Delays Kidney Drug Approval Decision
  https://blockonomi.com/vertex-pharma-vrtx-stock-falls-5-as-fda-delays-kidney-drug-approval-decision/
- Fri 27 Nov | Reuters | Vertex Pharma falls after FDA extends review of kidney disease drug
  https://www.reuters.com/legal/litigation/vertex-pharma-falls-after-fda-extends-review-kidney-disease-drug-2026-11-27/
## FRHC -3.7%  Freedom Holding
- Sun 29 Nov | CoinMarketCap | Freedom Holding Corp (Derivatives) price today, FRHC to USD live price, marketcap and chart
  https://coinmarketcap.com/currencies/freedom-holding-corp-derivatives/
- Sat 28 Nov | MarketBeat | Freedom (NASDAQ:FRHC) Shares Break Below Fifty Day Moving Average - What's Next?
  https://www.marketbeat.com/instant-alerts/price-freedom-nasdaq-frhc-shares-break-below-fifty-day-moving-average-whats-next-2026-11-28/
- Sat 28 Nov | GuruFocus | Is Freedom Holding Corp (FRHC) a Bargain After 3.7% Drop? GF Val
  https://www.gurufocus.com/news/9229143/is-freedom-holding-corp-frhc-a-bargain-after-37-drop-gf-value-says-undervalued
- Fri 27 Nov | StockInvest.us | Freedom Holding (nv) Stock Price Forecast. Should You Buy FRHC?
  https://stockinvest.us/stock/FRHC
## BSP -2.7%  Bending Spoons S.p.A
- Sun 29 Nov | MarketBeat | Bending Spoons S.p.A. (NASDAQ:BSP) Stock Rated "Hold" by Sell-Side Brokerages
  https://www.marketbeat.com/instant-alerts/consensus-bending-spoons-spa-nasdaq-bsp-stock-rated-hold-by-sell-side-brokerages-2026-11-29/
- Sun 29 Nov | Yahoo Finance UK | Bending Spoons SpA (9B60.DU) interactive stock chart
  https://uk.finance.yahoo.com/quote/9B60.DU/chart/
- Sun 29 Nov | Yahoo Finance UK | Bending Spoons SpA (9B60.DU) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/9B60.DU/
- Fri 27 Nov | MarketBeat | Bending Spoons (NASDAQ:BSP) Stock Falls 4.4% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-bending-spoons-nasdaq-bsp-stock-falls-44-time-to-sell-2026-11-27/
## SJM -2.5%  J.M. Smucker
- Fri 27 Nov | MarketWatch | J.M. Smucker Co. stock underperforms Friday when compared to competitors
  https://www.marketwatch.com/data-news/j-m-smucker-co-stock-underperforms-friday-when-compared-to-competitors-941d16b5-649c1c7ec6f2
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-11-30 CLHO results (expected)
- 2026-11-30 EFIH results (expected)  <- write its preview
- 2026-11-30 JUFO results (expected)
- 2026-12-02 ALCN results (expected)  <- write its preview
- 2026-12-02 EGAL results (expected)  <- write its preview
- 2026-12-02 EMFD results (expected)  <- write its preview
- 2026-12-02 NVDA dividend
- 2026-12-02 SKPC results (expected)  <- write its preview
- 2026-12-07 GOOGL dividend

## Views
- due 2026-11-30: Telecom Egypt holds its ground into MSCI's November 30 inclusion (on track)
- due 2026-11-30: Gas rationing keeps fertilizer stocks under pressure through November (on track)
    2026-11-26-dollar-below-56-50: open -> on track

## Fair value
- Changed since the last run: ORHD +31% -> +27% (high -> medium); SCEM +18% -> +17% (high -> medium); GBCO +20% -> +3% (medium -> high).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.5, +103%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, MCQE, EAST, ADIB, MHOT, MTIE, RAYA, AMIA, BINV.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-11-30. Open each story before using it.
## COMI  (8 leads)
- Mon 30 Nov | بالبلدي | الدولار ثابت صباح الاثنين: 54.57 جنيه في الأهلي ومصر والتجاري الدولي
  https://belbalady.net/7720562
  > الدولار ثابت أمام الجنيه صباح الاثنين 30 نوفمبر 2026. في البنك الأهلي وبنك مصر والبنك التجاري الدولي يُشترى بـ54.57 جنيه ويُباع بـ54.67، وهي نفس أرقام ختام تعاملات الأمس. وهذا بحد ذاته خبر، لأن الدولار كان قد صعد قرابة جنيه كامل مقارنة بمستوى 19 نوفمبر، ثم هدأ في آخر يومين.
- Mon 30 Nov | بنكي | الوديعة السنوية — البنك التجاري الدولي-CIB
  https://www.bankygate.com/products/deposits/192
  > من 16% إلى 17% - عايز دخل شهري - 5,000 ج.م فأكثر16.25% - 5,000 ج.م فأكثر16.5% - 5,000 ج.م فأكثر16.75% - 5,000 ج.م فأكثر17% - 5,000 ج.م فأكثر16% وديعة السنة هي الأكثر جاذبية في هذا الجدول، خاصة مع وصول العائد إلى 17% لفئة Private وصرفه شهريًا.
- Sun 29 Nov | التعمير | البنك التجاري الدولي CIB يحصد جائزة «أفضل بنك في مصر» ضمن جوائز القيادة المالية بالأسواق الناشئة 2026
  https://eltaameer.com/archives/487600
  > حصد البنك التجاري الدولي – مصر (CIB) جائزة «أفضل بنك في مصر» ضمن جوائز القيادة المالية بالأسواق الناشئة لعام 2026، التي تنظمها مؤسسة «إنتلي نيوز» (IntelliNews)، تقديرًا للأداء المالي القوي الذي حققه البنك خلال عام 2025، مدعومًا بنمو الأرباح وتعزيز كفاءة التشغيل، إلى جانب الانضباط في إدارة المخاطر والتكاليف.
## TMGH  (8 leads)
- Mon 30 Nov | صدى البلد | المالية والضرائب يكرمان طلعت مصطفى كأول شركة مصرية تحصل على كارت التميز الضريبي
  https://www.elbalad.news/7199669
  > حصدت مجموعة طلعت مصطفى المركز الأول ضمن فئة كبار الممولين، متصدرة قائمة الشركات والمؤسسات العاملة في السوق المصرية، كما حصلت على «كارت التميز»، لتصبح أول شركة في مصر تنال هذا التكريم، تقديرًا لالتزامها الضريبي الطوعي وحرصها على الوفاء الكامل بمسؤولياتها والتزاماتها الضريبية.
- Sun 29 Nov | مانكيش نت | تكريم طلعت مصطفى في مؤتمر شكرا 2 يؤكد التزام المجموعة الضريبي
  https://mangish.net/تكريم-طلعت-مصطفى-في-مؤتمر-شكرا-2-يؤكد-ال/
  > أعرب الدكتور طارق النجار، نائب الرئيس التنفيذي لشركة طلعت مصطفى، عن فخره واعتزازه بتكريم المجموعة في النسخة الثانية من مؤتمر “شكراً 2″، حيث تم تكريمها للمرة الثانية على التوالي. وأكد النجار أن هذا التكريم يعكس التقدير لمسيرة الشركة وحرصها المتواصل على الالتزام بمسؤولياتها الوطنية.
- Sun 29 Nov | الجريدة العقارية | طلعت مصطفى: التكريم للعام الثاني في مؤتمر «شكرا 2» يعكس التزام المجموعة الكامل بالتشريعات الضريبية
  https://www.aleqaria.com.eg/post/details/360096/طلعت-مصطفى-84132
  > أكد الدكتور طارق النجار، نائب الرئيس التنفيذي لشركة طلعت مصطفى، أن تكريم المجموعة خلال النسخة الثانية من مؤتمر «شكراً 2» للعام الثاني على التوالي، يمثل مصدر فخر واعتزاز، ويعكس تقديراً لمسيرتها وحرصها الدائم على الالتزام بمسؤولياتها تجاه الدولة.
- Sun 29 Nov | اخبارك نت | هشام طلعت مصطفى يتبرع بـ 20 مليون جنيه إضافية لأسر ضحايا حادث الوراق - صوت الأمة
  https://akhbarak.net/news/details/49578441/1/هشام-طلعت-مصطفى-يتبرع-بـ-20-مليون-جنيه-إضافية-لأسر-ضحايا-حادث-الوراق-صوت-الأمة
  (page: only 29 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sun 29 Nov | الجريدة العقارية | للعام الثاني على التوالي.. «المالية» و«الضرائب» تكرمان مجموعة طلعت مصطفى لالتزامها بالتشريعات الضريبية
  https://www.aleqaria.com.eg/post/details/360087/مجموعة-طلعت-مصطفى-81951
- Sun 29 Nov | جريدة الاستثمار العربى | «طلعت مصطفى» تحصد تكريم وزارة المالية ومصلحة الضرائب للعام الثاني على التوالي
  https://estsmararabe.com/طلعت-مصطفى-تحصد-تكريم-وزارة-المالية/
- Sun 29 Nov | الوطن اليوم | مجلس الوزراء يعلن تبرعات جديدة لأسر ضحايا حادث الوراق: 40 مليونا من المتحدة و20 مليونا إضافية من هشام طلعت مصطفى
  https://elwatanelyoum.com/2026/11/waraq-new-donations-united-media-hisham-talaat-cabinet/
- Sun 29 Nov | صدى البلد | أحمد موسى: 430 مليون جنيه حصيلة التبرعات وهشام طلعت مصطفى رفع مساهمته
  https://www.elbalad.news/7199152
## ETEL  (5 leads)
- Sun 29 Nov | اليوم السابع | المصرية للاتصالات تشارك في ملتقى التوظيف الأول لمبادرة «الرواد الرقميون – DIGILIANS»
  https://www.youm7.com/story/2026/11/29/المصرية-للاتصالات-تشارك-في-ملتقى-التوظيف-الأول-لمبادرة-«الرواد-الرقميون/7636183
  > شاركت المصرية للاتصالات في فعاليات ملتقى التوظيف الأول لمبادرة «الرواد الرقميون – DIGILIANS Job Fair 2026»، الذي أقيم بمقر الأكاديمية العسكرية، بحضور المهندس رأفت هندي، وزير الاتصالات وتكنولوجيا المعلومات، واللواء أركان حرب محمد صلاح التركي، مدير الأكاديمية العسكرية، وبمشاركة نخبة من كبرى الشركات العاملة في قطاع التكنولوجيا.
- Sun 29 Nov | Yahoo Finance UK | Telecom Egypt Company (ETEL.CA) Seasonal returns chart
  https://uk.finance.yahoo.com/quote/ETEL.CA/seasonality/
  (page: did not load (404))
- Sat 28 Nov | الاستاد الرياضي | المصرية للاتصالات تشارك في ملتقى التوظيف لمبادرة الرواد الرقميون
  https://www.alestad.com/171454/المصرية-للاتصالات-تشارك-في-ملتقى-التو/
  > المصرية للاتصالات في ملتقى التوظيف شاركت المصرية للاتصالات في ملتقى التوظيف الأول لمبادرة “الرواد الرقميون – DIGILIANS”، حيث تهدف هذه المبادرة إلى تعزيز المهارات الرقمية للشباب، تعتبر المشاركة فرصة هامة للتواصل مع الأجيال الجديدة.
## SWDY  (8 leads)
- Mon 30 Nov | بوابة بلوم | السويدي إليكتريك قطر تفوز بعقد يتجاوز 500 مليون ريال لإنشاء محطة لنقل الكهرباء
  https://bloom-gate.com/أسواق/السويدي-إليكتريك-قطر-تفوز-بعقد-يتجاوز-50/
  > أعلنت شركة السويدي إليكتريك فوز شركة السويدي للكابلات قطر، إحدى الشركات المشتركة لشركة أعمال القطرية، بعقد تتجاوز قيمته 500 مليون ريال قطري، لصالح المؤسسة العامة القطرية للكهرباء والماء «كهرماء»، لتنفيذ مشروع إنشاء محطة سميسمة – الكبرى لنقل الكهرباء بجهد 400 كيلو فولت. عقد يمتد لـ3 سنوات
- Mon 30 Nov | Wisevoter | Alstom, Elsewedy Advance Egypt Rail Cable Qualification
  https://wisevoter.com/world/2026/11/30/alstom-elsewedy-egypt-rail-signalling-cable-partnership
  > Alstom, Elsewedy Advance Egypt Rail Cable Qualification Alstom's procurement chief and Elsewedy Electric's CEO reviewed a partnership focused on signalling cables and local manufacturing. 30, 2026 in Transportation Alstom's Chief Procurement Officer Nathalie Saint Martin met Ahmed Elsewedy, President and CEO of Elsewedy Electric, on 25 November 2026 to review their collaboration.
- Mon 30 Nov | ad-hoc-news.de | Elsewedy Electric stock: Qatar JV wins QAR500 million deal
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/elsewedy-electric-stock-qatar-jv-wins-qar500-million-deal/70567881
  > Elsewedy Cables Qatar won a contract worth more than 500 million Qatari riyals to build a 400-kilovolt substation for Qatar General Electricity and Water Corp., known as Kahramaa. Billionaires Africa reported the award on November 27, citing a November 26 filing by Aamal Co. The project covers the Semaisma-8 Super Substation for Qatar's state utility.
## ORAS  (8 leads)
- Mon 30 Nov | بوابة التكنولوجيا المالية | «أوراسكوم كونستراكشون» تبدأ تداول 97.2 مليون سهم جديد في بورصتي «مصر» و «أبوظبي»
  https://fintechgate.net/258799
  > «أوراسكوم كونستراكشون» تبدأ تداول 97.2 مليون سهم جديد في بورصتي «مصر» و «أبوظبي» أعلنت شركة أوراسكوم كونستراكشون، اتمام إدراج وبدء تداول 97.2 مليون سهم جديد في كل من البورصة المصرية وسوق أبوظبي للأوراق المالية، ضمن عملية الاندماج مع شركة «أو سي آي إن في» (OCI).
- Mon 30 Nov | https://www.youlyou.com/ | بدء تداول 97.2 مليون سهم جديد لأوراسكوم كونستراكشون بالبورصة المصرية وسوق أبوظبي بعد الاندماج مع OCI
  https://www.youlyou.com/106016
  > 1- بدء تداول 97.2 مليون سهم جديد لأوراسكوم كونستراكشون في بورصتي مصر وأبوظبي 2- الأسهم الجديدة صدرت ضمن صفقة الاندماج مع شركة OCI 3- ارتفاع إجمالي الأسهم المصدرة لأوراسكوم كونستراكشون إلى 207.4 مليون سهم 4- تخصيص الأسهم الجديدة لشركة OCI تمهيدا لتوزيعها على مساهميها المستحقين
- Mon 30 Nov | صحيفة الخليج | بدء تداول الأسهم الجديدة لـ"أوراسكوم كونستراكشون" في سوق أبوظبي والبورصة المصرية
  https://www.alkhaleej.ae/2026-11-30/اقتصاد/أسواق-عربية-وعالمية/بدء-تداول-الأسهم-الجديدة-لأوراسكوم-كونستراكشون-في-سوق-أبوظبي-والبورصة-المصرية
  (page: did not load (403))
## FWRY  (2 leads)
- Sun 29 Nov | https://www.youlyou.com/ | أشرف صبري: التحول لمجتمع غير نقدي في مصر يحتاج سنوات طويلة.. وفوري تتوسع في الإقراض والادخار
  https://www.youlyou.com/105753
  > قال أشرف صبري الرئيس التنفيذي لشركة فوري لتكنولوجيا المدفوعات المالية، إن انتشار المدفوعات الإلكترونية أسهم في تغيير سلوك المستهلكين في السوق المصرية، مع تزايد إقبال الأفراد على استخدام البطاقات ووسائل الدفع الرقمية، بالتزامن مع ارتفاع استعداد التجار لقبول المعاملات الإلكترونية.
- Sun 29 Nov | الجريدة العقارية | خصم فوري 10% من Amazon لحاملي بطاقات بنك ABC مصر الائتمانية.. اعرف التفاصيل
  https://www.aleqaria.com.eg/post/details/360073/خصم-فوري-10-من-amazon-لحاملي-بطاقات-بنك-abc-مصر-الائتمانية..-اعرف-التفاصيل
  > أعلن بنك ABC مصر عن عرض ترويجي جديد يتيح لحاملي بطاقات Visa الائتمانية الصادرة عنه الحصول على خصم فوري يصل إلى 10% عند التسوق والشراء من موقع Amazon، في إطار العروض والمزايا التي يقدمها البنك لتشجيع العملاء على استخدام بطاقاتهم في عمليات الشراء الإلكتروني.
## HRHO  (8 leads)
- Mon 30 Nov | جريدة المال | شركة إي إف چي هيرميس لإدارة الأصول
  https://almalnews.com/tag/شركة-إي-إف-چي-هيرميس-لإدارة-الأصول/1/
  (page: only 23 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | ad-hoc-news.de | EFG Holding stock: Q3 revenue rises 5%, net profit falls 15%
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/efg-holding-stock-q3-revenue-rises-5-net-profit-falls-15/70567769
  > EFG Holding reported its third-quarter 2026 results on November 18, 2026, with operating revenue of EGP 6.7 billion and net profit after tax and minority interest of EGP 720 million. The company said revenue increased 5% year over year, while net profit declined 15%. The results were published in the EFG Holding earnings release. [Figures on the page: one quarter; attributable to shareholders. Check which one each figure is.]
- Sun 29 Nov | Masrawy | خزانة تضم 3 آلاف قطعة من شانيل وديور وهيرميس في مزادات باريس
  https://www.masrawy.com/howa_w_hya/relationship/details/2026/11/29/3086573/خزانة-تضم-3-آلاف-قطعة-من-شانيل-وديور-وهيرميس-في-مزادات-باريس
  > تخيل خزانة ملابس تضم آلاف القطع من أشهر دور الأزياء العالمية، بعضها لم يُرتدَ سوى مرة واحدة، وأخرى لا تزال تحتفظ ببطاقات الشراء الأصلية؛ هذه ليست مساحة عرض في متحف، بل مجموعة خاصة قررت صاحبتها طرحها في سلسلة مزادات بباريس.
## CLHO  (1 leads)
- Sun 29 Nov | ad-hoc-news.de | Cleopatra Hospital Company stock faces delay in September filing
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/cleopatra-hospital-company-stock-faces-delay-in-september-filing/70567681
  > Cleopatra Hospital Company stock faces a delay in the company's financial statements for the period ended September 30, 2026. The Egyptian Exchange published the company release on November 18, 2026. The exchange said Cleopatra Hospital Company submitted a release on the reasons for missing the scheduled deadline for its financial statements.
## JUFO  (4 leads)
- Sun 29 Nov | جريدة المال | جهينة تؤجل تطبيق زيادة أسعار اللبن لإشعار آخر.. تعرف على قائمة الزيادات المعلقة
  https://almalnews.com/2150325/جهينة-تؤجل-تطبيق-زيادة-أسعار-اللبن-لإشعار/
  > تأجل تطبيق الزيادة الجديدة في أسعار عدد من منتجات ألبان جهينة، والتي كان من المقرر بدء العمل بها اعتبارًا من السبت 28 نوفمبر 2026، وذلك لحين إشعار آخر، وفقًا لحازم المنوفي عضو شعبة المواد الغذائية لـ"المال"
- Sun 29 Nov | جريدة المستقبل | جهينة تؤجل زيادة أسعار اللبن لأجل غير مسمى
  https://www.elmostaqbal.com/880271/جهينة-تؤجل-زيادة-أسعار-اللبن-لأجل-غير-م/
  > تراجعت شركة “جهينة” عن تنفيذ الزيادة المقررة على بعض منتجات الألبان. وذلك بعد تأجيل تطبيق القائمة الجديدة التي كان من المفترض أن تبدأ أمس السبت 28 نوفمبر 2026، مما يعني أن الأسعار الحالية ستبقى سارية في الأسواق والمتاجر حتى إشعار آخر. حليب جهينة 1 لتر
- Sat 28 Nov | برلمانى | ضعف الإنترنت وفصل سنترال جهينة عن طهطا أمام لجنة الاتصالات وتكنولوجيا المعلومات بالنواب
  https://www.parlmany.com/News/4/621838/ضعف-الإنترنت-وفصل-سنترال-جهينة-عن-طهطا-أمام-لجنة-الاتصالات
  (page: only 65 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 28 Nov | مجلة البوصلة الاقتصادية | تأجيل زيادة أسعار ألبان جهينة التي تصل إلى 17%.. والتطبيق لحين إشعار آخر
  https://alboslanews.com/زراعة/تأجيل-زيادة-أسعار-ألبان-جهينة-التي-تصل-إلى-17-والتطبيق-لحين-إشعار-آخر-431651
  > تأجيل زيادة أسعار ألبان جهينة التي تصل إلى 17%.. والتطبيق لحين إشعار آخر السبت 28 نوفمبر 2026 -03:52 تأجل تطبيق الزيادة الجديدة في أسعار عدد من منتجات ألبان جهينة، والتي كان من المقرر بدء العمل بها اليوم السبت 28 نوفمبر 2026، وذلك لحين إشعار آخر، بحسب ما تم تداوله بشأن قرار التأجيل.
## BQDC  (8 leads)
- Sun 29 Nov | الجريدة العقارية | قرض عضوية الأندية من بنك القاهرة 2026.. تمويل يصل لـ500 ألف جنيه وسداد على 7 سنوات
  https://www.aleqaria.com.eg/post/details/360091/قرض-عضوية-الأندية-من-بنك-القاهرة-2026..-تمويل-يصل-لـ500-ألف-جنيه-وسداد-على-7-سنوات
  > يقدم بنك القاهرة برنامجًا تمويليًا مخصصًا للراغبين في الحصول على عضوية الأندية الرياضية، بهدف تسهيل سداد قيمة الاشتراكات من خلال قرض تصل قيمته إلى 500 ألف جنيه، مع إتاحة فترة سداد تصل إلى 7 سنوات، بما يمنح العملاء مرونة أكبر في تدبير قيمة العضوية.
- Sun 29 Nov | شبكة تواصل الإخبارية | أعلى حد ائتماني على بطاقات بنك القاهرة .. يصل إلى مليون جنيه
  https://twaslnews1.twaslnews.com/8488053/
  (page: did not load (403))
- Sun 29 Nov | شبكة تواصل الإخبارية | حساب بكرة للسيدات من بنك القاهرة .. ادخار يبدأ من 100 جنيه
  https://twaslnews1.twaslnews.com/8485681/
  (page: did not load (403))
## EGAL  (2 leads)
- Mon 30 Nov | ad-hoc-news.de | Egyptalum stock: Company files November financial statement
  https://www.ad-hoc-news.de/boerse/news/nebenwerte/egyptalum-stock-company-files-november-financial-statement/70567791
  > Egypt Aluminum published a company statement concerning its financial statements on November 19, 2026, according to the Egyptian Exchange. The filing places the company among the latest Egyptalum disclosures available for investors, although the listing does not reproduce financial figures.
- Sat 28 Nov | المصري اليوم | حسين عيسى: فصل الملكية عن الإدارة أساس استغلال أصول الدولة.. و«مصر للألومنيوم» تحقق أرباحًا بقيمة 17 مليار جنيه
  https://www.almasryalyoum.com/news/details/4422829
  > حسين عيسى: فصل الملكية عن الإدارة أساس استغلال أصول الدولة.. و«مصر للألومنيوم» تحقق أرباحًا بقيمة 17 مليار جنيه
## EFID  (2 leads)
- Sun 29 Nov | Wisevoter | IFC Lends Edita Up to $25 Million
  https://wisevoter.com/world/2026/11/29/ifc-loan-edita-food-iraq-expansion
  > IFC Lends Edita Up to $25 Million The loan will fund new production lines in Iraq and working capital for Edita's operations in Egypt. 29, 2026 in Corporate Finance Edita Food Industries SAE has taken a loan of up to $25 million from the International Finance Corporation. 27, and the deal was signed on Sept.
- Sun 29 Nov | Billionaires.Africa | Tycoon Hani Berzi's Edita gets $25m IFC loan for Iraq push
  https://www.billionaires.africa/2026/11/29/wealthy-egyptian-businessman-hani-berzi-borrows-25-million-to-double-iraq-snack-output/
  > Edita Food Industries SAE, the Egyptian snack maker founded and controlled by tycoon Hani Berzi, has taken a loan of up to $25 million from the International Finance Corporation to more than double its production capacity in Iraq. The World Bank lender's board approved the senior loan on Aug.
## AAPL  (8 leads)
- Mon 30 Nov | Blockchain News | Apple (AAPL) Stock Price Prediction: Apple Holds Above Key Trend Support as Analysts Reassess Post-Earnings
  https://blockchain.news/news/20261130-price-prediction-aapl-apple-holds-above-key-trend-support
  > Post-earnings setup: strong results, softer guidance Apple’s fiscal fourth quarter report, released on November 2, 2026, gave the stock a mixed but still fundamentally solid backdrop. The company posted revenue of $114.5 billion, up 12% year over year, while diluted EPS came in at $2.10, up 14%.
- Mon 30 Nov | marketscreener.com | Apple Inc. : JP Morgan reiterates its Buy rating
  https://www.marketscreener.com/news/apple-inc-jp-morgan-reiterates-its-buy-rating-ce7851dedb81ff23
  (page: did not load (403))
- Sun 29 Nov | TradingKey | Apple Stock Tests Key Support as iPhone Duo Launch Puts $318.64 Back in Focus
  https://www.tradingkey.com/analysis/stocks/us-stocks/262160633-apple-stock-iphone-duo-aapl-pivot-319-tradingekey
  > Apple Stock Tests Key Support as iPhone Duo Launch Puts $318.64 Back in Focus Apple’s recent launch of the $1,999 foldable iPhone Duo and pricing adjustments on the iPhone 18 Pro aim to protect gross margins and expand its premium category. [Figures on the page: standalone; one quarter. Check which one each figure is.]
## MSFT  (8 leads)
- Mon 30 Nov | blockchain.news | Microsoft (MSFT) Stock Price Prediction: Microsoft holds above key support as AI optimism meets softer momentum
  https://blockchain.news/news/20261130-price-prediction-msft-microsoft-holds-above-key-support-as
  > Microsoft’s latest price action is tight, not euphoric Microsoft (MSFT) is trading at $496.84, only modestly above the $496.36 pivot and a touch above immediate support at $494.57. Immediate resistance sits at $498.64, with stronger resistance at $500.43.
- Mon 30 Nov | The Globe and Mail | Follow the Smart Money: This Top Tech Billionaire Investor Just Bought These 3 AI Stocks After Dumping Microsoft and Meta
  https://www.theglobeandmail.com/investing/markets/stocks/MSFT/pressreleases/9051852/follow-the-smart-money-this-top-tech-billionaire-investor-just-bought-these-3-ai-stocks-after-dumping-microsoft-and-meta/
  > - TSMC is a great way to play growing chip demand. - Tesla looks like a buy ahead of a potential SpaceX merger. Norwegian-American billionaire and hedge fund manager Ole Andreas Halvorsen of Viking Capital was busy shuffling his portfolio in the third quarter. [Figures on the page: standalone; one quarter. Check which one each figure is.]
- Mon 30 Nov | Trefis | Why Can’t Google, Microsoft And Amazon Slow Down?
  https://www.trefis.com/stock/googl/articles/629447/why-can-t-google-microsoft-and-amazon-slow-down/2026-11-30
  > Why Can’t Google, Microsoft And Amazon Slow Down? Today’s big story: Will The Nasdaq Jump Before Dec 31? Google, Microsoft, Amazon and Meta spent more on capital spending from July to September than their businesses brought in as cash. Many people call it a bubble, like 2000. Is This 2000 All Over Again?
## NVDA  (8 leads)
- Mon 30 Nov | HackerNoon | WSDT Reviews a Trader’s Switch From Nvidia to Anthropic as the Two Stocks Diverge
  https://hackernoon.com/wsdt-reviews-a-traders-switch-from-nvidia-to-anthropic-as-the-two-stocks-diverge
  > DUBAI, United Arab Emirates, November 30, 2026 A WSDT trader switched from Nvidia to Anthropic around the time of Anthropic’s Nasdaq debut. WSDT compared how a $25,000 position in either stock would have performed from the close of trading on November 19, the day of the IPO, through Monday, November 23.
- Mon 30 Nov | AOL.com | Nvidia's Biggest Stock Holding Isn't a Chipmaker. With Jensen Huang Back, That Bet Looks Even Bigger. (SPCX)
  https://www.aol.com/articles/nvidias-biggest-stock-holding-isnt-072502000.html
  > - SpaceX is Nvidia's largest position in its disclosed holdings. - SpaceX is exclusively using Nvidia graphics processing units. According to Nvidia's (NASDAQ:NVDA) 13F filing with the Securities and Exchange Commission (SEC) for the third quarter, its largest holding, representing more than 40% of its disclosed holdings, is in Space Exploration Technologies (NASDAQ:SPCX).
- Mon 30 Nov | Crypto Briefing | Nvidia’s largest stock holding is now SpaceX, at $19.7 billion
  https://cryptobriefing.com/nvidia-largest-holding-spacex-stake/
  > A $10 billion bet on xAI turned into a SpaceX stake that now edges out Intel atop Nvidia's investment portfolio The company that sells the picks and shovels of the AI gold rush now owns a large piece of one of its biggest customers.
## AMZN  (8 leads)
- Mon 30 Nov | JournalArta | Meta Muse Adds Walmart Shopping as Amazon Blocks Purchases
  https://journalarta.com/en/2026/11/30/meta-muse-walmart-shopping-amazon-block/
  > Meta Muse Adds Walmart Shopping as Amazon Blocks Purchases Meta’s Muse can search stores, compare prices and complete purchases with user approval. Walmart joined the shopping service on November 25, while Amazon has blocked the agent. Meta announced on November 25 that the AI agent can shop at Walmart.
- Mon 30 Nov | ad-hoc-news.de | Amazon stock gains 2.17% before Xetra at EUR 237.23
  https://www.ad-hoc-news.de/boerse/news/vorboerse/amazon-stock-gains-2-17-before-xetra-at-eur-237-23/70568540
  > Amazon operates online retail, advertising, entertainment and scalable cloud-computing businesses, according to the company's website. On Xetra, the stock closed at EUR 232.20 on Friday, November 27, 2026. Amazon spans retail and cloud Amazon stock gains before Xetra
- Mon 30 Nov | Retail Gazette | Amazon defends AI use as it hires 500 Christmas staff at busiest European warehouse
  https://www.retailgazette.co.uk/blog/2026/11/amazon-ai-christmas-staff/
  (page: did not load (403))
- Mon 30 Nov | blockchain.news | Amazon (AMZN) Stock Price Prediction: Price holds above the short-term average as momentum stays mixed
  https://blockchain.news/news/20261130-price-prediction-price-amzn-holds-above-the-short-term-average
  > Price action: holding the line, but not yet breaking out Amazon (AMZN) is changing hands at $259.35, up 1.32% on the day and sitting slightly above its 20-day simple moving average of $258.41. The 24-hour trading range of $254.38 to $259.50 shows price is still probing for direction, not accelerating away from it.
- Mon 30 Nov | Benzinga | Amazon Wants to Take on Nvidia’s AI Chip Empire with Trainium, But There’s One Big Problem: Developers Ar
  https://www.benzinga.com/markets/tech/26/11/63692134/amazon-trainium-nvidia-cuda-2
- Mon 30 Nov | Seeking Alpha | Amazon said to target Nvidia with new AI chip business (AMZN:NASDAQ)
  https://seekingalpha.com/news/4677164-amazon-said-to-target-nvidia-with-new-ai-chip-business
- Mon 30 Nov | JournalArta | Amazon stock price jumps 3.96% in Friday trading
  https://journalarta.com/en/2026/11/30/amazon-shares-jump-3-96-as-stock-posts-biggest-gain-since-early-november/
- Mon 30 Nov | Gotrade | Amazon Stock (AMZN) Rises 4.0% as Tech Stocks Rebound (Nov 27)
  https://www.heygotrade.com/en/news/amazon-amzn-stock-news-november-30-2026/
## GOOGL  (8 leads)
- Mon 30 Nov | marketscreener.com | Alphabet Inc. : Jefferies reaffirms its Buy rating
  https://www.marketscreener.com/news/alphabet-inc-jefferies-reaffirms-its-buy-rating-ce7851deda8ff323
  (page: did not load (403))
- Mon 30 Nov | blockchain.news | Alphabet (GOOGL) Stock Price Prediction: Oversold bounce tests resistance after AI-driven post-earnings selloff
  https://blockchain.news/news/20261130-price-prediction-googl-oversold-bounce-tests-resistance-after-ai
  > Post-earnings pressure is colliding with a rebound attempt Alphabet (Google) (GOOGL) closed at $280.94 in the latest tape, up 1.29% on the day and trading inside a 24-hour range of $275.12 to $281.18.
- Mon 30 Nov | ad-hoc-news.de | Alphabet stock gains 2.52% to EUR 256.65 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/alphabet-stock-gains-2-52-to-eur-256-65-before-xetra/70568490
  > Alphabet's investor-relations page lists third-quarter 2026 results released on October 28. On Xetra, the stock closed at EUR 250.35 on Friday, November 27, 2026. - Alphabet's investor-relations calendar includes quarterly reports and SEC filings for 2026. Alphabet stock gains before Xetra
## META  (8 leads)
- Mon 30 Nov | blockchain.news | Meta Platforms (META) Stock Price Prediction: JPMorgan and Morgan Stanley trim targets as Meta tests resistance after a low-volume rebound
  https://blockchain.news/news/20261130-price-prediction-meta-jpmorgan-and-morgan-stanley-trim-targets
  > What changed in the tape Meta Platforms (META) is trading at $638.76, after a 1.67% daily rise inside a $625.87 to $641.06 range.
- Mon 30 Nov | Crypto Briefing | Viking Global makes TSMC its top holding, exits Microsoft, and halves Meta
  https://cryptobriefing.com/viking-global-tsmc-tesla-alphabet-microsoft-exit/
  > Ole Andreas Halvorsen's hedge fund opened a new Alphabet position and more than quadrupled its Tesla stake in the third quarter Ole Andreas Halvorsen spent the third quarter rearranging his portfolio like someone who just moved into a bigger apartment and found the old furniture no longer fit.
- Mon 30 Nov | The Motley Fool | Follow the Smart Money: This Top Tech Billionaire Investor Just Bought These 3 AI Stocks After Dumping Microsoft and Meta
  https://www.fool.com/investing/2026/11/30/follow-the-smart-money-this-top-tech-billionaire-investor-just-bought-these-3-ai-stocks-after-dumping-microsoft-and-meta/
  > By Geoffrey Seiler – - TSMC is a great way to play growing chip demand. Norwegian-American billionaire and hedge fund manager Ole Andreas Halvorsen of Viking Capital was busy shuffling his portfolio in the third quarter. [Figures on the page: standalone; one quarter. Check which one each figure is.]
- Mon 30 Nov | Investing.com UK | Form 4 Meta Platforms Inc For: 29 November By Investing.com
  https://uk.investing.com/news/stock-market-news/form-4-meta-platforms-inc-for-29-november-93CH-5007736
  (page: did not load (403))
- Mon 30 Nov | Simply Wall St | What Is Meta (META) Building With Its New 3D Movie Partnership?
  https://simplywall.st/stocks/us/media/nasdaq-meta/meta-platforms/news/what-is-meta-meta-building-with-its-new-3d-movie-partnership
- Sun 29 Nov | Yahoo Finance | Meta Platforms (META) is Officially the #2 Stock Among Hedge Funds
  https://finance.yahoo.com/markets/stocks/articles/meta-platforms-meta-officially-2-233200335.html
- Sun 29 Nov | MEXC | OKLO Stock Price Prediction 2026–2030: Aurora, Meta, AI Power Demand and OKLOON Outlook
  https://www.mexc.com/learn/article/oklo-stock-price-prediction-2026-2030-aurora-meta-ai-power-demand-and-okloon-outlook/1
- Sun 29 Nov | TIKR.com | Steve Eisman: A Slowdown Could Return Hyperscalers “to Positive Cash Flow by the End of 2027.” Good News for Meta
  https://www.tikr.com/blog/steve-eisman-a-slowdown-could-return-hyperscalers-to-positive-cash-flow-by-the-end-of-2027-good-news-for-meta
## TSLA  (8 leads)
- Mon 30 Nov | JournalArta | Tesla (TSLA) Stock: $400.00, Up 5.22% Nov 27
  https://journalarta.com/en/2026/11/30/tesla-tsla-stock-jumps-5-22-on-friday-up-6-8-in-five-sessions/
  > Tesla (TSLA) Stock Jumps 5.22% on Friday, Up 6.8% in Five Sessions Technical analysis of TSLA stock on November 27, 2026: price 400.00 USD, trend sideways, RSI 56.4, support 343.69, resistance 403.82.
- Mon 30 Nov | Oninvest | SpaceX and Tesla May Agree to the Largest Merger in History by 2027 — WSJ
  https://en.oninvest.com/article/spacex-and-tesla-may-agree-to-the-largest-merger-in-history-by-2027-wsj
  > SpaceX and Tesla May Agree to the Largest Merger in History by 2027 — WSJ The main topic of the negotiations is the exchange ratio for Tesla shares for SpaceX securities
- Mon 30 Nov | Digg | SpaceX and Tesla reportedly near an all-stock merger
  https://digg.com/world-business/uxumc3dk
  (page: only 54 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Mon 30 Nov | Investing.com | SpaceX and Tesla near all-stock merger deal, WSJ reports
  https://www.investing.com/news/stock-market-news/spacex-and-tesla-near-allstock-merger-deal-wsj-reports-5054864
  (page: did not load (403))
- Mon 30 Nov | JournalArta | Tesla stock price closes at $400 ahead of annual meeting
  https://journalarta.com/en/2026/11/30/tesla-stock-jumps-to-400-ahead-of-annual-meeting-and-merger-talks/
- Mon 30 Nov | Benzinga | Tesla Shareholders May Need 20% Premium In SpaceX Merger: Report - Tesla (NASDAQ:TSLA)
  https://www.benzinga.com/markets/tech/26/11/63691673/spacex-tesla-merger-20-percent-premium-shay-boloor-tesla-stock
- Mon 30 Nov | Yahoo Finance | Tesla Shareholders May Demand 20% Premium in SpaceX Merger: Shay Boloor Says Vertical Integration ‘Unlike Anything We’ve Seen Before’
  https://finance.yahoo.com/markets/stocks/articles/tesla-shareholders-may-demand-20-054018122.html
- Mon 30 Nov | 헤럴드경제 | SpaceX, Tesla merger talks near deal, with all-stock swap possible by year-end
  https://mbiz.heraldcorp.com/article/10954072
## JPM  (8 leads)
- Mon 30 Nov | Investing.com UK | JPMorgan stock gets Buy rating, $390 target from Rothschild Redburn By Investing.com
  https://uk.investing.com/news/stock-market-news/jpmorgan-stock-gets-buy-rating-390-target-from-rothschild-redburn-93CH-5007933
  (page: did not load (403))
- Mon 30 Nov | TipRanks | JPMorgan Reports 5.001% Interest in Hexagon Composites
  https://www.tipranks.com/news/company-announcements/jpmorgan-reports-5-001-interest-in-hexagon-composites
  (page: did not load (403))
- Mon 30 Nov | Investing.com Canada | Logitech stock rating cut by JPMorgan on revenue growth concerns
  https://ca.investing.com/news/stock-market-news/logitech-stock-rating-cut-by-jpmorgan-on-revenue-growth-concerns-93CH-4984729
  (page: did not load (403))
## XOM  (8 leads)
- Mon 30 Nov | Industrial Info Resources | ExxonMobil's Offshore Guyana Uaru Field Begins Production, Boosti...
  https://www.industrialinfo.com/news/article/exxonmobils-offshore-guyana-uaru-field-begins-production-boosting-output-capacity-to-11-million-bpd--365063
  > ExxonMobil's Offshore Guyana Uaru Field Begins Production, Boosting Output Capacity to 1.1 Million BPD ExxonMobil began oil production at the 250,000-bpd Errea Wittu FPSO and expects it to reach nameplate capacity by early 2027. Released Monday, November 30, 2026
- Mon 30 Nov | The Peninsula Qatar | NMoQ concludes inaugural ExxonMobil STEAM Festival with symposium for educators
  https://thepeninsulaqatar.com/article/30/11/2026/nmoq-concludes-inaugural-exxonmobil-steam-festival-with-symposium-for-educators
  > Doha, Qatar: The National Museum of Qatar (NMoQ), in collaboration with ExxonMobil Qatar, yesterday closed the inaugural ExxonMobil STEAM Festival with a one-day symposium for educators from Pre-University Education, Qatar Foundation (QF).
- Mon 30 Nov | Yahoo! Finance Canada | ExxonMobil Holdings Corporation (XON0.F) Latest Press Releases & Corporate News - Yahoo Finance
  https://ca.finance.yahoo.com/quote/XON0.F/press-releases/
  (page: did not load (404))
## AVGO  (8 leads)
- Mon 30 Nov | Blockchain News | Broadcom (AVGO) Stock Price Prediction: Analyst cuts meet a fragile rebound as AVGO tries to hold the $317 pivot
  https://blockchain.news/news/20261130-price-prediction-avgo-analyst-cuts-meet-a-fragile-rebound
  > Broadcom (AVGO) has stabilized off recent weakness, but the setup is still constructive only in a limited sense. The stock is at $319.63, up 1.74% over 24 hours, and has bounced above the $317.22 pivot and the $313.97 immediate support.
- Mon 30 Nov | Investing.com Canada | Form 4 Broadcom Inc For: 30 November By Investing.com
  https://ca.investing.com/news/stock-market-news/form-4-broadcom-inc-for-30-november-93CH-4984660
  (page: did not load (403))
- Sun 29 Nov | Pluang | Alphabet cuts Broadcom TPU chip orders by 20% i...
  https://pluang.com/en/news-feed/alphabet-kurangi-pesanan-chip-broadcom-bukan-pertanda-jual
  (page: did not load (403))
- Sun 29 Nov | Crypto Briefing | Alphabet reportedly trims Broadcom TPU orders by 20% for 2027
  https://cryptobriefing.com/alphabet-trims-broadcom-tpu-orders-2027/
  > Analyst Ming-Chi Kuo says Google cut roughly 1 million Broadcom-designed TPU 8i units, sending Broadcom shares sharply lower Google’s custom AI chips have been one of the hottest stories in tech hardware.
- Sun 29 Nov | The Motley Fool | Alphabet Just Shared Bad News For Broadcom Investors. Here’s Why I’m Not Selling.
  https://www.fool.com/investing/2026/11/29/alphabet-just-shared-bad-news-for-broadcom-investors-here-s-why-i-m-not-selling/
- Sun 29 Nov | Yahoo Finance | Broadcom Is the Real Winner as TPUs Beat Nvidia on Performance per Dollar
  https://finance.yahoo.com/markets/stocks/articles/broadcom-real-winner-tpus-beat-175031440.html
- Sun 29 Nov | Limapagi | AI Chip Stocks Rally as Broadcom Expands Growth Outlook
  https://www.limapagi.id/en/ai-chip-stocks-broadcom-growth-outlook
- Sun 29 Nov | Pluang | Broadcom's AI chip revenue soars 221% in Q3, wi...
  https://pluang.com/en/news-feed/broadcom-peluang-investasi-chip-ai-sebelum-2027
## BRK.B  (8 leads)
- Mon 30 Nov | Simply Wall St | Should Strong Earnings Growth Require Action From Berkshire Hathaway (BRK.A) Investors?
  https://simplywall.st/stocks/us/diversified-financials/nyse-brk.a/berkshire-hathaway/news/should-strong-earnings-growth-require-action-from-berkshire
  > - In November 2026, Berkshire Hathaway issued JPY 182,005 million of unsecured senior notes across multiple maturities, with coupons ranging from 2.624% to 4.571%, payable in JPY and ranking pari passu with its other unsubordinated, unsecured debt.
- Mon 30 Nov | JournalArta | Berkshire Hathaway (BRK-B): Fundamental Analysis, Valuation & Technical Structure
  https://journalarta.com/en/markets/stocks/brk-b/
  > - P/E ratio (TTM) Fri, Feb 26 in 88 days Berkshire Hathaway historical price performance - SMA 20 / SMA 50 - Support / resistance (20D) Berkshire Hathaway chart & key levels Berkshire Hathaway Catalyst Digest Latest analysis: Berkshire Hathaway Stock Update: Slides 2.07%, Down 2.3% in Five Sessions (Nov 19, 2026, 2:15 AM ET)
- Mon 30 Nov | Yahoo Finance UK | Berkshire Hathaway Inc. (BRK-B) options chain
  https://uk.finance.yahoo.com/quote/BRK-B/options/?date=1796947200&straddle=false&type=all
  > NYSE - BOATS Real Time Price  USD       Berkshire Hathaway Inc. Options data delayed by 15 minutes. | Contract name | Last trade date (GMT-5) | Strike | Last price | Bid | Ask | Change | % change | Volume | Open interest | Implied volatility |
## WMT  (8 leads)
- Mon 30 Nov | JournalArta | Meta Muse Adds Walmart Shopping as Amazon Blocks Purchases
  https://journalarta.com/en/2026/11/30/meta-muse-walmart-shopping-amazon-block/
  > Meta Muse Adds Walmart Shopping as Amazon Blocks Purchases Meta’s Muse can search stores, compare prices and complete purchases with user approval. Walmart joined the shopping service on November 25, while Amazon has blocked the agent. Meta announced on November 25 that the AI agent can shop at Walmart.
- Mon 30 Nov | ad-hoc-news.de | Walmart stock gains 0.92% to EUR 121.87 before Xetra
  https://www.ad-hoc-news.de/boerse/news/vorboerse/walmart-stock-gains-0-92-to-eur-121-87-before-xetra/70568520
  > Walmart stock traded at EUR 121.87 on Lang & Schwarz at 08:29 CET on Monday, November 30, 2026, 0.92% above the Xetra close of Friday, November 27. Fiscal results support raised outlook Walmart reported fiscal third-quarter revenue of USD 188.8 billion for the three months ended October 31, 2026.
- Mon 30 Nov | Mashable | Cyber Monday PS5 and PS5 Pro deals: Check stock at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/cyber-monday-best-ps5-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
## V  (8 leads)
- Mon 30 Nov | Trefis | Is Visa Stock Increasing Your Market Risk?
  https://www.trefis.com/stock/v/articles/629639/is-visa-stock-increasing-your-market-risk-2/2026-11-30
  > Is Visa Stock Increasing Your Market Risk? Today’s big story: Will The Nasdaq Jump Before Dec 31? An investor who holds Visa (V) next to an S&P 500 fund owns the card network’s shares beside the market itself. Visa is worth about $1.17 trillion.
- Mon 30 Nov | Seeking Alpha | Visa curbs hit Boeing jet talks alongside H-1B crackdown: report (BA:NYSE)
  https://seekingalpha.com/news/4677150-visa-curbs-hit-boeing-jet-talks-alongside-h-1b-crackdown-report?source=generic_rss
  (page: did not load (403))
- Mon 30 Nov | Wisevoter | SR Visa Category Ends December 10 Deadline
  https://wisevoter.com/world/us/2026/11/30/sr-visa-religious-worker-deadline-december-2026
  > SR Visa Category Ends December 10 Deadline The US State Department has set a December 10, 2026 expiry for non-minister special immigrant religious worker visas. 30, 2026 in Immigration The US Department of State has set midnight on December 10, 2026 as the expiry for SR visas for non-minister special immigrant religious workers.
## ORCL  (8 leads)
- Mon 30 Nov | ad-hoc-news.de | Oracle's Tax-Loss Math and Its 4.5-Gigawatt OpenAI Bet Run on Different Calendars
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/oracle-s-tax-loss-math-and-its-4-5-gigawatt-openai-bet-run-on-different-calendars/70568585
  > Oracle shareholders with US tax exposure face a deadline-driven decision as the year closes: selling at a loss can, under certain conditions, be claimed against taxes. Trefis has run the numbers on what a sale completed by December 31, 2026 could look like.
- Mon 30 Nov | Storyboard18 | Oracle approves $884 million executive pay despite shareholder opposition
  https://www.storyboard18.com/amp/brand-marketing/oracle-approves-884-million-executive-pay-despite-shareholder-opposition-115756.htm
  > “Range matters now”: Microsoft’s Puneet Chandok, GrowthSchool’s Vaibhav Sisinty on the skills that will define Gen Z careers Oracle shareholders have backed a compensation package covering co-founder Larry Ellison and co-CEOs Clayton Magouyrk and Michael Sicilia, despite significant opposition to the proposal at the company's annual meeting.
- Mon 30 Nov | blockchain.news | Oracle (ORCL) Stock Price Prediction: Oracle Tests Support After a Low-Volume Bounce
  https://blockchain.news/news/20261130-price-prediction-orcl-oracle-tests-support-after-a-low
  > Price action: a rebound, but not yet a trend change Oracle (ORCL) is trying to stabilize at $109.84 after a 1.60% daily gain, but the move sits inside a broader downtrend framework. The stock is still below its 20-day SMA at $113.49, its 50-day SMA at $121.87 and its 200-day SMA at $148.56.
- Mon 30 Nov | Trefis | Oracle Stock At $107: Sell For A Tax Loss?
  https://www.trefis.com/stock/orcl/articles/629446/oracle-stock-at-107-sell-for-a-tax-loss/2026-11-30
  > Oracle Stock At $107: Sell For A Tax Loss? Today’s big story: Will The Nasdaq Jump Before Dec 31? Oracle stock closed at $107.13 on Friday, Nov 27. That is 67% below its peak close of $328.33 on Sep 10, 2025, and down 45.0% this year.
- Mon 30 Nov | The Times of India | Oracle approves $884 million executive pay package, Larry Ellison and co-CEO's compensation gets passed d
  https://timesofindia.indiatimes.com/technology/tech-news/oracle-approves-884-million-executive-pay-package-larry-ellison-and-co-ceos-compensation-gets-passed-despite-851-4-million-votes-against-it-as-the-companys-board-is-legall
- Mon 30 Nov | Gotrade | Oracle Stock (ORCL) Rises 3.1% as AI Stocks Rebound (Nov 27)
  https://news.google.com/rss/articles/CBMigAFBVV95cUxQejB3QVZ5QldsOFN6SHBSNTNZYXc0cU9hS3RUbjRldUdWUWp1bzdsMEY5MHowa0Q2NjZoRXN0UXdEMHdlQjFIaGxKTWl2cGs0WjRfZERsbTMyY0Q0ZnRERGhINUFUbUxTQk1lekxlRlBjN0h4ZWs2cGNGQXBWQ3plSA?oc=5
- Sun 29 Nov | Benzinga | From World's Richest to a Shrinking Fortune: Oracle Stock Weakness Weighs on Larry Ellison
  https://www.benzinga.com/news/26/11/63690562/from-worlds-richest-to-a-shrinking-fortune-oracle-stock-weakness-weighs-on-larry-ellison
- Sun 29 Nov | ad-hoc-news.de | Oracle's European Headcount Review Won't Move the Cash-Flow Needle — Yet
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/oracle-s-european-headcount-review-won-t-move-the-cash-flow-needle-yet/70567472
## COST  (8 leads)
- Mon 30 Nov | JournalArta | Costco (COST) Stock: $1,097.81, Up 1.01% Nov 27
  https://journalarta.com/en/2026/11/30/costco-cost-stock-rises-1-01-november-27-2026-up-10-2-in-a-month/
  > Costco (COST) Stock Rises 1.01% (November 27, 2026): Up 10.2% in a Month Technical analysis of COST stock on November 27, 2026: price 1,097.81 USD, trend uptrend, RSI 65.1, support 1,012.28, resistance 1,113.74.
- Mon 30 Nov | Beehiiv | Costco & Johnson and Johnson: While the AI trade unwound, Costco and Johnson & Johnson quietly pushed to new highs.
  https://joeychoy.beehiiv.com/p/costco-johnson-and-johnson-while-the-ai-trade-unwound-costco-and-johnson-johnson-quietly-pushed-to-n
  > On 5 November, the day after the US midterms, the Nasdaq 100 fell 6.4%, its worst session since March 2020, and a key gauge of chip stocks dropped 12%. Investors who had crowded into the AI trade rushed for the exits, and money went looking for businesses whose earnings do not depend on data-centre spending.
- Sun 29 Nov | Simply Wall St | Is Costco Wholesale (COST) Getting Too Pricey As Black Friday Demand And Buybacks Lift Optimism?
  https://simplywall.st/stocks/us/consumer-retailing/nasdaq-cost/costco-wholesale/news/is-costco-wholesale-cost-getting-too-pricey-as-black-friday/amp
  > Costco Wholesale (COST) is back in focus after wider Black Friday discounts, strong online demand supported by DoorDash and Uber Eats partnerships, and fresh capital returns through a special dividend and a new buyback plan. Recent trading reflects that attention.
## NFLX  (8 leads)
- Mon 30 Nov | Blockchain News | Netflix (NFLX) Price Prediction: Rallying off lows, but resistance and volume still matter
  https://blockchain.news/news/20261130-price-prediction-nflx-rallying-off-lows-but-resistance-and
  > What happened and why it matters Netflix (NFLX) is trying to build on a short-term recovery. The current price of $61.19 sits above the 7-day and 20-day simple moving averages at $60.21 and $60.18, which keeps the near-term trend biased higher even though the 50-day average remains overhead at $63.56.
- Mon 30 Nov | TradingView | NFLX, AMZN, DIS, SKYD Stocks In Focus: UK Could Reportedly Make Netflix And Amazon Prime Subscribers Pay BBC License Fee
  https://www.tradingview.com/news/stocktwits:36e2c3918094b:0-nflx-amzn-dis-skyd-stocks-in-focus-uk-could-reportedly-make-netflix-and-amazon-prime-subscribers-pay-bbc-license-fee/
  > NFLX, AMZN, DIS, SKYD Stocks In Focus: UK Could Reportedly Make Netflix And Amazon Prime Subscribers Pay BBC License Fee is considering charging Netflix, Amazon Prime Video, Disney+ and other streaming subscribers the annual BBC license fee. - Barb data showed that 71% of U.K.
- Sun 29 Nov | Wisevoter | Netflix Repurchases Record $4.8 Billion of Stock
  https://wisevoter.com/world/us/2026/11/29/netflix-record-stock-buyback-cash-drops
  > Netflix Repurchases Record $4.8 Billion of Stock The company's largest buyback quarter ever drew down its cash balance as it trimmed its full-year free cash flow forecast. 29, 2026 in Corporate Finance Netflix repurchased a record $4.8 billion of its stock in the third quarter, its largest buyback quarter ever.
- Sun 29 Nov | Pluang | Netflix expects $12B free cash flow in 2026, bo...
  https://pluang.com/en/news-feed/netflix-membeli-kembali-saham-lebih-banyak-dari-arus-kas-2026
  (page: did not load (403))
- Sun 29 Nov | The Globe and Mail | Netflix Is Buying Back More Stock Than It Earns In Cash
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA-Q/pressreleases/9049545/netflix-is-buying-back-more-stock-than-it-earns-in-cash/
- Sun 29 Nov | ИФЗ РАН | Why Netflix's Gaming Strategy Still Has Something To Prove
  https://geosirius.ifz.ru/netflixs-gaming-strategy-still-something-prove
- Sun 29 Nov | Investing.com South Africa | UK Netflix, Amazon viewers could face BBC license fee under reforms - Times By Investing.com
  https://za.investing.com/news/stock-market-news/uk-netflix-amazon-viewers-could-face-bbc-license-fee-under-reforms--times-4600030
- Sun 29 Nov | The Motley Fool | Netflix's Advertising Business Was Supposed to Be Its Next Growth Engine. What Went Wrong?
  https://www.fool.com/investing/2026/11/29/netflix-advertising-business-was-supposed-to-be-its-next-growth-engine-what-went-wrong/
## INTC  (8 leads)
- Mon 30 Nov | Blockchain News | Intel (INTC) Stock Price Prediction: Intel rebounds, but weak volume and fading momentum keep the setup fragile
  https://blockchain.news/news/20261130-price-prediction-intc-intel-rebounds-but-weak-volume-and
  > What happened and why it matters Intel (INTC) is trying to stabilize after a sharp post-earnings reset. CNBC said the stock fell roughly 25% on October 30 after Intel issued weaker-than-expected fourth-quarter guidance tied to a slowdown in global PC sales.
- Mon 30 Nov | MEXC | [Stocks Investment Guide] AI Computing Power Earnings Season: AMD, Intel, and SMCI Report Together—Who Will Dominate AI Computing?
  https://www.mexc.com/learn/article/-u-s-stocks-investment-guide-ai-computing-power-earnings-season-amd-intel-and-smci-report-together-who-will-dominate/1
  (page: did not load (403))
- Mon 30 Nov | Pluang | Intel investors urged to act by Jan 12 in securities class action over misleading PC market impact claims
  https://pluang.com/en/news-feed/rosen-law-firm-mengimbau-investor-intel-amankan-pengacara-gugatan-kelas
  (page: did not load (403))
- Sun 29 Nov | Pluang | Broadcom outshines Intel with strong growth and profits, making it the preferred chip stock for 2027.
  https://pluang.com/en/news-feed/broadcom-vs-intel-saham-teknologi-mana-yang-lebih-baik-untuk-2027-2
  (page: did not load (403))
- Sun 29 Nov | TradingKey | Intel Stock Forecast: $20 Billion Offering, AI Growth and Foundry Risks
  https://news.google.com/rss/articles/CBMiqAFBVV95cUxOUmhMdmthODlUYVdDY0FsamxBS2N6MlVxR3MyZjIxX0Z1QWxLUnY3dFU3OEVuT1FZV3l6ZUlCdlllUVUwaHRmQ19laUFIeUhISnJ2d1VkWEZLenQzYlBlWWY4aVd0R19sbG5xWUhvVlJ3bTF6WFZZVGQzQUIyZ1FtNVN1ZnctNTZwa1k
- Sun 29 Nov | Pluang | Billionaire Stephen Mandel bets big on AI stocks Amazon, Meta, TSMC, Alphabet, and Intel for growth.
  https://pluang.com/en/news-feed/investor-teknologi-miliarder-berinvestasi-besar-pada-5-saham-ai
- Sun 29 Nov | FinanceFeeds | Intel Stock $57.40: Down 12.7% in November Into Month-End
  https://financefeeds.com/intel-intc-stock-57-sunday-week-ahead-down-12-7-percent-in-november-bull-62-bear-51/
- Sun 29 Nov | NeoTeo | Intel’s government stake and grants: deal terms
  https://www.neoteo.com/en/intels-reported-stake-offer-and-what-the-89b-deal-covered
## LLY  (8 leads)
- Mon 30 Nov | 아시아경제 | "I Was Afraid to Get Mounjaro Shots"... Drugmaker in Uproar Over 'Diet Chocolate' Debuting in U.S.
  https://www.asiae.co.kr/en/article/2026113010361600078
  > "Not Mounjaro, but One Piece a Day for $189 a Month"... Drugmaker Fumes Over 'Diet Chocolate' Launch FDA-Unapproved Product; Eli Lilly: "Its Effects Have Not Been Verified" A cross-section of “Melt” chocolate containing particles encapsulated with GLP-1 drugs used to treat obesity. technology publication, on November 24 local time, U.S.
- Sun 29 Nov | TIKR.com | One Eli Lilly Drug Is “Outselling the Top AI Lab on the Planet.” And It Actually Makes Money
  https://www.tikr.com/blog/one-eli-lilly-drug-is-outselling-the-top-ai-lab-on-the-planet-and-it-actually-makes-money
  > - Peter Diamandis says Eli Lilly’s tirzepatide sold $44 billion in 2026’s first nine months, more than Anthropic’s $33.2 billion. - The profit gap is far wider than the sales gap: Lilly kept an adjusted 45.6% of 2025 revenue as operating income, and Anthropic had an operating loss in the third quarter. [Figures on the page: nine months; first half; one quarter. Check which one each figure is.]
- Sun 29 Nov | Oncodaily | Carlos Corrales Celebrates Promotion to Executive Director at Eli Lilly
  https://oncodaily.com/career/carlos-corrales-643112
  > Carlos Corrales, Executive Director of Eli Lilly and Company, shared on LinkedIn: “Time flies when you’re having fun and helping others! In the last 3 months, I’ve reached 5 years at Lilly and 19 years in Pharma and Medical Devices developing products that allow patients to live better lives.
Read 85 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, ABUK, ALCN, MFPC, EAST, EFIH, EMFD, AMOC, SKPC.
