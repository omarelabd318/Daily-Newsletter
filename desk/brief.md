# Desk brief, Friday, December 4, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 288s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-03 (18.46); Treasury yields to 2026-12-03 (10-year 5.08%).
- **valuation**: ok in 24s (GitHub Actions). LLY: $1.33tn, P/E (last 12 months) 43.5, Forecast P/E (fiscal 2026) 38.9 (the four quarters to Sep 2026)
- **movers**: ok in 22s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-10 LLY results  2026-12-31
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 48.6
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.4%, median P/E 9.7; cheapest AMOC +105%, MASR +78%, ORWE +75%; dearest ARAB -66%, LCSW -68%, BTFH -72%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 56s (GitHub Actions). 
- **news**: ok in 95s (GitHub Actions). 
- **leads**: ok in 87s (GitHub Actions). 
- **sources**: english.mubasher.info: 46 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 4 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 3 needed a retry.

## What moved (latest close against the one before)
- EGX30 50,909.90 (-0.39%); EGX70 EWI 17,492.20 (-0.54%); USD/EGP 53.89 (-0.22%); Gold 21K 5,770.00 (+0.52%); Brent 92.94 (-2.51%); S&P 500 7,405.98 (+0.06%); Nasdaq 24,773.02 (+0.34%); Bitcoin 50,761.00 (-9.71%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): MFPC -4.9%, INTC +4.2%, EFID -4.1%, AMOC -3.8%, ORAS -3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ABUK: Turning down: below both its 50-day average (16.0% under) and its 200-day (13.7% under), though the 50-day is still above the 200-day; RSI 28, washed out: below 30.
    - ORCL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 42, neither stretched nor washed out; momentum turned up today (MACD crossed its signal line).
    - TSLA: In an uptrend: above its 50-day average, which is above the 200-day; RSI 63, neither stretched nor washed out; the 50-day average crossed above the 200-day today; momentum turned up 4 sessions ago (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- EGX GTWL (Golden Textiles & Clothes Wool) +6.8%; EGX MBEG (MB for Engineering & Contracting) +5.9%; EGX UBEE (United Bank) +5.4%; EGX CRST (Creast mark For Contracting) +5.0%; EGX COPR (Cooper for Commercial Investment & Real Estate Development) -6.9%; EGX ACAMD (Arab Co. for Asset Management & Development) -6.1%; EGX MOIN (Mohandes Insurance) -6.0%; US NTSK (Netskope) +30.8%; US QNT (Quantinuum) +27.6%; US IONQ (IonQ) +20.3%; US BIIB (Biogen) +18.7%; US FFIV (F5) +18.1%; US DXCM (DexCom) -15.9%; US MSTR (Strategy) -15.5%; US HRL (Hormel Foods) -11.6%; US COIN (Coinbase Global) -9.9%; US CRCL (Circle Internet Group) -9.5%

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-03 (TradingView's closes; Mubasher's list refused), 196 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-03, 848 companies
US week and month: US companies worth $10bn or more (848)
EGX30 heatmap: 2026-12-03, 31 members
US heatmap: 2026-12-03, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-03
## GTWL +6.8%  Golden Textiles & Clothes Wool
- no headlines found
## MBEG +5.9%  MB for Engineering & Contracting
- no headlines found
## UBEE +5.4%  United Bank
- Fri 04 Dec | Investify | UBL Share Price Today - United Bank Ltd
  https://www.investify.pk/company/UBL/quote
  > United Bank Ltd Share price today About UBL share price United Bank Ltd (UBL) is listed on the Pakistan Stock Exchange in the Commercial Banks sector.
- Thu 03 Dec | marketscreener.com | Pakistan's central bank says that actions on United Bank don't impact domestic operations
  https://www.marketscreener.com/news/pakistan-s-central-bank-says-that-actions-on-united-bank-don-t-impact-domestic-operations-ce7851ddde89f521
  (page: did not load (403))
- Thu 03 Dec | TipRanks | First United Declares $0.28 Per Share Cash Dividend
  https://www.tipranks.com/news/company-announcements/first-united-declares-0-28-per-share-cash-dividend
  (page: did not load (403))
- Thu 03 Dec | Quantisnow | FUNC: First United Corporation filed SEC Form 8-K: Other Events, Financial Statements and Exhibits
  https://www.quantisnow.com/insight/first-united-corporation-filed-sec-form-8-k-other-events-financial-6814962
  (page: did not load (403))
## CRST +5.0%  Creast mark For Contracting
- no headlines found
## ASCM +4.7%  ASEC Co. for Mining
- no headlines found
## COPR -6.9%  Cooper for Commercial Investment & Real Estate Development
- no headlines found
## ACAMD -6.1%  Arab Co. for Asset Management & Development
- no headlines found
## MOIN -6.0%  Mohandes Insurance
- Wed 02 Dec | Traders Union | AM Best affirms Mohandes Insurance ratings with stable outlook in Egypt
  https://tradersunion.com/news/companies/show/4509998-am-best-mohandes-insurance-egypt-ratings/
  (page: did not load (403))
- Wed 02 Dec | Yahoo Finance | AM Best Affirms Credit Ratings of Mohandes Insurance Company
  https://finance.yahoo.com/healthcare/articles/am-best-affirms-credit-ratings-152500536.html
  > LONDON, December 02, 2026--(BUSINESS WIRE)--AM Best has affirmed the Financial Strength Rating of B (Fair), the Long-Term Issuer Credit Rating of "bb" (Fair) and the Egypt National Scale Rating of "aaa.EG" (Exceptional) of Mohandes Insurance Company (Mohandes) (Egypt). The outlook of these Credit Ratings (ratings) is stable.
## MFPC -4.9%  Misr Fertilizers Production Company MOPCO
- no headlines found
## ACTF -4.6%  Act Financial
- no headlines found

# US 2026-12-03
## NTSK +30.8%  Netskope
- Fri 04 Dec | TechGraph | Netskope Inc (NTSK) Share Price Today, Live Chart and News
  https://techgraph.co/stock-market/quote/ntsk/
  (page: only 25 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 04 Dec | Startup Fortune | Netskope stock jumps about 28% on earnings, nearly double what the cyber rally gave peers
  https://startupfortune.com/netskope-stock-jumps-about-28-on-earnings-nearly-double-what-the-cyber-rally-gave-peers/
  > Security stocks rose on an NSA encryption warning the same day Netskope reported, so the gain in Netskope shares can't all be the company's doing. If you track recent security IPOs, the useful question is how much was.
- Fri 04 Dec | Quantisnow | Netskope jumps 31% to a record close, about 17 points more than its security peers
  https://www.quantisnow.com/articles/netskope-jumps-31-on-q3-beat-new-cfo-and-a-sector-rally-that-explains-more-than-half
  (page: did not load (403))
- Thu 03 Dec | TradingView | Netskope, Inc. Stock 12‑Month Price Target Raised to $34.06, Implies 20% Upside
  https://www.tradingview.com/news/tradingview:0413c6059442e:0-netskope-inc-stock-12-month-price-target-raised-to-34-06-implies-20-upside/
  > Stock 12‑Month Price Target Raised to $34.06, Implies 20% Upside Less than 1 min read - According to estimates from 18 analysts, Netskope, Inc. stock's average price target has risen from $25.22 to $34.06, with forecasts ranging from $23 to $38 per share
## QNT +27.6%  Quantinuum
- Fri 04 Dec | Startup Fortune | Quantinuum stock jumps 28% on NSA quantum warning but still trades below its $60 IPO price
  https://startupfortune.com/quantinuum-stock-jumps-28-on-nsa-quantum-warning-but-still-trades-below-its-60-ipo-price/
  > If you own Quantinuum, or any quantum stock, Thursday showed what moves the group: a government warning about broken encryption, more than any company's sales. The shares sit under where they debuted in June.
- Fri 04 Dec | Quantisnow | Quantinuum cuts its logical error rate 15-fold with real-time GPU decoding
  https://www.quantisnow.com/desk/miles-prescott/miles-quantinuum-cuts-its-logical-error-rate-15-fold-with-2026-12-03
  (page: did not load (403))
- Thu 03 Dec | Barron's | Nvidia, Palo Alto, Strategy, Quantinuum, Salesforce, Anthropic, and More Stocks That Explain Today’s Market
  https://www.barrons.com/articles/stock-movers-0e348fdd
  (page: did not load (401))
- Thu 03 Dec | TIKR.com | Quantinuum Soars 11% as Big Tech Backs Post-Quantum Push After NSA Warns of “A Significant Threat”
  https://www.tikr.com/blog/quantinuum-soars-11-as-big-tech-backs-post-quantum-push-after-nsa-warns-of-a-significant-threat
  > - Quantinuum shares jumped 11% after the NSA urged a faster move to post-quantum encryption and eight tech giants backed the call. D-Wave, Rigetti, IBM and Infleqtion rose with it. - Analysts expect Quantinuum’s revenue to roughly double in 2027, then jump more than 4x to $276 million in 2028.
## IONQ +20.3%  IonQ
- Fri 04 Dec | MarketBeat | IonQ, Inc. (NYSE:IONQ) Stock Has Consensus Target Price of $60.23 According to Brokerages
  https://www.marketbeat.com/instant-alerts/consensus-ionq-inc-nyse-ionq-stock-has-consensus-target-price-of-6023-according-to-brokerages-2026-12-04/
  > (NYSE:IONQ) Stock Has Consensus Target Price of $60.23 According to Brokerages - Analysts give IonQ a “Moderate Buy” consensus, with 10 buy, three hold, and two sell ratings among 15 analysts. The average 12-month price target is $60.23, though several firms recently lowered their targets.
- Fri 04 Dec | Trefis | A 6-Day Winning Streak Has IonQ Stock Up 55%
  https://www.trefis.com/stock/ionq/articles/631280/a-6-day-winning-streak-has-ionq-stock-up-55/2026-12-04
  > A 6-Day Winning Streak Has IonQ Stock Up 55% IonQ stock has risen for 6 consecutive trading days, gaining 54.6% over that stretch. That added about $4.8 billion to the company’s market value, which now stands at about $13.5 billion.
- Fri 04 Dec | MEXC | Why Is IonQ Stock Up 20%? The Quantum Computing Rally Explained
  https://www.mexc.com/crypto-pulse/article/why-is-ionq-stock-up-20-the-quantum-computing-rally-explained-197601
  (page: did not load (403))
- Fri 04 Dec | Gotrade | IonQ Stock Rises 20.3% on US Agency Encryption Push (Dec 3)
  https://www.heygotrade.com/en/news/ionq-ionq-stock-news-december-4-2026/
  > AI-powered contentSome parts of this article are powered by AI. - IonQ (IONQ) stock rose 20.32% to close at $34.64 on December 3, 2026, far ahead of QQQ (Nasdaq-100 ETF), which rose 0.89%.
## BIIB +18.7%  Biogen
- Fri 04 Dec | Investing.com UK | Biogen stock rating upgraded by BMO Capital on Leqembi uptake, pipeline outlook
  https://uk.investing.com/news/stock-market-news/biogen-stock-rating-upgraded-by-bmo-capital-on-leqembi-uptake-pipeline-outlook-93CH-5018427
  (page: did not load (403))
- Fri 04 Dec | Yahoo Finance | Biogen Sees Path to Lupus Drug Filing After Phase 3 Skin Disease Win, SLE Setback
  https://finance.yahoo.com/healthcare/articles/biogen-sees-path-lupus-drug-061216388.html
  > - Interested in Biogen Inc.? Here are five stocks we like better. - Litifilimab met its primary and key secondary goals in Phase 3 for cutaneous lupus, including significant improvement in skin disease activity and fewer adverse events than control.
- Fri 04 Dec | Yahoo Finance | Biogen Stock Gets FDA Breakthrough Tag After Lupus Trial Success
  https://finance.yahoo.com/healthcare/articles/biogen-stock-gets-fda-breakthrough-002022468.html
  > - Biogen reported that litifilimab met the primary endpoint with high statistical significance in the Phase 3 AMETHYST trial for cutaneous lupus erythematosus, with the FDA granting Breakthrough Therapy Designation for this indication. Two systemic lupus studies did not reach their main goals but maintained a consistent safety profile.
- Thu 03 Dec | GuruFocus | Biogen (BIIB) Valuation Check: Is the 18.7% Surge Justified?
  https://www.gurufocus.com/news/9238749/biogen-biib-valuation-check-is-the-187-surge-justified
  (page: did not load (403))
## FFIV +18.1%  F5
- Fri 04 Dec | Investing.com Canada | F5 Networks stock price target raised to $450 by Evercore ISI on Zenity deal
  https://ca.investing.com/news/stock-market-news/f5-networks-stock-price-target-raised-to-450-by-evercore-isi-on-zenity-deal-93CH-4995418
  (page: did not load (403))
- Fri 04 Dec | Zacks Investment Research | F5 (FFIV) Soars 18.1%: Is Further Upside Left in the Stock?
  https://www.zacks.com/stock/news/3039824/f5-ffiv-soars-181-is-further-upside-left-in-the-stock
  > We use cookies to understand how you use our site and to improve your experience. This includes personalizing content and advertising. F5 (FFIV) Soars 18.1%: Is Further Upside Left in the Stock? F5 Networks (FFIV - Free Report) shares soared 18.1% in the last trading session to close at $391.9.
- Fri 04 Dec | Globes - Israel Business News | F5 to acquire Israeli cybersecurity co Zenity for $900m
  https://en.globes.co.il/en/article-f5-to-acquire-israeli-cybersecurity-co-zenity-for-900m-1001566344
  > Veteran US software company F5 has announced that it will acquire Israeli cybersecurity company Zenity. The Tel Aviv-based company, which was founded by CEO Ben Kliger and CTO Michael Bargury, was chosen as one of "Globes" ten most promising startups in 2025.
- Fri 04 Dec | Seeking Alpha | F5, Inc. (FFIV) M&A Call - Slideshow (NASDAQ:FFIV) 2026-12-04
  https://seekingalpha.com/article/4974721-f5-inc-ffiv-m-and-a-call-slideshow?source=feed_all_articles
  (page: did not load (403))
## DXCM -15.9%  DexCom
- Fri 04 Dec | Investing.com | Millions Manage Diabetes With DexCom—Why Is Wall Street Ignoring It?
  https://www.investing.com/news/stock-market-news/millions-manage-diabetes-with-dexcomwhy-is-wall-street-ignoring-it-5063934
  (page: did not load (403))
- Fri 04 Dec | Yahoo Finance | Why Investors Are Suddenly Dumping DexCom (DXCM)
  https://finance.yahoo.com/markets/stocks/articles/why-investors-suddenly-dumping-dexcom-024311381.html
  > (NASDAQ:DXCM) is one of the 10 Stocks Having a Terrible Time on Wall Street.
- Fri 04 Dec | GuruFocus | DexCom (DXCM) Valuation Review: Is the 30% Discount to Intrinsic Value Justified?
  https://www.gurufocus.com/news/9238757/dexcom-dxcm-valuation-review-is-the-30-discount-to-intrinsic-value-justified
  (page: did not load (403))
- Thu 03 Dec | GuruFocus | DexCom Inc (DXCM) Shares Fall 15.9% -- What GF Score of 95 Tells Investors
  https://www.gurufocus.com/news/9238791/dexcom-inc-dxcm-shares-fall-159-what-gf-score-of-95-tells-investors
  (page: did not load (403))
## MSTR -15.5%  Strategy
- Fri 04 Dec | Seeking Alpha | Strategy stock tumbles 15% as death cross flashes (MSTR:NASDAQ)
  https://seekingalpha.com/news/4679460-strategy-stock-tumbles-15-as-death-cross-flashes
  (page: only 40 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
```

## Results to record (results_due.py)
## Out and not yet recorded: write lastResults, and for an Egyptian stock run set_results.py
### CLHO
- Tue 01 Dec | آراب فاينانس | تقلُص أرباح مستشفي كليوباترا في ثلاثة أشهر
  https://arabfinance.com/ar/news/44101
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: WMT, COMI, ABUK, ETEL, ORAS, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-07 GOOGL dividend
- 2026-12-09 AVGO results (expected)
- 2026-12-10 COST results (expected)
- 2026-12-11 WMT dividend

## Views
    Views: nothing to change.

## Fair value
- Changed since the last run: CSAG +28% -> +29% (medium -> low); ORHD +29% -> +29% (medium -> high); FWRY -1% -> +13% (low -> low); ARAB -66% -> -66% (low -> medium).
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.4, +105%).
- In the ten cheapest or dearest with no note: ORWE, EMFD, EAST, MCQE, QNBE, MTIE, MHOT, ZMID, AMIA, BINV, ARAB.

## Due today
- Nothing beyond the daily steps.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 2 days, 2026-12-04. Open each story before using it.
## COMI  (8 leads)
- Fri 04 Dec | أموال الغد | البنك التجاري الدولي يطرح شهادة ادخار ثلاثية بعائد 40% يُصرف مقدمًا
  https://amwalalghad.com/2026/12/04/البنك-التجاري-الدولي-يطرح-شهادة-ادخار-2/
  (page: only 60 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 04 Dec | المصري اليوم | شهادة CIB بعائد 40% مقدمًا لمدة 3 سنوات.. الحد الأدنى 1000 جنيه
  https://www.almasryalyoum.com/news/details/4428378
  > شهادة CIB بعائد 40% مقدمًا لمدة 3 سنوات.. الحد الأدنى 1000 جنيه أعلن البنك التجاري الدولي مصر (CIB) عن طرح شهادة ادخار جديدة بعائد ثابت يُصرف مقدمًا بنسبة 40%، لمدة 3 سنوات، وتُتاح اعتبارًا من 4 ديسمبر 2026، بحد أدنى للشراء يبدأ من ألف جنيه ومضاعفات الألف جنيه. - مدة الشهادة: 3 سنوات.
- Fri 04 Dec | قناة صدى البلد | تفاصيل شهادة ادخار البنك التجاري الدولي CIB بعائد مقدم 40% لمدة 3 سنوات
  https://elbaladtv.net/تفاصيل-شهادة-ادخار-البنك-التجاري-الدو
  (page: did not load (403))
## TMGH  (8 leads)
- Fri 04 Dec | شبكة تواصل الإخبارية | 800 مليار جنيه قيمة أصول «طلعت مصطفى» ومستهدف زيادتها 4 أضعاف
  https://twaslnews1.twaslnews.com/8801209/
  (page read: it never names the company, so probably not about it: skip)
- Fri 04 Dec | العربي الجديد | صفقة حكومية غامضة في مصر: منح طلعت مصطفى أرض "الحزب الوطني"
  https://www.alaraby.co.uk/economy/صفقة-حكومية-غامضة-في-مصر-منح-طلعت-مصطفى-أرض-الحزب-الوطني
  (page: did not load (403))
- Thu 03 Dec | Billionaires.Africa | Hisham Talaat Moustafa Invests $1 Billion in Cairo
  https://www.billionaires.africa/2026/12/03/egyptian-billionaire-hisham-talaat-moustafa-commits-1-billion-to-new-cairo-hotel-project/
  > Egyptian billionaire Hisham Talaat Moustafa’s Talaat Moustafa Group is investing more than $1 billion in a new hotel and tourism development along the Nile in central Cairo, deepening the company’s push into hospitality and recurring income.
- Thu 03 Dec | أصول مصر | الأسهم العقارية بالبورصة المصرية.. طلعت مصطفى وعامر جروب يتصدران الارتفاعات الخميس
  https://www.osoulmisrmagazine.com/454038
  > الأسهم العقارية بالبورصة المصرية.. طلعت مصطفى وعامر جروب يتصدران الارتفاعات الخميس تباين أداء أسهم الشركات العقارية المدرجة بالبورصة المصرية في ختام تعاملات جلسة اليوم الخميس، إذ ارتفعت أسهم شركتين، بينما تراجعت 7 أسهم، واستقر سهم واحد دون تغيير.
- Thu 03 Dec | مجلة أرقام | طلعت مصطفى والصندوق السيادي يطلقان مشروعاً فندقياً وسكنياً عالمياً على النيل باستثمارات ضخمة
  https://arqam.news/614679/
- Thu 03 Dec | Construction Review | TMG Cairo Hotel Project Secures Over US$1 Billion Investment for Three Hotels with 1,800 Rooms
  https://constructionreviewonline.com/tmg-cairo-hotel-project-secures-over-us1-billion-investment-for-three-hotels-with-1800-rooms/
- Thu 03 Dec | https://www.youlyou.com/ | أكثر من 100 مطعم مستهدف.. كيف تخطط مجموعة طلعت مصطفى للتوسع مع «ماري براون» في مصر؟
  https://www.youlyou.com/109153
- Thu 03 Dec | CNN الاقتصادية | «طلعت مصطفى» تبحث تنفيذ مشروع مدينة اقتصادية في العراق
  https://cnnbusinessarabic.com/sectors/1153886/طلعت-مصطفى-تبحث-تنفيذ-مشروع-مدينة-اقتصادية-في-العراق
## ETEL  (8 leads)
- Thu 03 Dec | scanx.trade | Tejas Networks deploys 400 Gbps optical solution on Telecom Egypt network
  https://scanx.trade/stock-market-news/companies/tejas-networks-deploys-high-capacity-optical-solution-telecom-egypt/57742158
  > Tejas Networks deploys 400 Gbps optical solution on Telecom Egypt network - Tejas Networks deployed TJ1600 optical transport on Telecom Egypt - Solution validated for 400 Gbps transmission on live network - Platform supports up to 1.2 Tbps per channel capacity - Deployment supports Telecom Egypt's fiberization and digital transformation goals
- Thu 03 Dec | menafn | حلول النقل الضوئي عالية السعة من تيجاس نتوركس تدخل الخدمة على شبكة المصرية للاتصالات
  https://menafn.com/arabic/1112058562/حلول-النقل-الضوئي-عالية-السعة-من-تيجاس-نتوركس-تدخل-الخدمة-على-شبكة-المصرية-للاتصالات
  > حلول النقل الضوئي عالية السعة من تيجاس نتوركس تدخل الخدمة على شبكة المصرية للاتصالات
- Thu 03 Dec | TelecomTalk | Tejas Optical Platform Goes Live on Telecom Egypt After 400 Gbps Validation
  https://telecomtalk.info/tejas-optical-platform-live-on-telecom-egypt/1014671/
  > Tejas Networks said on December 2 that its TJ1600 optical transport platform is live on Telecom Egypt’s network. The Indian equipment maker said the system went into service after testing its transmission performance and reliability at 400 Gbps against Telecom Egypt’s technical requirements.
## SWDY  (1 leads)
- Wed 02 Dec | جريدة المال | «السويدي وطنية» تخطط لتحقيق مبيعات بقيمة 4 مليارات جنيه بنهاية 2026
  https://almalnews.com/2151229/«السويدي-وطنية»-تخطط-لتحقيق-مبيعات-بقيمة-4/
  > تستهدف "السويدي وطنية" للصناعات والمشروعات الهندسية تحقيق زيادة في مبيعاتها بنسبة 33% لتصل إلى نحو 4 مليارات جنيه بنهاية 2026، مقارنة مع حوالي 3 مليارات خلال 2025، وفقًا لما كشفه محمود صابر المدير المالي بالشركة، لـ«المال».
## ORAS  (1 leads)
- Thu 03 Dec | Securities.io | OCI Sets Net Orascom Construction Distribution at 0.3953 Shares
  https://www.securities.io/oci-sets-net-orascom-construction-distribution-at-0-3953-shares/
  > Key PointsOCI shareholders receive 0.3953 Orascom Construction shares per share after Dutch… - OCI shareholders receive 0.3953 Orascom Construction shares per share after Dutch dividend withholding tax.
## FWRY  (8 leads)
- Wed 02 Dec | العالم اليوم | فوري وسبيكة توقعان شراكة استراتيجية لتقديم حلول دفع رقمية متكاملة تدعم الاستثمار في الذهب والفضة
  https://alalamelyoum.co/298828/
  (page: did not load (403))
- Wed 02 Dec | جريدة البورصة | فوري تتعاون مع "سبيكة" لتسهيل الاستثمار الرقمي في الذهب والفضة
  https://alborsaanews.com/2026/12/02/2010951
  > وقعت شركة فوري لتكنولوجيا البنوك والمدفوعات الإلكترونية اتفاقية شراكة استراتيجية مع منصة “سبيكة” المتخصصة في الاستثمار الرقمي بالذهب والفضة، لتقديم حلول دفع رقمية متكاملة تسهّل تمويل حسابات العملاء وإتمام معاملاتهم الاستثمارية.
- Wed 02 Dec | البوابة نيوز | "فوري" و"سبيكة" توقعان شراكة لتسهيل الاستثمار في الذهب والفضة
  https://www.albawabhnews.com/5443509
  (page: did not load (403))
## ABUK  (8 leads)
- Fri 04 Dec | Pioneers Misr | إيقاف التداول على سهمي «أبوقير للأسمدة» و«موبكو» لحين الرد على البورصة بشأن أنباء الاندماج
  https://pioneersmisr.com/124884/
  > قررت إدارة البورصة المصرية، اليوم الأربعاء الموافق 2 ديسمبر 2026، إيقاف التعامل على أسهم شركتي «أبوقير للأسمدة والصناعات الكيماوية» و«مصر لإنتاج الأسمدة – موبكو»، وذلك لحين قيام الشركتين بالرد على استفسارات البورصة بشأن ما تم تداوله حول دراسة تنفيذ صفقة استحواذ بينهما.
- Thu 03 Dec | شبكة تواصل الإخبارية | تحرك حكومي جديد.. هل تندمج «موبكو» و«أبوقير للأسمدة»؟
  https://twaslnews1.twaslnews.com/8751869/
  > تدرس الحكومة المصرية تنفيذ صفقة استحواذ محتملة بين شركتي مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة والصناعات الكيماوية، في خطوة تستهدف تأسيس كيان اقتصادي أكبر يتمتع بقدرات مالية وإنتاجية وتنافسية قوية، بما يدعم إعادة هيكلة صناعة الأسمدة والكيماويات في مصر ويعزز قدرتها على المنافسة في الأسواق المحلية والعالمية.
- Wed 02 Dec | المصري اليوم | أبوقير للأسمدة يهزم منتخب السويس بتروجيت في كأس عاصمة مصر (فيديو)
  https://www.almasryalyoum.com/news/details/4427209
  > أبوقير للأسمدة يهزم منتخب السويس بتروجيت في كأس عاصمة مصر (فيديو) حقق أبوقير للأسمدة الفوز على نظيره منتخب السويس بتروجيت، بهدفين دون رد، في المباراة التي جمعت بينهما مساء اليوم الأربعاء، في إطار مسابقة كأس عاصمة مصر.
- Wed 02 Dec | جريدة الدستور | أبوقير للأسمدة يفوز على منتخب السويس بتروجيت فى كأس عاصمة مصر
  https://www.dostor.org/5799570
  (page: did not load (403))
- Wed 02 Dec | بوابة أخبار اليوم الإلكترونية | سيراميكا وأبوقير للأسمدة
  https://m.akhbarelyom.com/Tags/NewsTagList/1976919/1/سيراميكا-وأبوقير-للأسمدة
- Wed 02 Dec | اخبارك نت | سهم «موبكو» يقفز 10% عقب توضيحات بشأن دراسة الاندماج مع «أبوقير للأسمدة» | أموال الغد
  https://www.akhbarak.net/news/details/49584193/4/سهم-موبكو-يقفز-10-عقب-توضيحات-بشأن-دراسة-الاندماج-مع-أبوقير-للأسمدة-أموال-الغد
- Wed 02 Dec | Ahram Online | Egypt studies merger of state-owned Mopco, Abu Qir Fertilizers to create larger entity - Markets & Companies - Business
  https://english.ahram.org.eg/NewsContentP/3/584949/Business/Egypt-studies-merger-of-stateowned-Mopco,-Abu-Qir-.aspx
- Wed 02 Dec | اخبارك نت | البورصة توقف التداول على «موبكو» و«أبوقير للأسمدة» لحين ورود بيان من الشركتين | أموال الغد
  https://www.akhbarak.net/news/details/49584208/4/البورصة-توقف-التداول-على-موبكو-و-أبوقير-للأسمدة-لحين-ورود-بيان-من-الشركتين-أموال-الغد
## HRHO  (8 leads)
- Fri 04 Dec | المصري اليوم | «فيركيم مصر» تعين «هيرميس» لدراسة تمويل توسعاتها
  https://www.almasryalyoum.com/news/details/4428264
  > «فيركيم مصر» تعين «هيرميس» لدراسة تمويل توسعاتها وافق مجلس إدارة شركة فيركيم مصر للأسمدة والكيماويات بالإجماع على تعيين شركة إى إف جى هيرميس لترويج وتغطية الاكتتاب، لدراسة آليات تمويل التوسعات المستقبلية للشركة، وعلى رأسها مشروع شركة النيل فيركيم للأسمدة الفوسفاتية.
- Thu 03 Dec | شبكة تواصل الإخبارية | «إي إف چي هيرميس» تنفذ طرح «مصر لتأمينات الحياة» بقيمة 9.6 مليار جنيه
  https://twaslnews1.twaslnews.com/8747158/
  > تمت شركة «إي إف چي هيرميس»، بنك الاستثمار التابع لمجموعة «إي إف چي القابضة»، دور المنسق الدولي الأوحد ومدير الطرح الأوحد للاكتتاب العام الأولي لشركة «مصر لتأمينات الحياة» في البورصة المصرية، بقيمة 9.6 مليار جنيه، بما يعادل نحو 178 مليون دولار، وبدأ تداول أسهم الشركة اليوم.
- Thu 03 Dec | آراب فاينانس | EFG Hermes completes advisory on Misr Life Insurance’s EGX IPO
  https://www.arabfinance.com/en/news/newdetails/efg-hermes-completes-advisory-on-misr-life-Insurance-ipo
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## CLHO  (3 leads)
- Fri 04 Dec | Pioneers Misr | تنفيذ صفقة على أسهم «مستشفى كليوباترا» بقيمة 296.94 مليون جنيه
  https://pioneersmisr.com/124886/
  > أعلنت إدارة البورصة المصرية، اليوم الأربعاء الموافق 2 ديسمبر 2026، عن تنفيذ صفقة نقل ملكية على أسهم شركة «مستشفى كليوباترا» بقيمة إجمالية بلغت 296,943,503 جنيهات، وذلك في إطار نظام الإثابة والتحفيز المخصص للعاملين بالشركة.
- Wed 02 Dec | اخبارك نت | تنفيذ صفقة على 18.36 مليون سهم بـ«مستشفى كليوباترا» بقيمة 296.9 مليون جنيه | أموال الغد
  https://www.akhbarak.net/news/details/49584000/4/تنفيذ-صفقة-على-18-36-مليون-سهم-بـ-مستشفى-كليوباترا-بقيمة-296-9-مليون-جنيه-أموال-الغد
  > أعلنت شركة مستشفى كليوباترا، تنفيذ صفقة على أسهمها المصدرة لعدد 18,363,853 سهمًا، بقيمة إجمالية بلغت 296.94 مليون جنيه. أوضحت الشركة، في إفصاح لبورصة مصر، أن الصفقة تم تنفيذها اليوم الأربعاء 2 ديسمبر 2026، في إطار نظام الإثابة والتحفيز للعاملين بالشركة.
- Wed 02 Dec | menafn | تنفيذ صفقة على أسهم كليوباترا بـ296.9 مليون جنيه ضمن نظام الإثابة
  https://menafn.com/arabic/1112053772/تنفيذ-صفقة-على-أسهم-كليوباترا-بـ2969-مليون-جنيه-ضمن-نظام-الإثابة
  > تنفيذ صفقة على أسهم كليوباترا بـ296.9 مليون جنيه ضمن نظام الإثابة وجاء تنفيذ الصفقة ضمن نقل ملكية أسهم في إطار نظام الإثابة والتحفيز، على أسهم الشركة المصدرة لعدد 18,36 مليون سهم. موضوعات متعلقة “مدينة مصر” تشتري 1.2 مليون سهم خزينة بعد أنباء الإندماج..
## MFPC  (8 leads)
- Fri 04 Dec | Pioneers Misr | إيقاف التداول على سهمي «أبوقير للأسمدة» و«موبكو» لحين الرد على البورصة بشأن أنباء الاندماج
  https://pioneersmisr.com/124884/
  > قررت إدارة البورصة المصرية، اليوم الأربعاء الموافق 2 ديسمبر 2026، إيقاف التعامل على أسهم شركتي «أبوقير للأسمدة والصناعات الكيماوية» و«مصر لإنتاج الأسمدة – موبكو»، وذلك لحين قيام الشركتين بالرد على استفسارات البورصة بشأن ما تم تداوله حول دراسة تنفيذ صفقة استحواذ بينهما.
- Thu 03 Dec | شبكة تواصل الإخبارية | اندماج موبكو وأبو قير للأسمدة.. كيان يسيطر على 48% من طاقة إنتاج اليوريا في مصر
  https://twaslnews1.twaslnews.com/8773249/
  > رائد الصعوب لـ”البوصلة الاقتصادية” الدمج قد يعزز صادرات الأسمدة المصرية إلى 2 مليون طن سنويًا.. وإعادة تسعير الغاز تهدد بتكاليف إضافية تصل إلى 412.5 مليون دولار [Figures on the page: consolidated; unaudited or preliminary. Check which one each figure is.]
- Thu 03 Dec | شبكة تواصل الإخبارية | تحرك حكومي جديد.. هل تندمج «موبكو» و«أبوقير للأسمدة»؟
  https://twaslnews1.twaslnews.com/8751869/
  > تدرس الحكومة المصرية تنفيذ صفقة استحواذ محتملة بين شركتي مصر لإنتاج الأسمدة «موبكو» وأبوقير للأسمدة والصناعات الكيماوية، في خطوة تستهدف تأسيس كيان اقتصادي أكبر يتمتع بقدرات مالية وإنتاجية وتنافسية قوية، بما يدعم إعادة هيكلة صناعة الأسمدة والكيماويات في مصر ويعزز قدرتها على المنافسة في الأسواق المحلية والعالمية.
- Thu 03 Dec | عالم المال | الحكومة تعلق على دمج «أبو قير» و«موبكو»: كيان عملاق لتعظيم قيمة الأصول
  https://alamalmal.net/article/944887/الحكومة-تعلق-على-دمج-«أبو-قير»-و«موبكو»
  > في تعليق حكومي على المقترح المتداول خلال الساعات الماضية بشأن دمج شركتي أبو قير للأسمدة ومصر لإنتاج الأسمدة «موبكو» في كيان استثماري واحد، كشف الدكتور هاشم السيد، مساعد رئيس مجلس الوزراء ورئيس وحدة الشركات المملوكة للدولة، أن الحكومة تدرس أفكارًا لتأسيس كيانات اقتصادية كبرى من خلال الشركات المقيدة بالبورصة المصرية، بما يعزز أحجام الشركات المدرجة ...
- Thu 03 Dec | جريدة البورصة | "موبكو وأبوقير" على أعتاب كيان موحد يعيد رسم خريطة قطاع الأسمدة
  https://alborsaanews.com/2026/12/03/2010980
- Wed 02 Dec | عالم المال | دمج شركتي موبكو وأبو قير للأسمدة
  https://alamalmal.net/tagnews/262797/دمج-شركتي-موبكو-وأبو-قير-للأسمدة/1
- Wed 02 Dec | بالبلدي | هاشم السيد: دراسة استحواذ بين موبكو وأبو قير للأسمدة لخلق كيان أكبر.. وطرح حصص من بنكي الأهلي ومصر مستقبلاً
  https://belbalady.net/7722567
- Wed 02 Dec | بالبلدي | خبير : اندماج «موبكو» و«أبو قير» يخلق كيانًا ينافس «التجاري الدولي» على الوزن النسبي بمؤشر EGX30
  https://belbalady.net/7722566
## EAST  (1 leads)
- Wed 02 Dec | شبكة تواصل الإخبارية | لاتحاد السكندري يختتم استعداداته لمواجهة الشرقية للدخان بكأس عاصمة مصر
  https://twaslnews1.twaslnews.com/8673885/
  > يختتم الفريق الأول لكرة القدم بنادي الاتحاد السكندري، بقيادة مديره الفني حمزة الجمل، استعداداته لمواجهة فريق الشرقية للدخان، غدًا الخميس، ضمن منافسات بطولة كأس عاصمة مصر، في المباراة المقرر إقامتها على ملعب جهاز الرياضة العسكري، في تمام الثامنة مساءً.
## EMFD  (2 leads)
- Wed 02 Dec | آراب فاينانس | 110% نموًا في أرباح إعمار مصر خلال 9 أشهر
  https://www.arabfinance.com/ar/news/20279
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | آراب فاينانس | لجنة القيد توافق على زيادة رأس مال إعمار مصر
  https://www.arabfinance.com/ar/news/22895
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Fri 04 Dec | فيتو | هل متاح الإيداع بدون بطاقة في ماكينات الصراف الآلي بـ «بنك القاهرة»؟
  https://www.vetogate.com/5784052
  > هل متاح الإيداع بدون بطاقة في ماكينات الصراف الآلي بـ «بنك القاهرة»؟ يتساءل العديد من عملاء بنك القاهرة عن إمكانية الإيداع بدون بطاقة في ماكينات الصراف الآلي. وأوضح مسؤولو بنك القاهرة أنه بالفعل متاح خدمة «الإيداع بدون بطاقة» من خلال ماكينات الصراف الآلي التابعة للبنك ATM.
- Thu 03 Dec | بوابة أخبار اليوم الإلكترونية | بنك القاهرة وماستركارد يعززان تعاونهما لدعم الابتكار في مجال المدفوعات الرقمية في مصر
  https://akhbarelyom.com/news/newdetails/4917661/1/بنك-القاهرة-وماستركارد-يعززان-تعاونهما-ل
  > في إطار شراكتهما الاستراتيجية، يواصل كل من بنك القاهرة وماستركارد تعزيز الابتكار في مجال المدفوعات في السوق المصرية، عبر التوسع في محفظة بطاقات البنك لتشمل بطاقات الائتمان والخصم المباشر للأفراد.
- Thu 03 Dec | شبكة تواصل الإخبارية | وزير الاستثمار: طرح بنك القاهرة ومصر لتأمينات الحياة يمثل إضافة مهمة إلى رأس المال السوق للبورصة
  https://twaslnews1.twaslnews.com/8768378/
  (page: only 46 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## EGAL  (3 leads)
- Thu 03 Dec | https://ekhbary24.com/ | إنجازات شركة مصر للألومنيوم وخطط التوسع
  https://ekhbary24.com/article/82516
  > نظم الاتحاد العام لنقابات عمال مصر مؤتمرًا عماليًا بمجمع مصر للألومنيوم في نجع حمادي، تحت عنوان "دعم الدولة المصرية"، بمشاركة 500 قيادة عمالية ونقابية، بهدف تعزيز التواصل المباشر مع العاملين وترسيخ الوعي بقضايا الوطن والإنتاج. أهداف المؤتمر ومحاور النقاش إنجازات شركة مصر للألومنيوم وخطط التوسع
- Thu 03 Dec | بوابة أخبار اليوم الإلكترونية | أمينات الحياة ومصر للألومنيوم
  https://m.akhbarelyom.com/Tags/NewsTagList/1979676/1/أمينات-الحياة-ومصر-للألومنيوم
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 03 Dec | اخبارك نت | مصر للألومنيوم تخفض أسعار الخام 10 آلاف جنيه للطن خلال ديسمبر.. والتراجع يصل إلى 4.9% | أموال الغد
  https://akhbarak.net/news/details/49585470/4/مصر-للألومنيوم-تخفض-أسعار-الخام-10-آلاف-جنيه-للطن-خلال-ديسمبر-والتراجع-يصل-إلى-4-9-أموال-الغد
  > خفضت شركة مصر للألومنيوم أسعار خاماتها الموجهة للسوق المحلية خلال شهر ديسمبر 2026، بقيمة 10 آلاف جنيه للطن لمختلف الأصناف، مقارنة بمستويات الأسعار المسجلة في نوفمبر الماضي، لتتراوح نسب التراجع بين 4.4% و4.9%.
## AMOC  (2 leads)
- Thu 03 Dec | قناة ومنصة المشهد - أخبار العالم اليوم | برد قارس ووفيات قياسية.. أوروبا تحاكي سيناريو انهيار "تيار أموك" المناخي
  https://www.almashhad.com/article/459217420284850-entertainment/188911770789290-برد-قارس-ووفيات-قياسية-أوروبا-تحاكي-سيناريو-انهيار-تيار-أموك-المناخي/
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Wed 02 Dec | آراب فاينانس | أموك تضاعف أرباحها وتحقق 3.474 مليار جنيه بنهاية سبتمبر 2026
  https://arabfinance.com/ar/news/newdetails/أموك-تضاعف-أرباحها-وتحقق-3و474-مليار-جنيه-بنهاية-سبتمبر-2026
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SKPC  (1 leads)
- Thu 03 Dec | جريدة باور نيوز الاخبارية | سيدبك تعزز حضورها في الأسواق المحلية والعالمية بدخول مجال تطبيقات العبوات الدوائية وفقاً لأعلى المعايير الدولية
  https://powernews.cc/?p=295714
  > باور نيوز : خاص في إطار استراتيجيه شركة سيدي كرير للبتروكيماويات (سيدبك) المستمرة لتطوير منتجاتها من البولي إيثيلين وتوسيع نطاق تطبيقاتها لخدمة مختلف القطاعات الصناعية، وتعزيز قدرتها التنافسية في الأسواق المحلية والعالمية، نجحت الشركة في تأهيل ثلاثة من منتجاتها من البولي إيثيلين عالي الكثافة (HDPE) للاستخدام في تصنيع العبوات الدوائية.
## EFID  (2 leads)
- Fri 04 Dec | شبكة تواصل الإخبارية | الزمالك يعزز شراكته مع إيديتا بإضافة شعار الشركة إلى الزي الرسمي
  https://twaslnews1.twaslnews.com/8809791/
  (page: only 49 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 03 Dec | Yahoo Finance UK | Edita Food Industries Company (S.A.E) (EFID.CA) Seasonal returns chart
  https://uk.finance.yahoo.com/quote/EFID.CA/seasonality/
  (page: did not load (404))
## AAPL  (8 leads)
- Fri 04 Dec | The Motley Fool | 1 Stat That Makes Apple Hard to Ignore This December
  https://www.fool.com/investing/2026/12/04/1-stat-that-makes-apple-hard-to-ignore-this-december/
  > By Neil Patel – - Apple spent only $9 billion on capital expenditures in fiscal 2026, lifting free cash flow 38% to $136.1 billion. In fiscal 2026 (ended Sept. 26), Apple (AAPL -1.17%) spent just $9 billion on capital expenditures, down from $12.7 billion the year before.
- Fri 04 Dec | Trefis | Can Apple Turn $10,000 Into $11 Million Again?
  https://www.trefis.com/stock/aapl/articles/631200/can-apple-turn-10-000-into-11-million-again/2026-12-04
  > Can Apple Turn $10,000 Into $11 Million Again? Today’s big story: What’s Next With Nvidia Stock? If you had put $10,000 into Apple on Dec 3, 2001, and reinvested the dividends, you would have about $11.0 million at Thursday’s close, Dec 3. In the S&P 500, the same $10,000 grew to about $102,000.
- Fri 04 Dec | Yahoo Finance | Apple (AAPL) Stock Could Be 31% Overvalued Following Encryption Push
  https://finance.yahoo.com/markets/stocks/articles/apple-aapl-stock-could-31-061518354.html
  > Apple has climbed to a recent close of US$346.85 after a strong multi‑year run. This puts a sharper spotlight on whether that share price lines up with the cash flows the business can generate over time.
## MSFT  (8 leads)
- Fri 04 Dec | Nacionale | Which stocks are tied to OpenAI? Microsoft, Oracle, CoreWeave and the chipmakers
  https://www.nacionale.com/en/articles/which-stocks-are-tied-to-openai-microsoft-oracle-coreweave-softbank-revenue-miss
  (page: did not load (403))
- Fri 04 Dec | Blockchain News | Microsoft (MSFT) Stock Price Prediction: Oversold at $459.26 as $470 resistance caps the rebound
  https://blockchain.news/news/20261204-price-prediction-msft-oversold-at-45926-as-470-resistance
  > Price action: Microsoft is trading below key trend markers Microsoft (MSFT) finished at $459.26 after a 3.35% decline, leaving the stock below its 7-day, 20-day, 50-day and 200-day moving averages.
- Fri 04 Dec | Simply Wall St | Is Microsoft (MSFT) Priced For Perfection On AI Cash Flow?
  https://simplywall.st/stocks/us/software/nasdaq-msft/microsoft/news/is-microsoft-msft-priced-for-perfection-on-ai-cash-flow
  > Microsoft has pulled back in recent weeks after a strong multi year run, and the question now is whether the current share price lines up with the cash flows the business can reasonably produce.
## NVDA  (8 leads)
- Fri 04 Dec | The Globe and Mail | Is Nvidia Still a Millionaire-Maker Stock?
  https://www.theglobeandmail.com/investing/markets/markets-news/motley/9136145/is-nvidia-still-a-millionaire-maker-stock/
  > - Nvidia's stock has dropped about 36% from its October highs, but its chips remain essential for AI data centers. - Demand is broadening beyond the cloud giants, which are building their own competing chips.
- Fri 04 Dec | Barron's | Nvidia Stock Drops. It’s More Than Just Huang’s Bruising Trip to Congress.
  https://www.barrons.com/articles/nvidia-stock-price-jensen-huang-8c94c0fb
  (page: did not load (401))
- Fri 04 Dec | Trefis | Bloom Energy Rose 38-Fold. Next Nvidia Or Super Micro?
  https://www.trefis.com/stock/be/articles/631258/bloom-energy-rose-38-fold-next-nvidia-or-super-micro/2026-12-04
  > Bloom Energy Rose 38-Fold. Next Nvidia Or Super Micro? Today’s big story: What’s Next With Nvidia Stock? Its stock rose 38-fold from October 2024 to June 2026, then lost 59%. At Thursday’s close on Dec 3, it was 34% below its June high.
## AMZN  (8 leads)
- Fri 04 Dec | FourWeekMBA | $1,000 in Amazon Before AWS Launched Is Now $143,012
  https://fourweekmba.com/ai-1000-in-amazon-before-aws-launched-is-now-143012/
  (page: did not load (403))
- Fri 04 Dec | شبكة تواصل الإخبارية | The streaming battle enters its profit era: Netflix and Amazon compete for advertising Dollars | FXStreet
  https://twaslnews1.twaslnews.com/8813775/
  > Netflix aired the Packers against the Rams on Thanksgiving Eve. Two days later, Prime Video had the Broncos against the Steelers on the Black Friday schedule (per the NFL’s viewing guide), and Amazon let viewers shop for gear and deals shown during the broadcast (as Amazon’s announcement outlined). [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 04 Dec | CryptoRank | Amazon (Securitize Tokenized Stock): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/amazon-securitize-tokenized-stock
  (page: did not load (403))
## GOOGL  (8 leads)
- Fri 04 Dec | Binance | Binance Will Support the Cash Dividend Distribution of Alphabet Inc. (GOOGL), BitMine Immersion Technologies, Inc. (BMNR), Hewlett Packard Enterprise (HPE) and Taiwan Semiconductor Manufacturing Company Li
  https://www.binance.com/en/support/announcement/a565007f5e9d42c28c4fd79608282b5a
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Fri 04 Dec | BBN Times | Why Did Google Stock Jump 7%? Alphabet's SpaceX Computing Deal and the Return of the AI Trade
  https://www.bbntimes.com/financial/google-stock-jumps-spacex-compute-ai-trade
  > Why Did Google Stock Jump 7%? Alphabet's SpaceX Computing Deal and the Return of the AI Trade Alphabet shares surged 7.35% on Monday after Elon Musk revealed that Google wants to rent even more computing power from SpaceX and Morgan Stanley declared the AI sell-off over.
- Fri 04 Dec | Blockchain News | Alphabet (GOOGL) Stock Price Prediction: $284.40 tests near-term support as analyst targets stay far above spot
  https://blockchain.news/news/20261204-price-prediction-googl-28440-tests-near-term-support-as
  > Price action is soft, but the tape is not broken Alphabet (Google) (GOOGL) is trading at $284.40 after a 2.71% 24-hour decline, with the session range stretching from $293.13 down to $284.28.
## META  (8 leads)
- Fri 04 Dec | Blockchain News | Meta Platforms (META) Stock Price Prediction: Scotiabank’s $750 call meets a $618 pullback and mixed short-term tape
  https://blockchain.news/news/20261204-price-prediction-meta-scotiabanks-750-call-meets-a-618
  > AI spend is still the debate, but the market is no longer paying up for perfection Meta Platforms (META) is trading at $618.36 after a 4.44% drop over the last 24 hours, with the session range stretching from $647.20 down to $614.94.
- Fri 04 Dec | GuruFocus | Meta (META) Declares $0.525 Quarterly Dividend, Payable Dec. 22
  https://www.gurufocus.com/news/9239217/meta-meta-declares-0525-quarterly-dividend-payable-dec-22
  (page: did not load (403))
- Fri 04 Dec | Univest | Meta Shares Fall 3% as EU Escalates Scam Ads Probe
  https://univest.in/blogs/meta-shares-fall-3-percent-eu-dsa-probe-facebook-instagram-scam-ads-december-2026
  > Meta Shares Fall 2.8% to $628 on 3 December 2026 as EU Finds Facebook and Instagram Failed to Curb Scam Ads; Fine Could Reach 6% of Turnover Updated: 4 Dec 2026 • 10:02 am
- Fri 04 Dec | The Motley Fool | Meta Stock Could Post Only Its 3rd Full-Year Loss as a Public Company. History Says What Came Next.
  https://www.fool.com/investing/2026/12/03/meta-stock-could-post-only-its-3rd-full-year-loss-as-a-public-company-history-says-what-came-next/
  > By Daniel Sparks – - Meta stock gained around 57% in 2019 and almost tripled in 2023, the years after its two full-year losses. - Meta's capital spending grew only modestly in 2019 and dropped in 2023. - Meta expects capital expenditures of $135 billion to $145 billion this year, almost double its 2025 total. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Fri 04 Dec | Investing.com Australia | Meta declares $0.525 quarterly dividend payable Dec. 22 By Investing.com
  https://au.investing.com/news/stock-market-news/meta-declares-0525-quarterly-dividend-payable-dec-22-93CH-4812003
- Fri 04 Dec | Gotrade | Meta Declares Quarterly Dividend of $0.525 a Share
  https://www.heygotrade.com/en/news/meta-declares-quarterly-dividend-0-525-per-share/
- Fri 04 Dec | marketscreener.com | Meta Platforms Inc. Declares Quarterly Dividend of $0.525 per Share, Payable Dec. 22, to Shareholders of Record Dec. 14
  https://www.marketscreener.com/news/meta-platforms-inc-declares-quarterly-dividend-of-0-525-per-share-payable-dec-22-to-shareholder-ce7851ddd08df225
- Thu 03 Dec | Briefs Finance | Meta Declares $0.525 Quarterly Dividend
  https://www.briefs.co/news/meta-sets-0-525-quarterly-dividend-payable-dec-22/
## TSLA  (8 leads)
- Fri 04 Dec | Benzinga | Elon Musk Defends Tesla’s Cybertruck Shutdown: Says Cybercab Could Deliver 10X Profit, 5X Production
  https://www.benzinga.com/markets/tech/26/12/63862861/elon-musk-defends-teslas-cybertruck-shutdown-says-cybercab-could-deliver-10x-profit-5x-production
  (page: did not load (403))
- Fri 04 Dec | Yahoo Finance | Tesla leaves shareholders in the dark on potential SpaceX merger
  https://finance.yahoo.com/technology/article/tesla-leaves-shareholders-in-the-dark-on-potential-spacex-merger-225848049.html
  > Tesla (TSLA) shareholders tuning in Thursday to hear what Elon Musk had to say about a potential SpaceX (SPCX) merger came away very disappointed. Musk didn't say a word about it.
- Fri 04 Dec | TradingView | Tesla gets a golden cross; the last one sparked a 12% two-week jump
  https://www.tradingview.com/news/seekingalpha:688586899094b:0-tesla-gets-a-golden-cross-the-last-one-sparked-a-12-two-week-jump/
  > Tesla gets a golden cross; the last one sparked a 12% two-week jump Tesla TSLA has formed its first golden cross since September 2025, with the stock's 50-day moving average climbing above its 200-day average, according to Barchart.
## JPM  (8 leads)
- Fri 04 Dec | TradingView | REG - Gamma Communications JPMorgan Chase & Co - Holding(s) in Company
  https://www.tradingview.com/news/reuters.com,2026-12-04:newsml_RSD8817Fa:0-reg-gamma-communications-jpmorgan-chase-co-holding-s-in-company/
  > REG - Gamma Communications JPMorgan Chase & Co - Holding(s) in Company TR-1: Standard form for notification of major holdings JPMorgan Chase & Co.
- Fri 04 Dec | 매일경제 | [Exclusive] JPMorgan Chase Urged a Higher Allocation to Korean Stocks During the KOSPI’s Range-Bound Period ... “Also Considering Unlisted Stocks”
  https://www.mk.co.kr/en/stock/12225898
  (page read: it never names the company, so probably not about it: skip)
- Thu 03 Dec | Kalkine Media | JPMorgan Chase (NYSE:JPM) Draws Fresh Attention As A Transition Nears
  https://kalkinemedia.com/us/stocks/financial/jpmorgan-chase-nysejpm-draws-fresh-attention-as-a-transition-nears
  > - The update said the quality of JPMorgan's franchise, its growth profile and its returns support a premium to US peers. - Any discussion of capital levels and owner returns will likely draw attention as well, given the company's large capital base.
## XOM  (8 leads)
- Fri 04 Dec | CoinCodex | Exxon Mobil Tokenized gStocks Price: Live XOMG/USD Rate, Market Cap & XOMG Price Chart
  https://coincodex.com/crypto/exxon-mobil-tokenized-gstocks/
  > | Exchange | Price | Volume | Price/Volume |  | Action | | Gate | $ 161.76$ 74,571 |  | $ 161.76 | $ 74,571 | Trade Now | | Exxon Mobil Tokenized gStocks Price | $ 161.76 | | 24H Volume | $ 74,571 | | Dominance | 0.00% |
- Fri 04 Dec | CoinCodex | Exxon Mobil Tokenized gStocks (XOMG) Price History & Historical Data
  https://coincodex.com/crypto/exxon-mobil-tokenized-gstocks/historical-data/
  (page: only 52 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Thu 03 Dec | Wisevoter | ExxonMobil Sets 2027 Capex at $28B to $30B
  https://wisevoter.com/world/us/2026/12/03/exxonmobil-2027-capex-buyback-output-plan
  > ExxonMobil Sets 2027 Capex at $28B to $30B ExxonMobil laid out its 2027 corporate plan, keeping share buybacks steady while targeting higher upstream output. 3, 2026 in Oil and Gas by Wisevoter Business Desk ExxonMobil set 2027 cash capital spending at $28 billion to $30 billion and kept share repurchases at $20 billion.
## AVGO  (8 leads)
- Fri 04 Dec | Blockchain News | Broadcom (AVGO) Stock Price Prediction: $336 pivot in focus as AVGO trades below resistance but above support
  https://blockchain.news/news/20261204-price-prediction-avgo-336-pivot-in-focus-as-avgo
  > What the tape is saying Broadcom (AVGO) finished the latest move at $330.85, modestly below the $336.19 pivot and just above immediate support at $324.22. That leaves the stock in a narrow decision zone: close enough to support for dip buyers to defend, but still below the first meaningful resistance band at $342.83.
- Thu 03 Dec | MarketBeat | Broadcom (NASDAQ:AVGO) Stock Price Up 1.1% - Still a Buy?
  https://www.marketbeat.com/instant-alerts/price-broadcom-nasdaq-avgo-stock-price-up-11-still-a-buy-2026-12-03/
  > Broadcom (NASDAQ:AVGO) Stock Price Up 1.1% - Still a Buy? - Broadcom shares rose 1.1% to $344.08 on Thursday, while trading volume was 39% below its average. - Investors are focused on growing demand for Broadcom’s custom AI accelerators and networking products, including potential work for OpenAI.
- Thu 03 Dec | Yahoo Finance | Broadcom (AVGO) Heads Into December 9 Earnings With AI Chip Demand In Focus
  https://finance.yahoo.com/technology/ai/articles/broadcom-avgo-heads-december-9-221033944.html
  > - Broadcom (NasdaqGS:AVGO) is scheduled to report Q4 and FY2026 results on 9 December. - Analyst focus is on Broadcom's custom AI chips, with demand from customers such as Google, Meta and OpenAI under close watch. - Broker research flags Anthropic as on track to become Broadcom's largest custom chip customer by 2027.
## BRK.B  (8 leads)
- Fri 04 Dec | azcentral.com and The Arizona Republic | Warren Buffett made getting rich look easy. It wasn't | Opinion
  http://www.azcentral.com/story/opinion/2026/12/04/warren-buffett-investing-berkshire-hathaway/93066423007/
  (page: did not load (402))
- Fri 04 Dec | The Motley Fool | Warren Buffett's Successor, Greg Abel, Has 27% of Berkshire Hathaway's $359 Billion Portfolio Invested in 3 Stocks Yielding at Least 41% Annually
  https://www.fool.com/investing/2026/12/04/warren-buffett-successor-greg-abel-27-berkshire-hathaway-359-billion-portfolio-3-stocks-yielding-41-annually/
  > By Sean Williams – - The now-late Warren Buffett retired at the end of last year, passing the oversight of Berkshire’s $359 billion investment portfolio to Greg Abel. - Some of the longest-held stocks are doling out jaw-dropping yields relative to Berkshire Hathaway’s cost basis.
- Fri 04 Dec | The Globe and Mail | Warren Buffett's $377 Billion Warning to Wall Street Looms Larger Than Ever After His Passing
  https://www.theglobeandmail.com/investing/markets/stocks/BRK-B-N/pressreleases/9136147/warren-buffetts-377-billion-warning-to-wall-street-looms-larger-than-ever-after-his-passing/
  > - Berkshire Hathaway’s longtime pillar, Warren Buffett, passed away on Dec. - Although the Oracle of Omaha left investors with a wealth of investing knowledge, he also offered an ominous $377 billion warning prior to his passing. - Thankfully, patience has historically worked wonders for Berkshire Hathaway and its shareholders.
## WMT  (8 leads)
- Fri 04 Dec | marketscreener.com | Walmart Offers to Buy Back Flipkart Employee Shares as IPO Plans Delayed
  https://www.marketscreener.com/news/walmart-offers-to-buy-back-flipkart-employee-shares-as-ipo-plans-delayed-ce7851d2d880f127
  (page: did not load (403))
- Fri 04 Dec | Yahoo Finance | Walmart-owned Flipkart names Rohit Bhagat as CEO
  https://finance.yahoo.com/news/walmart-owned-flipkart-names-rohit-092437026.html
  > Walmart-owned Indian e-commerce firm Flipkart has named Rohit Bhagat as its executive chair and CEO, with the appointment effective in late February 2027. Bhagat will replace Kalyan Krishnamurthy, who leaves the company today, 4 December 2026. Bhagat has been chairman of PhonePe's – Walmart's financial services subsidiary– board for almost six years.
- Fri 04 Dec | The Globe and Mail | The Zacks Analyst Blog Highlights Costco, Walmart and BJ's Wholesale Club
  https://www.theglobeandmail.com/investing/markets/stocks/COST/pressreleases/9135914/the-zacks-analyst-blog-highlights-costco-walmart-and-bjs-wholesale-club/
  > The Zacks Analyst Blog Highlights Costco, Walmart and BJ's Wholesale Club Chicago, IL – December 4, 2026 – Zacks.com announces the list of stocks featured in the Analyst Blog. maintained its strong sales momentum in November 2026, supported by healthy comparable sales across its operating regions and continued growth in its digitally enabled business.
## V  (8 leads)
- Thu 03 Dec | Investing.com Canada | Form 8K Visa Inc For: 3 December By Investing.com
  https://ca.investing.com/news/stock-market-news/form-8k-visa-inc-for-3-december-93CH-4994381
  (page: did not load (403))
- Thu 03 Dec | The Motley Fool | Visa's New Dividend Gives 2008 IPO Investors a 28% Yield on Their Original Investment
  https://www.fool.com/investing/2026/12/03/visa-s-new-dividend-gives-2008-ipo-investors-a-28-yield-on-their-original-investment/
  > Most income investors probably aren't impressed by Visa's (V -0.64%) paltry forward yield of 0.7%. But if you had invested in Visa in its 2008 IPO, you'd actually be earning a 28.4% yield on your initial investment.
- Thu 03 Dec | Stock Titan | A Visa (V) officer proposes selling 6,902 shares from performance awards that vested Nov. 30.
  https://www.stocktitan.net/sec-filings/V/144-visa-inc-sec-filing-e8910b92170f.html
  > Visa officer Fabara proposes $2.93M stock sale Sentiment and the balance of points Rhea-AI Sentiment reads the wording of the document, how positive or negative its language is on a 1 to 5 scale. Fabara reported a proposed sale of 6,902 common shares, with an approximate sale date of December 3, 2026.
## ORCL  (8 leads)
- Fri 04 Dec | Trefis | Is Oracle Stock About To Rebound?
  https://www.trefis.com/stock/orcl/articles/631288/is-oracle-stock-about-to-rebound/2026-12-04?from=home_earnings
  > Is Oracle Stock About To Rebound? Oracle has lost more than half its value since early June. On Thursday it closed at $107.69, close to the price where the stock began a long rally in late 2023. Oracle has rallied from this price before, but the latest test failed
- Fri 04 Dec | Nacionale | Which stocks are tied to OpenAI? Microsoft, Oracle, CoreWeave and the chipmakers
  https://www.nacionale.com/en/articles/which-stocks-are-tied-to-openai-microsoft-oracle-coreweave-softbank-revenue-miss
  (page: did not load (403))
- Fri 04 Dec | Blockchain News | Oracle (ORCL) Stock Price Prediction: Slides to $102.24 as momentum breaks below short-term support
  https://blockchain.news/news/20261204-price-prediction-orcl-slides-to-10224-as-momentum-breaks
  > What happened and why it matters Oracle (ORCL) is trading at $102.24 after a 5.54% 24-hour decline, with the recorded range stretching from $110.36 to $102.03 and volume at $67.9 million on Binance futures.
## COST  (8 leads)
- Fri 04 Dec | The Globe and Mail | The Zacks Analyst Blog Highlights Costco, Walmart and BJ's Wholesale Club
  https://www.theglobeandmail.com/investing/markets/stocks/COST/pressreleases/9135914/the-zacks-analyst-blog-highlights-costco-walmart-and-bjs-wholesale-club/
  > The Zacks Analyst Blog Highlights Costco, Walmart and BJ's Wholesale Club Chicago, IL – December 4, 2026 – Zacks.com announces the list of stocks featured in the Analyst Blog. Stockss recently featured in the blog include: Costco Wholesale Corp. Costco's November Sales Surge as Value Strategy Pays Off
- Thu 03 Dec | Yahoo! Finance Canada | Costco Wholesale Corp Stock Fut (SCOST=F)
  https://ca.finance.yahoo.com/quote/SCOST=F/futures/
  (page: did not load (404))
- Thu 03 Dec | Barchart.com | As Nvidia and Other AI Stocks Bleed Red for 2026, Powerhouse Costco Stock Is Up More Than 25%
  https://www.barchart.com/story/news/9130012/as-nvidia-and-other-ai-stocks-bleed-red-for-2026-powerhouse-costco-stock-is-up-more-than-25
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## NFLX  (8 leads)
- Fri 04 Dec | Chosunbiz | Netflix shares Song Hyekyo and Gong Yoo photos ahead of ‘Tantara’ release
  https://biz.chosun.com/en/en-entertainment/2026/12/04/MRMOBO2JQFH2JGKVK7I7IV2FYE/
  > Couple photos of actors Song Hyekyo and Gong Yoo have been released. On the 4th, Netflix posted several photos on its official account with the caption, "Minja and Dong-gu's time, slowly building and leaving a lasting impression #SlowlyIntensely #Tantara."
- Fri 04 Dec | The Times of India | Netflix co-founder Marc Randolph shares his idea of a successful life: 'Staying married to the same perso
  https://timesofindia.indiatimes.com/relationships/netflix-co-founder-marc-randolph-shares-his-idea-of-a-successful-life-staying-married-to-the-same-person/articleshow/136444121.cms
  > Ask most tech founders to define success, and you’ll probably hear a rundown of valuations, exits, or the companies they scaled from scratch. Netflix co-founder Marc Randolph sees things a little differently.
- Thu 03 Dec | Yahoo Finance | Netflix Is a Once-in-a-Decade Opportunity at This Price
  https://finance.yahoo.com/markets/stocks/articles/netflix-once-decade-opportunity-price-234701388.html
  > Netflix (NASDAQ:NFLX) trimmed its 2026 advertising forecast in its latest quarter, and its shares dropped about 44% below their 52-week high. However, the company continues to deliver double-digit sales growth while profitability improves. Why Netflix's ad tier delay is a trade worth making
## INTC  (8 leads)
- Fri 04 Dec | Morningstar | Robbins LLP Urges INTC Investors Who Lost Money Investing in Intel Corporation to Contact the Firm About Leading the Class Action
  https://www.morningstar.com/news/pr-newswire/20261204la12369/robbins-llp-urges-intc-investors-who-lost-money-investing-in-intel-corporation-to-contact-the-firm-about-leading-the-class-action
  > Robbins LLP Urges INTC Investors Who Lost Money Investing in Intel Corporation to Contact the Firm About Leading the Class Action
- Fri 04 Dec | Blockchain News | Intel (INTC) Stock Price Prediction: $59.67 tests pivot support as analysts keep a Hold stance
  https://blockchain.news/news/20261204-price-prediction-intc-5967-tests-pivot-support-as-analysts
  > Price action: a pullback into the first support band Intel (INTC) finished the latest session at $59.67, down 2.96% on the day, after trading between $64.00 and $59.20.
- Fri 04 Dec | FinanceFeeds | Intel Stock $60: INTC After Report of Tesla Chip Talks
  https://financefeeds.com/intel-intc-stock-60-thursday-after-tesla-chip-talks-report-bull-63-bear-57/
  > - Premarket: $59.97 at 8:10 a.m. ET on Thursday 3 December, down 0.9 percent (Yahoo Finance). - Latest close: $60.50 on Wednesday 2 December, down 3.3 percent from Tuesday’s $62.54; Wednesday’s range was $58.82-$61.74 (Yahoo Finance). [Figures on the page: unaudited or preliminary; one quarter. Check which one each figure is.]
- Thu 03 Dec | Pluang | A securities class action alleges Intel misled ...
  https://pluang.com/en/news-feed/gugatan-kolektif-investor-intel-perlambatan-penjualan-pc
  (page: did not load (403))
- Thu 03 Dec | MarketBeat | Intel (NASDAQ:INTC) Stock Price Up 4.2% - Here's Why
  https://www.marketbeat.com/instant-alerts/price-intel-nasdaq-intc-stock-price-up-42-heres-why-2026-12-03/
- Thu 03 Dec | GuruFocus | Intel (INTC) Says Foundry Customers Are Eyeing Prepayments and Equity Stakes
  https://www.gurufocus.com/news/9238518/intel-intc-says-foundry-customers-are-eyeing-prepayments-and-equity-stakes
- Thu 03 Dec | Seeking Alpha | Intel CFO says some foundry clients considering equity investment (INTC:NASDAQ)
  https://seekingalpha.com/news/4679289-intel-cfo-says-some-foundry-clients-considering-equity-investment
- Thu 03 Dec | GlobeNewswire | INTC INVESTOR ALERT: Class Expanded to All Intel Securities
  https://www.globenewswire.com/news-release/2026/12/03/3415228/32716/en/intc-investor-alert-class-expanded-to-all-intel-securities-investors-with-substantial-losses-encouraged-to-contact-hagens-berman-before-jan-12th-deadline-in-
## LLY  (8 leads)
- Fri 04 Dec | Yahoo Finance | The Zacks Analyst Blog Highlights Eli Lilly, Mastercard, Marvell and Spruce Power
  https://finance.yahoo.com/markets/stocks/articles/zacks-analyst-blog-highlights-eli-070500739.html
  > Chicago, IL – December 4, 2026 – Zacks.com announces the list of stocks featured in the Analyst Blog. Every day the Zacks Equity Research analysts discuss the latest news and events impacting stocks and the financial markets. Stockss recently featured in the blog include: Eli Lilly and Co.
- Fri 04 Dec | Chosunbiz | Lilly pursues Alzheimer's treatment before symptoms appear
  https://biz.chosun.com/en/en-science/2026/12/04/G2HNRF7BTBE43IQKVDQ2I65GPY/?outputType=amp
  > "Alzheimer's disease is not simply a disease that causes memory loss. It robs patients of their dignity and the irreplaceable time they could spend with the people they cherish. Lilly has taken on this disease for more than 35 years because we want to protect patients' daily lives."
- Fri 04 Dec | Simply Wall St | What Eli Lilly Bulls Got Right
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/what-eli-lilly-bulls-got-right-1
  > If you had been weighing Eli Lilly in late 2025, the story looked powerful but crowded with execution and pricing risks. Holding Eli Lilly over the past year would have returned 37.9%, including dividends. That result sits against a year where Q3 2026 revenue and profit both rose, yet net margin moved lower.
Read 82 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: PHDC, JUFO, ALCN, EFIH.
