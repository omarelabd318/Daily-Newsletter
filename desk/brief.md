# Desk brief, Sunday, December 6, 2026

Built by run_data.py. Work for the run, not for publication.

## Steps
- **intraday**: ok in 30s (GitHub Actions). GLOBAL week and month: hourly from TradingView, brent, gold_usd, dxy, btc
- **rates**: ok in 1s (GitHub Actions). Rates: VIX to 2026-12-04 (21.67); Treasury yields to 2026-12-03 (10-year 5.08%).
- **valuation**: ok in 23s (GitHub Actions). LLY: $1.34tn, P/E (last 12 months) 44.5, Forecast P/E (fiscal 2026) 39.8 (the four quarters to Sep 2026)
- **movers**: ok in 20s (GitHub Actions). Market values: 39 of 39 updated
- **calendar**: ok in 0s (GitHub Actions). 2027-02-18 MSFT dividend 0.98
- **indicators**: ok in 0s (GitHub Actions). indicators: 49 series; EGX30 down, RSI 48.6
- **fairvalue**: ok in 1s (GitHub Actions). fair value: 53 stocks, k 16.4%, median P/E 9.7; cheapest AMOC +105%, MASR +78%, ORWE +75%; dearest ARAB -66%, LCSW -68%, BTFH -72%
- **views**: ok in 0s (GitHub Actions). Views: nothing to change.
- **results**: ok in 54s (GitHub Actions). 
- **news**: ok in 118s (GitHub Actions). 
- **leads**: ok in 81s (GitHub Actions). 
- **sources**: english.mubasher.info: 51 failed, 0 needed a retry (fetch_intraday.py, fetch_valuation.py, fetch_movers.py); query2.finance.yahoo.com: 2 failed, 0 needed a retry (fetch_intraday.py); data.sec.gov: 7 failed, 0 needed a retry (results_due.py); news.google.com: 0 failed, 1 needed a retry.

## What moved (latest close against the one before)
- EGX30 50,909.90 (-0.39%); EGX70 EWI 17,492.20 (-0.54%); USD/EGP 54.00 (-0.01%); Gold 21K 5,920.00 (+1.02%); Brent 91.63 (-1.41%); S&P 500 7,297.07 (-1.47%); Nasdaq 24,186.78 (-2.37%); Bitcoin 43,788.00 (-2.74%)
- Desk stocks that moved 3% or more (each needs its leads opened and a stock line in the research log): ORCL -9.5%, NVDA -7.9%, AVGO -7.9%, INTC -7.3%, MFPC -4.9%, EFID -4.1%, AMOC -3.8%, MSFT -3.7%, TSLA -3.4%, ORAS -3.0%, NFLX -3.0%.
- Trend and momentum worth a mention (description only, never a reason on its own):
    - ABUK: Turning down: below both its 50-day average (16.0% under) and its 200-day (13.7% under), though the 50-day is still above the 200-day; RSI 28, washed out: below 30.
    - AMZN: No clear trend: 0.6% below its 50-day average and 2.8% above the 200-day; RSI 48, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).
    - MSFT: No clear trend: 12.9% below its 50-day average and 0.6% above the 200-day; RSI 27, washed out: below 30.
    - ORCL: In a downtrend: below its 50-day average, which is below the 200-day; RSI 35, neither stretched nor washed out; momentum turned down today (MACD crossed its signal line).

## Movers that still need a reason (top five each way, 5% or more)
- None: every one has a reason or is under 5%.

Leads for them (open before using; never guess a reason):
```
EGX: Mubasher's list failed (HTTP Error 401: Unauthorized); reading the session from TradingView
EGX: 2026-12-03 (TradingView's closes; Mubasher's list refused), 196 stocks
EGX week and month: EGX stocks trading at least EGP 1m a day on average (201)
US: 2026-12-04, 847 companies
US week and month: US companies worth $10bn or more (846)
EGX30 heatmap: 2026-12-03, 31 members
US heatmap: 2026-12-04, 100 members
Market values: 39 of 39 updated

# EGX 2026-12-03
## GTWL +6.8%  Golden Textiles & Clothes Wool
- no headlines found
## MBEG +5.9%  MB for Engineering & Contracting
- no headlines found
## UBEE +5.4%  United Bank
- Fri 04 Dec | Investify | UBL Financial Results & Fundamentals - United Bank Ltd
  https://www.investify.pk/company/UBL/fundamentals
- Fri 04 Dec | Investify | UBL Company Profile - United Bank Ltd
  https://www.investify.pk/company/UBL/profile
- Fri 04 Dec | Kalkine Media | Today’s Current Company Announcement Reframes the Story Around United Bank Limited (LSE:UBLS)
  https://kalkinemedia.com/uk/stocks/financial/todays-current-company-announcement-reframes-the-story-around-united-bank-limited-lseubls
- Fri 04 Dec | Investify | UBL Share Price Today - United Bank Ltd
  https://www.investify.pk/company/UBL/quote
## CRST +5.0%  Creast mark For Contracting
- no headlines found
## ASCM +4.7%  ASEC Co. for Mining
- no headlines found
## COPR -6.9%  Cooper for Commercial Investment & Real Estate Development
- no headlines found
## ACAMD -6.1%  Arab Co. for Asset Management & Development
- no headlines found
## MOIN -6.0%  Mohandes Insurance
- no headlines found
## MFPC -4.9%  Misr Fertilizers Production Company MOPCO
- no headlines found
## ACTF -4.6%  Act Financial
- no headlines found

# US 2026-12-04
## S +20.0%  SentinelOne
- Sun 06 Dec | Techi | SentinelOne jumps 20%, UiPath falls as five beat forecasts
  https://www.techi.com/uipath-sentinelone-samsara-docusign-veeva-results-beat-forecasts-growth/
- Sat 05 Dec | Yahoo Finance | SentinelOne, Inc. (S) Stock Forecasts
  https://finance.yahoo.com/research/reports/MS_0P0001MRB1_AnalystReport_1796432666000/
- Sat 05 Dec | homeland411.com | SentinelOne (NYSE: S) Stock Surges Nearly 20% as Cybersecurity Firm Lifts Annual Outlook in Q3 Results
  https://homeland411.com/sentinelone-nyse-s-stock-surges-nearly-20-as-cybersecurity-firm-lifts-annual-outlook-in-q3-results/
- Sat 05 Dec | Simply Wall St | Is SentinelOne (S) Getting Too Expensive For Its Cash Flow?
  https://simplywall.st/stocks/us/software/nyse-s/sentinelone/news/is-sentinelone-s-getting-too-expensive-for-its-cash-flow/amp
## DOCU +15.1%  DocuSign
- Sat 05 Dec | scanx.trade | DocuSign stock jumps 36% as Q3 revenue rises 9.6% to $896 million
  https://scanx.trade/stock-market-news/companies/docusign-stock-jumps-36-q3-revenue-rises-9-6-896-million/58051249
- Sat 05 Dec | Benzinga | DocuSign Stock Has Soared This Year: Why It Is Rising Despite SaaSpocalypse Fears
  https://www.benzinga.com/markets/equities/26/12/63900978/docusign-stock-has-soared-this-year-why-it-is-rising-despite-saaspocalypse-fears
- Fri 04 Dec | Yahoo Finance | DocuSign stock soars 15% to highest level in 18 months. Why one analyst thinks it's a buy.
  https://finance.yahoo.com/markets/stocks/article/docusign-stock-soars-15-to-highest-level-in-18-months-why-one-analyst-thinks-its-a-buy-215523800.html
- Fri 04 Dec | Yahoo Finance | DocuSign Jumped 14% After Earnings. Here’s How Much That Move Was Worth to WCLD
  https://finance.yahoo.com/markets/stocks/articles/docusign-jumped-14-earnings-much-201745734.html
## FTNT +8.3%  Fortinet
- Sat 05 Dec | The Economic Times | Fortinet (FTNT) - Wall Street's big money-makers: These 11 S&P 500 stocks deliver up to 759% returns in 2026
  https://m.economictimes.com/markets/us-stocks/wall-street-guide/wall-streets-big-money-makers-these-11-sampp-500-stocks-deliver-up-to-759-returns-in-2026/fortinet-ftntnbsp/slideshow/136476237.cms
- Sat 05 Dec | Trefis | Fortinet Stock: 9 Straight Green Days, Up 43%
  https://www.trefis.com/stock/ftnt/articles/631635/fortinet-stock-9-straight-green-days-up-43/2026-12-05
- Sat 05 Dec | MarketBeat | Fortinet (NASDAQ:FTNT) Stock Rating Cut to "Hold" at Wall Street Zen
  https://www.marketbeat.com/instant-alerts/analyst-fortinet-nasdaq-ftnt-stock-rating-cut-to-hold-at-wall-street-zen-2026-12-05/
- Fri 04 Dec | Yahoo! Finance Canada | Fortinet, Inc. (FTNT.VI) Stock Price, News, Quote & History
  https://ca.finance.yahoo.com/quote/FTNT.VI/
## AKAM +7.3%  Akamai Technologies
- Sat 05 Dec | Yahoo Finance | Akamai Stock Is Up 20% This Week. HSBC Says It Can Go 50% Higher
  https://finance.yahoo.com/markets/stocks/articles/akamai-stock-20-week-hsbc-145259718.html
- Sat 05 Dec | Simply Wall St | Missed Out On Akamai Technologies' Run? Here's The Bet Holders Made
  https://simplywall.st/stocks/us/software/nasdaq-akam/akamai-technologies/news/missed-out-on-akamai-technologies-run-heres-the-bet-holders/amp
- Sat 05 Dec | Kalkine Media | Capital World Investors Reveals 10.5% Ownership Stake in Akamai Technologies
  https://kalkinemedia.com/us/news/announcements/capital-world-investors-reveals-105-ownership-stake-in-akamai-technologies
- Sat 05 Dec | Quantisnow | AKAM: Capital World Investors reports 10.5% stake in Akamai
  https://www.quantisnow.com/insight/amendment-sec-form-schedule-13ga-filed-by-akamai-technologies-inc-6817893
## ULTA +5.9%  Ulta Beauty
- Sat 05 Dec | Kalkine Media | Ulta Beauty (NASDAQ:ULTA) Gains From Strong Customer Demand
  https://kalkinemedia.com/us/stocks/retail/ulta-beauty-nasdaqulta-gains-from-strong-customer-demand
- Sat 05 Dec | Investor's Business Daily | CrowdStrike, Ulta Beauty Lead Five Stocks Near Buy Points Amid Whipsaw AI Action
  https://www.investors.com/news/crowdstrike-ulta-beauty-stock-buy-points/
- Sat 05 Dec | Seeking Alpha | Ulta Beauty: Great 2027 Buy As Comps Soar, And Valuation Remains Modest
  https://seekingalpha.com/article/4975043-ulta-beauty-great-2027-buy-as-comps-soar-and-valuation-remains-modest
- Sat 05 Dec | The Globe and Mail | Here's Why Ulta Beauty Stock Popped on Friday
  https://www.theglobeandmail.com/investing/markets/stocks/NFLX/pressreleases/9151261/heres-why-ulta-beauty-stock-popped-on-friday/
## CBRS -17.7%  Cerebras Systems
- Sun 06 Dec | TIKR.com | Cathie Wood and 19 Other Big Funds Bought Cerebras Last Quarter. George Soros and 9 Others Sold. Who’s Right?
  https://www.tikr.com/blog/cathie-wood-and-19-other-big-funds-bought-cerebras-last-quarter-george-soros-and-9-others-sold-whos-right
- Sat 05 Dec | Nasdaq | Why Cerebras Systems Stock Surged This Week
  https://www.nasdaq.com/articles/why-cerebras-systems-stock-surged-week
- Sat 05 Dec | Simply Wall St | Cerebras Systems (CBRS) Could Be 75% Undervalued As OpenAI Revenue Miss Raises Questions
  https://simplywall.st/stocks/us/semiconductors/nasdaq-cbrs/cerebras-systems/news/cerebras-systems-cbrs-could-be-75-undervalued-as-openai-reve/amp
- Sat 05 Dec | Traders Union | Leverage Shares triggers intraday rebalance for 3x Cerebras ETP after CBRS drop
  https://tradersunion.com/news/institutions/show/4565978-leverage-shares-3x-cerebras-intraday-rebalance/
## CRWV -12.2%  CoreWeave
- Sat 05 Dec | Seeking Alpha | CoreWeave: Why I Can No Longer Stay Bearish
  https://seekingalpha.com/article/4975135-coreweave-why-i-can-no-longer-stay-bearish
- Sat 05 Dec | Stocktwits | CoreWeave’s Bonds Signal Cooling Investor Angst On Elevated Debt Load
  https://stocktwits.com/news-articles/markets/equity/core-weave-s-bonds-signal-cooling-investor-angst-on-elevated-debt-load/cNGC3QVR9Oc
- Sat 05 Dec | Yahoo Finance | CoreWeave’s $132.5 Billion Backlog Comes With a Cost Already Showing Up in Earnings
  https://finance.yahoo.com/technology/ai/articles/coreweave-132-5-billion-backlog-130026215.html
- Sat 05 Dec | Yahoo Finance | CoreWeave (CRWV) Lands Meta Backed Loan As Investors Ask If The Stock Is Already Priced In
  https://finance.yahoo.com/markets/stocks/articles/coreweave-crwv-lands-meta-backed-102055197.html
## NBIS -11.5%  Nebius Group
- Sat 05 Dec | Yahoo Finance UK | Nebius Group N.V. (NBIS.TO) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/NBIS.TO/
- Sat 05 Dec | Seeking Alpha | Nebius: Too Cheap For What's Coming In 2027
  https://seekingalpha.com/article/4975066-nebius-too-cheap-for-whats-coming-in-2027
- Sat 05 Dec | MarketBeat | Nebius Group Outlines Funding Plan for $45 Billion AI Build-Out Amid Capacity Delays
  https://www.marketbeat.com/instant-alerts/event-nebius-group-outlines-funding-plan-for-45-billion-ai-build-out-amid-capacity-delays-2026-12-04/
- Sat 05 Dec | Yahoo Finance | Nebius Group Outlines Funding Plan for $45 Billion AI Build-Out Amid Capacity Delays
  https://finance.yahoo.com/technology/ai/articles/nebius-group-outlines-funding-plan-031209823.html
## CLS -10.9%  Celestica
- Sun 06 Dec | TIKR.com | George Soros and 16 Other Big Funds Bought Celestica Last Quarter, While 6 Sold. Who’s Right?
  https://www.tikr.com/blog/george-soros-and-16-other-big-funds-bought-celestica-last-quarter-while-6-sold-whos-right?ref=yahoofinance&tlnk=yf-261206-mcgqg5m4
- Sat 05 Dec | MarketBeat | Celestica (NYSE:CLS) Stock Gets Downgrade from Wall Street Zen
  https://www.marketbeat.com/instant-alerts/analyst-celestica-nyse-cls-stock-gets-downgrade-from-wall-street-zen-2026-12-05/
- Fri 04 Dec | GuruFocus | Celestica Inc (CLS) Stock Down 10.9% -- Now Undervalued? GF Score: 97/100
  https://www.gurufocus.com/news/9240833/celestica-inc-cls-stock-down-109-now-undervalued-gf-score-97100
- Fri 04 Dec | MarketBeat | Celestica (NYSE:CLS) Shares Down 10.9% - Should You Sell?
  https://www.marketbeat.com/instant-alerts/price-celestica-nyse-cls-shares-down-109-should-you-sell-2026-12-04/
## IONQ -10.5%  IonQ
- Sat 05 Dec | Yahoo Finance | Where Will IonQ Stock Be in 1 Year?
  https://finance.yahoo.com/markets/stocks/articles/where-ionq-stock-1-160302425.html
- Sat 05 Dec | AD HOC NEWS | IonQ Wins UK Backing for OCTET Testbed While Traders Digest a Wild Week and a Wider Loss
  https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/ionq-wins-uk-backing-for-octet-testbed-while-traders-digest-a-wild-week-and-a-wider-loss/70649806
- Sat 05 Dec | Quantisnow | IonQ Selected for UK’s ProQure National Quantum Computing Program...
  https://www.quantisnow.com/insight/ionq-selected-for-uks-proqure-national-quantum-computing-program-becomes-6817995
- Sat 05 Dec | Stock Titan | Across three U.S. quantum programs and the UK's ProQure, IonQ is the only company selected for all four.
  https://www.stocktitan.net/news/IONQ/ion-q-selected-for-uk-s-pro-qure-national-quantum-computing-program-uhshaxpjls83.html
```

## Results to record (results_due.py)
- No new results waiting: every desk stock that reported in the period is recorded.
- lastResults written but set_results.py not run, so the P/E is still on the old quarter: TMGH, PHDC, SWDY, FWRY, HRHO, JUFO, ALCN, MFPC, EAST, EFIH, AMOC, SKPC, EFID.
- Already recorded: COMI, ABUK, ETEL, ORAS, EMFD, BQDC, EGAL.

## Coming up (seven days)
- 2026-12-07 GOOGL dividend
- 2026-12-09 AVGO results (expected)  <- write its preview
- 2026-12-10 COST results (expected)
- 2026-12-11 WMT dividend

## Views
    Views: nothing to change.

## Fair value
- Changed since the last run: nothing by 10 points or more.
- Figures to check before trusting (a P/E under 3 or upside above 80%): AMOC (P/E 4.4, +105%).
- In the ten cheapest or dearest with no note: ORWE, MCQE, EMFD, QNBE, MTIE, MHOT, ZMID, AMIA, BINV, ARAB.

## Due today
- Light run (no session since Saturday's desk): carry both sections over, update only news, the week ahead and views due; no movers' reasons; side sessions only if there is work for them.
- Sunday: write the desk's note for two more stocks (13 still without one; next: NVDA, AMZN), and read the whole fair-value table for figures that cannot be right.
- First Sunday of the month: review desk/sectors.json.

## News leads by stock (stock_news.py; all leads for stocks that moved 2% or more, three for the rest)
News leads for the last 3 days, 2026-12-06. Open each story before using it.
## COMI  (8 leads)
- Sat 05 Dec | اتحاد بنوك مصر | البنك التجاري الدولي يطرح شهادة ادخار ثلاثية بعائد 40% يُصرف مقدمًا
  https://febanks.com/1358414/
  (page: only 59 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 05 Dec | شبكة تواصل الإخبارية | البنك التجاري الدولي CIB يطرح شهادة ادخار بعائد مقدم 40%
  https://twaslnews1.twaslnews.com/8902167/
  (page: did not load (403))
- Sat 05 Dec | بنكي | البنك التجاري الدولي مصر CIB
  https://www.bankygate.com/Keyword/93058
  (page: only 11 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## TMGH  (8 leads)
- Sun 06 Dec | جريدة المال | طلعت مصطفى تستهدف استقبال 3 ملايين سائح سنويا بفنادقها.. وتتوسع في البيع الرقمي عبر منصتها الإلكترونية
  https://almalnews.com/2151828/طلعت-مصطفى-تستهدف-استقبال-3-ملايين-سائح/
  > تستهدف مجموعة طلعت مصطفى القابضة TMG مضاعفة عدد السائحين الذين تستقبلهم فنادقها سنويًا إلى 3 ملايين خلال السنوات الثلاث المقبلة، مقابل نحو 1.5 مليون حاليًا، بحسب عمر هشام طلعت مصطفى، الرئيس التنفيذي لتطوير الأعمال بالمجموعة، وعضو غرفة التطوير العقاري باتحاد الصناعات، ورئيس الاتحاد المصري للجولف. طلعت مصطفى تستهدف استقبال 3 ملايين سائح سنويا بفنادقها..
- Sat 05 Dec | EnterpriseAM | طلعت مصطفى تعول على أبراج التحرير في زيادة إيراداتها الفندقية إلى 750 مليون دولار بحلول 2031
  https://enterpriseam.com/egypt-ar/2026/12/06/طلعت-مصطفى-تعول-على-أبراج-التحرير-في-زي/
  > تستهدف مجموعة طلعت مصطفى القابضة مضاعفة إيراداتها الفندقية 20 مرة مقارنة بما سجلته بالفعل قبل عقد زمني، وفقا لحساباتنا.
- Sat 05 Dec | جريدة البشاير | تامر حسني يشعل أجواء مدينتي في حفل غنائي ضخم بتنظيم وليد منصور ومجموعة طلعت مصطفى
  https://elbashayer.com/تامر-حسني-يشعل-أجواء-مدينتي-في-حفل-غنائ/
  > شهدت مدينة مدينتي، مساء الجمعة 4 ديسمبر، واحدة من أبرز السهرات الغنائية، حيث أحيا النجم تامر حسني حفلًا غنائيًا ضخمًا وسط حضور جماهيري كبير، في أجواء احتفالية مميزة تفاعل خلالها الجمهور مع نجم الجيل.
- Fri 04 Dec | برس بي | من ربح ومن خسر في أنشط الأسهم؟ طلعت مصطفى يكسب 17مليار وكرستمارك تفقد 25%
  https://arabic.pressbee.net/show11162503.html?title=من-ربح-ومن-خسر-في-أنشط-الأسهم-طلعت-مصطفى-يكسب-17مليار-وكرستمارك-ت
  (page: did not load (TimeoutError))
- Fri 04 Dec | PropNewsTime | TMG's ICON partners with Egypt's sovereign fund to develop three luxury hotels on Nile Corniche
  https://propnewstime.com/latestnewsstories/NDIwMzE=/tmg-s-icon-partners-with-egypt-s-sovereign-fund-to-develop-three-luxury-hotels-on-nile-corniche
- Fri 04 Dec | the afro times | Talaat Moustafa Group Commits Over $1 Billion for Three-Hotel Nilefront Project in Cairo
  https://www.theafrotimes.com/news/local_news/8abf27f1-0d4f-4612-be21-e34b1e59b8d5
- Fri 04 Dec | CNN الاقتصادية | «طلعت مصطفى» تضخ مليار دولار لتطوير أرض الحزب الوطني بميدان التحرير
  https://cnnbusinessarabic.com/finance-markets/1153806/طلعت-مصطفى-تضخ-مليار-دولار-لتطوير-أرض-الحزب-الوطني-المنحل-بميدان-التحرير
- Fri 04 Dec | شبكة تواصل الإخبارية | 800 مليار جنيه قيمة أصول «طلعت مصطفى» ومستهدف زيادتها 4 أضعاف
  https://twaslnews1.twaslnews.com/8801209/
## ETEL  (8 leads)
- Sun 06 Dec | www.youlyou.com | المصرية للاتصالات تنفذ أول إنزال لكابل بحري في شرم الشيخ بطول 200 كيلومتر
  https://www.youlyou.com/110662
  > 1- المصرية للاتصالات تنفذ أول عملية إنزال لكابل بحري في شرم الشيخ. 2- كابل «شرم الشيخ – رأس غارب» يمتد بطول 200 كيلومتر ومملوك بالكامل للشركة. 3- الكابل يوفر مسارا بحريا جديدا لتعزيز الربط بين آسيا وأفريقيا وأوروبا. 4- شبكة المصرية للاتصالات تضم 15 كابلا بحريا عاملا وأكثر من 12 مسارا أرضيا.
- Sun 06 Dec | الوطن | «المصرية للاتصالات» قناة سويس رقمية.. تمر خلالها 90%من بيانات الشرق والغرب
  https://www.elwatannews.com/news/details/8410906
  > «المصرية للاتصالات» قناة سويس رقمية.. تمر خلالها 90% من بيانات الشرق والغرب أكد المهندس تامر المهدي، الرئيس التنفيذي للشركة المصرية للاتصالات، أن تنفيذ إنزال أول كابل بحري جديد في شرم الشيخ يمثل خطوة في إطار استراتيجية وضعتها الشركة المصرية للاتصالات تحت رعاية وزارة الاتصالات لترجمة الموقع الجغرافي لمصر إلى عائد وفائدة متميزة للدولة.
- Sun 06 Dec | Mubasher | مباشر | بطول 200 كم.. المصرية للاتصالات تعلن إنزال أول كابل بحري في شرم الشيخ
  https://www.mubasher.info/news/21591224/بطول-200-كم-المصرية-للاتصالات-تعلن-إنزال-أول-كابل-بحري-في-شرم-الشيخ
  (page: did not load (403))
## PHDC  (1 leads)
- Fri 04 Dec | آراب فاينانس | شراكة بين الباتروس وبالم هيلز لإنشاء مشروع سياحي في مصر
  https://www.arabfinance.com/ar/news/14852
  (page: only 13 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## SWDY  (8 leads)
- Sat 05 Dec | Zawya | Reportage Egypt signs three strategic partnerships with Vodafone Egypt, Elsewedy Electric, and ARNCON
  https://www.zawya.com/en/press-release/companies-news/reportage-egypt-signs-three-strategic-partnerships-with-vodafone-egypt-elsewedy-electric-and-arncon-2825231
  > Reportage Egypt has signed three strategic partnership agreements with Vodafone Egypt, Iskraemeco, a subsidiary of Elsewedy Electric, and project management company ARNCON to provide technology services, infrastructure solutions, and community management and operations at its Montenapoleone project in Mostakbal City, east Cairo.
- Sat 05 Dec | العالم اليوم | أكاديمية السويدي للتعليم الفني والتدريب المهنى (STA) تحتفل بتخريج 730 خريجًا و تطلق استراتيجيتها الجديدة لخمس سنوات القادمة
  https://alalamelyoum.co/299341/
  (page: did not load (403))
- Sat 05 Dec | موقع في الجامعة | صادق السويدي: التعليم الفني من أسرع الاستثمارات عائدًا ويسهم في تطوير الصناعة
  https://filgamaa.com/صادق-السويدي-التعليم-الفني-من-أسرع-الا/
  > أكد صادق السويدي، رئيس مجلس إدارة مجموعة شركات السويدي إليكتريك، أن الاستثمار في التعليم الفني من أكثر الاستثمارات تأثيرًا في تطوير الصناعة وتعزيز قدرتها على المنافسة، مشددًا على أن بناء كوادر فنية مؤهلة ينعكس مباشرة على كفاءة الإنتاج وقدرة الشركات على النمو.
- Sat 05 Dec | المصري اليوم | وزير التعليم يشهد تخرج 730 طالبًا من أكاديمية السويدي ويطلق استراتيجيتها الخمسية للتوسع حتى 2030
  https://www.almasryalyoum.com/news/details/4429389
  > وزير التعليم يشهد تخرج 730 طالبًا من أكاديمية السويدي ويطلق استراتيجيتها الخمسية للتوسع حتى 2030
- Sat 05 Dec | بالبلدي | وزير التربية والتعليم يشهد تخريج 730 طالبًا من أكاديمية السويدي ويكشف خطة التوسع حتى 2030
  https://belbalady.net/7724113
- Sat 05 Dec | جريدة المال | بعد 15 عامًا على تأسيسها.. «السويدي للتعليم الفني» تستهدف الوصول إلى 50 ألف مستفيد وتوظيف 80% من خريجيها
  https://almalnews.com/2151702/بعد-15-عامًا-على-تأسيسها-«السويدي-للتعليم/
- Sat 05 Dec | Masrawy | وزير التعليم يشهد تخرج 730 طالبًا من أكاديمية السويدي للتعليم الفني
  https://www.masrawy.com/news/education-schooleducation/details/2026/12/5/3089384/وزير-التعليم-يشهد-تخرج-730-طالب-ا-من-أكاديمية-السويدي-للتعليم-الفني
- Sat 05 Dec | الرئيس نيوز | بحضور وزير التعليم.. أكاديمية السويدي تطلق استراتيجيتها الخمسية وتستهدف الوصول إلى 50 ألف مستفيد بحلول 2030
  https://www.alraeesnews.com/350400
## ORAS  (1 leads)
- Thu 03 Dec | Securities.io | OCI Sets Net Orascom Construction Distribution at 0.3953 Shares
  https://www.securities.io/oci-sets-net-orascom-construction-distribution-at-0-3953-shares/
  > Key PointsOCI shareholders receive 0.3953 Orascom Construction shares per share after Dutch… - OCI shareholders receive 0.3953 Orascom Construction shares per share after Dutch dividend withholding tax.
## FWRY  (1 leads)
- Fri 04 Dec | بوابة الوفد الإلكترونية | فوري تحذر عملاءها من إعلانات وهمية تستهدف بياناتهم
  https://www.alwafd.news/6016631
  (page: did not load (403))
## ABUK  (5 leads)
- Sat 05 Dec | مقالات نيوز - | أبوقير للأسمدة تفقد 5.7 مليار جنيه من قيمتها السوقية بعد أنباء الدمج مع موبكو – مقالات نيوز
  https://ar.mqalat.nl/37238/
  > حققت شركة أبوقير للأسمدة خسائر سوقية بلغت نحو 5.7 مليار جنيه خلال تعاملات الأسبوع الماضي بالبورصة المصرية، لتتراجع قيمتها السوقية إلى 87.1 مليار جنيه، بالتزامن مع انخفاض سعر سهم الشركة عقب الإعلان عن دراسة دمجها مع شركة مصر لإنتاج الأسمدة «موبكو» في كيان استثماري جديد.
- Sat 05 Dec | بوابة الشروق | أبوقير للأسمدة تخسر 5.6 مليار جنيه من قيمتها السوقية بعد إعلان الحكومة دراسة دمجها مع موبكو
  https://www.shorouknews.com/mobile/news/view.aspx?cdate=05122026&id=a3b6ae7c-9be6-4bf8-a068-29eef1c2ea06
  > خسرت شركة أبوقير للأسمدة خلال تعاملات الأسبوع الماضى بالبورصة نحو 5.7 مليار جنيه من قيمتها السوقية لتصل إلى 87.1 مليار جنيه بالتزامن مع هبوط أسعار أسهمها عقب إعلان الحكومة دراسة دمجها في شركة مصر لإنتاج الأسمدة موبكو.
- Fri 04 Dec | Pioneers Misr | إيقاف التداول على سهمي «أبوقير للأسمدة» و«موبكو» لحين الرد على البورصة بشأن أنباء الاندماج
  https://pioneersmisr.com/124884/
  > قررت إدارة البورصة المصرية، اليوم الأربعاء الموافق 2 ديسمبر 2026، إيقاف التعامل على أسهم شركتي «أبوقير للأسمدة والصناعات الكيماوية» و«مصر لإنتاج الأسمدة – موبكو»، وذلك لحين قيام الشركتين بالرد على استفسارات البورصة بشأن ما تم تداوله حول دراسة تنفيذ صفقة استحواذ بينهما.
- Thu 03 Dec | اخبارك نت | «أبوقير للأسمدة» و«موبكو» تكشفان تفاصيل دراسة إنشاء كيان استثماري أكبر بقطاع الأسمدة | أموال الغد
  https://akhbarak.net/news/details/49584332/4/أبوقير-للأسمدة-و-موبكو-تكشفان-تفاصيل-دراسة-إنشاء-كيان-استثماري-أكبر-بقطاع-الأسمدة-أموال-الغد
  > كشفت شركتا أبو قير للأسمدة والصناعات الكيماوية ومصر لإنتاج الأسمدة «موبكو»، عن تلقيهما خطابين رسميين وحدة الشركات المملوكة للدولة برئاسة هاشم السيد، مساعد رئيس مجلس الوزراء والرئيس التنفيذي للوحدة، بشأن دراسة إنشاء كيان استثماري أكبر في قطاع الأسمدة.
- Thu 03 Dec | شبكة تواصل الإخبارية | تحرك حكومي جديد.. هل تندمج «موبكو» و«أبوقير للأسمدة»؟
  https://twaslnews1.twaslnews.com/8751869/
## HRHO  (8 leads)
- Sat 05 Dec | شبكة تواصل الإخبارية | «إي إف جي هيرميس» تنفذ 4 طروحات بمليار دولار خلال 2026
  https://twaslnews1.twaslnews.com/8926762/
  (page: did not load (403))
- Sat 05 Dec | فيتو | «إي إف جي هيرميس الدولية » تتصدر تعاملات شركات السمسرة الأسبوعية بالبورصة
  https://www.vetogate.com/5784960
  > «إي إف جي هيرميس الدولية » تتصدر تعاملات شركات السمسرة الأسبوعية بالبورصة كشف التقرير الأسبوعي للبورصة المصرية عن أعلى 20 شركة وساطة مالية من حيث قيمة التداول (شاملة السوق الرئيسي، وخارج المقصورة، وسوق الشركات الصغيرة والمتوسطة)، حيث استحوذت الشركات الخمس الكبرى على نصيب الأسد من إجمالي التداولات بنسب تجاوزت 68%.
- Sat 05 Dec | خاص عن مصر | مصر تستهدف 6 طروحات جديدة في البورصة خلال 2027 بقيادة "إي إف جي هيرميس"
  https://aboutmsr.com/مصر-تستهدف-6-طروحات-جديدة-في-البورصة-خلا/
  > تترقب سوق المال المصرية موجة جديدة من الطروحات خلال عام 2027، مع توقعات «إي إف جي هيرميس» بتنفيذ ما بين 5 و6 اكتتابات جديدة في البورصة، مقارنة بـ4 طروحات شهدها السوق خلال 2026، بقيمة إجمالية بلغت نحو مليار دولار، في مؤشر على استمرار اهتمام الشركات والمستثمرين بسوق رأس المال المصرية رغم التحديات الجيوسياسية التي أثرت ...
## JUFO  (1 leads)
- Fri 04 Dec | Dairy Business Middle East & Africa | Juhayna introduces lactose-free greek yogurt
  https://dairybusinessmea.com/2026/12/04/juhayna-introduces-lactose-free-greek-yogurt/
  > The introduction comes as demand for functional and specialized dairy products continues to rise across Egypt and the Middle East region. EGYPT – Juhayna Food Industries has expanded its health-focused dairy portfolio with the launch of Juhayna greek yogurt lactose free, offering consumers a nutritious and easy-to-digest yogurt option without compromising on taste or texture. [Figures on the page: standalone; consolidated; first half; one quarter. Check which one each figure is.]
## MFPC  (8 leads)
- Sat 05 Dec | بوابة الوفد الإلكترونية | القيمة العادلة ونسب تبادل الأسهم تحدد نجاح صفقة «موبكو- أبوقير»
  https://www.alwafd.news/6017441
  (page: did not load (403))
- Sat 05 Dec | مقالات نيوز - | أبوقير للأسمدة تفقد 5.7 مليار جنيه من قيمتها السوقية بعد أنباء الدمج مع موبكو – مقالات نيوز
  https://ar.mqalat.nl/37238/
  > حققت شركة أبوقير للأسمدة خسائر سوقية بلغت نحو 5.7 مليار جنيه خلال تعاملات الأسبوع الماضي بالبورصة المصرية، لتتراجع قيمتها السوقية إلى 87.1 مليار جنيه، بالتزامن مع انخفاض سعر سهم الشركة عقب الإعلان عن دراسة دمجها مع شركة مصر لإنتاج الأسمدة «موبكو» في كيان استثماري جديد.
- Sat 05 Dec | بوابة الشروق | أبوقير للأسمدة تخسر 5.6 مليار جنيه من قيمتها السوقية بعد إعلان الحكومة دراسة دمجها مع موبكو
  https://www.shorouknews.com/mobile/news/view.aspx?cdate=05122026&id=a3b6ae7c-9be6-4bf8-a068-29eef1c2ea06
  > خسرت شركة أبوقير للأسمدة خلال تعاملات الأسبوع الماضى بالبورصة نحو 5.7 مليار جنيه من قيمتها السوقية لتصل إلى 87.1 مليار جنيه بالتزامن مع هبوط أسعار أسهمها عقب إعلان الحكومة دراسة دمجها في شركة مصر لإنتاج الأسمدة موبكو.
- Fri 04 Dec | جريدة باور نيوز الاخبارية | الحكومة تستعد لطرح شركة جديدة بالبورصة في يناير.. وتدرس استحواذاً بين «أبو قير للأسمدة» و«موبكو»
  https://powernews.cc/?p=295821
  > كشف الدكتور هاشم السيد، مساعد رئيس الوزراء والرئيس التنفيذي لوحدة إدارة شركات الدولة، عن اعتزام الحكومة طرح شركة جديدة في البورصة المصرية خلال شهر يناير المقبل، ضمن برنامج الطروحات الحكومية، مرجحاً أن تنتمي إلى قطاع الصناعات المعدنية أو الصناعات الكيماوية.
- Fri 04 Dec | آراب فاينانس | موبكو تعلن أخر حق لمشتري السهم في التوزيع النقدي
  https://www.arabfinance.com/ar/news/3309
- Fri 04 Dec | بوابة أخبار اليوم الإلكترونية | «موبكو - أبوقير».. مصر تحوّل فائض الأسمدة إلى قوة تصديرية
  https://akhbarelyom.com/news/newdetails/4917986/1/-موبكو--أبوقير--مصر-تحوّل-فائض-الأسمدة-إ
- Fri 04 Dec | Pioneers Misr | إيقاف التداول على سهمي «أبوقير للأسمدة» و«موبكو» لحين الرد على البورصة بشأن أنباء الاندماج
  https://pioneersmisr.com/124884/
- Thu 03 Dec | عالم المال | الحكومة تعلق على دمج شركتي أبو قير للأسمدة وموبكو
  https://alamalmal.net/tagnews/262898/الحكومة-تعلق-على-دمج-شركتي-أبو-قير/1
## EFIH  (3 leads)
- Sat 05 Dec | بوابة التكنولوجيا المالية | ليبيا تقترح إنشاء شركة وطنية للتكنولوجيا المالية على غرار «إي فاينانس» المصرية
  https://www.fintechgate.net/259266
  > مصر تعرض نقل تجربتها في رقمنة المالية العامة إلى ليبيا ليبيا تدرس إنشاء شركة وطنية للتكنولوجيا المالية على غرار «إي فاينانس» المصرية أشار الوزير، إلى وجود توافق مصري ليبي على تعزيز التعاون الجمركي وتيسير حركة التجارة وتبادل المعلومات، مثمنًا المقترح الليبي بإنشاء شركة وطنية للتكنولوجيا المالية على غرار التجربة المصرية الناجحة لشركة «إي فاينانس».
- Sat 05 Dec | مصر الآن | وزير المالية: نقل تجربة مصر في رقمنة المالية العامة إلى ليبيا.. و«إي فاينانس» نموذج مقترح للتعاون
  https://misrelaan.com/article/145557/وزير-المالية-نقل-تجربة-مصر-في-رقمنة-الما
  > وزير المالية: نقل تجربة مصر في رقمنة المالية العامة إلى ليبيا.. و«إي فاينانس» نموذج مقترح للتعاون
- Sat 05 Dec | الأسبوع | مصر تعرض خبراتها في «إي فاينانس» على ليبيا لتعزيز التحول الرقمي والخدمات المالية
  https://www.elaosboa.com/3043723/
  > مصر تعرض خبراتها في «إي فاينانس» على ليبيا لتعزيز التحول الرقمي والخدمات المالية أكد أحمد كجوك، وزير المالية، استعداد مصر لنقل تجربتها في رقمنة وحوكمة إدارة المالية العامة وتطوير أداء السياسة المالية إلى ليبيا، في إطار تعزيز التعاون المشترك وتبادل الخبرات بين البلدين في المجالات المالية والاقتصادية.
## EMFD  (1 leads)
- Fri 04 Dec | آراب فاينانس | لجنة القيد توافق على زيادة رأس مال إعمار مصر
  https://www.arabfinance.com/ar/news/22895
  (page: only 12 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## BQDC  (8 leads)
- Sat 05 Dec | بوابة الأهرام | «بنك القاهرة» و«ماستركارد» يعززان تعاونهما لدعم الابتكار فى مجال المدفوعات الرقمية
  https://gate.ahram.org.eg/Daily/News/205793/117/1037830/الأحد-الأقتصادي/«بنك-القاهرة»-و«ماستركارد»-يعززان-تعاونهما-لدعم-ال.aspx
  (page: did not load (403))
- Sat 05 Dec | المصري اليوم | بنك القاهرة يدعم المدفوعات الإلكترونية وتطوير خدمات التجزئة المصرفية
  https://www.almasryalyoum.com/news/details/4429841
  > بنك القاهرة يدعم المدفوعات الإلكترونية وتطوير خدمات التجزئة المصرفية
- Sat 05 Dec | الجريدة العقارية | بنك القاهرة يطرح كاش باك 5% دون حد أقصى على المشتريات الدولية حتى يناير 2027
  https://www.aleqaria.com.eg/post/details/360828/بنك-القاهرة-يطرح-كاش-باك-5-دون-حد-أقصى-على-المشتريات-الدولية-حتى-يناير-2027
  > أطلق بنك القاهرة عرضًا ترويجيًا جديدًا يستهدف حاملي بطاقاته الائتمانية، يتيح لهم الحصول على استرداد نقدي بنسبة 5% على المشتريات الدولية دون وضع حد أقصى لقيمة الكاش باك، وذلك عند استخدام البطاقات في عمليات الشراء خارج مصر.
## EGAL  (2 leads)
- Thu 03 Dec | https://ekhbary24.com/ | إنجازات شركة مصر للألومنيوم وخطط التوسع
  https://ekhbary24.com/article/82516
  > نظم الاتحاد العام لنقابات عمال مصر مؤتمرًا عماليًا بمجمع مصر للألومنيوم في نجع حمادي، تحت عنوان "دعم الدولة المصرية"، بمشاركة 500 قيادة عمالية ونقابية، بهدف تعزيز التواصل المباشر مع العاملين وترسيخ الوعي بقضايا الوطن والإنتاج. أهداف المؤتمر ومحاور النقاش إنجازات شركة مصر للألومنيوم وخطط التوسع
- Thu 03 Dec | بوابة أخبار اليوم الإلكترونية | أمينات الحياة ومصر للألومنيوم
  https://m.akhbarelyom.com/Tags/NewsTagList/1979676/1/أمينات-الحياة-ومصر-للألومنيوم
  (page: only 4 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AMOC  (1 leads)
- Fri 04 Dec | شاشة نيوز | أوروبا تستعد لسيناريو مناخي كارثي مع مخاوف من انهيار تيار «أموك»
  https://shasha.ps/home/أوروبا-تستعد-لسيناريو
  > أوروبا تستعد لسيناريو مناخي كارثي مع مخاوف من انهيار تيار «أموك» أجرى مسؤولون وخبراء أوروبيون تدريبات ومحاكاة استراتيجية لدراسة تداعيات احتمال ضعف أو انهيار تيار «أموك» المحيطي، أحد أهم الأنظمة المناخية التي تنقل المياه الدافئة إلى أوروبا.
## SKPC  (1 leads)
- Thu 03 Dec | جريدة باور نيوز الاخبارية | سيدبك تعزز حضورها في الأسواق المحلية والعالمية بدخول مجال تطبيقات العبوات الدوائية وفقاً لأعلى المعايير الدولية
  https://powernews.cc/?p=295714
  > باور نيوز : خاص في إطار استراتيجيه شركة سيدي كرير للبتروكيماويات (سيدبك) المستمرة لتطوير منتجاتها من البولي إيثيلين وتوسيع نطاق تطبيقاتها لخدمة مختلف القطاعات الصناعية، وتعزيز قدرتها التنافسية في الأسواق المحلية والعالمية، نجحت الشركة في تأهيل ثلاثة من منتجاتها من البولي إيثيلين عالي الكثافة (HDPE) للاستخدام في تصنيع العبوات الدوائية.
## EFID  (8 leads)
- Sun 06 Dec | جريدة البورصة | "إيديتا" تستحوذ على حصة "ديسلوج جروب" في تابعتها بالمغرب وترفع حصتها لـ99.02%
  https://alborsaanews.com/2026/12/06/2011466
  > أعلنت شركة إيديتا للصناعات الغذائية استحواذها على حصة شركة ديسلوج جروب البالغة 20.35% في شركة “إيديتا” المغرب عن طريق إحدى شركاتها التابعة، لترتفع بذلك حصة المجموعة في الشركة التابعة إلى 99.02%.
- Sun 06 Dec | شبكة تواصل الإخبارية | إيديتا تستحوذ على حصة ديسلوج في شركتها بالمغرب
  https://twaslnews1.twaslnews.com/8942841/
  (page: did not load (403))
- Sun 06 Dec | https://www.youlyou.com/ | إيديتا ترفع حصتها بشركتها التابعة بالمغرب لـ 99.02% بعد الاستحواذ على 20.35% من ديسلوج جروب
  https://www.youlyou.com/110640
  > 1- إيديتا ترفع حصتها في شركتها التابعة بالمغرب إلى 99.02%. 2- الاستحواذ شمل حصة ديسلوج جروب البالغة 20.35%. 3- الشراكة بين إيديتا وديسلوج جروب بدأت عام 2018. 4- مصنع إيديتا بالمغرب يضم حاليا خطي إنتاج. 5- الشركة تستهدف تشغيل خط الإنتاج الثالث خلال الربع الأول من 2027
- Sun 06 Dec | Dailynewsegypt | Edita raises Morocco stake to 99% after buying Dislog’s share
  https://dailynewsegypt.com/2026/12/06/edita-raises-morocco-stake-to-99-after-buying-dislogs-share/
  > Edita Food Industries has acquired Dislog Group’s 20.35% stake in its Moroccan subsidiary, Edita Food Industries Morocco. The deal raises the Egyptian snack maker’s ownership of the unit to 99.02% Edita, which is listed on the Egyptian Exchange (EFID.CA), said on 3 December that it bought the stake through one of its subsidiaries.
- Sat 05 Dec | EnterpriseAM | إيديتا تستحوذ على حصة شريكتها ديسلوج جروب لتمتلك أكثر من 99% من ذراعها المغربية
  https://enterpriseam.com/egypt-ar/2026/12/06/إيديتا-تستحوذ-على-حصة-شريكتها-ديسلوج-ج/
- Sat 05 Dec | جريدة المال | إيديتا ترفع حصتها في شركتها التابعة بالمغرب إلى 99.02% بعد الاستحواذ على 20.35% من «ديسلوج جروب
  https://almalnews.com/2151655/إيديتا-ترفع-حصتها-في-شركتها-التابعة-بالمغرب/
- Sat 05 Dec | المؤشر | صفقة استحواذ جديدة.. «إيديتا للصناعات الغذائية» تسيطر على 99% من «إيديتا المغرب»
  https://www.elmuashir.com/50361/صفقة-استحواذ-جديدة-إيديتا-للصناعات-الغذائية-تسيطر-على-99-من-إيديتا-المغرب
- Fri 04 Dec | فيتو | "إيديتا للتنمية والاستثمار العقاري" تتصدر أسهم الشركات الصغيرة والمتوسطة بالبورصة نهاية الأسبوع
  https://www.vetogate.com/5784494
## AAPL  (8 leads)
- Sat 05 Dec | Yahoo Finance | Billionaire Duan Yongping’s H&H International Has 78% of Its $17.2 Billion Stock Portfolio in 3 Stocks, Led by Apple
  https://finance.yahoo.com/markets/stocks/articles/billionaire-duan-yongping-h-h-200132805.html
  > - Duan Yongping's fund parks 41% of its $17 billion stock portfolio in Apple, so one company drives results, with Berkshire adding indirect Apple exposure. - Berkshire holds a record $380 billion in cash and trades near 12 times earnings after turning into a net buyer of stocks.
- Sat 05 Dec | Barchart.com | Siri, Buy Me an iPhone: What Apple’s Bet on AI Commerce Means for AAPL Stock
  https://www.barchart.com/story/news/9157524/siri-buy-me-an-iphone-what-apples-bet-on-ai-commerce-means-for-aapl-stock
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 05 Dec | The Globe and Mail | Prediction: Apple Stock Will Be Worth This Much by the End of 2027
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA-Q/pressreleases/9154123/prediction-apple-stock-will-be-worth-this-much-by-the-end-of-2027/
  > - Analysts expect Apple's earnings growth to slow down significantly next year. - The company's margins will come under pressure due to higher component costs. - Apple trades at a premium valuation following its strong returns in 2026, which could make 2027 a challenging year for the stock.
## MSFT  (8 leads)
- Sun 06 Dec | Daily Investor | Liberty to sell major South African shopping malls, and Microsoft’s worst week in over 6 years
  https://dailyinvestor.com/investing/168542/liberty-to-sell-major-south-african-shopping-malls-and-microsofts-work-week-in-over-6-years/
  (page: did not load (403))
- Sun 06 Dec | Investing.com India | Form 4 Microsoft Corporation For: 6 December By Investing.com
  https://in.investing.com/news/stock-market-news/form-4-microsoft-corporation-for-6-december-93CH-5742423
  (page: did not load (403))
- Sat 05 Dec | PrimeXBT | Microsoft shares fall 2–4% as OpenAI revenue stall and cloud outage weigh
  https://primexbt.com/news/microsoft-shares-fall-2-4-as-openai-revenue-stall-and-cloud-outage-weigh/
  > Microsoft shares fell 2–4% on December 5, 2026, with much of the blame falling on OpenAI. A Wall Street Journal report said OpenAI's annualized revenue stalled below an internal target, and a November outage adds a separate cloud risk. Microsoft shares have fallen 2–4% on December 5, 2026.
- Sat 05 Dec | FourWeekMBA | Microsoft Paid $5.9B for aQuantive; in MSFT Stock, $92.5B
  https://fourweekmba.com/ai-microsoft-paid-5-9b-for-aquantive-in-msft-stock-92-5b/
  > Microsoft paid $5.9 billion for aQuantive, its filing shows. Had that money bought Microsoft stock at the 10 August 2007 close of $28.71, it would be worth about $92.5 billion at Friday’s close of $450.00, by our arithmetic. Microsoft’s shares now trade at 15.67 times their 10 August 2007 close.
- Sat 05 Dec | Wisevoter | Microsoft Shares Fall as OpenAI Revenue Stalls
  https://wisevoter.com/world/us/2026/12/05/microsoft-shares-fall-openai-revenue-stall
- Sat 05 Dec | Pluang | Microsoft shares fell 8.7% this week after an o...
  https://pluang.com/en/news-feed/saham-microsoft-turun-320-miliar-dolar-dalam-sepekan
- Sat 05 Dec | Yahoo Finance | Microsoft Stock Just Lost $320 Billion in a Week, More Than Nvidia. Here's What Investors Should Do
  https://finance.yahoo.com/markets/stocks/articles/microsoft-stock-just-lost-320-201947570.html
- Sat 05 Dec | gadget.qoo10.co.id | Microsoft Stock Posts Worst Week Since March 2020 After 8.69% Decline
  https://gadget.qoo10.co.id/en/business/microsoft-stock-worst-week-since-march-2020/
## NVDA  (8 leads)
- Sun 06 Dec | The Globe and Mail | Nvidia Is Now the Cheapest of the "Magnificent Seven" Stocks. Is This a Once-in-a-Generation Buying Opportunity?
  https://www.theglobeandmail.com/investing/markets/stocks/AAPL/pressreleases/9159926/nvidia-is-now-the-cheapest-of-the-magnificent-seven-stocks-is-this-a-once-in-a-generation-buying-opportunity/
  > - Nvidia trades at the lowest forward earnings multiple among the "Magnificent Seven." - Its valuation could remain attractive even if earnings fall substantially short of expectations. If you had told me last year that Nvidia(NASDAQ:NVDA) would be the cheapest of the "Magnificent Seven" stocks in December, I'd have been surprised. Missed Nvidia in 2009?
- Sun 06 Dec | Briefs Finance | Nvidia Plunge Sparks AI Stock Selloff
  https://www.briefs.co/news/ai-selloff-rattles-tech-stocks-as-nvidia-tumbles-8-and-opena/
  > - By 12:04 p.m. in New York the Nasdaq 100 had dropped 1.9%, the S&P 500 was down 0.99%, and the Philadelphia Semiconductor Index fell 4.9%. - Nvidia slid 8% after CEO Jensen Huang's Washington testimony; the shares have fallen about 42% from their early-October high and the company is reportedly delaying its 10-Q.
- Sun 06 Dec | Investor's Business Daily | Futures: Bitcoin, Nvidia, Fed Hike, 23-Hour Trading In Focus
  https://www.investors.com/market-trend/stock-market-today/dow-jones-futures-sp-500-breaks-openai-nvidia-fed-rate-hike-23-hour-trading/
  > Dow Jones futures will open Sunday evening, along with S&P 500 futures and Nasdaq futures. Bitcoin continues to struggle while an Nvidia delay may weigh on stocks into the new week. The start of 23-hour trading begins Sunday night. Copyright ©2026 Investor's Business Daily, LLC.
- Sun 06 Dec | 24/7 Wall St. | 'It Would Be Precisely the Wrong Person Today,' Jensen Huang Just Sent Nvidia Shareholders a Message About Who Runs the Company After Him. The Stock Lost More Than $1 Trillion While He Was Gone
  https://247wallst.com/investing/2026/12/05/it-would-be-precisely-the-wrong-person-today-jensen-huang-just-sent-nvidia-shareholders-a-message-about-who-runs-the-company-after-him-the-stock-lost-more-than-1-trillion-while-he-was-g
  > ‘It Would Be Precisely the Wrong Person Today,’ Jensen Huang Just Sent Nvidia Shareholders a Message About Who Runs the Company After Him. The Stock Lost More Than $1 Trillion While He Was Gone
- Sat 05 Dec | The Motley Fool | Amazon Just Launched a Frontier AI Model That Runs Entirely on Its Own Chips. Here's What That Means For Nvidia Investors.
  https://www.fool.com/investing/2026/12/05/amazon-just-launched-a-frontier-ai-model-that-runs-entirely-on-its-own-chips-here-s-what-that-means-for-nvidia-investors/
- Sat 05 Dec | Yahoo Finance | AMD and Nvidia Are 2 of the Leading AI Chip Companies. Here’s the One I’d Invest in Today
  https://finance.yahoo.com/technology/ai/articles/amd-nvidia-2-leading-ai-231502511.html
- Sat 05 Dec | Yahoo Finance | Microsoft Stock Just Lost $320 Billion in a Week, More Than Nvidia. Here's What Investors Should Do
  https://finance.yahoo.com/markets/stocks/articles/microsoft-stock-just-lost-320-201947570.html
- Sat 05 Dec | The Motley Fool | Nvidia Is 42% Off Its All-Time High. What Would Make This Dip Worth Buying?
  https://www.fool.com/investing/2026/12/05/nvidia-is-37-off-its-all-time-high-what-would-make-this-dip-worth-buying/
## AMZN  (8 leads)
- Sun 06 Dec | theoptimist.news | Amazon Stock ($254.52), $13B Bond & Blue Origin Launch Deal
  https://theoptimist.news/amazon-stock-price/
  > Amazon (NASDAQ: AMZN) closed at $254.52 per share on Friday, December 4, 2026—slipping 1.65% (-$4.26) on the session to give the e-commerce and cloud giant a $2.75 trillion market capitalization—following a blockbuster week of capital-markets and aerospace announcements.
- Sun 06 Dec | Briefs Finance | Amazon Plans $13B Convertible Note Sale
  https://www.briefs.co/news/amazon-plans-13-0-billion-convertible-note-sale-plus-a-2-0-b/
  > - On December 1, 2026, Amazon.com, Inc. (NASDAQ: AMZN) said it intends to offer $13.0 billion in convertible senior notes due 2030 in a private offering, subject to market and other conditions, and expects to grant the initial purchasers an option to buy up to an additional $2.0 billion of principal amount of the notes.
- Sat 05 Dec | TheStreet | Bank of America delivers a clear 2027 message on Amazon stock
  https://www.thestreet.com/investing/stocks/bank-of-america-amazon-stock-2027-outlook
  (page: did not load (403))
## GOOGL  (8 leads)
- Sun 06 Dec | BBN Times | Why Did Google Stock Jump 7%? Alphabet's SpaceX Computing Deal and the Return of the AI Trade
  https://www.bbntimes.com/financial/google-stock-jumps-spacex-compute-ai-trade
  > Why Did Google Stock Jump 7%? Alphabet's SpaceX Computing Deal and the Return of the AI Trade Alphabet shares surged 7.35% on Monday after Elon Musk revealed that Google wants to rent even more computing power from SpaceX and Morgan Stanley declared the AI sell-off over.
- Sun 06 Dec | Yahoo Finance UK | Alphabet Inc. (ABE.F) income statement
  https://uk.finance.yahoo.com/quote/ABE.F/financials/
  (page: did not load (404))
- Sat 05 Dec | Stocktwits | Uber Stock Slides Nearly 5% After Report Says Alphabet’s Waymo Could Walk Away From Their Robotaxi Deal
  https://stocktwits.com/news-articles/markets/equity/uber-stock-slides-nearly-5-percent-after-report-says-alphabet-waymo-could-walk-away-from-their-robotaxi-deal/cZZpIPdR7zX
  > Shares of Uber Technologies Inc. (UBER) fell nearly 5% on Friday after a report said Alphabet Inc.’s (GOOGL) Waymo is exploring options to end its robotaxi partnership with the ride-hailing company. GOOGL shares ended Friday's regular session up 0.58%.
- Sat 05 Dec | Investing.com Nigeria | Form 4 Alphabet Inc Class C For: 5 December By Investing.com
  https://ng.investing.com/news/stock-market-news/form-4-alphabet-inc-class-c-for-5-december-93CH-2845342
  (page: did not load (403))
- Sat 05 Dec | Stocktwits | Nvidia Falls Behind Alphabet To Become Fourth Most Valuable US Company Amid 7-Day Slide
  https://stocktwits.com/news-articles/markets/equity/nvidia-falls-behind-alphabet-loses-2-3-trillion-in-market-value-since-october-peak/cNbSlqeR91T
- Sat 05 Dec | TIKR.com | Waymo Shareholders May Get to Sell at a $140 Billion Valuation. Here’s What That Means for Alphabet
  https://www.tikr.com/blog/waymo-shareholders-may-get-to-sell-at-a-140-billion-valuation-heres-what-that-means-for-alphabet
- Sat 05 Dec | Crypto Briefing | Meta, Alphabet, and Oracle are selling stock now, and shareholders get diluted
  https://cryptobriefing.com/meta-alphabet-oracle-stock-sales-dilution/
- Sat 05 Dec | Stock Titan | GOOGN SEC Filings, Jun 17-26, 2026 - Alphabet Inc. Filing Archive
  https://www.stocktitan.net/sec-filings/GOOGN/page-11.html
## META  (8 leads)
- Sat 05 Dec | Yahoo Finance | Meta Platforms Has Been Dead Money This Year. Here's Why You Should Buy the Dip.
  https://finance.yahoo.com/markets/stocks/articles/meta-platforms-dead-money-heres-185002733.html
  > Meta Platforms (NASDAQ:META) has a good reputation for beating the S&P 500 over the long run, but this just wasn't one of those years. The stock is down by 5% this year, but long-term investors have the opportunity to accumulate shares at a discount.
- Sat 05 Dec | ChartMill | Meta Platforms (NASDAQ:META) Fits the GARP Growth-at-a-Reasonable-Price Profile
  https://www.chartmill.com/news/META/Chartmill-59552-Meta-Platforms-NASDAQMETA-Fits-the-GARP-Growth-at-a-Reasonable-Price-Profile
  (page: only 0 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
- Sat 05 Dec | Crypto Briefing | Meta, Alphabet, and Oracle are selling stock now, and shareholders get diluted
  https://cryptobriefing.com/meta-alphabet-oracle-stock-sales-dilution/
  > Three tech giants have swapped buybacks for equity offerings to fund AI infrastructure, shrinking each existing share's slice of the company For years, Big Tech’s favorite shareholder gift was the buyback. In 2026, that has reversed.
## TSLA  (8 leads)
- Sun 06 Dec | The Motley Fool | Why Is Nobody Talking About the Hidden Risk in a SpaceX and Tesla Merger?
  https://www.fool.com/investing/2026/12/06/why-is-nobody-talking-about-the-hidden-risk-in-a-spacex-and-tesla-merger/
  > By Lee Samaha – - The demand for affordable taxis won't change in a year, and the robotaxi rollout could be substantially stronger before a merger closes.
- Sun 06 Dec | FinanceFeeds | SPCX Stock $132.01: Lock-Up Ends Tuesday, No Tesla Deal
  https://financefeeds.com/spacex-spcx-stock-132-sunday-lock-up-ends-tuesday-no-tesla-deal-bull-140-bear-126/
  > - Latest close: $132.01 on Friday 4 December, down $6.73 or 4.85 percent from Thursday’s $138.74; range $130.69-$137.68 on volume of 71.4 million shares (StockAnalysis). - The week: down from $133.59 at the 27 November close, about 1.2 percent (StockAnalysis).
- Sun 06 Dec | Yahoo Finance | Tesla Stock Climbed About 23% From Nov. 20 to Dec. 3. Here's the Price at Which I Think It's a Buy.
  https://finance.yahoo.com/markets/stocks/articles/tesla-stock-climbed-23-nov-043701042.html
  > Tesla (NASDAQ:TSLA) stock closed at $424.76 on Dec. 3, after climbing around 23% from $345.82 on Nov. The run-up put shares around 13% under their record close of $489.88, set on Dec.
- Sun 06 Dec | Yahoo Finance | Will SpaceX Buy Tesla? Gary Black Sees a Year-End Deal, Warns SpaceX Stock Could Fall Up to 20%
  https://finance.yahoo.com/markets/stocks/articles/spacex-buy-tesla-gary-black-043006436.html
  > Benzinga and Yahoo Finance LLC may earn commission or revenue on some items through the links below. - Investor Gary Black expects SpaceX to announce a stock-for-stock acquisition of Tesla by year-end, potentially valuing Tesla at $480–$500 per share.
- Sun 06 Dec | shattered.io | Tesla Musk Pay Vote: 86% Back It, CalPERS Votes No
  https://shattered.io/tesla-shareholders-back-musk-pay-calpers-votes-no-2-51-billion-for-dec-5/
- Sun 06 Dec | shattered.io | Barclays Sees Musk at 56% of Votes in Tesla-SpaceX Deal
  https://shattered.io/tesla-spacex-merger-valuation-trap-voting-dilution-barclays-musk-56-percent-dec-5/
- Sun 06 Dec | Nasdaq | Does Elon Musk Have the Votes for a Tesla-SpaceX Merger?
  https://www.nasdaq.com/articles/does-elon-musk-have-votes-tesla-spacex-merger
- Sun 06 Dec | TIKR.com | Elon Musk’s Tesla Stake Has Lost $55 Billion Since Last December. Pledged Shares Fell to 207 Million From 236 Million
  https://www.tikr.com/blog/elon-musks-tesla-stake-has-lost-56-billion-since-last-december-pledged-shares-fell-to-207-million-from-236-million
## JPM  (8 leads)
- Sat 05 Dec | Simply Wall St | JPMorgan Chase (JPM) Names Bregje De Best As Next CFO
  https://simplywall.st/stocks/us/banks/nyse-jpm/jpmorgan-chase/news/jpmorgan-chase-jpm-names-bregje-de-best-as-next-cfo
  > - JPMorgan Chase (NYSE:JPM) plans to appoint Bregje de Best as Chief Financial Officer after its Q1 2027 results. - Current CFO Jeremy Barnum is set to move into a Vice Chairman role focused on advising senior leadership. Our analysis turns up 3 other big wins for JPMorgan Chase as well.
- Sat 05 Dec | Seeking Alpha | JPMorgan: Adding Preferred Shares To My Christmas Stocking (NYSE:JPM)
  https://seekingalpha.com/article/4974639-jpmorgan-adding-preferred-shares-to-my-christmas-stocking
  (page: did not load (403))
- Sat 05 Dec | Kalkine Media | JPMorgan Chase (NYSE:JPM) Signals Leadership Continuity With Finance Succession Plan
  https://kalkinemedia.com/us/stocks/financial/jpmorgan-chase-nysejpm-signals-leadership-continuity-with-finance-succession-plan
  > - The shares trade against a backdrop of jobs data, Federal Reserve rate debate and renewed questions about AI spending. - Against that backdrop, JPMorgan's decision to promote from within signals a preference for continuity over an external search.
## XOM  (8 leads)
- Sun 06 Dec | Simply Wall St | How Dividend Raise At ExxonMobil (XOM) Has Changed Its Investment Story
  https://simplywall.st/stocks/us/energy/nyse-xom/exxonmobil-holdings/news/how-dividend-raise-at-exxonmobil-xom-has-changed-its-investm
  > - ExxonMobil raised its quarterly dividend by 3.9%, extending a 44 year streak of annual increases backed by a balance sheet with net debt at 0.27x EBITDA. - The firm is using that dividend track record and low leverage to signal staying power through oil and gas price swings and ongoing shareholder returns.
- Sun 06 Dec | Wisevoter | ExxonMobil Gives $150,000 to Lamar Engineering
  https://wisevoter.com/world/us/tx/beaumont/2026/12/06/exxonmobil-lamar-university-engineering-donation
  > ExxonMobil Gives $150,000 to Lamar Engineering The donation funds upgrades to Lamar University's Cherry Engineering Building, including a renamed lecture hall and an extended reality classroom. 6, 2026, 12:30 a.m. ExxonMobil donated $150,000 to Lamar University to upgrade the Cherry Engineering Building, concluding its 2026 yearly donations to Southeast Texas.
- Sun 06 Dec | Beaumont Enterprise | ExxonMobil donates $150K for upgrades to Lamar engineering building
  https://www.beaumontenterprise.com/news/article/exxonmobil-gives-150k-upgrades-lamar-engineering-22565001.php
  (page: only 35 words came back (a paywall or a page the reader cannot see): open it by hand if it matters)
## AVGO  (8 leads)
- Sun 06 Dec | TradingKey | The Week Ahead: Fed Decision Followed by November CPI, Broadcom Earnings, Micron Buyback and SpaceX Lockup in Focus
  https://www.tradingkey.com/analysis/stocks/us-stocks/262336404-week-ahead-fed-decision-nov-cpi-broadcom-earnings-micron-buyback-spacex-lockup-tradingkey
  > The Week Ahead: Fed Decision Followed by November CPI, Broadcom Earnings, Micron Buyback and SpaceX Lockup in Focus During the week of December 7 to 13, Eastern Time, U.S. Key corporate earnings from Broadcom and Adobe will test software and AI chip demand, while Micron’s $35.16 billion share buyback program enters its executable phase.
- Sat 05 Dec | TIKR.com | Oracle, Broadcom and Microsoft Fell After OpenAI’s Reported Revenue Miss. How Safe Are Their Dividends?
  https://www.tikr.com/blog/oracle-broadcom-and-microsoft-fell-after-openais-reported-revenue-miss-how-safe-are-their-dividends
  > - Oracle, Broadcom and Microsoft fell 9%, 8% and 4% on Dec. 4 after the Wall Street Journal reported that OpenAI’s revenue fell short of its internal target. - Broadcom paid out 31% of its free cash flow as dividends over the last 12 months, and Microsoft paid out 45%.
- Sat 05 Dec | Simply Wall St | Broadcom (AVGO) Shares Fell On Fresh AI Demand Concerns
  https://simplywall.st/stocks/us/semiconductors/nasdaq-avgo/broadcom/news/broadcom-avgo-shares-fell-on-fresh-ai-demand-concerns
  > For a broader sense of how changing expectations for AI workloads may affect chip suppliers beyond Broadcom, it is worth reviewing 39 AI small caps. Broadcom, a US semiconductor group with a market value of about $1.6 trillion, designs chips and infrastructure software that sit inside the servers powering many AI workloads.
- Sat 05 Dec | TradingKey | Broadcom Earnings Preview: Options Price a 10% Move. Can Custom AI Chips Answer the Google Order Fears?
  https://www.tradingkey.com/analysis/stocks/us-stocks/262334945-broadcom-earnings-preview-options-10-percent-move-google-tpu-avgo-december-5-2026-tradingkey
  > Broadcom Earnings Preview: Options Price a 10% Move. Can Custom AI Chips Answer the Google Order Fears? Broadcom reports fiscal fourth-quarter results on Wednesday, December 9, with options pricing a 9.8% post-earnings move.
- Sat 05 Dec | Opening Bell Daily | Stock market week ahead with Broadcom and Costco earnings
  https://www.openingbelldailynews.com/p/earnings-week-ahead-broadcom-costco-dec-5-2026
- Sat 05 Dec | Yahoo Finance UK | Micro Broadcom Inc Stock Future (XAVGO=F) interactive stock chart
  https://uk.finance.yahoo.com/quote/XAVGO=F/chart/
- Sat 05 Dec | Yahoo Finance UK | Micro Broadcom Inc Stock Future (XAVGO=F) stock price, news, quote and history
  https://uk.finance.yahoo.com/quote/XAVGO=F/
- Sat 05 Dec | Yahoo Finance | BROADCOM CDR (CAD HEDGED) (AVGO.TO) Q1 FY2026 earnings call transcript
  https://finance.yahoo.com/quote/AVGO.TO/earnings/AVGO.TO-Q1-2026-earnings_call-529911.html
## BRK.B  (8 leads)
- Sun 06 Dec | Seeking Alpha | Warren Buffett Is Protecting Berkshire Hathaway From Beyond The Grave (NYSE:BRK.A)
  https://seekingalpha.com/article/4975164-warren-buffett-is-protecting-berkshire-hathaway-from-beyond-the-grave
  (page: did not load (403))
- Sun 06 Dec | The Business Standard | How Warren Buffett made philanthropy the billionaire endgame
  https://www.tbsnews.net/world/how-warren-buffett-made-philanthropy-billionaire-endgame-1624401
  > Analysts and wealth experts said Buffett's generosity would help shape billionaire philanthropy long after his death. Most billionaires spend their lives building fortunes. In 2006, Warren Buffett announced his intention to dismantle his entire fortune. A year later, Buffett offered a simple explanation for why.
- Sun 06 Dec | TIKR.com | Dan Loeb, Berkshire Hathaway and Another Famous Investor Own Bank of America. Here’s Who Bought Recently
  https://www.tikr.com/blog/dan-loeb-berkshire-hathaway-and-another-famous-investor-own-bank-of-america-heres-who-bought-recently?ref=yahoofinance&tlnk=yf-261205-4x498gg8
  > - Dan Loeb’s Third Point opened a $109 million Bank of America position in the third quarter. Berkshire Hathaway sold about 6% of its stake, and Ken Fisher’s firm held about steady. - Bank of America is down 14% since Sept.
## WMT  (8 leads)
- Sat 05 Dec | Investing.com | Walmart executive sells $416,458 in company stock
  https://www.investing.com/news/insider-trading-news/walmart-executive-sells-416458-in-company-stock-93CH-5069097
  (page: did not load (403))
- Sat 05 Dec | TIKR.com | Walmart Is Up 12% in 2026 and Reshaping India Ahead of PhonePe’s $15 Billion IPO
  https://www.tikr.com/blog/walmart-is-up-12-in-2026-and-reshaping-india-ahead-of-phonepes-15-billion-ipo
  > - Flipkart named former BlackRock executive Rohit Bhagat as its next CEO, and it wants to move its lending unit into PhonePe. - PhonePe is targeting a $12 billion to $15 billion valuation in an early 2027 IPO, with Walmart trimming its stake by about 12%. [Figures on the page: nine months; one quarter. Check which one each figure is.]
- Sat 05 Dec | Venture Intelligence News | Walmart to buy back Flipkart employees’ shares under ESOP liquidity programme
  https://news.ventureintelligence.com/others/walmart-to-buy-back-flipkart-employees’-shares-under-esop-liquidity-programme
  > Bengaluru-based Flipkart , backed by Walmart, has announced a new Employee Stock Ownership Plan (ESOP) liquidity programme, allowing eligible current employees to sell up to 14.3% of their vested stock options.
## V  (8 leads)
- Sat 05 Dec | TIKR.com | Visa CFO: Trust Is “the Unlock” for Agentic Commerce. The Stock Is Already Up 23% This Year
  https://www.tikr.com/blog/visa-cfo-trust-is-the-unlock-for-agentic-commerce-the-stock-is-already-up-23-this-year
  > - Visa stock is up about 23% in 2026, and its CFO said this week that holiday spending is tracking in line with a strong fourth quarter. - Fiscal 2026 net revenue rose 15% to $45.9 billion, Visa’s fastest growth in more than 15 years excluding the pandemic rebound and acquisitions.
- Sat 05 Dec | Yahoo! Finance Canada | Visa Inc. (V) Options Chain - Yahoo Finance
  https://ca.finance.yahoo.com/quote/V/options/?date=1796947200&straddle=false&type=all
  > NYSE - Nasdaq Real Time Price  USD       Visa Inc. Options data delayed by 15 minutes.
- Sat 05 Dec | AD HOC NEWS | Visa stock: BioCatch closes as weekly gain reaches 1.32%
  https://www.ad-hoc-news.de/boerse/news/corporate-news/visa-stock-biocatch-closes-as-weekly-gain-reaches-1-32/70649425
  (page: did not load (URLError))
## ORCL  (8 leads)
- Sun 06 Dec | Superpower Daily | Investor accuses Oracle leaders of inflating shares with AI data-center claims
  https://superpowerdaily.com/posts/investor-accuses-oracle-leaders-of-inflating-shares-with-ai-data-center-claims
  > Investor accuses Oracle leaders of inflating shares with AI data-center claims The complaint singles out $1.8 billion in alleged share sales by Safra Catz and claims executives downplayed construction delays, shortages and rising cash burn.
- Sun 06 Dec | FinanceFeeds | Oracle Stock $97.52: Fed Week After a Three-Year Low
  https://financefeeds.com/oracle-orcl-stock-97-sunday-fed-week-after-three-year-low-bull-108-bear-88/
  > - Latest close: $97.52 on Friday 4 December, down $10.17 or 9.44 percent from Thursday’s $107.69; range $96.66-$102.50 on volume of 56.6 million shares, about twice Thursday’s 26.9 million (StockAnalysis). - The week: down from $107.13 at the 27 November close, a fall of about 9.0 percent over five sessions (StockAnalysis).
- Sun 06 Dec | Seeking Alpha | Oracle: The OpenAI Panic Is A Huge Opportunity
  https://seekingalpha.com/article/4975149-oracle-the-openai-panic-is-a-huge-opportunity
  (page: did not load (403))
- Sun 06 Dec | Yahoo Finance | ‘One of the Worst Decisions in Business History,’ Says ‘Big Short’ Investor Steve Eisman of What Oracle’s Bet on OpenAI Could Prove to Be. The Stock Just Closed Below $100 for the First Time Since 20
  https://finance.yahoo.com/markets/stocks/articles/one-worst-decisions-business-history-011700650.html
  > ‘One of the Worst Decisions in Business History,’ Says ‘Big Short’ Investor Steve Eisman of What Oracle’s Bet on OpenAI Could Prove to Be. The Stock Just Closed Below $100 for the First Time Since 2023
- Sat 05 Dec | TIKR.com | Oracle, Broadcom and Microsoft Fell After OpenAI’s Reported Revenue Miss. How Safe Are Their Dividends?
  https://www.tikr.com/blog/oracle-broadcom-and-microsoft-fell-after-openais-reported-revenue-miss-how-safe-are-their-dividends
- Sat 05 Dec | www.ig.com | Oracle share price outlook: earnings
  https://www.ig.com/uk/news/trading-volatility--oracle-earnings-240607
- Sat 05 Dec | Crypto Briefing | Meta, Alphabet, and Oracle are selling stock now, and shareholders get diluted
  https://cryptobriefing.com/meta-alphabet-oracle-stock-sales-dilution/
- Sat 05 Dec | ИФЗ РАН | What Kirsten Davies And The $7b Oracle Deal Reveal About Defense Tech Ethics
  https://geosirius.ifz.ru/kirsten-davies-7b-oracle-deal-reveal-defense-tech-ethics
## COST  (8 leads)
- Sat 05 Dec | The Globe and Mail | Costco Has Beaten the Market for Years. Can It Keep Going in 2027?
  https://www.theglobeandmail.com/investing/markets/stocks/NVDA-Q/pressreleases/9158683/costco-has-beaten-the-market-for-years-can-it-keep-going-in-2027/
  > - Costco's membership renewals offer investors strong visibility on revenue ahead. - The stock's valuation has come down, and the company recently declared a $30-per-share special dividend. Costco (NASDAQ:COST) has been one of the market's most dependable investments in recent years, with the stock doubling over the past five.
- Sat 05 Dec | TIKR.com | Costco Just Paid a $30 Special Dividend. Its December 10 Report Has to Prove the Cash Keeps Coming
  https://www.tikr.com/blog/costco-just-paid-a-30-special-dividend-its-december-10-report-has-to-prove-the-cash-keeps-coming
  > - Costco paid a $30 per share special dividend on December 4, returning about $13.3 billion to shareholders, double the $15 special it paid in 2024. - The payout is larger than Costco’s $9.4 billion of fiscal 2026 free cash flow, so it draws down a cash pile that had climbed to $21.3 billion. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sat 05 Dec | Yahoo! Finance Canada | Costco Tokenized Stock (Ondo) USD (COSTON-USD) Cryptocurrency Forum & Discussion - Yahoo Finance
  https://ca.finance.yahoo.com/quote/COSTON-USD/community/
  (page: did not load (404))
## NFLX  (8 leads)
- Sat 05 Dec | 24/7 Wall St. | Netflix Stock’s P/E Is 17. Its 13-Year Median Is 55. Time to Buy the Dip?
  https://247wallst.com/investing/2026/12/05/netflix-stocks-p-e-is-17-its-13-year-median-is-55-time-to-buy-the-dip/
  > Netflix Stock’s P/E Is 17. Its 13-Year Median Is 55. Netflix (NASDAQ:NFLX | NFLX Price Prediction) closed Friday at $57.98, down 3.01% and just 2.5% above its fifty-two-week low of $56.56. That close is 46.8% below the intraday high of $108.95 set in April.
- Sat 05 Dec | TheStreet | Netflix appears to have a movie night problem as YouTube surges
  https://www.thestreet.com/investing/netflix-movie-night-problem-bofa-warner-bros-hire-youtube
  (page: did not load (403))
- Sat 05 Dec | CryptoRank | Netflix (Securitize Tokenized Stock): Funding, Investors, Team and Key Events
  https://cryptorank.io/price/netflix-securitize-tokenized-stock
  (page: did not load (403))
- Sat 05 Dec | TIKR.com | No, Netflix Is Not a Value Stock: Its “P/E of 18” Includes the $2.8 Billion Break-Up Fee
  https://www.tikr.com/blog/no-netflix-is-not-a-value-stock-its-p-e-of-18-includes-the-2-8-billion-break-up-fee
  > - Netflix stock closed at $57.98 on Dec. 4, just above its Nov. 20 low and down more than half from its June 2025 peak, and a wave of bullish takes this week calls it cheap. - Its trailing P/E of about 17 counts the $2.8 billion break-up fee Warner Bros. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Fri 04 Dec | MarketBeat | Netflix (NASDAQ:NFLX) Shares Down 3% - Time to Sell?
  https://www.marketbeat.com/instant-alerts/price-netflix-nasdaq-nflx-shares-down-3-time-to-sell-2026-12-04/
- Fri 04 Dec | Yahoo Finance | Netflix (NFLX) Suffers a Larger Drop Than the General Market: Key Insights
  https://finance.yahoo.com/markets/stocks/articles/netflix-nflx-suffers-larger-drop-214504319.html
- Fri 04 Dec | TradingKey | Netflix Inc Stock (NFLX) Closed Down by 3.01% on Dec 4: Key Drivers Unveiled
  https://www.tradingkey.com/news/market-movers/262335812-market-movers-nflx-20261204
- Fri 04 Dec | Kalkine Media | Netflix (NASDAQ:NFLX) Moves Past Legal Dispute As Market Scrutiny Intensifies
  https://kalkinemedia.com/us/stocks/communication/netflix-nasdaqnflx-moves-past-legal-dispute-as-market-scrutiny-intensifies
## INTC  (8 leads)
- Sun 06 Dec | NewsBreak: Local News & Alerts | Intel Stock $58.51: 7% Drop Erases the Tesla Talks Rally
  https://www.newsbreak.com/news/5049956887139-intel-stock-58-51-7-drop-erases-the-tesla-talks-rally
  > User since undefined NaN Intel Stock $58.51: 7% Drop Erases the Tesla Talks Rally Updated 5 December 2026. Intel (NASDAQ: INTC) closed at $58.51 on Friday 4 December, down $4.55 or 7.22 percent, as a report on OpenAI’s revenue hit chip stocks (Yahoo Finance).
- Sun 06 Dec | Investing.com Canada | Form 4 Intel Corporation For: 5 December By Investing.com
  https://ca.investing.com/news/stock-market-news/form-4-intel-corporation-for-5-december-93CH-4997875
  (page: did not load (403))
- Sat 05 Dec | TIKR.com | Intel Is Up 45% in a Year. Doubling Its Server Chip Capacity Is “Still Not Enough.” Time to Buy?
  https://www.tikr.com/blog/intel-is-up-45-in-a-year-doubling-its-server-chip-capacity-is-still-not-enough-time-to-buy
  > - Intel stock is up 45% in the past year, but a weak fourth-quarter outlook in late October left it far below its June high. - Intel’s CFO says more than doubling its server chip capacity in 2027 still won’t meet demand, while rival AMD’s data center sales nearly doubled last quarter. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sat 05 Dec | TIKR.com | Intel Lost 39% in Three Months. Its Data Center Sales Just Grew 78%
  https://www.tikr.com/blog/intel-lost-39-in-three-months-its-data-center-sales-just-grew-78
  > - Intel fell 7.2% on Friday as a Wall Street Journal report on OpenAI’s revenue shortfall hit chip stocks, extending a 38.9% slide over three months. - Data center and AI revenue jumped 78% to $7.3 billion in the third quarter, while client computing revenue fell 5%. [Figures on the page: first half; one quarter. Check which one each figure is.]
- Sat 05 Dec | Pluang | A lawsuit alleges Intel misled investors about ...
  https://pluang.com/en/news-feed/investor-intel-hadapi-batas-waktu-gugatan-sekuritas
- Sat 05 Dec | FourWeekMBA | Intel Paid $6.7B for McAfee; in Intel Stock, $18.3B Now
  https://fourweekmba.com/ai-intel-paid-6-7b-for-mcafee-in-intel-stock-18-3b-now/
- Sat 05 Dec | TradingKey | 【US Pre-Market】Google, Marvell Both Fall Over 11%, Lumentum Rises Over 6%; Amazon, Intel to Report Earnings After the Close
  https://www.tradingkey.com/analysis/stocks/us-stocks/262252811-us-premarket-google-marvell-lumentum-amazon-intel-earnings-tradingkey
- Sat 05 Dec | TIKR.com | Musk Says US Chip Fabs Are “Optimistically 10 Percent” of Asia’s. That’s Intel’s Pitch
  https://www.tikr.com/blog/musk-says-us-chip-fabs-are-optimistically-10-percent-of-asias-thats-intels-pitch
## LLY  (8 leads)
- Sun 06 Dec | Simply Wall St | Eli Lilly (LLY) Could Be 4% Below Fair Value Following Fresh Oncology Data
  https://simplywall.st/stocks/us/pharmaceuticals-biotech/nyse-lly/eli-lilly/news/eli-lilly-lly-could-be-4-below-fair-value-following-fresh-on
  > Eli Lilly (LLY) is back in the spotlight after fresh oncology data for Jaypirca and Inluriyo, alongside higher revenue guidance and strong third quarter results, sharpened investor focus on the stock’s rich valuation.
- Sun 06 Dec | BigGo Finance | China's first oral GLP-1 weight-loss drug begins commercial supply as Eli Lilly races for share of multibillion-yuan weight management market
  https://finance.biggo.com/news/d1ef4b1e-476d-4e0c-9903-e90b00ff7635
  > China's first oral GLP-1 weight-loss drug begins commercial supply as Eli Lilly races for share of multibillion-yuan weight management market Eli Lilly China said on December 5 that it has officially begun commercial supply of its weight-management drug orforglipron (marketed in China as Muyouda) calcium tablets.
- Sat 05 Dec | Pluang | Eli Lilly may split its $1,388 shares, but the article says a split would not change the company's value.
  https://pluang.com/en/news-feed/prospek-pemecahan-saham-eli-lilly
  (page: did not load (403))
- Sat 05 Dec | Yahoo Finance | Eli Lilly Stock Is Near $1,400 a Share. Is a Stock Split Next?
  https://finance.yahoo.com/markets/stocks/articles/eli-lilly-stock-near-1-205002080.html
  > It's a reasonable question: Shares of pharmaceutical giant Eli Lilly (NYSE:LLY) have recently been trading at around $1,388 per share -- well above typical stock prices. So, is a stock split looming? Missed Nvidia in 2009? In 2009, a "Double Down" signal flashed for a little-known chipmaker called Nvidia.
- Sat 05 Dec | Kalkine Media | Eli Lilly (NYSE:LLY) Expands Healthcare Pipeline With New AI Drug Discovery Deal
  https://kalkinemedia.com/us/stocks/healthcare/eli-lilly-nyselly-expands-healthcare-pipeline-with-new-ai-drug-discovery-deal
- Sat 05 Dec | Yahoo Finance | Everyone Is Watching Eli Lilly’s Weight-Loss Drugs. Few Are Watching Its Dividend
  https://finance.yahoo.com/markets/stocks/articles/everyone-watching-eli-lilly-weight-151750279.html
- Sat 05 Dec | Seeking Alpha | Eli Lilly: Rich GLP-1 Opportunities At Hefty Premiums; Downgrade To Hold (NYSE:LLY)
  https://seekingalpha.com/article/4975106-eli-lilly-rich-glp-1-opportunities-at-hefty-premiums-downgrade-to-hold
- Sat 05 Dec | ChartMill | Eli Lilly (NYSE:LLY) Sets Up for Breakout With Top Technical Strength
  https://www.chartmill.com/news/LLY/Chartmill-59547-Eli-Lilly-NYSELLY-Sets-Up-for-Breakout-With-Top-Technical-Strength
Read 82 lead pages for you (logged in the research log); open a page only where the excerpt is not enough.
- No leads: CLHO, ALCN, EAST.
