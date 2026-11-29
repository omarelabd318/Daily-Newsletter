# Desk brief, Sunday, November 29, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 28s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-11-27 (23.81); Treasury yields to 2026-11-27 (10-year 4.94%).
- **valuation**: ok in 21s (GitHub Actions). LLY: $1.31tn, P/E (last 12 months) 43.6, Forecast P/E (fiscal 2026) 39.0 (the four quarters to Sep 2026)
- **movers**: ok in 17s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-10 LLY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 43.8
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 52 stocks, k 16.8%, median P/E 9.5; cheapest AMOC +96%, MASR +72%, ORWE +62%; dearest MOIN -67%, LCSW -70%, BTFH -70%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 72s (GitHub Actions). 
- **news**: ok in 95s (GitHub Actions). 
- **leads**: ok in 71s (GitHub Actions). 
- **sources**: english.mubasher.info: 4 failed, 0 needed a retry (fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 1 failed, 5 needed a retry (results_due.py).

## What moved (latest close against the one before)
- EGX30 50,311.78 (-0.00%); EGX70 EWI 16,886.20 (-0.00%); USD/EGP 54.91 (+0.16%); Gold 21K 5,810.00 (-0.17%); Brent 95.44 (-1.17%); S&P 500 7,297.49 (+1.60%); Nasdaq 24,129.50 (+2.31%); Bitcoin 59,513.00 (-0.10%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): INTC +5.4%, TSLA +5.2%, AMZN +4.0%, AVGO +3.8%, ORAS +3.5%, ORCL +3.1%, META +3.1%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - PHDC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 42, neither stretched nor washed out; the 50-day average crossed below the 200-day today.
    - AAPL: In an uptrend: above its 50-day average, which is above the 200-day; RSI 60, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - INTC: In a downtrend: below its 50-day average, which is below the 200-day; RSI 40, neither stretched nor washed out; the 50-day average crossed below the 200-day today.
    - META: No clear trend: 6.3% below its 50-day average and 0.3% above the 200-day; RSI 50, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - NFLX: In a downtrend: below its 50-day average, which is below the 200-day; RSI 45, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - NVDA: In a downtrend: below its 50-day average, which is below the 200-day; RSI 38, neither stretched nor washed out; the 50-day average crossed below the 200-day today.
    - TSLA: Turning up: above both its 50-day average (5.9% over) and its 200-day (5.0% over), though the 50-day is still below the 200-day; RSI 56, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - WMT: Turning up: above both its 50-day average (12.2% over) and its 200-day (11.7% over), though the 50-day is still below the 200-day; RSI 72, stretched after a run: above 70; momentum turned up 1 sessions ago (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- None: every one has a reason or is under 5%.

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-11-26 (TradingView's closes; Mubasher's list refused), 192 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (204)
US: 2026-11-27, 840 companies
US week and month: US companies worth $10bn or more (840)
EGX30 heatmap: 2026-11-26, 31 members
US heatmap: 2026-11-27, 100 members
Market values: 39 of 39 updated

# EGX 2026-11-26
## ACAP +12.9%  A Capital Holding
- no headlines found
## VERT +6.9%  Vertika for Industry & Trade
- no headlines found
## LUTS +6.5%  Lotus For Agricultural Investments And Development
- no headlines found
## MAAL +5.6%  Marseilla Al Masreia Al Khalegeya for Holding Investment
- no headlines found
## RAYA +5.2%  Raya Holding for Financial Investments
- no headlines found
## MPCI -6.2%  Memphis Pharmaceutical & Chemical Industries
- no headlines found
## CRST -6.1%  Creast mark For Contracting
- no headlines found
## ZEOT -4.1%  Extracted Oils & Derivatives
- no headlines found
## GTWL -3.3%  Goldentex
- no headlines found
## KABO -3.2%  El Nasr Clothing & Textiles
- no headlines found

# US 2026-11-27
## XP +18.1%  XP
- Sat 28 Nov | Yahoo! Finance Canada | XP Dec 2026 15.500 call (XP261204C00015500) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/XP261204C00015500/
- Sat 28 Nov | Yahoo Finance UK | XP Nov 2026 35.000 call (XP261127C00035000) interactive stock chart
  https://uk.finance.yahoo.com/quote/XP261127C00035000/chart/
- Sat 28 Nov | Yahoo Finance UK | XP Nov 2026 15.500 call (XP261127C00015500) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/XP261127C00015500/
- Sat 28 Nov | MarketBeat | XP (NASDAQ:XP) Stock Moved Down to Strong Sell by Zacks Research
  https://www.marketbeat.com/instant-alerts/analyst-xp-nasdaq-xp-stock-moved-down-to-strong-sell-by-zacks-research-2026-11-28/
## SNDK +16.0%  Sandisk
- Sun 29 Nov | Wisevoter | Sandisk Rebounds 16% After Steep November Slide
  https://wisevoter.com/world/us/2026/11/29/sandisk-stock-rebounds-after-november-selloff
- Sun 29 Nov | FinanceFeeds | Sandisk Stock $85.36: Down 41% in November Before UBS Talk
  https://financefeeds.com/sandisk-sndk-stock-85-sunday-week-ahead-down-41-percent-in-november-ubs-talk-2-december-bull-94-bear-73/
- Sat 28 Nov | Yahoo Finance | Sandisk Is Still Up 188% in 2026, 71% Below Its June High. Is a Flash Bust Priced In?
  https://finance.yahoo.com/markets/stocks/articles/sandisk-still-188-2026-71-142942299.html
- Sat 28 Nov | TradingKey | Sandisk Stock Forecast: Can AI Storage Demand Justify SNDK's Premium Valuation Ahead of Earnings?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262058526-sandisk-stock-forecast-ai-storage-demand-q4-earnings-preview-tradingkey
## COHR +14.1%  Coherent
- Sat 28 Nov | Yahoo! Finance Canada | Coherent Corp. (COHR) Stock Forecasts
  https://ca.finance.yahoo.com/research/reports/MS_0P000002S3_AnalystReport_1795568364000/
- Sat 28 Nov | Moomoo | Stephen Pagliuca เพิ่มสัดส่วนการถือหุ้นใน Coherent ขึ้นอีก 169%
  https://www.moomoo.com/th/news/post/1006063215/stephen-pagliuca-bought-169-more-shares-in-coherent
- Sat 28 Nov | ad-hoc-news.de | Coherent stock gains 19.53% in week through November 27
  https://www.ad-hoc-news.de/boerse/news/corporate-news/coherent-stock-gains-19-53-in-week-through-november-27/70564347
- Sat 28 Nov | Yahoo Finance | Coherent Corp. (COHR) Pulls Off a Jaw-Dropping Comeback
  https://finance.yahoo.com/markets/stocks/articles/coherent-corp-cohr-pulls-off-062107786.html
## ANT +11.0%  Anthropic, PBC
- Sat 28 Nov | Yahoo! Finance Canada | Anthropic, PBC (ANT) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/ANT/
- Fri 27 Nov | Yahoo Finance | Anthropic, PBC (ANT) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P00035T2Z_AnalystReport_1795778438000/
- Thu 26 Nov | Yahoo! Finance Canada | Anthropic, PBC (1ANT.MU) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/1ANT.MU/
## ALAB +8.7%  Astera Labs
- Sun 29 Nov | Simply Wall St | Astera Labs (ALAB) Expands Hyve Partnership, Is The Pullback A Valuation Opportunity?
  https://simplywall.st/stocks/us/semiconductors/nasdaq-alab/astera-labs/news/astera-labs-alab-expands-hyve-partnership-is-the-pullback-a
- Sat 28 Nov | MarketBeat | 1,242,311 Astera Labs, Inc. $ALAB Shares Acquired by Atreides Management LP
  https://www.marketbeat.com/instant-alerts/filing-1242311-astera-labs-inc-alab-shares-acquired-by-atreides-management-lp-2026-11-28/
- Fri 27 Nov | MarketBeat | Astera Labs (NASDAQ:ALAB) Shares Climb 7.6% - Still a Buy?
  https://www.marketbeat.com/instant-alerts/price-astera-labs-nasdaq-alab-shares-climb-76-still-a-buy-2026-11-27/
- Fri 27 Nov | Simply Wall St | What Astera Labs Holders Bought Into
  https://simplywall.st/stocks/us/semiconductors/nasdaq-alab/astera-labs/news/what-astera-labs-holders-bought-into
## WSO.B -5.4%  Watsco
- Fri 27 Nov | شبكة تواصل الإخبارية | Why Is Watsco (WSO) up 6.7% since last earnings report? | FXStreet
  https://twaslnews1.twaslnews.com/8378001/
- Thu 26 Nov | TIKR.com | A $1,200,000 Portfolio in Watsco, Truist and Eversource Pays $51,753 a Year in Dividends. Here’s What Happens if One Cuts
  https://www.tikr.com/blog/a-1200000-portfolio-in-watsco-truist-and-eversource-pays-53196-a-year-in-dividends-heres-what-happens-if-one-cuts
- Thu 26 Nov | Yahoo! Finance Canada | Watsco, Inc. (WSO) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/WSO/
## VRTX -5.2%  Vertex Pharmaceuticals Incorporated
- Fri 27 Nov | Blockonomi | Vertex Pharma (VRTX) Stock: Falls 5% as FDA Delays Kidney Drug Approval Decision
  https://blockonomi.com/vertex-pharma-vrtx-stock-falls-5-as-fda-delays-kidney-drug-approval-decision/
- Fri 27 Nov | Reuters | Vertex Pharma falls after FDA extends review of kidney disease drug
  https://www.reuters.com/legal/litigation/vertex-pharma-falls-after-fda-extends-review-kidney-disease-drug-2026-11-27/
- Fri 27 Nov | Kalkine Media | Vertex Pharmaceuticals Director Alan Garber to Sell 1,291 Shares After Option Exercise
  https://kalkinemedia.com/us/news/announcements/vertex-pharmaceuticals-director-alan-garber-to-sell-1291-shares-after-option-exercise
- Fri 27 Nov | Benzinga | Vertex Faces FDA Delay for Povetacicept, Analyst Sees Likely Approval
  https://www.benzinga.com/analyst-stock-ratings/analyst-color/26/11/63674157/vertex-faces-fda-delay-for-povetacicept-analyst-sees-likely-approval
## FRHC -3.7%  Freedom Holding
- Sat 28 Nov | GuruFocus | Is Freedom Holding Corp (FRHC) a Bargain After 3.7% Drop? GF Val
  https://www.gurufocus.com/news/9229143/is-freedom-holding-corp-frhc-a-bargain-after-37-drop-gf-value-says-undervalued
- Fri 27 Nov | GuruFocus | Freedom Holding (FRHC) Valuation Review: Is the Stock Fairly Pri
  https://www.gurufocus.com/news/9229008/freedom-holding-frhc-valuation-review-is-the-stock-fairly-priced-near-169
- Fri 27 Nov | Yahoo Finance | Binance lists Freedom Holding token as Turlov's crypto partnership deepens
  https://finance.yahoo.com/markets/crypto/articles/binance-lists-freedom-holding-token-175126972.html
- Thu 26 Nov | Pluang | Binance lists tokenized Freedom Holding shares, broadening global investor access.
  https://pluang.com/en/news-feed/tokenized-security-terkait-saham-freedom-holding-corp-terdaftar-di-binance
## BSP -2.7%  Bending Spoons S.p.A
- Fri 27 Nov | MarketBeat | Bending Spoons (NASDAQ:BSP) Stock Falls 4.4% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-bending-spoons-nasdaq-bsp-stock-falls-44-time-to-sell-2026-11-27/
- Fri 27 Nov | Barchart.com | Bending Spoons Is Buying Mailchimp. How to Play BSP Stock After the $3.6B Deal.
  https://www.barchart.com/story/news/9033394/bending-spoons-is-buying-mailchimp-how-to-play-bsp-stock-after-the-3-6b-deal
## SJM -2.5%  J.M. Smucker
- Fri 27 Nov | MarketWatch | J.M. Smucker Co. stock underperforms Friday when compared to competitors
  https://www.marketwatch.com/data-news/j-m-smucker-co-stock-underperforms-friday-when-compared-to-competitors-941d16b5-649c1c7ec6f2
- Fri 27 Nov | Kalkine Media | How Did Cost Cuts and Tariff Refunds Drive a Big Earnings Beat at J.M. Smucker (NYSE:SJM)?
  https://kalkinemedia.com/us/stocks/consumer/how-did-cost-cuts-and-tariff-refunds-drive-a-big-earnings-beat-at-jm-smucker-nysesjm
- Fri 27 Nov | CryptoRank | Wrapped J.M. Smucker Tokenized Stock (xStock): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/wrapped-jm-smucker-tokenized-stock-xstock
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

## Views
- due 2026-11-30: Telecom Egypt holds its ground into MSCI's November 30 inclusion (on track)
- due 2026-11-30: Gas rationing keeps fertilizer stocks under pressure through November (on track)
    Views: nothing to change.

## Fair value
- Changed since the last run: EAST +14% -> +35% (medium -> medium); ORHD +34% -> +31% (medium -> high); ISPH -0% -> +21% (medium -> medium); SCEM +22% -> +18% (medium -> high); MHOT new at -12%.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.5, +96%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, EAST, MCQE, ADIB, MHOT, MTIE, RAYA, AMIA, BINV.

## Due today
- Light run (no session since Saturday's desk): carry both sections over, update only news, the week ahead and views due; no movers' reasons; side sessions only if there is work for them.
- Sunday: write the desk's note for two more stocks (15 still without one; next: AVGO, AAPL), and read the whole fair-value table for figures that cannot be right.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-11-29. Open each story before using it.
## COMI  (7 leads)
- Sat 28 Nov | Investing.com | أكثر الأسهم متابعة في نوفمبر: إنفيديا تهبط 26% وأرامكو والتجاري الدولي أمام اختبار
  https://sa.investing.com/news/stock-market-news/article-3455388
  (page: did not load (403))
- Sat 28 Nov | اتحاد بنوك مصر | البنك التجاري الدولي – مصر يشهد تداولات بقيمة 1.661 مليار جنيه خلال الأسبوع الماضي
  https://febanks.com/1358106/
  > تصدر سهم كرستمارك للمقاولات والتطوير العقاري قائمة تداولات أسهم السوق الرئيسي المتداولة، بدون صفقات، خلال تعاملات الأسبوع الماضي، بقيمة تداولات نحو 4.002 مليار جنيه، وحجم تداولات بلغ 2.700 مليار ورقة مالية. وجاء سهم البنك التجاري الدولي مصر في المركز الثاني بقيمة تداولات بلغت 1.661 مليار جنيه بحجم تداول بلغ 13.159 مليون ورقة مالية.
- Fri 27 Nov | بوابة المصرف | القاهرة ينتزع عرش النمو في الاستثمارات المالية.. والتجاري الدولي يتصدر الحجم
  https://www.almasraf.news/القاهرة-ينتزع-عرش-النمو-في-الاستثمارا/
  > في سباق مصرفي تجاوزت فيه المحافظ الاستثمارية حاجز التريليوني جنيه، أعادت البنوك المدرجة بالبورصة المصرية رسم خريطة المنافسة في الاستثمارات المالية خلال الأشهر التسعة الأولى من 2026، بعدما أضافت 340.83 مليار جنيه إلى محافظها، وسط صعود بنك القاهرة إلى قمة معدلات النمو، واحتفاظ البنك التجاري الدولي بأكبر محفظة استثمارية بين البنوك محل المقارنة.
## TMGH  (8 leads)
- Sat 28 Nov | صحيفة اخبارنا | طلعت مصطفى تطرح وحدات في «ذا سباين» و«شرم باي» بفترات سداد تصل إلى 16 عاما
  https://www.akhbrna.ae/economy/tlat-mstfa-ttrh-whdat-fy/
  > أطلقت مجموعة طلعت مصطفى عروضا محدودة المدة على وحدات في مشروعي «ذا سباين» و«شرم باي»، تجمع بين أنظمة سداد معلنة ومزايا تشمل الإقامة في منتجع فورسيزونز شرم الشيخ وإهداء سيارات لعدد من العملاء الجدد. تسري الحملة على عدد محدود للغاية من الوحدات في المشروعين لمدة 6 أيام، اعتبارا من 28 نوفمبر حتى 3 ديسمبر.
- Sat 28 Nov | الاستاد الرياضي | مجموعة طلعت مصطفى تطلق عروضًا حصرية على «ذا سباين» و«شرم باي» لفترة محدودة
  https://www.alestad.com/171233/مجموعة-طلعت-مصطفى-تطلق-عروضًا-حصرية-عل/
  > أطلقت مجموعة طلعت مصطفى عروضًا حصرية لفترة محدودة على مشروعي «ذا سباين» و«شرم باي»، ضمن جهودها لتقديم تجارب مبتكرة للعملاء. تتضمن هذه العروض مزايا استثنائية، حيث يُمكن للعملاء امتلاك وحدات سكنية مع خيارات سداد مرنة، إضافة إلى باقات فاخرة تضيف قيمة حقيقية للتجربة.
- Sat 28 Nov | Masrawy | مجموعة طلعت مصطفى تطلق عروضًا حصرية على ذا سباين وشرم باي لمدة 6 أيام
  https://www.masrawy.com/news/realestate-news/details/2026/11/28/3085763/مجموعة-طلعت-مصطفى-تطلق-عروض-ا-حصرية-على-ذا-سباين-وشرم-باي-لمدة-6-أيام?amp
  > مجموعة طلعت مصطفى تطلق عروضًا حصرية على ذا سباين وشرم باي لمدة 6 أيام أطلقت مجموعة طلعت مصطفى عروضًا حصرية لفترة محدودة على مشروعي ذا سباين، وشرم باي، في خطوة تستهدف تقديم مزايا وتسهيلات استثنائية للعملاء، وطرح تجربة جديدة لشراء وامتلاك العقارات في السوق المصرية. [Figures on the page: nine months; one quarter. Check which one each figure is.]
## ETEL  (8 leads)
- Sun 29 Nov | اليوم السابع | المصرية للاتصالات تشارك في ملتقى التوظيف الأول لمبادرة «الرواد الرقميون – DIGILIANS»
  https://www.youm7.com/story/2026/11/29/المصرية-للاتصالات-تشارك-في-ملتقى-التوظيف-الأول-لمبادرة-«الرواد-الرقميون/7636183
  > شاركت المصرية للاتصالات في فعاليات ملتقى التوظيف الأول لمبادرة «الرواد الرقميون – DIGILIANS Job Fair 2026»، الذي أقيم بمقر الأكاديمية العسكرية، بحضور المهندس رأفت هندي، وزير الاتصالات وتكنولوجيا المعلومات، واللواء أركان حرب محمد صلاح التركي، مدير الأكاديمية العسكرية، وبمشاركة نخبة من كبرى الشركات العاملة في قطاع التكنولوجيا.
- Sat 28 Nov | الاستاد الرياضي | المصرية للاتصالات تشارك في ملتقى التوظيف لمبادرة الرواد الرقميون
  https://www.alestad.com/171454/المصرية-للاتصالات-تشارك-في-ملتقى-التو/
  > المصرية للاتصالات في ملتقى التوظيف شاركت المصرية للاتصالات في ملتقى التوظيف الأول لمبادرة “الرواد الرقميون – DIGILIANS”، حيث تهدف هذه المبادرة إلى تعزيز المهارات الرقمية للشباب، تعتبر المشاركة فرصة هامة للتواصل مع الأجيال الجديدة.
- Sat 28 Nov | الدليل المصري | المصرية للاتصالات توقع بروتوكول تعاون لدعم الرواد الرقميون
  https://nile.egypt140.com/54789/المصرية-للاتصالات-توقع-بروتوكول-تعاو/
  > شاركت المصرية للاتصالات في ملتقى التوظيف الأول لمبادرة الرواد الرقميون DIGILIANS Job Fair 2026 الذي أقيم بمقر الأكاديمية العسكرية وشهد توقيع بروتوكول تعاون مع وزارة الاتصالات وتكنولوجيا المعلومات لتعزيز تأهيل الكوادر الرقمية. يهدف البروتوكول إلى دعم التعاون بين الجانبين في بناء القدرات وإعداد الشباب بالمهارات المطلوبة لسوق العمل في قطاع الاتصالات وتكنولوجيا المعلومات.
- Sat 28 Nov | Submarine Networks | Telecom Egypt Advances Egypt’s Eastern Digital Corridor with Sharm El Sheikh–Taba Subsea Cable
  https://www.submarinenetworks.com/en/systems/asia-europe-africa/sharm-el-sheikh–taba/telecom-egypt-advances-sharm-ei-sheikh-taba-subsea-cable
  > Technical & Architectural Specifications | Parameter | Sharm El Sheikh–Taba Cable Specification | | Route & Length | Spans approximately 200 km along the eastern coastline of the Sinai Peninsula in the Gulf of Aqaba, linking Sharm El Sheikh (at the southern tip of Sinai) directly to Taba (near the Jordanian border).
- Thu 26 Nov | برلمانى | وزير الاتصالات يطلق مبادرة لمضاعفة تبرعات المواطنين بالتعاون مع شركات المحمول الأربعة.. جنيه المواطن قصاد جنيه من الشركة.. والمصرية للاتصالات تساهم فى توفير الأدوية والأجهزة والمستلزمات اللازمة للمستشفيات
  https://www.parlmany.com/News/2/621705/وزير-الاتصالات-يطلق-مبادرة-لمضاعفة-تبرعات-المواطنين-بالتعاون-مع-شركات
- Thu 26 Nov | اخبارك نت | المصرية للاتصالات تنعى ضحايا حادث الوراق وتضاعف تبرعات WE Pay لدعم المصابين | أموال الغد
  https://www.akhbarak.net/news/details/49572829/4/المصرية-للاتصالات-تنعى-ضحايا-حادث-الوراق-وتضاعف-تبرعات-we-pay-لدعم-المصابين-أموال-الغد
- Thu 26 Nov | مجلة أرقام | المصرية للاتصالات تضاعف تبرعات عملائها عبر WE Pay لدعم ضحايا ومصابي حريق الوراق
  https://arqam.news/612974/
- Thu 26 Nov | followict | «المصرية للاتصالات» تضاعف تبرعات عملاء «WE PAY» لدعم مصابي حادث دائري الوراق
  https://followict.news/المصرية-للاتصالات-تضاعف-تبرعات-عمل/
## PHDC  (8 leads)
- Fri 27 Nov | اوان مصر | ضبط عامل تشطيبات سرق مجوهرات وأموالًا من فيلا بالم هيلز في 6 أكتوبر
  https://www.awanmasr.com/ضبط-عامل-تشطيبات-سرق-مجوهرات-وأموالًا/
  (page read: it never names the company, so probably not about it: skip)
- Thu 26 Nov | خاص عن مصر | "بالم هيلز" تتعثر في مشروع أبوظبي.. وياسين منصور يبحث عن أرض بديلة في الإمارات
  https://aboutmsr.com/بالم-هيلز-تتعثر-في-مشروع-أبوظبي-وياسي/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 26 Nov | صحيفة اخبارنا | بالم هيلز: عقد مشروع أبوظبي لم يعد ساريا لعدم توصيل المرافق
  https://www.akhbrna.ae/economy/balm-hylz-aqd-mshrwa-abwzby/
  > أعلنت شركة بالم هيلز للتعمير أن عقد المساطحة الخاص بمشروعها في إمارة أبوظبي لم يعد ساريا، بعد انقضاء الموعد النهائي المحدد لاستيفاء الشروط المسبقة الواردة فيه.
## SWDY  (2 leads)
- Sat 28 Nov | Rass El Mal | «السويدي إليكتريك» توسّع استثماراتها في الجزائر.. مشاريع للسيارات الكهربائية والألمنيوم
  https://rasselmal.com/السويدي-إليكتريك-توسّع-استثماراته/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 26 Nov | جريدة باور نيوز الاخبارية | السويدي للمرافق توقع مذكرة تفاهم مع شنايدر إلكتريك لتعزيز التعاون في كفاءة الطاقة وتطوير الشبكات والتحول الرقمي
  https://powernews.cc/?p=295127
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## ORAS  (2 leads)
- Fri 27 Nov | PropNewsTime | Orascom Construction completes OCI combination, issues 97,201,359 new shares
  https://propnewstime.com/latestnewsstories/NDEwNjk=/orascom-construction-completes-oci-combination-issues-97-201-359-new-shares
  > The Gulf conflict has disrupted global supply chains, pushed... REITs have changed the way commercial real estate is owned a... Orascom Construction PLC has completed its acquisition of OCI Rembrandt Holdings B.V. As consideration, Orascom Construction issued and allotted 97,201,359 new shares to OCI, lifting its issued share capital from 110,243,935 to 207,445,294 shares.
- Thu 26 Nov | EnterpriseAM | Orascom Construction closes OCI deal as NMDC Energy pushes into deepwater fabrication
  https://enterpriseam.com/menaplus/2026/11/27/orascom-construction-closes-oci-deal-as-nmdc-energy-pushes-into-deepwater-fabrication/
  > M&A WATCH- Nassef Sawiris’ two listed companies are back under the same roof: ADX- and EGX-listed Orascom Construction closed its acquisition of OCI Rembrandt Holdings from Dutch-listed OCI Global on Wednesday, according to statements (here, pdf and here, pdf).
## FWRY  (3 leads)
- Fri 27 Nov | صحيفة الوطن | بيت التمويل الكويتي – البحرين وBede البحرين يطلقان بنجاح التكامل الفوري لخدمات صرف العملات الأجنبية
  https://alwatannews.net/bahrain/article/4095197/بيت-التمويل-الكويتي-البحرين-وbede-البحرين-يطلقان-بنجاح-التكامل-الفوري-لخدمات-صرف-العملات-الأجنبية
  (page: did not load (403))
- Thu 26 Nov | شبكة تواصل الإخبارية | تجارة أفريقيا البينية ترتفع 6% إلى 213.8 مليار دولار.. والمدفوعات الفورية تتضاعف 3 مرات
  https://twaslnews1.twaslnews.com/8349675/
  (page: did not load (403))
- Thu 26 Nov | الشرق بلومبرغ | تجارة أفريقيا البينية تنتعش والمدفوعات الرقمية الفورية تتضاعف 3 مرات
  https://asharqbusiness.com/amp/banks/158062/تجارة-أفريقيا-البينية-تنتعش-والمدفوعات-الرقمية-تتضاعف-3-مرات/
  > ارتفعت قيمة التجارة البينية بين دول أفريقيا بنحو 6% العام الماضي لتبلغ 213.8 مليار دولار، لكنها لم تشكل سوى 14.6% من إجمالي تجارة القارة، في ظل التحديات التي تعترض التكامل الاقتصادي الإقليمي، وفقاً لدراسة.
## HRHO  (6 leads)
- Sun 29 Nov | Vietnam.vn | تستغل حقائب هيرميس وأحذية نايكي جنون لعبة GTA VI.
  https://www.vietnam.vn/ar/tui-hermes-giay-nike-an-theo-con-sot-gta-vi
  (page read: it never names the company, so probably not about it: skip)
- Sat 28 Nov | جريدة الدستور | "مصر لتأمينات الحياه" تُعلن 12.80 جنيه سعرًا للسهم.. و"إى اف جي هيرميس" مديرًا للطرح الأوحد
  https://www.dostor.org/5793695
  (page: did not load (403))
- Sat 28 Nov | سي نيوز | «إي إف جي هيرميس» تقود طرح مصر لتأمينات الحياة بقيمة 9.6 مليار جنيه في البورصة
  https://www.cnewsarab.com/إي-إف-جي-هيرميس-تقود-طرح-مصر-لتأمينات/
  > تولت شركة إي إف جي هيرميس لترويج وتغطية الاكتتاب دور المنسق الدولي الأوحد ومدير الطرح الأوحد للطرح العام الأولي لشركة مصر لتأمينات الحياة في البورصة المصرية، والذي تبلغ قيمته الإجمالية 9.6 مليار جنيه، بسعر نهائي 12.80 جنيه للسهم.
- Sat 28 Nov | almotawwer.com | مصر لتأمينات الحياة تحسم سعر الطرح بالبورصة عند 12.80 جنيه للسهم.. و«إي إف جي هيرميس» تقود العملية بقيمة 9.6 مليار جنيه
  https://almotawwer.com/stock-exchange-and-stocks/335631/
  > أعلنت اليوم شركة مصر لتأمينات الحياة ش.م.م (“مصر لتأمينات الحياة” أو “الشركة” أو “المُصدر”)، إحدى الشركات الرائدة في مجال تأمينات الحياة في مصر وصاحبة تاريخ يمتد إلى 126 عاماً، عن تحديد 12.80 جنيه للسهم العادي الواحد (“سعر الطرح”) سعراً نهائياً للطرح العام الأولي (“الطرح العام الأولي” أو “الطرح”) لعدد 750,000,000 سهم من أسهمها العادية القائمة، ...
- Sat 28 Nov | التعمير | مصر لتأمينات الحياة تحدد 12.80 جنيه سعراً نهائياً للسهم في البورصة.. و«إي إف جي هيرميس» تتولى إدارة الطرح
  https://eltaameer.com/archives/487174
- Thu 26 Nov | الشرق بلومبرغ | "إي إف جي هيرميس" تتوسع في استشارات الديون مع تباطؤ الاكتتابات
  https://asharqbusiness.com/amp/financing-and-investment/157880/ركود-الاكتتابات-بالشرق-الأوسط-يدفع-efg-نحو-استشارات-الديون/
## JUFO  (5 leads)
- Sun 29 Nov | جريدة المستقبل | جهينة تؤجل زيادة أسعار اللبن لأجل غير مسمى
  https://www.elmostaqbal.com/880271/جهينة-تؤجل-زيادة-أسعار-اللبن-لأجل-غير-م/
  > تراجعت شركة “جهينة” عن تنفيذ الزيادة المقررة على بعض منتجات الألبان. وذلك بعد تأجيل تطبيق القائمة الجديدة التي كان من المفترض أن تبدأ أمس السبت 28 نوفمبر 2026، مما يعني أن الأسعار الحالية ستبقى سارية في الأسواق والمتاجر حتى إشعار آخر. حليب جهينة 1 لتر
- Sat 28 Nov | برلمانى | ضعف الإنترنت وفصل سنترال جهينة عن طهطا أمام لجنة الاتصالات وتكنولوجيا المعلومات بالنواب
  https://www.parlmany.com/News/4/621838/ضعف-الإنترنت-وفصل-سنترال-جهينة-عن-طهطا-أمام-لجنة-الاتصالات
  (page: only 65 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 28 Nov | مجلة البوصلة الاقتصادية | تأجيل زيادة أسعار ألبان جهينة التي تصل إلى 17%.. والتطبيق لحين إشعار آخر
  https://alboslanews.com/زراعة/تأجيل-زيادة-أسعار-ألبان-جهينة-التي-تصل-إلى-17-والتطبيق-لحين-إشعار-آخر-431651
  > تأجيل زيادة أسعار ألبان جهينة التي تصل إلى 17%.. والتطبيق لحين إشعار آخر السبت 28 نوفمبر 2026 -03:52 تأجل تطبيق الزيادة الجديدة في أسعار عدد من منتجات ألبان جهينة، والتي كان من المقرر بدء العمل بها اليوم السبت 28 نوفمبر 2026، وذلك لحين إشعار آخر، بحسب ما تم تداوله بشأن قرار التأجيل.
## MFPC  (1 leads)
- Fri 27 Nov | الجمهور الإخباري | موبكو دمياط.. قلعة الأسمدة المصرية تدعم الزراعة والتصدير وتنافس الأسواق العالمية بقوة
  https://www.algomhor.com/518551
  > قلعة الأسمدة المصرية تدعم الزراعة والتصدير وتنافس الأسواق العالمية بقوة تواصل صناعة الأسمدة المصرية ترسيخ مكانتها باعتبارها إحدى أهم الصناعات الاستراتيجية الداعمة للأمن الغذائي والصادرات، ويأتي مجمع شركة مصر لإنتاج الأسمدة «موبكو» بمحافظة دمياط في مقدمة القلاع الصناعية التي تعكس قدرة مصر على تحويل مواردها الطبيعية إلى منتجات ذات قيمة مضافة مرتفعة.
## EFIH  (1 leads)
- Thu 26 Nov | أهل مصر | إي فاينانس تنعي ضحايا حادث الدائري ـ الوراق
  https://ahlmasrnews.com/news/technology/13507424/إي-فاينانس-تنعي-ضحايا-حادث-الدائري-ـ-الوراق
  > نعت مجموعة إي فاينانس للاستثمارات المالية والرقمية ضحايا حادث الدائري ـ الوراق الأليم بكل مشاعر الحزن والأسى. وتتقدم مجموعة إي فاينانس برئاسة إبراهيم سرحان رئيس مجلس الإدارة بخالص التعازي والمواساة لأسر الضحايا، داعين الله أن يتغمدهم بواسع رحمته، وأن يمنّ على المصابين بالشفاء العاجل.
## EMFD  (1 leads)
- Thu 26 Nov | أصول مصر | الأسهم العقارية بالبورصة المصرية.. مدينة مصر وإعمار مصر تتصدران الارتفاعات الخميس
  https://www.osoulmisrmagazine.com/453519
  > الأسهم العقارية بالبورصة المصرية.. مدينة مصر وإعمار مصر تتصدران الارتفاعات الخميس سجلت أسهم الشركات العقارية المقيدة بالبورصة المصرية أداءً إيجابيًا خلال ختام تعاملات جلسة اليوم الخميس، إذ ارتفعت أسعار أسهم 5 شركات، مقابل تراجع سهمين، بينما استقرت 3 أسهم دون تغيير.
## BQDC  (8 leads)
- Sun 29 Nov | آراب فاينانس | بنك القاهرة يطرح شهادات بريمو 3 سنوات ذات العائد الثابت
  https://www.arabfinance.com/ar/news/newdetails/بنك-القاهرة-يطرح-شهادات
  > آراب فاينانس: أعلن بنك القاهرة (BQDC) عن طرح شهادات الادخار «بريمو» ذات العائد الثابت لمدة ثلاث سنوات بالجنيه المصري، بمعدلات عائد تنافسية تصل إلى 19.75% سنويًا، في خطوة تعكس حرص البنك على مواصلة تقديم حلول ادخارية متنوعة تلبي احتياجات العملاء وتواكب تطلعاتهم المالية، حسبما ذكر البيان المرسل بتاريخ 24 نوفمبر.
- Sat 28 Nov | بوابة الأهرام | بنك القاهرة يطلق شبكة شركاء SME+ لتقديم عروض حصرية لعملاء المشروعات الصغيرة والمتوسطة
  https://www.ahram.org.eg/Daily/News/205786/117/1037133/الأحد-الأقتصادي/بنك-القاهرة-يطلق-شبكة-شركاء-SME-لتقديم-عروض-حصرية .aspx
  (page: did not load (403))
- Sat 28 Nov | Dailynewsegypt | Banque du Caire launches SME+ Partner Network to support business growth, competitiveness
  https://dailynewsegypt.com/2026/11/28/banque-du-caire-launches-sme-partner-network-to-support-business-growth-competitiveness/
  > Banque du Caire has launched its SME+ Partner Network as part of a strategic initiative to strengthen its non-financial services ecosystem and expand the value-added services available to small and medium-sized enterprise (SME) customers.
## EGAL  (2 leads)
- Sat 28 Nov | المصري اليوم | حسين عيسى: فصل الملكية عن الإدارة أساس استغلال أصول الدولة.. و«مصر للألومنيوم» تحقق أرباحًا بقيمة 17 مليار جنيه
  https://www.almasryalyoum.com/news/details/4422829
  > حسين عيسى: فصل الملكية عن الإدارة أساس استغلال أصول الدولة.. و«مصر للألومنيوم» تحقق أرباحًا بقيمة 17 مليار جنيه
- Thu 26 Nov | جريدة باور نيوز الاخبارية | وفد رفيع المستوى من الاتحاد العام لنقابات عمال مصر في زيارة ميدانية لشركة مصر للألومنيوم بنجع حمادي
  https://powernews.cc/?p=295167
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EFID  (4 leads)
- Thu 26 Nov | أصول مصر | إيديتا تضخ 25 مليون دولار في العراق لإنشاء مصنع جديد
  https://www.osoulmisrmagazine.com/453511
  > إيديتا تضخ 25 مليون دولار في العراق لإنشاء مصنع جديد تعتزم شركة إيديتا للصناعات الغذائية ضخ استثمارات بقيمة 25 مليون دولار في السوق العراقية، بالتعاون مع مؤسسة التمويل الدولية (IFC)، لإنشاء مصنع جديد وتشغيل خطوط إنتاج إضافية، بما يرفع طاقتها الإنتاجية في العراق إلى أكثر من مثلي مستواها الحالي خلال العامين المقبلين.
- Thu 26 Nov | جريدة حابي | إيديتا تستثمر 25 مليون دولار لمضاعفة طاقتها الإنتاجية في العراق بالشراكة مع IFC
  https://hapijournal.com/2026/11/26/إيديتا-تستثمر-25-مليون-دولار-لمضاعفة-طاق/
  > رنا ممدوح _ أعلنت شركة إيديتا للصناعات الغذائية ومؤسسة التمويل الدولية (IFC)، عن استثمار بقيمة 25 مليون دولار للتوسع في تصنيع الأغذية محليًا في العراق، وتوفير فرص عمل، وتعزيز سلاسل التوريد المحلية. استكمال تشغيل خطوط إنتاج جديدة ومصنع جديد في العراق خلال العامين المقبلين
- Thu 26 Nov | Dealroom | Edita takes $25M IFC loan to double Iraq food output
  https://app.dealroom.co/news/note/edita-takes-25m-ifc-loan-to-double-iraq-food-output
  (page: did not load (403))
- Thu 26 Nov | Milling Middle East & Africa | Edita, IFC partner in US$25M investment to expand food manufacturing in Iraq
  https://millingmea.com/edita-ifc-partner-in-us25m-investment-to-expand-food-manufacturing-in-iraq/
  > The financing will help Edita more than double its production capacity in Iraq and fully commission new production lines and a new plant in Iraq within the next two years.
## AAPL  (8 leads)
- Sat 28 Nov | Investor's Business Daily | Apple, Amgen Lead 5 Dow Jones Stocks Near Buy Points
  https://www.investors.com/news/apple-stock-amgen-dow-jones-stocks-buy-points-bullish-traits/
  > Apple stock leads five Dow Jones stocks to watch this coming week, all showing resilience in a challenging market, and all but one in buy zones. These blue-chip giants benefited from solid earnings and a defensive market rotation out of artificial-intelligence stocks.
- Sat 28 Nov | Yahoo Finance | Apple’s COO Has Now Filed to Sell $39 Million of Stock in 3 Days
  https://finance.yahoo.com/markets/stocks/articles/apple-coo-now-filed-sell-121837915.html
  > - Apple COO Sabih Khan filed to sell 110,000 shares worth about $39 million, but only the first half is confirmed sold. - The combined sale equals about 10% of Khan's holdings, meaningful for him but immaterial next to Apple's $5 trillion market cap.
- Fri 27 Nov | 24/7 Wall St. | Apple (AAPL) Stock Hits New 52-Week High
  https://247wallst.com/cards/apple-aapl-enriched-price-move-01m8fpdg9ay406pshc2gg2xby9
  (page: only 50 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## MSFT  (8 leads)
- Sun 29 Nov | TheStreet | Bill Ackman’s Microsoft sale hides a surprising $310 bet
  https://www.thestreet.com/investing/bill-ackmans-microsoft-sale-hides-a-surprising-310-bet
  (page: did not load (403))
- Sat 28 Nov | The Motley Fool | Is Microsoft Office's Moat In Trouble?
  https://www.fool.com/investing/2026/11/28/is-microsoft-office-s-moat-in-trouble/
  > In this episode of Motley Fool Hidden Gems Investing, Motley Fool contributors Travis Hoium, Lou Whiteman, and Rachel Warren discuss: - Anthropic challenges Microsoft. - Microsoft's enterprise moat. When you're ready to invest, check out this top 10 list of stocks to buy. Travis Hoium: Is Microsoft the one that should be worried about AI?
- Sat 28 Nov | Simply Wall St | Is Microsoft (MSFT) Undervalued After Its Atos Sovereign Cloud Expansion?
  https://simplywall.st/stocks/us/software/nasdaq-msft/microsoft/news/is-microsoft-msft-undervalued-after-its-atos-sovereign-cloud
  > Microsoft (MSFT) just extended its work with Atos on “sovereign” cloud and AI setups for European public sector and regulated clients, sharpening the focus on data control, compliance, and locally operated infrastructure.
## NVDA  (8 leads)
- Sun 29 Nov | Yahoo Finance | AMD Versus NVDA Stock: AMD Is Coming For Nvidia’s AI Crown In 2027, Says Beth Kindig — Analyst Sees Two Chipmakers Heading For A Showdown
  https://finance.yahoo.com/markets/stocks/articles/amd-versus-nvda-stock-amd-073313145.html
  > - Kindig's bullish outlook for AMD centers on the industry's transition from AI training to inference, where the economics of generating tokens become increasingly important. - She cited AMD's upcoming Helios rack-scale system is designed to compete directly with Nvidia's Vera Rubin NVL72 platform. (AMD) is preparing to take on Nvidia Corp.
- Sun 29 Nov | The Globe and Mail | Prediction: This Is What Nvidia Will Be Worth in 2030
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA/pressreleases/9047211/prediction-this-is-what-nvidia-will-be-worth-in-2030/
  > - The AI infrastructure build-out is projected to remain strong in the coming years. - Vera Rubin should be a big growth driver for Nvidia in the coming years, as it gets more revenue per gigawatt compared to past generations.
- Sun 29 Nov | Crypto Briefing | Yi He posts support for Jensen Huang amid Nvidia stock slide
  https://cryptobriefing.com/yi-he-buys-nvidia-stock-jensen-huang/
  > The Binance co-founder framed the purchase as conviction over short-term pain, a philosophy crypto holders know well Binance co-founder Yi He says she bought Nvidia stock as a show of support for CEO Jensen Huang.
## AMZN  (8 leads)
- Sun 29 Nov | Mashable | Black Friday PS5 and PS5 Pro deals: Check out the inventory at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/black-friday-best-ps5-live-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
- Sun 29 Nov | Yahoo Finance | Amazon Stock And AI Infrastructure Names Investors Should Watch Now
  https://finance.yahoo.com/technology/ai/articles/amazon-stock-ai-infrastructure-names-051114255.html
  (page read: it never names the company, so probably not about it: skip)
- Sun 29 Nov | Pluang | Jeff Bezos gave away nearly $200M in Amazon sto...
  https://pluang.com/en/news-feed/jeff-bezos-berikan-200-juta-saham-amazon-risiko-pensiun
  (page: did not load (403))
- Sun 29 Nov | 24/7 Wall St. | Jeff Bezos Just Gave Away Nearly $200 Million of Amazon Stock. He Once Told Employees 'Amazon Will Go Bankrupt.' Here's What It Costs a 68-Year-Old With 1,000 Shares to Sell Half
  https://247wallst.com/investing/2026/11/28/jeff-bezos-just-gave-away-nearly-200-million-of-amazon-stock-he-once-told-employees-amazon-will-go-bankrupt-heres-what-it-costs-a-68-year-old-with-1000-shares-to-sell-half/
  > Jeff Bezos Just Gave Away Nearly $200 Million of Amazon Stock. He Once Told Employees ‘Amazon Will Go Bankrupt.’ Here’s What It Costs a 68-Year-Old With 1,000 Shares to Sell Half A 68-year-old retiree with 1,000 Amazon shares just watched Jeff Bezos give away nearly $200 million of his own in two days.
- Sat 28 Nov | Yahoo Finance | Amazon Has Never Paid a Dividend. That's Exactly Why I'd Own It for the Next Decade.
  https://finance.yahoo.com/markets/stocks/articles/amazon-never-paid-dividend-thats-210002659.html
- Sat 28 Nov | Coinpaper | Amazon's $578 Billion Backlog Could Explain Why It Refuses to Slow Down AI Spending
  https://coinpaper.com/39555/amazon-s-578-billion-backlog-could-explain-why-it-refuses-to-slow-down-ai-spending
- Sat 28 Nov | The Globe and Mail | Tech Stock Sell-Off: Down 13%, Is Amazon a Buy Now?
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA/pressreleases/9044821/tech-stock-sell-off-down-13-is-amazon-a-buy-now/
- Sat 28 Nov | Pluang | Discovery Capital more than doubled its Amazon stake to $114M, betting on strong AWS growth and AI investments.
  https://pluang.com/en/news-feed/discovery-capital-meningkatkan-kepemilikan-amazon-lebih-dari-dobel
## GOOGL  (8 leads)
- Sun 29 Nov | Yahoo Finance | Alphabet Stock And 2 AI Infrastructure Picks After Amazon’s $220b Cloud Spending Plan
  https://finance.yahoo.com/technology/ai/articles/alphabet-stock-2-ai-infrastructure-060908880.html
  (page read: it never names the company, so probably not about it: skip)
- Sat 28 Nov | Pluang | Alphabet stock dips near 1-year low amid heavy AI spending but AI chip sales promise growth.
  https://pluang.com/en/news-feed/saham-alphabet-mendekati-level-terendah-52-minggu-kenapa-beli-dip
  (page: did not load (403))
- Sat 28 Nov | Pluang | Alphabet's AI chip sales boost Google Cloud gro...
  https://pluang.com/en/news-feed/saham-alphabet-dekat-level-terendah-52-minggu-kenapa-beli-dip
  (page: did not load (403))
## META  (8 leads)
- Sat 28 Nov | Yahoo Finance | Does Retailer Deals Change The Bull Case For Meta (META)?
  https://finance.yahoo.com/markets/stocks/articles/does-retailer-deals-change-bull-170936205.html
  > - JD Sports Fashion plc recently announced a partnership with Meta Platforms to plug its Muse AI shopping agent into JD's UK ecommerce, letting users discover, compare and buy products directly through Muse's personalised assistants.
- Sat 28 Nov | Yahoo Finance | Meta Soars 12% in a Week as Talks With Amazon Could Reopen Its Store to Muse. Time to Buy?
  https://finance.yahoo.com/markets/stocks/articles/meta-soars-12-week-talks-170605216.html
  > - The stock rose 12% in the past week as Amazon reportedly held talks to let the company's Muse agent back into its store. - A deal would show that Muse has grown too big for Amazon to keep out.
- Sat 28 Nov | MarketBeat | Apple's Biggest Advantage in the AI Agent Race Could Be Meta's Biggest Risk
  https://www.marketbeat.com/articles/apples-biggest-advantage-in-the-ai-agent-race-could-be-metas-biggest-risk/
  (page: did not load (403))
- Sat 28 Nov | MarketBeat | Meta Platforms, Inc. $META Stock Purchased by Waterloo Capital L.P.
  https://www.marketbeat.com/instant-alerts/filing-meta-platforms-inc-meta-stock-purchased-by-waterloo-capital-lp-2026-11-28/
  > $META Stock Purchased by Waterloo Capital L.P. - Waterloo Capital increased its Meta stake by 123.1% in the third quarter, adding 12,669 shares to reach 22,962 shares valued at about $16.7 million.
- Sat 28 Nov | MarketBeat | 15,640 Shares of Meta Platforms, Inc. $META Bought by Pangea Capital Gestao de Recursos Ltda.
  https://www.marketbeat.com/instant-alerts/filing-15640-shares-of-meta-platforms-inc-meta-bought-by-pangea-capital-gestao-de-recursos-ltda-2026-11-28/
- Sat 28 Nov | MarketBeat | Meta Platforms, Inc. $META Stock: Redwood Investment Management LLC Decreases Holdings
  https://www.marketbeat.com/instant-alerts/filing-meta-platforms-inc-meta-stock-redwood-investment-management-llc-decreases-holdings-2026-11-28/
- Sat 28 Nov | MarketBeat | Meta Platforms, Inc. $META Stock: Modern Wealth Management LLC Grows Holdings
  https://www.marketbeat.com/instant-alerts/filing-meta-platforms-inc-meta-stock-modern-wealth-management-llc-grows-holdings-2026-11-28/
- Sat 28 Nov | MarketBeat | SMA Capital LLC Buys New Shares in Meta Platforms, Inc. $META
  https://www.marketbeat.com/instant-alerts/filing-sma-capital-llc-buys-new-shares-in-meta-platforms-inc-meta-2026-11-28/
## TSLA  (8 leads)
- Sun 29 Nov | JournalArta | Tesla stock price closes at $400
  https://journalarta.com/en/2026/11/29/tesla-stock-closes-at-400-as-gains-leave-it-18-35-below-yearly-high/
  > Tesla stock closes at $400 as gains leave it 18.35% below yearly high Tesla shares ended Friday at $400 after their largest daily gain since Nov. 23, though the stock remained in correction territory.
- Sat 28 Nov | Benzinga | Elon Musk Faces a Setback as $2.2 Trillion Fund Opposes His Pay Package Ahead of Tesla's AGM
  https://www.benzinga.com/news/26/11/63689389/elon-musk-faces-a-setback-as-2-2-trillion-fund-opposes-his-pay-package-ahead-of-teslas-agm
  (page: did not load (403))
- Sat 28 Nov | Pluang | Tesla aims for a 30% stock rally by 2027, drive...
  https://pluang.com/en/news-feed/prediksi-harga-saham-tesla-kenaikan-30-persen-2027
  (page: did not load (403))
- Sat 28 Nov | Yahoo Finance | Tesla Stock Price Prediction: Is a 30% Rally Possible in 2027?
  https://finance.yahoo.com/markets/stocks/articles/tesla-stock-price-prediction-30-173326545.html
  > - Tesla (TSLA) needs a 30% rally to hit $475, which would push its 2027 earnings multiple from about 169x to roughly 220x. - Barclays (BCS) upgraded Tesla to overweight with a $450 target, citing upside from an expected SpaceX merger.
- Sat 28 Nov | TradingKey | Tesla Stock Forecast: How Much Will TSLA Stock Be Worth in 2030? Can It Hit $3,000?
  https://www.tradingkey.com/analysis/stocks/us-stocks/261823898-us-tesla-tsla-stock-price-predict-forecast-2030-elon-musk-ai-robotaxis-optimus-robotics-tradingkey
- Sat 28 Nov | Yahoo Finance | Elon Musk’s SpaceX Could Fall Below $100 on Tesla Merger, Former Goldman Sachs CIO Warn
  https://finance.yahoo.com/markets/stocks/articles/elon-musk-spacex-could-fall-160148826.html
- Sat 28 Nov | Barchart.com | Tesla Full Self-Driving V15 Rollout: What the December Update Could Mean for TSLA Stock
  https://www.barchart.com/story/news/9044437/tesla-full-self-driving-v15-rollout-what-the-december-update-could-mean-for-tsla-stock
- Sat 28 Nov | Simply Wall St | Tesla (TSLA) Stock Looks Priced At A Premium As Its 67% Run Continues
  https://simplywall.st/stocks/us/automobiles/nasdaq-tsla/tesla/news/tesla-tsla-stock-looks-priced-at-a-premium-as-its-67-run-con
## JPM  (8 leads)
- Sun 29 Nov | Benzinga | Scaramucci Claims JPMorgan Is Building a Major Bitcoin Business - JPMorgan Chase (NYSE:JPM)
  https://www.benzinga.com/news/26/11/63689496/anthony-scaramucci-jpmorgan-bitcoin-business-claim
  (page: did not load (403))
- Sun 29 Nov | Yahoo Finance UK | JPMORGAN CHASE & CO. CEDEAR EAC (JPMC.BA) analyst ratings, estimates and forecasts
  https://uk.finance.yahoo.com/quote/JPMC.BA/analysis/
  (page: only 52 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 28 Nov | Wisevoter | JPMorgan Chase Shares Slide Amid Earnings Miss
  https://wisevoter.com/world/us/2026/11/28/jpmorgan-chase-stock-slides-q3-2026-earnings-miss
  > JPMorgan Chase Shares Slide Amid Earnings Miss The bank's third-quarter results trailed Wall Street expectations as investment-banking and fixed-income activity slowed. 28, 2026 in Public Companies JPMorgan Chase stock has declined 8.8% over the past three months, underperforming the S&P 500, which fell 5.6% over the same period.
## XOM  (8 leads)
- Sun 29 Nov | Knews, Kathimerini | ExxonMobil among contenders for new offshore block
  https://knews.kathimerini.com.cy/en/news/exxonmobil-among-contenders-for-new-offshore-block
  > Contracts worth between $1.3 billion and $1.8 billion have been signed for the Cronos field and its commercial development, once again bringing the Republic of Cyprus’ energy program into focus.
- Sat 28 Nov | Simply Wall St | Angola Oil Rebuild Might Change The Case For Investing In ExxonMobil Stock (XOM)
  https://simplywall.st/stocks/us/energy/nyse-xom/exxonmobil-holdings/news/angola-oil-rebuild-might-change-the-case-for-investing-in-ex
  > - ExxonMobil approved about US$4b to redevelop the Kizomba A and B fields in Angola’s Block 15 and reported a new hydrocarbon discovery at the Tchihumba West-01ST1 well, building on a production sharing agreement now extended through 2037.
- Sat 28 Nov | TradingKey | ExxonMobil Stock Breaks $163.80 as Oil Shock and LNG Growth Put $168.60 in Focus
  https://www.tradingkey.com/analysis/stocks/us-stocks/262166037-exxonmobil-stock-oil-lng-xom-breakout-169-tradingkey
  > ExxonMobil Stock Breaks $163.80 as Oil Shock and LNG Growth Put $168.60 in Focus ExxonMobil closed at $165.99 on September 11, supported by surging crude prices near $107 per barrel, record Permian production exceeding 1.8 million boe/day, and expanding LNG initiatives like Rovuma and Papua.
## AVGO  (8 leads)
- Sun 29 Nov | www.tokenpost.com | Broadcom Shares Hold Near $314 as Analysts Keep Targets Higher
  https://www.tokenpost.com/news/investing/64400
  > Broadcom shares were testing short-term support near $314 after a steep November selloff, while technical indicators remained mixed and analyst price targets stayed above the stock’s latest level. Broadcom (AVGO) rose 0.54% over 24 hours to $314.03 as of 2:19 a.m. ET (07:19 UTC) Nov.
- Sun 29 Nov | Blockchain News | Broadcom (AVGO) Stock Price Prediction: Selloff Tests Support as Analysts Stay Constructive
  https://blockchain.news/news/20261129-price-prediction-avgo-selloff-tests-support-as-analysts-stay
  > Price action: rebound attempt after a sharp reset Broadcom (AVGO) was last quoted at $314.03, up 0.54% over 24 hours, with the session range holding between $311.14 and $314.50. That leaves AVGO just above the pivot point at $313.22 and close to immediate support at $311.95, while strong support sits at $309.86.
- Sun 29 Nov | JournalArta | Broadcom shares jump 3.82% as AI chip orders draw attention
  https://journalarta.com/en/2026/11/29/broadcom-shares-jump-3-82-as-ai-chip-orders-draw-attention/
  > Broadcom shares jump 3.82% as AI chip orders draw attention Broadcom shares jumped 3.82% on Friday, outperforming the S&P 500, though they remained 35.14% below their one-year high. Broadcom shares jumped 3.82% on Friday as investors weighed developments involving two major AI chip customers.
- Sat 28 Nov | Pluang | Broadcom and AMD report strong AI-driven revenue growth, signaling robust future in semiconductor market.
  https://pluang.com/en/news-feed/2-saham-untuk-dibeli-di-penjualan-chip-ai-dan-tahan-5-tahun
  (page: did not load (403))
- Sat 28 Nov | FourWeekMBA | Avago Paid $6.50 a Share for PLX; Broadcom Is Now 43.9x
  https://fourweekmba.com/ai-avago-paid-6-50-a-share-for-plx-broadcom-is-now-43-9x/?utm_source=rss&utm_medium=rss&utm_campaign=ai-avago-paid-6-50-a-share-for-plx-broadcom-is-now-43-9x
- Sat 28 Nov | Pluang | Broadcom outpaces Intel with strong AI-driven g...
  https://pluang.com/en/news-feed/broadcom-vs-intel-saham-teknologi-mana-yang-lebih-baik-untuk-2027
- Sat 28 Nov | Investing.com Australia | Form 4 Broadcom Inc For: 28 November By Investing.com
  https://au.investing.com/news/stock-market-news/form-4-broadcom-inc-for-28-november-93CH-4799699
- Sat 28 Nov | Techi | Marvell, Broadcom and Micron report in December, shares down up to 42% since guidance
  https://www.techi.com/marvell-broadcom-micron-december-earnings-guidance-shares-since-lumentum-deal/
## BRK.B  (8 leads)
- Sun 29 Nov | Demokratis.co.id | Buffett Urges Investors to Hold Quality Stocks as Markets Fall
  https://demokratis.co.id/en/buffett-bear-market-investment-strategy
  > Buffett Urges Investors to Hold Quality Stocks as Markets Fall Renewed volatility in US equity markets has revived concerns about another prolonged downturn, prompting investors to reconsider their portfolios. Warren Buffett's historical investment guidance offers a framework for navigating falling share prices through business quality, reasonable valuations, controlled expenses, and long-term ownership.
- Sun 29 Nov | bsinews.id | Buffett Urges Investors to Hold Quality Stocks Through Market Slumps
  https://bsinews.id/en/buffett-investing-bear-market-strategy
  > Bsinews.id, Jakarta, Growing concerns about an artificial intelligence stock correction have renewed attention on Warren Buffett's long-standing investment principles. As major US stock indexes experience substantial declines in November 2026, the Berkshire Hathaway chairman's historical advice highlights the importance of buying financially strong businesses, avoiding excessive trading and maintaining long-term investment positions.
- Sun 29 Nov | BigGo Finance | Buffett's 'Mr. Market' Rule Gets a Stress Test as S&P 500 Claws Back From Correction
  https://finance.biggo.com/news/a48b8753-30e5-4fe7-9147-fe0466c91b7a
  (page: did not load (429))
## WMT  (8 leads)
- Sun 29 Nov | Mashable | Black Friday PS5 and PS5 Pro deals: Check out the inventory at Amazon, Walmart, Target, and Best Buy
  https://mashable.com/tech/black-friday-best-ps5-live-deals-2026
  > If you are trying to get your hands on a PlayStation 5 right now, the real win is not a discount — it is simply finding one in stock at standard retail price.
- Sat 28 Nov | Yahoo Finance | Walmart bets shoppers won't notice its holiday price increases
  https://finance.yahoo.com/markets/stocks/articles/walmart-bets-shoppers-wont-notice-001700015.html
  > Walmart has quietly cut back on its rollbacks, the company's name for price cuts, as it heads into the holiday season. It's a change the company made after greatly increasing its discounts to help struggling consumers. "In the summer… we had just over 11,000 rollbacks in Walmart U.S.
- Sat 28 Nov | Pluang | Target's sales rebound and attractive valuation make it a compelling buy over Walmart and Costco.
  https://pluang.com/en/news-feed/walmart-costco-mengalahkan-sp-500-nasdaq-pilihan-lebih-baik-2027
  (page: did not load (403))
## V  (8 leads)
- Sat 28 Nov | Stock Traders Daily | How Visa Inc. (V) Affects Rotational Strategy Timing
  https://news.stocktradersdaily.com/news_release/134/How_Visa_Inc._V_Affects_Rotational_Strategy_Timing_112826040001_1795899601.html
  > Key findings for Visa Inc. - Near-Term Strong Sentiment Could Influence Mid-Term Neutrality Toward Long-Term Positive Bias - Signals: 358.43 · 389.30 · 421.25 · 429.56 (bold = current price)
- Sat 28 Nov | MarketBeat | Visa Inc. $V Stock Position Lifted by Worldquant Millennium Advisors LLC
  https://www.marketbeat.com/instant-alerts/filing-visa-inc-v-stock-position-lifted-by-worldquant-millennium-advisors-llc-2026-11-28/
  > $V Stock Position Lifted by Worldquant Millennium Advisors LLC - Worldquant Millennium Advisors increased its Visa stake by 144.4% in the third quarter, adding 190,617 shares to reach 322,617 shares valued at about $115.9 million. Institutional investors collectively own 82.15% of Visa.
- Sat 28 Nov | MarketBeat | Visa Inc. $V Stock: Unisphere Establishment Cuts Stake
  https://www.marketbeat.com/instant-alerts/filing-visa-inc-v-stock-unisphere-establishment-cuts-stake-2026-11-28/
  > $V Stock: Unisphere Establishment Cuts Stake - Unisphere Establishment cut its Visa stake by 31.2% in the third quarter, selling 300,000 shares and retaining 660,000 shares valued at about $237.2 million. - Other institutional investors increased holdings, and institutions collectively own 82.15% of Visa’s stock.
## ORCL  (8 leads)
- Sun 29 Nov | MarketBeat | Oracle Corporation (NYSE:ORCL) Stock Has Average Target Price of $249.27
  https://www.marketbeat.com/instant-alerts/consensus-oracle-corporation-nyse-orcl-stock-has-average-target-price-of-24927-2026-11-29/
  > Oracle Corporation (NYSE:ORCL) Stock Has Average Target Price of $249.27 - Analyst sentiment is broadly positive: Oracle has a “Moderate Buy” consensus from 46 brokerages, with an average 12-month price target of $249.27; 38 analysts rate it Buy or Strong Buy.
- Sun 29 Nov | ad-hoc-news.de | Oracle's Funding Is Locked In. The Market Is Now Asking What It Earns.
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/oracle-s-funding-is-locked-in-the-market-is-now-asking-what-it-earns/70566476
  > Oracle's credit default swap premium hit a record 356 basis points for five-year protection on 25 November, according to Reuters — the same day a sell-off in AI stocks weighed on the equity. The two markets were not telling the same story.
- Sun 29 Nov | BigGo Finance | After a 65% Quarterly NAV Plunge, 25-Year-Old 'AI Stock Oracle' Publishes 167-Page Letter: AI Revenue to Top $1 Trillion Next Year, Roughly 400 S&P 500 Companies Headed to Zero
  https://finance.biggo.com/news/757f127f-ae45-4ee8-8d9c-5a4f4e1377c5
  (page: did not load (429))
- Sun 29 Nov | www.tokenpost.com | Michael Burry Stock Tracker Says Oracle Default Risk Hit 23%
  https://www.tokenpost.com/news/technology/64321
  > Michael Burry Stock Tracker said Oracle’s five-year default risk rose to 23% from 6% a year ago, pointing to credit concerns around artificial intelligence infrastructure. The tracker also said HSBC sold some AI data-center loans at a 15% discount.
- Sun 29 Nov | CoinMarketCap | Oracle Corporation Tokenized Stock (Coinbase) price today, ORCLc to USD live price, marketcap and chart
  https://coinmarketcap.com/currencies/oracle-corporation-tokenized-stock-coinbase/
- Sat 28 Nov | Techi | Oracle’s November share buyers are down 7.6%; its new bonds pay up to 8.65%
  https://www.techi.com/oracle-november-stock-bond-sale-buyers-down-notes-8-65-percent/
- Sat 28 Nov | TradingKey | Oracle Stock Forecast: ORCL Faces Layoffs, $70B Capex and Rising Debt
  https://www.tradingkey.com/analysis/stocks/us-stocks/262100767-oracle-stock-forecast-layoffs-capex-debt-ai-tradingkey
- Sat 28 Nov | ad-hoc-news.de | Oracle's AI Bet Faces a New Test: Not Whether It Can Pay, but When It Gets Paid Back
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/oracle-s-ai-bet-faces-a-new-test-not-whether-it-can-pay-but-when-it-gets-paid-back/70565830
## COST  (8 leads)
- Sat 28 Nov | TradingKey | Costco Stock Holds $888 as Q4 Earnings Put Membership Growth and Margins in Focus
  https://www.tradingkey.com/analysis/stocks/us-stocks/262175203-costco-stock-q4-earnings-cost-support-888-tradingkey
  > Costco Stock Holds $888 as Q4 Earnings Put Membership Growth and Margins in Focus Costco enters its September 24 earnings release with strong fourth-quarter sales momentum, driven by robust digital growth and high membership renewal rates. However, near-term technical indicators remain bearish, with the stock trading below key resistance zones. [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Sat 28 Nov | The Globe and Mail | Walmart and Costco Are Beating the S&P 500 and Nasdaq This Year. Here's the Better Buy for 2027.
  https://www.theglobeandmail.com/investing/markets/stocks/COST/pressreleases/9045063/walmart-and-costco-are-beating-the-sp-500-and-nasdaq-this-year-heres-the-better-buy-for-2027/
  > - After years of missteps, Target's net sales have begun to grow again -- and that's bullish for the stock. - The retailer offers investors a higher dividend yield and a lower P/E ratio than Walmart and Costco.
- Sat 28 Nov | Pluang | Costco issues $30 special dividend but shares r...
  https://pluang.com/en/news-feed/costco-dividen-spesial-30-saham-harga-sudah-mahal
  (page: did not load (403))
## NFLX  (8 leads)
- Sat 28 Nov | Coinpaper | Aave Could Let Investors Borrow Against AMD, Netflix and Palantir Shares
  https://coinpaper.com/39565/aave-could-let-investors-borrow-against-amd-netflix-and-palantir-shares
  > - Aave considers adding seven new tokenized stocks as collateral - Investors could borrow USDC without selling their equity exposure Decentralized lending protocol Aave is considering expanding its tokenized equity market, potentially allowing investors to borrow stablecoins against shares of AMD, Netflix, Palantir and several other major publicly traded companies.
- Sat 28 Nov | Yahoo Finance | Netflix (NFLX) Faces An Earnings Test On A Narrative That Still Looks Undervalued
  https://finance.yahoo.com/markets/stocks/articles/netflix-nflx-faces-earnings-test-200735576.html
  > Investor attention around Netflix (NFLX) has picked up ahead of its next earnings report, as the streaming group leans harder into live programming, sports rights and ongoing share buybacks. Recent trading shows a split picture.
- Sat 28 Nov | Yahoo Finance | Got $1,400? This 17%-Yielding Dividend Stock Could Pay for Your Netflix Subscription.
  https://finance.yahoo.com/markets/stocks/articles/got-1-400-17-yielding-135002943.html
  > Netflix charges customers $19.99 a month for their standard plan. If you make $20 an hour at your job, you'd have to work one hour each month to cover your subscription, and that's before figuring in any taxes. But what if you could cover your Netflix subscription without having to work?
- Sat 28 Nov | Stocktwits | Bill Ackman Takes Another Swing At NFLX After Colossal 2022 Loss: 'Netflix Has Effectively Won The Streaming Wars'
  https://stocktwits.com/news-articles/markets/equity/bill-ackman-takes-another-swing-at-nflx-after-colossal-2022-loss-netflix-has-effectively-won-the-streaming-wars/cZoqP0uRJhK
  > Billionaire investor William Ackman is taking a chance once again on Netflix Inc. (NFLX) by acquiring a fresh stake in the streaming giant through Pershing Square Holdings Ltd. In 2022, the investor sold NFLX shares after holding it for just three months, clocking a loss of more than $400 million.
- Sat 28 Nov | TradingKey | Netflix (NFLX) Hits a 52-Week Low — Why 37 Analysts Still See 56% Upside
  https://www.tradingkey.com/analysis/stocks/us-stocks/261984214-netflix-stock-nflx-52-week-low-analysts-still-bullish-tradingkey
- Sat 28 Nov | MarketBeat | Netflix, Inc. $NFLX Stock Acquired by Worldquant Millennium Advisors LLC
  https://www.marketbeat.com/instant-alerts/filing-netflix-inc-nflx-stock-acquired-by-worldquant-millennium-advisors-llc-2026-11-28/
- Sat 28 Nov | SuaraGarut.ID | Ackman Raises Netflix Stake 18 Percent as Shares Fall
  https://suaragarut.id/en/ackman-increases-netflix-stake
- Sat 28 Nov | Peradaban.id | Ackman Raises Netflix Stake as Stock Falls 44 Percent
  https://peradaban.id/en/ackman-increases-netflix-stake
## INTC  (8 leads)
- Sun 29 Nov | MarketBeat | Intel Corporation (NASDAQ:INTC) Stock Rated "Hold" by Sell-Side Analysts
  https://www.marketbeat.com/instant-alerts/consensus-intel-corporation-nasdaq-intc-stock-rated-hold-by-sell-side-analysts-2026-11-29/
  > Intel Corporation (NASDAQ:INTC) Stock Rated "Hold" by Sell-Side Analysts - Analysts broadly rate Intel “Hold”: Of 51 analysts, 30 recommend holding, 19 recommend buying or strong buying, and two recommend selling. The average 12-month price target is $96.93.
- Sat 28 Nov | TIKR.com | Intel Is Up 56% in a Year but 59% Off Its June High: Sell, or Load Up?
  https://www.tikr.com/blog/intel-is-up-56-in-a-year-but-59-off-its-june-high-sell-or-load-up?ref=tikrblog
  > - Intel stock is up 56% in a year but sits 59% below its June 30 closing high, after a fourth-quarter outlook that came in about $1.6 billion under consensus. - Intel’s server business is booming, but it can’t make enough chips, and AMD is selling the ones Intel can’t. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sat 28 Nov | ad-hoc-news.de | Intel Rides Chip Rebound as Bernstein Cuts Rating and Shareholders Sue Over Disclosure
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/intel-rides-chip-rebound-as-bernstein-cuts-rating-and-shareholders-sue-over-disclosure/70565231
  > Intel shares climbed 4.5% on the last trading day, lifted by a broad recovery across semiconductor and AI-related stocks. The wider chip index advanced 4.7%, according to Reuters, as investors rotated back into AI names that had previously come under heavy pressure. On Tradegate in Germany, Intel closed at EUR 52.26.
- Sat 28 Nov | FinanceFeeds | Intel Stock $57.40: 12% Weekly Rebound in a Losing November
  https://financefeeds.com/intel-intc-stock-57-saturday-week-ahead-after-12-percent-weekly-rebound-bull-62-bear-51/
  (page: only 8 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 28 Nov | TradingKey | 【US Pre-Market】Google, Marvell Both Fall Over 11%, Lumentum Rises Over 6%; Amazon, Intel to Report Earnings After the Close
  https://www.tradingkey.com/analysis/stocks/us-stocks/262252811-us-premarket-google-marvell-lumentum-amazon-intel-earnings-tradingkey
- Sat 28 Nov | Yahoo Finance Singapore | Intel (INTC) Expands Foundry Deal With A Major Cloud Customer
  https://sg.finance.yahoo.com/news/intel-intc-expands-foundry-deal-130853190.html
- Sat 28 Nov | MarketBeat | 145,614 Shares of Intel Corporation $INTC Bought by Lighthouse Investment Partners LLC
  https://www.marketbeat.com/instant-alerts/filing-145614-shares-of-intel-corporation-intc-bought-by-lighthouse-investment-partners-llc-2026-11-28/
- Sat 28 Nov | MarketBeat | Intel Corporation $INTC Stock Purchased by Worldquant Millennium Advisors LLC
  https://www.marketbeat.com/instant-alerts/filing-intel-corporation-intc-stock-purchased-by-worldquant-millennium-advisors-llc-2026-11-28/
## LLY  (8 leads)
- Sun 29 Nov | The Globe and Mail | Prediction: This Will Be Eli Lilly’s Next Growth Area
  https://www.theglobeandmail.com/investing/markets/markets-news/Motley Fool/9047267/prediction-this-will-be-eli-lillys-next-growth-area/
  > - Eli Lilly's oncology business is its second-largest by sales. - A string of oncology acquisitions has enabled it to build a deep pipeline in cancer. - Eli Lilly is still trading at reasonable levels. Eli Lilly(NYSE:LLY) has been posting fantastic financial results.
- Sun 29 Nov | Pluang | Eli Lilly's oncology pipeline growth boosts fut...
  https://pluang.com/en/news-feed/eli-lilly-area-pertumbuhan-baru-pipeline-onkologi
  (page: did not load (403))
- Sun 29 Nov | Pluang | Eli Lilly's oncology pipeline growth fuels stro...
  https://pluang.com/en/news-feed/eli-lilly-area-pertumbuhan-baru-pipeline-onkologi-2
  (page: did not load (403))
Read 83 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: ABUK, CLHO, ALCN, EAST, AMOC, SKPC.
